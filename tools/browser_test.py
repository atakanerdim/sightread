"""Drive the page in a real browser at phone size and check the whole flow.

    pip install playwright && playwright install chromium
    python tools/browser_test.py [--pyodide node_modules/pyodide] [--chrome /path/to/chrome] [--dark] [--shots DIR]

With --pyodide, requests for the Pyodide CDN are answered from that folder
(useful where the CDN is unreachable). Without it the real CDN is used.
"""

import argparse
import functools
import http.server
import json
import pathlib
import socketserver
import threading

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
TYPES = {".js": "text/javascript", ".wasm": "application/wasm", ".zip": "application/zip", ".json": "application/json"}
MODEL = ("assert dedupe([3, 1, 3, 2, 1]) == [3, 1, 2]\nassert dedupe([3, 1]) == [3, 1]\n"
         "assert window_sums([1, 2, 3, 4], 2) == [3, 5, 7]\nrows = [[1, 2], [3]]\nscale_rows(rows, 10)\nassert rows == [[1, 2], [3]]\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pyodide", type=pathlib.Path)
    ap.add_argument("--chrome")
    ap.add_argument("--dark", action="store_true")
    ap.add_argument("--shots", type=pathlib.Path)
    args = ap.parse_args()

    class Server(socketserver.TCPServer):
        allow_reuse_address = True
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT / "docs"))
    handler.log_message = lambda *a, **k: None
    server = Server(("127.0.0.1", 8766), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()

    def route(r):
        url = r.request.url
        if url.startswith("http://127.0.0.1"):
            return r.continue_()
        if args.pyodide and "cdn.jsdelivr.net/pyodide/" in url:
            f = args.pyodide / url.rsplit("/", 1)[1]
            if f.exists():
                return r.fulfill(status=200, body=f.read_bytes(), content_type=TYPES.get(f.suffix, "application/octet-stream"))
            return r.fulfill(status=404, body="missing")
        return r.continue_() if not args.pyodide else r.abort()

    steps, problems = [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=args.chrome, args=["--no-sandbox"]) if args.chrome else p.chromium.launch()
        page = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                   color_scheme="dark" if args.dark else "light").new_page()
        page.on("pageerror", lambda e: problems.append(f"pageerror: {e}"))
        page.route("**/*", route)

        def shot(name):
            if args.shots:
                args.shots.mkdir(parents=True, exist_ok=True)
                page.screenshot(path=str(args.shots / f"{name}{'-dark' if args.dark else ''}.png"), full_page=True)

        def expect(label, actual, wanted):
            steps.append(f"{label}: {actual}")
            if wanted not in actual:
                problems.append(f"{label}: wanted {wanted!r}, got {actual!r}")

        page.goto("http://127.0.0.1:8766/index.html")
        page.wait_for_selector('#engine[data-state="ready"]', timeout=120000)
        expect("engine", page.inner_text("#engine"), "Python 3.13")
        shot("home")
        page.click("text=Begin")
        expect("first item", page.inner_text(".tempo"), "Predict")
        page.fill("#guess", "abc def"); page.click("button[type=submit]")
        expect("unreadable", page.inner_text("#main"), "not a Python value")
        page.fill("#guess", "-4"); page.click("button[type=submit]")
        expect("predict right", page.inner_text(".verdict .word"), "Correct.")
        shot("predict")
        page.click("text=Next")
        expect("second item", page.inner_text(".tempo") + " | " + page.inner_text("h2"), "Hunt | digit_sum")
        page.fill("#experiment", "digit_sum(5)"); page.click("text=Run experiment"); page.wait_for_selector(".verdict")
        expect("experiment 1", page.inner_text(".verdict .word"), "No difference yet.")
        page.fill("#experiment", "digit_sum(-12)"); page.click("text=Run experiment"); page.wait_for_selector(".verdict.good")
        expect("experiment 2", page.inner_text(".verdict .word"), "Caught.")
        shot("hunt")
        page.fill("#note", "it never loops for negative numbers"); page.click("text=Next")
        page.fill("#guess", "-1"); page.click("button[type=submit]")
        expect("predict wrong", page.inner_text(".verdict .word"), "Not this time.")
        page.click("#home-link")
        page.click("summary")
        page.click("text=Three helpers an assistant wrote")
        page.fill("#tests", "assert dedupe([1, 1]) == [1]"); page.click("text=Run tests"); page.wait_for_selector(".verdict")
        expect("tests 1", page.inner_text(".verdict .word"), "0 of 3 caught.")
        page.fill("#tests", "assert dedupe([1]) == [2]"); page.click("text=Run tests"); page.wait_for_selector(".verdict.bad")
        expect("tests 2", page.inner_text(".verdict .word"), "fail on correct code")
        page.fill("#tests", MODEL); page.click("text=Run tests"); page.wait_for_selector(".verdict.good")
        expect("tests 3", page.inner_text(".verdict .word"), "3 of 3 caught.")
        page.click("text=Finish and show the bugs")
        shot("verify")
        page.click("text=Next")
        expect("end", page.inner_text("h2"), "1 of 1 right")
        page.click("text=Back to the title page")
        page.click("summary")
        page.click("text=Lists vs. tuples")
        expect("explain item", page.inner_text(".tempo"), "Explain")
        page.fill("#answer", "a list is mutable, a tuple is not"); page.click("text=Show a model answer")
        expect("model answer", page.inner_text("#main"), "hashable")
        shot("explain")
        page.click("text=I had the key ideas")
        page.click("text=Back to the title page")
        page.click("summary")
        page.click("text=Repair the three helpers")
        expect("write item", page.inner_text(".tempo"), "Write")
        page.click("text=Run the checks"); page.wait_for_selector(".verdict")
        expect("write starter", page.inner_text(".verdict .word"), "of 7 checks pass.")
        fixed = (ROOT / "content" / "core" / "reference" / "ai_review.py").read_text(encoding="utf-8")
        page.fill("#solution", fixed); page.click("text=Run the checks"); page.wait_for_selector(".verdict.good")
        expect("write fixed", page.inner_text(".verdict .word"), "7 of 7 checks pass.")
        shot("write")
        page.click("text=Finish and show one solution"); page.click("text=Next")
        page.click("text=Back to the title page")
        shot("home-after")
        saved = json.loads(page.evaluate("localStorage.getItem('sightread.progress.v1')"))
        expect("saved items", str(len(saved)), "6")
        page.click("text=Reset progress"); page.click("text=Keep")
        expect("reset kept", str(len(json.loads(page.evaluate("localStorage.getItem('sightread.progress.v1')")))), "6")
        page.click("text=Reset progress"); page.click("text=Erase")
        expect("reset erased", page.evaluate("localStorage.getItem('sightread.progress.v1')"), "{}")
        expect("after reset", page.inner_text(".set"), "6 new")
        expect("decks listed", str(page.locator(".opus").count() > 1), "True")
        page.click(".opus >> text=Idiomatic Python")
        expect("second deck chosen", page.inner_text('.opus[aria-current="true"]'), "Op. 2")
        page.click("summary")
        page.click("text=relu (comprehensions)")
        page.fill("#experiment", "relu([-1.0, 2.0])"); page.click("text=Run experiment"); page.wait_for_selector(".verdict.good")
        expect("second deck hunt", page.inner_text(".verdict .word"), "Caught.")
        page.click("text=Next")
        page.click("text=Back to the title page")
        expect("second deck progress", page.inner_text('.opus[aria-current="true"]'), "1 of ")
        page.reload()
        page.wait_for_selector(".opus")
        expect("deck choice kept", page.inner_text('.opus[aria-current="true"]'), "Idiomatic Python")
        shot("home-decks")
        text = page.inner_text("body")
        for stray in ("null", "undefined", "[object"):
            if stray in text:
                problems.append(f"stray text on page: {stray}")
        if page.evaluate("document.documentElement.scrollWidth > document.documentElement.clientWidth"):
            problems.append("page scrolls sideways")
        browser.close()
    server.shutdown()
    print(json.dumps({"steps": steps, "problems": problems, "ok": not problems}, indent=1))
    raise SystemExit(0 if not problems else 1)


if __name__ == "__main__":
    main()
