"""Deterministic exact-arithmetic certificates for the finite-envelope note."""
import sys

if not __debug__:
    sys.exit("Verification requires assertions enabled; run without -O.")

from fractions import Fraction
from math import sqrt
from time import perf_counter

started = perf_counter()
for b in (2, 4, 6, 10, 100, 1000):
    a = 4 * b * b
    f = Fraction(a + b, 2)
    h = (
        Fraction(a - b, 2 * (b + 1))
        + Fraction(2 * b * (a - b), a + 2 * b)
        + Fraction(2 * b * b, a + 2 * b - 1)
        + Fraction(b * (b - 1), 2 * (a + b - 1))
    )
    certificate = 8 * f - (h + 3) ** 2
    if b == 4:
        assert h == Fraction(188476, 14271)
        assert f == 34
        assert certificate > 0
        print(f"b=4 exact certificate 8F-(H+3)^2={certificate}")
    print(f"b={b} F={f} deficit={sqrt(8 * float(f)) - float(h):.12f}")
print(f"diagnostic_internal_seconds={perf_counter() - started:.9f}")
print("seed=None; deterministic fractions; finite checks are not a proof")
