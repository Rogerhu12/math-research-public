# R1190 — 原惰性中央首位的全纯 divided Bol 形式与普通全深对数权导数

**状态：已证明。** For every inert prime $p>17$ the first divided central raw derivative has an exact characteristic-zero modular evaluation. After one fixed algebraic choice of scalar the mod-$p$ test is evaluation of a holomorphic form on the fixed level curve at its fixed CM point. The weight and the form vary with $p$. For ordinary primes §4 gives the whole-precision derivative at the same marked CM point; neither a nonzero Fourier expansion nor a nonzero form is substituted for its value at that point.

## 1. Exact heat transform of the original axis

Use [R292, §§1–3](../results/R292-jzero-actual-minimal-theta-degree-and-cubic-source-module.md). Put $\tau_0=i/\sqrt3$, $s=(1+\tau_0)/2$, $q=e^{2\pi i\tau}$, $\Lambda=\mathbb Z+s\mathbb Z$. The physical coordinate is $z=\Omega Z$ for the actual Weierstrass lattice $\Omega\Lambda$. With the exact period-$68$ coefficients $a_r=v_2(r\bmod 4)f_{17}(3r\bmod17)$ of R292 take
$$f(\tau)=\sum_{r\in\mathbb Z}a_r q^{r^2/136},\qquad k=\tfrac12.$$
This is a fixed weight-$1/2$ unary theta form. One may take a fixed fine congruence subgroup on which its theta multiplier agrees with that of $\vartheta_3(\tau)=\sum_{r}e^{\pi i r^2\tau}$. Indeed the $68$ component theta functions for $r\bmod68$ form the discriminant-module theta vector of the rank-one even lattice with Gram matrix $(68)$. Translation in $\tau$ acts by $e^{2\pi i r^2/136}$, inversion acts by the finite Fourier transform up to the common square root factor. The unary theta transformation law gives scalar forms on a fixed principal congruence level after refinement. All finite matrix coefficients belong to a fixed number field and have bounded denominators. Enlarge the coefficient field and clear a fixed scalar in the finite vector once for all primes. The arbitrary scale is undone below.

Let $S(z)$ mean the actual rationally normalized source with $S(z)=z^6+O(z^{12})$, and write $h_m=S^{(m)}(0)$. R292 gives a fixed nonzero constant $C$ with
$$S(z)=C e^{cz^2}\sum_r a_r \exp(\pi i\tau_0r^2/68+2\pi i r z/\Omega),\qquad c=34\sqrt3\pi/\Omega^2.$$
The identity
$$\sum_{j\ge0}\frac{T^j}{j!}\left.\partial_z^{2j} e^{cz^2+bz}\right|_{z=0}
 = (1-4cT)^{-1/2}\exp\!\left(\frac{b^2T}{1-4cT}\right)$$
follows by the heat equation, or direct series multiplication. The original sum converges normally for small $T$ after this substitution, by the gaussian decay in $r$. Set $u=4cT$. Then
$$\sum_{j\ge0}h_{2j}\frac{T^j}{j!}=C(1-u)^{-k}
 f\!\left(\frac{\tau_0-\bar\tau_0u}{1-u}\right). \tag{1}$$
The increment in the argument is $272\pi iT/(\Omega^2(1-u))$, which equals $(\tau_0-\bar\tau_0)u/(1-u)$. In particular $f$ has order exactly three at $\tau_0$.

Put $D=(2\pi i)^{-1}\partial_\tau$, $X=(4\pi\operatorname{Im}\tau)^{-1}$, $\delta_b=D-bX$ acting on real analytic forms, $\delta_k^{[j]}=\delta_{k+2j-2}\cdots\delta_k$. The coefficient of $u^j/j!$ on the right of (1) is $C(-4\pi\operatorname{Im}\tau_0)^j\delta_k^{[j]}f(\tau_0)$. Expand $f$ by the ordinary Taylor formula in $(\tau_0-\bar\tau_0)u/(1-u)$ and use (3) below. Consequently
$$h_{2j}=C\,136^j(2\pi i/\Omega)^{2j}\,\delta_k^{[j]}f(\tau_0). \tag{2}$$

## 2. Division before evaluation in holomorphic forms

Use the level-two holomorphic modular form
$$Q(\tau)=E_2(\tau)-\tfrac12 E_2((\tau+1)/2).$$
Writing $E_2^*=E_2-12X$ gives $Q=E_2^*(\tau)-\tfrac12 E_2^*((\tau+1)/2)$ because the nonholomorphic parts cancel. The two terms have weight two on a common subgroup as pullbacks for a two-isogeny. Since $s=1/(1-\omega)$ is an $\mathrm{SL}_2(\mathbb Z)$-translate of $\omega=(-1+i\sqrt3)/2$, the weight-two transformation at the elliptic fixed point gives $E_2^*(s)=0$. Hence $Q(\tau_0)=E_2^*(\tau_0)$.

Substitution $E_2^*\mapsto Q$ in a nearly holomorphic modular polynomial gives a holomorphic form of the same weight and the same value at $\tau_0$. Indeed, subtract its top coefficient times a suitable power of $E_2^*$, whose coefficient of $X$ is $-12$. The top-depth coefficient transforms as a holomorphic form of the complementary weight. Iteration expresses the polynomial in $E_2^*$ with holomorphic modular coefficients. The same argument at each cusp gives holomorphy there. Equivalently one substitutes $X\mapsto X_0=(E_2-Q)/12=E_2((\tau+1)/2)/24$ in the displayed differential polynomials. Write $\operatorname{hol}_Q$ for this algebra homomorphism.

For $p\equiv5\bmod6$, $p>17$, set $n=(p+1)/2$, $A=E_{p-1}$. The Rankin–Cohen expression
$$L_p=A\,Df-\frac{k}{p-1}f\,DA$$
is holomorphic of weight $p+3/2$ with the multiplier of $f$. Its two anomalous derivative terms cancel. At infinity $A\equiv1\bmod p$, by the Eisenstein expansion and von Staudt–Clausen, so $L_p\equiv Df\bmod p$. At the center $L_p(\tau_0)=0$ exactly.

Define the holomorphic modular form
$$\mathcal C_p=\operatorname{hol}_Q\!\left(\frac{136^n\delta_k^{[n]}f-136L_p}{p}\right)\quad\text{of weight }p+3/2.$$
The identity
$$\delta_k^{[n]} f=
\sum_{j=0}^n {n\choose j}
 (k+j)_{n-j}^{+}(-X)^{n-j}D^j f,\quad
 (a)_t^+=a(a+1)\cdots(a+t-1) \tag{3}$$
follows from $DX=X^2$ and the raising recursion. Every $j<n$ contains the common last factor $k+n-1=p/2$. The leading $j=n$ term satisfies
$$136^n D^n f-136Df
 =\sum_r a_r(r^{p+1}-r^2) q^{r^2/136}\equiv0\bmod p.$$
These congruences give termwise $p$-integrality after substituting $X_0$ in (3), at the cusp of the displayed expansion. The fixed-level $q$-expansion principle on a fine level prime to $p$ gives integral reduction outside a fixed finite set. One may multiply by a fixed theta factor to pass to integral weight. At infinity, the uncanceled Fermat-quotient part at $p\nmid r$ is $a_r r^2(r^{p-1}-1)/p$; the $p\mid r$ contribution to this part vanishes mod $p$. All $j<n$ terms in (3) and $136(Df-L_p)/p$ belong to the formula.

Using $L_p(\tau_0)=0$ and (2) gives the exact identity
$$\boxed{\frac{h_{p+1}}p=C(2\pi i/\Omega)^{p+1}\mathcal C_p(\tau_0).} \tag{4}$$

## 3. Removing periods in the residue test

Use $\vartheta=\vartheta_3$ and the fixed numbers
$$\beta=(2\pi i/\Omega)\vartheta(\tau_0)^2,\qquad \alpha=C\vartheta(\tau_0).$$
These are nonzero algebraic numbers. For $\beta$, the rectangular lattice $\Omega(\mathbb Z+\tau_0\mathbb Z)$ has index two in the original algebraic elliptic lattice. Multiplication by two from the original elliptic curve identifies the rectangular curve with an algebraic two-isogenous quotient, with algebraically scaled differential. Its Weierstrass root differences are algebraic. The classical theta identity gives $\beta^2=-4(e_1-e_3)$, labeling the rectangular half-periods in the usual order. For $\alpha$, divide $\operatorname{hol}_Q(\delta_k^{[3]}f)$ by $\vartheta^{13}$. This is a fixed algebraic modular function regular at the noncuspidal CM point, with nonzero value there by (2) at $j=3$. Its CM value is algebraic because the curve and its level structure are algebraic, and the Fourier coefficients are algebraic. Equation (2) gives
$$720=136^3\alpha\beta^6
 \left(\frac{\operatorname{hol}_Q(\delta_k^{[3]}f)}{\vartheta^{13}}\right)(\tau_0).$$
Thus
$$\boxed{\frac{h_{p+1}}p=\alpha\beta^{p+1}
 \left(\frac{\mathcal C_p}{\vartheta^{2p+3}}\right)(\tau_0).} \tag{5}$$
Outside a fixed finite set the displayed prefactors and the chosen theta trivialization are units. The true $p$-unit test for $h_{p+1}/p$ is therefore exactly nonvanishing at this supersingular CM point. The inert comparison in [R303](../results/R303-jzero-inert-full-selmer-period-comparison-and-central-criterion.md) gives finiteness of the usual primary group from this test. The first digit need not detect every nonzero derivative. The global $q$-expansion principle by itself gives no nonvanishing at this one point as $p$ varies.

The unary transformation law is the classical theta law in [Shimura, *On modular forms of half integral weight*](https://doi.org/10.2307/1970831). The fixed-level integral-model interpretation uses [Katz, *p-adic properties of modular schemes and modular forms*](https://doi.org/10.1007/978-3-540-37802-0_3).

## 4. The ordinary prime and its complete logarithmic weight derivative

Fix a sufficiently good split prime $p$. Work over a $p$-adic coefficient ring containing the algebraic original finite vector, with a full tame level at which the fixed theta multipliers agree. Put $\vartheta=\vartheta_3$ as above. Choose an integral Igusa trivialization at the ordinary CM curve $E_0=\mathbb C/\Omega(\mathbb Z+\tau_0\mathbb Z)$, with its original tame level. We denote the resulting evaluation on generalized $p$-adic modular functions by $e$. For $n\ge0$ let $F_{2n}$ be the integral-weight generalized modular function whose expansion is
$$\vartheta\,136^n D^n f=\vartheta\sum_r a_r r^{2n}q^{r^2/136}.$$
To define it without a half-integral $p$-adic operator, multiply the half-integral quasimodular form on the left by $\vartheta$ as displayed. The actual product has weight $1+2n$ and its nearly holomorphic correspondent is $\vartheta\,136^n\delta_k^{[n]}f$. Such holomorphic quasimodular expansions give generalized modular functions using the unit-root splitting and the $p$-adic differential operator. At an ordinary CM point the conjugate CM line is the unit-root complement. Consequently evaluation of this product agrees with algebraic evaluation of its nearly holomorphic correspondent in that splitting. This is the comparison in [Katz, *p-adic interpolation of real analytic Eisenstein series*, Ann. of Math. **104** (1976), §§5.2, 8.0, Comparison Theorem 8.0.9](https://doi.org/10.2307/1970966); [P. Guerzhoy, M. H. Mertens and L. Rolen, *Periodic Taylor expansions of half-integral weight modular forms*, Corollary 2.4 and §§3.1–3.3](https://arxiv.org/abs/1904.09040) give this half-integral-product argument and the integral-weight normalization explicitly. Fine level also allows the fractional powers in the displayed Fourier parameter.

In detail, let $\rho$ be the unit by which evaluation of weight-one algebraic sections at this integral Igusa trivialization differs from evaluation on the algebraic differential $dz$ of $E_0$. The latter maps a weight-$b$ analytic expression to $(2\pi i/\Omega)^b$ times its value at $\tau_0$ (using the conventional Tate differential). The existence of one factor raised to the full weight follows from homogeneity of the invariant differential. Both differentials are bases at our good prime, so $\rho$ is a $p$-adic unit. Now (2), applied to the integral weight $1+2n$ product, gives
$$e(F_{m})=u v^{m}h_m,\qquad m=2n,\quad
 v=\rho,\qquad u=\rho\beta/\alpha\ne0. \tag{6}$$
The algebraic interpretation above of the period factors applies before changing the differential. This calculation does not identify $\rho$ with the period $\Omega_p$ of the elliptic measure.

For $w\in\mathbb Z_p$ consider the family in the complete ordinary Katz ring with Fourier expansion
$$\mathscr H_p(w)=
 \vartheta\sum_{\substack{r\in\mathbb Z\\p\nmid r}}a_r
      \langle r\rangle^w q^{r^2/136},\qquad
 \langle r\rangle=r/\omega_p(r)\in1+p\mathbb Z_p. \tag{7}$$
Here $\omega_p(r)$ in (7) denotes the Teichmüller character alone. To check the family rather than presume interpolation, choose positive integers $m_j$ divisible by $p-1$, tending to $w$ in $\mathbb Z_p$ and to infinity as real numbers. For units $r$ the convergence $r^{m_j}\to\langle r\rangle^w$ is uniform in $r$. Nonunits contribute at most $p^{-m_j}$ in absolute value. Thus (7) is the uniform Fourier limit of $F_{m_j}$; the ordinary $q$-expansion principle for generalized modular functions makes the same sequence Cauchy in the complete Katz ring and evaluation commutes with these limits. Precisely, Katz, *The Eisenstein Measure and P-Adic Interpolation*, Amer. J. Math. **99** (1977), §1.2, p. 244, proves that a generalized modular function is divisible by $p$ in the complete ordinary ring if one of its expansions is divisible by $p$. Iteration gives the same statement for $p^a$; the ring is $p$-adically complete and evaluation at an integral marked ordinary curve preserves $p^a$. This applies also to differences of weights through the divided-congruence inclusion on that same page. [Original paper, §1.2](https://web.math.princeton.edu/~nmk/old/eismeasure.pdf). The statement uses the ring containing divided congruences of different weights, not a comparison of an inhomogeneous sum as one fixed classical weight. For differentiability, the $b$-th finite difference divided by the $b$-th power of its step has uniformly converging Fourier coefficients $\vartheta\sum_{p\nmid r}a_r\langle r\rangle^w\log_p(\langle r\rangle)^b q^{r^2/136}$. It consequently defines the corresponding element of the rational Katz ring and has integral Fourier coefficients after the fixed clearing. Since $v_p(\log_p\langle r\rangle)\ge1$ uniformly, its Taylor series with the coefficients divided by $b!$ converges on the full disk. This also proves that (7) is analytic there.

For compatibility with the original elliptic measure use [R300, (22)–(27)](../results/R300-jzero-full-theta-prime-core-and-single-euler-measure.md) in the form
$$G_p((1+p)^m-1)=(1-e_m)\Omega_p^m h_m,\qquad
 e_m=\pi^m/\bar\pi^{m+1},\quad v_p(e_m)=m,\quad p-1\mid m,\ m>0.$$
The reference $\Omega_p$ is a unit. Enlarge the prime-to-$p$ divisor of the $m_j$ above so it also kills the residual multiplicative order of $v/\Omega_p$. Such positive approximating integers exist for every $w$. If $\langle v/\Omega_p\rangle$ is in a ramified unit group one may first work on a sufficiently small disk about zero, or raise to a sufficiently large $p$-power before using the exponential there. Taking the limit in (6) gives the germ
$$e(\mathscr H_p(w))=u\,\langle v/\Omega_p\rangle^w
           G_p((1+p)^w-1). \tag{8}$$
On a small disk one may explicitly take $m_j$ also divisible by that fixed $p$-power, giving all $w$ on that disk. The factor is then analytic and equals one at zero. Continuous exponentiation of any principal unit by $\mathbb Z_p$ suffices just for the limits.

The original source has $G_p(0)=0$. Differentiating (8) therefore yields the whole-precision equality
$$\boxed{e\!\left(\vartheta\sum_{p\nmid r}a_r\log_p\langle r\rangle\,
    q^{r^2/136}\right)=u\log_p(1+p)\,G'_p(0).} \tag{9}$$
More generally the orders of the two germs in (8) agree. R300 fixes the original root and Euler factor before taking the limit. No level-$p^2$ complex subgroup has been identified with a canonical ordinary subgroup in this argument.

## 5. Testing the finite modular-unit interpretation

There is a direct obstruction to deriving (9) from an identity of global functions with finitely many algebraic-unit logarithms. For fixed $p$ outside a finite set choose an integer $d>0$ with $p\nmid d$ and $a_d\ne0$. Let $\ell$ run over distinct rational primes $\ell\equiv1\bmod68$, avoiding $pd$. The coefficient at $q^{(d\ell)^2/136}$ of the series inside parentheses in (9) after dividing out $\vartheta$ is
$$2a_d\bigl(\log_p d+\log_p\ell\bigr).$$
It follows that its Fourier coefficients span an infinite-dimensional vector space over $\overline{\mathbb Q}$ inside $\mathbb C_p$. Indeed the $p$-adic logarithms of any finite collection of distinct rational primes different from $p$ are linearly independent over $\mathbb Q$ by unique factorization and the kernel of the $p$-adic logarithm on rational $p$-units. [Brumer's theorem](https://doi.org/10.1112/S0025579300003703) gives their linear independence over $\overline{\mathbb Q}$. Adding one fixed constant to all of them preserves infinite-dimensionality.

At an algebraic cusp, a logarithm of an algebraic modular unit with a chosen branch has expansion $c+b\log q+\log(1+\sum_{n>0}b_n q^{n/M})$ for a fixed $M$ and algebraic $b,b_n$. All the last series' coefficients are algebraic. A finite sum of such functions multiplied by algebraic modular functions and arbitrary fixed $p$-adic constants therefore has coefficients, for each log power, in a fixed finite-dimensional $\overline{\mathbb Q}$-space. This property is preserved under multiplication or division by $\vartheta$ at the current cusp (its constant term is one). It also holds for finite iterated Coleman primitives of algebraic meromorphic differentials, whose regular-singular cusp expansions are obtained by termwise integrations, introducing one integration constant at each stage. These observations rule out a global identity of (9)'s function with any such fixed finite expression, even for a single $p$. They leave open special identities after evaluation at this single CM point and formulas using a growing conductor or infinitely many units.
