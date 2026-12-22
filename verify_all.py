import random
from fractions import Fraction
rng = random.Random(20528)
for _ in range(5000):
    M = Fraction(rng.randint(100, 5000), 1); r1 = Fraction(rng.randint(1, 15), 100); r0 = r1 + Fraction(rng.randint(1, 25), 100)
    assert M * r0 - M * r1 == M * (r0 - r1) > 0
    B = Fraction(rng.randint(1000, 10000), 1); p1 = Fraction(rng.randint(10, 60), 1); p0 = p1 + Fraction(rng.randint(10, 200), 1)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
assert Fraction(5000, 25) - Fraction(5000, 125) == 160
print("HLTH-20528 VERIFY_ALL_PASS (5000 trials)")
