# Integer radical estimate used for Serre uniformity

The local file [SerreIntegerBound.lean](SerreIntegerBound.lean) states the bound at exponent $1+1/10$ using the product of the distinct prime factors of $abc$. All the non-Mathlib mathematical proof sources for this input are under [OAI](OAI/). Start at [the main proof](OAI/NumberTheory/ABC/Main.lean), theorem `OAI.NumberTheory.ABC.abc.variants.lt_constant_mul`. It uses [the rational reduction](OAI/NumberTheory/ABC/Rational/Reduction.lean) and [the finite obstruction](OAI/NumberTheory/ABC/FiniteObstruction.lean). The [definition of radical](OAI/NumberTheory/ABC/Basic.lean) is the product on `Nat.primeFactors`. Only positive natural arguments are used.

For the explicit bound the second specialization uses [the effective proof](OAI/NumberTheory/ABC/Effective/Main.lean), theorem `OAI.NumberTheory.ABC.Effective.log_radical_bound`, at $1/8$. See [the definitions of the thresholds](OAI/NumberTheory/ABC/Effective/Statement.lean). The classical import closure has 507 source modules and the effective one 569. They share 491 modules.

## Provenance

The 585 Lean modules under `OAI/` are unmodified proof source code from OpenAI, [*The abc conjecture*, December 11, 2026 edition, classical formalization](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC). They retain the authors' notices and [Apache License 2.0](LICENSE). The accompanying specialization, Lake file and selection script in this directory are local. The selection script records how to recover the same source set from the cited revision. No compiled objects or challenge stubs are included.

## Replaying from this directory

Use the toolchain in `lean-toolchain` and the pinned Mathlib revision in `lakefile.lean`. On a sufficiently provisioned machine, the commands for a clean replay are

```sh
lake update
lake exe cache get
lake build SerreIntegerBound
lake env lean SerreIntegerBound.lean
```

The axiom report should list only propositional extensionality, classical choice and quotient soundness. The comparison target for each of the two solutions was also independently [checked at MIT](https://math.mit.edu/~drew/abc/#ClassicalABC). In particular the mathematical dependency here consists of the actual solution sources in this directory. The statement-only challenge files and the separate four-term problem play no part in this proof.
