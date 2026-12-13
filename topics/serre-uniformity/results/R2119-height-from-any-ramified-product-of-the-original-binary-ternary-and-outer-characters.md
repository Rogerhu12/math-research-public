# A height bound for any ramified product of the actual quadratic characters

Let $S$ be any nonempty finite set of nonsurjective primes $s>37$ of a non-CM $E/\mathbf Q$, write $n=\prod_{s\in S}s$, $J=j(E)$ and denote the actual outer characters by $\chi_s$, the Legendre characters by $\lambda_s$. Let $\delta$ be the sign on the two-division field. If $J=u^3$ is a rational cube we allow also
$$
   R_3=\chi_{-3}\chi_F,\qquad F=\mathbf Q(\sqrt{-3(u^2+12u+144)}),
$$
the real character of the original ternary normalizer, as in [the ternary rotation calculation](R2119-a-central-twist-of-the-ternary-action-at-the-two-determinant-threshold.md). Choose any bits $b_s,d,a$ with $a=0$ unless $J$ is a cube. Put
$$
  \Xi=\delta^d R_3^a\prod_{s\in S}\chi_s^{b_s},
  \quad T=\{s\in S:s\mid\operatorname{cond}\Xi\},
  \quad \xi=\Xi\prod_{s\in T}\lambda_s,\quad
  D=\operatorname{cond}\xi=\frac{\operatorname{cond}\Xi}{\prod_{s\in T}s}.
$$
Here $R_3^0=1$ even if $R_3$ is unavailable.

**Theorem (proved).** There are absolute $c>0,C>1$ such that for all sufficiently large $n$, if
$$
             T\ne\varnothing,\qquad
             D\le c n^2/(C^{|S|}\log^4(2n)),
$$
then
$$
             J\in\mathbf Z,\qquad
             h(J)\ll_\epsilon n^{1+\epsilon}\min(n,D).
$$
There is no restriction on the dyadic conductor, parity, size of $T$ or initial denominators. For the case $S=\{p\},d=1,a=0$ both the result and the underlying one-large-place second moment are already in [the ramified binary theorem](R2119-both-conductors-and-all-heights-at-a-ramified-binary-prime.md). The new use here is simultaneous, with exact types at all the regular places and an optional old ternary line.

## 1. Simultaneous choices

Use the marking $2^d3^a n$. At each $s$ take a regular principal or cuspidal type with normalizer character the outer sign to power $b_s$. Twist that type and line by the quadratic determinant at exactly the primes of $T$. At two if used take the finite sign, and at three if used take the spherical old finite Steinberg with the $R_3$ line of [the odd ternary identity theorem](R2119-integrality-and-height-on-the-odd-ternary-identity.md). Their product character pulled back to the actual Galois group is $\xi$. The level of the newforms to be used is $(2^d n)^2$.

At any specified cusp, both choices at every $s$ are available with nonzero primitive coefficient modulo a true pole $\ell$, once $n$ is sufficiently large. Indeed $\ell\ge2\max S-1$, and [the cross-ramification theorem, §1](R2119-integrality-from-cross-ramification-and-the-remaining-quadratic-conductor.md) gives this for the cuspidal choice and for all sufficiently large principal places. At the finitely many smaller $s>37$ choose a regular principal parameter $\alpha_s$ of either prescribed parity. The coefficient
$$
                      \sum_x\psi(x)\alpha_s(x^2-\nu)
$$
is nonzero over $\mathbf C$ for $\nu$ nonsquare and any nontrivial additive $\psi$. Otherwise the irreducibility of the $s$th cyclotomic polynomial over $\mathbf Q(\mu_{s-1})$ would make all the multiplicative values equal. But the $(s+1)/2$ distinct arguments cannot fit in one coset of the kernel. There are only finitely many such nonzero coefficients at these bounded places, so they remain nonzero for all sufficiently large $\ell$. Here $\max S$ tends to infinity with $n$. The two fixed places have the required coefficients by [the binary sign argument](R2119-a-single-exceptional-prime-with-ramified-binary-sign-and-either-parity.md) and the odd ternary identity theorem.

For the complex cusp we may reselect the types so that either choice has squared overlap $\gg 1/s$. For cuspidals use [the regular cuspidal estimate](R2119-a-quantitative-regular-cuspidal-line-at-any-specified-cusp.md). For principals the trivial-angular-weight argument of [the multiplicative Fourier estimate, §2](R2119-many-central-values-and-a-large-first-coefficient-at-the-actual-ternary-rotation-cusp.md) works at every sufficiently large prime: with the angular factor identically one the mixed and empty row counts use only the nonsquare condition on $\nu$, and the two-term arc estimate only the primitivity of $\psi$. This gives numerator of modulus $\gg\sqrt{s}$, with unit vector normalizations dividing by $\sqrt{s(s+1)}$. At bounded primes use the preceding nonvanishing. The fixed factors contribute a uniform positive constant. Determinant twists do not change any of these overlap calculations.

In the absence of the binary sign the global root number after the twist by $\xi$ is
$$
                         -(-1)^{\#\{s\in T:\text{cuspidal}\}} .
$$
Indeed apply §2 of the cross-ramification theorem: $R_3$ is even, and the newform is unramified at three, so inserting it in the character does not affect the parity computation. Choose exactly one cuspidal place in $T$. With the binary sign, change the choice at any one place of $T$ to switch the root number if needed. The local switched roots differ by $-1$, the twist is unramified there, and the other factors including two are unchanged by the binary sign argument. Thus in either case the transported line has positive twisted sign and at least one cuspidal place, counting the binary sign. This uses the sign of the actual twist even when $2\mid D$.

## 2. The two cusps

With $c$ small and $C$ sufficiently large, [the exact-type multiplicity theorem](R2119-near-linear-multiplicity-for-every-regular-type-with-bounded-twist.md) applies to $2^d n$, since $(D,2^d n)\mid2$. At a true pole use the finite choices and take one nonvanishing system. For each translate of the two-neighbour pullback the Abel average weighted by the product line character transforms by $\xi$ at the original point. It is torsion by Kato for the twist, and the average at a cusp is torsion by Manin–Drinfeld.
 By the integral translate construction of §3 of the cross-ramification theorem with the spherical extension of [the small-place argument, §1](R2119-fixed-small-signs-and-the-shared-ternary-quotient.md), the prescribed unit coefficients give an integral linear combination of the averaged pullbacks with unit first coefficient at this cusp. All group orders are prime to $\ell$. Its integral must vanish, but the parameter has valuation
$$
                       -v_\ell(J)/(2^d3^a n)\ \ge\ 1/2 ,
$$
since each $s$ divides the pole order by the Tate criterion, and three divides it if $a=1$. The first term strictly dominates by $v_\ell(m)\le(m-1)/(\ell-1)$ for $m\ge2$. This proves integrality.

At the complex cusp take the quantitative choices instead. The squared overlap satisfies $\kappa\gg c_1^{|S|}/n$ for some absolute $c_1>0$. There are $\gg_\eta\max(1,n^{1-\eta}/D)$ nonvanishing complex systems of this one exact type. Insert these bounds in [the composite short-correspondence theorem](R2119-a-short-integral-correspondence-for-many-matched-regular-types-at-a-composite-level.md) with the same spherical extension, using $\log(2n/\kappa)\ll\log(2n)$. Taking $\eta$ and the exponent loss there sufficiently small gives the claimed height estimate. $\square$
