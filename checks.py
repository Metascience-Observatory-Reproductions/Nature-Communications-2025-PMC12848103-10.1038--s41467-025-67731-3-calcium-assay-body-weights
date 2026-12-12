"""Consistency checks on the Source Data that need no random-number generator.

Reads the transcribed CSVs (source_data_figure_2b.csv, source_data_suppl_figure_12a.csv,
source_data_figure_2a.csv) and prints numbered observations.
"""

import csv
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
fig2b = list(csv.DictReader(open(HERE / "source_data_figure_2b.csv")))
mice = list(csv.DictReader(open(HERE / "source_data_suppl_figure_12a.csv")))
fig2a = list(csv.DictReader(open(HERE / "source_data_figure_2a.csv")))
TREATS = list(dict.fromkeys(r["treatment"] for r in fig2b))
CONCS = list(dict.fromkeys(r["L-AP4 conc"] for r in fig2b))


def sig_digits(text):
    digits = text.lstrip("-").replace(".", "").lstrip("0")
    return len(digits)


def block(treat, conc):
    return np.array([float(r["Calcium influx AUC"]) for r in fig2b
                     if r["treatment"] == treat and r["L-AP4 conc"] == conc])


print("1. Figure 2b storage format (567 cells).")
pos = Counter(sig_digits(r["Calcium influx AUC"]) for r in fig2b if not r["Calcium influx AUC"].startswith("-"))
neg = Counter(sig_digits(r["Calcium influx AUC"]) for r in fig2b if r["Calcium influx AUC"].startswith("-"))
lens = Counter(len(r["Calcium influx AUC"]) for r in fig2b)
print(f"   significant digits, positive values: {dict(sorted(pos.items()))}")
print(f"   significant digits, negative values: {dict(sorted(neg.items()))}")
print(f"   characters per stored value: {dict(sorted(lens.items()))}")
print("   (fewer than 7 digits on a positive value is a trailing zero dropped, e.g. 0.732441)")

print("\n2. Figure 2b: mean of the 9 wells per treatment and L-AP4 concentration (SEM = SD/3 in brackets).")
print("   " + "treatment".ljust(12) + "".join(c.rjust(17) for c in CONCS))
for t in TREATS:
    cells = []
    for c in CONCS:
        y = block(t, c)
        cells.append(f"{y.mean():.0f} ({y.std(ddof=1) / 3:.0f})".rjust(17))
    print("   " + t.ljust(12) + "".join(cells))

low = [(t, c) for t in TREATS for c in CONCS if block(t, c).mean() < 30]
print(f"\n3. Figure 2b: {len(low)} of 63 treatment x concentration blocks have a mean below 30 "
      f"(the no-response level); their 9 wells range from "
      f"{min(block(t, c).min() for t, c in low):.2f} to {max(block(t, c).max() for t, c in low):.2f}.")
neg_cells = sum(1 for r in fig2b if float(r["Calcium influx AUC"]) < 0)
print(f"   {neg_cells} of 567 cells are negative.")

print("\n4. Suppl Figure 12a: cells with more than one decimal place, by row and group.")
groups = list(dict.fromkeys(m["group"] for m in mice))
times = ["Pre", "1 mo", "2 mo", "3 mo", "4 mo", "5 mo", "6 mo"]
for t in times:
    by = Counter(m["group"] for m in mice if "." in m[t] and len(m[t].split(".")[1]) > 1)
    print(f"   {t:5s}: " + ", ".join(f"{g} {by.get(g, 0)}" for g in groups))
print("   group sizes: " + ", ".join(f"{g} {sum(1 for m in mice if m['group'] == g)}" for g in groups))
pre_dec = [m["column"] for m in mice if "." in m["Pre"] and m["Pre"] != m["Pre"].split(".")[0] + ".0"]
print(f"   Pre cells with decimals: {', '.join(c + '2' for c in pre_dec)}")

print("\n5. Suppl Figure 12a, WT-PBS group, Pre weight and change to 1 mo.")
wt = [m for m in mice if m["group"] == "WT-PBS"]
rep = [m for m in wt if m["column"] in ("W", "X", "Y", "Z", "AA", "AB", "AC", "AD", "AE", "AF")]
other = [m for m in wt if m["column"] not in [x["column"] for x in rep] and m["column"] != "V"]
for name, ms in (("W2:AF2 (reproduced, 10 mice)", rep), ("B2:U2 (integer Pre, 20 mice)", other)):
    pre = np.array([float(m["Pre"]) for m in ms])
    gain = np.array([float(m["1 mo"]) for m in ms]) - pre
    print(f"   {name}: Pre {pre.min():.4f}-{pre.max():.4f}, mean {pre.mean():.2f}; "
          f"1 mo minus Pre mean {gain.mean():.2f} g, range {gain.min():.2f} to {gain.max():.2f}")
later = [float(m[t]) for m in rep for t in times[1:]]
print(f"   later rows (1-6 mo) of the 10 reproduced mice: {sum(v == int(v) for v in later)} of {len(later)} are whole numbers")
allpre = [float(m["Pre"]) for m in mice]
print(f"   smallest Pre weight in the sheet: {min(allpre)}; V2 = {next(m['Pre'] for m in mice if m['column'] == 'V')}")

print("\n6. The 10 reproduced weights and Figure 2b 'PFF 500nM' share draws of the same stream (seed 2026).")
print("   Without any generator: weights at stream positions 1, 3-8 against PFF 500nM 10-3M wells 2, 4-9,")
print("   and weights at positions 9-11 against PFF 500nM 10-4M wells 1-3, are exact straight lines.")
pre_by_col = {m["column"]: float(m["Pre"]) for m in mice}
pairs = [(["W", "X", "Y", "Z", "AA", "AB", "AC"], "10-3M", [2, 4, 5, 6, 7, 8, 9]),
         (["AD", "AE", "AF"], "10-4M", [1, 2, 3])]
for cols, conc, wells in pairs:
    x = np.array([float(r["Calcium influx AUC"]) for w_ in wells for r in fig2b
                  if r["treatment"] == "PFF 500nM" and r["L-AP4 conc"] == conc and int(r["well"]) == w_])
    y = np.array([pre_by_col[c] for c in cols])
    slope, icpt = np.polyfit(x, y, 1)
    res = np.abs(y - (icpt + slope * x)).max()
    rr = np.corrcoef(x, y)[0, 1] if len(x) > 2 else float("nan")
    print(f"   {','.join(c + '2' for c in cols)} vs PFF 500nM {conc} wells {wells}: "
          f"weight = {icpt:.5f} + {slope:.8f} x AUC, largest residual {res:.5f} g, r = {rr:.9f}")

print("\n7. Figure 2a: Mon wells 7-9 against PFF 62.5nM wells 7-9 (91 readings each).")
for k in (7, 8, 9):
    mon = np.array([float(r[f"Mon well {k}"]) for r in fig2a])
    pff = np.array([float(r[f"PFF 62.5nM well {k}"]) for r in fig2a])
    same = np.where(mon == pff)[0] + 1
    half = sum(1 for a, b in zip(mon[10:], pff[10:]) if abs(a - b / 2) <= 0.00005 + 1e-12)
    print(f"   well {k}: identical at readings {same.min()}-{same.max()} ({len(same)} readings); "
          f"Mon = PFF/2 to 4 decimals at {half} of readings 11-91")
others = 0
for t1 in ("DPBS", "Mon", "PFF 62.5nM", "PFF 1000nM"):
    for t2 in ("DPBS", "Mon", "PFF 62.5nM", "PFF 1000nM"):
        for k1 in range(1, 10):
            for k2 in range(1, 10):
                if (t1, k1) >= (t2, k2):
                    continue
                a = np.array([float(r[f"{t1} well {k1}"]) for r in fig2a])
                b = np.array([float(r[f"{t2} well {k2}"]) for r in fig2a])
                if np.sum(a == b) >= 5:
                    others += 1
print(f"   well pairs (any treatments) sharing 5 or more identical readings: {others} (the 3 above)")

print("\n8. Figure 2a traces (L-AP4 10-5 M) against Figure 2b, row 10-5M.")
for t in ("DPBS", "Mon", "PFF 62.5nM", "PFF 1000nM"):
    sums = [sum(float(r[f"{t} well {k}"]) for r in fig2a) for k in range(1, 10)]
    print(f"   {t:11s}: mean of the 9 summed 2a traces {np.mean(sums):8.1f}; "
          f"mean of the 9 Figure 2b 10-5M values {block(t, '10-5M').mean():8.1f}")
print("   (the paper does not say how the AUC was computed, so this is a comparison, not a test)")
