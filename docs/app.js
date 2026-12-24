// sightread: the page. No answer is stored here or in the deck; real Python
// (Pyodide) runs in the browser and engine.py compares outcomes.
// Progress lives only in this browser's localStorage. Nothing is sent anywhere.

const PYODIDE = "https://cdn.jsdelivr.net/pyodide/v0.29.5/full/";
const DECKS = "decks/";                    // index.json lists the decks; each deck is one file beside it
const GAPS = [0, 1, 3, 7, 14, 30];        // box -> days until an item comes back (never shown)
const NEW_PER_DAY = 6;
const KEY_PROGRESS = "sightread.progress.v1";
const KEY_DRAFTS = "sightread.drafts.v1";
const KEY_DECK = "sightread.deck.v1";
const KINDS = ["predict", "hunt", "verify", "explain", "write"];
const SKILL = {
  predict: ["Predict", "Say what a snippet leaves in result, before anything runs."],
  hunt: ["Hunt", "A function breaks its own docstring. Prove it with an experiment."],
  verify: ["Verify", "Write asserts that pass on correct code and fail on every buggy version."],
  explain: ["Explain", "Answer in your own words, then hold it against a model answer."],
  write: ["Write", "The small core worth writing from a blank page. Hidden checks judge it."],
};

const s = { decks: [], deck: null, items: [], py: null, loaded: new Set(), progress: {}, drafts: {}, call: null, engine: { state: "loading", note: "" }, queue: [], at: 0, session: null, view: "home" };

// ------------------------------------------------------------------ helpers
const $ = (id) => document.getElementById(id);

function el(tag, props = {}, ...kids) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(props)) {
    if (value === null || value === undefined || value === false) continue;
    if (key === "class") node.className = value;
    else if (key === "text") node.textContent = value;
    else if (key.startsWith("on")) node.addEventListener(key.slice(2), value);
    else node.setAttribute(key, value === true ? "" : value);
  }
  for (const kid of kids.flat(Infinity)) {
    if (kid === null || kid === undefined || kid === false) continue;
    node.append(kid.nodeType ? kid : document.createTextNode(String(kid)));
  }
  return node;
}

const put = (node, ...kids) => node.replaceChildren(...kids.flat(Infinity).filter(Boolean));
const show = (...kids) => { document.body.dataset.view = s.view; put($("main"), ...kids); window.scrollTo(0, 0); };
const decode = (b64) => new TextDecoder().decode(Uint8Array.from(atob(b64), (c) => c.charCodeAt(0)));
const day = (t = new Date()) => t.toLocaleDateString("sv-SE");
const dayAfter = (n) => { const t = new Date(); t.setDate(t.getDate() + n); return day(t); };
const pause = (ms) => new Promise((done) => setTimeout(done, ms));

function load(key, fallback) {
  try { const raw = localStorage.getItem(key); return raw ? JSON.parse(raw) : fallback; } catch { return fallback; }
}
function save(key, value) {
  try { localStorage.setItem(key, JSON.stringify(value)); } catch { /* storage unavailable: keep going in memory */ }
}

function score(code, { numbered = true } = {}) {
  const box = el("div", { class: "score" + (numbered ? " numbered" : ""), tabindex: "0", role: "region", "aria-label": "Code" });
  for (const line of code.split("\n")) box.append(el("span", { class: "ln", text: line === "" ? " " : line }));
  return box;
}

function diffView(hunks) {
  return el("div", { class: "stack" }, hunks.map((hunk) => {
    const box = el("div", { class: "score", tabindex: "0", role: "region", "aria-label": "Difference" });
    const line = (kind, text) => box.append(el("span", { class: "ln " + kind }, el("span", { class: "tag", text: kind }), text));
    if (hunk.buggy.length) hunk.buggy.forEach((t) => line("buggy", t)); else line("buggy", "(this line is missing)");
    if (hunk.correct.length) hunk.correct.forEach((t) => line("correct", t)); else line("correct", "(this line should not exist)");
    return box;
  }));
}

function outcomeText(o) {
  let text;
  if (o.kind === "value") text = `${o.repr}   (${o.type})`;
  else if (o.kind === "error") text = `${o.error}: ${o.message}`;
  else if (o.kind === "timeout") text = "did not finish (endless loop?)";
  else text = "(no value)";
  return o.stdout ? `${text}\nprinted: ${o.stdout.trimEnd()}` : text;
}

// Prose with `inline code`: the parts between backticks become <code>.
const prose = (text, cls) => el("p", { class: cls }, text.split("`").map((part, i) => (i % 2 ? el("code", { text: part }) : part)));
const verdict = (tone, word, ...kids) => el("div", { class: "verdict " + tone }, el("span", { class: "word", text: word }), kids);
const notes = (filled, total = 5) => el("span", { class: "notes", role: "img", "aria-label": `strength ${filled} of ${total}` },
  Array.from({ length: total }, (_, i) => el("i", { class: i < filled ? "on" : "" })));

// ------------------------------------------------------------------ progress
function grade(item, ok, detail = {}) {
  const before = s.progress[item.id];
  const box = ok ? Math.min(((before && before.box) || 0) + 1, GAPS.length - 1) : 0;
  const record = { box, due: dayAfter(ok ? GAPS[box] : 1), tries: ((before && before.tries) || 0) + 1,
    right: ((before && before.right) || 0) + (ok ? 1 : 0), first: (before && before.first) || day(), last: { ok, ...detail } };
  if (before && before.note) record.note = before.note;
  s.progress[item.id] = record;
  save(KEY_PROGRESS, s.progress);
  if (s.session) {
    s.session.done += 1;
    if (ok) s.session.right += 1;
    else if (!s.session.again.has(item.id)) { s.session.again.add(item.id); s.queue.push(item); }
  }
}

function keepNote(item, text) {
  const record = s.progress[item.id];
  if (!record || !text.trim()) return;
  record.note = text.trim().slice(0, 600);
  save(KEY_PROGRESS, s.progress);
}

function draft(id, text) {
  s.drafts[id] = text;
  clearTimeout(draft.timer);
  draft.timer = setTimeout(() => save(KEY_DRAFTS, s.drafts), 400);
}

// ------------------------------------------------------------------ engine
function engineBadge() {
  const badge = $("engine");
  badge.dataset.state = s.engine.state;
  badge.textContent = s.engine.state === "ready" ? `Python ${s.engine.python}` : s.engine.state === "failed" ? "Python unavailable" : "loading Python";
  badge.title = s.engine.note;
}

async function startEngine() {
  try {
    if (typeof globalThis.loadPyodide !== "function") throw new Error("The Python runtime script did not load.");
    const py = await Promise.race([globalThis.loadPyodide({ indexURL: PYODIDE }),
      new Promise((_, no) => setTimeout(() => no(new Error("The Python runtime did not finish loading.")), 90000))]);
    const source = await fetch("engine.py");
    if (!source.ok) throw new Error("engine.py could not be fetched.");
    py.FS.writeFile("engine.py", await source.text());
    const engine = py.pyimport("engine");
    const call = (name, args = {}) => JSON.parse(engine.call(name, JSON.stringify(args)));
    // Self-test with known answers; the engine only counts as ready if all three hold.
    const hunt = s.items.find((i) => i.kind === "hunt");
    const a = call("predict", { code: "result = 7 // -2", text: "-4" }).status;
    const b = call("compare", { reference: decode(hunt.reference), mutant: decode(hunt.mutant), cell: decode(hunt.witness) }).status;
    const c = call("compare", { reference: decode(hunt.reference), mutant: decode(hunt.reference), cell: decode(hunt.witness) }).status;
    if (a !== "correct" || b !== "caught" || c !== "same") throw new Error(`Engine self-test failed (${a}, ${b}, ${c}).`);
    const id = call("identity");
    s.py = py;
    await loadPackages();
    s.call = call;
    s.engine = { state: "ready", python: id.python, note: `Pyodide ${py.version}, ${id.engine}` };
  } catch (err) {
    s.engine = { state: "failed", note: String((err && err.message) || err) };
  }
  engineBadge();
  document.dispatchEvent(new CustomEvent("engine"));
}

// Some decks need a library (NumPy). It is fetched the first time one of their exercises is opened.
const missingPackages = () => [...new Set(s.queue.flatMap((item) => s.decks.find((d) => d.deck === item.id.split("/")[0]).packages || []))]
  .filter((name) => !s.loaded.has(name));

async function loadPackages() {
  for (let missing = missingPackages(); missing.length; missing = missingPackages()) {
    await s.py.loadPackage(missing);
    missing.forEach((name) => s.loaded.add(name));
  }
}

async function wantPackages() {
  if (s.engine.state !== "ready" || !missingPackages().length) return;   // while Python itself is loading, startEngine does this
  const ready = s.engine;
  s.engine = { state: "loading", note: `loading ${missingPackages().join(", ")}` };
  engineBadge();
  try {
    await loadPackages();
    s.engine = ready;
  } catch (err) {
    s.engine = { state: "failed", note: "A library this deck needs could not be loaded." };
  }
  engineBadge();
  document.dispatchEvent(new CustomEvent("engine"));
}

// Keep a button disabled until Python is ready.
function needsEngine(button, label) {
  const sync = () => {
    button.disabled = s.engine.state !== "ready";
    button.textContent = s.engine.state === "ready" ? label : s.engine.state === "failed" ? "Python unavailable" : "Loading Python";
  };
  sync();
  if (s.engine.state === "loading") document.addEventListener("engine", sync, { once: true });
}

// ------------------------------------------------------------------ queue
function lessonOrder() {
  const of = (kind) => s.deck.items.filter((i) => i.kind === kind);
  const [p, h, v, e, w] = KINDS.map(of);
  const order = [];
  let told = 0;
  for (let i = 0; i < Math.max(p.length, h.length); i++) {
    if (p[i]) order.push(p[i]);
    if (h[i]) order.push(h[i]);
    if (i % 3 === 2 && e[told]) order.push(e[told++]);
    if (i === 5 && v[0]) order.push(v[0]);
  }
  return order.concat(e.slice(told), v.slice(1), w);
}

function todaysSet() {
  const today = day();
  const review = s.items.filter((i) => s.progress[i.id] && s.progress[i.id].due <= today)
    .sort((a, b) => s.progress[a.id].due.localeCompare(s.progress[b.id].due));
  const startedToday = Object.values(s.progress).filter((r) => r.first === today).length;
  const unseen = lessonOrder().filter((i) => !s.progress[i.id]);
  return { review, fresh: unseen.slice(0, Math.max(0, NEW_PER_DAY - startedToday)), unseen };
}

function begin(list) {
  s.queue = list.slice();
  s.at = 0;
  s.session = { done: 0, right: 0, again: new Set() };
  wantPackages();
  next();
}

function next() {
  if (s.at >= s.queue.length) return finished();
  const item = s.queue[s.at++];
  s.view = "item";
  ({ predict: predictView, hunt: huntView, verify: verifyView, explain: explainView, write: writeView })[item.kind](item);
}

const heading = (item) => el("div", { class: "row between" },
  el("span", { class: "tempo", text: SKILL[item.kind][0] }),
  s.queue.length > 1 ? el("span", { class: "count", text: `${s.at} of ${s.queue.length}` }) : null);

function codeField(tag, id, placeholder) {
  const field = el(tag, { id, type: tag === "input" ? "text" : null, autocomplete: "off", autocapitalize: "off", autocorrect: "off", spellcheck: "false", placeholder });
  if (tag === "textarea") codeKeys(field);
  return field;
}

// Tab inserts four spaces; Enter keeps the indentation and adds a level after a colon.
function codeKeys(field) {
  field.addEventListener("keydown", (e) => {
    if (e.isComposing || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.key !== "Tab" && e.key !== "Enter") return;
    const { selectionStart: a, selectionEnd: b, value } = field;
    let insert = "    ";
    if (e.key === "Enter") {
      const line = value.slice(value.lastIndexOf("\n", a - 1) + 1, a);
      insert = "\n" + line.match(/^[ \t]*/)[0] + (line.trimEnd().endsWith(":") ? "    " : "");
    } else if (e.shiftKey) return;
    e.preventDefault();
    field.setRangeText(insert, a, b, "end");
    field.dispatchEvent(new Event("input", { bubbles: true }));
  });
}

function onModEnter(field, button) {
  field.addEventListener("keydown", (e) => { if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) { e.preventDefault(); button.click(); } });
}

// ------------------------------------------------------------------ predict
function predictView(item) {
  const field = codeField("input", "guess", "[1, 2]");
  field.value = s.drafts[item.id] || "";
  field.addEventListener("input", () => draft(item.id, field.value));
  const check = el("button", { class: "btn", type: "submit" });
  needsEngine(check, "Check");
  const result = el("div", { class: "stack", "aria-live": "polite" });
  const form = el("form", { class: "stack" },
    el("label", { for: "guess" }, "Your prediction",
      el("span", { class: "hint", text: "Write a Python value: 3, 2.0, [1, 2], 'abc', True. If it raises, name the exception: TypeError" })),
    el("div", { class: "answer" }, el("span", { text: "result =" }), field),
    el("div", { class: "row" }, check));
  let graded = false;
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!s.call || graded) return;
    const r = s.call("predict", { code: item.code, text: field.value });
    if (r.status !== "correct" && r.status !== "wrong") {
      put(result, el("p", { class: "quiet", text: r.status === "unreadable" ? "That is not a Python value yet. Strings need quotes; an exception is just its name." : `Engine error: ${r.message || r.status}` }));
      return;
    }
    graded = true;
    const ok = r.status === "correct";
    grade(item, ok, { guess: field.value.trim().slice(0, 200) });
    draft(item.id, "");
    field.disabled = true;
    check.remove();
    const actual = r.actual_type === "exception" ? `${r.actual}${r.actual_message ? ": " + r.actual_message : ""}` : `${r.actual}   (${r.actual_type})`;
    const go = el("button", { class: "btn", type: "button", text: "Next", onclick: next });
    put(result, verdict(ok ? "good" : "bad", ok ? "Correct." : r.near ? "Right value, wrong type." : "Not this time.",
      ok ? null : el("div", { class: "stack" }, el("h3", { text: "Python says" }), el("pre", { class: "out", text: actual })),
      prose(item.why)), el("div", { class: "row" }, go));
    go.focus();
  });
  show(heading(item), el("h2", { text: "What does result hold after this runs?" }), score(item.code), form, result);
}

// ------------------------------------------------------------------ hunt
function huntView(item) {
  const reference = decode(item.reference), mutant = decode(item.mutant);
  let runs = 0, over = false;
  const field = codeField("textarea", "experiment", `${item.function.split(",")[0]}(...)`);
  field.value = s.drafts[item.id] || "";
  field.addEventListener("input", () => draft(item.id, field.value));
  const run = el("button", { class: "btn", type: "button" });
  needsEngine(run, "Run experiment");
  onModEnter(field, run);
  const giveUp = el("button", { class: "link", type: "button", text: "Show me a proof" });
  const result = el("div", { class: "stack", "aria-live": "polite" });
  const reveal = el("div", { class: "stack" });

  const close = (ok, proof) => {
    if (over) return;
    over = true;
    grade(item, ok, { experiments: runs, proof: (proof || "").slice(0, 400) });
    draft(item.id, "");
    run.remove();
    giveUp.remove();
    field.disabled = true;
    const note = codeField("input", "note", "it never loops for negative numbers");
    const go = el("button", { class: "btn", type: "button", text: "Next", onclick: () => { keepNote(item, note.value); next(); } });
    put(reveal, el("h3", { text: "The difference" }), diffView(item.diff),
      ok ? null : el("div", { class: "stack" }, el("h3", { text: "One experiment that proves it" }), score(decode(item.witness), { numbered: false })),
      el("label", { for: "note" }, "In one sentence, what was wrong?", el("span", { class: "hint", text: "Optional. Saying it in your own words is what makes it stick." })),
      note, el("div", { class: "row" }, go));
    go.focus();
  };

  run.addEventListener("click", async () => {
    if (!s.call || over || !field.value.trim()) return;
    run.disabled = true;
    await pause(20);
    const r = s.call("compare", { reference, mutant, cell: field.value });
    runs += 1;
    run.disabled = false;
    let out;
    if (r.status === "caught") {
      out = verdict("good", "Caught.", el("p", { text: "The two versions disagree on your experiment." }),
        el("div", { class: "pair" },
          el("div", {}, el("h3", { text: "Correct version" }), el("pre", { class: "out", text: outcomeText(r.reference) })),
          el("div", {}, el("h3", { text: "This version" }), el("pre", { class: "out", text: outcomeText(r.mutant) }))));
    } else if (r.status === "same") {
      out = verdict("plain", "No difference yet.", el("p", { text: "Both versions give the same outcome, so this experiment does not show the bug." }),
        el("pre", { class: "out", text: outcomeText(r.reference) }));
    } else {
      const why = { flaky: "This experiment gives a different outcome every time it runs (randomness, clocks). Pin it down first; it cannot count as proof.",
        empty: "The experiment produced nothing to compare. End with an expression, or assign to result.",
        syntax: `Syntax error: ${r.message}`,
        timeout: "The experiment does not finish even on the correct version. Try a smaller input." }[r.status] || `Engine error: ${r.message || r.status}`;
      out = el("p", { class: "quiet", text: why });
    }
    put(result, el("span", { class: "count", text: `Experiment ${runs}` }), out);
    if (r.status === "caught") close(true, field.value);
  });
  giveUp.addEventListener("click", () => close(false, ""));

  const others = item.others.length ? el("details", {}, el("summary", { text: "Other names in this module" }),
    score(item.others.map((o) => o.signature + (o.summary ? "\n    # " + o.summary : "")).join("\n"), { numbered: false })) : null;
  show(heading(item), el("h2", { text: `${item.function} breaks its own docstring. Where?` }),
    el("p", { text: "The docstring is the specification. Write an experiment on which this version and the correct one disagree. End with an expression, or assign to result." }),
    item.uses_files ? el("p", { class: "quiet small", text: "Need a file? Use a relative path. Every run starts in an empty folder." }) : null,
    score(item.code), others,
    el("label", { for: "experiment" }, "Your experiment"), field,
    el("div", { class: "row" }, run, giveUp), result, reveal);
}

// ------------------------------------------------------------------ verify
function verifyView(item) {
  const reference = decode(item.reference);
  const versions = Object.fromEntries(Object.entries(item.versions).map(([k, v]) => [k, decode(v)]));
  const names = Object.keys(versions).sort();
  let runs = 0, over = false, best = [];
  const field = codeField("textarea", "tests", "assert ...(...) == ...");
  field.style.minHeight = "11rem";
  field.value = s.drafts[item.id] || "";
  field.addEventListener("input", () => draft(item.id, field.value));
  const run = el("button", { class: "btn", type: "button" });
  needsEngine(run, "Run tests");
  onModEnter(field, run);
  const finish = el("button", { class: "link", type: "button", text: "Finish and show the bugs" });
  const result = el("div", { class: "stack", "aria-live": "polite" });
  const reveal = el("div", { class: "stack" });

  run.addEventListener("click", async () => {
    if (!s.call || over || !field.value.trim()) return;
    run.disabled = true;
    await pause(20);
    const r = s.call("run_tests", { reference, versions, tests: field.value });
    runs += 1;
    run.disabled = false;
    let out;
    if (r.status === "ok") {
      best = r.killed;
      const all = r.survived.length === 0;
      out = verdict(all ? "good" : "plain", `${r.killed.length} of ${names.length} caught.`,
        el("div", { class: "chips" }, names.map((n) => el("span", { class: r.killed.includes(n) ? "killed" : "survived", text: `${item.labels[n]}: ${r.killed.includes(n) ? "caught" : "survived"}` }))),
        all ? null : el("p", { text: "Every survivor is a sentence of the specification you have not tested yet." }));
    } else if (r.status === "reference_failed") {
      out = verdict("bad", "Your tests fail on correct code.",
        el("pre", { class: "out", text: `line ${r.reference.line}: ${r.reference.error}${r.reference.message ? ": " + r.reference.message : ""}` }),
        el("p", { text: "Read the specification again: a test expects something it does not promise." }));
    } else {
      out = el("p", { class: "quiet", text: { no_assert: "There is no assert yet. State each expectation with assert.", syntax: `Syntax error: ${r.message}` }[r.status] || `Engine error: ${r.message || r.status}` });
    }
    put(result, el("span", { class: "count", text: `Run ${runs}` }), out);
  });

  finish.addEventListener("click", () => {
    if (over) return;
    over = true;
    const ok = best.length === names.length;
    grade(item, ok, { runs, caught: best.length, of: names.length, tests: field.value.slice(0, 1500) });
    if (ok) draft(item.id, "");
    run.remove();
    finish.remove();
    field.disabled = true;
    put(reveal, names.map((n) => el("div", { class: "stack" },
      el("div", { class: "row" }, el("h3", { text: item.labels[n] }), el("span", { class: "chips" }, el("span", { class: best.includes(n) ? "killed" : "survived", text: best.includes(n) ? "caught" : "survived" }))),
      diffView(item.diff[n]))), el("div", { class: "row" }, el("button", { class: "btn", type: "button", text: "Next", onclick: next })));
  });

  show(heading(item), el("h2", { text: item.title }), el("p", { text: item.instructions }),
    item.spec ? el("pre", { class: "out", text: item.spec }) : null,
    item.visible ? score(item.visible) : null,
    el("label", { for: "tests" }, "Your tests", el("span", { class: "hint", text: "Plain assert lines. The functions are already defined; no import needed." })), field,
    el("div", { class: "row" }, run, finish), result, reveal);
}

// ------------------------------------------------------------------ explain
// A model answer is prose with fenced code: ``` blocks become code, the rest paragraphs.
function answerView(text) {
  return el("div", { class: "stack" }, text.split("```").map((part, i) => {
    if (i % 2) return score(part.replace(/^[a-z]*\n/, "").trimEnd(), { numbered: false });
    return part.split(/\n\s*\n/).map((para) => para.trim()).filter(Boolean).map((para) => prose(para.replace(/\s*\n\s*/g, " ")));
  }));
}

function explainView(item) {
  const field = el("textarea", { id: "answer", placeholder: "Say it out loud, or write it here." });
  field.value = s.drafts[item.id] || "";
  field.addEventListener("input", () => draft(item.id, field.value));
  const reveal = el("div", { class: "stack" });
  const showIt = el("button", { class: "btn", type: "button", text: "Show a model answer" });
  const mark = (ok) => { grade(item, ok, { answer: field.value.trim().slice(0, 1500) }); draft(item.id, ""); next(); };
  showIt.addEventListener("click", () => {
    showIt.remove();
    field.disabled = true;
    const yes = el("button", { class: "btn", type: "button", text: "I had the key ideas", onclick: () => mark(true) });
    put(reveal, el("h3", { text: "A model answer" }), answerView(item.answer),
      el("p", { class: "quiet small", text: "It is not a script to memorise. Check whether your answer carried the same ideas." }),
      el("div", { class: "row" }, yes, el("button", { class: "link", type: "button", text: "I missed something", onclick: () => mark(false) })));
    yes.focus();
  });
  show(heading(item), el("h2", {}, Array.from(prose(item.question).childNodes)), el("label", { for: "answer" }, "Your answer",
    el("span", { class: "hint", text: "Nothing checks this but you. Answer first, then look." })), field,
    el("div", { class: "row" }, showIt), reveal);
}

// ------------------------------------------------------------------ write
function writeView(item) {
  const checks = item.checks.map((c) => [c.name, decode(c.code)]);
  let runs = 0, over = false, allPassed = false;
  const field = codeField("textarea", "solution", "");
  field.style.minHeight = "20rem";
  field.value = s.drafts[item.id] || item.starter;
  field.addEventListener("input", () => draft(item.id, field.value));
  const run = el("button", { class: "btn", type: "button" });
  needsEngine(run, "Run the checks");
  onModEnter(field, run);
  const finish = el("button", { class: "link", type: "button", text: "Finish and show one solution" });
  const restart = el("button", { class: "link", type: "button", text: "Start over", onclick: () => { field.value = item.starter; draft(item.id, item.starter); } });
  const result = el("div", { class: "stack", "aria-live": "polite" });
  const reveal = el("div", { class: "stack" });

  run.addEventListener("click", async () => {
    if (!s.call || over || !field.value.trim()) return;
    run.disabled = true;
    await pause(20);
    const r = s.call("write", { solution: field.value, checks, prelude: item.prelude });
    runs += 1;
    run.disabled = false;
    let out;
    if (r.status === "ok") {
      allPassed = r.passed === r.total;
      out = verdict(allPassed ? "good" : "plain", `${r.passed} of ${r.total} checks pass.`,
        el("div", { class: "checks" }, r.results.map((c) => el("div", { class: c.passed ? "pass" : "fail" },
          el("span", { text: (c.passed ? "pass  " : "fail  ") + c.name }),
          c.passed || !c.error || c.error === "AssertionError" && !c.message ? null : el("span", { class: "why", text: `${c.error}${c.message ? ": " + c.message : ""}` })))));
    } else if (r.status === "syntax") {
      out = el("p", { class: "quiet", text: `Syntax error: ${r.message}` });
    } else if (r.status === "crashed") {
      out = verdict("bad", "Your module fails while loading.", el("pre", { class: "out", text: `${r.error}${r.message ? ": " + r.message : ""}` }));
    } else {
      out = el("p", { class: "quiet", text: `Engine error: ${r.message || r.status}` });
    }
    put(result, el("span", { class: "count", text: `Run ${runs}` }), out);
  });

  finish.addEventListener("click", () => {
    if (over) return;
    over = true;
    grade(item, allPassed, { runs });
    run.remove();
    finish.remove();
    restart.remove();
    field.disabled = true;
    put(reveal, el("h3", { text: "One way to write it" }), score(decode(item.reference).trimEnd()),
      el("div", { class: "row" }, el("button", { class: "btn", type: "button", text: "Next", onclick: next })));
  });

  show(heading(item), el("h2", { text: item.title }), el("p", { text: item.instructions }),
    item.spec ? el("pre", { class: "out", text: item.spec }) : null,
    el("label", { for: "solution" }, "Your code", el("span", { class: "hint", text: "It is kept in this browser as you type." })), field,
    el("div", { class: "row" }, run, finish, restart), result, reveal);
}

// ------------------------------------------------------------------ home
function itemName(item) {
  if (item.kind === "predict") return item.topic;
  if (item.kind === "hunt") return `${item.function} (${item.exercise.toLowerCase()})`;
  if (item.kind === "explain") return item.question.replace(/`/g, "");
  return item.title;
}

function saveToFile() {
  const blob = new Blob([JSON.stringify({ app: "sightread", decks: s.decks.map((d) => d.version), progress: s.progress }, null, 1)], { type: "application/json" });
  const link = el("a", { href: URL.createObjectURL(blob), download: "sightread-progress.json" });
  document.body.append(link);
  link.click();
  link.remove();
}

function loadFromFile(file, status) {
  file.text().then((raw) => {
    const data = JSON.parse(raw);
    if (!data || data.app !== "sightread" || typeof data.progress !== "object") throw new Error("not a sightread file");
    s.progress = data.progress;
    save(KEY_PROGRESS, s.progress);
    home();
  }).catch(() => { status.textContent = "That file is not a sightread progress file."; });
}

function home() {
  s.view = "home";
  s.queue = [];
  s.session = null;
  const { review, fresh, unseen } = todaysSet();
  const size = review.length + fresh.length;
  const firstVisit = Object.keys(s.progress).length === 0;
  const start = el("button", { class: "btn", type: "button", text: size ? (firstVisit ? "Begin" : "Continue") : "Nothing due", disabled: !size, onclick: () => begin(review.concat(fresh)) });
  const seenIn = (deck) => deck.items.filter((i) => s.progress[i.id]).length;
  const nextDeck = s.decks.find((d) => seenIn(d) < d.items.length);
  const more = size ? null
    : unseen.length ? el("button", { class: "link", type: "button", text: "Take four new ones anyway", onclick: () => begin(unseen.slice(0, 4)) })
    : nextDeck ? el("button", { class: "link", type: "button", text: `Open Op. ${s.decks.indexOf(nextDeck) + 1}, ${nextDeck.title}`, onclick: () => openDeck(nextDeck) }) : null;

  const title = el("section", { class: "title" }, el("h1", { text: "sightread" }),
    el("p", { class: "sub", text: "Sight-reading practice for Python" }));
  const opus = el("nav", { class: "opera", "aria-label": "Decks" }, s.decks.map((deck, i) =>
    el("button", { class: "opus", type: "button", "aria-current": deck === s.deck ? "true" : "false", onclick: () => openDeck(deck) },
      el("span", { text: `Op. ${i + 1}` }), el("span", { class: "name", text: deck.title }),
      el("span", { class: "count", text: `${seenIn(deck)} of ${deck.items.length}` }))));
  const pitch = el("p", { class: "lede", text: "When machines write the code, reading it is the job. Musicians train that with sight-reading: play the page correctly the first time you see it. Here the page is Python. Nothing is multiple choice and there is no answer key. Real Python runs in your browser and settles every answer." });
  const set = el("section", { class: "set" },
    el("span", { class: "size", text: size ? `${review.length ? review.length + " to review, " : ""}${fresh.length} new` : "You are done for now" }),
    el("div", { class: "row" }, start, more),
    s.engine.state === "failed" ? el("p", { class: "small", style: "color: var(--red); flex-basis: 100%", text: `Python could not start: ${s.engine.note} Check your connection and reload the page.` }) : null);

  const skills = el("section", {}, KINDS.map((kind) => {
    const all = s.deck.items.filter((i) => i.kind === kind);
    if (!all.length) return null;
    const seen = all.filter((i) => s.progress[i.id]).length;
    const fluent = all.filter((i) => s.progress[i.id] && s.progress[i.id].box >= 3).length;
    return el("div", { class: "skill" }, el("span", { class: "tempo", text: SKILL[kind][0] }),
      el("span", { class: "count", text: `${seen} of ${all.length} seen${fluent ? `, ${fluent} fluent` : ""}` }),
      el("p", { text: SKILL[kind][1] }));
  }));

  const list = el("details", {}, el("summary", { text: `All ${s.deck.items.length} exercises in ${s.deck.title}` }));
  for (const kind of KINDS) {
    const ofKind = s.deck.items.filter((i) => i.kind === kind);
    if (ofKind.length) list.append(el("div", { class: "group", text: SKILL[kind][0] }));
    for (const item of ofKind) {
      const record = s.progress[item.id];
      list.append(el("button", { class: "item", type: "button", onclick: () => begin([item]) }, el("span", { text: itemName(item) }),
        el("span", {}, record && record.due <= day() ? el("span", { class: "due", text: "due" }) : null, notes(record ? record.box : 0))));
    }
  }

  const status = el("span", {});
  const reset = el("span", {});
  const askReset = () => put(reset, "Erase all progress in this browser? ",
    el("button", { class: "link", type: "button", text: "Erase", onclick: () => { s.progress = {}; s.drafts = {}; save(KEY_PROGRESS, s.progress); save(KEY_DRAFTS, s.drafts); home(); } }), " ",
    el("button", { class: "link", type: "button", text: "Keep", onclick: () => put(reset, resetLink()) }));
  const resetLink = () => el("button", { class: "link", type: "button", text: "Reset progress", onclick: askReset });
  put(reset, resetLink());
  const picker = el("input", { type: "file", accept: "application/json", hidden: true, onchange: (e) => e.target.files[0] && loadFromFile(e.target.files[0], status) });
  const repo = /\.github\.io$/.test(location.hostname) ? `https://github.com/${location.hostname.split(".")[0]}/${location.pathname.split("/")[1]}` : null;
  const foot = el("footer", {}, el("hr", { class: "rule" }),
    el("p", { text: "Your progress stays in this browser. No account, no tracking, nothing is uploaded." }),
    el("div", { class: "row" },
      el("button", { class: "link", type: "button", text: "Save progress to a file", onclick: saveToFile }),
      el("button", { class: "link", type: "button", text: "Load progress from a file", onclick: () => picker.click() }), picker,
      Object.keys(s.progress).length ? reset : null,
      repo ? el("a", { href: repo, text: "Source and how it works" }) : null), status,
    el("p", { class: "small", text: `Deck ${s.deck.version}. ${s.engine.state === "ready" ? `Python ${s.engine.python}, ${s.engine.note}.` : ""}` }));
  show(title, opus, pitch, set, skills, list, foot);
}

function openDeck(deck) {
  s.deck = deck;
  save(KEY_DECK, deck.deck);
  home();
}

function finished() {
  const done = s.session || { done: 0, right: 0 };
  s.view = "end";
  show(el("span", { class: "tempo", text: "Fine" }), el("h2", { text: `${done.right} of ${done.done} right on the first try.` }),
    el("p", { text: "What you missed comes back soon. What you got right comes back later, and later again." }),
    el("div", { class: "row" }, el("button", { class: "btn", type: "button", text: "Back to the title page", onclick: home })));
}

// ------------------------------------------------------------------ start
async function main() {
  s.progress = load(KEY_PROGRESS, {});
  s.drafts = load(KEY_DRAFTS, {});
  $("home-link").addEventListener("click", (event) => { if (s.deck) { event.preventDefault(); home(); } });
  try {
    const get = async (file) => {
      const response = await fetch(DECKS + file);
      if (!response.ok) throw new Error(String(response.status));
      return response.json();
    };
    s.decks = await Promise.all((await get("index.json")).map((entry) => get(`${entry.deck}.json`)));
    s.items = s.decks.flatMap((deck) => deck.items);
    // New exercises come from one deck at a time: the one chosen last, else the first with something unseen.
    s.deck = s.decks.find((d) => d.deck === load(KEY_DECK, null))
      || s.decks.find((d) => d.items.some((i) => !s.progress[i.id])) || s.decks[0];
  } catch (err) {
    show(el("p", { class: "lede", text: "The decks could not be loaded. Check your connection and reload the page." }));
    return;
  }
  document.addEventListener("engine", () => { if (s.view === "home") home(); });
  home();
  startEngine();
}

main();
