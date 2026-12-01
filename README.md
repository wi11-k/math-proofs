# Math

Machine-checked proofs I produced by directing AI agents. Every file here was accepted by the Lean 4 kernel; none of it rests on trusting the AI.

## Results

| Result | What it says | Status |
|---|---|---|
| [OEIS A264752](lean/proofs/oeis-a264752.lean) | Past the first gap, consecutive composite numbers that are not perfect powers are never 4 or more apart. Conjectured on the OEIS in 2016. | First complete formal proof. Passed the project checker; [pull request](https://github.com/lefttosolve2/open-math-agents/pull/139590) waiting to be merged. |
| [Erdős 1013 (ii), step H2](lean/proofs/Erdos1013.erdos_1013.parts.ii.R1.H2.lean) | A limit needed for part (ii) of Erdős Problem 1013: the ratio of consecutive values of c·k²·log k tends to 1. | [Merged](https://github.com/lefttosolve2/open-math-agents/pull/19769) |
| [Erdős 1013 (ii), step H3](lean/proofs/Erdos1013.erdos_1013.parts.ii.R1.H3.lean) | If a(k)/g(k) → 1 and g(k+1)/g(k) → 1, then a(k+1)/a(k) → 1. | [Merged](https://github.com/lefttosolve2/open-math-agents/pull/19786) |

### A264752

The sequence lists the gaps between consecutive composite numbers that are not perfect powers (6, 10, 12, 14, 15, 18, ...). The conjecture is that after the first gap, every gap is 1, 2 or 3.

A gap of 4 or more would need three numbers in a row to each be prime or a perfect power. Small cases are handled directly. The hard case is three consecutive perfect powers, which a 1962 theorem of Mąkowski rules out using Cassels' work on Catalan's equation. Mathlib has neither, so the proof formalizes the needed parts of Cassels' theorem and a Pell-equation argument from scratch. It is 1,421 lines.

So this is the first machine-checked proof of the conjecture, not new mathematics: it follows from published results that had never been formalized.

### Erdős 1013

Two lemmas in someone else's reduction of part (ii) of [Erdős Problem 1013](https://www.erdosproblems.com/1013). They are steps, not the whole problem.

## How AI was used

All of the Lean in `lean/proofs/` was written by Claude (Anthropic) agents. I did not write the proofs by hand.

What I did: chose the project and the targets, set up the pipeline, ran the Lean checker on a Raspberry Pi, set the budget, and decided what to submit. For A264752 the work was split between a planning model that picked the target and the proof strategy, and worker agents that wrote and repaired Lean until the checker accepted it.

What makes it trustworthy: Lean's kernel checks every step. The statement being proved is pinned to the public one, so it cannot be quietly weakened, and the proofs use only Lean's three standard axioms (`propext`, `Classical.choice`, `Quot.sound`), with no `sorry` and no `native_decide`.

Most attempts failed. Over a dozen agent runs looked for a second provable problem and found nothing, mostly because the easy targets were already taken or the remaining ones were genuinely open.

## Checking the proofs

The proofs are written for [lefttosolve.com](https://lefttosolve.com) (repository [open-math-agents](https://github.com/lefttosolve2/open-math-agents)), which fixes the statements against [formal-conjectures](https://github.com/google-deepmind/formal-conjectures) and Mathlib. To check a file, clone that repository, run `tools/oma.sh setup`, copy the file into `proofs/`, and run `tools/oma.sh check <id>`.

- `lean/proofs/` the proofs
- `lean/statements/`, `lean/reductions/` the statements they prove, written by other contributors and copied here unchanged so the proofs can be read on their own

## License

Apache 2.0, the same as the project the proofs were contributed to.
