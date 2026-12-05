# R41. A common rational map of degree at most $p+D$ whose trace difference is the two original scalars

**Proved intermediate result.** For each sufficiently large rational prime the same pair of rational maps reads the two original marked coefficients. At precision $p^5$ the difference of the two trace differentials is $pH_{d,p}\,dz/z^2$ on the whole projective line. There is also a characteristic-zero equality using degree at most $5p/4+D+4$. The constant $D$ depends only on the two original marked divisors. The maps vary with the prime.

## The original coefficients

Use the $u_{d,b},\gamma_{d,b}$ of [R3, including the primitive weight identity (1)](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md) and the central vanishing $G_d(0)=0$ of [R4](../../Astra-2Sha-a091f83b-20261203/results/R4-all-prime-third-digit-from-the-same-series.md). Set $U=-Y/2$, $X=U^4$,
$$
 B(X)=\sum_{j\ge0}\frac{(1/2)_j}{j!(4j+1)}X^j,\qquad W=B^{-1}.
$$
For $p=4n+1$ and $p=4n+3$, respectively, take
$$
 h_{d,p}(U)=
 \sum_b\frac{\gamma_{d,b}u_{d,b}}{1-16u_{d,b}^4 U^4},
 \qquad
 h_{d,p}(U)=4U^2\sum_b\frac{\gamma_{d,b}u_{d,b}^3}{1-16u_{d,b}^4 U^4}.
$$
These are the two fourth-root projections of $G_d(-2U)$. Each is proper, regular at zero and has order at least two there (at least four on the ordinary branch). Its exponents are $p-1\bmod4$. With the same $h=h_{d,p}$ throughout, the actual scalar is
$$
 H_{d,p}=[U^{p-1}]h(U) W(U^4)^p
       =-2(-2)^{p-1}d^{p/2}c_p(d).                                      \tag{1}
$$
This factor is a unit at every place above a sufficiently large $p$. In particular $H_{d,p}\in p^4$ is the original fourth-divisibility condition. The usual arithmetic implications at split and inert primes are those recorded in [the all-prime source comparison](../notes/all-prime-fixed-third-digit-source-closure.md). Both full Jacobi lists are retained.

Form the union $\mathcal S$ of $\epsilon/(2u_{d,b})$ for both $d$, all retained $b$ and $\epsilon^4=1$, omitting repetitions. Put $E(U)=\prod_{s\in\mathcal S}(1-U/s)$, $D=\deg E$. This is fixed, invariant under $U\mapsto iU$, has constant one and vanishes at every possible marked pole. The pole lists are Galois stable by R3; alternatively all constructions can be made in the one fixed splitting field. Work away from the finite set of denominator primes for the old data. Use $[\,]_{<j}$ for strict polynomial truncation in the displayed variable. Take $Q(X)=[W(X)]_{<n}$ in the split case and $Q(X)=[W(X)]_{<n+1}$ in the inert case, and define the single polynomial for both curves
$$
 K_p(U)=E(U)\left[\frac{Q(U^4)^p}{E(U)}\right]_{<p}.                       \tag{2}
$$
It has constant one, exponents divisible by four and degree at most $p-1+D$, with coefficients integral at every place above $p$. For the split cutoff the first $4j+1$ denominator divisible by $p$ would be at $j=n$, and altering this one endpoint does not affect (1) because $h(0)=0$. For the inert cutoff all $4j+1$ used are less than $p$. Thus, in characteristic zero,
$$
 [U^{p-1}]hK_p=H_{d,p},\qquad K_p(s)=0\quad(s\in\mathcal S).                \tag{3}
$$
Keeping $Q(U^4)^p$ as a polynomial of degree of order $p^2$ in the map would be unnecessary.

## Complete trace over the target line

For $1\le b<p$ define polynomials and a differential
$$
 B_p(U)=U^p,\qquad A_b(U)=U^p+pU^bK_p(U),\qquad
 \eta_b=\frac{h(U)}{U^{p+b}}\,dU .
$$
They have $\deg A_b\le\max(p,p-1+D+b)$. The parameter $b$ here is an exponent, independent of the marking index in (1). The trace of a differential by a nonconstant map of smooth curves in characteristic zero is the sum over the inverse branches on the unramified locus. Its residues obey
$\operatorname{Res}_{z_0}g(z)A_*\eta=\sum_{A(u)=z_0}\operatorname{Res}_{u} g(A(U))\eta$. A regular differential upstairs has regular trace, including at ramification points: for a regular local test $g$ the displayed residues of $g$ times that differential are all zero. Applying this to the monomials of a target uniformizer detects every polar coefficient. A simple pole upstairs contributes at most a simple pole with the same residue. At an old $s$, $A_b(s)=B_p(s)=s^p$, so the two contributions agree exactly, also when images coincide. The maps are polynomials, and $\eta_b$ is regular at infinity. Consequently $(A_b)_*\eta_b-(B_p)_*\eta_b$ is regular off $z=0$ and at infinity. At zero the two residues coincide. There are no holomorphic differentials on $\mathbf P^1$.

The coefficient of $z^{-l-1}dz$, $l\ge1$, in the difference is $\operatorname{Res}_0 (A_b^l-B_p^l)\eta_b$. Every mixed monomial with a positive power of both $U^p$ and $pU^b K_p$ has order at least $p+b$, so contributes zero. The term with no perturbation cancels. Thus the following finite Laurent polynomial is exact:
$$
 (A_b)_*\eta_b-(B_p)_*\eta_b
 =\sum_{l\ge1}p^l
   [U^{p+b-1-bl}]h(U)K_p(U)^l\frac{dz}{z^{l+1}}.                         \tag{4}
$$
A coefficient with negative index means zero. In particular the $l=1$ term is $pH_{d,p}\,dz/z^2$. For odd $b$, fourth-root symmetry forces $l\equiv1\bmod4$ in every nonzero summand. The following two choices give the claimed bounds.

* For $b=1$, $\deg A_1\le p+D$, all higher nonzero terms have $l\ge5$ and their remaining factors are integral at $p$. Therefore the entire difference of rational differentials satisfies
$$
 (A_1)_*\eta_1-(B_p)_*\eta_1
       \equiv pH_{d,p}\,dz/z^2\pmod {p^5} .                                \tag{5}
$$
The congruence means coefficientwise in the integral Laurent polynomial in $1/z$. It is equivalent to its vanishing at that precision exactly when $H_{d,p}\in p^4$.
* Let $b$ be the least integer at least $(p-1)/4$ with $b\equiv-p\bmod4$. It is odd, $b<(p-1)/4+4$, and for $l\ge5$ the index in (4) is at most $p-1-4b\le0$. Since $h(0)=0$, only $l=1$ remains. Hence
$$
 (A_b)_*\eta_b-(B_p)_*\eta_b=pH_{d,p}\,dz/z^2                              \tag{6}
$$
in characteristic zero, with $\deg A_b\le5p/4+D+4$. An alternative exact choice is $b=p-1$, when $l\ge2$ already has index at most zero. That gives degree at most $2p+D-2$ for sufficiently large $p$.

## The scalar in the two-variable evaluation

Let $a,c$ be nonzero distinct target labels, $C_a(z)=1/(a-z)$, and $\mathcal R(g)=\operatorname{Res}_{U=0}g(U)\eta_b$. Write $r_0=[U^{p+b-1}]h,\ r_1=[U^{b-1}]h$. The complete formula is
$$
 \mathcal R\left(\frac{C_a(A_b)-C_c(B_p)}{c-a}\right)
 =\frac{r_0}{ac}+\frac{(a+c)r_1}{a^2c^2}
   +\frac1{c-a}\sum_{l\ge1}\frac{p^l}{a^{l+1}}
    [U^{p+b-1-bl}]hK_p^l .                                                 \tag{7}
$$
Indeed both reciprocal kernels can be expanded at the origin, the first two separate terms are the unchanged moments of $1,B_p$, and $B_p^l$ has zero residue for $l\ge2$. For odd $b$, $r_0=0$ by parity. For $b=1$, $r_1=h(0)=0$; for the odd $b\equiv-p\bmod4$ in (6) its index is outside the sector of $h$. Thus (7) is precisely $pH_{d,p}/(a^2(c-a))$ in (6), and is congruent to that same expression modulo $p^5$ in (5) for unit labels with unit difference. For the even choice $b=p-1$, $r_0=[U^{2p-2}]h$ must be retained and $r_1=0$. The underlying Cauchy factor on distinct, disjoint residue labels has full rank; multiplying it by the original scalar does not assert that the resulting matrix is nonzero modulo the displayed precision.

All other polar terms of (5) and (6), including the old images and infinity, have been accounted for. The coefficient (2), the maps and the source differential still vary with $p$. No common characteristic-zero matrix with a surplus of determinant valuations follows from (4). In particular these identities supply no cross-prime nonvanishing by themselves.
