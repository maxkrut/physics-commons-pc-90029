"""An integer certificate for the continuous growth-rate bound in PC-90029.
Python >= 3.9. No dependencies. Every comparison uses integers or Fraction.
"""
from fractions import Fraction as Q
import sys


def A(t):
    return (t - t**3 / 3) / 4 - t * (1 + t**2) / (4 * (1 + 6*t**2 + t**4))


def ceil_div(a, b):
    return -(-a // b)


def certify(s, n):
    if n <= 0 or n % 20 or s <= 0:
        raise ValueError("use a positive threshold and a positive multiple of 20")
    scale = 10**12
    cdf = [A(Q(i, n)) for i in range(n + 1)]
    if not (cdf[0] == 0 and cdf[-1] == Q(5,48)):
        raise ArithmeticError("mass")
    masses = [y - x for x, y in zip(cdf, cdf[1:])]
    if min(masses) < 0:
        raise ArithmeticError("negative mass")
    weights = [ceil_div(v.numerator * scale, v.denominator) for v in masses]
    # Distance lower bounds between cells i and j, and between i and -j.
    pairs = [[(max(0, abs(i-j)-1), i+j) for i in range(n)] for j in range(n)]
    worst = (-1, None, None)
    a, b = s.numerator, s.denominator
    for p in range(3*n//20, 4*n//5):
        # Rounded up k/2 / (s^2 + k^2 distance^2) and exp(-2 k t).
        kernel = [ceil_div(scale*(p+1)*b*b*n**3, 2*((a*n*n)**2 + (b*p*d)**2))
                  for d in range(2*n)]
        decay = [ceil_div(scale*n**4, n**4 + 2*p*i*n*n + 2*p*p*i*i)
                 for i in range(n)]
        plus = [w * scale for w in weights]
        minus = [w * e for w, e in zip(weights, decay)]
        for j, offsets in enumerate(pairs):
            val = sum(v*kernel[d] + w*kernel[h]
                      for (d,h), v, w in zip(offsets, plus, minus))
            worst = max(worst, (val, p, j))
    m, p, j = worst
    print("s =", s, "N =", n, "scale =", scale)
    print("boxes =", n*(4*n//5 - 3*n//20), "worst (p,j) =", (p,j))
    print("maximum numerator =", m, "denominator =", scale**3)
    print("row majorant <=", Q(ceil_div(m*10**10,scale**3),10**10))
    if m >= scale**3:
        raise SystemExit("INCONCLUSIVE")
    print("PASS. Every growing branch satisfies sigma <", s)


if __name__ == "__main__":
    certify(Q(sys.argv[1]) if len(sys.argv)>1 else Q(17,100),
            int(sys.argv[2]) if len(sys.argv)>2 else 240)
