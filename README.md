# Reproducing data in "mGluR4–NPDC1 complex mediates α-synuclein fibril-induced neurodegeneration" with a random number generator

**Summary**

- All 567 numbers in the Source Data sheet `Figure 2b` (calcium influx AUC for 9 treatments × 7 L-AP4 concentrations × 9 wells) equal NumPy normal draws, `np.random.default_rng(seed).normal(mean, sd, 9)`, with one seed per treatment (123, 789, 42, 2025, 556, 888, 2026, 4321, 5555) and one mean and SD per concentration.
- 10 pre-injection body weights in the sheet `Suppl Figure 12a` (cells W2:AF2, WT-PBS mice 22–31) equal normal draws from seed 2026 with mean 19.17805 and SD 6.99146, rounded to 4 decimals, after two draws below 15 g are skipped.
- The paper presents the first as measured per-well responses ("N = 9 wells from 3 separate experiments") and the second as monitored mouse body weights. We found no statement that any source data were simulated.
- Without any generator, the 10 weights are an exact linear function (r = 1.000000000) of the 10 `Figure 2b` PFF 500 nM values drawn from the same seed-2026 draws.

## Paper

Azucena Perez-Canamas, Mingming Chen, Leire Almandoz-Gil, Nabab Khan, Si Jie Tang, Allyson Ho, Erik C. Gunther, Stephen M. Strittmatter. "mGluR4–NPDC1 complex mediates α-synuclein fibril-induced neurodegeneration". *Nature Communications* 17, 994 (2026; published online 25 December 2025). [doi:10.1038/s41467-025-67731-3](https://doi.org/10.1038/s41467-025-67731-3), [Europe PMC PMC12848103](https://europepmc.org/article/PMC/PMC12848103).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download the article's Source Data file, `41467_2025_67731_MOESM6_ESM.zip` (listed as "Source data" under Supplementary information on the article page, [doi:10.1038/s41467-025-67731-3](https://doi.org/10.1038/s41467-025-67731-3), and in the PMC Open Access bucket at <https://pmc-oa-opendata.s3.amazonaws.com/PMC12848103.1/41467_2025_67731_MOESM6_ESM.zip>). Unzip it and open `Source Data.xlsx`.
   - Sheet `Figure 2b`, cells B3:CD9: 9 treatments (row 2 labels, 9 columns each) × 7 L-AP4 concentrations (rows 3–9, "10-3M" to "10-9M"). `source_data_figure_2b.csv` here is a transcription, one row per cell.
   - Sheet `Suppl Figure 12a`, row 2 ("Pre"), cells W2:AF2. `source_data_suppl_figure_12a.csv` is a transcription of the whole sheet, one row per mouse.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Nature-Communications-2025-PMC12848103-10.1038--s41467-025-67731-3-calcium-assay-body-weights.git
   cd Nature-Communications-2025-PMC12848103-10.1038--s41467-025-67731-3-calcium-assay-body-weights
   ```
3. **Install.** Python 3 with NumPy:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's `np.random.default_rng` (the PCG64 generator and its normal draws).
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Figure 2b: 567 of 567 cells reproduced (9 treatments x 7 concentrations x 9 wells)
   Suppl Figure 12a, row Pre, W2:AF2: 10 of 10 cells reproduced (seed 2026, stream positions [1, 3, 4, 5, 6, 7, 8, 9, 10, 11]; discarded draws [(0, 13.633), (2, 5.92)])
   577 of 577 published values reproduced exactly at their printed precision.
   ```
   Success is the last line `577 of 577 ...` and exit status 0. It writes `compare.csv` with the published value, the generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** In any Python session with NumPy:
   ```python
   import numpy as np
   rng = np.random.default_rng(123)                 # Figure 2b, DPBS
   print(rng.normal(1845.946, 440.56322, 3))        # L-AP4 10-3M, wells 1-3
   rng = np.random.default_rng(2026)                # Suppl Figure 12a, Pre
   print(rng.normal(19.17805, 6.99146, 4).round(4)) # draws 0-3
   ```
   It prints `[1410.17551292 1683.91272856 2413.35850023]` and `[13.633  20.86    5.92   28.9365]`. In the workbook, `Figure 2b` B3 = 1410.176, C3 = 1683.913, D3 = 2413.359; `Suppl Figure 12a` W2 = 20.86 and X2 = 28.9365 (draws 0 and 2, 13.633 and 5.92, are not in the sheet).

## Dataset

Data availability: "Source data are provided with this paper." The workbook `Source Data.xlsx` has one sheet per figure panel (95 sheets).

**Sheet `Figure 2b`.** Title "Calcium influx AUC"; treatments DPBS, Mon, PFF 31.3nM to PFF 2000nM in nine 9-column groups (B:CD); rows 3–9 are L-AP4 10-3M to 10-9M. The Fig. 2 caption says: "Graph shows mean ± SEM of the area under the curve in a calcium assay response to different concentrations of L-AP4" and "N = 9 wells from 3 separate experiments." The Results use the panel: "Dose titration indicated that α-syn PFF concentrations above 125 nM blocked subsequent mGluR4 activation by L-AP4".

**Sheet `Suppl Figure 12a`.** Title "Body weight"; 131 mice in four groups (WT-PBS 31, WT-PFF 34, Grm4 KO-PBS 34, Grm4 KO-PFF 32), rows Pre and 1–6 months. The Supplementary Information (`41467_2025_67731_MOESM1_ESM.pdf`) captions it "Graph shows mean ± SEM of the body weight in Grm4-/- mice injected with a-syn PFF." The Results say: "General mouse health was not altered as body weights were unchanged in both genotypes after α-syn PFF injections", and the Methods: "body weight was monitored once a month."

Statistical analysis: "Data are shown as mean ± SEM."

## Finding

The stream is NumPy's `np.random.default_rng`, so the program is in Python:

```python
import numpy as np

# treatment: (seed, [(mean, sd) for L-AP4 10-3 M, 10-4 M, 10-5 M, 10-6 M, 10-7 M, 10-8 M, 10-9 M])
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

# Figure 2b: 7 rows of 9 wells per treatment
auc = {}
for treatment, (seed, rows) in FIG2B.items():
    rng = np.random.default_rng(seed)
    auc[treatment] = [rng.normal(mean, sd, 9) for mean, sd in rows]

# Suppl Figure 12a, row Pre, cells W2:AF2
rng = np.random.default_rng(2026)
pre_weights = []
while len(pre_weights) < 10:
    w = rng.normal(19.17805, 6.99146)
    if w >= 15:
        pre_weights.append(round(w, 4))

for treatment, rows in auc.items():
    for conc, row in zip(["10-3M", "10-4M", "10-5M", "10-6M", "10-7M", "10-8M", "10-9M"], rows):
        # written as in the workbook: 7 significant digits, 6 below 1 or below zero
        print(treatment, conc, " ".join(f"{v:.6g}" if v < 1 else f"{v:.7g}" for v in row))
print("Pre", pre_weights)
```

- **Figure 2b.** Each treatment's generator is seeded once and its 63 draws fill the rows in order, 10-3M first (draws 0–8) to 10-9M last (draws 54–62). Every one of the 63 row blocks has its own mean and SD; the row means run from 8 to 6,530, and 21 blocks sit at a no-response level below 30 (`checks.py` 2–3). The 16 negative values are plain normal draws below zero.
- **Stored precision.** The workbook stores each value in at most 8 characters: 7 significant digits, 6 for the 16 negative values (`checks.py` 1). `replay.py` compares at that precision.
- **Constants.** The means and SDs above are the shortest that reproduce each row; the authors' own may carry more digits.
- **Suppl Figure 12a.** Draw 0 (13.633) and draw 2 (5.920) of seed 2026 are below every Pre weight in the sheet (smallest 15) and do not appear. Draws 1 and 3–11 fill W2:AF2. Any cut-off between 13.64 and 16.99 gives the same 10 values; 15 is used here. The later rows (1–6 mo) of these 10 mice are all whole numbers (`checks.py` 5).
- The paper does not say that any of these values were simulated.

Running and checking it: see "How to reproduce".

## Published vs generated values

`Figure 2b`, first and last concentration of each treatment, wells 1, 2 and 9 (all 567 cells are in `compare.csv`; generated values written in the workbook's 8-character format):

<table>
<tr><th rowspan="2">treatment</th><th rowspan="2">L-AP4 conc</th><th rowspan="2">cells</th><th colspan="2">well 1</th><th colspan="2">well 2</th><th colspan="2">well 9</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>DPBS</td><td>10-3M</td><td>B3:J3</td><td>1410.176</td><td>1410.176</td><td>1683.913</td><td>1683.913</td><td>1706.466</td><td>1706.466</td></tr>
<tr><td>DPBS</td><td>10-9M</td><td>B9:J9</td><td>65.12804</td><td>65.12804</td><td>58.68562</td><td>58.68562</td><td>75.57056</td><td>75.57056</td></tr>
<tr><td>Mon</td><td>10-3M</td><td>K3:S3</td><td>2845.56</td><td>2845.56</td><td>1325.878</td><td>1325.878</td><td>2682.972</td><td>2682.972</td></tr>
<tr><td>Mon</td><td>10-9M</td><td>K9:S9</td><td>256.8471</td><td>256.8471</td><td>141.419</td><td>141.419</td><td>256.4909</td><td>256.4909</td></tr>
<tr><td>PFF 31.3nM</td><td>10-3M</td><td>T3:AB3</td><td>5517.359</td><td>5517.359</td><td>4415.832</td><td>4415.832</td><td>5253.984</td><td>5253.984</td></tr>
<tr><td>PFF 31.3nM</td><td>10-9M</td><td>T9:AB9</td><td>272.9358</td><td>272.9358</td><td>252.1588</td><td>252.1588</td><td>351.0013</td><td>351.0013</td></tr>
<tr><td>PFF 62.5nM</td><td>10-3M</td><td>AC3:AK3</td><td>2290.014</td><td>2290.014</td><td>5530.708</td><td>5530.708</td><td>6505.231</td><td>6505.231</td></tr>
<tr><td>PFF 62.5nM</td><td>10-9M</td><td>AC9:AK9</td><td>24.83778</td><td>24.83778</td><td>10.28034</td><td>10.28034</td><td>11.75322</td><td>11.75322</td></tr>
<tr><td>PFF 125nM</td><td>10-3M</td><td>AL3:AT3</td><td>2437.859</td><td>2437.859</td><td>4156.168</td><td>4156.168</td><td>2121.37</td><td>2121.37</td></tr>
<tr><td>PFF 125nM</td><td>10-9M</td><td>AL9:AT9</td><td>2.681418</td><td>2.681418</td><td>10.19415</td><td>10.19415</td><td>9.18708</td><td>9.18708</td></tr>
<tr><td>PFF 250nM</td><td>10-3M</td><td>AU3:BC3</td><td>4460.264</td><td>4460.264</td><td>4820.152</td><td>4820.152</td><td>3680.095</td><td>3680.095</td></tr>
<tr><td>PFF 250nM</td><td>10-9M</td><td>AU9:BC9</td><td>4.992569</td><td>4.992569</td><td>3.639253</td><td>3.639253</td><td>5.615459</td><td>5.615459</td></tr>
<tr><td>PFF 500nM</td><td>10-3M</td><td>BD3:BL3</td><td>1876.058</td><td>1876.058</td><td>3582.038</td><td>3582.038</td><td>2743.267</td><td>2743.267</td></tr>
<tr><td>PFF 500nM</td><td>10-9M</td><td>BD9:BL9</td><td>9.018206</td><td>9.018206</td><td>14.13708</td><td>14.13708</td><td>2.628318</td><td>2.628318</td></tr>
<tr><td>PFF 1000nM</td><td>10-3M</td><td>BM3:BU3</td><td>1273.828</td><td>1273.828</td><td>2012.597</td><td>2012.597</td><td>1461.628</td><td>1461.628</td></tr>
<tr><td>PFF 1000nM</td><td>10-9M</td><td>BM9:BU9</td><td>9.909962</td><td>9.909962</td><td>5.028208</td><td>5.028208</td><td>8.290981</td><td>8.290981</td></tr>
<tr><td>PFF 2000nM</td><td>10-3M</td><td>BV3:CD3</td><td>15.6325</td><td>15.6325</td><td>11.00913</td><td>11.00913</td><td>5.549532</td><td>5.549532</td></tr>
<tr><td>PFF 2000nM</td><td>10-9M</td><td>BV9:CD9</td><td>22.49484</td><td>22.49484</td><td>5.067353</td><td>5.067353</td><td>21.36837</td><td>21.36837</td></tr>
</table>

`Suppl Figure 12a`, row Pre:

| cell | group, mouse | stream position | published | generated (4 decimals) |
|---|---|---|---|---|
| W2 | WT-PBS, mouse 22 | 1 | 20.8600 | 20.8600 |
| X2 | WT-PBS, mouse 23 | 3 | 28.9365 | 28.9365 |
| Y2 | WT-PBS, mouse 24 | 4 | 23.6407 | 23.6407 |
| Z2 | WT-PBS, mouse 25 | 5 | 17.1362 | 17.1362 |
| AA2 | WT-PBS, mouse 26 | 6 | 16.9971 | 16.9971 |
| AB2 | WT-PBS, mouse 27 | 7 | 21.3023 | 21.3023 |
| AC2 | WT-PBS, mouse 28 | 8 | 17.3067 | 17.3067 |
| AD2 | WT-PBS, mouse 29 | 9 | 17.5986 | 17.5986 |
| AE2 | WT-PBS, mouse 30 | 10 | 24.2124 | 24.2124 |
| AF2 | WT-PBS, mouse 31 | 11 | 22.7766 | 22.7766 |

## Blocks by seed

One generator (NumPy `default_rng`, standard normal draws) and 9 seeds:

| seed | generator | blocks | cells | draws used | where |
|---|---|---|---|---|---|
| 123 | NumPy `default_rng` normal | 7 | 63 | 0-62 | Figure 2b, DPBS, B3:J9 |
| 789 | NumPy `default_rng` normal | 7 | 63 | 0-62 | Figure 2b, Mon, K3:S9 |
| 42 | NumPy `default_rng` normal | 7 | 63 | 0-62 | Figure 2b, PFF 31.3nM, T3:AB9 |
| 2025 | NumPy `default_rng` normal | 7 | 63 | 0-62 | Figure 2b, PFF 62.5nM, AC3:AK9 |
| 556 | NumPy `default_rng` normal | 7 | 63 | 0-62 | Figure 2b, PFF 125nM, AL3:AT9 |
| 888 | NumPy `default_rng` normal | 7 | 63 | 0-62 | Figure 2b, PFF 250nM, AU3:BC9 |
| 2026 | NumPy `default_rng` normal | 8 | 73 | 0-62 | Figure 2b, PFF 500nM, BD3:BL9 (draws 0-62); Suppl Figure 12a, WT-PBS, W2:AF2 (draws 1, 3-11) |
| 4321 | NumPy `default_rng` normal | 7 | 63 | 0-62 | Figure 2b, PFF 1000nM, BM3:BU9 |
| 5555 | NumPy `default_rng` normal | 7 | 63 | 0-62 | Figure 2b, PFF 2000nM, BV3:CD9 |
| **total** | | **64** | **577** | | |

Every `Figure 2b` treatment uses draws 0–62 of its own seed; no draw is skipped. Seed 2026 is restarted for the weights, which reuse draws 1 and 3–11 of the PFF 500nM stream (its 10-3M wells 2 and 4–9 and 10-4M wells 1–3). All nine seeds are small, commonly typed numbers (42, 123, 556, 789, 888, 2025, 2026, 4321, 5555).

## Supporting observations

From `python checks.py`:

1. **Storage format.** 485 of the 551 positive `Figure 2b` values carry 7 significant digits and 66 carry 5 or 6; all 16 negative values carry 6. `replay.py` reproduces every cell, including the shorter ones, by writing the generated value in at most 8 characters, so the shorter values are trailing zeros not stored.
2. **Shared draws.** Without a generator: the weights W2:AC2 against PFF 500nM 10-3M wells 2 and 4–9 lie on the line weight = 5.68546 + 0.00423629 × AUC (largest residual 0.00004 g, r = 1.000000000), and AD2:AF2 against 10-4M wells 1–3 on weight = 12.58049 + 0.00347407 × AUC (residual below 0.000005 g). The paper presents one set as mouse body weights and the other as per-well calcium responses.
3. **Decimals in the weight sheet.** Only the Pre row has values with more than one decimal: 28 cells (V2:AF2 in WT-PBS, 7 cells in Grm4 KO-PBS, 10 in Grm4 KO-PFF, none in WT-PFF). Rows 1–6 mo have none.
4. **Weight change.** Pre to 1 mo, the 10 reproduced mice gain 1.62 g on average (−0.31 to 3.22); the 20 WT-PBS mice with whole-number Pre weights gain 2.15 g (0 to 7).
5. **Figure 2a (not a generator finding).** In the sheet `Figure 2a` (calcium traces at L-AP4 10-5 M, 91 readings × 36 wells), Mon wells 7–9 are identical to PFF 62.5nM wells 7–9 at readings 1–10 and equal exactly half of them, to 4 decimals, at all 81 readings 11–91. No other pair of wells shares 5 or more identical readings.
6. **Figure 2a vs 2b.** The means of the summed `Figure 2a` traces (DPBS 1990.0, Mon 3301.0, PFF 62.5nM 7117.1, PFF 1000nM 8.2) do not equal the means of the `Figure 2b` 10-5M wells (1407.2, 2965.3, 6013.7, 10.6). The paper does not define the AUC, so this is a comparison only.

## Earlier version

The bioRxiv preprint (doi:10.1101/2025.07.16.665194, posted 21 July 2025, PMC12330738) shows a Figure 2b panel that looks the same by eye. Its caption ends "N=3 separate experiments. ***p<0.001."; the published caption ends "N = 9 wells from 3 separate experiments." with no test. The preprint has no source data to compare.

## Not explained

- **The other 18 decimal Pre weights.** V2 (16.0001), CL2, CM2, CO2, CS2:CV2 (Grm4 KO-PBS) and DQ2:DS2, DV2:EB2 (Grm4 KO-PFF) carry 4 decimals like W2:AF2 but are not reproduced. With the same constants, no seed from 0 to 10000 (first 200 draws) contains more than 2 of them (`search_other_sheets.py` 2: 184 seeds contain 1 and 2 seeds contain 2, as expected by chance), and `rngdetect screen --deep` finds nothing for them (`screen/suppl_fig_12a_pre_decimals.screen.json`). They may come from another generator or seed, or be values entered some other way.
- **The constants.** Where each row's mean and SD come from is not known; the paper reports no fitted dose–response parameters to compare.
- **Figure 2a.** Observation 5 has no generator explanation.

## Open checks

- Digitise the plotted means and SEM bars of Figure 2b in the article and the preprint and compare them with the source data (`checks.py` 2). By eye they look alike, but this has not been measured.
- The Supplementary Fig. 12a plot: whether its Pre means use the generated weights.
- Other sheets: the screen flagged only `Figure 2b` and `Suppl Figure 12a`. `search_other_sheets.py` 1 fits every 9-cell run of all 95 sheets (88,278 runs) against draws 0–208 of the nine seeds with free mean and SD; outside `Figure 2b` the only match is `Suppl Figure 12a` X2:AF2. Integer and coarse columns cannot be tested this way.

## Technical notes

- `np.random.default_rng(seed)` is PCG64 seeded through `SeedSequence`; its normal draws use the ziggurat method, one value per draw, so stream position *k* is simply the *k*-th normal value. The "legacy polar method" line in the generated section below is generic and does not apply to this generator.
- `rng.normal(mean, sd, n)` equals `mean + sd * rng.standard_normal(n)` bit for bit; `replay.py` asserts this for every row.
- The replay kit covers the screen's 26 blocks (234 cells) with its own fitted constants; `replay.py` covers all 64 blocks (577 cells).

## Status

- Found with `rngdetect` version 0.3.0 (PMC Open Access supplementary-spreadsheet screen, 2026-12-12).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(2025)`, then `rng.normal(5493.215, 1442.0687, 9)` | — | 0–8 | 9 of 9 |
| F1B2 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(2025)`, then `rng.normal(6328.7767, 867.2336, 18)` | — | 9–17 | 9 of 9 |
| F1B3 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(2025)`, then `rng.normal(6130.7152, 1036.2991, 27)` | — | 18–26 | 9 of 9 |
| F1B4 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(2025)`, then `rng.normal(2018.7015, 3756.9402, 36)` | — | 27–35 | 9 of 9 |
| F1B5 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(2025)`, then `rng.normal(1789.069, 371.608, 45)` | — | 36–44 | 9 of 9 |
| F1B6 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(2025)`, then `rng.normal(710.67521, 389.73846, 54)` | — | 45–53 | 9 of 9 |
| F2B1 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(2026)`, then `rng.normal(3185.00599, 1650.37249, 9)` | — | 0–8 | 9 of 9 |
| F3B1 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(42)`, then `rng.normal(5267.7464, 819.1606, 9)` | — | 0–8 | 9 of 9 |
| F3B2 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(42)`, then `rng.normal(3797.2068, 2650.0305, 18)` | — | 9–17 | 9 of 9 |
| F3B3 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(42)`, then `rng.normal(5635, 2828.874, 27)` | — | 18–26 | 9 of 9 |
| F3B4 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(42)`, then `rng.normal(5320.941, 1758.227, 36)` | — | 27–35 | 9 of 9 |
| F3B5 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(42)`, then `rng.normal(1775.1043, 948.5513, 45)` | — | 36–44 | 9 of 9 |
| F3B6 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(42)`, then `rng.normal(481.1737, 436.7111, 54)` | — | 45–53 | 9 of 9 |
| F3B7 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(42)`, then `rng.normal(330.9336, 123.3017, 63)` | — | 54–62 | 9 of 9 |
| F4B1 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(4321)`, then `rng.normal(1311.702, 1245.4328, 9)` | — | 0–8 | 9 of 9 |
| F4B2 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(4321)`, then `rng.normal(967.22065, 1268.82726, 18)` | — | 9–17 | 9 of 9 |
| F5B1 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(556)`, then `rng.normal(4464.613, 1782.702, 9)` | — | 0–8 | 9 of 9 |
| F5B2 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(556)`, then `rng.normal(3230.1709, 2285.5055, 18)` | — | 9–17 | 9 of 9 |
| F5B3 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(556)`, then `rng.normal(3433.64299, 2427.94225, 27)` | — | 18–26 | 9 of 9 |
| F5B4 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(556)`, then `rng.normal(245.10834, 548.79242, 45)` | — | 36–44 | 9 of 9 |
| F6B1 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(789)`, then `rng.normal(1049.8444, 776.2145, 45)` | — | 36–44 | 9 of 9 |
| F6B2 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(789)`, then `rng.normal(196.4512, 77.453, 63)` | — | 54–62 | 9 of 9 |
| F7B1 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(888)`, then `rng.normal(4065.048, 1502.501, 9)` | — | 0–8 | 9 of 9 |
| F7B2 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(888)`, then `rng.normal(4740.5837, 1040.5466, 18)` | — | 9–17 | 9 of 9 |
| F7B3 | Source Data.xlsx, Figure 2b | `rng = np.random.default_rng(888)`, then `rng.normal(3598.5574, 1814.1629, 27)` | — | 18–26 | 9 of 9 |
| F8B1 | Source Data.xlsx, Suppl Figure 12a | `rng = np.random.default_rng(2026)`, then `rng.normal(19.17805, 6.99146, 12)` | — | 3–11 | 9 of 9 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `source_data_figure_2b.csv` | sheet `Figure 2b`, one row per cell (567) |
| `source_data_suppl_figure_12a.csv` | sheet `Suppl Figure 12a`, one row per mouse (131) |
| `source_data_figure_2a.csv` | sheet `Figure 2a` (91 readings × 36 wells), for `checks.py` |
| `transcribe.py` | writes the three CSVs from `sources/article/Source Data.xlsx` (needs `openpyxl`) |
| `replay.py` | regenerates the 577 values with NumPy, writes `compare.csv`, exits non-zero on any mismatch |
| `compare.csv` | published, generated (exact) and diff for every reproduced cell |
| `checks.py` | generator-free checks (observations above) |
| `make_tables.py` | prints the tables in this README from `compare.csv` |
| `search_other_sheets.py` | searches all 95 sheets for the nine seeds, and seeds 0-10000 for the unexplained Pre weights (needs `openpyxl` and `sources/`) |
| `screen/` | `rngdetect screen` input and output for the unexplained Pre weights; `search_other_sheets.txt`, the output of `search_other_sheets.py` |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python make_tables.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "This work was supported by grant 16257 from the Michael J. Fox Foundation to A.P.C., and by grants R01AG034924, R35NS097283, R01AG070926, R01AG066165 and P30AG066508 from the N.I.H. to S.M.S."
