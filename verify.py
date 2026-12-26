"""Verify the stored rational continuum construction with the Python standard library."""

from collections import Counter
from fractions import Fraction
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify(path, target):
    header, *lines = path.read_text(encoding="ascii").splitlines()
    block, ranks, intensity, denominator = header.split()
    n, m = int(block), int(ranks)
    p, scale = Fraction(intensity), int(denominator)
    require((n, m, p) == target and scale > 0, "wrong target")

    totals, cells, diffs = Counter(), Counter(), Counter()
    for line_no, line in enumerate(lines, start=2):
        left, right, *values, mass = map(int, line.split())
        error = f"invalid row {line_no}"
        require(left in (0, 1) and right in (0, 1), error)
        require(len(values) == n and mass > 0, error)
        require(left or values[0] == 0, error)
        require(right or values[-1] == 0, error)
        totals[left, right] += mass
        for i, t in enumerate(values):
            require(0 <= t <= m, error)
            if t:
                cells[left, right, i, t] += mass
                for j in range(i + 1, n):
                    if values[j]:
                        d = values[j] - t
                        require(d != 0 and (j > i + 1 or d > 0), error)
                        diffs[j - i, d] += mass

    bits = (0, 1)
    target = 2 * p * scale / m
    for a in bits:
        for b in bits:
            require(totals[a, b] == scale, f"mass for {a},{b}")
            for t in range(1, m + 1):
                require(cells[a, b, 0, t] == a * target, "first cell")
                require(cells[a, b, n - 1, t] == b * target, "last cell")
        for i in range(1, n - 1):
            for t in range(1, m + 1):
                require(sum(cells[a, b, i, t] for b in bits) == target, "left test")
                require(sum(cells[b, a, i, t] for b in bits) == target, "right test")

    for j in range(1, n + 1):
        for k in range(m):
            # Formula (1). The four bit pairs have equal probability.
            same = Fraction(m * (diffs[j, k + 1] + diffs[j + 1, k - m]), 4 * scale)
            other = p**2 * (
                j * (j > 1) * Fraction(m - 1 - k, m - 1)
                + min(j + 1, n) * Fraction(k, m - 1)
            )
            require(same + other == n * p**2, f"coefficient at {j}, {k}")
    print(f"Verified density {p}, {n} cells, {m} ranks and {len(lines)} weighted rows.")
    print(f"All {n*m} pair coefficients match exactly.")


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    verify(root / "small.txt", (2, 2, Fraction(1, 4)))
    verify(root / "table.txt", (14, 28, Fraction(49, 100)))
