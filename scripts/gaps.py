"""Find stretches with no new visual stimulus. usage: gaps.py <project> [--max 1.5]

Counts as a new stimulus: an insert starting or ending, every collage layer landing (collage.json),
every cut between segments. Inserts that keep moving on their own cover their whole window:
broll videos, and any insert with "motion": true in reel.json (a month wheel, a pan over a card...).
Captions alone do not count. Prints each gap longer than --max seconds (default 1.5)."""
import json
import os
import sys


def main():
    if len(sys.argv) < 2:
        sys.exit('uso: gaps.py <proyecto> [--max 1.5]')
    p = os.path.abspath(os.path.expanduser(sys.argv[1]))
    mx = float(sys.argv[sys.argv.index('--max') + 1]) if '--max' in sys.argv else 1.5
    rd = lambda f, d=None: json.load(open(os.path.join(p, f), encoding='utf-8')) if os.path.exists(os.path.join(p, f)) else d
    reel, col, seg = rd('reel.json', {}), rd('collage.json', {}), rd('segments.json', [])
    total = seg[-1]['end_frame'] / 30 if seg else 60
    ev, cont = [0.0, total], []
    for it in reel.get('inserts', []):
        a, b = it['start'], it['end']
        ev += [a, b]
        if it['type'] == 'broll' or it.get('motion'):
            cont.append((a, b))
        name = os.path.splitext(os.path.basename(it.get('file', '')))[0]
        for L in col.get(name, {}).get('layers', []):
            if L['kind'] != 'bg':
                ev.append(a + L.get('t', 0))
    ev += [s['start_frame'] / 30 if 'start_frame' in s else s['start'] for s in seg]
    ts = sorted(set(round(t, 2) for t in ev))
    gaps = []
    for a, b in zip(ts, ts[1:]):
        if b - a > mx:
            steps = [a + (b - a) * k / 20 for k in range(1, 20)]
            if not all(any(x <= s <= y for x, y in cont) for s in steps):
                gaps.append((a, b))
    if not gaps:
        print(f'OK sin huecos de más de {mx} s')
    for a, b in gaps:
        print(f'HUECO {a:6.2f} -> {b:6.2f}  ({b - a:.2f} s sin nada nuevo)')
    sys.exit(1 if gaps else 0)


if __name__ == '__main__':
    main()
