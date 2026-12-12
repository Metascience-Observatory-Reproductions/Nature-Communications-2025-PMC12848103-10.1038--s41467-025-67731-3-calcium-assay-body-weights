"""Print the README's comparison tables and the blocks-by-seed table from compare.csv (run replay.py first)."""

import csv
import re
from collections import OrderedDict
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "compare.csv")))


def fmt8(x):
    for sig in range(7, 0, -1):
        s = f"{x:.{sig}g}"
        if len(s) <= 8:
            return s
    return s


def col_key(cell):
    letters = re.match(r"[A-Z]+", cell).group(0)
    n = 0
    for ch in letters:
        n = n * 26 + ord(ch) - 64
    return n, int(cell[len(letters):])


def pub(text):
    v = float(text)
    return fmt8(v)


# --- Figure 2b: first and last concentration of every treatment, wells 1, 2 and 9 ---------------
fig = [r for r in rows if r["sheet"] == "Figure 2b"]
wells = ["1", "2", "9"]
print("<table>")
print("<tr><th rowspan=\"2\">treatment</th><th rowspan=\"2\">L-AP4 conc</th><th rowspan=\"2\">cells</th>"
      + "".join(f"<th colspan=\"2\">well {w}</th>" for w in wells) + "</tr>")
print("<tr>" + "<th>published</th><th>generated</th>" * len(wells) + "</tr>")
for treat in OrderedDict.fromkeys(r["group"] for r in fig):
    for conc in ("10-3M", "10-9M"):
        blk = [r for r in fig if r["group"] == treat and r["row"] == conc]
        cells = f"{blk[0]['cell']}:{blk[-1]['cell']}"
        tds = ""
        for w in wells:
            r = next(x for x in blk if x["well_or_mouse"] == w)
            tds += f"<td>{pub(r['published'])}</td><td>{fmt8(float(r['generated']))}</td>"
        print(f"<tr><td>{treat}</td><td>{conc}</td><td>{cells}</td>{tds}</tr>")
print("</table>")
print()

# --- Suppl Figure 12a weights ---------------------------------------------------------------
print("| cell | group, mouse | stream position | published | generated (4 decimals) |")
print("|---|---|---|---|---|")
for r in rows:
    if r["sheet"] == "Suppl Figure 12a":
        print(f"| {r['cell']} | {r['group']}, mouse {r['well_or_mouse']} | {r['stream_position']} | "
              f"{float(r['published']):.4f} | {float(r['generated']):.4f} |")
print()


# --- Blocks by seed ---------------------------------------------------------------------------
def ranges(nums):
    nums = sorted(set(nums))
    out, start, prev = [], nums[0], nums[0]
    for n in nums[1:]:
        if n != prev + 1:
            out.append(f"{start}-{prev}" if start != prev else f"{start}")
            start = n
        prev = n
    out.append(f"{start}-{prev}" if start != prev else f"{start}")
    return ", ".join(out)


print("| seed | generator | blocks | cells | draws used | where |")
print("|---|---|---|---|---|---|")
tot_b = tot_c = 0
for seed in OrderedDict.fromkeys(r["seed"] for r in rows):
    sel = [r for r in rows if r["seed"] == seed]
    blocks = OrderedDict()
    for r in sel:
        blocks.setdefault((r["sheet"], r["group"], r["row"]), []).append(r)
    where, draws = [], []
    for sheet in OrderedDict.fromkeys(r["sheet"] for r in sel):
        srows = [r for r in sel if r["sheet"] == sheet]
        cells = sorted((r["cell"] for r in srows), key=col_key)
        first = min(cells, key=lambda c: (col_key(c)[1], col_key(c)[0]))
        last = max(cells, key=lambda c: (col_key(c)[1], col_key(c)[0]))
        groups = ", ".join(OrderedDict.fromkeys(r["group"] for r in srows))
        pos = ranges([int(r["stream_position"]) for r in srows])
        where.append(f"{sheet}, {groups}, {first}:{last} (draws {pos})" if len(OrderedDict.fromkeys(
            r["sheet"] for r in sel)) > 1 else f"{sheet}, {groups}, {first}:{last}")
        draws += [int(r["stream_position"]) for r in srows]
    nb, nc = len(blocks), len(sel)
    tot_b += nb
    tot_c += nc
    print(f"| {seed} | NumPy `default_rng` normal | {nb} | {nc} | {ranges(draws)} | {'; '.join(where)} |")
print(f"| **total** | | **{tot_b}** | **{tot_c}** | | |")
