"""Rational upper enclosure of the right side of (7) in upper.md."""

from fractions import Fraction
from math import factorial, isqrt


def sqrt_up(x):
    scale = 10**10
    k = isqrt(x.numerator * scale**2 // x.denominator)
    u = Fraction(k + 1, scale)
    if u * u < x:
        raise ArithmeticError("invalid root enclosure")
    return u


def evaluate():
    p = Fraction(497731, 10**6)
    d = Fraction(1, 2) - p
    t = Fraction(81, 20)
    half = [13, 37, 59, 79, 95, 105, 111]
    v = half + half[::-1]
    dots = [sum(x*y for x, y in zip(v, v[j:])) for j in range(len(v)+1)]
    a = [Fraction(h, dots[0]) for h in dots]

    terms = [(-1)**(i//2) * t**i / factorial(i) for i in range(29)]
    err = t**29 / factorial(29)
    sn, cs = sum(terms[1::2]), sum(terms[::2])
    bound = 1 + 4*(p*(sn+err)/t + d*(cs+err))*sum(a[1:])
    for j in range(1, len(v)):
        h = (a[j]-a[j+1]) * (abs(cs)+err)
        k = (a[j]+a[j+1]) * (abs(sn)+err)
        c = t * sqrt_up(h*h + k*k)
        loss = (j*d + 2*j*j*d*d)/p
        bound += 2*c*loss
    return bound


if __name__ == "__main__":
    if evaluate() >= -Fraction(1, 10000):
        raise ArithmeticError("contradiction not verified")
    print("Verified (7) is below -1/10000 at p = 497731/1000000.")
