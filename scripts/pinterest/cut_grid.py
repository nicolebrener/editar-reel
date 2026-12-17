"""Cut a grid sheet of illustrations (people, icons) on a white background into separate PNGs.
usage: cut_grid.py sheet.jpg outdir prefix ROWS COLS
Each cell: white removed from the border inward, trimmed to the largest block (drops slivers of neighbours)."""
import os
import sys
import numpy as np
from PIL import Image


def run(v):
    best, s = (0, 0), None
    for i, x in enumerate(list(v > 3) + [False]):
        if x and s is None:
            s = i
        if not x and s is not None:
            best = max(best, (s, i), key=lambda r: r[1] - r[0])
            s = None
    return best


def main():
    src, out, pre, R, C = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    os.makedirs(out, exist_ok=True)
    a = np.asarray(Image.open(src).convert('RGB')).astype(int)
    H, W, _ = a.shape
    n = 0
    for r in range(R):
        for c in range(C):
            cell = a[r * H // R:(r + 1) * H // R, c * W // C:(c + 1) * W // C]
            bg = np.abs(cell - 255).max(axis=2) < 22
            m = np.zeros_like(bg)
            m[0], m[-1], m[:, 0], m[:, -1] = bg[0], bg[-1], bg[:, 0], bg[:, -1]
            while True:
                g = m.copy()
                g[1:] |= m[:-1]; g[:-1] |= m[1:]; g[:, 1:] |= m[:, :-1]; g[:, :-1] |= m[:, 1:]
                g &= bg
                if (g == m).all():
                    break
                m = g
            rgba = np.dstack([cell.astype(np.uint8), np.where(m, 0, 255).astype(np.uint8)])
            for _ in range(2):
                al = rgba[:, :, 3] > 0
                c0, c1 = run(al.sum(0)); r0, r1 = run(al.sum(1))
                rgba = rgba[r0:r1, c0:c1]
            if rgba.size and (rgba[:, :, 3] > 0).sum() > 500:
                Image.fromarray(rgba, 'RGBA').save(os.path.join(out, f'{pre}{n:02d}.png'))
                n += 1
    print(n, 'recortes en', out)


if __name__ == '__main__':
    main()
