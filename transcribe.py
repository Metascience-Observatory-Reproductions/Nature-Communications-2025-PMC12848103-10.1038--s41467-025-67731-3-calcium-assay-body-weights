"""Transcribe the three Source Data sheets used here into CSV (needs openpyxl).

Reads sources/article/Source Data.xlsx (the article's "Source data" file, 41467_2025_67731_MOESM6_ESM.zip)
and writes:
  source_data_figure_2b.csv        sheet 'Figure 2b', one row per cell (63 rows x 9 treatments x 9 wells)
  source_data_suppl_figure_12a.csv sheet 'Suppl Figure 12a', one row per mouse (131 mice x 7 time points)
  source_data_figure_2a.csv        sheet 'Figure 2a', as laid out (91 readings x 36 wells)
Values are written with repr(), i.e. exactly as stored in the workbook.
"""
import csv
from pathlib import Path

import openpyxl
from openpyxl.utils import get_column_letter as L

HERE = Path(__file__).resolve().parent
wb = openpyxl.load_workbook(HERE / "sources" / "article" / "Source Data.xlsx")


def label(v):
    return str(v).replace("\xa0", " ").strip()


# Figure 2b: header row 2 (treatment every 9 columns from B), rows 3-9 (L-AP4 10-3 M ... 10-9 M)
ws = wb["Figure 2b"]
with open(HERE / "source_data_figure_2b.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["cell", "L-AP4 conc", "treatment", "well", "Calcium influx AUC"])
    for c0 in range(2, 83, 9):
        treat = label(ws.cell(2, c0).value)
        for r in range(3, 10):
            for k in range(9):
                v = ws.cell(r, c0 + k).value
                w.writerow([f"{L(c0 + k)}{r}", label(ws.cell(r, 1).value), treat, k + 1, repr(v)])

# Suppl Figure 12a: header row 1 (group labels at the first mouse of each group), rows 2-8
ws = wb["Suppl Figure 12a"]
times = [label(ws.cell(r, 1).value) for r in range(2, 9)]
with open(HERE / "source_data_suppl_figure_12a.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["column", "group", "mouse"] + times)
    group, n = None, 0
    for c in range(2, ws.max_column + 1):
        if ws.cell(1, c).value is not None:
            group, n = label(ws.cell(1, c).value), 0
        n += 1
        w.writerow([L(c), group, n] + [repr(ws.cell(r, c).value) for r in range(2, 9)])

# Figure 2a: row 2 = treatment labels every 9 columns, rows 3-93 = readings 1-91
ws = wb["Figure 2a"]
with open(HERE / "source_data_figure_2a.csv", "w", newline="") as f:
    w = csv.writer(f)
    hdr = ["Readings"]
    for c0 in range(2, 38, 9):
        hdr += [f"{label(ws.cell(2, c0).value)} well {k + 1}" for k in range(9)]
    w.writerow(hdr)
    for r in range(3, 94):
        w.writerow([ws.cell(r, 1).value] + [repr(ws.cell(r, c).value) for c in range(2, 38)])
print("wrote 3 CSV files")
