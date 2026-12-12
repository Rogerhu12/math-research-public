# R2216 — The exact global weight scale and the full ordinary angular convolution square

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md)。以下保留全部证明正文。

# The exact global weight scale and the full ordinary angular convolution square

For $E_{225}:y^2=x^3+225$ in its degree-$90$ chart, the geometric progression in the absolute Hermite square has ratio $225^{1/3}/90$, with the compatible Néron frames specified below. At every sufficiently large good split prime the entire angular Katz measure is its physical unary convolution square translated by the rational element $90$ and multiplied by a scalar unit. This identifies the multiplier in every tame branch of the [ordinary divisor theorem](../notes/2026-12-12-the-complete-zero-divisor-and-unit-content-of-the-original-ordinary-unary-measure.md). The degree-$360$ chart gives a single formula for all four original scalar-five rows.

## From the real generating variable to the Néron variable

Write $K=\mathbf Q(\delta)$, $\delta=i\sqrt3$, and take $E_1:y^2=x^3+1$ with differential $dx/(2y)$ and lattice $\Omega_1\mathcal O_K$. Choose $\delta\Omega_1$ to be the primitive positive real period as in the scalar-five calculation. For $E_c:y^2=x^3+c$ choose $\tau_c^6=c$. The complex isomorphism
$$
               (x,y)\longmapsto(\tau_c^2x,\tau_c^3y)
$$
pulls its marked differential back to $\tau_c^{-1}\,dx/(2y)$. Thus take $\Omega_c=\tau_c^{-1}\Omega_1$ as lattice generator. Other choices of associates have no effect on the six-divisible powers considered here, after absorbing a fixed factor into the initial scalar. Write $f_c$ for the primitive conductor generator used in the marked diagonal $H_c(n)$, and $N(f_c)=f_c\bar f_c$.

Let $F_c(X)$ be the real, physically normalized Hermite series with its actual finite row. The scalar-five calculation gives
$$
     s^2=15\sqrt3,\qquad P=8\pi_{\mathbf R}s,\qquad
                    c_*=\frac{2P}{\delta\Omega_1}.
$$
The degree-$90$ target is a fixed nonzero scalar times $F_{225}(a_{90}z)$, where
$$
                  a_{90}=\frac{c_*\delta}{4}
                         =\frac{4\pi_{\mathbf R}s}{\Omega_1}.
$$
In the common degree-$360$ coordinates each of the four rows is a fixed nonzero scalar times $F_c(a_{360}z)$, with $a_{360}=2a_{90}$. Indeed the positive rows at $225,5625$ use $F_c(c_*\delta z/4)$ followed by $z\mapsto2z$, the negative target at $-200$ uses $F_c(c_*z/2)$ followed by $z\mapsto\delta z$, and the reference at $25$ uses $F_c(c_*z/4)$ followed by $z\mapsto2\delta z$. Denote the corresponding full derivatives by $u_{c,n}^{(D)}$ for $D=90$ or $360$. The [scalar-five periods](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md), the [physical positive axes](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md), the [degree-$90$ row](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md) and the [four common charts](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md) specify these scales before normalization of any individual value.

In the [absolute primitive square](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md) the finite central value at weight $n$ is a fixed scalar times $(4\pi_{\mathbf R})^n F_c^{(n)}(0)^2/n!$, for $6\mid n$. The Hermite coefficients in that formula are real. Both parity classes modulo twelve use the same scalar. The diagonal is
$$
 H_c(n)=6n!(2\pi_{\mathbf R}/\sqrt3)^n
             \frac{(f_c/\Omega_c)^{2n+1}}{N(f_c)^n}
                 L_K(\bar\phi_c^{\,2n+1},n+1).
$$
Since $F_c^{(n)}(0)$ is a fixed scalar times $a_D^{-n}u_{c,n}^{(D)}$, the resulting formula is
$$
 \begin{split}
   H_c(n)&=A_{c,D}\, B_{c,D}^{\,n}(u_{c,n}^{(D)})^2,\\
   B_{c,D}
     &=\frac{8\pi_{\mathbf R}^2}{\sqrt3}
        \frac{f_c^2}{N(f_c)\Omega_c^2 a_D^2}
       =\frac{\tau_c^2}{D}\frac{f_c}{\bar f_c}.                    \tag{1}
 \end{split}
$$
For $D=90$ the factor $8\pi_{\mathbf R}^2/(\sqrt3\,a_{90}^2)$ is $\Omega_1^2/90$, since $s^2=15\sqrt3$. Doubling $a_{90}$ gives the factor for $360$. The original $A_{c,D}$ is a fixed nonzero algebraic number. It is determined by (1) at any nonzero weight. The ideals $(f_c)$ are fixed by conjugation, since conjugation interchanges the character of an elliptic curve over $\mathbf Q$ with its conjugate, which has the same conductor. Thus $f_c/\bar f_c\in\mu_6$. In particular $B_{c,D}^6=c^2/D^6$. With $f_{225}=90$ and the positive real choice of $\tau_{225}$, (1) gives $B_{225,90}=225^{1/3}/90$.

## Both angular measures on the same compact group

Fix a sufficiently large good rational $p$ split in $K$, and put $G_p=\mathbf Z_p^\times/\mu_6$. Write $\mathfrak U_{c,D}$ for the restriction of the ordinary elliptic measure of the actual physical section to the units, pushed to $G_p$. To define $\mathfrak K_c$, twist the primitive ordinary Katz measure by the ordinary avatar $\widehat\phi_c$ and push it to $G_p$ under the image of $\widehat\phi_c/\widehat{\bar\phi}_c$. The reciprocity and choice of ordinary prime are those of the [ordinary interpolation (4)–(5)](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md). The angular map is common on a common ray group for all four curves: a sextic twist changes the ratio by a $\mu_6$-valued character. In particular the same character of $G_p$ is used to test the two measures.

Choose a formal multiplicative marking of $E_1$ and transport it to $E_c$ by the displayed isomorphism over the unramified coefficient ring. The unit differential periods satisfy
$$
                      \Omega_{c,p}=\tau_c^{-1}\Omega_{1,p}.
$$
This is compatible with each ordinary embedding. All the $\tau_c$ are units at the primes under consideration. If the two multiplicative markings were chosen independently, their disparity after this transport would be the derivative of an automorphism of $\widehat{\mathbf G}_m$, hence an element of $\mathbf Z_p^\times$.

For a group element $a$ write $[a]$ for its point mass. In the completed group algebra of $G_p$ we have
$$
 \boxed{\quad
   \mathfrak K_c
       =\frac{A_{c,D}\Omega_{c,p}}6
          \left[\frac{N(f_c)}D\right]
          *\mathfrak U_{c,D}*\mathfrak U_{c,D} .
       \quad}                                                       \tag{2}
$$
The three factors before the convolution square are units for all sufficiently large $p$. For $c=225,D=90$, the point mass in (2) is $[90]$. An independent multiplicative marking on the two curves multiplies its support by the square of their relative marking unit in the convention $\Omega_{c,p}/(\tau_c^{-1}\Omega_{1,p})$. Formula (2) uses the transported choice, which exists at every indicated prime.

To prove (2), let $\langle\nu,x^n\rangle$ denote evaluation of a measure against $x^n$ with $6\mid n$. For $n>0$ the ordinary interpolation, (1) and the integral physical moments give
$$
 \begin{split}
 \langle\mathfrak K_c,x^n\rangle
   &= \frac{A_{c,D}\Omega_{c,p}}6
      \left(\frac{N(f_c)}D\right)^n
        E_{c,p}(n)\big(\Omega_{1,p}^{\,n}u_{c,n}^{(D)}\big)^2,\\
 \langle\mathfrak U_{c,D},x^n\rangle
   &=\Omega_{1,p}^{\,n}u_{c,n}^{(D)}+O(p^n),\qquad
                         E_{c,p}(n)=1+O(p^n).
 \end{split}                                                       \tag{3}
$$
The finite character remains the original primitive one in these weights. In the first line the sixth root $f_c/\bar f_c$ raised to $n$ is one. The error in the second line is the discarded nonunit part of the full moment; its integrand $x^n$ is divisible by $p^n$ there. For the two factors in $E_{c,p}(n)$ the subtracted terms each have valuation $n$.

For each fixed $6\mid m$, $m\ge0$, take $n=m+(p-1)p^j$. As $j$ increases, $x^n\to x^m$ uniformly on $\mathbf Z_p^\times$, the rational unit $N(f_c)/D$ has the same limiting power, and the two errors in (3) tend to zero. This proves equality of the two sides of (2) on every $x^m$. These monomials determine a bounded measure on $G_p$. Indeed $x\mapsto x^6$ identifies $G_p$ with the compact open subgroup of sixth powers in $\mathbf Z_p^\times$. Extend a continuous function on that subgroup by zero to $\mathbf Z_p$ and apply Mahler approximation there. This gives uniform approximation by rational $p$-adic polynomials in $x^6$ on $G_p$. The equality follows, also at every finite character with its actual tame component.

The exponent in the zero-tame Katz coordinate of the ordinary divisor theorem is therefore
$$
                   z_p=\frac{\log_p(90^{p-1})}{\log_p v}
                      \quad(c=225,\ D=90).
$$
Here $v$ is the value of the primitive angular character to the power $p-1$ on the chosen Galois generator. The numerator and denominator have valuation at least one and exactly one, respectively.

## The target and its arithmetic reference

Use the same chart for $c=225$ and $c_0=5625$, the same $f=90$, the same starting Igusa marking and a fixed choice of their sixth roots. The translations in (2) cancel. Writing $\mathfrak U_{c,D}^{*2}$ for its convolution square, one gets in the full angular group algebra
$$
 \mathfrak K_{225}*\mathfrak U_{5625,D}^{*2}
       =\kappa_D\,\mathfrak K_{5625}*\mathfrak U_{225,D}^{*2},
 \qquad
 \kappa_D=\frac{A_{225,D}}{A_{5625,D}}
                   \frac{\tau_{5625}}{\tau_{225}} .                  \tag{4}
$$
Use $D=360$ for the fixed common charts of all four rows, or $D=90$ for the two unscaled positive sections. The algebraic number $\kappa_D$ is independent of $p$. Equation (4) holds without any division at its specializations. On the trivial tame component the reference Katz constant is a unit outside fixed primes. Its nonzero primitive rank-zero central value is fixed, and its two base Euler factors are units by the rational three-torsion argument in the [positive-axes comparison](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md). Equivalently, anomalous reduction at a sufficiently large ordinary $p$ would force $\#E_{5625}(\mathbf F_p)=p$ by Hasse's bound, whereas this order is divisible by three. Equation (2) therefore makes the physical reference a unit on this component as well. There (4) identifies the full Katz quotient with $\kappa_D$ times the square of the full physical quotient, with both sides tested on the same angular group at every sufficiently large ordinary $p$.

For the target the mass of $\mathfrak U_{225,D}$ is zero. Translation by the now explicit rational unit leaves its first derivative at that center unchanged. The ordinary finiteness criterion still requires a simple central zero at infinitely many primes.
