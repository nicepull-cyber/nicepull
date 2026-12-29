// Rebuilds the COMMON list in index.html: one-word names that, typed blind, land a Nice Pull or deeper on MIN% of live questions.
// Run: node tools/common_names.js   (prints the list; paste it into COMMON)
const fs = require("fs"), path = require("path"), root = path.join(__dirname, "..");
const d = JSON.parse(fs.readFileSync(path.join(root, "data.json"))), MIN = 15;
const norm = s => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]/g, "").replace(/(jr|sr|iii|ii|iv)$/, "");
const lastOf = s => { const p = s.replace(/\s+(Jr\.?|Sr\.?|III|II|IV)$/, "").trim().split(/\s+/); return norm(p[p.length - 1]); };
const firstOf = s => norm(s.trim().split(/\s+/)[0]);
const L = d.names.map(n => [...new Set(n.map(lastOf))]), F = d.names.map(n => [...new Set(n.map(firstOf))]);
const P = d.bank.filter(p => !p.retired && !["team", "nick", "place"].includes(p.kind)), deep = new Map(), add = k => deep.set(k, (deep.get(k) || 0) + 1);
for(const p of P){
  const last = new Map(), first = new Map();
  p.t.forEach((t, ti) => t.forEach(i => { L[i].forEach(l => { if(!last.has(l) || ti < last.get(l)) last.set(l, ti); }); F[i].forEach(f => first.set(f, first.has(f) ? -1 : ti)); }));
  for(const [l, t] of last) if(t >= 3) add(l);
  for(const [f, t] of first) if(t >= 3 && f.length >= 5 && !last.has(f)) add(f);   // a first name only counts when one guy fits
}
console.log([...deep].filter(x => 100 * x[1] / P.length >= MIN).map(x => x[0]).sort().join(" "));
