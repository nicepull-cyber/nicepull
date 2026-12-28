#!/usr/bin/env python3
"""Nice Pull repeat check (Austin's rule, Dec 27, 2026: zero repeats, ever).

Two questions count as a repeat when any of these hold:
  * same bank id
  * their answer pools overlap heavily (Jaccard >= 0.30 on answer names), e.g. "Pitched a perfect game"
    vs "Threw a perfect game", "Won a major in the 2010s" vs "Won a major since 2000"
  * the wording is nearly the same and one pool sits almost inside the other
    (word overlap >= 0.75 and containment >= 0.80), e.g. "Caught a pass from Favre" vs "Caught a TD pass from Favre"
Broad-vs-narrow pairs like "Played for a Florida team" vs "Played for the Jaguars" are fine.

Pull Party (data.json "party") questions are checked against the main game the same way.
Quick Pull: no two questions with the same wording, and no repeat of the same question with its answer.

Usage:  python3 tools/dupcheck.py            # checks the whole schedule (games 1-156) + Quick Pull; exit 1 on any repeat
        python3 tools/dupcheck.py --from 33  # only report repeats that involve games >= 33 (past games can't change)
        python3 tools/dupcheck.py --from auto  # from tomorrow's game on (what CI runs)
Note: the schedule is a 156-game loop, so Game 157 (May 1, 2027) would replay Game 1. Add new games before then.
"""
import json, re, sys, itertools, os, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
STOP = set("a an the in of for or and with to his her nfl nba mlb nhl played pitched threw had won was who name made get got".split())
JAC, WORD, CONT = 0.30, 0.75, 0.80
CYCLE, OFFSET = 156, 79          # index.html: Game N = schedule[(N-1+79) % 156]

def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9 ]", "", s).strip()

def words(q):
    return set(w for w in re.findall(r"[a-z0-9,+'.]+", q.lower()) if w not in STOP)

class Checker:
    def __init__(self, data):
        self.D = data; self.B = data["bank"]; self.N = data["names"]
        self.BID = {p["id"]: k for k, p in enumerate(self.B)}
        self._ans = {}
    def ans(self, k):
        if k not in self._ans:
            self._ans[k] = set(norm(self.N[j][0]) for t in self.B[k]["t"] for j in t)
        return self._ans[k]
    def why(self, a, b):
        """reason string if prompts a and b (bank indexes) are a repeat, else None"""
        if a == b: return "same question"
        A, Bs = self.ans(a), self.ans(b)
        if A and Bs:
            inter = len(A & Bs); jac = inter / len(A | Bs); cont = inter / min(len(A), len(Bs))
            if jac >= JAC: return f"answers overlap {jac:.0%}"
            wa, wb = words(self.B[a]["q"]), words(self.B[b]["q"])
            ws = len(wa & wb) / max(1, len(wa | wb))
            if ws >= WORD and cont >= CONT: return f"same wording, {cont:.0%} of answers shared"
        return None
    def game(self, n):
        return self.D["schedule"][(n - 1 + OFFSET) % CYCLE]

def played_extra():
    p = os.path.join(HERE, "played_extra.json")      # questions that ran for part of a day, then got swapped out
    return json.load(open(p)) if os.path.exists(p) else {}

def main():
    start = 1
    if "--from" in sys.argv:
        v = sys.argv[sys.argv.index("--from") + 1]
        if v == "auto":   # tomorrow's game, Mountain time (Game 1 = Nov 26, 2026); today's and older games already ran
            import datetime
            today = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=7)).date()
            v = (today - datetime.date(2026, 11, 26)).days + 2
        start = int(v)
    D = json.load(open(os.path.join(ROOT, "data.json"), encoding="utf-8"))
    C = Checker(D)
    items = []
    for g in range(1, CYCLE + 1):
        for k in C.game(g): items.append((g, k))
    for g, pid in D.get("party", {}).items():            # Pull Party questions count as used on their day too
        if pid in C.BID: items.append((int(g), C.BID[pid]))
    for g, ids in played_extra().items():
        for pid in ids:
            if pid in C.BID: items.append((int(g), C.BID[pid]))
    bad = 0
    for (g1, a), (g2, b) in itertools.combinations(items, 2):
        if g1 == g2 or max(g1, g2) < start: continue
        r = C.why(a, b)
        if r:
            bad += 1
            print(f"REPEAT  #{g1} {C.B[a]['id']} \"{C.B[a]['q']}\"  <->  #{g2} {C.B[b]['id']} \"{C.B[b]['q']}\"  ({r})")
    seen = {}
    for g, v in D.get("bonus", {}).items():
        for q in v["q"]:
            key = norm(q["q"])
            if key in seen and int(g) >= start: bad += 1; print(f"QUICK PULL REPEAT  #{seen[key]} and #{g}: {q['q']}")
            seen.setdefault(key, g)
    print(f"{bad} repeat(s)" if bad else "no repeats")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
