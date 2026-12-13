# The integer radical inputs, with the complete proof source

**Proved (formal proofs included).** For positive integers $a+b=c$, $\gcd(a,b)=1$, put $R=\prod_{q\mid abc}q$ over distinct primes. We use the following two conclusions separately.

1. There is an absolute $K>0$ such that $c<K R^{11/10}$.
2. Put $s=2^{512000}$, $k=2^{s^{50}}$, and $T_0=2^{k^3}$. For $\log c\ge T_0$ one has $\log R>(7/8)\log c$.

**Proof.** The full Lean proof is included in [this directory](../proofs/integer-abc/README.md). Its [two instantiations](../proofs/integer-abc/SerreIntegerBound.lean) have only the stated natural-number hypotheses. For (1), the equality of the three pairwise gcds follows by subtracting one summand. Thus the set of the three numbers satisfies the pairwise hypothesis even if two numbers coincide. Increase the real constant to at least one if necessary. In [the classical proof](../proofs/integer-abc/OAI/NumberTheory/ABC/Main.lean) use the theorem `abc.variants.lt_constant_mul` at $1/10$, using the namespace `OAI.NumberTheory.ABC`. The [radical](../proofs/integer-abc/OAI/NumberTheory/ABC/Basic.lean) uses the product over the finite set of prime factors.

For (2), apply [the effective proof](../proofs/integer-abc/OAI/NumberTheory/ABC/Effective/Main.lean), theorem `Effective.log_radical_bound`, at $\eta=1/8$. In [the threshold definitions](../proofs/integer-abc/OAI/NumberTheory/ABC/Effective/Statement.lean), $\lceil64000/\eta\rceil=512000$ gives exactly $s,k,T_0$ in that order. In particular
$$
      T_0=2^{\left(2^{(2^{512000})^{50}}\right)^3}
         =2^{\,2^{\,3\cdot 2^{25\,600\,000}}}.
$$
This proves both claims. $\square$

The proofs of the arithmetic inputs are due to OpenAI, [*The abc conjecture*, classical and effective formalizations, December 11, 2026 edition](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC). The dependencies of both solution modules down to standard Lean and Mathlib are present here as source. The [independent comparison of the solution modules with the stated theorems](https://math.mit.edu/~drew/abc/) concerns these two entries, ClassicalABC and EffectiveABC. The comparison for the separate four-term problem is irrelevant. No conclusion about the elliptic estimates follows from these kernel checks alone.
