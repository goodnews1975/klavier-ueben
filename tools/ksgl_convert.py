import sys, os, re, glob, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from midiread import read

HERE = os.path.dirname(os.path.abspath(__file__))
md = open(os.path.join(HERE, 'ksgl_titel.md'), encoding='utf-8').read()
titles = {}
for m in re.finditer(r'^> \| (.+?) \| (\d+) \| \[Text\].*?\[Melodie\]\(.*?/midi/([\d_]+)\.mid\)', md, re.M):
    titles[int(m.group(2))] = (m.group(1).strip(), m.group(3))

SHARP = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
FLAT  = ['C','Db','D','Eb','E','F','Gb','G','Ab','A','Bb','B']
def name(p, flats):
    return (FLAT if flats else SHARP)[p % 12] + str(p // 12 - 1)

def pieces(dur, allowed):
    out = []
    while dur > 1e-9:
        for a in allowed:
            if a <= dur + 1e-9: out.append(a); dur -= a; break
        else: raise ValueError('cannot split %r' % dur)
    return out

def fmt(x):
    return ('%g' % x)

songs = []; problems = []
for f in sorted(glob.glob(os.path.join(HERE, 'ksgl_mid', '*.mid'))):
    base = os.path.basename(f)[:-4]
    nrs = [int(x) for x in base.split('_')]
    m = read(f); div = m['div']
    meta = [x for t in m['tracks'] for x in t['meta']]
    t0 = [x for x in meta if x[1] == 'time' and x[0] == 0]
    num, den = t0[-1][2], t0[-1][3]
    keys = [x for x in meta if x[1] == 'key']
    flats = bool(keys) and keys[0][2] < 0
    tempos = [x for x in meta if x[1] == 'tempo']
    bpm = round(60e6 / tempos[0][2]) if tempos else 84
    sop = [t for t in m['tracks'] if t['name'].lower().startswith('sop')][0]
    ns = sorted(sop['notes'])
    bar = num * 4 / den                       # beats per bar
    allowed = [x for x in [6, 4, 3, 2, 1.5, 1, 0.75, 0.5, 0.25] if x <= bar]
    toks = []; cur_meas = None; prev_end = None
    def emit(tok, meas):
        global cur_meas
    for (s, d, p, ch) in ns:
        on, dur = s / div, d / div
        if prev_end is not None and on > prev_end + 1e-9:
            ns_rest = [(prev_end, on - prev_end, None)]
        else:
            ns_rest = []
        for (o, du, pp) in ns_rest + [(on, dur, p)]:
            t = o; left = du
            segs = []
            while left > 1e-9:
                meas = int(t // bar + 1e-9)
                room = (meas + 1) * bar - t
                take = min(room, left)
                for k in pieces(take, allowed): segs.append((meas, k))
                t += take; left -= take
            for i, (meas, k) in enumerate(segs):
                if cur_meas is None: cur_meas = meas
                while cur_meas < meas: toks.append('|'); cur_meas += 1
                if pp is None: toks.append('R:' + fmt(k))
                else: toks.append(name(pp, flats) + ':' + fmt(k) + ('~' if i < len(segs) - 1 else ''))
        prev_end = on + dur
    lo, hi = min(n[2] for n in ns), max(n[2] for n in ns)
    if lo < 48 or hi > 84: problems.append((base, 'range', lo, hi))
    # bar sums
    bars = ' '.join(toks).split('|')
    sums = [sum(float(x.split(':')[1].rstrip('~')) for x in b.split()) for b in bars]
    for i, sm in enumerate(sums):
        if abs(sm - bar) > 1e-9 and i not in (0, len(sums) - 1): problems.append((base, 'bar', i + 1, sm))
    # total duration check
    total = sum(sums); expect = (ns[-1][0] + ns[-1][1] - ns[0][0]) / div
    if abs(total - expect) > 1e-9: problems.append((base, 'total', total, expect))
    t1 = titles.get(nrs[0])
    if not t1: problems.append((base, 'notitle')); continue
    if t1[1] != base: problems.append((base, 'file mismatch', t1[1]))
    also = [[n, titles[n][0]] for n in nrs[1:] if n in titles]
    songs.append({'id': 'gl' + '%03d' % nrs[0], 'nr': nrs, 'title': t1[0], 'also': also,
                  'time': '%d/%d' % (num, den), 'tempo': min(bpm, 80), 'notes': ' '.join(toks), 'bars': len(bars)})

print('songs', len(songs), 'problems', problems)
songs.sort(key=lambda s: s['nr'][0])
def js(s):
    also = ', '.join("[%d,%s]" % (n, json.dumps(t, ensure_ascii=False)) for n, t in s['also'])
    return ("  { id:'%s', nr:[%s], title:%s, also:[%s], time:'%s', tempo:%d,\n    notes:'%s' }"
            % (s['id'], ','.join(map(str, s['nr'])), json.dumps(s['title'], ensure_ascii=False), also, s['time'], s['tempo'], s['notes']))
out = ('/* =====================================================================\n'
       '   GEISTLICHE LIEDER – melodies (soprano) of the "Kleine Sammlung geistlicher Lieder",\n'
       '   taken from the MIDI files 147geistlichelieder.zip (bruederbewegung.de). nr = song numbers\n'
       '   that share this melody. A note ending with ~ is held (tied) into the next note.\n'
       '   ===================================================================== */\n'
       'const HYMNS = [\n' + ',\n'.join(js(s) for s in songs) + '\n];\n')
open(os.path.join(HERE, 'hymns.js'), 'w', encoding='utf-8', newline='\n').write(out)
print('bytes', len(out.encode('utf-8')))
print('titles found', len(titles))
for s in songs[:3]: print(js(s)[:400])
