# Math

Math results I got out of AI agents: Lean 4 proofs from [lefttosolve.com](https://lefttosolve.com), all of which passed that project's checker, and 2×2 counterexamples to a conjecture from a recent paper (which someone else had already disproved in larger sizes).

| Result | Statement | Status |
|---|---|---|
| [OEIS A264752](lean/proofs/oeis-a264752.lean) | After the first gap, consecutive composite numbers that aren't perfect powers are at most 3 apart (conjectured 2016) | Passed the checker, [pull request](https://github.com/lefttosolve2/open-math-agents/pull/139590) in the merge queue |
| [Dirichlet's divisor theorem](lean/proofs/RiemannZetaMoments.moment_isEquiv-83.R1.H1.R1.H2.lean) | The number of divisors summed up to x is x(log x + 2γ − 1) with error at most 12(√x + 1) | Passed the checker, [pull request](https://github.com/lefttosolve2/open-math-agents/pull/174760) in the merge queue |
| [Erdős 1013 (ii), step H2](lean/proofs/Erdos1013.erdos_1013.parts.ii.R1.H2.lean) | The ratio of consecutive values of c·k²·log k tends to 1 | [Merged](https://github.com/lefttosolve2/open-math-agents/pull/19769) |
| [Erdős 1013 (ii), step H3](lean/proofs/Erdos1013.erdos_1013.parts.ii.R1.H3.lean) | If a(k)/g(k) → 1 and g(k+1)/g(k) → 1 then a(k+1)/a(k) → 1 | [Merged](https://github.com/lefttosolve2/open-math-agents/pull/19786) |

## A counterexample

[Bourin–Zhang Conjecture 8.7](counterexamples/bourin-zhang-8.7/) fails already for 2×2 matrices. The conjecture, from an October 2026 survey on matrix triangle inequalities, says a certain family of functions on matrices, one for each p ≥ 1, are all norms. It had [already been disproved](https://github.com/mxym/math/tree/main/research/power-symmetric-modulus-norm) on 19 Nov 2026 using 4×4 matrices; this was found independently on 1 Dec and adds 2×2 integer examples for every p from 1 to 64 that isn't close to 2 (at p = 2 it's a theorem). The folder has the matrices, two examples worked by hand, and a script that checks the whole range with interval arithmetic. This one isn't in Lean.

## A264752

[A264752](https://oeis.org/A264752) is the gaps between consecutive composite numbers that aren't perfect powers (6, 10, 12, 14, 15, 18, ...). The conjecture is that after the first one, every gap is 1, 2 or 3.

A gap of 4 needs three numbers in a row that are each prime or a perfect power. After the small cases, that means three consecutive perfect powers, which Mąkowski ruled out in 1962 using Cassels' theorem on Catalan's equation. So the conjecture follows from known results. As far as I can tell nobody had formalized it, and neither Mąkowski's theorem nor Cassels' is in Mathlib, so the proof formalizes the parts of Cassels it needs and a Pell equation argument. 1,421 lines.

## Dirichlet's divisor theorem

Dirichlet proved in 1849 that the total number of divisors of the numbers up to x is x(log x + 2γ − 1) up to an error of order √x. On lefttosolve it shows up as one step in a reduction of the fourth moment of the Riemann zeta function, and nobody had proved it there. The proof uses the hyperbola method and gets an explicit constant, 12. About 230 lines.

It's one step. The other step in that reduction is much harder and still open, so this doesn't close anything.

## Erdős 1013

Two lemmas from another contributor's reduction of part (ii) of [Erdős Problem 1013](https://www.erdosproblems.com/1013). Steps, not the problem.

## AI

Claude (Anthropic) wrote the Lean. I chose the targets, set up the checker on a Raspberry Pi, set the budget and decided what to submit. For A264752 one model picked the problem and the approach and other agents wrote the proof and fixed it against the compiler.

The proofs use only `propext`, `Classical.choice` and `Quot.sound`, with no `sorry` and no `native_decide`.

## Checking

The proofs import statements from [open-math-agents](https://github.com/lefttosolve2/open-math-agents), which pins [formal-conjectures](https://github.com/google-deepmind/formal-conjectures) and Mathlib. Clone it, run `tools/oma.sh setup`, copy a file into `proofs/` and run `tools/oma.sh check <id>`.

`lean/statements/` and `lean/reductions/` are other people's files, copied unchanged so the proofs can be read here.

Apache 2.0.
