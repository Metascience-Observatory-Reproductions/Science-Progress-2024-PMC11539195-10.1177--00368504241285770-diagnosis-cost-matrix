"""Consistency checks on the printed cost matrix C (page 32).  NumPy only.

Run:  python checks.py
Numbered observations are quoted in README.md.
"""
import csv

import numpy as np

CSV = "Science-Progress-2024-PMC11539195-10.1177--00368504241285770-diagnosis-cost-matrix.csv"

with open(CSV, newline="") as f:
    rd = csv.reader(f)
    names = next(rd)[1:]
    text = [r[1:] for r in rd]
P = np.array([[float(c) for c in r] for r in text])            # 9 x 36, as printed

# --- the generator recipe (same as replay.py) -----------------------------------------------
U = np.random.RandomState(5489).random_sample(9 * 190).reshape(9, 190, order="F")
def stream_col(k):                         # matrix column k (1-based, 2..36) -> stream column (1-based)
    return {15: 189, 32: 190}.get(k, 36 + k)
G = np.full((9, 36), np.nan)
for k in range(2, 37):
    v = U[:, stream_col(k) - 1]
    G[:, k - 1] = v / v.sum()
R = np.floor(G * 1e4 + 0.5) / 1e4          # generated, rounded to four decimals
diff = (~np.isnan(G)) & (np.round(P * 1e4) != np.round(R * 1e4))
cells = [(int(i) + 1, int(j) + 1) for i, j in zip(*np.where(diff))]
cols_diff = sorted({j for _, j in cells})


def name(j):
    return names[j - 1]


print("1. Cells of columns 2-36 that differ from the generated value rounded to 4 decimals")
print(f"   {len(cells)} of {9 * 35}; the other {9 * 35 - len(cells)} are equal.")
for i, j in cells:
    pt, gt = text[i - 1][j - 1], f"{R[i - 1, j - 1]:.4f}"
    d = [q for q in range(len(pt)) if pt[q] != gt[q]]
    if sorted(pt) != sorted(gt):
        kind = "one digit changed"
    elif len(d) == 2 and d[1] - d[0] == 1:
        kind = "adjacent digits swapped"
    else:
        kind = "same digits, other order"
    print(f"   row {i} {name(j)}: printed {pt}, generated {gt}  ({kind}; generated unrounded {G[i-1, j-1]:.6f})")
n_swap = sum(1 for i, j in cells
             if sorted(text[i - 1][j - 1]) == sorted(f"{R[i-1, j-1]:.4f}"))
print(f"   {n_swap} of {len(cells)} printed values use the same digits as the generated value in a different order.")

print("\n2. Column sums (the generated columns sum to 1 by construction)")
sums = P.sum(0)
clean = [j for j in range(2, 37) if j not in cols_diff]
print(f"   {len(clean)} reproduced columns without a differing cell: printed sums within "
      f"{max(abs(sums[j-1] - 1) for j in clean):.4f} of 1 (rounding of nine 4-decimal values allows 0.00045).")
print(f"   {len(cols_diff)} columns containing a differing cell: printed sums deviate from 1 by "
      + ", ".join(f"{abs(sums[j-1]-1):.4f}" for j in cols_diff))
fixed = P.copy()
for i, j in cells:
    fixed[i - 1, j - 1] = R[i - 1, j - 1]
print(f"   with each differing cell replaced by the generated value these columns sum to within "
      f"{max(abs(fixed[:, j-1].sum() - 1) for j in cols_diff):.4f} of 1.")
print(f"   column 1: printed sum {sums[0]:.4f}.")

print("\n3. Rounding rule of the 304 reproduced cells")
ok = ~np.isnan(G) & ~diff
fl = np.floor(G * 1e4 + 1e-9) / 1e4
print(f"   round(): {int((np.round(P*1e4)[ok] == np.round(R*1e4)[ok]).sum())} of {int(ok.sum())};"
      f" floor() would also fit {int((np.round(P*1e4)[ok] == np.round(fl*1e4)[ok]).sum())} of them.")

print("\n4. Column 1 of C11 against the vector C1 printed in the text (test t1)")
C1 = np.array([0.1479, 0.1184, 0.1111, 0.1232, 0.1383, 0.1088, 0.0655, 0.0878, 0.0991])
print("   C1 in the text:     ", C1, " sum", round(C1.sum(), 4))
print("   column 1 of C11:    ", P[:, 0], " sum", round(P[:, 0].sum(), 4))
print("   entries that differ:", [(int(i) + 1, float(C1[i]), float(P[i, 0])) for i in np.where(C1 != P[:, 0])[0]])

# S and mu of the worked example, as printed on pages 30-31
S1 = [[0.0357,0.0968,0.1622,0.2500,0.2222,0.111,0.2188,0.1500,0.0476,0.1081],
      [0.2500,0.0323,0.0811,0.1250,0.1481,0.0370,0.1563,0.1500,0.0925,0.1622],
      [0,0.0645,0.1081,0.1667,0.0370,0.0741,0.1857,0,0.0714,0.0541],
      [0.714,0.2581,0.1351,0.2083,0.0741,0.0370,0.0938,0.2000,0.1667,0.1351],
      [0.1429,0.2258,0.0270,0,0.0370,0,0.0625,0.0500,0.1905,0.0811],
      [0.2500,0.0968,0,0.0833,0,0.0741,0,0,0.1667,0.1892],
      [0.1071,0,0.0811,0.0417,0.0370,0.1852,0.0313,0.1000,0.1429,0.1622],
      [0.0357,0.0645,0.1892,0.0417,0.2593,0.1852,0.1857,0.3500,0.1190,0],
      [0.1071,0.1613,0.2162,0.0833,0.1852,0.2963,0.0625,0,0,0.1081]]
S2 = [[0.1190,0.2051,0,0.0714,0.0667,0.1563,0.1481,0.1429,0.2414,0],
      [0.0925,0.1026,0.2333,0,0.1000,0.0938,0.0370,0.1714,0.1034,0.0833],
      [0.1667,0.1282,0.0667,0.1429,0.1333,0,0.1852,0.0857,0.1379,0.2083],
      [0.1429,0.0769,0.1667,0.2500,0.2333,0.1250,0.1111,0.1143,0.0345,0.2917],
      [0.1905,0.1538,0.2000,0.2143,0,0.1875,0.2963,0,0,0.1667],
      [0.1190,0.2051,0.1000,0.0714,0.2000,0.2188,0.1481,0.0571,0.2069,0.0417],
      [0.0952,0.1026,0.1333,0.1071,0.1667,0,0.0370,0.1429,0.1724,0],
      [0.0714,0.0256,0.1000,0.1429,0.0333,0.0625,0,0.2000,0.0690,0.0833],
      [0,0,0,0,0.0667,0.1563,0.0370,0.0857,0.0345,0.1250]]
S3 = [[0.1765,0.0811,0.1429,0.1111,0.1935,0.2759,0.1795,0,0.2381],
      [0.0882,0.2162,0,0.1481,0.0968,0.1379,0.2051,0.1154,0.0476],
      [0.1176,0.1892,0.1429,0.1852,0.1290,0.0345,0.1769,0.0769,0.1905],
      [0.1471,0.1081,0.0714,0.0370,0.1613,0,0.1282,0.1308,0],
      [0.0297,0.0274,0.2500,0,0.0323,0.1034,0.2051,0.2692,0.1905],
      [0,0,0.1429,0.1481,0.2581,0.1724,0.0256,0.1154,0.0476],
      [0.0882,0.1892,0,0.0370,0.0323,0.0345,0,0,0.0476],
      [0.2059,0.0811,0.1071,0.1852,0.0968,0.0690,0.0769,0.1154,0.0476],
      [0.1471,0.1081,0.1429,0.1081,0,0.1724,0.1026,0.0769,0.1905]]
mu = [[0.0048,0.0104,0.0109,0.0017,0.0012,0.0085,0.0044,0.0042,0.0243,0.0335],
      [0.0185,0.0102,0.0087,0.0206,0.0654,0.0208,0.0705,0.0082,0.0442,0.0129],
      [0.0785,0.0585,0.0646,0.0168,0.0397,0.0912,0.1777,0.0601,0.0290]]
def c_from(S):
    return sum(np.array(s) @ np.array(m) for s, m in zip(S, mu))
cp = c_from([S1, S2, S3])
S1f = [r[:] for r in S1]; S1f[0][5] = 0.1111; S1f[3][0] = 0.0714
cf = c_from([S1f, S2, S3])
print("\n5. C1 recomputed from the worked example, C1 = S1.mu1^T (S and mu as printed on pages 30-31)")
print("   as printed:         ", cp.round(4), " sum", round(cp.sum(), 4))
print("   printed C1 - this:  ", (C1 - cp).round(4))
print("   with S1 entries 0.111 -> 0.1111 and 0.714 -> 0.0714:", cf.round(4))
print(f"   {int((np.abs(C1 - cp) <= 1.5e-4).sum())} of 9 printed C1 entries are within 0.00015 of the product "
      f"(rows {[int(i)+1 for i in np.where(np.abs(C1 - cp) > 1.5e-4)[0]]} are not).")

print("\n6. Stream bookkeeping (stream positions are 0-based draw numbers)")
print("   matrix columns 2-36 use stream columns 37-71 (draws 333-647) except columns 15 and 32,"
      " which use stream columns 188 and 189 (draws 1692-1700 and 1701-1709).")
print("   draws 324-332, 450-458 and 603-611 (stream columns 36, 50, 67) are not printed anywhere:")
for s in (36, 50, 67):
    v = U[:, s]; x = v / v.sum()
    print(f"     stream column {s} (draws {9*s}-{9*s+8}): smallest normalised entry {x.min():.5f}")
mins = [(U[:, s] / U[:, s].sum()).min() for s in range(36, 72) if s not in (36, 50, 67)]
print(f"   the other 33 stream columns 37-71: smallest normalised entry {min(mins):.4f} (largest of the minima {max(mins):.4f})")
print(f"   smallest printed entry in the matrix outside the redrawn columns: {P[:, 1:].min():.4f}")

print("\n7. Search for the vector C1 (as a normalised block of nine draws) in the first 2,000,000 draws of the seed-5489 stream")
from numpy.lib.stride_tricks import sliding_window_view as sw
u = np.random.RandomState(5489).random_sample(2_000_000)
best = 0
step = 200_000
for a in range(0, len(u), step):
    W = sw(u[a:a + step + 8], 9)
    X = W / W.sum(1, keepdims=True)
    best = max(best, int((np.abs(X - C1) < 6e-5).sum(1).max()))
print(f"   most entries of C1 matched by any window: {best} of 9 (a true match gives 9).")
