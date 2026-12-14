# R4087 — Two fixed ordinary series replace the moving division isogeny in the native test and only one Hasse unit remains

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-fixed-ordinary-series-replace-the-moving-division-isogeny-in-the-native-test-and-only-one-hasse-unit-remains.md)。以下保留全部证明正文。

# Two fixed ordinary series replace the moving division isogeny in the native test and only one Hasse unit remains

Use the [last-third formula for the genuine ordinary digit](../notes/2026-12-14-the-last-primitive-pole-is-a-common-hasse-constant-and-the-ordinary-digit-uses-only-the-last-third-of-one-fixed-logarithmic-sequence.md), the variable $w=y^2/225$, $e=p-1$ and $r=e/6$. At the origin choose a fixed tangent branch $u=w^{-1/6}$ and put $V=u^6$. With a fixed sixth root $c_0=225^{-1/6}$ and matching tangent orientation write
$$
 z=c_0u L(V),\qquad S(V)=\frac{\sigma(z)}{c_0u},\qquad
 J(V)=L(V)\log\frac{\sigma(z)}{z}.
$$
Here $\sigma$ is the equianharmonic Weierstrass sigma with $\sigma'(0)=1$, $dz=\omega$, and both $L,S$ have constant term one. The fixed series $L$ and $J$ have coefficients in a fixed number field. Define
$$
 C=c_0^{-e},\quad E_p=p[V^r]L,\quad
 Y_p(w)=\sum_{j<r}[V^j]L\,w^{r-j},\qquad
 K_p(w)=\sum_{j<r}[V^j]J\,w^{r-j}.
$$
The sums start at $j=0$. Every displayed truncated coefficient is integral at a sufficiently large ordinary mark; $E_p$ is a unit and $CE_p\equiv h=p/\pi\bmod p$. In the native residue one can use the polynomial
$$
               \boxed{\displaystyle A_p^{\,0}(w)=
                          C\left(K_p(w)+\frac{Y_p(w)^2}{2E_p}\right)}       \tag{1}
$$
in place of the original division-polynomial test $A_p$. In particular with the same $P_j,G,s$ as in the cited formula,
$$
 h^2 e^2 M_2/p^2\equiv 6\operatorname{Res}_{w=\infty}\overline{A_p^{\,0}}\,
       d\!\left(\overline P_{p-1}^{\,0}G+
                      \sum_{n=2}^{s}\overline P_{p-n}G^n\right)\pmod p .     \tag{2}
$$
The left scalar $h\bmod p$ can itself be replaced by $CE_p$. The two truncated inputs to (1) have no study-prime denominator, and the moving division isogeny is absent from (1) and (2).

## The silent test line

Constants in the test do not affect an exact differential residue. One additional polynomial direction, $\bar B$ from $\Psi_\pi=1+\pi B$, is also silent for the original input:
$$
                     \operatorname{Res}_{O}\bar B\,\overline{\delta_pG}\,\omega=0.       \tag{3}
$$
Indeed use $\delta_pG=\sum_Ur_U\tau_U J_1$ of the [original divided curvature](../notes/2026-12-14-one-residue-of-the-divided-p-curvature-on-the-original-rational-function-and-an-explicit-polynomial-primitive-gives-the-native-ordinary-digit.md). On each old translate replace $J_1$ by $Dv$ as in the [residue autocorrelation](../notes/2026-12-14-a-residue-autocorrelation-of-the-actual-first-spectral-derivative-gives-the-entire-old-vector-and-removes-the-frobenius-power-from-every-native-digit.md). The removed translate of $x^p$ contributes zero against $\bar B\omega$: its Cartier image before multiplication is holomorphic since $\bar B\omega$ has order at most $p-1$ and no other pole. Integration by parts leaves $-\operatorname{Res}_O (D\bar B)\tau_U v\,\omega$. Here $D\bar B=\bar Z$, and the full origin-disc residue of $Z\,\tau_U V$ in characteristic zero is $-hV(U)$ since $V$ is on the unit spectral summand. Summing gives zero by the true lower moments. This proves (3). The replacements of $\delta_pG$ by the derivative of the narrow tail in (2) likewise hold for this additional test direction: its degree is at most $r$, the discarded high powers vanish individually, and $\operatorname{Res}_O\bar B\,dG=\sum_Ur_U\bar Z(U)=0$ by the zeroth moment. Thus (3) applies to the final form of the native pairing as well.

## Computing the needed isogeny accuracy from fixed series

Through $j<r$ the coefficients of $L,S$ and of their unit logarithms are integral; at $j=r$ they have valuation at least $-1$. For $L$ this follows by integrating the integral invariant differential in the integral parameter $u$ after a fixed unit tangent extension. For the sigma factor, the inverse elliptic log has integral coefficients through degree $p-1$ and at most a single factor $p$ in its degree $p$ denominator. The expansion of $x(z)$ to order $z^{e-2}$ consequently has the same bound, with the possible loss only at its last coefficient. The identity $(\log(\sigma(z)/z))''=z^{-2}-x(z)$ introduces denominators $(6j)(6j-1)$ which are study units for $1\le j\le r$. Exponentiation here needs only factorials of integers at most $r$. Composition with $z=c_0uL$ and multiplication by $L$ give the assertions. Also $\omega=c_0\sum_j(6j+1)L_j u^{6j}du$. The ordinary Cartier identity $\mathcal C(\omega)=\bar h\omega$ at the origin gives $c_0pL_r\equiv(\bar h c_0)^p\bmod p$. This gives $CE_p\equiv h$ since $\bar h\in\mathbf F_p$.

The polynomial $\Psi_\pi$ normalized to equal $1$ at $x=0$ (that is, $w=1$) is proportional to $\sigma(\pi z)/\sigma(z)^p$. This follows by logarithmic differentiation using the genuine CM division formula and comparing the divisor; in this equianharmonic normalization no quadratic exponential is needed. It has degree $r$ in $w$ by the rotation symmetry. Up to a scalar its coefficients in descending powers of $w$ are the coefficients through degree $r$ of
$$
       L S^{-p}\,\frac{\sigma(\pi z)}{\pi z}.
$$
The nonconstant coefficients through that bound of the last factor are divisible by $p^6$ for all sufficiently large $p$. Each starts with an explicit $\pi^{6i}$ for $i\ge1$; only the coefficient with $i=r$ can lose one $p$, and $6r-1\ge6$. The needed subsequent coefficients of $L^{6i}$ use indices less than $r$ and are integral. The correction terms in the product use only lower integral coefficients of $LS^{-p}$. Next replace $LS^{-p}$ by $L(1-p\log S)$ with error in $p^2$ through this same bound: no power $(\log S)^j$ of degree $j\ge2$ can use the potentially nonintegral last coefficient. It follows upon writing
$$
 Q(w)=\sum_{j=0}^{r}[V^j]L(1-p\log S)\,w^{r-j},\qquad
                 B_0=(Q(w)/Q(1)-1)/p
$$
that $\Psi_\pi\equiv Q(w)/Q(1)\bmod p^3$. Indeed $v_p(Q(1))=-1$ from the coefficient $L_r$ alone, and normalization therefore improves the preceding coefficientwise $p^2$ error by one digit. Thus $B_0\equiv B/h\bmod p^2$.

The other original numerator $T=cD^{p-3}x$, $c=-1/e!$, has pure principal part $-z^{-e}/e$. Its polynomial part modulo an additive constant is therefore given by $-C/e$ times the coefficients $[V^j]L^{1-p}$ for $0\le j<r$ in descending powers of $w$. It is permissible modulo $p^2$ to use $L(1-p\log L)$ at these indices, all of which are strictly below the exceptional one.

## Cancellation before taking the scalar

The original polynomial test, modulo an additive constant, is $(T-hB_0)/p+hB_0^2/2$ to the precision required. Replace $h$ here by $\widehat h=CE_p$; changing $h$ by a multiple of $p$ adds at most a constant and a scalar multiple of $\bar B$ modulo $p$, which (3) permits. Denote by $Z_S$ and $Z_L$ the truncated polynomials on indices $j<r$ formed from $L\log S$ and $L\log L$ respectively. Put $b=pQ(1)\equiv E_p\bmod p$. Exactly,
$$
             B_0=\big(Y_p(w)-Y_p(1)-p(Z_S(w)-Z_S(1))\big)/b.
$$
Center $T$ at $w=1$ to ignore its additive constant. In $(T-\widehat hB_0)/p$ the coefficient of $C(Y_p-Y_p(1))$ is $(-1/e-E_p/b)/p$, which is integral because $1/e\equiv-1$. Moreover $\overline{Y_p-Y_p(1)}$ is a scalar multiple of $\bar B$. After discarding that silent line the remaining terms reduce to $C(Z_S-Z_L)$ modulo constants since $E_p/b\equiv1$. This is $CK_p$. The quadratic term reduces to $C(Y_p-Y_p(1))^2/(2E_p)$, which differs from $CY_p^2/(2E_p)$ only by a constant and the same silent line. This proves (1) and (2). The resulting residue is an expression in fixed characteristic-zero sequences with indices depending on $p$; the argument does not show that it is nonzero for infinitely many study primes.
