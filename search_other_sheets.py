"""Search the rest of the Source Data workbook for the generator found here (needs openpyxl).

1. Every run of 9 consecutive numeric cells (along rows and columns) in all 95 sheets, with at least one
   non-integer value, at least 7 distinct values and a printed precision finer than 1/300 of the
   window's range, is fitted by least squares as mean + sd * z against every 9-draw window (draws 0-208)
   of np.random.default_rng(seed).standard_normal for the nine seeds of Figure 2b. A window counts as a
   match when every cell is within three times its printed rounding step (least squares is not
   the tightest fit, so a looser limit than the printed half-step).
2. The 18 unexplained 4-decimal Pre weights of 'Suppl Figure 12a' are looked up, with the constants
   19.17805 + 6.99146 z and 4-decimal rounding, in the first 200 draws of seeds 0-10000.
The output is saved in screen/search_other_sheets.txt.
"""
from collections import Counter
from pathlib import Path

import numpy as np
import openpyxl

HERE = Path(__file__).resolve().parent
wb = openpyxl.load_workbook(HERE / "sources" / "article" / "Source Data.xlsx")
SEEDS = [123, 789, 42, 2025, 556, 888, 2026, 4321, 5555]
P = 200


def tol(v):
    s = repr(float(v))
    if "e" in s:
        m, e = s.split("e")
        d = len(m.split(".")[1]) if "." in m else 0
        return 0.5 * 10.0 ** (int(e) - d)
    d = 0 if s.endswith(".0") else len(s.split(".")[1])
    return 0.5 * 10.0 ** (-d)


Zw = np.array([[np.random.default_rng(s).standard_normal(P + 9)[o:o + 9] for o in range(P)] for s in SEEDS])
Zw = Zw.reshape(-1, 9)
Zc = Zw - Zw.mean(1, keepdims=True)
ss = (Zc ** 2).sum(1)
labels = [(s, o) for s in SEEDS for o in range(P)]

windows = []
for ws in wb:
    grid = [[c if isinstance(c, (int, float)) and not isinstance(c, bool) else None for c in r]
            for r in ws.iter_rows(values_only=True)]
    if not grid:
        continue
    width = max(len(r) for r in grid)
    grid = [list(r) + [None] * (width - len(r)) for r in grid]
    lines = [("row", i + 1, r) for i, r in enumerate(grid)] + \
            [("col", j + 1, [r[j] for r in grid]) for j in range(width)]
    for kind, idx, vals in lines:
        for st in range(len(vals) - 8):
            w = vals[st:st + 9]
            if any(x is None for x in w):
                continue
            y = np.array(w, float)
            if np.all(y == np.round(y)) or len(set(w)) < 7:
                continue
            t = np.array([tol(x) for x in w])
            if 3 * t.max() > 0.01 * np.ptp(y):      # too coarse for a 9-value fit to mean anything
                continue
            windows.append((ws.title, kind, idx, st + 1, y, t))

hits = []
for i in range(0, len(windows), 256):
    chunk = windows[i:i + 256]
    Y = np.array([w[4] for w in chunk])
    T = np.array([w[5] for w in chunk])
    Yc = Y - Y.mean(1, keepdims=True)
    B = Yc @ Zc.T / ss                       # least-squares slope for every (window, draw window)
    for a in range(len(chunk)):
        resid = np.abs(Yc[a][None, :] - B[a][:, None] * Zc)
        for k in np.where(np.all(resid <= 3 * T[a][None, :], axis=1))[0]:
            hits.append((chunk[a][0], chunk[a][1], chunk[a][2], chunk[a][3]) + labels[k])
print(f"1. {len(windows)} windows of 9 cells (non-integer, 7+ distinct, fine precision) in {len(wb.sheetnames)} sheets, "
      f"against {len(SEEDS)} seeds x {P} draw offsets")
for (sheet, seed), n in sorted(Counter((h[0], h[4]) for h in hits).items()):
    print(f"   {sheet}: seed {seed}: {n} matching windows")
print(f"   matching windows outside sheet 'Figure 2b': {sum(1 for h in hits if h[0] != 'Figure 2b')}")
for h in hits:
    if h[0] != "Figure 2b":
        print(f"     {h[0]} {h[1]} {h[2]} from cell {h[3]}: seed {h[4]}, draws {h[5]}-{h[5] + 8}")

ws = wb["Suppl Figure 12a"]
cells = ["V", "CL", "CM", "CO", "CS", "CT", "CU", "CV", "DQ", "DR", "DS", "DV", "DW", "DX", "DY", "DZ", "EA", "EB"]
vals = np.array([ws[c + "2"].value for c in cells], float)
counts = Counter()
for seed in range(10001):
    g = np.round(19.17805 + 6.99146 * np.random.default_rng(seed).standard_normal(P), 4)
    n = int(np.isin(vals, g).sum())
    if n:
        counts[n] += 1
        if n >= 2:
            print(f"   seed {seed}: {n} of the 18 values found")
print(f"2. 18 unexplained Pre weights vs seeds 0-10000 (200 draws each, 19.17805 + 6.99146 z, 4 decimals): "
      f"number of seeds containing k of them: {dict(sorted(counts.items()))}")
