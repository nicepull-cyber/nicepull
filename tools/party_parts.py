# Splices Pull Party (Austin, Dec 27, 2026) into index.html. Run once from the repo root.
# One big category a day, 60 seconds, name as many as you can. First version scored tier points; switched to a raw count Dec 27 (index.html is the live source).
import sys
src = open("index.html", encoding="utf-8").read()
if 'id="party"' in src: sys.exit("already spliced")

CSS = r"""
<style id="pullparty">
  /* ---------- PULL PARTY: 60 seconds, name as many as you can (Austin, Dec 27, 2026) ---------- */
  .pplogo{font:italic 700 46px/1 'Chakra Petch',sans-serif;text-transform:uppercase;text-align:center;margin:18px 0 6px;color:#fff;
    text-shadow:0 0 14px var(--cyan,#12c4dc),0 0 30px rgba(18,196,220,.45);white-space:nowrap}
  .pplogo span{color:var(--pink,#ff1f8e);text-shadow:0 0 14px var(--pink,#ff1f8e),0 0 30px rgba(255,31,142,.45)}
  .pplogo.sm{font-size:28px;margin:8px 0 2px}
  .ppcard{display:block;text-decoration:none;color:inherit;text-align:center;border-color:var(--cyan,#12c4dc);box-shadow:0 0 0 1px rgba(18,196,220,.25),0 0 26px -8px rgba(18,196,220,.7)}
  .ppcard .pplogo{font-size:32px;margin:6px 0 6px}
  .ppcard .sub{margin:0 0 10px}
  .pprules{display:flex;justify-content:center;flex-wrap:wrap;gap:4px 12px;font-size:12px;color:var(--dim);margin:10px 0 2px}
  .ppq{font-family:'Chakra Petch',sans-serif;font-style:italic;font-weight:700;text-transform:uppercase;font-size:24px;line-height:1.1;margin:10px 0 6px;text-align:left}
  .pphits{margin-top:12px;display:flex;flex-direction:column;gap:6px}
  .pphit{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:9px 12px;border-radius:10px;border:1px solid var(--line);background:rgba(2,4,9,.72);font-weight:700;animation:ppPop .28s cubic-bezier(.2,1.4,.4,1)}
  .pphit small{display:block;font-weight:600;font-size:12px;margin-top:2px}
  .pphit .r{white-space:nowrap;font-family:'Orbitron',sans-serif;font-size:13px}
  @keyframes ppPop{from{transform:scale(.92);opacity:0}to{transform:none;opacity:1}}
  .ppshake{animation:qpShake .34s cubic-bezier(.36,.07,.19,.97) both}
  .pptiers{display:flex;justify-content:center;flex-wrap:wrap;gap:6px 14px;margin:10px 0 2px;font-size:15px}
  .ppstrip{font-size:22px;letter-spacing:2px;line-height:1.5;margin:8px 0 2px;word-break:break-all}
  #ppSub .rule{display:block;margin-top:6px;color:#c9d4e3}
  #ppSub .rule::before{content:"Minimum · ";color:var(--cyan);font-weight:700;letter-spacing:.04em}
  #ppSub .count{display:block;margin-top:6px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--dim)}
  .ppmiss{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
  .ppmiss span{padding:6px 10px;border-radius:999px;border:1px solid var(--line);font-size:13px;background:rgba(2,4,9,.6)}
  @media (prefers-reduced-motion:reduce){.pphit{animation:none}}
</style>
"""

HTML = r"""
  <!-- PULL PARTY: nicepull.io/party -->
  <section id="party" class="hide">
    <div class="top"><button class="npmenubtn inline" data-drawer aria-label="Open menu">☰ Menu</button><a class="btn ghost" href="/" data-nav="/" style="width:auto;margin:0;padding:8px 14px">Nice Pull ›</a></div>
    <div id="ppHome">
      <h1 class="pplogo">Pull <span>Party</span></h1>
      <p class="tag" style="margin-top:8px">One category a day. 60 seconds. Name as many dudes as you can. The deeper the pull, the bigger the points.</p>
      <div id="ppCard"></div>
      <div id="ppMain"></div>
    </div>
    <div id="ppPlay" class="hide">
      <div class="top" style="margin-top:12px"><span id="ppNum">Pull Party</span><span class="score-pill" id="ppRun">0 pts · 0 dudes</span></div>
      <div id="ppChip" style="margin-top:12px"></div>
      <div class="prompt" id="ppQ"></div>
      <div class="sub" id="ppSub"></div>
      <div class="clock"><div class="timer" id="ppTimer"><i id="ppBar"></i></div><div class="secs" id="ppSecs">60</div></div>
      <div class="inputwrap" id="ppWrap"><input id="ppIn" autocomplete="off" autocorrect="off" autocapitalize="words" spellcheck="false" placeholder="Name a guy…" enterkeyhint="go"></div>
      <div class="missmsg" id="ppMsg"></div>
      <div class="pphits" id="ppHits"></div>
    </div>
    <div id="ppRes" class="hide">
      <div class="card" style="margin-top:16px;text-align:center">
        <div class="label" id="ppResLabel">🎉 Pull Party</div>
        <div class="pplogo sm">Pull <span>Party</span></div>
        <div class="qppts" id="ppTotal" style="margin-top:10px">0</div>
        <div class="sub" id="ppCount" style="margin-top:6px"></div>
        <div class="ppstrip" id="ppStrip"></div>
        <div class="pptiers" id="ppTierRow"></div>
      </div>
      <div class="card" id="ppList"></div>
      <div class="card" id="ppMissed"></div>
      <div id="ppResMain"></div>
      <div class="sharerow"><button class="btn" id="ppCopy">Copy results</button><button class="btn ghost" id="ppSend">Share ↗</button></div>
      <textarea id="ppShareText" rows="5" class="hide" readonly></textarea>
      <a class="btn ghost" href="/" data-nav="/" style="display:block;text-decoration:none;text-align:center">Back to Nice Pull</a>
    </div>
  </section>
"""

JS = r"""
// ---------- PULL PARTY (Austin, Dec 27, 2026) ----------
// One big category a day from the Nice Pull bank (data.json "party": game -> prompt id). 60 seconds to name as many as you can.
// Each guy scores his main-game tier (Chalk 10 ... Ur a Beast 100). Misses shake and the clock keeps running.
const PP_TIME = 60, PP_KEY = "np-pullparty-v1";
const PP_LOGO = `Pull <span>Party</span>`;
const ppPrompt = n => { const id = (window.PARTY || {})[String(n)]; return id ? (BANK.find(p => p.id === id) || null) : null; };
const ppAll = () => { try { return JSON.parse(localStorage.getItem(PP_KEY)) || {}; } catch(e) { return {}; } };
const ppMem = {};
const ppGet = n => (PREVIEW ? ppMem : ppAll())[n] || null;
const ppPut = (n, rec) => { if(PREVIEW){ ppMem[n] = rec; return; } try { const s = ppAll(); s[n] = rec; localStorage.setItem(PP_KEY, JSON.stringify(s)); } catch(e) {} };
const ppSum = hits => hits.reduce((s, h) => s + h.pts, 0);
const ppDudes = k => `${k} ${k === 1 ? "dude" : "dudes"}`;
let PP = null;   // the run in progress: {n, p, hits, seen, t0, raf, running}

// the card on the homepage, after the main game, and on /party
function ppCardHTML(n){
  const p = ppPrompt(n); if(!p) return "";
  const rec = ppGet(n);
  if(rec && rec.done) return `<a class="card ppcard" href="/party" data-nav="/party"><div class="label">🎉 Daily bonus</div><div class="pplogo">${PP_LOGO}</div>
    <div class="sub">You named <b style="color:#fff">${ppDudes(rec.hits.length)}</b> for <b style="color:#fff">${ppSum(rec.hits)}</b> pts today.</div><span class="btn ghost" style="display:block">See your Pull Party</span></a>`;
  return `<a class="card ppcard" href="/party" data-nav="/party"><div class="label">🎉 Daily bonus</div><div class="pplogo">${PP_LOGO}</div>
    <div class="sub">One category. 60 seconds. Name as many dudes as you can.</div><span class="btn" style="display:block">Play Pull Party</span></a>`;
}
function ppView(v){ ["ppHome", "ppPlay", "ppRes"].forEach(id => $(id).classList.toggle("hide", id !== v)); }
function openParty(){
  const t = todayGame(), p = t !== null ? ppPrompt(t) : null, rec = p ? ppGet(t) : null;
  if(PP && PP.running) return;
  show("party"); ppView("ppHome"); window.scrollTo(0, 0);
  $("ppMain").innerHTML = typeof qpMainNudge === "function" ? qpMainNudge() : "";
  if(!p){ $("ppCard").innerHTML = `<div class="card" style="text-align:center"><p class="sub" style="margin:0">No Pull Party today. Check back tomorrow.</p></div>`; return; }
  if(rec && !rec.done){ ppFinish(t); return; }          // left in the middle of a run: the clock already ran out
  if(rec && rec.done){
    $("ppCard").innerHTML = `<div class="card" style="text-align:center"><div class="label">Today's Pull Party · #${t}</div><div class="qppts" style="margin-top:8px">${ppSum(rec.hits)}</div>
      <div class="sub" style="margin:4px 0 10px">${ppDudes(rec.hits.length)}</div><button class="btn ghost" id="ppSee">See your Pull Party</button></div>`;
    $("ppSee").onclick = () => ppShowResults(t); return;
  }
  const [scope, rule] = (p.sub || "").split(" | ");
  $("ppCard").innerHTML = `<div class="card" style="border-color:var(--cyan,#12c4dc)"><div class="label">Today's category · #${t}</div>
    <div style="margin-top:10px">${p.s && SPORT[p.s] ? `<span class="schip s-${p.s}">${SPORT[p.s]}</span>` : ""}</div>
    <div class="ppq">${esc(p.q)}</div>${scope ? `<div class="sub" style="margin:0">${esc(scope)}${rule ? `<span class="rule">${esc(rule)}</span>` : ""}</div>` : ""}
    <div class="pprules"><span>⏱️ 60 seconds</span><span>🥱 Chalk 10</span><span>🎣 Nice Pull 60</span><span>🦍 Ur a Beast 100</span><span>Misses don't stop the clock</span></div>
    <button class="btn" id="ppGo" style="margin-top:14px">Start the clock</button></div>`;
  $("ppGo").onclick = () => ppStart(t);
}
function ppStart(n){
  const p = ppPrompt(n); if(!p) return;
  if(ppGet(n)) return openParty();
  ppPut(n, { started: Date.now(), hits: [] });
  PP = { n, p, hits: [], seen: new Set(), t0: performance.now(), running: true };
  ppView("ppPlay"); window.scrollTo(0, 0);
  $("ppNum").textContent = `Pull Party · #${n}`;
  $("ppChip").innerHTML = p.s && SPORT[p.s] ? `<span class="schip s-${p.s}">${SPORT[p.s]}</span>` : "";
  $("ppQ").textContent = p.q;
  const [scope, rule] = (p.sub || "").split(" | ");
  $("ppSub").innerHTML = esc(scope || "") + (rule ? `<span class="rule">${esc(rule)}</span>` : "") + `<span class="count">${p.t.flat().length} valid answers</span>`;
  $("ppHits").innerHTML = ""; $("ppMsg").innerHTML = ""; $("ppRun").textContent = "0 pts · 0 dudes";
  const inp = $("ppIn"); inp.value = ""; inp.disabled = false; setTimeout(() => inp.focus(), 30);
  const frame = () => {
    if(!PP || !PP.running) return;
    const t = (performance.now() - PP.t0) / 1000, left = Math.max(0, PP_TIME - t);
    $("ppSecs").textContent = Math.ceil(left);
    $("ppBar").style.width = (left / PP_TIME * 100) + "%";
    $("ppTimer").classList.toggle("low", left <= 10);
    if(left <= 0) return ppEnd();
    PP.raf = requestAnimationFrame(frame);
  };
  PP.raf = requestAnimationFrame(frame);
}
function ppGuess(){
  if(!PP || !PP.running) return;
  const inp = $("ppIn"), text = inp.value.trim(); if(!text) return;
  inp.value = "";
  const r = judge(PP.p, text), wrap = $("ppWrap");
  const bump = () => { wrap.classList.remove("ppshake"); void wrap.offsetWidth; wrap.classList.add("ppshake"); };
  if(r.t >= 0 && r.i !== undefined){
    if(PP.seen.has(r.i)){ $("ppMsg").innerHTML = `Already got <b>${esc(r.name)}</b>.`; bump(); return; }
    const tier = TIERS[r.t], hit = { i: r.i, t: r.t, pts: tier.pts, s: Math.round((performance.now() - PP.t0) / 100) / 10 };
    PP.seen.add(r.i); PP.hits.push(hit);
    const rec = ppGet(PP.n) || { started: Date.now(), hits: [] }; rec.hits = PP.hits; ppPut(PP.n, rec);
    $("ppMsg").innerHTML = "";
    $("ppHits").insertAdjacentHTML("afterbegin", `<div class="pphit"><div>${esc(NAMES[r.i][0])}<small style="color:${tier.color}">${tier.emoji} ${tier.name}</small></div><div class="r" style="color:${tier.color}">+${tier.pts}</div></div>`);
    $("ppRun").textContent = `${ppSum(PP.hits)} pts · ${ppDudes(PP.hits.length)}`;
    try { navigator.vibrate && navigator.vibrate(18); } catch(e) {}
  } else {
    $("ppMsg").innerHTML = r.how === "trim" ? `<b>${esc(r.name)}</b> doesn't make the cut on this one.` : `Nope: <b>${esc(r.name)}</b> doesn't fit.`;
    bump();
  }
}
$("ppIn").addEventListener("keydown", e => { if(e.key === "Enter"){ e.preventDefault(); ppGuess(); } });
function ppEnd(){
  if(!PP) return; PP.running = false; cancelAnimationFrame(PP.raf);
  $("ppIn").disabled = true; $("ppIn").blur(); $("ppSecs").textContent = "0"; $("ppBar").style.width = "0%";
  const n = PP.n; setTimeout(() => ppFinish(n), 450);
}
function ppFinish(n){
  const rec = ppGet(n) || { started: Date.now(), hits: [] }, first = !rec.done;
  rec.done = true; rec.total = ppSum(rec.hits || []); rec.at = rec.at || Date.now(); ppPut(n, rec);
  if(first && !PREVIEW && sb()){
    try { sb().from("party_plays").insert({ game_no: +n, prompt_id: (window.PARTY || {})[String(n)] || null, total: rec.total, dudes: rec.hits.length,
      signed_in: isSignedIn(), results: rec.hits.map(h => ({ i: h.i, t: h.t, pts: h.pts, s: h.s })) }).then(() => {}, () => {}); } catch(e) {}
  }
  PP = null; ppShowResults(n);
}
function ppShowResults(n){
  const p = ppPrompt(n), rec = ppGet(n); if(!p || !rec) return openParty();
  show("party"); ppView("ppRes"); window.scrollTo(0, 0);
  const hits = rec.hits || [], total = ppSum(hits);
  $("ppResLabel").textContent = `🎉 Pull Party · #${n}`;
  $("ppTotal").textContent = total;
  $("ppCount").textContent = `${ppDudes(hits.length)} · ${p.q}`;
  $("ppStrip").textContent = hits.map(h => TIERS[h.t].emoji).join("");
  const counts = [0, 1, 3, 4, 5].map(ti => [ti, hits.filter(h => h.t === ti).length]).filter(([, c]) => c);
  $("ppTierRow").innerHTML = counts.map(([ti, c]) => `<span style="color:${TIERS[ti].color}">${TIERS[ti].emoji} ${c}</span>`).join("");
  $("ppList").innerHTML = `<div class="label" style="margin-bottom:6px">Your dudes</div>` + (hits.length ? hits.map(h => `<div class="qprow"><div><b>${esc(NAMES[h.i][0])}</b><small>${h.s != null ? h.s.toFixed(1) + "s" : ""}</small></div>
      <div class="r" style="color:${TIERS[h.t].color}">${TIERS[h.t].emoji} ${h.pts}</div></div>`).join("") : `<p class="sub" style="margin:4px 0 0">Nobody this time.</p>`);
  const got = new Set(hits.map(h => h.i)), miss = [];
  [[5, 3], [4, 3], [3, 2]].forEach(([ti, k]) => { for(const i of (p.t[ti] || [])){ if(k <= 0) break; if(!got.has(i)){ miss.push([i, ti]); k--; } } });
  $("ppMissed").innerHTML = miss.length ? `<div class="label">Deep pulls you left out there</div><div class="ppmiss">${miss.map(([i, ti]) => `<span style="color:${TIERS[ti].color}">${TIERS[ti].emoji} ${esc(NAMES[i][0])}</span>`).join("")}</div>
      <p class="sub" style="margin:10px 0 0">${p.t.flat().length} valid answers in all.</p>` : "";
  $("ppResMain").innerHTML = typeof qpMainNudge === "function" ? qpMainNudge() : "";
  const strip = hits.map(h => TIERS[h.t].emoji).join("").slice(0, 60);
  $("ppShareText").value = `Nice Pull · Pull Party 🎉 #${n}\nnicepull.io/party?s=ps\n${ppDudes(hits.length)} · ${total} pts\n${strip}`;
  $("ppShareText").classList.add("hide"); $("ppCopy").textContent = "Copy results"; $("ppSend").textContent = "Share ↗";
}
$("ppCopy").onclick = async () => {
  const txt = $("ppShareText").value;
  try { await navigator.clipboard.writeText(txt); $("ppCopy").textContent = "Copied ✓"; }
  catch(e) { $("ppShareText").classList.remove("hide"); $("ppShareText").select(); $("ppCopy").textContent = "Copy the text below"; }
};
$("ppSend").onclick = async () => {
  const txt = $("ppShareText").value;
  if(navigator.share){ try { await navigator.share({ text: txt }); return; } catch(e) { if(e && e.name === "AbortError") return; } }
  try { await navigator.clipboard.writeText(txt); $("ppSend").textContent = "Copied ✓"; } catch(e) { $("ppCopy").click(); }
};
"""

def once(old, new):
    global src
    assert src.count(old) == 1, old[:70]
    src = src.replace(old, new)

once("</head>", CSS + "</head>")
once("  <!-- QUICK PULL bonus game -->", HTML + "\n  <!-- QUICK PULL bonus game -->")
once('    <a href="/quick" data-nav="/quick">⚡ Quick Pull</a>\n', '    <a href="/quick" data-nav="/quick">⚡ Quick Pull</a>\n    <a href="/party" data-nav="/party">🎉 Pull Party</a>\n')
once('    <div id="giftStart"></div>\n', '    <div id="giftStart"></div>\n    <div id="ppStart"></div>\n')
once('    <div id="giftRes"></div>\n', '    <div id="giftRes"></div>\n    <div id="ppAfter"></div>\n')
once('const show = id => { ["start","archive","play","reveal","results","stats","boards","bonus","bonusRes","quickHome"]',
     'const show = id => { ["start","archive","play","reveal","results","stats","boards","bonus","bonusRes","quickHome","party"]')
once('const npVisible = () => ["start","archive","play","reveal","results","stats","boards","bonus","bonusRes","quickHome"]',
     'const npVisible = () => ["start","archive","play","reveal","results","stats","boards","bonus","bonusRes","quickHome","party"]')
once('bonus: "/quick", bonusRes: "/quick", quickHome: "/quick" };', 'bonus: "/quick", bonusRes: "/quick", quickHome: "/quick", party: "/party" };')
once('return (v === "play" && !locked) || (v === "bonus" && QP && !QP.locked); };', 'return (v === "play" && !locked) || (v === "bonus" && QP && !QP.locked) || (v === "party" && PP && PP.running); };')
once('    if(path === "/quick") openQuick(location.hash === "#board" ? "board" : null);\n',
     '    if(path === "/quick") openQuick(location.hash === "#board" ? "board" : null);\n    else if(path === "/party") openParty();\n')
once("window.BONUS = d.bonus || {};", "window.BONUS = d.bonus || {}; window.PARTY = d.party || {};")
# homepage card: today's Pull Party sits under the Quick Pull card
i = src.index('setTimeout(() => { try { if(rec) renderGift("giftStart", t);')
j = src.index("\n", i)
src = src[:j] + '\n  setTimeout(() => { try { if($("ppStart")) $("ppStart").innerHTML = ppCardHTML(t); } catch(e) {} }, 0);' + src[j:]
# after the main game's results
once('  setTimeout(() => { try { renderGift("giftRes", gameNo); } catch(e) {} }, 0);\n',
     '  setTimeout(() => { try { renderGift("giftRes", gameNo); } catch(e) {} }, 0);\n  setTimeout(() => { try { $("ppAfter").innerHTML = gameNo === todayGame() ? ppCardHTML(gameNo) : ""; } catch(e) {} }, 0);\n')
# game code: Pull Party goes before the address router so /party can open it on landing
k = src.index("// ---------- real addresses (Austin, Dec 25, 2026) ----------")
src = src[:k] + JS + "\n" + src[k:]
open("index.html", "w", encoding="utf-8").write(src)
print("spliced")
