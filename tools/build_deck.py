"""Build docs/decks/<deck>.json from content/<deck>/.

    python tools/build_deck.py core

The built deck carries no answer key. It holds the code to show, the reference
and buggy sources (base64, so they are not read by accident) and, for hunt
items, one witness experiment that is revealed only when the reader gives up.
"""

import ast
import base64
import difflib
import hashlib
import importlib.util
import io
import json
import pathlib
import sys
import tokenize

ROOT = pathlib.Path(__file__).resolve().parent.parent


def b64(text):
    return base64.b64encode(text.encode("utf-8")).decode("ascii")


def load_deck(name):
    spec = importlib.util.spec_from_file_location(f"deck_{name}", ROOT / "content" / name / "deck.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def apply_edits(source, edits, where):
    for old, new in edits:
        if source.count(old) != 1:
            raise SystemExit(f"{where}: edit target must occur exactly once, found {source.count(old)}: {old!r}")
        source = source.replace(old, new)
    ast.parse(source)
    return source


def without_comments(source):
    """Solution comments can give the bug away, so displayed code drops them."""
    lines = source.splitlines()
    comment_only = set()
    for token in tokenize.generate_tokens(io.StringIO(source).readline):
        if token.type == tokenize.COMMENT:
            row, col = token.start[0] - 1, token.start[1]
            if not lines[row][:col].strip():
                comment_only.add(row)
            lines[row] = lines[row][:col].rstrip()
    return "\n".join(line for i, line in enumerate(lines) if i not in comment_only)


def top_level(tree):
    return {node.name: node for node in tree.body if isinstance(node, (ast.FunctionDef, ast.ClassDef))}


def docstring_node(node):
    first = node.body[0] if node.body else None
    if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
        return first
    return None


def lines_of(source, start, end):
    return source.splitlines()[start - 1:end]


def source_of(source, node):
    return "\n".join(lines_of(source, node.lineno, node.end_lineno))


def display_code(mutant_src, mutant_node, spec_src, spec_node):
    """The buggy version's code without comments, carrying the docstrings (the specification) of the exercise file.

    A class is shown whole, and each of its methods gets the docstring the exercise file gives it.
    """
    code = without_comments(source_of(mutant_src, mutant_node))
    lines = code.splitlines()
    insertions = []

    def pair(shown, spec):
        if spec is None or not isinstance(shown, (ast.FunctionDef, ast.ClassDef)):
            return
        doc = docstring_node(spec)
        if doc is not None and docstring_node(shown) is None:
            insertions.append((shown.body[0].lineno - 1, lines_of(spec_src, doc.lineno, doc.end_lineno)))
        if isinstance(shown, ast.ClassDef) and isinstance(spec, ast.ClassDef):
            inner = top_level(spec)
            for child in shown.body:
                pair(child, inner.get(getattr(child, "name", None)))

    pair(ast.parse(code).body[0], spec_node)
    for at, doc_lines in sorted(insertions, reverse=True):
        lines[at:at] = doc_lines
    return "\n".join(lines)


def diff(correct, buggy):
    a, b = correct.splitlines(), buggy.splitlines()
    return [{"correct": a[i1:i2], "buggy": b[j1:j2]}
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if tag != "equal"]


def signature(spec_src, node):
    doc = (ast.get_docstring(node) or "").strip()
    return {"signature": lines_of(spec_src, node.lineno, node.lineno)[0].strip(), "summary": doc.splitlines()[0] if doc else ""}


def build(name):
    deck = load_deck(name)
    folder = ROOT / "content" / name
    items = []
    for entry in deck.PREDICT:
        items.append({"id": f"{name}/predict/{entry['id']}", "kind": "predict", "topic": entry["topic"],
                      "code": entry["code"].rstrip("\n"), "why": entry["why"]})
    mutants = {}
    for exercise in deck.EXERCISES:
        reference = (folder / "reference" / exercise["file"]).read_text(encoding="utf-8")
        spec_src = (folder / "exercises" / exercise["file"]).read_text(encoding="utf-8")
        ref_nodes, spec_nodes = top_level(ast.parse(reference)), top_level(ast.parse(spec_src))
        for mutant in exercise["mutants"]:
            where = f"{exercise['id']}/{mutant['id']}"
            mutant_src = apply_edits(reference, mutant["edits"], where)
            mutants[where] = (reference, mutant_src)
            if not mutant.get("hunt", True) or any(v.get("exercise") == exercise["id"] for v in deck.VERIFY):
                continue
            mut_nodes = top_level(ast.parse(mutant_src))
            changed = [n for n in mut_nodes if n not in ref_nodes or ast.dump(mut_nodes[n]) != ast.dump(ref_nodes[n])]
            if not changed:
                raise SystemExit(f"{where}: the edits change no function")
            items.append({
                "id": f"{name}/hunt/{where}", "kind": "hunt", "exercise": exercise["title"],
                "function": ", ".join(changed),
                "code": "\n\n\n".join(display_code(mutant_src, mut_nodes[n], spec_src, spec_nodes.get(n)) for n in changed),
                "others": [signature(spec_src, spec_nodes[n]) for n in spec_nodes if n not in changed],
                "uses_files": bool(exercise.get("uses_files")),
                "reference": b64(reference), "mutant": b64(mutant_src), "witness": b64(mutant["witness"]),
                "diff": [d for n in changed for d in diff(source_of(reference, ref_nodes[n]), source_of(mutant_src, mut_nodes[n]))],
            })
    for entry in deck.VERIFY:
        item = {"id": f"{name}/verify/{entry['id']}", "kind": "verify", "title": entry["title"],
                "instructions": entry["instructions"], "spec": "", "visible": ""}
        if entry["mode"] == "swap":
            reference = (folder / "reference" / entry["file"]).read_text(encoding="utf-8")
            given = (folder / "exercises" / entry["file"]).read_text(encoding="utf-8")
            ref_nodes, given_nodes = top_level(ast.parse(reference)), top_level(ast.parse(given))
            versions, diffs = {}, {}
            for fn, node in given_nodes.items():
                ref_lines = reference.splitlines()
                target = ref_nodes[fn]
                versions[fn] = "\n".join(ref_lines[:target.lineno - 1] + source_of(given, node).splitlines() + ref_lines[target.end_lineno:]) + "\n"
                doc = docstring_node(node)
                given_lines = source_of(given, node).splitlines()
                undocumented = given_lines[:doc.lineno - node.lineno] + given_lines[doc.end_lineno - node.lineno + 1:] if doc else given_lines
                diffs[fn] = diff(without_comments(source_of(reference, target)), "\n".join(undocumented))
            first, last = min(n.lineno for n in given_nodes.values()), max(n.end_lineno for n in given_nodes.values())
            item.update(visible="\n".join(lines_of(given, first, last)), labels={fn: f"{fn} bug" for fn in versions})
        else:
            exercise = next(e for e in deck.EXERCISES if e["id"] == entry["exercise"])
            reference = (folder / "reference" / exercise["file"]).read_text(encoding="utf-8")
            doc = ast.get_docstring(ast.parse((folder / "exercises" / exercise["file"]).read_text(encoding="utf-8")))
            versions = {m["id"]: mutants[f"{exercise['id']}/{m['id']}"][1] for m in exercise["mutants"]}
            diffs = {mid: diff(reference, src) for mid, src in versions.items()}
            item.update(spec=doc.split("\n", 1)[1].strip() if "\n" in doc else "",
                        labels={mid: f"Buggy version {i}" for i, mid in enumerate(sorted(versions), start=1)})
        item.update(reference=b64(reference), versions={k: b64(v) for k, v in versions.items()}, diff=diffs)
        items.append(item)
    for entry in getattr(deck, "EXPLAIN", []):
        items.append({"id": f"{name}/explain/{entry['id']}", "kind": "explain",
                      "question": entry["question"], "answer": entry["answer"].strip()})
    for entry in getattr(deck, "WRITE", []):
        reference = (folder / "reference" / entry["file"]).read_text(encoding="utf-8")
        given = (folder / "exercises" / entry["file"]).read_text(encoding="utf-8")
        doc = ast.get_docstring(ast.parse(given)) or ""
        starter = entry["starter"]
        if starter == "exercise":           # start from the functions exactly as the exercise file gives them
            nodes = top_level(ast.parse(given)).values()
            starter = "\n".join(lines_of(given, min(n.lineno for n in nodes), max(n.end_lineno for n in nodes))) + "\n"
        items.append({"id": f"{name}/write/{entry['id']}", "kind": "write", "title": entry["title"],
                      "instructions": entry["instructions"],
                      "spec": doc.split("\n", 1)[1].strip() if entry["spec"] == "docstring" and "\n" in doc else "",
                      "starter": starter, "prelude": entry["prelude"], "reference": b64(reference),
                      "checks": [{"name": check_name, "code": b64(code)} for check_name, code in entry["checks"]],
                      "against": f"{name}/verify/{entry['against']}"})
    ids = [item["id"] for item in items]
    assert len(ids) == len(set(ids)), "duplicate item id"
    body = json.dumps(items, ensure_ascii=False, sort_keys=True)
    counts = {kind: sum(item["kind"] == kind for item in items) for kind in ("predict", "hunt", "verify", "explain", "write")}
    built = {"deck": name, "title": deck.TITLE, "version": f"{name}-{hashlib.sha256(body.encode('utf-8')).hexdigest()[:10]}",
             "counts": counts, "items": items}
    if getattr(deck, "PACKAGES", None):
        built["packages"] = list(deck.PACKAGES)
    return built


def deck_names():
    return json.loads((ROOT / "content" / "decks.json").read_text(encoding="utf-8"))


def write(target, text, check):
    if check:
        if not target.exists() or target.read_text(encoding="utf-8") != text:
            raise SystemExit(f"{target.relative_to(ROOT)} is out of date: run python tools/build_deck.py")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


def main():
    """Build every deck named in content/decks.json, and the index the page loads first."""
    check = "--check" in sys.argv
    index = []
    for name in deck_names():
        built = build(name)
        write(ROOT / "docs" / "decks" / f"{name}.json", json.dumps(built, ensure_ascii=False, indent=1) + "\n", check)
        index.append({key: built[key] for key in ("deck", "title", "version", "counts", "packages") if key in built})
        print(built["version"], built["counts"], "up to date" if check else "built")
    write(ROOT / "docs" / "decks" / "index.json", json.dumps(index, ensure_ascii=False, indent=1) + "\n", check)


if __name__ == "__main__":
    main()
