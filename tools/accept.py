import re, json, collections
src = open('align.py', encoding='utf-8').read().split('results = {}')[0]
exec(src)
results = {}; rows = []
for m in re.finditer(r"id:'(gl\d+)', nr:\[([\d,]+)\].*?time:'(\d+)/(\d+)'.*?notes:'([^']*)'", H, re.S):
    hid = m.group(1); nrs = [int(x) for x in m.group(2).split(',')]
    bar = int(m.group(3)) * 4 / int(m.group(4)); notes = melody(m.group(5))
    results[hid] = {}
    for nr in nrs:
        vs = []
        for vi, v in enumerate(L[str(nr)]['verses']):
            syl = syll_text('\n'.join(v)); out, cost, mel, mer = align(notes, syl, bar)
            exp = sum(1 for j, o in enumerate(out) if o is None and (notes[j]['dur'] >= 1 or notes[j]['restBefore'])) if out else 99
            ok = out is not None and mer <= 2 and exp <= 2
            rows.append((hid, nr, vi+1, len(notes), len(syl), mel, mer, exp, ok))
            vs.append(render(out, syl) if ok else None)
        results[hid][nr] = vs
print(collections.Counter(r[-1] for r in rows))
print('melodies fully ok', sum(1 for h in results.values() if all(all(v is not None for v in vs) for vs in h.values())), 'of', len(results))
print('numbers with all verses ok', sum(1 for h in results.values() for vs in h.values() if all(v is not None for v in vs)), 'of 147')
print('numbers with verse 1 ok', sum(1 for h in results.values() for vs in h.values() if vs[0] is not None))
json.dump(results, open('ksgl_align.json', 'w', encoding='utf-8'), ensure_ascii=False)
import sys
for r in rows:
    if r[0] in sys.argv[1:]: print(r)
for h in sys.argv[1:]:
    for nr, vs in results[h].items(): print(h, nr, vs[0])
