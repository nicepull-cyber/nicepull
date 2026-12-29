"""Austin's written feedback on the 16 'needs tweaks' Quick Pull questions (Dec 28), applied. Fills #45-48; two approved extras wait."""
import json,random,collections,sys
P='data.json'; raw=open(P,encoding='utf-8').read(); D=json.loads(raw); bo=D['bonus']
rng=random.Random(28)
def mk(s,q,right,wrong,x):
    o=[right]+wrong; rng.shuffle(o); return dict(s=s,q=q,o=o,a=o.index(right),x=x)
pair1=[mk("NFL","Which was the first NFL team to go 0-16?","Lions",["Raiders","Browns","Buccaneers"],"They finished it off with a loss in Green Bay in 2008."),
       mk("NFL","Who was the second NFL team to go 0-16?","Browns",["Jaguars","Rams","Dolphins"],"2017. They'd gone 1-15 the year before.")]
pair2=[mk("Crossover","In bowling, what are three strikes in a row called?","A turkey",["A trifecta","A gobbler","A hambone"],"The story goes that bowling alleys used to give away turkeys for it."),
       mk("Crossover","What about four strikes in a row in bowling?","A hambone",["A trifecta","A gobbler","A grand slam"],"Some bowlers just call it a four-bagger.")]
new=[mk("NFL","Which of these teams has never played in a Super Bowl?","Lions",["Falcons","Vikings","Chargers"],"Detroit is still waiting."),
 mk("MLB","Which team did the Cubs beat to end their 108-year drought?","Indians",["Blue Jays","Royals","Red Sox"],"Game 7 in extra innings, 2016."),
 mk("NBA","Jordan's Flu Game was against which team?","Jazz",["Lakers","SuperSonics","Suns"],"Game 5 of the 1997 Finals. 38 points."),
 mk("MLB","The Washington Nationals used to be which team?","Montreal Expos",["Washington Senators","Seattle Pilots","St. Louis Browns"],"The Expos moved to D.C. after the 2004 season."),
 mk("NBA","What was the Utah Jazz's first city?","New Orleans",["Kansas City","Buffalo","Minneapolis"],"The New Orleans Jazz, 1974. The name made a lot more sense there."),
 mk("NFL","The Ice Bowl was the 1967 NFL title game. Who did the Packers beat?","Cowboys",["Bears","Giants","Rams"],"It was played in Green Bay, well below zero."),
 mk("MLB","Who was the first player to 4,000 career hits?","Ty Cobb",["Pete Rose","Babe Ruth","Ichiro"],"Rose passed him in 1985, but Cobb got there first."),
 mk("NFL","Whose nickname was \"Sweetness\"?","Walter Payton",["Barry Sanders","Gale Sayers","Tony Dorsett"],"Gale Sayers was \"The Kansas Comet.\""),
 mk("MLB","The Houston Astros were first called the Houston what?","Colt .45s",["Senators","Oilers","Rangers"],"They became the Astros when the Astrodome opened in 1965."),
 mk("MLB","Who was the first unanimous Baseball Hall of Famer?","Mariano Rivera",["Ty Cobb","Hank Aaron","Ken Griffey Jr."],"2019. Jeter missed by one vote the next year."),
 mk("MLB","In The Sandlot, whose signature is on the ball?","Babe Ruth",["Mickey Mantle","Lou Gehrig","Willie Mays"],"The kids called him \"the Great Bambino.\""),
 mk("NFL","Which of these QBs never won a Super Bowl?","Dan Marino",["Jim Plunkett","Mark Rypien","Jeff Hostetler"],"Marino's only Super Bowl was a loss to the 49ers."),
 mk("Golf","The Ryder Cup is the U.S. against whom?","Europe",["The Commonwealth","The International team","Great Britain"],"Europe since 1979. The International team plays the U.S. in the Presidents Cup."),
 mk("NBA","Which broadcaster's signature call is \"BANG!\"?","Mike Breen",["Kevin Harlan","Marv Albert","Reggie Miller"],"He saves it for the big threes.")]
R=json.load(open('/home/claude/qa/reviewed.json')); good={q['q'] for q in R if q['v']=='g'}
left=[q for g in range(45,49) for q in bo[str(g)]['q'] if q['q'] in good]; assert len(left)==4
singles=new+left; assert len(singles)+4==22
ANS=lambda q:q['o'][q['a']]
for t in range(200000):
    for q in new+pair1+pair2:      # re-deal the answer spots too
        r=ANS(q); rng.shuffle(q['o']); q['a']=q['o'].index(r)
    rng.shuffle(new); rng.shuffle(left); extra=left[2:]; singles=new+left[:2]; rng.shuffle(singles); a=singles[:3]; b=singles[3:6]; c=singles[6:11]; d=singles[11:16]
    gs=[]
    for core,pair in((a,pair1),(b,pair2),(c,None),(d,None)):
        i=rng.randrange(4) if pair else 0
        g=core[:i]+pair+core[i:] if pair else core[:]
        gs.append(g)
    if any(any(m>2 for m in collections.Counter(q['s'] for q in g).values()) for g in gs): continue
    if any(len({ANS(q) for q in g})<5 for g in gs): continue
    if any(g[k]['s']==g[k+1]['s'] and not(g[k] in pair1 or g[k] in pair2) for g in gs for k in range(4)): continue
    if any(g[k]['a']==g[k+1]['a'] for g in gs for k in range(4)): continue
    if any('0-16' in q['q'] for q in gs[0]) and any(ANS(q)=='Lions' and 'never' in q['q'] for q in gs[0]): continue
    break
else: sys.exit('no deal')
for n,g in enumerate(gs): bo[str(45+n)]={"title":"Quick Pull","q":g}
json.dump(extra,open('tools/qp_approved_extra.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(P,'w',encoding='utf-8').write(json.dumps(D,ensure_ascii=False,separators=(',',':'))+('\n' if raw.endswith('\n') else ''))
for n,g in enumerate(gs):
    print('#',45+n)
    for q in g: print('  ',q['q'],'|',' / '.join(q['o']),'->',ANS(q))
print('extra',[q['q'] for q in extra])
# drop Claude's unapproved rewrites from the repo; keep only the 30 new candidates
c=json.load(open('tools/qp_round2_candidates.json')); json.dump([q for q in c if 'was' not in q],open('tools/qp_round2_candidates.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
