# Reproducing data in "Integrated diagnosis optimization design of the electronic equipment based on spatial mapping" with a random number generator

**Summary**

- 304 of the 315 numbers in columns 2–36 of the 9 × 36 "comprehensive evaluation cost matrix" C (matrices C11, C12, C13, page 32) equal the output of a seeded generator: NumPy's `RandomState(5489)`, which is also MATLAB's default `rand` stream. All 304 are reproduced at the printed four decimals.
- The recipe: nine consecutive draws form a column, each column is divided by its sum (so it sums to 1) and rounded to four decimals. Columns 2–36 come from draws 333–647, except columns 15 and 32, which come from draws 1692–1709.
- The paper presents the matrix as the result of a hierarchical-analysis evaluation of seven cost types "for this equipment". It does not say the entries were generated or simulated.
- 11 other printed cells in those columns differ from the generated value; 10 of the 11 use the same digits in another order (nine are adjacent digits swapped). Column 1 (test t1, the paper's worked example) has no generator match.

## Paper

Gu X.-p., Shi X.-J. "Integrated diagnosis optimization design of the electronic equipment based on spatial mapping." *Science Progress* 2024, 107(4), article 00368504241285770. [doi:10.1177/00368504241285770](https://doi.org/10.1177/00368504241285770) · [Europe PMC](https://europepmc.org/article/PMC/PMC11539195).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

Page 32 (section "Simulation verification", sub-section "Comprehensive evaluation of the cost matrix C") prints C = [C11 C12 C13], three 9 × 12 matrices: nine test resources by 36 tests. The paper's words:

- "Each cost category has been thoroughly examined, and test t1 is being used as an example of a thorough assessment of its test cost."
- "The comprehensive evaluation cost matrix for this equipment is C = [C11 C12 C13]."
- The section opens "Optimizing the design of an integrated diagnosis architecture for a specific type of equipment with 22 a priori faults and 36 preparatory tests is necessary."
- In "Optimization analysis of the integrated diagnosis based on the GWO algorithm": "The simulation process does not consider the characteristics of the equipment."
- In "Equipment integrated diagnosis optimization analysis": "According to the hierarchical analysis method, the test cost of each alternative test resource in lays the foundation for integrated diagnosis optimization."
- Data availability: "All data that support the findings of this study are included in this manuscript and its supplementary information files."

The paper names no software and states no seed. The matrix is typeset in the article text; `Science-Progress-2024-PMC11539195-10.1177--00368504241285770-diagnosis-cost-matrix.csv` is the transcription (rows 1–9, columns `C11_1` … `C13_12`).

## Finding

The complete program below regenerates every claimed value (MATLAB, because the stream is its default; `replay.py` is the NumPy version; `replay.m` adds the Octave state loading).

```matlab
% Cost matrix C (9 test resources x 36 tests), page 32 of the paper
rng('default');                      % Mersenne Twister, seed 5489
U = rand(9, 190);                    % 1710 draws, filled column by column
C = nan(9, 36);                      % column 1 (test t1) is not generated
for k = 2:36
  s = 36 + k;                        % stream column feeding matrix column k
  if k == 15, s = 189; end           % columns 15 and 32 take the last two stream columns
  if k == 32, s = 190; end
  C(:, k) = U(:, s) / sum(U(:, s));  % each column sums to 1
end
C = round(C * 1e4) / 1e4;            % printed to four decimals
C11 = C(:, 1:12); C12 = C(:, 13:24); C13 = C(:, 25:36);
```

- **Ranges and distributions.** Uniform draws on (0, 1), normalised within each column of nine; no other scale or offset, and no derived columns.
- **Stream positions** (0-based draw numbers). Columns 2–14, 16–31 and 33–36 sit at draws 333–647, nine per column in order. Column 15 is draws 1692–1700 and column 32 is draws 1701–1709. Draws 324–332 (just before column 2), 450–458 and 603–611 are not printed anywhere.
- **Rounding.** All 304 cells equal the generated value rounded to four decimals (round half up).
- The paper does not say these values were simulated or randomly generated.

Run `python replay.py`; it ends with the line `304 of 304 claimed values reproduced at the printed four decimals.` and writes `compare.csv`. `octave --no-gui --quiet replay.m` ends with `304 of 304 claimed values reproduced in MATLAB/Octave.`

### Published vs generated values

Published (as printed) and generated (rounded to four decimals) for rows 1–9 of seven columns; `compare.csv` has all 36 columns with the unrounded generated values and the differences.

<table>
  <thead>
    <tr>
      <th rowspan="2">row</th>
      <th colspan="2">C11_2</th>
      <th colspan="2">C11_3</th>
      <th colspan="2">C11_4</th>
      <th colspan="2">C11_5</th>
      <th colspan="2">C13_10</th>
      <th colspan="2">C13_11</th>
      <th colspan="2">C13_12</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="center">1</td><td align="right">0.2173</td><td align="right">0.2173</td><td align="right">0.0113</td><td align="right">0.0113</td><td align="right">0.1477</td><td align="right">0.1477</td><td align="right">0.0076</td><td align="right">0.0076</td><td align="right">0.1071</td><td align="right">0.1071</td><td align="right">0.1428</td><td align="right">0.1482</td><td align="right">0.0669</td><td align="right">0.0669</td></tr>
    <tr><td align="center">2</td><td align="right">0.0369</td><td align="right">0.0369</td><td align="right">0.1578</td><td align="right">0.1578</td><td align="right">0.1404</td><td align="right">0.1404</td><td align="right">0.1304</td><td align="right">0.1304</td><td align="right">0.0451</td><td align="right">0.0451</td><td align="right">0.1121</td><td align="right">0.1121</td><td align="right">0.1736</td><td align="right">0.1763</td></tr>
    <tr><td align="center">3</td><td align="right">0.0235</td><td align="right">0.0235</td><td align="right">0.0576</td><td align="right">0.0576</td><td align="right">0.1136</td><td align="right">0.1136</td><td align="right">0.2049</td><td align="right">0.2049</td><td align="right">0.1218</td><td align="right">0.1218</td><td align="right">0.1789</td><td align="right">0.1789</td><td align="right">0.2011</td><td align="right">0.2011</td></tr>
    <tr><td align="center">4</td><td align="right">0.0822</td><td align="right">0.0822</td><td align="right">0.0904</td><td align="right">0.0904</td><td align="right">0.1407</td><td align="right">0.1470</td><td align="right">0.1555</td><td align="right">0.1555</td><td align="right">0.0153</td><td align="right">0.0153</td><td align="right">0.1118</td><td align="right">0.1118</td><td align="right">0.0102</td><td align="right">0.0102</td></tr>
    <tr><td align="center">5</td><td align="right">0.0437</td><td align="right">0.0437</td><td align="right">0.1172</td><td align="right">0.1172</td><td align="right">0.1404</td><td align="right">0.1404</td><td align="right">0.0443</td><td align="right">0.0443</td><td align="right">0.1144</td><td align="right">0.1144</td><td align="right">0.0033</td><td align="right">0.0033</td><td align="right">0.1962</td><td align="right">0.1962</td></tr>
    <tr><td align="center">6</td><td align="right">0.1081</td><td align="right">0.1081</td><td align="right">0.2016</td><td align="right">0.2016</td><td align="right">0.0375</td><td align="right">0.0375</td><td align="right">0.0857</td><td align="right">0.0857</td><td align="right">0.1208</td><td align="right">0.1208</td><td align="right">0.0233</td><td align="right">0.0233</td><td align="right">0.1157</td><td align="right">0.1157</td></tr>
    <tr><td align="center">7</td><td align="right">0.0750</td><td align="right">0.0750</td><td align="right">0.0894</td><td align="right">0.0894</td><td align="right">0.0270</td><td align="right">0.0270</td><td align="right">0.1071</td><td align="right">0.1071</td><td align="right">0.1334</td><td align="right">0.1334</td><td align="right">0.1663</td><td align="right">0.1663</td><td align="right">0.0158</td><td align="right">0.0158</td></tr>
    <tr><td align="center">8</td><td align="right">0.2101</td><td align="right">0.2101</td><td align="right">0.2103</td><td align="right">0.2103</td><td align="right">0.2104</td><td align="right">0.2104</td><td align="right">0.2281</td><td align="right">0.2281</td><td align="right">0.1628</td><td align="right">0.1628</td><td align="right">0.0933</td><td align="right">0.0933</td><td align="right">0.1563</td><td align="right">0.1563</td></tr>
    <tr><td align="center">9</td><td align="right">0.2032</td><td align="right">0.2032</td><td align="right">0.0645</td><td align="right">0.0645</td><td align="right">0.0360</td><td align="right">0.0360</td><td align="right">0.0363</td><td align="right">0.0363</td><td align="right">0.1795</td><td align="right">0.1795</td><td align="right">0.1628</td><td align="right">0.1628</td><td align="right">0.0615</td><td align="right">0.0615</td></tr>
  </tbody>
</table>

### The 11 cells that differ

| row | column | published | generated (4 dp) | generated (unrounded) |
|---|---|---|---|---|
| 4 | C11_4 | 0.1407 | 0.1470 | 0.1470455 |
| 8 | C12_4 | 0.0588 | 0.0558 | 0.0557676 |
| 4 | C12_7 | 0.1403 | 0.1043 | 0.1042890 |
| 7 | C12_11 | 0.3520 | 0.0352 | 0.0351574 |
| 6 | C12_12 | 0.0861 | 0.0816 | 0.0816001 |
| 8 | C12_12 | 0.1573 | 0.1537 | 0.1537318 |
| 5 | C13_2 | 0.1791 | 0.1719 | 0.1719373 |
| 8 | C13_3 | 0.0789 | 0.0798 | 0.0797997 |
| 4 | C13_4 | 0.1457 | 0.1475 | 0.1474866 |
| 1 | C13_11 | 0.1428 | 0.1482 | 0.1482155 |
| 2 | C13_12 | 0.1736 | 0.1763 | 0.1763208 |
These cells are listed in `NOT_REPRODUCED` in `replay.py` and are not claimed.

## Supporting observations (`python checks.py`)

1. **Differing cells.** 11 of the 315 cells in columns 2–36 differ from the generated value. Nine are adjacent-digit swaps of it (`0.1407` for `0.1470`), one is a digit moved (`0.3520` for `0.0352`) and one has a digit changed (`0.0588` for `0.0558`).
2. **Column sums.** The 25 columns without a differing cell have printed sums within 0.0002 of 1. The 10 columns containing a differing cell are off by 0.0008 to 0.3169. Replacing each differing cell by the generated value brings all 10 within 0.0002 of 1. The `0.3520` makes the sum of C12 column 11 equal 1.3169.
3. **Rounding.** Round-to-nearest fits all 304 cells; truncation would fit 152.
4. **Column 1 and the worked example.** The text prints C1 = [0.1479 0.1184 0.1111 0.1232 0.1383 0.1088 0.0655 0.0878 0.0991]ᵀ for test t1. Column 1 of C11 is the same vector except the first entry (`0.1429` for `0.1479`); its sum is 0.9951.
5. **C1 from the paper's own formula.** The paper defines C1 = S1·(μ1)ᵀ and prints S1 and μ1 (pages 30–31). Recomputing the product from the printed numbers agrees with 6 of the 9 printed C1 entries to within 0.00015, and not with rows 3, 4 and 9 (`0.1111` vs 0.1288, `0.1232` vs 0.1203, `0.0991` vs 0.0984). The paper prints no S or μ for the other 35 tests.
6. **Skipped columns.** Stream columns 50 and 67 (draws 450–458 and 603–611) are where columns 15 and 32 would sit in order. Their smallest normalised entries are 0.00025 and 0.00008; in the 33 printed stream columns 37–71 the smallest is 0.0015, which is also the smallest entry printed outside column 1.
7. **Search for C1.** No window of nine draws in the first 2,000,000 draws of the stream matches more than 2 of the 9 entries of C1, as a normalised block.

## Not explained

- **Column 1 of C11** (9 cells). No generator match: `rngdetect screen` on the nine values (main index, CPU, `screen/c11col1.screen.json`) found none, and observation 7 of `checks.py` finds no match for the vector C1 in 2,000,000 draws of this stream. Nine values are a weak test.
- **The 11 differing cells.** Each equals the generated value up to a digit slip; a transcription or typesetting step after generation would fit, but nothing here shows it.
- **Why draws 1692–1709 supply columns 15 and 32**, what draws 0–323 and 648–1691 were used for, and whether a rule (for example a minimum entry) caused two columns to be redrawn. Observation 6 is consistent with that, not proof.
- **Other numbers in the paper.** The fault-rate matrix Cf (9 × 36, values 0.001–0.009), the fuzzy matrix ξ1 (integers 0–9) and the symmetric matrices Df1, Df2 were not matched. `rngdetect screen` on the rows of Cf and of ξ1 found no hit (`screen/cf_rows.screen.json`, `screen/xi_rows.screen.json`; the CSV inputs are alongside). Df1 and Df2 were not screened separately; the Europe PMC PDF vector screen covered 149 sequences of the paper and reported only the cost matrix.

## Open checks

- Whether the cost matrix is the one used in the paper's optimisation results (Table 4, Figure 13). The text does not give the matrix passed to the optimiser.
- Whether the equipment is real or hypothetical, and where the other 35 columns come from.
- An earlier version of this work (thesis, conference paper) by the same authors was not searched for.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access PDF screen, 2026-11-18).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper
presents as data or results exactly from a standard random-number generator with a
well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
authors probably used that language), so you do not need to trust any detection tool: run
them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

## Technical notes

- NumPy's `RandomState(5489).random_sample()` and MATLAB's `rand` after `rng('default')` produce the same 53-bit doubles. `rand(9,190)` fills column by column, so stream column *s* (1-based) is draws 9(*s*−1) to 9(*s*−1)+8 (0-based). The rngdetect generator name is `numpy_legacy:uniform`, seed 5489.
- The screen reported 18 of these columns (162 values) as separate blocks, each with a fitted scale equal to 1 / (sum of its nine draws). The 304 cells here include 142 beyond those.
- Octave loads the MATLAB state from `mt19937_seed5489_state.txt` (624 words of `RandomState(5489).get_state()[1]`, then `1`).

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x79 y173' | `np.random.seed(5489)`, then `-1e-05 + 0.22266 * np.random.random_sample(441)` | `rng('default')`, then `-1e-05 + 0.22266 * rand(441, 1)` | 432–440 | 9 of 9 |
| F1B2 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x79 y173' | `np.random.seed(5489)`, then `0 + 0.2843 * np.random.random_sample(549)` | `rng('default')`, then `0 + 0.2843 * rand(549, 1)` | 540–548 | 9 of 9 |
| F1B3 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x106 y173' | `np.random.seed(5489)`, then `0 + 0.2208 * np.random.random_sample(342)` | `rng('default')`, then `0 + 0.2208 * rand(342, 1)` | 333–341 | 9 of 9 |
| F1B4 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x187 y173' | `np.random.seed(5489)`, then `0 + 0.2324 * np.random.random_sample(369)` | `rng('default')`, then `0 + 0.2324 * rand(369, 1)` | 360–368 | 9 of 9 |
| F1B5 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x187 y173' | `np.random.seed(5489)`, then `3e-05 + 0.24859 * np.random.random_sample(477)` | `rng('default')`, then `3e-05 + 0.24859 * rand(477, 1)` | 468–476 | 9 of 9 |
| F1B6 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x187 y173' | `np.random.seed(5489)`, then `-2e-05 + 0.19499 * np.random.random_sample(585)` | `rng('default')`, then `-2e-05 + 0.19499 * rand(585, 1)` | 576–584 | 9 of 9 |
| F1B7 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x215 y173' | `np.random.seed(5489)`, then `0 + 0.2524 * np.random.random_sample(594)` | `rng('default')`, then `0 + 0.2524 * rand(594, 1)` | 585–593 | 9 of 9 |
| F1B8 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x242 y173' | `np.random.seed(5489)`, then `-3e-05 + 0.22721 * np.random.random_sample(603)` | `rng('default')`, then `-3e-05 + 0.22721 * rand(603, 1)` | 594–602 | 9 of 9 |
| F1B9 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x269 y173' | `np.random.seed(5489)`, then `0.0001 + 0.2213 * np.random.random_sample(396)` | `rng('default')`, then `0.0001 + 0.2213 * rand(396, 1)` | 387–395 | 9 of 9 |
| F1B10 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x269 y173' | `np.random.seed(5489)`, then `0 + 0.2316 * np.random.random_sample(1710)` | `rng('default')`, then `0 + 0.2316 * rand(1710, 1)` | 1701–1709 | 9 of 9 |
| F1B11 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x323 y173' | `np.random.seed(5489)`, then `0 + 0.2396 * np.random.random_sample(414)` | `rng('default')`, then `0 + 0.2396 * rand(414, 1)` | 405–413 | 9 of 9 |
| F1B12 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x323 y173' | `np.random.seed(5489)`, then `-1e-05 + 0.27876 * np.random.random_sample(522)` | `rng('default')`, then `-1e-05 + 0.27876 * rand(522, 1)` | 513–521 | 9 of 9 |
| F1B13 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x350 y173' | `np.random.seed(5489)`, then `0 + 0.2196 * np.random.random_sample(423)` | `rng('default')`, then `0 + 0.2196 * rand(423, 1)` | 414–422 | 9 of 9 |
| F1B14 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x133 y173' | `np.random.seed(5489)`, then `0 + 0.2042 * np.random.random_sample(1701)` | `rng('default')`, then `0 + 0.2042 * rand(1701, 1)` | 1692–1700 | 9 of 9 |
| F1B15 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x296 y173' | `np.random.seed(5489)`, then `4e-05 + 0.29747 * np.random.random_sample(405)` | `rng('default')`, then `4e-05 + 0.29747 * rand(405, 1)` | 396–404 | 9 of 9 |
| F1B16 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x296 y173' | `np.random.seed(5489)`, then `0 + 0.2051 * np.random.random_sample(513)` | `rng('default')`, then `0 + 0.2051 * rand(513, 1)` | 504–512 | 9 of 9 |
| F1B17 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x296 y173' | `np.random.seed(5489)`, then `-0.0001 + 0.1789 * np.random.random_sample(621)` | `rng('default')`, then `-0.0001 + 0.1789 * rand(621, 1)` | 612–620 | 9 of 9 |
| F1B18 | https://pmc-oa-opendata.s3.amazonaws.com/PMC11539195.1/PMC11539195.1.pdf [page 32], column 'p32 col@x378 y173' | `np.random.seed(5489)`, then `2e-05 + 0.22402 * np.random.random_sample(432)` | `rng('default')`, then `2e-05 + 0.22402 * rand(432, 1)` | 423–431 | 9 of 9 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `Science-Progress-2024-PMC11539195-10.1177--00368504241285770-diagnosis-cost-matrix.csv` | the printed matrix C (9 × 36), transcribed from the article XML |
| `replay.py` | NumPy replay; writes `compare.csv`; exits non-zero on any claimed mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe for MATLAB / GNU Octave |
| `checks.py` | the numbered observations above |
| `compare.csv` | published, generated and difference for every cell |
| `screen/` | `rngdetect screen` inputs and outputs for the columns tested in "Not explained" |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "The authors received no financial support for the research, authorship, and/or publication of this article."
