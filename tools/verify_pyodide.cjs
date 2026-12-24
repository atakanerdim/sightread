// Run tools/verify.py inside Pyodide, the Python that runs in the reader's browser.
//   npm install pyodide@0.29.5 && node tools/verify_pyodide.cjs core
const fs = require("fs");
const path = require("path");
const root = path.resolve(__dirname, "..");
const deck = process.argv[2] || "core";
const { loadPyodide } = require("pyodide");

(async () => {
  const py = await loadPyodide();
  const copy = (rel) => {
    const target = "/repo/" + rel;
    py.FS.mkdirTree(path.posix.dirname(target));
    py.FS.writeFile(target, fs.readFileSync(path.join(root, rel)));
  };
  ["docs/engine.py", `docs/decks/${deck}.json`, `content/${deck}/deck.py`, "tools/verify.py"].forEach(copy);
  const out = py.runPython(`
import json, sys
sys.path.insert(0, "/repo/tools")
import verify
json.dumps(verify.main(${JSON.stringify(deck)}, root="/repo"))
`);
  const summary = JSON.parse(out);
  summary.pyodide = py.version;
  console.log(JSON.stringify(summary, null, 1));
  process.exit(summary.ok ? 0 : 1);
})().catch((err) => { console.error(err); process.exit(2); });
