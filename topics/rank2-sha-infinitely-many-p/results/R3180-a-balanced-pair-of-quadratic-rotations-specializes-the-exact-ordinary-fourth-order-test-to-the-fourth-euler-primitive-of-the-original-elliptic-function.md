# R3180 — A balanced pair of quadratic rotations specializes the exact ordinary fourth-order test to the fourth Euler primitive of the original elliptic function

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-balanced-pair-of-quadratic-rotations-specializes-the-exact-ordinary-fourth-order-test-to-the-fourth-euler-primitive-of-the-original-elliptic-function.md)。以下保留全部证明正文。

# A balanced pair of quadratic rotations specializes the exact ordinary fourth-order test to the fourth Euler primitive of the original elliptic function

Let $E:y^2=x^3+225$, $z=\log_E(t)$ in the Néron parameter and $G(\exp_E z)=\sum_{j>0}a_jz^j$ be the original one-sided elliptic function normalized by $G(O)=0$. Write $D=8j$ and define
$$
 A(n)=n^2+1,\qquad B(n)=n^2-3,\qquad
 f_j(n)=(n+1)^8\big(A(n)^j-B(n)^j\big)^4 .
$$
For a polynomial $f$ of degree at most $D$, put $M_D(f)=(1-r)^{D+1}\sum_{n\ge0}f(n)r^n$. These are polynomials in $r$. Define a single germ, over $K(r)$ for $K=\mathbf Q(\sqrt{-3})$, by
$$
 J(r,t)=\left.\sum_{j>0}a_j\,\frac{M_{8j}(n^{8j})}{M_{8j}(f_j)}\,z^j
                   \right|_{z=\log_E(t)} .                              \tag{1}
$$

For every sufficiently large $p\equiv7\bmod12$, integrality of **all** Néron coefficients for the Gauss valuation above $p$ is equivalent to $X^4\mid C_p(X)$ at the original native ordinary character. In every sufficiently large residue characteristic outside this progression all coefficients are Gauss-integral. In particular infinitely many vertical denominator primes in (1) suffice for the original assertion about the whole usual primary of the fixed rank-two curve.

Every coefficient specializes at $r=1$. In additive coordinates the exact identity there is
$$
 \left(z\frac d{dz}\right)^4 J(1,\exp_E z)=4^{-4}G(\exp_E z),\qquad
 J(1,O)=0.                                                              \tag{2}
$$
The [single geometric average](../notes/2026-12-13-one-global-inverse-of-an-explicit-geometric-average-tests-the-original-characteristic-zero-order-at-every-prime-in-a-fixed-positive-density-class.md) selects this same progression. Its [monomial normalization](../notes/2026-12-13-the-geometric-average-has-a-complex-slit-continuation-but-true-horizontal-poles-approach-its-factorial-specialization-at-every-prime.md) specializes to $G$ itself and has every fixed transverse correction regular at the central weight. Here the leading terms of the two rotations cancel *before* the fourth power is taken. This retains exactly four primitive factors in the specialization. We give separately a horizontal obstruction to inferring vertical denominators from (2).

## Integral operators and their native multipliers

For $\rho_c=[c]^*$ on the formal group, the two integral operators are
$$
 L=\int (n+1)^8(\rho_{A(n)}-\rho_{B(n)})^4\,d\nu_r(n),\qquad
 S=\int\rho_{n^8}\,d\nu_r(n).
$$
Here $\nu_r(n\bmod p^b)=(1-r)r^n/(1-r^{p^b})$ with $0\le n<p^b$ is the bounded geometric measure over the completed Gauss ring. Its polynomial moments are $(1-r)\sum_{n\ge0}f(n)r^n$. The integral actions on finite Néron jets, compatibility with truncation, and that moment identity are proved in the single-average note. The diagonal entries of $L$ are nonzero by positivity at $0<r<1$ and nonvanishing of $f_j$. Equation (1) is the unique zero-constant solution of $LJ=SG$.

For $p>3$ outside $7\bmod12$, at least one of $-1,3$ is a square. At its two nonzero square roots modulo $p$ exactly one quadratic vanishes. At least one of the roots differs from $-1$. On that residue $f_j(n)$ is a unit for every $j>0$. Since Gauss content of a polynomial moment equals the minimum valuation of the integrand on nonnegative integers, $L$ has unit diagonal on every positive jet. Inverting the integral triangular matrices proves the assertion at every such place, including the inert primes.

For $p\equiv7\bmod12$ both quadratics are units everywhere. The fractional linear map $u\mapsto(u+1)/(u-3)$ is injective on the $(p+1)/2$ squares including zero. Every image is obtained from an $n\ne-1$ since the only omitted argument $n=-1$ has the alternative $n=1$. The set of these ratios therefore generates $\mathbf F_p^\times$. Moreover the derivative of $A(n)/B(n)$ is $-8n/(n^2-3)^2$. At any nonzero $n_0\ne-1$, the lifts $n_0+pk$ sweep all lifts of that ratio modulo $p^2$. This proves both tame generation and the existence of a nonzero principal digit without a character-sum bound.

In the ordinary basis of the additive Amice transform, restriction to units commutes with $L$. On the $\chi$ component of the tame unit group, let $v_c=\chi(c)(1+X)^{\ell(c)}$, where $\ell(c)=\log_p\langle c\rangle/\log_p(1+p)$. The multiplier is
$$
                  V_\chi(X)=\int (n+1)^8(v_{A(n)}-v_{B(n)})^4\,d\nu_r .
$$
For $\chi\ne1$, its augmentation is a unit. Modulo $p$, the summands on residues modulo $p$ have different powers of $\bar r$, and generation gives a nonzero summand with $n\ne-1$. For $\chi=1$, $V_1=X^4 U$ with $U(0)$ a unit. In fact $U(0)$ is the weighted geometric moment of $\ell(A/B)^4$, and one of its coefficients indexed modulo $p^2$ is a unit by the principal digit argument. The native multiplier of $S$ on unit support has unit augmentation, the geometric mass of the unit residues, because the nonunits give no mass on the units.

If $J$ is integral, restriction and native projection of $LJ=SG$ give $X^4\mid C_p$. Conversely, if $X^4\mid C_p$, first solve $LH=G$ on the units in each tame component. All divisions above are integral. Pass back from the depleted function $G^\circ=(1-(\pi/p)\rho_\pi)G$ using the inverse of $1-(\pi/p)\rho_\pi$ on each finite zero-constant jet, as in the single-average note. Its diagonal is a unit since $v_p(\pi)=1$. Thus $H$ is integral and $J=SH$ is integral. The cited ordinary comparison then gives the stated implication to usual primary finiteness.

## Specialization and transverse poles

The difference $A(n)^j-B(n)^j$ has degree $2j-2$ and leading coefficient $4j$. Thus $f_j$ has degree $D$ and leading coefficient $c_j=(4j)^4$. For every degree-$D$ polynomial $f$ one has $M_D(f)(1)=D![n^D]f$, by expansion in falling factorials. Equation (2) follows immediately. More explicitly, writing $x=-\log r$, the expansion at $x=0$ gives, for $D\ge8$,
$$
 \frac{M_D(f_j)}{c_j M_D(n^D)}
   =1+\frac8D x+\frac{32-4j}{D(D-1)}x^2+O(x^3).                    \tag{3}
$$
Indeed $f_j/(c_j n^D)=1+8n^{-1}+(32-4j)n^{-2}+O(n^{-3})$. The ratio of the geometric moment of $n^{D-i}$ to that of $n^D$ starts with $x^i/(D)_i$ with no further terms up to order two for $i=1,2$. This follows by differentiating the simple pole of $1/(1-e^{-x})$.

In particular, although (2) sees the center, the quadratic correction also has a true pole at weight $j=1/8$. For each $p>7$ there are arbitrarily large positive $6\mid j$ with $8j\equiv1\bmod p^h$ for unbounded $h$. Then $32-4j$ is a unit, as is $D$. In the variable $T=r-1$ the normalized denominator polynomial $M_D(f_j)(1+T)/(c_jD!)$ has constant one, integral linear coefficient and quadratic coefficient of valuation $-v_p(D-1)$. Indeed multiply (3) by $M_D(n^D)/D!$, whose first terms at $1+T$ are $1+(D+1)T/2+(D+1)(3D-2)T^2/24$, and substitute $x=-\log(1+T)$. A polynomial with constant one and quadratic coefficient of this valuation has a root with $v_p(T)\ge h/2$ by the sum of the inverse pair products. The monomial numerator has no roots in $|T|_p\le p^{-2}$, uniformly in $D$, by the divided derivative estimate of the monomial-normalization note. All positive six-divisible $a_j$ are nonzero by the original Hecke evaluation. Hence true poles of individual coefficients approach $r=1$ in every such residue characteristic. The endpoint identity alone supplies no transfer of coefficientwise integrality from the Gauss ring to that point.
