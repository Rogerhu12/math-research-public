# Three exact Kronecker functions and both native tests on the original order-$74$ marks

Use $E:y^2=x^3+1$, $\eta=dx/(2y)$, $Du=-x$, and the two original character arrays $e_T=-w_j(T)^{-1}$, $j=1,3$, from [the complete Fay coefficient](2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md). Write $R=(0,1)$ and $T=X\pm R$ with $X=Q+D$ of order dividing $74$, $Q$ primitive at $37$ and $D\in E[2]\setminus\{O\}$. Set $c_X=e_{X+R}$. The original three-primary component gives $e_{X-R}=-c_X$. At each fixed $Q$ the three $c_{Q+D}$ sum to zero, since the dyadic factor is a nontrivial character on $\mathbf F_4^\times$ and the other factors are fixed. Write $\langle f\rangle(P)=\sum_X c_X f(P+X)$ including the canonical vector-extension lifts. All $X$ avoid $x=0$ and $y=0$. The scalar $L$ is the normalized, odd, fixed division logarithm of [the two native tests](2026-12-07-the-two-native-tests-and-both-remaining-vertical-coefficients-from-one-division-family.md).

## One fixed flex function in the entire marked family

Extend $R$ to the actual order-three section $(r,s)$ of the short curve $y^2=x^3+Ax+B$. On this family
$$
 L=-\tfrac13\sum_T e_T\log(x(P+T)-r)
   =-\tfrac14\sum_T e_T\log y(P+T)
   =-\tfrac13\langle\log g_R\rangle(P),\qquad
 g_R(P)=\frac{y-s-m(x-r)}{y+s+m(x-r)},\quad m=\frac{3r^2+A}{2s}.       \tag{1}
$$
For the first equality use $D\log(x-r)=u(P+R)+u(P-R)-2u(P)$, the slope addition law and $e_{X-R}=-e_{X+R}$. It gives $-3DL$ and the constant is zero by inversion at $O$. For the second, the divisors of $y$ and $x-r$ are respectively $\sum_{D\in E[2]}[D]-4[O]$ and $[R]+[-R]-2[O]$. The two primitive character relations therefore give zero divisor for the weighted difference $3\sum e_T\log y(P+T)-4\sum e_T\log(x(P+T)-r)$. More precisely expand the weights in an integral basis of the cyclotomic coefficient ring and take the product with each resulting integer exponent. Each product has trivial divisor, hence is constant. Evaluation at $O$ gives zero for the logarithm, using $e_{-T}=-e_T$ and $\log(-1)=0$. This argument works throughout the marked family. Finally, the quotient $(x(P+R)-r)/(x(P-R)-r)$ and $g_R$ have divisor $3[R]-3[-R]$. Their ratio is $-1$, as evaluation at $O$ shows using the opposite slopes of $x$ there after the shifts. The last formula has all the original constants. In the CM fibre $g_R=(y-1)/(y+1)$ and $D\log g_R=6/x$. The same fixed flex logarithm occurs in the [Coleman primitive on order-$74$ points](2026-12-07-the-complete-division-function-quotient-on-the-original-thirty-seven-marks.md).

For comparison with the multiplication-by-two description, the relative unit
$$
 r_2(P)=4y(P)^2(x(2P)-r)/(x(P)-r)^4
$$
has $\sum e_T\log r_2(P+T)=4L$. Indeed the term at $2(P+T)$ has zero original dyadic trace on each fibre, and the constant has zero total weight. This also gives $2L=\sum e_T\log(D(1/(x-r))(P+T))$.

## The actual first and second Serre derivatives

Take $\mathcal S$ on the moving family as in [formulas (14)–(16)](2026-12-07-a-divided-eisenstein-form-and-two-invariant-operators-on-one-fixed-deformation.md), and only then put $(A,B)=(0,1)$. At $R$, the canonical $u$ is zero by its cubic symmetry. The vector field gives $\mathcal Sr=\mathcal Ss=0$, $\mathcal S^2r=6$, $\mathcal S^2s=0$, $\mathcal Sm=3$ and $\mathcal S^2m=0$. Thus for $b=s+m(x-r)$ one has $b=1$, $\mathcal S b=3x$, $\mathcal S^2b=6\mathcal Sx$. Also $\mathcal S^2y=2(\mathcal Sy)(\mathcal Sx)/x$ at this fibre, by (14) on the whole family. Direct differentiation of $\log((y-b)/(y+b))$ gives
$$
 \mathcal S\log g_R=6u/x,\qquad
 \mathcal S^2\log g_R=-6u(\mathcal Sx)/x^2
                     =6D(u^2/x).                                      \tag{2}
$$
For example the numerator $2(b\mathcal Sy-y\mathcal Sb)$ in the first derivative at this fibre is $6x^2u$. Its derivative before specializing is $12xu\mathcal Sx$, and the denominator $y^2-b^2=x^3$ has derivative $3x^2\mathcal Sx$. The source $\log y$ in (1) also has pointwise second derivative
$$
 \mathcal S^2\log y=(\mathcal S\log y)
       \big(2\mathcal S\log(x-r)-\mathcal S\log y\big).
$$
Indeed with $k=u+y/x$ and $h=3x^2/y$, its two jets are $hk$ and $(Dh)k^2-12k/y$, while $\mathcal S\log(x-r)=2yk/x-2/x^2$.

In the original [Bannai–Kobayashi–Tsuji normalization, Definition 2.6 and Corollary 2.7](https://doi.org/10.24033/asens.2119), the three **entire** source functions are consequently
$$
 E_1=2\langle 1/x\rangle,\qquad
 E_2=2\langle u/x\rangle,\qquad
 E_3=\langle u^2/x\rangle.                                          \tag{3}
$$
Here the horizontal germ uses $u=\zeta(z)$, $z=\int\eta$, before adding the marked points. To verify even the constant of $E_3$, set $m_\pm=(y\mp1)/x$ at an arbitrary point of the extension. Translation by $\pm R$ gives $u_\pm=u+m_\pm$, $x_\pm=m_\pm^2-x$, $y_\pm=-y+m_\pm(2x-m_\pm^2)$. For the three polynomials $u,(u^2-x)/2,(u^3-3ux-2y)/6$, the differences between the plus and minus translates are $-2/x,-2u/x,-u^2/x+1/3$. In the third case the numerator before division by $6$ is $(3u^2-x)(m_+-m_-)$. The original functions use $-T$ and reindexing the odd array supplies the other minus sign. The residual constant $-\sum_X c_X/3$ is exactly zero. This proof also checks the moving-family computation independently.

For each $X$ write $g_X(z)=1/x(P(z)+X)$ and $v_X(z)=u(P(z)+X)$. Here $v_X(0)=a_X=E_1^*(X)$, and these are regular local series. Write $p>7$ sufficiently large and inert, $q=p^2$, $t=q+2p-2$, $\beta=[z^p]\zeta(z)$, $\alpha=-1/(p(1-p^{q-1}))$ and $C=C_p$. Equations (3) give the following exact joint use of the same fixed elliptic source:
$$
 \begin{aligned}
 \frac{h_{3,j}^{1/p}}{2C^2}
   &=\operatorname{red}[z^{3p-1}]\sum_X c_Xg_X(z)(v_X(z)-\beta z^p)^2,\\
 \frac{h_{p+2,j}^{1/p}}{2C}
   &=-\operatorname{red}[Y^t]\sum_Xc_X
      g_X(\ell(Y))(v_X(\ell(Y))-\beta Y^p).
 \end{aligned}                                                       \tag{4}
$$
$\ell$ in the second row can be replaced, through the stated degree, by $Y+\alpha Y^q$. Indeed the two contributions from changing $z$ to $\ell$ are $\alpha(2p-1)[z^{2p-1}]g_Xv_X$ and $-\alpha\beta(p-1)[z^{p-1}]g_X$. These are precisely the two terms of the [strict mixed coefficient](2026-12-07-the-strict-mixed-wild-coefficient-and-two-digit-elliptic-faber-reciprocity.md). The first line retains the full double pole in $\beta^2$. Reduction follows the indicated whole coefficient in each line. If either readout is nonzero, the original sufficient criterion gives finite usual $\Sha(E_{37^j}/\mathbb Q)[p^\infty]$. The two different exponents and the weights $c_X$ remain. A square inside this marked sum does not give a sign or rule out cancellation.

## Actual Witt differences of the same three functions

On $p\equiv-1\bmod 222$, fix a prime of the marking field. Its listed marks and coefficients reduce to $\mathbf F_q$, and $[-p]X=X$ in characteristic zero. Write $\Phi=[-p]$, $\widetilde R=D^{p-2}x$ in characteristic zero, $R_0=\overline{\widetilde R}$ in this paragraph. The [actual division graph](https://github.com/Rogerhu12/math-research-public/commit/f4601144d903fe7fea7553a55c66c9c49cd05cc3) gives integral
$$
 U=(\Phi^*u-\widetilde R^p)/p,\qquad X_0=(\Phi^*x-x^q)/p
$$
on a common good affine domain containing the marks. There $D R_0=C^{-1}$, $R_0(X)=a_X^p$. For $k=0,1,2$ define the single first divided difference
$$
 J_k=\left(\Phi^*(u^k/x)-(\widetilde R^p)^k/x^q\right)/p .
$$
It is integral there, and the complete reductions at the **same** $X$ are
$$
 \overline{J_k(X,a_X)}
   =\overline{\big(a_X^k/x_X-(a_X^k/x_X)^q\big)/p}.                 \tag{5}
$$
This uses $\widetilde R(X)^p\equiv a_X^q\bmod p^2$ and the true lift fixed by $\Phi$. On the whole common domain,
$$
 \overline J_k=k (R_0^p)^{k-1}\overline U/x^q
                  -(R_0^p)^k\overline X_0/x^{2q},
$$
with the first term zero at $k=0$. The centered second difference has an exact characteristic-zero formula, with all first-order terms removed:
$$
 \frac{\Phi^*(u^2/x)-2\widetilde R^p\Phi^*(u/x)
                          +\widetilde R^{2p}\Phi^*(1/x)}{p^2}
       =\frac{U^2}{\Phi^*x}.                                       \tag{6}
$$
At the actual $X$ its residue is $(a_X-a_X^q)^2/(p^2 x_X)$ with the quotients taken before reduction.

The integral Taylor comparison for a general fixed polynomial $F(P,u)$ of vertical degree at most two uses $B_0=\widetilde R^p-u^q$ and subtracts $\sum_{i=0}^2 B_0^i(\partial_u^{[i]}F)^q$ from $\Phi^*F$ before division by $p$, where $\partial_u^{[i]}=\partial_u^i/i!$. This is integral by the displayed special graph. Its value at a regular mark is $(F(X,a_X)-F(X,a_X)^q)/p\bmod p$. For the quadratic source $u^2/x$ its difference from $J_2$ on the curve is precisely
$$
 -\frac{2^q-2}{p}\,\frac{u^q B_0}{x^q}
   \equiv-2q_p(2)\frac{u^q(R_0-u^p)^p}{x^q}\pmod p.               \tag{7}
$$
This identifies the actual base-two Fermat quotient in the three-function comparison and retains its multiplier. At every canonical conductor mark that multiplier vanishes. On the original regularized horizontal arc $Z=(S_p-Y)^{1/p}/C$, the group identity for $R_0-u^p$ gives $R_0(P+X)-u(P+X)^p=Y/C$ when $u(P)=Z$; it vanishes on the marked group and is additive. Thus the sum in (7) on that arc is $-2q_p(2)(Y/C)^p$ times a $q$th power of a regular marked series. Only exponents congruent to $p\bmod q$ can occur. The exponents $3p-1$ and $q+2p-2$ in (4) lie outside these degrees. This particular occurrence of $q_p(2)$ and the fixed algebraic numbers in (5) do not settle the horizontal nonvanishing of (4).