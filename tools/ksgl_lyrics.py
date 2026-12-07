import re, html, json, glob, os, sys
D = sys.argv[1]
songs = {}
for f in sorted(glob.glob(os.path.join(D, '*.html'))):
    s = open(f, encoding='latin-1').read()
    parts = re.split(r'<a name="(\d+)"></a>', s)
    for i in range(1, len(parts), 2):
        nr = int(parts[i]); body = parts[i+1].split('<hr')[0]
        paras = re.findall(r'<p>(.*?)</p>', body, re.S)
        verses, attr = [], ''
        for p in paras:
            if 'size="+1"' in p and 'Lied ' in re.sub('<[^>]+>', '', p) and '<b>' in p: continue
            txt = re.sub(r'<br\s*/?>', '\n', p)
            txt = html.unescape(re.sub(r'<[^>]+>', '', txt))
            lines = [l.strip() for l in txt.split('\n') if l.strip()]
            if not lines: continue
            if 'size="+1"' in p: verses.append(lines)
            else: attr = ' '.join(lines)
        songs[nr] = {'verses': verses, 'attr': attr}
print(len(songs), 'songs', file=sys.stderr)
json.dump(songs, open(os.path.join(D, '..', 'ksgl_lyrics.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
# authorship check: any year of death > 1955 or no years at all
for nr in sorted(songs):
    a = songs[nr]['attr']; text_part = re.split(r'·|Melodie', a)[0]
    yrs = [int(y) for y in re.findall(r'\d{4}[–-](\d{4})', text_part)]
    if not songs[nr]['verses']: print(nr, 'NO VERSES', file=sys.stderr)
    if not yrs or max(yrs) > 1955 or 'unbekannt' in text_part:
        print(nr, '|', text_part.strip()[:150], file=sys.stderr)
