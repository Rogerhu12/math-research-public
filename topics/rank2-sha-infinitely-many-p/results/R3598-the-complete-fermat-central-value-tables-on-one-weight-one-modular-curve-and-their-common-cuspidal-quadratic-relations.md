# R3598 — The complete Fermat central-value tables on one weight-one modular curve and their common cuspidal quadratic relations

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-complete-fermat-central-value-tables-on-one-weight-one-modular-curve-and-their-common-cuspidal-quadratic-relations.md)。以下保留全部证明正文。

# The complete Fermat central-value tables on one weight-one modular curve and their common cuspidal quadratic relations

For the two original rank-two Fermat rows, their rank-zero inverse twists and the common rank-zero reference, the complete classical central values are Taylor coefficients of fixed weight-one Eisenstein series on a single modular curve. The nine old characters have the same cusp constants up to their explicit cubic characters. Their quadratic relations at all cusps therefore give genuine weight-two cusp forms. The two original rows give cusp forms with the **same nonzero CM value**.

One consequence for the original marked comparison is a fixed differential expression for its first positive study weight. For each integer $d\ge1$ it gives the normalized value modulo $p^{d+1}$ from the coefficient at $(p-4)/3$ of one fixed series. At every complex embedding those coefficients are $O_d(k^{d-1/2})$. In particular the second-order expression has growth $O(k^{3/2})$, while the original row already satisfies divisibility by $p^2$. The estimate concerns the archimedean conjugates; the reduced denominators are still present.

## A common old level and the full angular table

Put $K=\mathbf Q(\omega)$, $\omega=(-1+\sqrt{-3})/2$, $N=3\cdot19\cdot37$. Use the ideal convention $D(\mathfrak a)$ equal to the generator congruent to $1\bmod3$ for an ideal prime to $3$. For $\alpha=a\omega+b$ prime to $3$ let $\epsilon(\alpha)\alpha$ be its primary generator. For $\xi=\nu_{19}^i\nu_{37}^j$, $i,j\in\mathbf Z/3$, define
$$
 c_\xi(a,b)=\overline{\epsilon(\alpha)\xi((\alpha))}
       \quad\text{if }(N,N_K\alpha)=1,\qquad c_\xi(a,b)=0\text{ otherwise}.
$$
This is a periodic function modulo $N$. When an exponent is zero its local factor is the indicator that both split coordinates are units. Thus every row, including the trivial row, omits the same primes. Write $C_\xi^{[N]}(m)$ for $L_K(D^{2m+1}\xi,m+1)$ with those Euler factors removed. At a passive split prime $q$ the multiplier is the product of two conjugate factors $1-z_q$ with $|z_q|=q^{-1/2}$. It never vanishes.

Use the weight-one Hecke series
$$
 E_\xi(z)=\left.\frac16\sum_{(a,b)\ne(0,0)}
                  c_\xi(a,b)\frac{\operatorname{Im}(z)^s}
                         {(az+b)|az+b|^{2s}}\right|_{s=0}.
$$
This is a holomorphic modular form on $\Gamma(N)$: decompose into nonzero lattice residue classes and use weight-one Eisenstein continuation. Its cusp expansions after division by $2\pi i$ are algebraic, as in the standard torsion Eisenstein series. Let $z(w)=(\omega-\bar\omega w)/(1-w)$. For the complete forms one has
$$
  \frac{E_\xi(z(w))}{1-w}
       = \sum_{h\ge0} C_\xi^{[N]}(3h)w^{3h}.                            \tag{1}
$$
At $\operatorname{Re}s$ large, the pure $w^m\bar w^0$ coefficient of the transformed series is the ideal sum with multiplier
$\operatorname{Im}(\omega)^s\binom{m+s}{m}$ and summand $c_\xi(a,b)\bar\alpha^m/\alpha^{m+1}|\alpha|^{-2s}/6$. This follows by substituting $az(w)+b=(\alpha-\bar\alpha w)/(1-w)$ before expanding. The six generators of an ideal give a unit sum with character $\varepsilon\mapsto\varepsilon^{-2m}$. It vanishes unless $3\mid m$, and then $\overline{\epsilon(\alpha)}^{2m+1}=\overline{\epsilon(\alpha)}$. Conjugating ideals identifies the sum with the indicated real Hecke series at $m+1+s$. Continue to $s=0$ and use holomorphy there. This includes the infinite-place normalization of every Taylor coefficient. Compare the general weight-raising computation in [Rodriguez Villegas–Zagier, §3, (22)](https://people.mpim-bonn.mpg.de/zagier/files/mpim/92-68/fulltext.pdf) and [Khuri-Makdisi–Raji, §2](https://arxiv.org/abs/1402.1854).

For each active $q$ the switch $\nu_q\leftrightarrow\nu_q^{-1}$ is a deck operation on the entire Eisenstein series. In $\mathcal O_K/q\simeq\mathbf F_q^2$, choose $h$ with norm $-1$ and act by $\alpha\mapsto h\bar\alpha$. This has determinant $+1$. Lift it, together with the identity at the other local factors of $N$, to $\mathrm{SL}_2(\mathbf Z)$ by the surjectivity of reduction. Changing the summation variables gives the two series from one another by this weight-one slash action and a fixed cubic scalar. The inverse matrix may occur depending on whether row or column coordinates are used. The passive indicators are invariant. This switches the marking at $q$ while the full primary test at $3$ stays fixed.

## All cusp constants and their products

For a primitive direction $v$ at a cusp choose a complementary vector $u$ forming an integral basis, so the transformed weight is $c_\xi(au+bv)$. The local cubic factor at $q$ is a projective character times the nonaxis indicator; denote its value on $v$ by $f_{q,\xi}(v)$. The constant term at **every** cusp is
$$
              K(v)\, f_{19,\xi}(v) f_{37,\xi}(v),                       \tag{2}
$$
where $K(v)$ is independent of the two character exponents. For the terms with $a=0$ this follows by summing over rational multiples $b v$: the $3$-factor scales by $\eta(b)=\chi_{-3}(b)$ on units, each $q$-factor is unchanged on $q$-units and vanishes on $q$-multiples. The resulting $L(1,\eta)$ and the factors $1-1/q$ are common.

For the other constant term, average over a translation period in $\operatorname{Re} z$ for $\operatorname{Re}s$ sufficiently large. Summing over $b\bmod N$ and integrating the remaining real translation gives a common analytic scalar times
$$
     (\operatorname{Im}z)^{-s}\sum_{a\ge1} a^{-2s}
                  \operatorname{av}_{b\bmod N} c_\xi(au+bv).
$$
The scalar is regular at zero: integration of $(t+i)^{-1}(1+t^2)^{-s}$ gives $-i\sqrt\pi\,\Gamma(s+1/2)/\Gamma(s+1)$, and oddness handles negative $a$. The finite average factors. At $3$ it is a constant times $\eta(a)$, also at $a=0\bmod3$ by the oddness on the line $bv$. At a split $q$ write $g_q(1)$ and $g_q(0)$ for the unit and nonunit cases of $a$; the former is independent of the unit by scalar invariance and reindexing $b$. The continued Dirichlet sum therefore has common $L(2s,\eta)$ and the factors
$$
       (1-\eta(q)q^{-2s})g_q(1)+\eta(q)q^{-2s}g_q(0).
$$
At $s=0$, since $\eta(q)=1$, this is exactly $g_q(0)=(1-1/q)f_{q,\xi}(v)$. This proves (2), including each local axis and both constant terms. Equivalently the active split cubic Schwartz function is self-dual for the symplectic Fourier transform by the product of the two inverse-character Gauss sums. The passive local radial sums in the calculation are essential.

For any four rows with $\xi_1\xi_2=\xi_3\xi_4$, (2) implies
$$
        E_{\xi_1}E_{\xi_2}-E_{\xi_3}E_{\xi_4}\in S_2(\Gamma(N)).
$$
In particular for $n=19,37$, both $E_{\nu_n}E_{\nu_n^{-1}}-E_1^2$ have value $-E_1(\omega)^2\ne0$ at $\omega$. Also $E_{\nu_n}^2-E_{\nu_n^{-1}}E_1$ takes the nonzero value $-E_{\nu_n^{-1}}(\omega)E_1(\omega)$. These use the actual full depleted central values in (1) and the original rank-zero centres. An ordinary product of Taylor series gives additive convolution. It cannot be substituted for coefficientwise multiplication of the two marked Katz values. A related signed archimedean pairing is given by the [Hadamard-square mean](../notes/2026-12-14-the-signed-hadamard-square-means-of-the-two-original-fermat-tables-are-one-common-cusp-mass-times-log-nineteen-and-log-thirty-seven.md).

## A fixed algebraic germ and an explicit coefficient formula

Put $x=j(z)/1728$, $\Delta=\omega-\bar\omega$, and
$$
 P_0(x)={}_2F_1(1/12,1/12;2/3;x),\qquad
 P_1(x)={}_2F_1(5/12,5/12;4/3;x).
$$
Choose $\kappa\ne0$ so that near $\omega$
$$
               w=\kappa x^{1/3}P_1(x)/P_0(x).                            \tag{3}
$$
Indeed the inverse modular parameter is the Schwarz triangle map with local exponent differences $1/3,1/2,0$ at $0,1,\infty$. The indicated two hypergeometric solutions give its ratio vanishing at zero. Its order-three local monodromy acts on the Cayley coordinate by scalar rotation, fixing the fractional-linear freedom down to scaling. More explicitly the Wronskian gives
$$
   \frac{dw}{dx}=\frac{\kappa}{3}x^{-2/3}(1-x)^{-1/2}P_0(x)^{-2}.
$$
In terms of the classical normalized $E_6$, one has $\kappa^{-3}=(2\pi i\Delta/3)^3 E_6(\omega)$ by $x=E_4^3/(E_4^3-E_6^2)$ and $(2\pi i)^{-1}E_4'(\omega)=-E_6(\omega)/3$. [The Schwarz map of the modular triangle](https://arxiv.org/abs/1511.02941)

There is an algebraic germ $H_\xi(x)$, regular at zero, with
$$
      E_\xi(z(w))/(1-w)=E_1(\omega)P_0(x)H_\xi(x),\qquad H_1(0)=1.      \tag{4}
$$
To see this, $Q_\xi=E_\xi(z)^2\,dz/dx$ is algebraic up to one common complex constant by the $q$-expansion principle for weight-two differentials. The full-level modular curve is finite over the $x$-line. Since $dz/dw=\Delta/(1-w)^2$, the square of the left side divided by $P_0^2$ equals $(3/(\kappa\Delta))x^{2/3}(1-x)^{1/2}Q_\xi$. Divide by its nonzero value for the trivial row at $x=0$, cancelling the common transcendental scalar. Taking the specified square root gives an algebraic function over $\overline{\mathbf Q}(x)$. The actual branch in (4) has only integer powers of $x$ at zero, since (1) has only multiples of three and $w^3$ is an unramified local parameter in $x$. In particular all these Taylor coefficients are in one number field and integral outside a fixed finite set (Eisenstein's theorem on algebraic power series). At $x=1$ this branch is regular in $\sqrt{1-x}$: $z$ is analytic in that parameter, the form is holomorphic there and $P_0(1)\ne0$. The same regularity holds for its algebraic conjugates, as can also be seen from the algebraic differential and the ramification indices three and two at the two elliptic points.

Set $s=(w/\kappa)^3$. Lagrange inversion in (3) and (4) gives for every $h\ge1$
$$
 h\,\frac{\kappa^{3h} C_\xi^{[N]}(3h)}{E_1(\omega)}
 = [x^{h-1}](P_0H_\xi)'(x)\big(P_0(x)/P_1(x)\big)^{3h}.                \tag{5}
$$
Thus the algebraic germs of the complete original rows, not just a separate positive reference norm, enter the same rational hypergeometric coefficient operation. They can also be determined in a fixed algebraic differential system: work over $\mathbf Q(x)$ in the finite extension containing all $H_\xi$ and their coefficient fields. Differentiation extends to the function field by implicit differentiation. Each $H_\xi$ and all of its derivatives lie in that finite-dimensional space, which supplies a linear differential equation over $\mathbf Q(x)$ for each germ and a common equation by taking the system on all rows. This equation is in the algebraic variable $x$; equation (5) retains the change to the actual expansion variable.

## The physical first positive weight

Fix a sufficiently large ordinary split $p$ and set $3h=p-1$, $k=h-1=(p-4)/3$. Write $\theta=x\,d/dx$ and put
$$
 B_\xi=(P_0H_\xi)'P_1/P_0,\quad L=\log(P_0/P_1),\quad
 G_{\xi,d}=\sum_{a=0}^d\frac{(3\theta+4)^a}{a!}(B_\xi L^a).
$$
For each fixed $d\ge1$ we obtain the integral comparison
$$
 [x^k]G_{\xi,d}\equiv h\,\frac{\kappa^{p-1} C_\xi^{[N]}(p-1)}
                                  {E_1(\omega)}\pmod {p^{d+1}}.           \tag{6}
$$
Indeed the coefficients of $P_1$ through $k$ have unit denominators at $p$: the first $4+3i$ divisible by $p$ occurs at $i=k$ and enters the coefficient of degree $k+1$. The coefficients of $P_0$ through $k+1$ are integral, as the first $2+3i$ divisible by $p$ is $2p$. All the relevant factorials have index $<p$. The coefficients through $k$ of the formal logarithm are therefore integral, with $L(0)=0$. Rewrite the right side of (5) as $[x^k]B_\xi\exp(pL)$. At this degree exponential terms of order $>k$ do not contribute and the factorials occurring are units. Truncation through $d$ gives precision $p^{d+1}$. Since $3k+4=p$, (6) follows.

At retained ordinary primes the right side of (6) has exactly the valuation of the primitive target Katz specialization at $X_p(p-1)$ of the [marked comparison](../notes/2026-12-14-one-rational-sequence-of-central-value-ratios-converges-to-the-powers-of-the-original-fermat-orders-at-every-retained-prime.md), outside fixed exceptions. Here is the period check. A complex CM period $\Omega_\infty$ for the lattice $\Omega_\infty(\mathbf Z+\omega\mathbf Z)$ may be chosen for the common model. The algebraic lattice invariant $g_3$ gives $E_6(\omega)\in(\Omega_\infty/(2\pi))^6\overline{\mathbf Q}^{\times}$. Consequently $\kappa^3$ differs from $(2\pi)^3/\Omega_\infty^6$ by a fixed algebraic factor. Also $E_1(\omega)/\Omega_\infty$ is fixed, algebraic, and nonzero by (1) and the rank-zero critical-value formula. In the Katz formula the varying factorial $(p-1)!$, the ordinary period $\Omega_p$, $h$, and the discriminant powers are units. The completed local factors for the high weight are $1+O(p^{p-1})$. At a passive old prime, the two omitted factors at $m=p-1$ are congruent at $p$ to those at $m=0$ by Fermat on the split coefficient field, and the latter are nonzero algebraic numbers. These facts give the valuation claim. In particular the rank-zero denominator row is a unit for sufficiently large retained primes; at weight zero its completed Euler factors are units under the nonanomalous exclusions. For a target the primitive integral measure has order at least two. So the coefficient in (6), for $d\ge1$, is zero modulo $p^{\min(2,d+1)}$. If its valuation is exactly two for $d\ge2$, the original Katz order is exactly two and the entire usual primary is finite. If the order is at least four, (6) vanishes modulo $p^{\min(4,d+1)}$. The converse at a single first weight would require controlling the leading coefficient of the measure.

Each complex conjugate of the fixed coefficient on the left satisfies
$$
                         |[x^k]G_{\xi,d}|\ll_{\xi,d}(k+1)^{d-1/2}.
$$
Both hypergeometric series have positive real-part Euler integral on $|x|\le1$ and are nonzero there, including at $1$. They are regular away from $1$ on this boundary and have convergent expansions in $\sqrt{1-x}$ at $1$. The chosen algebraic germs and their conjugates are holomorphic inside the disc: the only possible branch values of the modular covering there are the elliptic origin, where the selected germs are regular, and the weight-one differential has no interior poles. The derivative in $B_\xi$ gives at most $(1-x)^{-1/2}$; $L$ is bounded at $1$. Each additional differentiation costs at most one power of $|1-x|^{-1}$. Cauchy's formula on $|x|=1-1/(k+1)$, integrating $|1-x|^{-d-1/2}$ around the circle, yields the estimate for $d\ge1$.

The fixed weight-two Hermitian series and the adjoint Kronecker diagonal in [the coefficient-$225$ Gram calculation](../notes/2026-12-11-the-physical-hermitian-gram-is-the-cm-taylor-expansion-of-a-fixed-weight-two-eisenstein-series.md) concern a different physical norm. Here the degree, branch and fixed ordinary index apply to the original two Fermat targets and their opposite rank-zero rows. The low archimedean growth does not bound their reduced denominators at the remaining finite places, or prove a nonzero quadratic coefficient at infinitely many primes.
