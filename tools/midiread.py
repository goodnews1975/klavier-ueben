import struct, sys, os, json

def vlq(d, i):
    v = 0
    while True:
        b = d[i]; i += 1
        v = (v << 7) | (b & 0x7f)
        if not b & 0x80: return v, i

def read(path):
    d = open(path, 'rb').read()
    assert d[:4] == b'MThd'
    fmt, ntr, div = struct.unpack('>HHH', d[8:14])
    i = 8 + struct.unpack('>I', d[4:8])[0]
    tracks = []
    for t in range(ntr):
        assert d[i:i+4] == b'MTrk', d[i:i+4]
        ln = struct.unpack('>I', d[i+4:i+8])[0]
        j, end = i + 8, i + 8 + ln
        tick, run = 0, None
        tr = {'name': '', 'notes': [], 'meta': []}
        on = {}
        while j < end:
            dt, j = vlq(d, j); tick += dt
            st = d[j]
            if st == 0xFF:
                typ = d[j+1]; l, k = vlq(d, j+2); data = d[k:k+l]; j = k + l
                if typ == 3: tr['name'] = data.decode('latin-1')
                elif typ == 0x51: tr['meta'].append((tick, 'tempo', int.from_bytes(data, 'big')))
                elif typ == 0x58: tr['meta'].append((tick, 'time', data[0], 2 ** data[1]))
                elif typ == 0x59: tr['meta'].append((tick, 'key', struct.unpack('b', data[:1])[0], data[1]))
                elif typ in (1, 5, 6): tr['meta'].append((tick, 'text%d' % typ, data.decode('latin-1')))
                continue
            if st in (0xF0, 0xF7):
                l, k = vlq(d, j+1); j = k + l; continue
            if st & 0x80: run = st; j += 1
            else: st = run
            hi, ch = st & 0xF0, st & 0x0F
            if hi in (0xC0, 0xD0): j += 1; continue
            a, b = d[j], d[j+1]; j += 2
            if hi == 0x90 and b > 0: on[(ch, a)] = tick
            elif hi == 0x80 or (hi == 0x90 and b == 0):
                if (ch, a) in on:
                    s = on.pop((ch, a)); tr['notes'].append((s, tick - s, a, ch))
        i = end
        tracks.append(tr)
    return {'fmt': fmt, 'div': div, 'tracks': tracks}

if __name__ == '__main__':
    for f in sys.argv[1:]:
        m = read(f)
        print('==', os.path.basename(f), 'fmt', m['fmt'], 'div', m['div'])
        for k, tr in enumerate(m['tracks']):
            ns = tr['notes']
            chs = sorted(set(n[3] for n in ns))
            print('  track', k, repr(tr['name']), 'notes', len(ns), 'ch', chs,
                  'range', (min(n[2] for n in ns), max(n[2] for n in ns)) if ns else '', tr['meta'][:6])
