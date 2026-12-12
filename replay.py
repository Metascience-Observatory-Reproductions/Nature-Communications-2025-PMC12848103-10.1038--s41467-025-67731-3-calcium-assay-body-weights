"""Regenerate the Source Data values of Figure 2b and Supplementary Figure 12a with NumPy and compare.

Figure 2b ('Calcium influx AUC'): for each of the 9 treatments, one np.random.default_rng(seed); the 7
L-AP4 concentrations (10-3 M first, 10-9 M last) each take the next 9 draws of rng.normal(mean, sd, 9).
The workbook stores each value in at most 8 characters: 7 significant digits, 6 for negative values
and for values below 1 ("0.732441").

Supplementary Figure 12a ('Body weight', row 'Pre', cells W2:AF2): np.random.default_rng(2026), draws of
rng.normal(19.17805, 6.99146), values below 15 discarded, the first 10 kept, rounded to 4 decimals.

Writes compare.csv (published, generated = exact generator output, diff = published - generated) and
exits non-zero unless every claimed cell is reproduced at its printed precision.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# treatment: (seed, [(mean, sd) for L-AP4 10-3 M, 10-4 M, ..., 10-9 M])
FIG2B = {
    "DPBS": (123, [(1845.946, 440.56322), (1898.602, 635.5889), (1286.5986, 338.6377), (958.37164, 451.0417), (262.3209, 121.42285), (58.85083, 53.54625), (95.590427, 63.257347)]),
    "Mon": (789, [(2432.0083, 626.3936), (3091.8542, 451.4769), (2967.7466, 335.9384), (1812.927, 504.2448), (1049.8443, 776.2143), (115.16163, 24.10823), (196.4512, 77.453)]),
    "PFF 31.3nM": (42, [(5267.7464, 819.1605), (3797.2068, 2650.0304), (5635, 2828.874), (5320.941, 1758.227), (1775.1041, 948.551), (481.1737, 436.7111), (330.93355, 123.3017)]),
    "PFF 62.5nM": (2025, [(5493.215, 1442.0687), (6328.7767, 867.2336), (6130.7151, 1036.299), (2018.7016, 3756.94), (1789.0685, 371.608), (710.6752, 389.738448), (10.516468, 7.9669726)]),
    "PFF 125nM": (556, [(4464.613, 1782.702), (3230.1709, 2285.5055), (3433.6428, 2427.9421), (954.4192, 290.8999), (245.10833, 548.79242), (11.2324336, 7.20064), (7.4390283, 2.9833417)]),
    "PFF 250nM": (888, [(4065.0473, 1502.501), (4740.5836, 1040.5466), (3598.5574, 1814.1629), (370.6513, 664.2506), (12.82993, 4.543504), (7.457682, 6.2195442), (9.062533, 7.783392)]),
    "PFF 500nM": (2026, [(3185.006, 1650.372493), (1899.084, 2012.4809), (1256.8513, 817.80642), (591.01734, 610.36232), (13.605173, 14.977143), (7.271895, 6.210821), (14.400308, 12.1576631)]),
    "PFF 1000nM": (4321, [(1311.702, 1245.4327), (967.2209, 1268.82761), (13.9446733, 5.8032506), (11.5580844, 3.901063), (15.48771, 7.365341), (8.005674, 4.4280726), (9.690935, 6.260307)]),
    "PFF 2000nM": (5555, [(14.558535, 5.6030703), (6.524423, 4.143544), (10.28821, 5.586405), (7.6132202, 4.5129494), (11.984033, 4.1619485), (14.871848, 16.57237), (19.178431, 14.669131)]),
}
CONCS = ["10-3M", "10-4M", "10-5M", "10-6M", "10-7M", "10-8M", "10-9M"]

WEIGHT_SEED, WEIGHT_MEAN, WEIGHT_SD, WEIGHT_MIN = 2026, 19.17805, 6.99146, 15
WEIGHT_CELLS = ["W", "X", "Y", "Z", "AA", "AB", "AC", "AD", "AE", "AF"]


def fmt8(x):
    """The workbook's storage format: the most significant digits (up to 7) that fit in 8 characters."""
    for sig in range(7, 0, -1):
        s = f"{x:.{sig}g}"
        if len(s) <= 8:
            return s
    return s


def diff(p, g):
    d = p - g
    return "0" if d == 0 else f"{d:.2e}"


# ---- generate -------------------------------------------------------------------------------
gen2b = {}     # (treatment, conc, well) -> (value, stream position)
for treat, (seed, rows) in FIG2B.items():
    rng = np.random.default_rng(seed)
    for r, (mean, sd) in enumerate(rows):
        vals = rng.normal(mean, sd, 9)
        # same numbers as mean + sd * standard_normal: checked below
        z = np.random.default_rng(seed).standard_normal(63)[9 * r:9 * r + 9]
        assert np.array_equal(vals, mean + sd * z)
        for k in range(9):
            gen2b[(treat, CONCS[r], k + 1)] = (float(vals[k]), 9 * r + k)

rng = np.random.default_rng(WEIGHT_SEED)
weights, pos, skipped = [], 0, []
while len(weights) < len(WEIGHT_CELLS):
    w = float(rng.normal(WEIGHT_MEAN, WEIGHT_SD))
    if w >= WEIGHT_MIN:
        weights.append((w, pos))
    else:
        skipped.append((pos, w))
    pos += 1

# ---- compare --------------------------------------------------------------------------------
out, n_ok, n_all, bad = [], 0, 0, []
for row in csv.DictReader(open(HERE / "source_data_figure_2b.csv")):
    g, p_pos = gen2b[(row["treatment"], row["L-AP4 conc"], int(row["well"]))]
    pub = float(row["Calcium influx AUC"])
    ok = float(fmt8(g)) == pub
    n_all += 1
    n_ok += ok
    if not ok:
        bad.append(("Figure 2b", row["cell"], pub, g))
    seed = FIG2B[row["treatment"]][0]
    out.append(["Figure 2b", row["cell"], row["treatment"], row["L-AP4 conc"], row["well"], seed, p_pos,
                repr(pub), repr(g), diff(pub, g)])

wt = {r["column"]: r for r in csv.DictReader(open(HERE / "source_data_suppl_figure_12a.csv"))}
for col, (g, p_pos) in zip(WEIGHT_CELLS, weights):
    pub = float(wt[col]["Pre"])
    ok = round(g, 4) == pub
    n_all += 1
    n_ok += ok
    if not ok:
        bad.append(("Suppl Figure 12a", col + "2", pub, g))
    out.append(["Suppl Figure 12a", col + "2", wt[col]["group"], "Pre", wt[col]["mouse"], WEIGHT_SEED, p_pos,
                repr(pub), repr(g), diff(pub, g)])

with open(HERE / "compare.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["sheet", "cell", "group", "row", "well_or_mouse", "seed", "stream_position",
                "published", "generated", "diff"])
    w.writerows(out)

n2b = sum(1 for o in out if o[0] == "Figure 2b")
bad2b = sum(1 for b in bad if b[0] == "Figure 2b")
nwt = len(out) - n2b
print(f"Figure 2b: {n2b - bad2b} of {n2b} cells reproduced (9 treatments x 7 concentrations x 9 wells)")
print(f"Suppl Figure 12a, row Pre, W2:AF2: {nwt - (len(bad) - bad2b)} of {nwt} cells reproduced "
      f"(seed {WEIGHT_SEED}, stream positions {[p for _, p in weights]}; discarded draws "
      f"{[(p, round(v, 4)) for p, v in skipped]})")
for b in bad:
    print("  MISMATCH", b)
print(f"{n_ok} of {n_all} published values reproduced exactly at their printed precision.")
sys.exit(0 if n_ok == n_all else 1)
