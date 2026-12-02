# Bourin–Zhang Conjecture 8.7 fails already for 2×2 matrices

**Not the first disproof.** [mxym/math](https://github.com/mxym/math/tree/main/research/power-symmetric-modulus-norm) (19 Nov 2026) already shows the conjecture fails for every p ≠ 2, using the operator norm on 4×4 matrices, and so in every size n ≥ 4. It says it does not settle smaller sizes. What is here was found independently on 1 Dec 2026 without knowing about that, and adds explicit 2×2 examples.

J.-C. Bourin and T. Zhang, *Matrix Triangle Inequalities: Past, Present, and Future*, [arXiv:2610.30538v1](https://arxiv.org/abs/2610.30538) (21 Oct 2026), Conjecture 8.7:

> Let p ≥ 1, and let |X|_{p,sym} := ((|X|^p + |X*|^p)/2)^{1/p}. Then, for every symmetric norm ‖·‖ on M_n, the functional X ↦ ‖ |X|_{p,sym} ‖ is a weakly unitarily invariant norm on M_n.

Here |X| = (X*X)^{1/2} and |X*| = (XX*)^{1/2}. Write N(X) = ‖ |X|_{p,sym} ‖. A norm has to satisfy N(A+B) ≤ N(A) + N(B), and that fails for 2×2 integer matrices.

## The example at p = 4

Trace norm, with

    A = [[1, 1], [1, 1]]      B = [[1, 1], [0, 1]]      A + B = [[2, 2], [1, 2]]

For p = 4, |X|^4 = (XᵀX)², so N(X) is the sum of the fourth roots of the eigenvalues of ((XᵀX)² + (XXᵀ)²)/2.

- A: that matrix is [[8, 8], [8, 8]], eigenvalues 16 and 0, so N(A) = 2.
- B: [[7/2, 3], [3, 7/2]], eigenvalues 13/2 and 1/2, so N(B) = (13/2)^{1/4} + (1/2)^{1/4} ≈ 2.4376.
- A + B: [[161/2, 78], [78, 161/2]], eigenvalues 317/2 and 5/2, so N(A+B) = (317/2)^{1/4} + (5/2)^{1/4} ≈ 4.8056.

4.8056 > 2 + 2.4376 = 4.4376.

## The example at p = 1

Operator norm, with

    A = [[-2, -2], [2, 2]]    B = [[-2, -1], [1, -2]]   A + B = [[-4, -3], [3, 0]]

|A| = [[2, 2], [2, 2]] and |A*| = [[2, -2], [-2, 2]], so their average is 2I and N(A) = 2. B is √5 times a rotation, so N(B) = √5. For X = A + B, |X| = [[34, 12], [12, 18]]/(2√13) and |X*| = [[34, -12], [-12, 18]]/(2√13), so the average is diag(17, 9)/√13 and N(A+B) = 17/√13 ≈ 4.715, against 2 + √5 ≈ 4.236.

## Every other p

`data.json` has four pairs of 2×2 integer matrices. Between them the triangle inequality fails for every p in [1, 1.998] and every p in [2.01, 64]. `verify.py` checks this with interval arithmetic: it splits each range into small pieces and shows the gap N(A+B) − N(A) − N(B) is positive on every piece. It also does p = 1 and p = 4 in exact arithmetic.

    pip install python-flint sympy
    python verify.py

It takes under a minute and ends with `ALL CLAIMS VERIFIED`. `reproduce.py` recomputes three values stated in the paper, to check the definitions here match theirs.

Numerically the inequality fails for every p ≥ 1 except p = 2, where it is a theorem (the paper's quadratic case). The gap shrinks to zero as p approaches 2, which is why the proved ranges stop just short of it.

## What's new and what isn't

The p = 1 case is already known. Bourin and Lee ([arXiv:2602.19607](https://arxiv.org/abs/2602.19607)) open their abstract with it: Zhang found a 2×2 example where the triangle inequality fails for the operator norm. So the "p ≥ 1" in the conjecture may be a slip, and from the paragraph before it the authors may have had p ≥ 2 in mind. That reading fails too: the p = 4 example above is in that range, and so is everything from 2.01 to 64.

For p > 1 the earlier disproof linked at the top got there first, in size 4 and up. The 2×2 examples for p > 1 are the part I haven't seen elsewhere.

The examples were found by a Claude agent running a search over small integer matrices on my laptop. The two worked out above are small enough to check by hand.
