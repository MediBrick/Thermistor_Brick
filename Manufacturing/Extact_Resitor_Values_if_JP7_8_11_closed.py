#
# If JP7,8 and 11 are closed the actual values can be calculated
# from the measurements over the resistors.
# R3, R4, R7 are not affected.
# The issue is that there is parallel path to R1,2,5,6,8,9.
# Using a least square solver is easiest approach to solve the
# non linear equations.
# The actual values of R1,2,5,6,8,9 are extracted from the
# measurements over these resistors.
#
# The script reads the 'Measured' rows of 'Measured and Calculated Resistance.md',
# solves each board and fills the matching 'Actual' rows (R3, R4, R7 are copied
# as measured). Table column order: R1 R2 R3 R4 R5 R6 R7 R8 R9.
# R1,R2,R5,R6,R8,R9 = 7k,11k,7k,11k,7k,11k nominal.
#

import numpy as np
from scipy.optimize import least_squares

import re
from pathlib import Path

TABLE = Path(__file__).with_name("Measured and Calculated Resistance.md")
SOLVE_IDX = [0, 1, 4, 5, 7, 8]   # table columns of R1, R2, R5, R6, R8, R9

def predicted(x):
    lower = x[0::2]                 # R1, R5, R8 (7k)
    upper = x[1::2]                 # R2, R6, R9 (11k)
    branch = lower + upper
    result = []

    for i in range(3):
        other = [j for j in range(3) if j != i]
        t = 1 / sum(1 / branch[j] for j in other)
        result.extend([
            1 / (1/lower[i] + 1/(upper[i] + t)),
            1 / (1/upper[i] + 1/(lower[i] + t)),
        ])
    return np.array(result)

def solve(measured):
    # starting point: nominal 7k / 11k
    fit = least_squares(
        lambda x: predicted(x) - measured,
        x0=[7, 11, 7, 11, 7, 11],
        bounds=(0.001, np.inf),
    )
    return fit.x, max(abs(predicted(fit.x) - measured))

lines = TABLE.read_text().split("\n")
rows = {}
for n, line in enumerate(lines):
    m = re.match(r"\s*(\d+_\d+) Measured\s*\|(.*)", line)
    if m:
        rows[m.group(1)] = [float(v) for v in m.group(2).split("|") if v.strip()]

for n, line in enumerate(lines):
    m = re.match(r"\s*(\d+_\d+) Actual\s*\|", line)
    if not (m and m.group(1) in rows):
        continue
    board = m.group(1)
    vals = list(rows[board])                      # 20k resistors stay as measured
    x, err = solve(np.array([vals[i] for i in SOLVE_IDX]))
    for i, v in zip(SOLVE_IDX, x):
        vals[i] = v
    lines[n] = f"{board} Actual | " + " | ".join(f"{v:.2f}" for v in vals) + " |"
    print(board, " ".join(f"{v:.3f}" for v in vals), f"mismatch {err:.1e}")

TABLE.write_text("\n".join(lines))
