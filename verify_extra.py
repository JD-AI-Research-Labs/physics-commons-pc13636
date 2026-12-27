"""Expand increasing rank selections and apply the original table checks."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory


def expand(source, destination):
    header, *rows = source.read_text(encoding="ascii").splitlines()
    n, m, _, _ = header.split()
    n, m = int(n), int(m)
    if (n, m) != (16, 28):
        raise ValueError("unexpected dimensions")
    counts = Counter()
    for line in rows:
        k, left, right, *values, mass = map(int, line.split())
        if k not in (26, 28) or mass <= 0 or len(values) != n:
            raise ValueError("invalid input row")
        if not all(0 <= j <= k for j in values):
            raise ValueError("invalid input rank")
        for subset in combinations(range(1, m + 1), k):
            template = (0,) + subset
            realized = tuple(template[j] for j in values)
            counts[left, right, realized] += mass

    with destination.open("w", encoding="ascii") as output:
        print(header, file=output)
        for (left, right, values), mass in sorted(counts.items()):
            print(left, right, *values, mass, file=output)


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    verify = run_path(str(root / "verify.py"))["verify"]
    with TemporaryDirectory() as directory:
        table = Path(directory) / "expanded.txt"
        expand(root / "extra.txt", table)
        verify(table, (16, 28, Fraction(28, 57)))
