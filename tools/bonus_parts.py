# Splices the Quick Pull bonus round (Dec 25, 2026) into index.html. Run once from the repo root.
import re, sys
src = open("index.html", encoding="utf-8").read()
if "id=\"bonus\"" in src:
    sys.exit("already spliced")

CSS = r"""
<style id="quickpull">
  /* ---------- QUICK PULL: tap-one-of-four bonus round with a decaying clock (Austin, Dec 25, 2026) ---------- */
  .gift{margin-top:16px;text-align:center}
  .gstage{position:relative;height:330px;margin:0 auto;max-width:320px}
  .gbox,.glid{position:absolute;left:50%;width:190px;margin-left:-95px;overflow:visible}
  .gbox{bottom:0;height:120px;z-index:2;filter:drop-shadow(0 0 18px rgba(255,31,142,.55))}
  .glid{bottom:108px;height:44px;z-index:3;transform-origin:20% 100%;filter:drop-shadow(0 0 14px rgba(255,201,58,.5))}
  .gift.wiggle .gbox,.gift.wiggle .glid{animation:gWiggle .5s ease-in-out 3}
  @keyframes gWiggle{25%{transform:rotate(-4deg)}75%{transform:rotate(4deg)}}
  .gift.open .glid{animation:gLid .7s cubic-bezier(.2,1.4,.4,1) forwards}
  @keyframes gLid{0%{transform:none}100%{transform:translate(-56px,-120px) rotate(-38deg);opacity:.92}}
  .gcard{position:absolute;left:50%;bottom:24px;width:236px;margin-left:-118px;z-index:1;padding:14px 14px 12px;border-radius:12px;
    background:linear-gradient(180deg,rgba(14,8,30,.97),rgba(4,6,14,.97));border:1px solid var(--sun,#ffb21f);
    box-shadow:0 0 0 1px rgba(255,178,31,.3),0 0 30px -4px rgba(255,178,31,.7);transform:translateY(40px);opacity:0}
  .gift.open .gcard{animation:gRise .8s .35s cubic-bezier(.2,1.5,.45,1) forwards}
  @keyframes gRise{0%{transform:translateY(40px);opacity:0}30%{opacity:1}100%{transform:translateY(-152px);opacity:1}}
  .gift.done .gcard{transform:translateY(-152px);opacity:1;animation:none}
  .gift.done .glid{transform:translate(-56px,-120px) rotate(-38deg);opacity:.92;animation:none}
  .gcard .gk{font:900 10px 'Orbitron',sans-serif;letter-spacing:.2em;color:var(--sun,#ffb21f);text-transform:uppercase}
  .gcard .gt{font:italic 700 28px 'Chakra Petch',sans-serif;text-transform:uppercase;line-height:1;margin:6px 0 4px;color:#fff;text-shadow:0 0 12px var(--pink,#ff1f8e)}
  .gcard .gs{font-size:12px;color:var(--dim)}
  .gcard .btn{margin-top:10px;padding:12px;font-size:15px}
  .gspark{position:absolute;left:50%;bottom:118px;width:7px;height:7px;margin-left:-3px;border-radius:2px;z-index:4;pointer-events:none;
    animation:gSpark 1s cubic-bezier(.1,.7,.3,1) forwards}
  @keyframes gSpark{from{transform:translate(0,0) rotate(0);opacity:1}to{transform:translate(var(--dx),var(--dy)) rotate(260deg);opacity:0}}
  .qpclock{margin:16px 0 6px;text-align:center}
  .qppts{font:900 56px/1 'Orbitron',sans-serif;color:var(--sun,#ffb21f);text-shadow:0 0 18px rgba(255,178,31,.65);font-variant-numeric:tabular-nums}
  .qppts small{display:block;font:600 11px 'Orbitron',sans-serif;letter-spacing:.16em;color:var(--dim);text-shadow:none;margin-top:6px}
  .qpbar{height:6px;border-radius:3px;background:rgba(255,255,255,.08);margin-top:10px;overflow:hidden}
  .qpbar i{display:block;height:100%;width:100%;background:linear-gradient(90deg,var(--pink,#ff1f8e),var(--sun,#ffb21f));transform-origin:left;box-shadow:0 0 12px var(--pink,#ff1f8e)}
  .qpq{font:italic 700 26px/1.1 'Chakra Petch',sans-serif;text-transform:uppercase;margin:14px 0 14px}
  .qpopts{display:grid;gap:10px}
  .qpo{width:100%;text-align:left;padding:15px 16px;border-radius:12px;background:rgba(2,4,9,.72);border:1px solid var(--line);color:var(--chalk);
    font:700 18px 'Chakra Petch',sans-serif;display:flex;align-items:center;gap:12px;transition:transform .08s,border-color .15s,box-shadow .15s}
  .qpo b{font:900 12px 'Orbitron',sans-serif;color:var(--cyan,#12c4dc);width:18px}
  .qpo:active{transform:scale(.98)}
  .qpo:disabled{cursor:default}
  .qpo.right{border-color:#22e08a;box-shadow:0 0 0 1px #22e08a,0 0 22px -4px #22e08a;background:rgba(10,60,36,.55)}
  .qpo.wrong{border-color:var(--red,#ff2d55);box-shadow:0 0 0 1px var(--red,#ff2d55),0 0 22px -4px var(--red,#ff2d55);background:rgba(70,8,20,.55)}
  .qpo.fade{opacity:.4}
  .qpverdict{text-align:center;margin-top:14px;min-height:54px}
  .qpverdict .v{font:italic 700 26px 'Chakra Petch',sans-serif;text-transform:uppercase}
  .qpverdict .x{font-size:14px;color:var(--dim);margin-top:6px;line-height:1.35}
  .qpdots{display:flex;gap:6px;margin-top:10px}
  .qpdots span{flex:1;height:4px;border-radius:2px;background:rgba(255,255,255,.1)}
  .qpdots span.on{background:var(--sun,#ffb21f)}
  .qprow{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:10px 0;border-top:1px solid var(--line);font-size:14px}
  .qprow:first-of-type{border-top:0}
  .qprow small{display:block;color:var(--dim);font-size:12px;margin-top:3px}
  .qprow .r{text-align:right;white-space:nowrap;font-weight:700}
  .qpgrid{display:flex;justify-content:center;gap:10px;margin:12px 0 4px}
  .qpgrid div{text-align:center;min-width:44px}
  .qpgrid .e{font-size:30px;display:block}
  .qpgrid .p{font:700 11px 'Orbitron',sans-serif;color:var(--dim)}
  .qplegend{display:flex;justify-content:center;flex-wrap:wrap;gap:4px 12px;font-size:12px;color:var(--dim);margin-top:10px}
  @media (prefers-reduced-motion:reduce){.gift .gbox,.gift .glid,.gift .gcard{animation:none!important}.gift.open .gcard{transform:translateY(-152px);opacity:1}.gift.open .glid{transform:translate(-56px,-120px) rotate(-38deg)}.gspark{display:none}}
</style>
"""

HTML = r"""
  <!-- QUICK PULL bonus round -->
  <section id="bonus" class="hide">
    <div class="top"><span id="qpNum">Quick Pull · 1 of 5</span><span class="score-pill" id="qpRun">0 pts</span></div>
    <div class="qpdots" id="qpDots"></div>
    <div id="qpChip" style="margin-top:14px"></div>
    <div class="qpclock"><div class="qppts" id="qpPts">150.0<small>points left</small></div><div class="qpbar"><i id="qpBar"></i></div></div>
    <div class="qpq" id="qpQ"></div>
    <div class="qpopts" id="qpOpts"></div>
    <div class="qpverdict" id="qpVerdict"></div>
    <button class="btn hide" id="qpNext">Next question</button>
  </section>

  <section id="bonusRes" class="hide">
    <div class="top"><button class="btn ghost" id="qpBack" style="width:auto;margin:0;padding:8px 14px">‹ Back</button><span id="qpResLabel">Quick Pull</span></div>
    <div class="card" style="margin-top:16px;text-align:center">
      <div class="label">🎁 Quick Pull</div>
      <div class="qppts" id="qpTotal" style="margin-top:12px">0</div>
      <div class="sub" style="margin-top:6px">out of 750</div>
      <div class="qpgrid" id="qpGrid"></div>
      <div class="qplegend">⚡ under 3.75s · 🏃 under 7.5s · 🚶 under 11.25s · 🐢 under 15s · ❌ miss</div>
    </div>
    <div class="card" id="qpBreak"></div>
    <div class="sharerow"><button class="btn" id="qpCopy">Copy results</button><button class="btn ghost" id="qpSend">Share ↗</button></div>
    <textarea id="qpShareText" rows="5" class="hide" readonly></textarea>
    <button class="btn ghost" id="qpMenu">Back to menu</button>
  </section>
"""

JS = r"""
// ---------- QUICK PULL: bonus round after the main game (Austin, Dec 25, 2026) ----------
// Five questions, tap one of four. 15 seconds each; points fall from 150 to 0 in step with the clock
// (150 × time left / 15, to a tenth of a point). A wrong tap or no tap scores 0. Next is always a manual tap.
const QP_TIME = 15, QP_MAX = 150, QP_KEY = "np-quickpull-v1";
const QP_SPEED = [   // by time taken on a right answer
  {e:"⚡", name:"Lightning", max:3.75},
  {e:"🏃", name:"Quick",     max:7.5},
  {e:"🚶", name:"Steady",    max:11.25},
  {e:"🐢", name:"Turtle",    max:Infinity},
];
const QP_MISS = {e:"❌", name:"Miss"};
const qpSet = n => (window.BONUS || {})[String(n)] || null;
const qpAll = () => { try { return JSON.parse(localStorage.getItem(QP_KEY)) || {}; } catch(e) { return {}; } };
const qpMem = {};   // preview: nothing saved, kept in memory for this visit only
const qpGet = n => (PREVIEW ? qpMem : qpAll())[n] || null;
const qpPut = (n, rec) => { if(PREVIEW){ qpMem[n] = rec; return; } try { const s = qpAll(); s[n] = rec; localStorage.setItem(QP_KEY, JSON.stringify(s)); } catch(e) {} };
const qpSpeed = a => a.ok ? QP_SPEED.find(s => a.t < s.max) : QP_MISS;
const qpFmt = v => (Math.round(v * 10) / 10).toFixed(1).replace(/\.0$/, "");
const qpSum = ans => Math.round(ans.reduce((s, a) => s + a.pts, 0) * 10) / 10;
let QP = null;   // {n, set, i, ans, t0, raf, locked}

// the gift: a present that shakes, pops its lid and pushes the bonus card up out of the box
function renderGift(slot, n){
  const el = $(slot); if(!el) return;
  const set = qpSet(n); if(!set){ el.innerHTML = ""; return; }
  const rec = qpGet(n), done = rec && rec.done;
  const RIB = "#ffc93a", BOX = "#ff1f8e";
  el.innerHTML = `<div class="gift" id="${slot}G"><div class="gstage">
    <div class="gcard"><div class="gk">🎁 Bonus round</div><div class="gt">Quick Pull</div>
      <div class="gs">${done ? `You scored <b style="color:#fff">${qpFmt(rec.total)}</b> of 750 ${rec.ans.map(a => qpSpeed(a).e).join("")}` : "5 questions · tap 1 of 4 · 15 seconds · faster = more points"}</div>
      <button class="btn" data-qp="${n}">${done ? "See your Quick Pull" : (rec && rec.ans && rec.ans.length ? "Keep going" : "Open it")}</button></div>
    <svg class="gbox" viewBox="0 0 190 120" aria-hidden="true"><defs><linearGradient id="${slot}gb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${BOX}"/><stop offset="1" stop-color="#7a0b48"/></linearGradient></defs>
      <rect x="8" y="4" width="174" height="114" rx="6" fill="url(#${slot}gb)" stroke="#ff7ac0" stroke-width="1.5"/>
      <rect x="83" y="4" width="24" height="114" fill="${RIB}"/><rect x="8" y="4" width="174" height="10" fill="rgba(0,0,0,.25)"/></svg>
    <svg class="glid" viewBox="0 0 190 44" aria-hidden="true">
      <path d="M95 20 C70 -6 46 2 60 16 C66 22 82 22 95 20 C108 22 124 22 130 16 C144 2 120 -6 95 20Z" fill="none" stroke="${RIB}" stroke-width="7" stroke-linejoin="round"/>
      <rect x="0" y="18" width="190" height="26" rx="5" fill="${BOX}" stroke="#ff7ac0" stroke-width="1.5"/><rect x="83" y="18" width="24" height="26" fill="${RIB}"/></svg>
  </div></div>`;
  const g = $(slot + "G");
  el.querySelector("[data-qp]").onclick = () => qpStart(n);
  if(done){ g.classList.add("done"); return; }
  setTimeout(() => g.classList.add("wiggle"), 500);
  setTimeout(() => {
    g.classList.remove("wiggle"); g.classList.add("open");
    const st = g.querySelector(".gstage"), cs = ["#ffc93a", "#ff1f8e", "#12c4dc", "#22e08a", "#fff"];
    for(let k = 0; k < 22; k++){
      const s = document.createElement("i"); s.className = "gspark";
      const a = Math.PI * (0.1 + 0.8 * Math.random()), d = 70 + Math.random() * 90;
      s.style.cssText = `--dx:${Math.cos(a) * d * (Math.random() < .5 ? -1 : 1)}px;--dy:${-Math.sin(a) * d}px;background:${cs[k % cs.length]};box-shadow:0 0 8px ${cs[k % cs.length]}`;
      st.appendChild(s); setTimeout(() => s.remove(), 1100);
    }
  }, 2100);
}

function qpStart(n){
  const set = qpSet(n); if(!set) return;
  let rec = qpGet(n);
  if(rec && rec.done){ qpShowResults(n); return; }
  rec = rec || {ans: [], cur: null};
  // left in the middle of a question (closed the tab, reloaded): that question counts as time's up
  if(rec.cur !== null && rec.cur !== undefined && rec.ans.length === rec.cur) rec.ans.push({ok: false, t: QP_TIME, pts: 0, pick: -1, timeout: true});
  rec.cur = null; qpPut(n, rec);
  QP = {n, set, ans: rec.ans, i: rec.ans.length};
  if(QP.i >= set.q.length) return qpFinish();
  show("bonus"); window.scrollTo(0, 0); qpAsk();
}

function qpAsk(){
  const {set, i} = QP, q = set.q[i];
  $("qpNum").textContent = `Quick Pull · ${i + 1} of ${set.q.length}`;
  $("qpRun").textContent = qpFmt(qpSum(QP.ans)) + " pts";
  $("qpDots").innerHTML = set.q.map((_, k) => `<span class="${k < i ? "on" : ""}"></span>`).join("");
  $("qpChip").innerHTML = q.s && SPORT[q.s] ? `<span class="schip s-${q.s}">${SPORT[q.s]}</span>` : "";
  $("qpQ").textContent = q.q;
  $("qpVerdict").innerHTML = ""; $("qpNext").classList.add("hide");
  $("qpOpts").innerHTML = q.o.map((o, k) => `<button class="qpo" data-k="${k}"><b>${"ABCD"[k]}</b><span>${esc(o)}</span></button>`).join("");
  $("qpOpts").querySelectorAll(".qpo").forEach(b => b.onclick = () => qpPick(+b.dataset.k));
  QP.locked = false;
  const rec = qpGet(QP.n); rec.cur = i; qpPut(QP.n, rec);   // the clock is running: leaving now forfeits it
  QP.t0 = performance.now();
  const frame = () => {
    if(QP.locked) return;
    const t = (performance.now() - QP.t0) / 1000;
    if(t >= QP_TIME){ qpPick(-1); return; }
    const left = QP_MAX * (1 - t / QP_TIME);
    $("qpPts").firstChild.textContent = left.toFixed(1);
    $("qpBar").style.transform = `scaleX(${1 - t / QP_TIME})`;
    QP.raf = requestAnimationFrame(frame);
  };
  $("qpPts").firstChild.textContent = QP_MAX.toFixed(1); $("qpBar").style.transform = "scaleX(1)";
  QP.raf = requestAnimationFrame(frame);
}

function qpPick(k){
  if(QP.locked) return; QP.locked = true; cancelAnimationFrame(QP.raf);
  const q = QP.set.q[QP.i], t = Math.min(QP_TIME, (performance.now() - QP.t0) / 1000);
  const ok = k === q.a, timeout = k < 0;
  const pts = ok ? Math.max(0, Math.round(QP_MAX * (1 - t / QP_TIME) * 10) / 10) : 0;
  const a = {ok, t: Math.round(t * 100) / 100, pts, pick: k, timeout};
  QP.ans.push(a);
  const rec = qpGet(QP.n); rec.ans = QP.ans; rec.cur = null; qpPut(QP.n, rec);
  $("qpOpts").querySelectorAll(".qpo").forEach((b, j) => { b.disabled = true;
    if(j === q.a) b.classList.add("right"); else if(j === k) b.classList.add("wrong"); else b.classList.add("fade"); });
  $("qpPts").firstChild.textContent = ok ? qpFmt(pts) : "0";
  const sp = qpSpeed(a);
  $("qpVerdict").innerHTML = `<div class="v" style="color:${ok ? "#22e08a" : "var(--red,#ff2d55)"}">${ok ? `${sp.e} ${sp.name} · +${qpFmt(pts)}` : (timeout ? "⏰ Time's up" : "❌ Nope")}</div>
    <div class="x">${ok ? `${a.t.toFixed(2)}s. ` : `It's <b style="color:#fff">${esc(q.o[q.a])}</b>. `}${q.x ? esc(q.x) : ""}</div>`;
  $("qpRun").textContent = qpFmt(qpSum(QP.ans)) + " pts";
  const last = QP.i >= QP.set.q.length - 1;
  $("qpNext").textContent = last ? "See your Quick Pull score" : "Next question";
  $("qpNext").classList.remove("hide");
  $("qpNext").onclick = () => { if(last) qpFinish(); else { QP.i++; qpAsk(); window.scrollTo(0, 0); } };
}

function qpFinish(){
  const n = QP.n, rec = qpGet(n), first = !rec.done;
  rec.done = true; rec.total = qpSum(rec.ans); rec.at = rec.at || Date.now(); qpPut(n, rec);
  if(first && !PREVIEW && sb()){
    try { sb().from("bonus_finishes").insert({ game_no: +n, total: rec.total, signed_in: isSignedIn(),
      results: rec.ans.map(a => ({ok: a.ok, t: a.t, pts: a.pts, pick: a.pick, timeout: !!a.timeout})) }).then(() => {}, () => {}); } catch(e) {}
  }
  qpShowResults(n);
}

function qpShowResults(n){
  const set = qpSet(n), rec = qpGet(n); if(!set || !rec) return;
  const grid = rec.ans.map(a => qpSpeed(a).e).join("");
  $("qpResLabel").textContent = `Quick Pull · #${n}`;
  $("qpTotal").textContent = qpFmt(rec.total);
  $("qpGrid").innerHTML = rec.ans.map(a => `<div><span class="e">${qpSpeed(a).e}</span><span class="p">${a.ok ? qpFmt(a.pts) : "0"}</span></div>`).join("");
  $("qpBreak").innerHTML = `<div class="label" style="margin-bottom:6px">Your answers</div>` + set.q.map((q, k) => { const a = rec.ans[k] || {ok:false, pts:0, pick:-1, timeout:true};
    return `<div class="qprow"><div><b>${esc(q.q)}</b><small>${a.ok ? `${esc(q.o[q.a])} · ${a.t.toFixed(2)}s` : `${a.timeout ? "Time's up" : "You said " + esc(q.o[a.pick])} · answer: ${esc(q.o[q.a])}`}</small></div>
      <div class="r">${qpSpeed(a).e} ${a.ok ? qpFmt(a.pts) : "0"}</div></div>`; }).join("");
  $("qpShareText").value = `Nice Pull · Quick Pull 🎁 #${n}\nnicepull.io\n${grid}\n${qpFmt(rec.total)} / 750`;
  $("qpShareText").classList.add("hide");
  $("qpCopy").textContent = "Copy results"; $("qpSend").textContent = "Share ↗";
  show("bonusRes"); window.scrollTo(0, 0);
}
$("qpCopy").onclick = async () => {
  const txt = $("qpShareText").value;
  try { await navigator.clipboard.writeText(txt); $("qpCopy").textContent = "Copied ✓"; }
  catch(e) { $("qpShareText").classList.remove("hide"); $("qpShareText").select(); $("qpCopy").textContent = "Copy the text below"; }
};
$("qpSend").onclick = async () => {
  const txt = $("qpShareText").value;
  if(navigator.share){ try { await navigator.share({ text: txt }); return; } catch(e) { if(e && e.name === "AbortError") return; } }
  try { await navigator.clipboard.writeText(txt); $("qpSend").textContent = "Copied ✓"; } catch(e) { $("qpCopy").click(); }
};
$("qpBack").onclick = () => { if(!showSaved(QP ? QP.n : todayGame())){ renderStart(); show("start"); } window.scrollTo(0, 0); };
$("qpMenu").onclick = () => { renderStart(); show("start"); window.scrollTo(0, 0); };
// preview: /?g=30 plays a game; /?bonus=30 shows that game's gift on the menu right away
if(PREVIEW){ const b = +new URLSearchParams(location.search).get("bonus"); if(b && qpSet(b)) setTimeout(() => renderGift("giftStart", b), 50); }
"""

def once(old, new):
    global src
    assert src.count(old) == 1, old[:60]
    src = src.replace(old, new)

once("</head>", CSS + "</head>")
once("  <!-- START -->", HTML + "\n  <!-- START -->")
once('    <div id="inviteCard"></div>', '    <div id="giftStart"></div>\n    <div id="inviteCard"></div>')
once('    <div class="card" id="breakdown"></div>', '    <div id="giftRes"></div>\n    <div class="card" id="breakdown"></div>')
once('const show = id => ["start","archive","play","reveal","results","stats","boards"]', 'const show = id => ["start","archive","play","reveal","results","stats","boards","bonus","bonusRes"]')
# results: the gift sits under the score card for the game that has a bonus round
once("  renderCrowd(gameNo, total);\n", "  renderCrowd(gameNo, total);\n  renderGift(\"giftRes\", gameNo);\n")
# menu: once today's game is played, the gift shows on the menu too
once("  clearInterval(cdTimer); tick(); cdTimer = setInterval(tick, 30000);\n}",
     "  clearInterval(cdTimer); tick(); cdTimer = setInterval(tick, 30000);\n  if(typeof renderGift === \"function\"){ if(rec) renderGift(\"giftStart\", t); else if($(\"giftStart\")) $(\"giftStart\").innerHTML = \"\"; }\n}")
once("window.SCHED = d.schedule;", "window.SCHED = d.schedule; window.BONUS = d.bonus || {};")
# the game code ends at the first </script> after the gamecode tag
i = src.index('<script type="text/plain" id="gamecode">'); j = src.index("</script>", i)
src = src[:j] + JS + src[j:]
open("index.html", "w", encoding="utf-8").write(src)
print("spliced")
