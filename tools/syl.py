import re, json
V = 'aeiouyäöüAEIOUYÄÖÜ'
DIPH = ['eu','äu','ei','ai','au','ie','ey','ay','aa','ee','oo']
UNITS = ['sch','ch','ck','ph','th','qu']
ONSET2 = {'bl','br','dr','fl','fr','gl','gr','kl','kr','pl','pr','tr','schl','schm','schn','schr','schw','sp','st','zw','kn','chr'}
ONSET3 = {'spr','str','spl','schl','schr','schm','schn','schw'}
PREFIX = [('ver',None),('zer',None),('ent',None),('vor',None),('un',None),('er',None),('be','e'),('ge','e')]
def syll_word(w):
    """split a word (letters only, may keep apostrophes) into syllables"""
    low = w.lower()
    for pre, nxt in PREFIX:
        if low.startswith(pre) and len(w) > len(pre) + 2 and low[len(pre)] in (nxt or 'aeiouäöü'):
            return [w[:len(pre)]] + syll_word0(w[len(pre):])
    return syll_word0(w)
def syll_word0(w):
    core = w
    low = core.lower()
    # find nuclei
    nuc = []; i = 0
    while i < len(low):
        if low[i] in V.lower():
            j = i + 1
            if low[i:i+2] in DIPH: j = i + 2
            nuc.append((i, j)); i = j
        else: i += 1
    if len(nuc) <= 1: return [core]
    cuts = []
    for k in range(len(nuc) - 1):
        a, b = nuc[k][1], nuc[k+1][0]
        cl = low[a:b]
        # split consonant cluster into units
        units = []; p = 0
        while p < len(cl):
            for u in UNITS:
                if cl.startswith(u, p): units.append(u); p += len(u); break
            else: units.append(cl[p]); p += 1
        units = [u for u in units if u != "'"] if "'" not in cl else units
        if len(units) <= 1: cut = a
        elif len(units) >= 4 and ''.join(units[-3:]) in ONSET3: cut = b - len(''.join(units[-3:]))
        elif len(units) >= 2 and (units[-2] + units[-1]) in ONSET2 and not (len(units) == 2 and units[-2] == units[-1]): cut = b - len(units[-2]) - len(units[-1])
        else: cut = b - len(units[-1])
        cuts.append(cut)
    out = []; prev = 0
    for c in cuts: out.append(core[prev:c]); prev = c
    out.append(core[prev:])
    return out
def syll_text(text):
    """list of (syllable, wordStart, wordEnd, lineEnd) for a verse; punctuation kept on syllables"""
    res = []
    lines = text.split('\n')
    for li, line in enumerate(lines):
        words = line.split()
        for wi, w in enumerate(words):
            # split hyphenated words like 'Gottes-Sohn' into parts but keep hyphen
            parts = re.split(r'(?<=-)', w)
            sy = []
            for part in parts:
                m = re.match(r"^([^\wäöüÄÖÜß']*)([\wäöüÄÖÜß'’]+)?(.*)$", part)
                pre, core, post = m.group(1), m.group(2) or '', m.group(3)
                if not core: 
                    if sy: sy[-1] += part
                    else: sy.append(part)
                    continue
                pieces = syll_word(core.replace('’', "'"))
                pieces[0] = pre + pieces[0]; pieces[-1] += post
                sy += pieces
            for k, s in enumerate(sy):
                res.append({'t': s, 'ws': k == 0, 'we': k == len(sy) - 1, 'le': wi == len(words) - 1 and k == len(sy) - 1})
    return res
if __name__ == '__main__':
    for w in ['Anbetung','Versöhner','Herrlichkeit','Abend','Ewigkeit','geopfert','seien','sei’n','Feuer','Zion','Israel','Knie','Erlösung','Halleluja','Zucker','Gottes']:
        print('-'.join(syll_word(w)), end='  ')
    print()
    print([x['t'] for x in syll_text('Dank, Anbetung, Preis und Ehre,\nSei Dir, Versöhner Jesu Christ!')])
