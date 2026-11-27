// OOP Quest frontend: talks to the Flask API and runs the game.
const app = document.getElementById("app");
const el = (t, p = {}, ...k) => { const n = Object.assign(document.createElement(t), p); k.forEach((x) => n.append(x)); return n; };
const get = (u) => fetch(u).then((r) => r.json());
const rich = (t) => { const f = document.createDocumentFragment(); t.split("`").forEach((p, i) => f.append(i % 2 ? el("code", { textContent: p }) : p)); return f; };

let prog = { done: [], xp: 0 }, timer = null;
try { prog = Object.assign(prog, JSON.parse(localStorage.getItem("oopquest") || "{}")); } catch (e) {}
const save = () => { try { localStorage.setItem("oopquest", JSON.stringify(prog)); } catch (e) {} hud(); };
const hud = () => {
  document.getElementById("xp").textContent = prog.xp + " XP";
  document.getElementById("stars").textContent = "⭐".repeat(prog.done.length) || "no stars yet";
};
document.getElementById("home").onclick = () => showMap();

async function showMap() {
  clearInterval(timer);
  const levels = await get("/api/levels");
  hud();
  const grid = el("div", { className: "path" });
  levels.forEach((l, i) => {
    const locked = i > 0 && !prog.done.includes(levels[i - 1].id);
    const done = prog.done.includes(l.id);
    const b = el("button", { className: "node", disabled: locked },
      el("span", { className: "em", textContent: locked ? "🔒" : l.icon }),
      el("b", { textContent: `Level ${l.id}: ${l.title}` }),
      el("small", { textContent: l.tagline }),
      el("span", { className: "tag", textContent: done ? "Completed ⭐" : locked ? "Finish the previous level" : "Play now" }));
    b.onclick = () => openLevel(l.id);
    grid.append(b);
  });
  app.replaceChildren(
    el("h1", { textContent: "Learn Python objects by playing" }),
    el("p", { className: "lead", textContent: "Six short levels. Each one uses a real-life idea, then walks through the code one line at a time. Pass the challenge to unlock the next level." }),
    grid);
}

async function openLevel(id) {
  clearInterval(timer);
  const L = await get("/api/levels/" + id);
  const lines = L.code.split("\n");
  const canLines = new Set(L.steps.map((s) => s.line));
  let i = 0, maxSeen = 0, prev = [];

  const codeBox = el("div", { className: "codebox" });
  const lineBtns = lines.map((t, n) => {
    const b = el("button", { className: "ln " + (canLines.has(n + 1) ? "can" : "dead"), disabled: !canLines.has(n + 1) },
      el("i", { textContent: n + 1 }), t || " ");
    b.onclick = () => {
      const idx = L.steps.findIndex((s, k) => s.line === n + 1 && k >= i);
      go(idx >= 0 ? idx : L.steps.findIndex((s) => s.line === n + 1));
    };
    codeBox.append(b);
    return b;
  });

  const say = el("div", { className: "bubble say" }), world = el("div", { className: "world" });
  const out = el("div", { className: "console" }), count = el("span", { className: "count" });
  const back = el("button", { className: "btn alt", textContent: "Back", onclick: () => go(i - 1) });
  const next = el("button", { className: "btn go", textContent: "Next line", onclick: () => go(i + 1) });
  const auto = el("button", { className: "btn", textContent: "Auto-play", onclick: () => {
    if (timer) { clearInterval(timer); timer = null; auto.textContent = "Auto-play"; return; }
    auto.textContent = "Pause";
    timer = setInterval(() => { if (i >= L.steps.length - 1) { clearInterval(timer); timer = null; auto.textContent = "Auto-play"; } else go(i + 1); }, 2800);
  } });
  const reset = el("button", { className: "btn alt", textContent: "Restart", onclick: () => go(0) });
  const quizBtn = el("button", { className: "btn go", textContent: "Start challenge", disabled: true, onclick: () => quiz(L, 0, 0) });

  function go(n) {
    if (n < 0 || n >= L.steps.length) return;
    i = n; maxSeen = Math.max(maxSeen, n);
    const s = L.steps[n];
    lineBtns.forEach((b, k) => b.classList.toggle("on", k + 1 === s.line));
    say.replaceChildren(el("b", { textContent: `Line ${s.line}: ` }), rich(s.say));
    // memory world, with animations for new / changed things
    const old = Object.fromEntries(prev.map((c) => [c.t, c]));
    world.replaceChildren(...s.world.map((c) => {
      const o = old[c.t];
      const card = el("div", { className: `card ${c.k}${o ? "" : " pop"}` },
        el("h4", {}, el("span", { textContent: c.i }), c.t),
        ...(c.r.length ? c.r.map((r) => {
          const changed = o && JSON.stringify(o.r.find((x) => x[0] === r[0])) !== JSON.stringify(r);
          const row = el("div", { className: "row" + (changed || (o && !o.r.some((x) => x[0] === r[0])) ? " chg" : "") }, el("b", { textContent: r[0] }), String(r[1]));
          return row;
        }) : [el("div", { className: "empty-row", textContent: c.k === "obj" ? "no facts yet" : "empty blueprint" })]));
      return card;
    }));
    prev = s.world;
    const printed = L.steps.slice(0, n + 1).filter((x) => x.out).map((x) => x.out);
    out.replaceChildren(el("small", { textContent: "Console" }), ...printed.map((t) => el("div", { textContent: "> " + t })));
    count.textContent = `Step ${n + 1} of ${L.steps.length}`;
    back.disabled = n === 0; next.disabled = n === L.steps.length - 1;
    quizBtn.disabled = maxSeen < L.steps.length - 1;
    quizBtn.textContent = quizBtn.disabled ? "Finish the walkthrough to unlock the challenge" : "Start challenge";
  }

  app.replaceChildren(
    el("div", { className: "bar" }, el("button", { className: "btn alt", textContent: "Map", onclick: showMap }), el("h2", { textContent: `Level ${L.id}: ${L.title}` })),
    el("div", { className: "panel story" }, el("span", { className: "em", textContent: L.icon }),
      el("div", {}, el("h3", { textContent: "Think of it like this" }), el("p", { textContent: L.story }))),
    el("div", { className: "lab", style: "margin-top:1.2rem" },
      el("div", {}, codeBox, el("p", { className: "lead", style: "margin-top:.8rem;font-size:.95rem", textContent: "Tip: click a highlighted line to jump to it, or use the arrow keys." })),
      el("div", {}, say, world, out)),
    el("div", { className: "controls" }, back, next, auto, reset, count, quizBtn));
  document.onkeydown = (e) => { if (e.key === "ArrowRight") go(i + 1); if (e.key === "ArrowLeft") go(i - 1); };
  go(0);
}

function quiz(L, n, score) {
  document.onkeydown = null;
  const Q = L.quiz[n];
  const card = el("div", { className: "panel quiz" }, el("span", { className: "count", textContent: `Challenge ${n + 1} of ${L.quiz.length}` }), el("h2", { textContent: Q.q }));
  const fb = el("div", { className: "why" });
  const nextBtn = el("button", { className: "btn go", textContent: n + 1 < L.quiz.length ? "Next question" : "See result", style: "display:none" });
  const btns = Q.o.map((t, k) => {
    const b = el("button", { className: "opt", textContent: t });
    b.onclick = () => {
      const ok = k === Q.a;
      btns.forEach((x, j) => { x.disabled = true; if (j === Q.a) x.classList.add("right"); });
      if (!ok) b.classList.add("wrong");
      fb.textContent = (ok ? "Correct! +10 XP. " : "Not quite. ") + Q.why;
      if (ok) { prog.xp += 10; score++; save(); }
      nextBtn.style.display = "";
    };
    return b;
  });
  nextBtn.onclick = () => (n + 1 < L.quiz.length ? quiz(L, n + 1, score) : finish(L, score));
  card.append(...btns, fb, nextBtn);
  app.replaceChildren(card);
}

async function finish(L, score) {
  const pass = score >= 1, first = pass && !prog.done.includes(L.id);
  if (first) { prog.done.push(L.id); prog.xp += 20; save(); }
  const levels = await get("/api/levels");
  const hasNext = levels.some((l) => l.id === L.id + 1);
  app.replaceChildren(el("div", { className: "panel quiz" },
    el("div", { className: "big", textContent: pass ? "🎉" : "💪" }),
    el("h2", { textContent: pass ? "Level complete!" : "Almost there" }),
    el("p", { textContent: `You got ${score} of ${L.quiz.length} right.` + (first ? " Bonus +20 XP and a new star!" : "") + (pass ? "" : " Replay the walkthrough and try again.") }),
    el("div", { className: "controls" },
      el("button", { className: "btn alt", textContent: pass ? "Back to map" : "Replay level", onclick: pass ? showMap : () => openLevel(L.id) }),
      pass && hasNext ? el("button", { className: "btn go", textContent: "Next level", onclick: () => openLevel(L.id + 1) }) : "")));
}

showMap();
