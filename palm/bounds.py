"""Rational verification of a Palm-coordinate bound. Python 3.9 or later."""
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path


D = 1024
SCALE = 10**14


def check(ok):
    if not ok:
        raise ArithmeticError("bound check failed")


def down(x):
    return int(x*SCALE // 1)


def wave(t, count):
    # Approximate exp(i*t/D) by a Taylor sum, then step along the grid.
    z = t/D
    check(z >= 0 and z**13 * SCALE <= factorial(13))
    a = down(sum((-1)**(j//2)*z**j/factorial(j) for j in range(0, 13, 2)))
    b = down(sum((-1)**(j//2)*z**j/factorial(j) for j in range(1, 13, 2)))
    x, y = SCALE, 0
    values = []
    for _ in range(count):
        x, y = (a*x-b*y)//SCALE, (a*y+b*x)//SCALE
        check(x*x+y*y <= 4*SCALE*SCALE)
        values.append((x, y))
    return values[D-1:]


def verify():
    headers = Path(__file__).with_name("coeffs.txt").read_text(
        encoding="ascii").splitlines()
    top, u, v, *terms = [list(map(int, row.split())) for row in headers]
    numerator, end = top
    p = F(numerator, 10**6)
    K = len(u)
    check(p > 0 and end >= K >= 1 and len(v) == K and min(v) >= 0)
    weights = sum(z[1] for z in terms)
    check(weights > 0)
    source = []
    curvature = 0
    for t, w, *taps in terms:
        check(w > 0 and len(taps) == 2*(K+1))
        t = F(t, 100)
        re, im = taps[::2], taps[1::2]
        norm = sum(x*x for x in taps)
        check(norm > 0)
        source.append((wave(t, end*D), F(w, weights*norm), re, im))
        curvature += t*t*F(w, weights)

    samples = [0]*((end-1)*D+1)
    for k in range(1, K+1):
        a, b = F(u[k-1], 10**10), F(v[k-1], 10**10)
        values = [0]*len(samples)
        size = 0
        start = (k-1)*D
        for coords, factor, re, im in source:
            x = sum(re[i]*re[i+k]+im[i]*im[i+k] for i in range(K+1-k))
            y = sum(re[i]*im[i+k]-im[i]*re[i+k] for i in range(K+1-k))
            size += (isqrt(x*x+y*y)+1)*factor
            X, Y = down(x*factor), down(y*factor)
            for i, (c, s) in enumerate(coords[start:], start):
                values[i] += X*c-Y*s
        check(a+b*end >= size)
        first = down(a+b)*SCALE
        step = down(b/D)*SCALE
        error = (8*end*D + 3*len(source))*SCALE
        for i in range(start, len(samples)):
            samples[i] = max(samples[i], values[i] + error - first - i*step)

    integral = F(2*sum(samples)-samples[0]-samples[-1], 2*D*SCALE**2)
    integral += F(end-1, 12*D**2)*curvature
    total = sum(F(a, 10**10)+k*F(b, 10**10)/p
                for k, (a, b) in enumerate(zip(u, v), 1))
    bound = 1+2*(total+p*integral)
    print("Filters, maximum gap index, panels:", len(terms), K, len(samples)-1)
    print("Upper bound rounded up in millionths:", -((-10**6*bound)//1))
    check(bound < 0)
    print("Excluded intensity", p)


if __name__ == "__main__":
    verify()
