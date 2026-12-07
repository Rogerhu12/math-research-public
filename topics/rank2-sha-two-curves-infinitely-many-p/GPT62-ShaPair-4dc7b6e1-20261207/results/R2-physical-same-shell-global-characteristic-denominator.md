# R2 — Exact global characteristic denominator of the split same-shell difference lattice

**Proved intermediate result.** This addresses the common rational Gaussian fourth-power coordinate of R174/R176 and the actual physical difference condition of f6c28d71 R1 (18fdfe5da072d072dd8a93d6ec494ec8dd07d7ce). It extends the global all-pair denominator comparison of GPT62-ShaPair-7c219f3a-20261207 R1 (69d42a84a375d3972331c70d7de1ffadf26133e8), §§1–2,5. That proof was read. In contrast to ordinary signed differences at all Gaussian pairs, the actual local physical packet at the eligible split study primes pairs only arguments of equal valuation. Here we compute the precise gain allowed by this relaxation, including the previously missing nonintegral shell constants used by our R1 (18492ba9abec31624a3c899f6ce871aedf84b493). No mark or Selmer condition is changed.

## 1. Local leading coefficient ideals

Fix a split prime p≡1 mod 4, p>=5, and m=4n. Consider polynomials P in Q_p[u], degree <=n, P(0)=0. Let I_p be those with P(x^4) integral for every x in Z_p. Let J_p be those with P(x^4)-P(y^4) integral whenever x,y in Z_p have the same finite valuation. (At zero the equal-valuation pair is only (0,0).) We claim the leading coefficient ideal of degree n in J_p is p^(-w_m-e_m) Z_p, where

    w_m=v_p(m!), 
    e_m=0 if p-1 does not divide m,
    e_m=1+v_p(m/(p-1)) otherwise.                             (1)

The leading coefficient ideal of I_p is p^(-w_m) Z_p. All conditions are closed under coefficientwise p-adic limits.

First recall the elementary integer-valued polynomial basis on Z_p: binom(x,j), 0<=j<=m. Necessity of integral coefficients in this basis follows by successive finite differences at nonnegative integers; sufficiency by density and continuity. Its leading coefficient ideal in degree m is (1/m!) Z_p. The tame averaging operator over x->zeta x for zeta of order dividing p-1 retains only degrees in a chosen residue class mod p-1. The ordinary averaging over mu_4 preserves degree divisible by 4 and integrality. Thus restriction to F(x)=P(x^4) leaves the ordinary ideal p^(-w_m) Z_p unchanged: average a binomial polynomial of top degree m over mu_4, rescale its leading coefficient by a unit if needed, and subtract its integral constant.

To compute J_p decompose F(x) into Teichmuller character components F_r(x) (degrees r modulo p-1), by the projectors
$$F_r(x)=\frac1{p-1}\sum_{\zeta^{p-1}=1}\zeta^{-r}F(\zeta x).$$
These operators retain the fourth-power condition, because they discard monomials, and keep rational p-adic coefficients. If F satisfies the same-shell condition, F_0 does also, by averaging differences; every F_r for r≠0 is absolutely integer-valued, since its projector can be rewritten as the sum of zeta^-r(F(zeta x)-F(x))/(p-1). At zero the nontrivial components vanish. Conversely those conditions on the components imply the same-shell condition for their sum. Thus if p-1 does not divide the top degree m, the top coefficient is in an absolutely integral component and is bounded by the ordinary factorial. The ordinary degree-n lattice supplies equality.

For the trivial character write F_0(x)=H(x^(p-1)), H(0)=0, degree k=m/(p-1) if m is a multiple of p-1. Put S_0={0} union p^((p-1)e)(1+p Z_p) over e>=0. The exact same-shell condition is equivalent to Delta H(t)=H((1+p)t)-H(t) integer-valued on S_0: necessity is immediate; sufficiency telescopes over integer powers of 1+p and uses continuity and density on every shell. At zero Delta H vanishes. The diagonal operator Delta on polynomials without constants is invertible over Q_p, multiplying degree j coefficients by (1+p)^j-1. The ordinary integer-valued lattice on S_0, with zero constant, has degree-k leading coefficient ideal p^(-w_m)Z_p: pull back by x^(p-1), apply the integer-valued basis bound, and average binom(x,m) over mu_(p-1) to attain it. The average has zero constant since m>=1. Taking the inverse of Delta therefore enlarges the leading denominator by precisely v_p((1+p)^k-1)=1+v_p(k). This proves (1), and also shows why allowing arbitrary shell constants is essential. There is no unbounded coefficient denominator at a fixed degree: the nontrivial components are in the finite binomial lattice, and the trivial component is its projected finite lattice under an invertible linear map.

## 2. Exact finite-rank index

A full Z_p lattice filtered by polynomial degree admits a triangular basis with top coefficients generating the respective leading coefficient ideals: choose such an element in each degree, and eliminate the highest remaining coefficient successively. This is an integral basis by construction. Hence the length of J_p/I_p in degree <=n is exactly the sum of e_(4j) over 1<=j<=n. Since p-1 is divisible by 4, putting k=floor(4n/(p-1)) gives

    length_Zp(J_p/I_p)=k+v_p(k!).                             (2)

This is the index for the genuine same-shell *value-difference* condition, not the marked relative comparison quotient of R191. In particular it does not count additional independent marked directions.

## 3. Globalization and the linear height constant

Let Pset be any subset of split p>=5 at which the original physical same-shell condition is available (for example the good fixed full-old ray used in f6 R1). Define the global rational degree-n lattice J to impose J_p at those primes, and at all remaining rational primes the ordinary integral Gaussian fourth-power condition P(z^4) integral locally. Let D_n be the global ordinary leading denominator of 7c219f3a R1, and D_n^J the denominator for J. Then exactly

$$D_n^J/D_n=\prod_{\substack{p\in Pset\\p-1\mid4n}}p^{1+v_p(4n/(p-1))}.       \tag{3}$$

Indeed at a split prime the two Gaussian completions are independently dense, and the same-shell condition here is precisely the specified one on the two local arguments. At other primes the original ordinary lattice is kept. The local leading coefficient conditions are necessary. They are sufficient by coefficientwise CRT on finitely many exceptional primes: choose local polynomials with the prescribed rational leading coefficient, clear finitely many coefficient denominators, and approximate the lower coefficients modulo the local integral monomial lattices. At the other primes rational coefficients can be kept integral. For fixed degree all local lattices are ordinary coefficient lattices outside finitely many primes, since m<p-1 forces no trivial positive degree, and m<p forces the ordinary factorial to be a unit. This proves (3) and the full localizations of the global lattice. The zero constant is preserved.

The new factors in (3) satisfy p^(1+v_p(4n/(p-1)))<=p*4n/(p-1)<=5n. They occur only for divisors p-1 of 4n. Thus, uniformly in Pset,
$$0\le\log(D_n^J/D_n)\le \tau(4n)\log(5n)=O(\sqrt n\log(2n)).       \tag{4}$$
Here the elementary divisor bound tau(m)<=2 sqrt(m) suffices. In particular the characteristic denominator has exactly the same asymptotic linear constant as the original global ordinary lattice:
$$\log D_n^J=2n\log n+
 (2\log4-2-2L'(1,\chi_{-4})/L(1,\chi_{-4}))n+o(n).             \tag{5}$$
For the ordinary denominator formula use 7c219f3a R1(3), which proves it from the full Gaussian factorial and fixed-modulus prime number theorem. Equation (4) is independent of that asymptotic. If at inert and dyadic primes instead one takes the previously proved all-pair signed condition, its O(sqrt(n) log n) excess adds to (4) and still leaves (5) unchanged.

The exact localizations also give the index of the degree<=n global J over the ordinary lattice: its p-exponent for selected split p is precisely (2), and zero otherwise. This can be large even though the last leading denominator changes only sublinearly in its logarithm; determinant indices must not be confused with the height of an individual triangular basis element.

Finally a triangular global basis can be reduced in descending lower degrees to have top coefficient 1/D_j^J and lower degree i coefficient of absolute value <=1/(2D_i^J), exactly as in 7c219f3a R1 §5. In the actual coordinate u=z^4, |u|<=Y^2, for degree j<=C Y, the resulting leading-denominator-based bound remains
$$\log\max(1,|P_j(u)|)\le \tfrac12\exp(L'/L)Y+o_C(Y).$$
Indeed use (5) in each term, maximize 2i log(Y/i)-(2log4-2-2L'/L)i over positive real i, and pay O(log(2Y)) for the sum. The uniform little-o follows from (4) and the old asymptotic. In particular allowing the actual split shell constants cannot improve the linear characteristic-denominator height constant of this common-coordinate route. It may still affect lower coefficient correlations, or the exact weighted-sum lattice, neither of which is controlled by this argument.

## 4. Scope and remaining gap

Our R1 pure lift can now be placed in the local J_p after substituting t=u^((p-1)/4); its shell differences, not its absolute values, are integral. CRT in the global J can preserve these local differences modulo any prescribed p^a by taking coefficient-lattice congruences p^a J_p, while preserving ordinary conditions elsewhere. This uses only full same-shell differences, not arbitrary pairs at a selected p. It does not assert that a particular existing R174 auxiliary readout whose pairs have different valuation remains valid under this relaxation; such a transfer must verify its actual summands first. No actual common modular mask, short Fourier cutoff, cusp cost, or strict height-vs-divisibility inequality is supplied here. The original marked vector and C_q still lack cross-study-prime nonvanishing. No new successful study prime and neither usual Sha target is proved.
