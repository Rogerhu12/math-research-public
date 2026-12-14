# R3670 — A Cartier differential with only simple poles on the fixed old conductor for the original noncentral Fermat digit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-cartier-differential-with-only-simple-poles-on-the-fixed-old-conductor-for-the-original-noncentral-fermat-digit.md)。以下保留全部证明正文。

# A Cartier differential with only simple poles on the fixed old conductor for the original noncentral Fermat digit

Fix $q=19$ or $37$. We compute the original noncentral digit $A_{q,p}$ of the [two-direction Poincaré comparison](../notes/2026-12-14-a-single-integral-poincare-germ-on-both-local-directions-and-a-noncentral-critical-value-test-for-each-original-fermat-curve.md) by a differential on the fixed CM elliptic curve in characteristic $p$. Its pole divisor after one Cartier operation is bounded independently of $p$. The only possible poles are the identity and the primitive old $3q$-division points, all simple. The residue at the identity is $(C_{\eta;0,0} A_{q,p})^{1/p}$. Thus the same fixed finite-dimensional space of meromorphic differentials contains the actual test for every sufficiently large inert $p$.

Here $F_q$ is the original rational rank-two cubic marked by $\nu$, and $\eta=\nu^{-1}$ its rank-zero companion. Write $M=3q$, $\Gamma=\Omega\mathbf Z[\omega_3]$ for the period lattice of the common conductor-$27$ CM curve, and $A=\operatorname{area}(\Gamma)/\pi$. We use the algebraic differential $dz=dx/y$ on $y^2=4x^3-g_3$, $x=\wp(z)$, $y=\wp'(z)$; write $\omega_E=dx/y$ on the reduction. All choices and coefficients at old places can be made in one fixed number field. Residues and $p$th roots below are in a perfect residue field enlarged to contain the old marks. In particular, $\overline{A}_{q,p}$ is evaluated at the same place as the original Poincaré comparison.

The [single-pole and dyadic rational primitives](../notes/2026-12-07-rational-primitive-for-the-inert-plus-four-coefficients.md), [three low-index shifted Kronecker coefficients](../notes/2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md), [Faber evaluation on fixed conductor marks](../notes/2026-12-07-the-four-inert-coefficients-on-one-fixed-conductor-orbit.md), and [two-digit Faber reciprocity](../notes/2026-12-07-the-strict-mixed-wild-coefficient-and-two-digit-elliptic-faber-reciprocity.md) already introduced rational invariant primitives, the first exceptional zeta coefficient, Cartier with marked simple poles and characteristic-zero Kronecker expansions for other inert criteria. The present calculation applies to the endpoint $(2p,2)$ with its lower product correction at $(p,1)$ in the genuine two-variable Poincaré average. The vanishing on the original rank-two row removes that correction after regularization. This places this particular mixed digit on a fixed simple-pole divisor with the three explicit kernels below.

## Regularization in the physical invariant differential

Let $c_\nu(R)$ be the primitive old coefficient at $R=a\Omega/M$ in the cited comparison, extended by zero off primitive $a$. Put $a_R=\zeta(R)-\bar R/A$ and define the fixed rational elliptic functions
$$
 k_R(P)=\zeta(z+R)-\zeta(z)-\bar R/A
       =a_R+\tfrac12\,\frac{y(P)-y(R)}{x(P)-x(R)},\qquad
 x_R(P)=x(P+R),\quad y_R(P)=y(P+R).
$$
The addition formula supplies the meromorphic continuation at points where the displayed quotient is $0/0$. Form the three fixed functions
$$
 F_0=\sum_R c_\nu(R) k_R,\qquad
 F_1=\tfrac12\sum_R c_\nu(R)(k_R^2-x_R),\qquad
 F_2=\tfrac16\sum_R c_\nu(R)(k_R^3-3 k_R x_R-y_R).                 \tag{1}
$$
If $G_\nu(z,w)$ is the old two-variable reduced section and $C_{\alpha;i,j}$ its Taylor coefficients, its first three $w$-coefficients are
$$
       F_0,\qquad \zeta F_0+F_1,\qquad
                  \tfrac12\zeta^2F_0+\zeta F_1+F_2.
$$
Indeed $\sum c_\nu=0$, the reduced theta is sigma on this equianharmonic lattice, and $w/\sigma(w)=1+O(w^6)$. Differentiate $\sigma(z+R+w)/\sigma(z+R)$ twice and three times. The coefficient of $z^0$ in $F_0$ is the original zero central value; all succeeding allowed exponents are positive multiples of six. The terms in $[w^j]G_\nu$ have $z$-exponents congruent to $-j\bmod6$ by the $\mu_6$-action. It follows in characteristic zero, and then on every large good fiber, that
$$
             \operatorname{ord}_O F_0\ge 6,\qquad
             \operatorname{ord}_O F_1\ge 5,\qquad
             \operatorname{ord}_O F_2\ge 4.                            \tag{2}
$$
The only other possible poles in (1) are the $S=-R$, and they are simple. For the single $R$ giving such a pole, the constant in $k_R(S+z)=1/z+a_R+O(z)$ is exactly $a_R$; $x_R(S+z)=z^{-2}+O(z^4)$, $y_R(S+z)=-2z^{-3}+O(z^3)$. In $k_R^2-x_R$ the quadratic pole cancels; in $k_R^3-3k_R x_R-y_R$ both higher poles cancel and the linear pole is $3a_R^2/z$. Thus the residues of $F_0\omega_E,F_1\omega_E,F_2\omega_E$ at $-R$ are $c_\nu(R)$ times $1,a_R,a_R^2/2$, respectively.

For the exceptional zeta coefficient use a characteristic-zero formal square root $t=x^{-1/2}=z+O(z^7)$ at $O$. Put $\kappa=g_3/4$, $h=-yt^3/2=(1-\kappa t^6)^{1/2}$ with $h(0)=1$, and $b_n=[t^{6n}]h^{-1}$. Then
$$
 z(t)=\sum_{n\ge0}b_n\frac{t^{6n+1}}{6n+1},\qquad
 \zeta(z(t))=t^{-1}-\sum_{n\ge1}b_n\frac{t^{6n-1}}{6n-1}.
$$
Write $b=b_{(p+1)/6}$. This is a unit since $(p+1)/6<p/2$ and $p\nmid2g_3$. Through degree $2p+5$ for large $p\equiv5\bmod6$, $z(t)$ is integral, the only possible nonintegral term of the zeta series is $-bt^p/p$, and $z(t)^p-t^p$ is divisible by $p$ to that degree since $z(t)=t+O(t^7)$. Hence
$$
                      V_*(z)=\zeta(z)+(b/p)z^p                         \tag{3}
$$
has integral Laurent coefficients through the required degree in the true CM frame. The same assertion holds in the formal logarithmic variable by inverting the displayed integral strict coordinate change to the required order. The identity $dV_*=(-x+b z^{p-1})dz$ will also determine the corresponding jet on the special fiber.

The factor $\exp((b/p) z^p w)$ preserves the tame selection of monomials, since $(p,1)$ has zero tame weight. In characteristic zero it cancels before division in the quotient of the two averages. Its $w^0,w^1,w^2$ entries can now be calculated rowwise by replacing $\zeta$ by $V_*$ in (1) and its companion expansion. They are all integral to the necessary order, including the rank-zero row (the corresponding fixed rational functions may then have poles at $O$, still canceled in the total expansion). Alternatively, each individual summand has $V_*+k_R$ regular at $O$, integral through degree $2p+1$.

The coefficient of $z^p w$ in the regularized original row remains $C_{\nu;p,1}$, since $C_{\nu;0,0}=0$. It is zero modulo $p$ by the two-direction comparison. The product of that term and the now integral rank-zero coefficient therefore drops out of the reduction of the quotient at $(2p,2)$. This proves the exact single-row identity
$$
 \overline{C_{\eta;0,0} A_{q,p}}
      =[z^{2p}]\,\big(\tfrac12 V_*^2F_0+V_*F_1+F_2\big)\pmod p.      \tag{4}
$$
In particular the unregularized second coefficient alone cannot be used to make this cancellation.

## Two rational primitives on the special fiber

In characteristic $p$, one may use the dyadic rational invariant primitive
$$
 Z=\frac1{h^p}\sum_{n=0}^{(p-1)/2}
         { (p-1)/2\choose n}(-\kappa)^n\,\frac{t^{6n+1}}{6n+1}.
                                                                         \tag{5}
$$
Here $t$ is only a local coordinate on $E$, or a function on its quadratic cover. Under the deck involution both $t$ and $h=-yt^3/2$ change sign; (5) is invariant and belongs to $k(E)$. The only possible $p$-multiple denominator before degree $3p-2$ with exponent congruent to $1\bmod6$ would have to be at least $5p$. Differentiation gives $dZ=\omega_E$. This is a model of the previously cited dyadic primitive. It is regular at $O$ and its only possible poles are at the three nonzero points of $E[2]$, of order at most $p$. The sum in (5) and $h^{-p}=1+O(t^{6p})$ show directly that $Z$ agrees with the reduction of $z(t)$ through degree $2p+5$. For these terms $n<(p-1)/2$ and the reduction of $b_n$ is exactly the corresponding binomial coefficient in (5). Equivalently the weight-one action excludes the degrees $p,2p$ in the difference of two strict primitives. The equality of differentials alone would leave those powers undetermined.

Write $D=d/\omega_E$. Cartier carries $x\omega_E$ to $\bar b^{1/p}\omega_E$. Indeed $x\omega_E$ has only a double pole with zero residue and Cartier makes it holomorphic; the coefficient of $t^{p-1}dt$ fixes the scalar. In the differential basis $1,Z,\ldots,Z^{p-1}$ over $k(E)^p$ this gives $D^{p-1}x=-\bar b$. Consequently one explicit second rational primitive is
$$
             V=-\sum_{j=1}^{p-1}\frac{(-1)^{j-1}}{j!}\,Z^jD^{j-1}x,
       \qquad dV=(-x+\bar b Z^{p-1})\omega_E.                          \tag{6}
$$
The derivative telescopes using Wilson's congruence. Its principal term at $O$ is $Z^{-1}$: each summand contributes $-Z^{-1}$ and there are $p-1$ of them. Its $\mu_6$-weight is $-1$, so its constant vanishes. The sole other possible poles are dyadic, of order at most $p(p-1)$. The classical Cartier operation and its local expansion used here are the ones in [P. Cartier, Une nouvelle opération sur les formes différentielles](https://www.ihes.fr/wp-content/uploads/2024/09/CartierCRAS57.pdf).

From (3), (5), (6) and the weight $-1$, the expansions of $V$ and the reduction of $V_*$ differ through degree $2p+2$ by a single term $\lambda Z^p$. Indeed any possible difference with zero derivative in this range is a sum of $p$th powers, and $2p$ has the wrong weight. This ambiguity has no effect on (4): changing $V_*$ by $\lambda Z^p$ adds $\lambda [Z^p](V_*F_0+F_1)+\lambda^2 F_0(O)/2$ at degree $2p$. Both terms vanish on the original row, as above. We may therefore compute (4) using only (1), (5), (6) on the good reduction, with $Z$ as coordinate.

## The fixed simple-pole divisor and the old kernel

For $a=0,1,2$ define $K_a$ over the residue field by its principal part at $O$. Relative to $\omega_E=dZ$, take the negative Laurent terms of
$$
                            Z^{-2p-1}V^a\,dZ
$$
and omit the term $Z^{-1}dZ$ if present. Require $K_a\omega_E$ to have exactly this principal part and no other poles. Such second-kind principal parts are realizable by meromorphic differentials on a smooth proper curve: the sole obstruction to prescribing differential principal parts is their total residue. Division by the nowhere vanishing $\omega_E$ gives the desired function. It is unique after setting its constant coefficient at $O$ to zero. Its pole order is $2p+1+a$, and $[\epsilon]^*K_a=\epsilon^{-2p-1-a}K_a$ for $\epsilon\in\mu_6$. This normalization is finite algebraic linear algebra in the fixed Weierstrass ring of functions with sole pole $O$. For example use $x^j$ and $x^j y$ in ascending pole order to realize the stated principal part; the missing simple-pole order corresponds exactly to the omitted residue.

In characteristic $p$ take the following genuine Cartier differential:
$$
 \mathcal L=\mathscr C\left[
            \big(\tfrac12 K_2F_0+K_1F_1+K_0F_2\big)\omega_E\right].
                                                                         \tag{7}
$$
At $O$ the omitted logarithmic principal parts and the regular remainders do not affect the residue before Cartier, by (2). Its residue is (4). Before Cartier the pole order there is at most $2p-3$, again by (2). In a local parameter $Z$ the Cartier rule is
$$
  \mathscr C\left(\sum b_m Z^m dZ\right)
                   =\sum b_{pj+p-1}^{1/p}Z^j dZ.
$$
Thus $\mathcal L$ has at most a double pole at $O$. The differential inside (7) has $\mu_6$-weight $-2p-2\equiv0\bmod6$, since $F_i$ has weight $-i$. Its Cartier image is also invariant. Under $[-1]$ a double leading term at $O$ is anti-invariant; hence the pole there is at most simple. At $S=-R$ the $K_a$ are regular and the fixed functions have only simple poles; Cartier preserves the $p$th root of their residues. There are no other poles. No holomorphic differential has the trivial $\mu_6$-character. In particular the fixed space in which (7) lives is completely determined by the residues on the old marks: their values are constant on each $\mu_6$-orbit, and the residue at $O$ is minus their sum. Its dimension over the splitting residue field is the number of those old orbits. For the upper bound injection follows from the absence of a regular invariant; for surjectivity prescribe these residues and the negative of their total at $O$, then average over the order-six action.

With every coefficient on the right reduced at the chosen place this gives
$$
 \boxed{\quad
   C_{\eta;0,0} A_{q,p}
       =-\sum_R c_\nu(R)
          \big(\tfrac12 K_2(-R)+a_R K_1(-R)
                            +\tfrac12 a_R^2 K_0(-R)\big)\pmod p .
       \quad}                                                            \tag{8}
$$
It follows either by summing the simple residues of (7) and taking their $p$th powers, or directly by the global residue theorem before Cartier. Formula (7) fixes the small divisor and excludes any unrecorded holomorphic component. Though (5) itself has dyadic poles, (7) has none there. The original primitive test in (8) has no uncomputed residual term at the three dyadic points. Constants in individual $K_a$ would also drop out by the residue theorem and (2).

A nonzero right side in (8) proves finiteness of the entire usual $p$-primary group of the corresponding original $F_q$. The kernels in the finite old sum still vary with $p$. The bounded dimension and the short support of (7) alone do not prove that the residue at $O$ is nonzero for infinitely many study primes.
