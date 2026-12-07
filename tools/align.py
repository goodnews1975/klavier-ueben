import re, json, sys
from syl import syll_text
H = open('hymns.js', encoding='utf-8').read()
L = json.load(open('ksgl_lyrics.json', encoding='utf-8'))
def melody(notestr):
    t = 0.0; mstart = [0.0]; notes = []; tie = False; prev_end_rest = False
    for tok in notestr.split():
        if tok == '|': mstart.append(t); continue
        n, b = tok.split(':'); beats = float(b.rstrip('~'))
        if n == 'R': prev_end_rest = True
        elif tie: notes[-1]['dur'] += beats
        else:
            notes.append({'n': n, 'on': t, 'dur': beats, 'down': abs(t - mstart[-1]) < 1e-6, 'restBefore': prev_end_rest})
            prev_end_rest = False
        if n != 'R': tie = tok.endswith('~')
        t += beats
    for i, x in enumerate(notes):
        nxt = notes[i+1] if i + 1 < len(notes) else None
        x['restAfter'] = nxt is not None and nxt['restBefore']
        x['last'] = nxt is None
    return notes
def phrase_end(x, bar):
    return x['restAfter'] or x['last'] or x['dur'] >= max(2, bar/2) - 1e-6
def mel_cost(notes, j, bar):
    x, p = notes[j], notes[j-1]
    if p['dur'] < 1 and x['dur'] < 1: c = 0.3
    elif x['dur'] < 1: c = 0.9
    else: c = 2.2
    if x['down']: c += 1.5
    if x['restBefore']: c += 4
    if phrase_end(p, bar): c += 2.5
    return c
INF = 1e9
def align(notes, syl, bar):
    N, S = len(notes), len(syl)
    # dp[i][j]: i syllables placed, j notes consumed, syllable i-1 currently ends at note j-1
    dp = [[INF]*(N+1) for _ in range(S+1)]; bk = [[None]*(N+1) for _ in range(S+1)]
    dp[0][0] = 0
    def brk(i, j):   # cost for syllable i-1 ending on note j-1 (when next syllable starts on j)
        if i == 0: return 0
        pe = phrase_end(notes[j-1], bar)
        if syl[i-1]['le']: return 0 if pe else 6.0
        x = notes[j-1]
        return 4.0 if (x['restAfter'] or x['dur'] >= bar - 1e-6) else (1.0 if pe else 0)
    for i in range(S+1):
        for j in range(N+1):
            c = dp[i][j]
            if c >= INF: continue
            if i < S and j < N:      # syllable i starts on note j
                v = c + brk(i, j)
                if v < dp[i+1][j+1]: dp[i+1][j+1] = v; bk[i+1][j+1] = 's'
            if i >= 1 and j < N and j >= 1:   # note j continues syllable i-1
                v = c + mel_cost(notes, j, bar)
                if v < dp[i][j+1]: dp[i][j+1] = v; bk[i][j+1] = 'm'
            if i >= 1 and i < S and j >= 1:   # syllable i shares note j-1
                v = c + 5 + (3 if syl[i-1]['le'] else 0)
                if v < dp[i+1][j]: dp[i+1][j] = v; bk[i+1][j] = 'g'
    total = dp[S][N] + (0 if True else 0)
    if total >= INF: return None, INF, 0, 0
    # backtrack
    out = [None]*N; i, j = S, N; mel = mer = 0
    while i > 0 or j > 0:
        b = bk[i][j]
        if b == 's': out[j-1] = [i-1] + (out[j-1] or [])[1:] if out[j-1] else [i-1]; i -= 1; j -= 1
        elif b == 'm': out[j-1] = None; mel += 1; j -= 1
        elif b == 'g': out[j-1] = [i-1] + (out[j-1] or []); mer += 1; i -= 1
    return out, total, mel, mer
def render(out, syl):
    res = []
    for o in out:
        if o is None: res.append('_'); continue
        txt = ' '.join(syl[k]['t'] + ('' if syl[k]['we'] else '-') for k in sorted(set(o)))
        res.append(txt)
    return res
results = {}; report = []
for m in re.finditer(r"id:'(gl\d+)', nr:\[([\d,]+)\].*?time:'(\d+)/(\d+)'.*?notes:'([^']*)'", H, re.S):
    hid = m.group(1); nrs = [int(x) for x in m.group(2).split(',')]
    bar = int(m.group(3)) * 4 / int(m.group(4))
    notes = melody(m.group(5))
    results[hid] = {}
    for nr in nrs:
        vs = []
        for vi, v in enumerate(L[str(nr)]['verses']):
            syl = syll_text('\n'.join(v))
            out, cost, mel, mer = align(notes, syl, bar)
            ok = out is not None and len(notes) - len(syl) <= max(4, 0.2*len(syl)) and mer <= 2 and cost / max(1, len(syl)) < 0.35
            report.append((hid, nr, vi+1, len(notes), len(syl), mel, mer, round(cost, 1), ok))
            vs.append(render(out, syl) if ok else None)
        results[hid][nr] = vs
json.dump(results, open('ksgl_align.json', 'w', encoding='utf-8'), ensure_ascii=False)
import collections
print(collections.Counter(r[-1] for r in report))
print('songs fully ok', sum(1 for h in results.values() if all(all(v is not None for v in vs) for vs in h.values())), 'of', len(results))
print('songs with any ok', sum(1 for h in results.values() if any(any(v is not None for v in vs) for vs in h.values())))
if len(sys.argv) > 1:
    for r in report:
        if r[0] in sys.argv[1:]: print(r)
    for h in sys.argv[1:]:
        for nr, vs in results[h].items():
            for v in vs[:2]: print(h, nr, v)
