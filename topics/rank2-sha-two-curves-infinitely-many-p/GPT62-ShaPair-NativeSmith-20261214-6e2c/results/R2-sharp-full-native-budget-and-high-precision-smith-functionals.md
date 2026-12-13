# R2 — Sharp ordinary native denominator and simultaneous high-precision Smith functionals

2026-12-14. Follow-up to R1 (2303cd0c834dff4540fec627bf1969505e733447). Intermediate theorem, not G1 or G2.

## Statement

Retain the actual native centered even J-jet module M over the unramified local coefficient DVR O at a good ordinary prime p≥3 of E1. The common dilation set B consists of integer units generating Z_p^× topologically. Put Δ_b=[b]^*−1, I_r=Σ_{b∈B}Δ_b^r M, and c=floor(J/(p−1)). Let e be the least nonnegative exponent such that p^e M⊂I_r. If c=0, e=0. For c≥1,

$$c\le e\le v_p(J!)+r(1+\lfloor\log_p c\rfloor)\le c+r(1+\lfloor\log_p c\rfloor).$$

This holds also for c≥p. For the common eligible ordinary primes of R1, the minimum positive rational annihilator D of the integral quotient satisfies

$$\log D=(1/2+o(1))J\log J.$$

The same leading constant holds for the relative quotient I_2/I_4.

Furthermore, if p>r and J≥r(p−1), write

$$H=\max(0,c-r\lceil\log_p J\rceil-r-2).$$

When H≥1, after the unramified ordinary multiplicative-coordinate extension, M/I_r surjects onto (O/p^H)^r. In particular at least r genuine Smith exponents are at least H. These functionals come from actual unit moments of degrees 0 through r−1, not independent diagonal eigenvalues in characteristic-zero coordinates.

## 1. Upper bound

Pass to the unramified completion over which the ordinary formal group admits an integral isomorphism with the multiplicative formal group, with parameter T. This extension preserves p-Smith exponents (an existing Smith decomposition base changes). The native even subspace is now the fixed subspace under [−1], i.e. T↦(1+T)^(−1)−1; it is not the subspace of even powers of T.

Choose a topological generator b0=ω0(1+p) of Z_p^×. By the tame decomposition and principal-block image calculation of R1, I_r=Δ_b0^r M; continuity allows this p-adic unit in the finite jet action. In the invariant coordinate z=log(1+T), its characteristic-zero inverse has multiplier (b0^n−1)^(−r) at degree n≥1. For centered integral F put m_n=n![z^n]F(exp(z)−1). Each m_n is integral, since k!S(n,k) is integral, with S the Stirling numbers of the second kind. The inverse Y has

$$k![T^k]Y=\sum_{n=1}^k s(k,n)m_n/(b_0^n-1)^r,$$

where s are the integral signed Stirling numbers of the first kind. This identity follows from the two generating expansions of (1+T)^x=exp(x log(1+T)). If p−1 does not divide n, the denominator is a unit. Otherwise its valuation before exponent r is 1+v_p(n/(p−1)), by LTE. Thus all degrees up to J are cleared by p to exponent v_p(J!)+r(1+floor(log_p c)). Legendre's formula gives v_p(J!)≤J/(p−1), hence ≤c. The inverse preserves the even subspace because Δ_b0 commutes with [−1] and is injective in characteristic zero on centered jets. If c=0, R1 shows directly that the whole module is in the image.

## 2. Integral functional pairing and lower bound

For an integer-valued polynomial P of degree ≤J with P(0)=0, write P(x)=Σ_{k=1}^J a_k binom(x,k), with integral a_k by finite differences. Pair it with a centered jet by ℓ_P(F)=Σ a_k[T^k]F. For any b∈Z_p,

$$\ell_P([b]^*F)=\ell_{P(bx)}(F).$$

To verify this exactly on the finite jet, test the centered jets (1+T)^a−1 for a=1,…,J. They span over the fraction field by the Vandermonde determinant in the invariant coordinate; the claimed identity evaluates to P(ba) on both sides.

Set g0(x)=1_{Z_p^×}(x). For n≥1 its Mahler coefficient is

$$a_n(g_0)=-p^{-1}\sum_{\zeta^p=1}(\zeta-1)^n.$$

This follows by applying the finite difference formula to the root-of-unity filter for pZ_p. The ζ=1 term is zero. Since v_p(ζ−1)=1/(p−1) for all other ζ, and the coefficient is integral, its valuation is at least floor((n−1)/(p−1)). The Mahler series converges uniformly, equals g0 on nonnegative integers by binomial inversion, and hence equals g0 everywhere by continuity and density. Truncate at degree J, and average the polynomial with its value at −x (2 is a unit); call the resulting polynomial P0. It satisfies P0(0)=0 and agrees with g0 modulo p^c uniformly on Z_p. For every b∈B, the polynomial P0(bx)−P0(x) takes values in p^c O, so its integral binomial coefficients lie in p^c O by finite differences. Thus ℓ_P0 kills I_r modulo p^c. On the centered even jet F1=((1+T)+(1+T)^(−1))/2−1 it has value P0(1), a unit. This supplies the quotient O/p^c and proves e≥c for all c≥1, without requiring c<p or any cyclicity hypothesis.

## 3. Simultaneous higher functionals

For a unit x put h(x)=log_p(x/ω(x))/log_p(1+p), and let g_j(x)=h(x)^j on units and zero on nonunits, including 0. The case j=0 is the indicator used above. These functions are even. For b a unit, h(bx)=h(b)+h(x) on units, and multiplication by b preserves nonunits. Consequently the r-th multiplicative finite difference of g_j vanishes identically for j<r.

We bound the Mahler coefficients for n≥j+1 by

$$v_p(a_n(g_j))\ge n/(p-1)-(j+1)\log_p n-j-2.$$

On a fixed unit coset a+pZ_p, 1≤a≤p−1, use

$$h(x)=h(a)+\log(1+(x-a)/a)/\log_p(1+p).$$

The power series h(x)^j in x−a has integral constant and degree-k coefficient c_{a,k} with valuation at least −j(1+log_p k) for k≥1: each term is a product of at most j logarithm coefficients and integral constants, with denominators from log_p(1+p) and positive indices ≤k. The series converges uniformly on the coset. For k≤n, the n-th Mahler coefficient of 1_{x≡a mod p}(x−a)^k is exactly

$$p^{-1}\sum_{\zeta^p=1}\zeta^{-a}(D_\zeta-a)^k(\zeta-1)^n,\qquad D_\zeta=\zeta d/d\zeta.$$

This is obtained by differentiating the finite difference of ζ^x before evaluating at each root; all coefficients of the differential operator expansion in ordinary derivatives are integral. Every nonzero term contains ζ^ℓ n(n−1)…(n−ℓ+1)(ζ−1)^(n−ℓ), with 0≤ℓ≤min(k,n), multiplied by an integer. The falling factorial is divisible by ℓ!, and Legendre's formula gives v_p(ℓ!)≥ℓ/(p−1)−1−log_p n. Hence each such term before division by p has valuation at least n/(p−1)−1−log_p n, also at ζ=1 when ℓ=n. Including the factor c_{a,k} yields the displayed bound, with the constant term covered separately by its integrality. For k>n one instead uses the pointwise valuation ≥k−j(1+log_p k) on the coset, which is ≥n−j(1+log_p n) when n≥j+1, p≥3. Finite differencing and summing the uniformly convergent coset expansions preserve the claimed bound.

The resulting Mahler expansions converge uniformly and represent the g_j by binomial inversion and density. For n>J and J≥r(p−1), the function x/(p−1)−r log_p x is increasing. Thus all tails of the degree-J truncations have valuation ≥H. Symmetrize each truncation under x↦−x and denote the resulting polynomial P_j. These polynomials vanish at 0 and uniformly approximate g_j modulo p^H. Their r-th multiplicative differences take values in p^H O, so the corresponding binomial coefficients lie in p^H O. The exact pairing above shows all ℓ_Pj annihilate I_r modulo p^H.

Put γ=1+p and test on the centered even integral jets

$$F_m=((1+T)^{\gamma^m}+(1+T)^{-\gamma^m})/2-1,\qquad 0\le m<r.$$

Their pairing matrix modulo p is (m^j)_(j,m), with the j=0 row equal to 1. Since p>r this Vandermonde matrix is invertible modulo p. It follows that the joint map onto (O/p^H)^r is surjective, proving the simultaneous large Smith factors. This construction concerns the actual native module, not the diagonal coordinate lattice.

## 4. Global consequence and limits

The common eligible ordinary set of R1 satisfies Σ c_p log p=(1/2+o(1))J log J, where c_p=floor(J/(p−1)). The difference between the upper and lower local exponent bounds contributes at most Σ_{p≤J+1}r(1+log_p J)log p=O_r(J) by the prime counting bounds. The minimum rational integer annihilator therefore has the claimed sharp leading constant. On the relative quotient use the trivial tame block isomorphism Δ_γ²M/Δ_γ⁴M≅M/Δ_γ²M by multiplication by Δ_γ² (injective in characteristic zero); all other tame blocks cancel. The same sharp constant follows.

R32 and R1 place the two original centered f_d jets and their integer dilation orbit module in I2 unconditionally and in I4 under the actual usual-primary infinitude hypothesis. Thus the extra simultaneous native restrictions really concern the original rows, but no upper index for their actual orbit module or fixed nonzero determinant of sufficient height is supplied. The functionals vary with p. The bound also does not contradict the special BernoulliNative construction, which is not a general clearing scalar. Neither G1 nor G2 is resolved. No external unverified nonvanishing theorem is used.
