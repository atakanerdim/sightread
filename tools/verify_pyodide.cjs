// Run tools/verify.py inside Pyodide, the Python that runs in the reader's browser.
//   npm install pyodide@0.29.5 && node tools/verify_pyodide.cjs [deck]
// Without a deck name, every deck in content/decks.json is verified.
const fs = require("fs");
const path = require("path");
const root = path.resolve(__dirname, "..");
const { loadPyodide } = require("pyodide");

(async () => {
  const py = await loadPyodide();
  const copy = (rel) => {
    const target = "/repo/" + rel;
    py.FS.mkdirTree(path.posix.dirname(target));
    py.FS.writeFile(target, fs.readFileSync(path.join(root, rel)));
  };
  ["docs/engine.py", "tools/verify.py", "content/decks.json"].forEach(copy);
  py.runPython('import sys; sys.path.insert(0, "/repo/tools"); import verify, json');
  const decks = process.argv[2] ? [process.argv[2]] : JSON.parse(fs.readFileSync(path.join(root, "content/decks.json"), "utf8"));
  let ok = true, passed = 0, total = 0;
  for (const deck of decks) {
    [`docs/decks/${deck}.json`, `content/${deck}/deck.py`].forEach(copy);
    const packages = JSON.parse(fs.readFileSync(path.join(root, `docs/decks/${deck}.json`), "utf8")).packages || [];
    if (packages.length) await py.loadPackage(packages);
    const summary = JSON.parse(py.runPython(`json.dumps(verify.main(${JSON.stringify(deck)}, root="/repo"))`));
    console.log(JSON.stringify({ deck: summary.deck, python: summary.identity.python, pyodide: py.version, counts: summary.counts,
      passed: summary.passed, total: summary.total, failures: summary.failures, ok: summary.ok }, null, 1));
    ok = ok && summary.ok; passed += summary.passed; total += summary.total;
  }
  console.error(`${passed} of ${total} checks passed in Pyodide ${py.version}`);
  process.exit(ok ? 0 : 1);
})().catch((err) => { console.error(err); process.exit(2); });
