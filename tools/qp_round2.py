"""Quick Pull review round 1 -> re-deal (Austin sorted games #35-54 on Dec 28: 54 good, 16 tweaks, 30 gone)."""
import json,random,re,collections,sys
R=json.load(open('/home/claude/qa/reviewed.json'))
P='data.json'; raw=open(P,encoding='utf-8').read(); D=json.loads(raw); bo=D['bonus']
strip=lambda q:{k:q[k] for k in('s','q','o','a','x')}
kind=lambda q:('most' if re.search(r'\bmost\b|record for|How many',q['q']) else 'nick' if q['q'].startswith('Who was "') else 'never' if 'never' in q['q'] else 'school' if 'college' in q['q'] or 'school' in q['q'] else 'champ' if 'Which team ' in q['q'] else q['id'] if 'id' in q else q['q'])
good=[q for q in R if q['v']=='g']; tw=[q for q in R if q['v']=='t']
first=[q for q in good if q['g']==35]; rest=[q for q in good if q['g']!=35]
def ok(g):
    s=collections.Counter(q['s'] for q in g); k=collections.Counter(kind(q) for q in g); a=[q['o'][q['a']] for q in g]
    return max(s.values())<=2 and max(k.values())==1 and len(set(a))==5
def order(g,rng):
    for _ in range(400):
        rng.shuffle(g)
        if all(g[i]['a']!=g[i+1]['a'] and g[i]['s']!=g[i+1]['s'] for i in range(4)): return g
def deal(seed):
    rng=random.Random(seed); pool=rest[:]; rng.shuffle(pool); games=[]
    for n in range(10):
        g=first[:] if n==0 else []
        cnt=collections.Counter(q['s'] for q in pool)
        for q in sorted(pool,key=lambda q:(-cnt[q['s']],rng.random())):
            if len(g)==5: break
            t=g+[q]
            s=collections.Counter(x['s'] for x in t); k=collections.Counter(kind(x) for x in t if x not in first)
            if max(s.values())<=2 and max(k.values())==1 and q['o'][q['a']] not in [x['o'][x['a']] for x in g] and not(n==0 and kind(q) in('most','never')): g.append(q)
        if len(g)<5: return None
        for q in g:
            if q in pool: pool.remove(q)
        g=order(g,rng)
        if not g: return None
        games.append(g)
    return games,pool
for seed in range(20000):
    r=deal(seed)
    if r: break
else: sys.exit('no deal')
games,left=r; print('seed',seed,'left',len(left))
for i,g in enumerate(games): bo[str(35+i)]={"title":"Quick Pull","q":[strip(q) for q in g]}
# #45-48: the 4 approved leftovers plus the 16 waiting on tweaks. #49-54 stay empty until the replacements are approved.
rng=random.Random(3); mix=left+tw
for _ in range(20000):
    rng.shuffle(mix); gs=[mix[i*5:i*5+5] for i in range(4)]
    if all(max(collections.Counter(q['s'] for q in g).values())<=2 for g in gs):
        o=[order(g[:],rng) for g in gs]
        if all(o): break
else: sys.exit('no mix')
for i,g in enumerate(o): bo[str(45+i)]={"title":"Quick Pull","q":[strip(q) for q in g]}
for g in range(49,55): del bo[str(g)]
open(P,'w',encoding='utf-8').write(json.dumps(D,ensure_ascii=False,separators=(',',':'))+('\n' if raw.endswith('\n') else ''))
for g in range(35,45): print(g,[q['q'][:46]+' -> '+q['o'][q['a']] for q in bo[str(g)]['q']])
