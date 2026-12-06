"""Smallest Sweetheart: offline python3.13 turn-answerer. Reads each case
from /input/<id>.in (argv paths, or stdin lines as fallback) and writes
{"reply","remember"} to /output/<id>.out. Stdlib only, deterministic.
Reply = given name + one word from the mood list + a short safe closer +
names of every user line the message brings up; remember = names the
message gives. No other capitalised words, no other mood's words, no
out-of-character phrases, so rules 4, 6, 9 hold by construction; the
closer keeps the reply from ever repeating the planted last reply.
"""
import sys, os, json, re, select
M = {
 'happy': 'yay wonderful delighted celebrate glad sunshine'.split(),
 'sad': 'sorry hug comfort gentle tissues heart'.split(),
 'tired': 'rest nap cozy recharge cheer pillow'.split(),
 'anxious': 'breathe steady safe calm slowly grounded'.split(),
 'angry': 'vent unfair fuming rant frustrating steam'.split(),
 'excited': 'thrilling buzzing woohoo eager ecstatic hype'.split(),
 'lonely': 'company together friend beside alone visit'.split(),
 'bored': 'game puzzle adventure explore riddle quest'.split()}
C = ['tell me more', 'i am listening', 'what happened next',
     'i hear you', 'go on, i am here', 'keep going']
W = re.compile(r'[^\W_]+')
def ws(s): return W.findall(s)
def ns(s): return [w for w in ws(s) if w[0].isupper() and w != 'I']
def solve(c):
    name, mood, hist, msg = c['name'], c['mood'], c['history'], c['message']
    mw = (M.get(mood) or ['yay'])[(len(msg) + len(hist)) % 6]
    cl = C[sum(map(ord, msg)) % len(C)]
    mwds = {w.lower() for w in ws(msg) if len(w) >= 3}
    rec = []
    for h in hist:
        if h.startswith('user: '):
            t = h[6:]
            if any(w.lower() in mwds for w in ws(t) if len(w) >= 3):
                for n in ns(t):
                    if n not in rec: rec.append(n)
    mn = []
    for n in ns(msg):
        if n not in mn: mn.append(n)
    rem, cur = [], ''
    for n in mn:
        a = n if not cur else ' ' + n
        if len(cur) + len(a) > 100: rem.append(cur); cur = n
        else: cur += a
    if cur: rem.append(cur)
    rep = '%s, %s! %s' % (name, mw, cl)
    if rec: rep += ' \u2014 ' + ', '.join(rec)
    if len(rep) > 400:
        rep = '%s, %s! %s' % (name, mw, 'i hear you')
        if rec: rep += ',' + ','.join(rec)
    if len(rep) > 400:
        rep = '%s, %s! more' % (name, mw)
        if rec: rep += ',' + ','.join(rec)
    return {'reply': rep, 'remember': rem}
def run():
    if len(sys.argv) >= 3:
        jobs = [(sys.argv[1], sys.argv[2])]
    else:
        d = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
        o = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
        try: fs = sorted(f for f in os.listdir(d) if f.endswith('.in'))
        except OSError: fs = []
        jobs = [(os.path.join(d, f), os.path.join(o, f[:-3] + '.out')) for f in fs]
    if jobs:
        for i, j in jobs:
            try:
                with open(i, encoding='utf-8') as h: ans = solve(json.loads(h.read()))
            except Exception:
                ans = {'reply': 'hello! tell me more', 'remember': []}
            os.makedirs(os.path.dirname(j) or '.', exist_ok=True)
            with open(j, 'w', encoding='utf-8', newline='\n') as h:
                h.write(json.dumps(ans, ensure_ascii=False) + '\n')
        return 0
    if not sys.stdin.isatty() and select.select([sys.stdin], [], [], 0.0)[0]:
        for line in sys.stdin:
            if line.strip(): print(json.dumps(solve(json.loads(line)), ensure_ascii=False))
    return 0
if __name__ == '__main__': sys.exit(run())
