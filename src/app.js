// WEEKS and DAYS come from data.js. BOOT says which page this is and how to reach the site root.
const root = BOOT.root, url = d => root + d.url;
const KEY = "fintech-pm-progress-v1", THEME = "fintech-pm-theme";
const INTERVALS = [1, 3, 7, 21]; // days until the next review after each correct recall
const RATES = [["good","Got it","g"],["part","Partly","m"],["miss","Missed it","b"]];
const $ = id => document.getElementById(id);
const el = (tag, props = {}, ...kids) => { const n = Object.assign(document.createElement(tag), props); n.append(...kids); return n; };
const read = k => { try { return localStorage.getItem(k); } catch (e) { return null; } };
const write = (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} };
let state = {};
try { state = JSON.parse(read(KEY)) || {}; } catch (e) {}

const day = (offset = 0) => { const d = new Date(); d.setDate(d.getDate() + offset);
  return [d.getFullYear(), d.getMonth() + 1, d.getDate()].map(n => String(n).padStart(2, "0")).join("-"); };
const questions = () => DAYS.flatMap(d => d.qa.map((x, i) => ({ d, x, i, id: d.day + "." + i })));
const terms = () => [...new Map(DAYS.flatMap(d => d.terms.map(t => [t.term.toLowerCase(), { ...t, d, id: "t:" + t.term.toLowerCase() }]))).values()];
const isDue = id => { const s = state[id]; return !!s?.rate && s.due !== null && (s.due || day()) <= day(); };
const shuffle = a => a.map(v => [Math.random(), v]).sort((x, y) => x[0] - y[0]).map(v => v[1]);

// Spaced repetition. Rating twice on the same day replaces the first rating.
function rate(id, value) {
  const s = state[id] || (state[id] = {});
  if (s.on !== day()) { s.base = s.stage || 0; s.early = !!s.due && s.due > day(); s.was = s.due; s.on = day(); }
  s.rate = value;
  if (value !== "good") { s.stage = 0; s.due = day(1); }
  else if (s.early) { s.stage = s.base; s.due = s.was; }            // practising early does not advance
  else if (s.base >= INTERVALS.length) { s.stage = s.base; s.due = null; } // mastered
  else { s.stage = s.base + 1; s.due = day(INTERVALS[s.base]); }
  save();
}
function save() { write(KEY, JSON.stringify(state)); stats(); nav(); }

function stats() {
  const items = questions(), done = items.filter(q => state[q.id]?.rate).length;
  const good = items.filter(q => state[q.id]?.rate === "good").length;
  const stat = (n, text) => el("span", {}, el("strong", { textContent: n }), " " + text);
  $("stats").replaceChildren(stat(`${done} of ${items.length}`, "answered"), stat(good, "solid"));
  $("fill").style.width = (items.length ? 100 * done / items.length : 0) + "%";
}

// Lessons, flashcards, the glossary and About have their own URLs. Interview mode and the map share the home page.
const HOME_VIEWS = ["#interview", "#map"];
const route = () => BOOT.page === "glossary" ? "#glossary" : BOOT.page === "about" ? "#about" : BOOT.page === "flashcards" ? "#cards"
  : DAYS.find(d => "day-" + d.day === BOOT.page)
  || (HOME_VIEWS.includes(location.hash) ? location.hash : "#map");
const old = /^#day-(\d+)$/.exec(location.hash);   // bookmarks from the single-page version
if (BOOT.page === "home" && location.hash === "#cards") location.replace(root + "flashcards/");   // old flashcards link
if (old && BOOT.page === "home" && DAYS.some(d => d.day === +old[1])) location.replace(url(DAYS.find(d => d.day === +old[1])));

function nav() {
  const now = route(), onLesson = typeof now !== "string";
  const link = (href, on, className, ...kids) => { const a = el("a", { href, className }, ...kids); if (on) a.setAttribute("aria-current", "page"); return a; };
  $("tabs").replaceChildren(
    link(root || "#map", now === "#map", "", "12-week map"),
    link(url(onLesson ? now : DAYS[DAYS.length - 1]), onLesson, "", "Lessons"),
    link(root + "flashcards/", now === "#cards", "", "Flashcards"),
    link(root + "glossary/", now === "#glossary", "", "Glossary"),
    link(root + "#interview", now === "#interview", "", "Interview mode"),
    link(root + "about/", now === "#about", "", "About"));
  const rail = [];
  let week;
  for (const d of DAYS) {
    if (d.week !== week) { week = d.week; rail.push(el("div", { className: "group", textContent: `Week ${week}: ${d.theme}` })); }
    const done = d.qa.every((_, i) => state[d.day + "." + i]?.rate);
    const a = link(url(d), now === d, done ? "done" : "",
      el("span", { className: "n", textContent: done ? "✓" : d.day }), el("span", { className: "t", textContent: d.title }));
    a.setAttribute("aria-label", `Day ${d.day}: ${d.title}${done ? " (answered)" : ""}`);
    rail.push(a);
  }
  $("nav").replaceChildren(...rail);
}

// mode: "day" keeps what you typed; "review" and "interview" start blank so you recall from memory.
// label: a question number on lesson pages, otherwise where the question comes from.
function card({ x, id }, label, mode, onReveal) {
  const s = state[id] || {};
  const box = el("section", { className: "q" });
  const text = el("textarea", { value: mode === "day" ? s.text || "" : "",
    placeholder: mode === "interview" ? "Answer out loud. Notes are optional." : "Write your own answer first. Guess if you are not sure." });
  text.setAttribute("aria-label", "Your answer");
  const show = el("button", { className: "primary", textContent: "Show model answer" });
  const after = el("div", { className: "after", hidden: true });
  const rates = el("div", { className: "row" }, el("span", { className: "small", textContent: "How did you do?" }));
  const hint = el("div", { className: "small" });
  const ticks = [];
  const answer = el("div", { className: "answer" }, el("h3", { textContent: "Model answer" }));
  answer.insertAdjacentHTML("beforeend", x.a);
  after.append(answer);
  if (x.points.length) {
    const list = el("div", { className: "points" }, el("h3", { textContent: "Tick the points your answer covered" }));
    for (const p of x.points) {
      const tick = el("input", { type: "checkbox" });
      ticks.push(tick);
      tick.onchange = () => {
        const n = ticks.filter(t => t.checked).length;
        hint.textContent = `${n} of ${ticks.length} covered. Suggested rating: ${n === ticks.length ? "Got it" : n ? "Partly" : "Missed it"}.`;
      };
      list.append(el("label", {}, tick, el("span", { innerHTML: p })));
    }
    list.append(hint);
    after.append(list);
  }
  for (const [value, name, cls] of RATES) {
    const b = el("button", { textContent: name, className: "rate " + cls });
    b.setAttribute("aria-pressed", mode === "day" && s.rate === value);
    b.onclick = () => {
      rate(id, value);
      rates.querySelectorAll("button").forEach(o => o.setAttribute("aria-pressed", o === b));
    };
    rates.append(b);
  }
  after.append(rates);
  const reveal = () => { after.hidden = false; show.hidden = true; onReveal?.(); };
  const gate = () => { show.disabled = mode !== "interview" && !text.value.trim(); };
  text.oninput = () => { if (mode === "day") { (state[id] || (state[id] = {})).text = text.value; write(KEY, JSON.stringify(state)); } gate(); };
  gate();
  show.onclick = reveal;
  if (mode === "day" && s.rate) reveal();
  const numbered = typeof label === "number";
  const tag = el("div", { className: numbered ? "q-num" : "q-from", textContent: label });
  if (numbered) tag.setAttribute("aria-label", "Question " + label);
  box.append(tag, el("div", { className: "q-body" }, el("div", { className: "q-text", innerHTML: x.q }),
             text, el("div", { className: "row" }, show), after));
  return box;
}

const intro = (main, title, text) => main.append(el("h1", { textContent: title }), el("p", { className: "lead", textContent: text }));
const button = (textContent, onclick, className = "") => el("button", { textContent, onclick, className });
let timer;

const VIEWS = {
  "#map"(main) {
    intro(main, "Fintech for product managers", "A 12-week course in plain English. Read one lesson a day, answer the questions, then check yourself. Weeks open up as their lessons are published.");
    for (const w of WEEKS) {
      const days = DAYS.filter(d => d.week === w.week), qs = questions().filter(q => q.d.week === w.week);
      const done = qs.filter(q => state[q.id]?.rate).length;
      const body = el("div", {}, el("h3", { textContent: w.theme }), el("p", { className: "small", textContent: w.topics }));
      if (days.length) body.append(
        el("div", { className: "meter" }, el("i", { style: `width:${100 * done / qs.length}%` })),
        el("p", { className: "small" }, `${days.length} lesson${days.length > 1 ? "s" : ""}, ${done} of ${qs.length} questions answered. `,
          el("a", { href: url(days.find(d => d.qa.some((_, i) => !state[d.day + "." + i]?.rate)) || days[0]),
                    textContent: done === qs.length ? "Open week" : "Continue" })));
      else body.append(el("p", { className: "small", textContent: "Not published yet" }));
      const num = el("div", { className: "q-num", textContent: w.week });
      num.setAttribute("aria-label", "Week " + w.week);
      main.append(el("section", { className: "week" + (days.length ? " live" : "") }, num, body));
    }
  },

  "#cards"(main) {
    intro(main, "Flashcards", "Say the definition out loud, then flip the card. Cards you miss come back the next day.");
    const box = el("div"); main.append(box);
    const run = queue => {
      box.replaceChildren();
      const t = queue.shift();
      if (!t) {
        box.append(el("p", { textContent: "You are through today's cards." }),
          button("Practise all cards", () => run(shuffle(terms()))));
        return;
      }
      const face = el("section", { className: "flash" }, el("div", { className: "term", textContent: t.term }));
      const row = el("div", { className: "row center" });
      row.append(button("Flip card", () => {
        face.classList.add("flipped");
        face.append(el("p", { className: "def", innerHTML: t.def }));
        row.replaceChildren(button("Again", () => { rate(t.id, "miss"); queue.push(t); run(queue); }, "rate b"),
                            button("Got it", () => { rate(t.id, "good"); run(queue); }, "rate g"));
      }, "primary"));
      box.append(face, row, el("p", { className: "small", style: "text-align:center",
        textContent: queue.length ? `${queue.length} more after this one` : "Last card" }));
    };
    run(shuffle(terms().filter(t => !state[t.id]?.rate || isDue(t.id))));
  },

  "#glossary"(main) {
    intro(main, "Glossary", "Every term from the lessons so far.");
    const search = el("input", { type: "search", placeholder: "Search terms" });
    search.setAttribute("aria-label", "Search terms");
    const list = el("dl", { className: "terms" });
    const draw = () => {
      const q = search.value.toLowerCase();
      list.replaceChildren(...terms().filter(t => (t.term + " " + t.def).toLowerCase().includes(q))
        .sort((a, b) => a.term.localeCompare(b.term))
        .map(t => el("div", {}, el("dt", { textContent: t.term }), el("dd", { innerHTML: t.def }),
          el("a", { className: "small", href: url(t.d), textContent: `Day ${t.d.day}` }))));
      if (!list.children.length) list.append(el("p", { textContent: "No terms match that search." }));
    };
    search.oninput = draw; draw();
    main.append(search, list);
  },

  "#interview"(main) {
    intro(main, "Interview mode", "One random question from any lesson. Take 2 minutes and answer out loud, as you would in the room.");
    const box = el("div"); main.append(box);
    let queue = [];
    const ask = () => {
      clearInterval(timer);
      if (!queue.length) queue = shuffle(questions());
      const q = queue.pop();
      const clock = el("div", { className: "timer", textContent: "2:00" });
      const start = button("Start timer", () => {
        start.disabled = true;
        const end = Date.now() + 120000;
        timer = setInterval(() => {
          const left = Math.max(0, Math.ceil((end - Date.now()) / 1000));
          clock.textContent = `${Math.floor(left / 60)}:${String(left % 60).padStart(2, "0")}`;
          if (!left) { clearInterval(timer); clock.textContent = "Time is up"; clock.classList.add("over"); }
        }, 250);
      }, "primary");
      box.replaceChildren(clock, el("div", { className: "row", style: "margin-bottom:2rem" }, start, button("Next question", ask)),
        card(q, `Day ${q.d.day}: ${q.d.title}`, "interview", () => clearInterval(timer)));
    };
    ask();
  }
};

function lesson(main, d) {
  const art = el("article");
  art.append(
    el("p", { className: "kicker", textContent: `Day ${d.day}, week ${d.week}: ${d.theme}` }),
    el("h1", { textContent: d.title }),
    el("p", { className: "take" }, el("span", { innerHTML: d.takeaway })),
    el("div", { className: "prose", innerHTML: d.lesson }),
    el("h2", { textContent: "Check yourself" }),
    el("p", { className: "lead", style: "margin-top:0", textContent: "Answer in your own words before you look at the model answer." }));
  d.qa.forEach((x, i) => art.append(card({ x, id: d.day + "." + i }, i + 1, "day")));
  art.append(button("Clear my answers for this day", () => {
    if (!confirm("Clear your answers and ratings for this day?")) return;
    d.qa.forEach((_, i) => delete state[d.day + "." + i]); save(); render();
  }, "quiet"));
  const i = DAYS.indexOf(d), pager = el("nav", { className: "pager" });
  pager.setAttribute("aria-label", "More lessons");
  const side = (to, cls, label) => to && pager.append(el("a", { href: url(to), className: cls },
    el("span", { className: "small", textContent: label }), `Day ${to.day}: ${to.title}`));
  side(DAYS[i - 1], "prev", "Previous lesson"); side(DAYS[i + 1], "next", "Next lesson");
  main.append(art, pager);
}

function render() {
  clearInterval(timer);
  const main = $("main"), now = route();
  if (now === "#about") return;   // the About page is plain HTML from the build
  main.replaceChildren();
  typeof now === "string" ? VIEWS[now](main) : lesson(main, now);
}

function theme(value) {
  document.documentElement.dataset.theme = value;
  $("theme").textContent = value === "dark" ? "Light mode" : "Dark mode";
}
$("theme").onclick = () => { const v = document.documentElement.dataset.theme === "dark" ? "light" : "dark"; write(THEME, v); theme(v); };
theme(read(THEME) === "dark" ? "dark" : "light");
addEventListener("hashchange", () => { nav(); render(); scrollTo(0, 0); });
stats(); nav(); render();
