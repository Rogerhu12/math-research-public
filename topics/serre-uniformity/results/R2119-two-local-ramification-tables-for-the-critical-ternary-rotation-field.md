# The two local ramification tables for a polynomial ternary rotation discriminant at the critical exponent

Consider the critical sequence of [the determinant threshold theorem](R2119-the-unique-degenerating-sign-at-the-two-determinant-threshold.md), so $B\to\infty$ and $W\ge B^{1/4-o(1)}$. Assume $J$ is a rational cube and its actual ternary rotation field $F$ has absolute discriminant $D_F\le B^A$ for some fixed $A$. Use the notation of [the odd-identity rigidity theorem](R2119-level-rigidity-for-the-odd-ternary-identity-and-mixed-parity-exclusion.md), taking $r$ to be the coefficient in the forced identity
$$
             f=\lambda\delta_r,\qquad
             \lambda=\chi_r\chi_s,\quad f=\chi_F,
             \quad \delta_t=(\cdot/t).
$$
Thus both coefficients are three modulo four, and $B=\operatorname{lcm}(rs,\operatorname{cond}\lambda)=\operatorname{lcm}(rs,D_F)$. In fact the identity follows from [the central ternary twist theorem](R2119-a-central-twist-of-the-ternary-action-at-the-two-determinant-threshold.md) and mixed parity has been excluded. Pass to a subsequence on which all logarithmic exponents converge.

**Theorem (proved).** Put $x=\lim\log_B r$, $y=\lim\log_B s$. Then $x,y\ge1/4$, and one of the following holds. In each entry $-$ denotes an unramified inert prime.

| $\lim\log_B D_F$ | $r$ in $F$ | $s$ in $F$ | $r$ in $K_s$ | $s$ in $K_r$ | $\delta_s(r)$ | exponent relation |
|---|---|---|---|---|---|---|
| $0$ | $-$ | $-$ | ramified | $-$ | $+1$ | $x+y=1$ |
| $1$ | ramified | ramified | $-$ | ramified | $-1$ | $x=y\le1/2$ |

In the second row $r,s\equiv7\bmod12$. In both rows the maximal depths at $r,s$ are one eventually and all other attained levels above 37 together have product $B^{o(1)}$. Any other exceptional prime above 37 is $2$ modulo three and is not $1$ modulo eight.

**Proof.** Write $P$ for the maximal product. By the odd-identity rigidity theorem, $J$ is integral and $P/(rs)=B^{o(1)}$. Choose a lift negative on $\chi_r$ and positive on $\chi_s$, and another with the opposite signs. The minimum $W$ is at most each of $P/s,P/r$. This gives the lower bounds for $x,y$ and hence the assertion on depths. By [R1838 (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) we have $1+h(J)\ge B^{x+y-o(1)}$. A third prime $t$ has size $B^{o(1)}$, so the near-quadratic integral height bounds at primes one modulo three or one modulo eight in [R2069](R2069-determinant-cubic-and-quartic-units-near-quadratic-integral-height-and-depth-exclusions.md) exclude both congruences for $t$.

The unique degenerating character equals $f$ by the central ternary twist theorem. By [the rare-class sieve](R2119-a-rare-class-sieve-with-three-pairs-of-complementary-conductors.md) its conductor exponent is either zero or one. If zero, $r,s$ are both absent from $D_F$ and the least common multiple gives $x+y=1$. If one, both must occur, since missing either would raise the exponent of the least common multiple above one. Both then split in $\mathbf Q(\sqrt{-3})$ by the ternary discriminant calculation, hence are seven modulo twelve. Apply R2069 at each of them and compare to the preceding height lower bound, giving $x+y\le\min(2x,2y)$ and so $x=y\le1/2$.

Since each $\chi_t$ is unramified at its own coefficient with $\chi_t(t)=-1$, the identity gives all the ramification entries in the table. Whenever $K_b$ ramifies at the other coefficient $a$, one has $\delta_b(a)=1$: choose a Frobenius lift positive on $\chi_b$ and use trace zero at the good supersingular model as in [the two-determinant theorem, §1](R2119-two-determinant-tests-remove-the-common-ramification-of-two-actual-signs.md). More generally $\delta_b(a)=-1$ forces $K_b$ unramified and inert at $a$ by the same argument excluding **any** positive lift. Reciprocity gives opposite symbols. These rules give the displayed symbols and both cross-field inert entries.

In the first row $\lambda(s)=1$, so $f(s)=\delta_r(s)=-1$. At $r$ we have quartic inertia since $K_s$ ramifies, by the positive odd contact in the central ternary twist theorem. In the ternary normalizer the inertia element of order four is in the nonsplit Cartan since $F$ is unramified there. A Frobenius lift conjugates it to its inverse by tame inertia and $r\equiv3\bmod4$. Hence that lift lies outside the Cartan, proving $f(r)=-1$. $\square$
