"""Regenerate the cost matrix C printed on page 32 of Gu & Shi (2024) and compare it with the paper.

NumPy only.  One seed, one stream of random_sample() draws (the same doubles as MATLAB's
rand after rng('default')).  Matrix column k (k = 2..36) is nine consecutive draws divided by
their sum and printed to four decimals.  Writes compare.csv.  Exit status 1 if any claimed
cell fails to reproduce, or if a cell listed as differing turns out to match.
"""
import csv
import sys

import numpy as np

CSV = "Science-Progress-2024-PMC11539195-10.1177--00368504241285770-diagnosis-cost-matrix.csv"

# Cells the recipe does NOT reproduce (matrix row, matrix column; both 1-based).
# Column 1 (test t1, the paper's worked example) has no generator; the 11 other cells differ
# from the generated value in one entry of an otherwise reproduced column (see README).
NOT_REPRODUCED = {(i, 1) for i in range(1, 10)} | {
    (4, 4), (8, 16), (4, 19), (7, 23), (6, 24), (8, 24),
    (5, 26), (8, 27), (4, 28), (1, 35), (2, 36),
}


def generate():
    """Return G, a 9 x 36 array of unrounded generated values (column 1 = NaN)."""
    rs = np.random.RandomState(5489)
    U = rs.random_sample(9 * 190).reshape(9, 190, order="F")  # MATLAB rand(9,190)
    G = np.full((9, 36), np.nan)
    for k in range(2, 37):                 # matrix column k, 1-based
        s = 36 + k                         # stream column, 1-based
        if k == 15:
            s = 189
        if k == 32:
            s = 190
        v = U[:, s - 1]
        G[:, k - 1] = v / v.sum()
    return G


def main():
    with open(CSV, newline="") as f:
        rd = csv.reader(f)
        names = next(rd)[1:]
        text = [r[1:] for r in rd]
    P = np.array([[float(c) for c in r] for r in text])
    G = generate()
    out = [["row"] + [f"{n}_{s}" for n in names for s in ("published", "generated", "diff")]]
    claimed = ok = 0
    bad = []
    unexpected = []
    for i in range(9):
        row = [i + 1]
        for j, n in enumerate(names):
            p, g = P[i, j], G[i, j]
            if np.isnan(g):
                row += [text[i][j], "", ""]
                continue
            d = p - g
            row += [text[i][j], repr(float(g)), "0" if d == 0 else f"{d:.2e}"]
            same = int(np.floor(g * 1e4 + 0.5)) == int(round(p * 1e4))
            if (i + 1, j + 1) in NOT_REPRODUCED:
                if same:
                    unexpected.append((i + 1, j + 1))
            else:
                claimed += 1
                if same:
                    ok += 1
                else:
                    bad.append((i + 1, j + 1, p, g))
        out.append(row)
    with open("compare.csv", "w", newline="") as f:
        csv.writer(f).writerows(out)
    n_nr = len(NOT_REPRODUCED) - 9
    print(f"{n_nr} cells in reproduced columns differ from the generated value "
          f"(listed in NOT_REPRODUCED); column 1 (9 cells) has no generator.")
    for b in bad:
        print("MISMATCH row %d col %d published %.4f generated %.6f" % b)
    for u in unexpected:
        print("UNEXPECTED MATCH row %d col %d" % u)
    print(f"{ok} of {claimed} claimed values reproduced at the printed four decimals.")
    return 0 if (ok == claimed and not unexpected) else 1


if __name__ == "__main__":
    sys.exit(main())
