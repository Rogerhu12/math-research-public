# R4428 — Linear-depth congruences simultaneously on every prime-free translate of the positive ordinary Fermat products

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-linear-depth-congruences-simultaneously-on-every-prime-free-translate-of-the-positive-ordinary-fermat-products.md)。以下保留全部证明正文。

# Linear-depth congruences simultaneously on every prime-free translate of the positive ordinary Fermat products

Use $q=19,37$, $F_q$, $f_0=\theta(D)$, $B_q$, the eight-degree filter $Q(Z)$ and the split marking $\pi,\alpha,\gamma$ of the [positive product comparison](../notes/2026-12-14-the-positive-rational-fermat-products-read-the-oriented-ordinary-derivative-at-split-primes-and-the-signed-inert-digit-through-the-same-filter.md). In particular $B_q$ denotes the fixed sequence of positive rational numbers. Let $p$ be any sufficiently large split prime, and write $A_{p,q}$ for the nonzero multiplier of $m_{q,p}$ in formula (1) there. For $p\nmid n$, $j\ge8$ put
$$
 C_q(p,j;n)=\prod_{i=0}^8 B_q(np^{j-i})^{[Z^i]Q(Z)} .
$$
All these rationals are $p$-units. There is an integer $c_{p,q}$ independent of $n,j$ such that
$$
 v_p\!\left(\log_p C_q(p,j;n)
       -\alpha^j a_n(f_0) A_{p,q}m_{q,p}\right)\ \ge\ j-c_{p,q}.        \tag{1}
$$
In particular, if the entire usual $\Sha(F_q/\mathbf Q)[p^\infty]$ is infinite then
$$
 C_q(p,j;n)^{p-1}\equiv1\bmod p^{j-c_{p,q}}
 \qquad(p\nmid n,\ j\ge\max(8,c_{p,q}+1)).                              \tag{2}
$$
At every such $p$, without a vanishing assumption, one has the same congruence for $C_q(p,j;n)/C_q(p,j;1)^{a_n(f_0)}$. In particular the fixed elliptic curve $F_1$ supplies an unconditional integral recurrence on the same rationals: $C_q(p,j;n)C_q(p,j-1;n)^{-a_p(f_0)}C_q(p,j-2;n)^p$, raised to $p-1$, is $1$ modulo $p^{j-c_{p,q}-1}$ for $j\ge10$ when this exponent is positive. This follows by applying $1-a_p(f_0)Z+pZ^2$ in (1), since $\alpha$ is a root of the Hecke polynomial. The error has the full slope one simultaneously on all the Fourier coefficients. Neither the constant at the start of this slope nor the valuation of the leading term has been bounded uniformly in the study prime.

## Exact global units on the translates

Take $n\equiv1\bmod3$; otherwise the products are one and $a_n(f_0)=0$. In the following generating functions $Z$ records the exponent $j$ of $p$ and multiplication by a polynomial effects backward shifts. Write
$$
 H(Z)=\frac{1+Z}{D_\kappa(Z)},\quad
 D_1(Z)=(1-Z)^3,\quad D_\kappa(Z)=1-Z^3\ \ (\kappa\ne1).
$$
Let $Y_k$ be the real signed mass of the arrows $Na+Nb=qnp^k$ with $p\nmid NaNb$, using the weight $2\phi(u+u^{-1})$ and the original upper and lower kernel charts. Put $Y(Z)=\sum_{k\ge1}Y_kZ^k$, omitting index zero. The arrows with $\min(v_pNa,v_pNb)=t<j$ have equal valuations. Removing the $\pi,\bar\pi$ factors of both coordinates gives their mass as $h_tY_{j-t}$, $h_t=[Z^t]H$. Their contribution to the $p$-valuation of the product is $t h_tY_{j-t}$.

For the remaining arrows write the two valuations as $j+c,j+d$. Removing all the factors at $p$ gives finitely many shapes for this fixed $n$, with $p^cNa_0+p^dNb_0=qn$, $p\nmid Na_0Nb_0$ and $\min(c,d)=0$. The exponents on $\pi$ range independently from $0$ to $j+c$ and from $0$ to $j+d$. First extract the common left scalar $\bar\pi^j$, which leaves the kernel at $q$ unchanged. The remaining $c,d$ contributions outside the two exponent sums change its original phase by constants independent of $j$. Each unit ratio $\pi/\bar\pi$ in the two ranges changes the directed color by $\kappa^{\pm1}$. This holds on either kernel chart: after the fixed $c,d$ terms the ratios have norm one, so that switching from the upper ratio to the reciprocal lower ratio gives exactly the same increment. The $3$-weight depends only on the fixed residual divisibility by nine. Zero matrices and axial kernels are discarded throughout, also when $q\mid n$.

Consequently for each shape its total weight as a function of $j\ge0$ is polynomial of degree at most two if $\kappa=1$, and periodic of period dividing three otherwise. Indeed it is a fixed linear combination of two products of finite geometric sums of lengths $j+c+1,j+d+1$. Let $T(Z)$ be the generating series of the total endpoint weights, and $T_c(Z)$ the series with the extra factor $c$ for each fixed shape. Then $D_\kappa T$ and $D_\kappa T_c$ are polynomials of degree at most two. The constants in the polynomials may depend on $n$.

The full mass is exactly zero at every index by the [real norm formula](../notes/2026-12-14-a-fixed-rational-norm-sequence-with-all-index-frobenius-congruences-for-the-original-fermat-digits-and-six-independent-shell-checks.md). Hence $HY+T=0$. In particular $Y=-D_\kappa T/(1+Z)$. Writing a prime on a series for its formal derivative, the valuation series for $B_q(np^j)$ is
$$
      (ZH')Y+ZT'+T_c=-H ZY'+T_c.
$$
Its product by $D_\kappa(1+Z)$ is polynomial of degree at most three. Since $D_\kappa(1+Z)$ divides $Q$ and has degree four, the product by $Q$ has degree at most seven. This proves the global $p$-unit assertion from $j=8$, even when $p<qn$.

Put $e_k^+(n)=\log_p E_k^+(n)$ for the positive product restricted to both coordinate norms prime to $p$. Using $\log_p p=0$, the corresponding endpoint log series has denominator $D_\kappa$ and numerator of degree at most two: one simply weights each of the fixed shapes by $\log_p Na_0$. The internal convolution is $H\sum_{k\ge1} e_k^+(n) Z^k$. Restoring its $k=0$ term and multiplying by $Q$ changes only coefficients of degree at most seven. Thus, on sequences with $Z$ now denoting the backward shift,
$$
 \log_p C_q(p,j;n)=(1-Z^2)^2L_\kappa(Z)e_j^+(n),\qquad j\ge8.         \tag{3}
$$

## A fixed-weight overconvergent form and the slope-one gap

Write $F_{v,\epsilon}(s)$ for the four weight families in the positive product comparison, and $G^+$ for the positive logarithm expansion over all indices. We need these families on an overconvergent neighborhood. We give the construction at a fixed $p$, without requiring smoothness of the eigencurve at a weight-one Artin point.

For a unary source with fixed old character $C$ and either CM power, first retain the ideals prime to the one marked prime of $K$ at which the chosen generator is required to be a unit. Their positive classical sums for $s\equiv0\bmod6(p-1)$ give the ordinary stabilization of the unary CM theta series of weight $1+s$. At the conjugate prime whose local generator is a unit, the retained Euler root is $C(\mathfrak p_u)\langle D_\epsilon(\mathfrak p_u)\rangle^s$, where $D_\epsilon$ chooses the indicated CM embedding. All its Fourier coefficients interpolate analytically on a disc at zero by the ideal sums, including at indices divisible by $p$.

Here is a finite-rank interpolation argument for uniform overconvergence near weight one. On a small weight disc the ordinary submodule of Coleman's overconvergent cuspidal Banach module is finite projective and commutes with base change, by the compact slope decomposition. Shrink so that it is free. In the fiber at the center, some finite list of Fourier coefficients embeds that subspace, by the $q$-expansion principle. Choose as many coefficient functionals as its rank so that the evaluation minor of a local basis is invertible at the center, and shrink so it stays invertible. Solve for the basis coefficients using the same finite list of analytic CM ideal sums. At positive arithmetic weights tending to zero the solution is the ordinary stabilized classical form, since that form belongs to the ordinary subspace. Every remaining Fourier coefficient therefore agrees with the proposed CM sum by analytic continuation. This constructs the desired family on a common strict neighborhood, even if the weight-one characteristic polynomial has coinciding roots.

The operation $1-V_p\mathcal U$ now deletes the second prime as well. The normalized $V_p$ preserves overconvergence after shrinking the neighborhood, as pullback by the canonical quotient with $q$-expansion $f(Q^p)$. In the family trivialization by the weight Eisenstein series the extra factor is the analytic power of $V_pE/E$; its reciprocal is the overconvergent unit used to construct $\mathcal U$ in [Coleman, *p-adic Banach spaces and families of modular forms*, §§B2–B5](https://wstein.org/people/coleman/papers/p-adic_banach_spaces.pdf). The fixed nonmoving unary factor can be depleted the same way. Products, tame isogeny translates, the full two-chart $q$-trace, the separately cleared $q$-denominators and the final $3$-filter thus give overconvergent families of output weight $2+s$ on some common neighborhood. The prime-to-$p$ factors in the clearing have analytic principal-unit powers on this disc. The trace lowers to actual tame level $27$, including Fourier indices divisible by $q$, as in the cited comparison.

Let $\mathcal U$ act by extraction at $p$. From $Y=-D_\kappa T/(1+Z)$ we have $Y_{j+1}+Y_j=0$ for $j\ge2$ simultaneously at every $p$-free index. Conjugating both coordinates exchanges $u,u^{-1}$, so their masses agree even after the two restrictions. At $s=0$ the two harmonics also agree. This proves the global Fourier identity
$$
          \mathcal U^2(\mathcal U+1)F_{v,\epsilon}(0)=0
$$
for each original orientation. Therefore $\widetilde G=\mathcal U^2(\mathcal U^2-1)^2G^+$ is a genuine fixed-weight-two overconvergent cusp form at tame level $27$. Indeed $G^+$ is the appropriate sum of first derivatives of the displayed families, and applying the fixed polynomial makes their weight-zero-parameter values zero, so their derivatives are sections of the fiber itself. This argument accounts for variation of the weight trivialization.

The ordinary part of $\widetilde G$ is on the single normalized eigenform $f_0^\alpha$ stabilized with unit eigenvalue. To see this, at the center each constituent family has zero $\alpha$ component by the preceding identity and $\alpha\ne-1$. On the rank-one CM summand of the characteristic-zero weight disc its derivative therefore lies on the specialized eigenform: differentiating a scalar times the normalized eigenform introduces no eigenform derivative when the scalar is zero. On the complementary ordinary summand $\mathcal U^2-1$ belongs to the parameter ideal; squaring removes its complete first jet, as proved in the positive product comparison. In differentiating the projection of the filtered family, the derivative of the projector is multiplied by the zero central value of that filtered family. These observations apply to the Fourier-norm derivative and to the overconvergent derivative, which have the same coefficients.

All positive $\mathcal U$ slopes on fixed-weight-two overconvergent cusp forms in this trivial character are at least one. By [Coleman's classicality theorem](https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.210/), any eigenform of slope strictly below one is classical. The only good-level weight-two form is $f_0$ with roots $\alpha,\pi$; the ordinary Iwahori newforms have square of $U_p$ equal to one, and at higher $p$-power conductor a newform with trivial character has eigenvalue zero. Further old translates produce no other nonzero eigenvalues. There is thus no positive slope below one. The nonordinary part of any fixed vector on the Banach neighborhood satisfies $\|\mathcal U^j v\|\ll_{p,v}p^{-j}$. Indeed the slope-one generalized summand is finite dimensional, and on each Jordan block the binomial coefficients in the powers are $p$-adically bounded, costing only a fixed power of the eigenvalue. The remaining compact summand has spectral radius strictly smaller than $p^{-1}$, by compactness and discreteness of the nonzero spectrum. Slopes at the boundary of one are retained in this estimate.

All Fourier coefficient extractions have a common bound on this fixed neighborhood. For instance one can bound the expansion on the integral neighborhood of the cusp by the supremum norm of the section in a fixed local frame. It follows that for $p\nmid n$, $(1-Z^2)^2e_j^+(n)$ differs from a fixed multiple of $\alpha^j a_n(f_0)$ by $O_{p,q}(p^j)$ in the divisibility convention, with one constant for the full sequence and every $n$. Here we use the first coefficient of $\mathcal U^{j-6}\widetilde G$ at index $n$ for $j\ge6$, and the equality $a_n(f_0^\alpha)=a_n(f_0)$ for $p\nmid n$. Applying the fixed $L_\kappa(Z)$ costs at most two further powers. The leading constant after this operation is determined with its sign by $n=1$ and (1) in the positive product comparison. This proves (1). Its original ordinary usual-primary implication gives (2) by contraposition; a common bound on the initial loss across study primes, or an independent upper bound for valuations on some actual rows, would be additional arithmetic input.
