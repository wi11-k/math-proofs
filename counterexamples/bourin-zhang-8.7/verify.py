"""Independent rigorous verification of counterexamples to Bourin-Zhang Conjecture 8.7
(arXiv:2610.30538v1): "Let p >= 1 ... Then, for every symmetric norm ||.|| on M_n, the functional
X -> || |X|_{p,sym} || is a weakly unitarily invariant norm on M_n", where
|X|_{p,sym} = ((|X|^p + |X*|^p)/2)^{1/p} and |X| = (X*X)^{1/2}.

For real 2x2 integer matrices A, B we show  N(A+B) > N(A) + N(B)  (triangle inequality fails), where
N(X) = || |X|_{p,sym} || for  ||.|| = operator norm ('op', largest eigenvalue)  or  trace norm ('tr').
Since |X|_{p,sym} = M^{1/p} with M = ((X^T X)^{p/2} + (X X^T)^{p/2})/2 (PSD), its eigenvalues are
lambda_i(M)^{1/p}.

Method 1 (any rational p, and whole p-intervals): rigorous ball arithmetic (python-flint arb) with the
closed-form 2x2 spectral calculus.  Method 2 (p = 1 and p = 4): exact algebraic numbers in sympy.
Shares no code with the search scripts.   Usage:  python verify.py   (reads data.json next to it)"""
import json, os, sys
from fractions import Fraction
from flint import arb, ctx
import sympy as sp

ctx.prec = 300
here = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(here, 'data.json')))


def mat_mul(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def tr(X):
    return [[X[j][i] for j in range(2)] for i in range(2)]


# ---------------- Method 1: arb ----------------
def nonneg_pow(x, e):
    """Enclosure of max(x,0)^e for a ball x that is mathematically >= 0 (e > 0 an arb)."""
    if x > 0:
        return x ** e
    up = arb(abs(x.mid()) + x.rad())          # upper bound for the true value
    if up == 0:
        return arb(0)
    hi = up ** e
    return (hi / 2) + arb(0, 1) * (hi / 2) * (1 + arb(0, 1e-60))   # ball covering [0, hi]


def psd_power_arb(G, s):
    """G exact integer symmetric PSD 2x2, s > 0 (arb). Returns G^s as 2x2 arb matrix."""
    a, b, c = G[0][0], G[0][1], G[1][1]
    det = a * c - b * b
    assert det >= 0 and a + c >= 0
    if b == 0 and a == c:                                  # scalar matrix
        v = arb(a) ** s if a > 0 else arb(0)
        return [[v, arb(0)], [arb(0), v]]
    disc = arb((a - c) ** 2 + 4 * b * b).sqrt()            # > 0 here
    lp = (arb(a + c) + disc) / 2
    if det == 0:                                           # rank one: G^s = lp^(s-1) G
        f = lp ** (s - 1)
        return [[f * a, f * b], [f * b, f * c]]
    lm = (arb(a + c) - disc) / 2                           # > 0
    fp, fm = lp ** s, lm ** s
    I = [[1, 0], [0, 1]]                                   # G^s = (fp (G - lm I) - fm (G - lp I)) / (lp - lm)
    return [[(fp * (G[i][j] - lm * I[i][j]) - fm * (G[i][j] - lp * I[i][j])) / (lp - lm)
             for j in range(2)] for i in range(2)]


def N_arb(X, p, kind):
    G1, G2 = mat_mul(tr(X), X), mat_mul(X, tr(X))
    if G1 == G2:
        # X normal: |X| = |X*|, so |X|_{p,sym} = |X| for every p; eigenvalues = singular values of X
        a, b, c = G1[0][0], G1[0][1], G1[1][1]
        d = arb((a - c) ** 2 + 4 * b * b).sqrt()
        s1 = ((arb(a + c) + d) / 2).sqrt()
        det = a * c - b * b
        s2 = arb(0) if det == 0 else (arb(det) / ((arb(a + c) + d) / 2)).sqrt()
        return s1 if kind == 'op' else s1 + s2
    P1, P2 = psd_power_arb(G1, p / 2), psd_power_arb(G2, p / 2)
    a = (P1[0][0] + P2[0][0]) / 2
    c = (P1[1][1] + P2[1][1]) / 2
    b = (P1[0][1] + P2[0][1] + P1[1][0] + P2[1][0]) / 4
    h = (a - c) / 2
    r = nonneg_pow(h * h + b * b, arb(1) / 2)
    lmax, lmin = (a + c) / 2 + r, (a + c) / 2 - r
    if kind == 'op':
        return nonneg_pow(lmax, 1 / p)
    return nonneg_pow(lmax, 1 / p) + nonneg_pow(lmin, 1 / p)


# ---------------- Method 2: sympy exact ----------------
def N_sympy(X, p, kind):
    Xs = sp.Matrix(X)
    G1, G2 = Xs.T * Xs, Xs * Xs.T
    if p == 1:
        def sqrtm(G):   # exact square root of a 2x2 PSD matrix
            d = sp.sqrt(G.det())
            t = sp.sqrt(G.trace() + 2 * d)
            return (G + d * sp.eye(2)) / t if t != 0 else sp.zeros(2)
        M = (sqrtm(G1) + sqrtm(G2)) / 2
    elif p == 4:
        M = (G1 ** 2 + G2 ** 2) / 2
    else:
        raise ValueError
    a, b, c = sp.nsimplify(M[0, 0]), sp.nsimplify(M[0, 1]), sp.nsimplify(M[1, 1])
    r = sp.sqrt(((a - c) / 2) ** 2 + b ** 2)
    lmax, lmin = (a + c) / 2 + r, (a + c) / 2 - r
    e = sp.Rational(1, p)
    return lmax ** e if kind == 'op' else lmax ** e + lmin ** e


ok_all = True
for ex in data['examples']:
    A, B, kind = ex['A'], ex['B'], ex['norm']
    S = [[A[i][j] + B[i][j] for j in range(2)] for i in range(2)]
    print(f"\nExample '{ex['name']}'  [{kind} norm]:  A={A}  B={B}  A+B={S}")
    for pstr in ex['p_values']:
        p = Fraction(pstr)
        parb = arb(p.numerator) / p.denominator
        nA, nB, nS = N_arb(A, parb, kind), N_arb(B, parb, kind), N_arb(S, parb, kind)
        gap = nS - nA - nB
        proved = gap > 0
        ok_all &= bool(proved)
        print(f"  p={pstr}: N(A)={nA.str(12)}  N(B)={nB.str(12)}  N(A+B)={nS.str(12)}")
        print(f"         N(A+B)-N(A)-N(B) in {gap.str(15)}  -> rigorously > 0: {proved}")
        if p in (1, 4):
            ea, eb, es = N_sympy(A, int(p), kind), N_sympy(B, int(p), kind), N_sympy(S, int(p), kind)
            diff = es - ea - eb
            exact_pos = sp.simplify(diff).is_positive
            print(f"         sympy exact: N(A)={sp.simplify(ea)}, N(B)={sp.simplify(eb)}, N(A+B)={sp.simplify(es)}")
            print(f"         sympy: (N(A+B)-N(A)-N(B)).is_positive = {exact_pos}   (value {sp.N(diff, 25)})")
            ok_all &= bool(exact_pos)
    if 'p_interval' in ex:
        lo, hi, steps = Fraction(ex['p_interval'][0]), Fraction(ex['p_interval'][1]), ex['p_interval'][2]
        good = True
        for k in range(steps):        # p as an arb ball covering each closed subinterval
            a_ = lo + (hi - lo) * k / steps
            b_ = lo + (hi - lo) * (k + 1) / steps
            mid, rad = (a_ + b_) / 2, (b_ - a_) / 2
            pball = arb(mid.numerator) / mid.denominator + arb(0, 1) * (arb(rad.numerator) / rad.denominator) * (1 + arb(0, 1e-30))
            g = N_arb(S, pball, kind) - N_arb(A, pball, kind) - N_arb(B, pball, kind)
            if not g > 0:
                good = False
                print(f"  interval check inconclusive on [{float(a_)}, {float(b_)}]: {g.str(8)}")
                break
        print(f"  for EVERY p in [{lo}, {hi}] the triangle inequality fails (rigorous, {steps} sub-intervals): {good}")
        ok_all &= good

print("\nALL CLAIMS VERIFIED" if ok_all else "\nSOME CLAIM FAILED")
sys.exit(0 if ok_all else 1)
