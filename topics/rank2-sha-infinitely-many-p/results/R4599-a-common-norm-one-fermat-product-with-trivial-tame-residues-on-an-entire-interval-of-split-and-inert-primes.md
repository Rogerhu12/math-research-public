# R4599 — A common norm-one Fermat product with trivial tame residues on an entire interval of split and inert primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-common-norm-one-fermat-product-with-trivial-tame-residues-on-an-entire-interval-of-split-and-inert-primes.md)。以下保留全部证明正文。

# A common norm-one Fermat product with trivial tame residues on an entire interval of split and inert primes

Fix $q=19$ or $37$, the original orientation at $q$, and $K=\mathbf Q(\omega)$. We keep the signed product $W_q$ of [the original norm-one sequence](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md). An arrow $\beta=a+bJ$ has weight $2\phi e_q$ and argument $\rho=b\bar a/(\bar b a)$. Throughout this note shell sums denote the products in additive bracket notation. All shifts act on actual integral shell exponents.

For each odd good split prime $r\ne q$, fix a primary $\pi$ of norm $r$, put $A_i=a_{r^i}(f_0)$, $A_{-1}=0$, and let $B$ shift its shell exponent down by one. Put $\kappa=\nu_q((\pi/\bar\pi)_1)$ and $u=\kappa+\kappa^{-1}$. At norm exponent $k$ let $E_k$ consist of those arrows with $r\nmid Na\,Nb$. The local factor we use is
$$
 Z_r(k)=(1-a_r B+B^2)(E_k+E_{k-1}). \tag{1}
$$
At an inert prime retain the primitive arrows at even exponent $k$. These are the differences of the full shells at exponents $k,k-2$. At the old $q$, retain the two bi-nonaxial terms $E_1+E_0$ in the notation where $W_q(q^i m)$ has total norm $q^{i+1}m$. The native multiplier at $q$ is $a_q(f_0)-1$, namely $-8$ or $10$. Its value and the full old unit calculation are given in [the old-prime depletion](../notes/2026-12-14-all-actual-split-denominator-primes-of-the-original-fermat-products-admit-finite-integral-depletion-with-a-nonzero-native-multiplier.md). At a collection of primes take the product of these independent shell filters, all with their original finite weights. This gives a single explicit $W\in K^1$. Its local calculations below require no exponent on $W$ to kill a residue.

## The two endpoint conditions

At the split study prime $r$, form the nonaxial source sum $F_k$ and its axial-image part $H_k$ as in [the split stabilization and its integral pruning](../notes/2026-12-14-the-same-six-global-fermat-products-detect-the-original-derivative-at-every-large-split-or-inert-prime.md). A nonaxial source has kernel coordinate $(x,1)$ modulo $r^k$. In the bi-nonaxial part $\rho=-x^2\bmod r^k$. Removing one terminal horizontal edge gives two preimages for a nonaxial image and one for an axial image at the preceding radius. Therefore
$$
 \log_r(E_kE_{k-1})=F_k-F_{k-1}\pmod{r^{k-1}}. \tag{2}
$$
If the original ordinary derivative vanishes, $F_k=0\bmod r^k$. The lowest index in (1) gives $\log_r Z_r(k)=0\bmod r^{k-3}$ for $k\ge5$. On the ordinary root $\alpha=\bar\pi$, the extra local multiplier evaluates to $(1-r)\alpha^{-2}$, a unit.

For the finite residue use the actual product of the first-direction coordinates $x\bmod r$ with integral weights $4\phi e_q$. The minus signs in $\rho=-x^2$ disappear because right $J$ pairs the opposite cubic colors and preserves the endpoint conditions. In the radius-$k$ source sphere the sum of old coefficients over the descendants of a given first neighbor $v$ is $A_{k-1}\phi(v)-A_{k-2}\phi(v_0)$, with the old $q$ arrow included in both arguments. For fixed first source direction and a fixed $q$ arrow $g$, the first neighbor of the remaining $r$-path is the transported direction under $g$. The root coefficient is independent of the direction. Summing it over the signed $q$ arrows gives zero. Consequently the finite source product is precisely $\tau_r^{A_{k-1}}$ where $\tau_r$ is the genuine first-layer source product. The same terminal-edge count as in (2) is exact on residues, giving $\tau_r^{A_{k-1}-A_{k-2}}$ for the pair. Since $A_k-a_rA_{k-1}+rA_{k-2}=0$ and $r=1$ on exponents of $\mathbf F_r^\times$, (1) has residue exactly one. The proof treats exponents as integers even at $3$-torsion in $\mathbf F_r^\times$.

## Action away from the marked prime

At a different marked prime the genuine kernel functional depends only on the source line. A full split $r$ shell supplies the usual good Hecke multiplier $A_k$. Removing scalar multiples of $r$ subtracts $A_{k-2}$. To impose a nonaxial source, subtract the two families right divisible by $\pi$ and $\bar\pi$. For each family the previous shell must exclude right divisibility by the opposite element, since the composite would be scalar. Its contribution is the corresponding translated cubic color times $A_{k-1}$ minus $A_{k-2}$ with unchanged color. The additive constant in the marked angular logarithm, or the multiplicative constant in its finite coordinate, disappears upon summing: each translated signed color has mass zero. Indeed the two complex cubic character masses already vanish individually in the original ground toric row; the same inclusion-exclusion acts on scalar masses, with no angular factor. Induction preserves this zero for every previously applied paired filter. For example, right multiplication by $\pi$ scales a unit source coordinate at a foreign split study prime by the ratio of its two components there; at a foreign inert study prime it scales the norm-one torus coordinate by $\bar\pi/\pi$ or its inverse according to the chosen orientation. This factor is constant on the old row. For finite residues the sum of the two integral color translates is $u e_q$ by the three-entry cubic character table. No fractional power of a residue is taken.

The nonaxial source thus gives $(1-uB+B^2)A_k$. Left multiplication by either horizontal generator preserves $\rho$ exactly and preserves every other marked source. The same two versus one count now gives the factor
$$
 K_r(k)=(1-B)(1-uB+B^2)A_k                     \tag{3}
$$
for $E_k+E_{k-1}$. Consequently (1) has foreign multiplier $(1-r)K_r(k-2)$. At an inert $r$ the foreign multiplier is $(-r)^{k/2-1}(-r-1)$. This calculation includes the $11$-adic additive witness and its finite tame part. All filters preserve the bi-unit restrictions already imposed elsewhere; multiplication by a prime element supported at $r$ is a diagonal unit at each other split prime. In particular $W$ has exact residue one at every selected good place, including $11$. Under vanishing of its own original derivative, its difference from one is divisible by $r^k$ at the inert primes and $r^{k-3}$ at the split primes. The foreign Hecke factors are integral, so no unit hypothesis on them is needed for these lower bounds.

## An interval with bounded depth at every study prime

Take all $5\le r\le X$ other than $q,11$ and fix any even $k\ge6$. Use depth $k$ at an inert $r$. At a split $r$ choose whichever of $k,k+1$ minimizes the $11$-valuation of (3) at index two below the chosen depth. This deterministic choice has bounded aggregate cost. For
$$
 P_u(T)=(T-1)(T^2-uT+1)
$$
the good recurrence gives
$$
 K_r(i+1)-\bar\pi K_r(i)=\pi^{i-2}P_u(\pi).                         \tag{4}
$$
At $11$ the generator $\pi$ is a unit, and $P_u(\pi)\ne0$ since the complex absolute value of its argument is $|\pi|=\sqrt r>1$ whereas the roots are roots of unity. The loss from (3) is therefore bounded by the sum of valuations at the three fixed roots $1,\omega,\bar\omega$, with multiplicities at most three. There is also $v_{11}(r-1)$ from the final filter and $v_{11}(r+1)$ at an inert prime. Let $C$ be the exact valuation of the product of all foreign multipliers at $11$.

Uniformly in $k$ we have $C\ll X\log\log X/\log X$. For the first $O(\log\log X)$ powers of $11$ count at most $\pi(X)$ candidates at each depth. After $11^t>\log X$, a fixed congruence $\pi=\zeta\bmod 11^t$ contributes $O(1+\sqrt X/11^t+X/11^{2t})$ Eisenstein integers of norm at most $X$. There are $O(\log X)$ nonempty depths, by taking the norm of $\pi-\zeta$. For $r=\pm1\bmod 11^t$ use $1+X/11^t$ instead. This proves the bound by summation. Choosing the $11$ depth $2j$ with $j=C+k$, the nonzero original [first-layer witness and integral recurrence](../notes/2026-12-14-one-quasimodular-fourier-series-approximates-the-entire-marked-inert-regulator-at-a-dyadic-family-and-has-subleading-external-denominator.md) give $v_{11}(\log_{11}W)=j+C<2j$. Thus this one actual product is not torsion.

Write $n=11^{2j}\prod_{r\le X,\ r\notin\{2,3,q,11\}}r^{k_r}$ for the highest good index. The old steps add only a fixed factor to the actual norms. All coordinates in every included term are units at the split primes through $X$, including the old $q$. At inert and ramified places $W$ is automatically a unit by its absolute norm. Thus the denominator ideal of $W$ lies entirely over split rational primes greater than $X$. In fact each such prime must have nontrivial old cubic rotation. If $\ell=\lambda\bar\lambda$ has trivial rotation, switch the powers of $\lambda$ and $\bar\lambda$ in each coordinate separately, leaving the unit and all other ideals intact. This preserves each norm, each previously imposed cut, the old $3$ condition and the old cubic color, and negates the $\lambda$-valuation of $\rho$. Indeed the switches multiply $a,b$ by powers of $\lambda/\bar\lambda$. Each multiplier is a unit at $3q$, and the two component multipliers of each switched coordinate are reciprocal at $q$. A nonzero row determining the $q$ kernel thus continues to do so, with its slope changed by a power of the old cubic-trivial rotation. This pairs the exponents in the full physical products before taking any linear combination. Hence every nontrivial denominator place is supported on an actual split prime of nontrivial old cubic rotation. The nonzero $11$ witness proves the existence of such an outside place without a vanishing assumption.

## The rational integer constrained by the original derivatives

Write the principal fractional ideal of $W$ as $(a)/(\bar a)$ with $a\in\mathcal O_K$ and $(a),(\bar a)$ coprime. This is possible in the Eisenstein integers. We have $W=\epsilon a/\bar a$ for a unit $\epsilon$. Choose $c$ with $c/\bar c=\epsilon$ and $|Nc|\le3$; a unit or a unit times $\delta$ suffices. The integer
$$
                   I=(ca-\overline{ca})/\delta
$$
is nonzero by the witness at $11$. Take $c$ of smallest norm with that ratio. Changing the generator of the fixed ideal then changes $ca$ only by sign: its ratio with its conjugate is prescribed and the two candidates have the same norm. If $D=N(\operatorname{den}W)=|Na|$, then $|I|\le2\sqrt D$. At a selected prime $v_r(I)=v_r(W-1)$ since $ca$ is a unit at both split places and at every selected inert place. Thus, writing $S_i,S_s$ for the selected inert and split primes where the respective genuine derivatives vanish,
$$
 \log D\ \ge\
 2k\sum_{r\in S_i}\log r+
 2\sum_{r\in S_s}(k_r-3)\log r+
 2(j+C)\log11-\log4.                                                    \tag{5}
$$
In particular if the entire usual $r$-primary group is infinite at all sufficiently large primes, the split-prime ideal norm on the left, entirely beyond $X$, has logarithm at least $(2-3/k-o(1))\log n$. Here $\sum_{r\le X,\,r\ {\rm split}}\log r=(1/2+o(1))X$ and $\log n\ge(k+o(1))X$; the additional witness depth is $o(X)$ for fixed $k$. The congruence in (5) is on $W$ itself, with no lcm of tame orders.

For comparison a direct upper bound is $\log D\ll_{q,k}n\log(2n)d(n)\prod_{r\le X,\ r\ {\rm split}}(1+|a_r|/r+1/r^2)(1+1/r)$ times the analogous inert product $\prod(1+r^{-2})$. Indeed each arrow in a shell of level $m$ has $h(\rho)\ll_q\log(2n)$ and the number of raw arrows is $O_q(m\,d(m))$ by the degree of the good norm correspondence. Shifting a level down by $r$ saves a factor $r$ in this count, so the displayed Euler costs bound the absolute coefficients times the shell sizes. The bound is $n^{1+o(1)}$ for fixed $k$ by $|a_r|\le2\sqrt r$ and the divisor bound. It leaves a gap from the logarithmic-size lower bound in (5). The square-root archimedean cancellation of [the angular sums](../notes/2026-12-14-simultaneous-primitive-deletion-and-archimedean-cancellation-for-the-original-signed-fermat-angular-sums.md) bounds a different additive Laurent reading and gives no upper bound for this denominator ideal.
