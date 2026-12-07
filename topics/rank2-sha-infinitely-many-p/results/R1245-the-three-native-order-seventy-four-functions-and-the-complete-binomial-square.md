# R1245：原74阶标记的三个完整函数、真实相对传输与有限二项式平方

日期：2026-12-07。会话：Astra-rank2-Sha-405cb21f-20261207。

**已证明。** R1244 的完整原源进一步成为同一批原74阶标记上的三个函数 \(1/x,u/x,u^2/x\)。以下保留原角色、两个不同的 Taylor 指标、非整 \(\zeta\) 系数和两次整除算子；给出移动标记的真实相对传输，并在整个特征 \(p\) 向量扩张上求出
\[
 D^{p-1}(u^2/x)=-x^p(u/x^p+I/6)^2
                 -(Kx^p/18)(J(T)-J(1)).
\]
其中 \(I,J\) 是完整的有限 Laurent 多项式，不是选取的低阶近似。原函数的第一、第二 Witt 差分及实际二次 Taylor 进位也逐项保留。

根逐项核对三扭平移的三个 Fay 多项式、原相对 \(\mathscr S^2\)、仿射曲线二阶坐标变化、实际标记位移、\(\Psi\) 对两个算子的共轭、有限 Laurent 积分和两端极点。另在 \(p=11,17,23,29,41,47,59\) 的整环
\(\mathbf F_p[x,x^{-1},y,u]/(y^2-x^3-1)\)
内独立直接迭代导数，完整验证平方恒等式、第一 scalar primitive 和三阶截断的相对迭代。这些检验均通过，源见[可复核脚本](../scripts/check_native_flex_laurent_identities.js)，提交 185423626658687aa5f1a56268df41db57164790；检验不替代下面的全素数证明。

第二有限积分 \(J\)、两次整除作用后的整个原读值及其无穷不同素数非零仍须处理；本结果不宣称已完成课题。

## A. 原74阶标记与两个完整读值


Use $E:y^2=x^3+1$, $\eta=dx/(2y)$, $Du=-x$, and the two original character arrays $e_T=-w_j(T)^{-1}$, $j=1,3$, from [the complete Fay coefficient](../notes/2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md). Write $R=(0,1)$ and $T=X\pm R$ with $X=Q+D$ of order dividing $74$, $Q$ primitive at $37$ and $D\in E[2]\setminus\{O\}$. Set $c_X=e_{X+R}$. The original three-primary component gives $e_{X-R}=-c_X$. At each fixed $Q$ the three $c_{Q+D}$ sum to zero, since the dyadic factor is a nontrivial character on $\mathbf F_4^\times$ and the other factors are fixed. Write $\langle f\rangle(P)=\sum_X c_X f(P+X)$ including the canonical vector-extension lifts. All $X$ avoid $x=0$ and $y=0$. The scalar $L$ is the normalized, odd, fixed division logarithm of [the two native tests](../notes/2026-12-07-the-two-native-tests-and-both-remaining-vertical-coefficients-from-one-division-family.md).

## One fixed flex function in the entire marked family

Extend $R$ to the actual order-three section $(r,s)$ of the short curve $y^2=x^3+Ax+B$. On this family
$$
 L=-\tfrac13\sum_T e_T\log(x(P+T)-r)
   =-\tfrac14\sum_T e_T\log y(P+T)
   =-\tfrac13\langle\log g_R\rangle(P),\qquad
 g_R(P)=\frac{y-s-m(x-r)}{y+s+m(x-r)},\quad m=\frac{3r^2+A}{2s}.       \tag{1}
$$
For the first equality use $D\log(x-r)=u(P+R)+u(P-R)-2u(P)$, the slope addition law and $e_{X-R}=-e_{X+R}$. It gives $-3DL$ and the constant is zero by inversion at $O$. For the second, the divisors of $y$ and $x-r$ are respectively $\sum_{D\in E[2]}[D]-4[O]$ and $[R]+[-R]-2[O]$. The two primitive character relations therefore give zero divisor for the weighted difference $3\sum e_T\log y(P+T)-4\sum e_T\log(x(P+T)-r)$. More precisely expand the weights in an integral basis of the cyclotomic coefficient ring and take the product with each resulting integer exponent. Each product has trivial divisor, hence is constant. Evaluation at $O$ gives zero for the logarithm, using $e_{-T}=-e_T$ and $\log(-1)=0$. This argument works throughout the marked family. Finally, the quotient $(x(P+R)-r)/(x(P-R)-r)$ and $g_R$ have divisor $3[R]-3[-R]$. Their ratio is $-1$, as evaluation at $O$ shows using the opposite slopes of $x$ there after the shifts. The last formula has all the original constants. In the CM fibre $g_R=(y-1)/(y+1)$ and $D\log g_R=6/x$. The same fixed flex logarithm occurs in the [Coleman primitive on order-$74$ points](../notes/2026-12-07-the-complete-division-function-quotient-on-the-original-thirty-seven-marks.md).

For comparison with the multiplication-by-two description, the relative unit
$$
 r_2(P)=4y(P)^2(x(2P)-r)/(x(P)-r)^4
$$
has $\sum e_T\log r_2(P+T)=4L$. Indeed the term at $2(P+T)$ has zero original dyadic trace on each fibre, and the constant has zero total weight. This also gives $2L=\sum e_T\log(D(1/(x-r))(P+T))$.

## The actual first and second Serre derivatives

Take $\mathcal S$ on the moving family as in [formulas (14)–(16)](../notes/2026-12-07-a-divided-eisenstein-form-and-two-invariant-operators-on-one-fixed-deformation.md), and only then put $(A,B)=(0,1)$. At $R$, the canonical $u$ is zero by its cubic symmetry. The vector field gives $\mathcal Sr=\mathcal Ss=0$, $\mathcal S^2r=6$, $\mathcal S^2s=0$, $\mathcal Sm=3$ and $\mathcal S^2m=0$. Thus for $b=s+m(x-r)$ one has $b=1$, $\mathcal S b=3x$, $\mathcal S^2b=6\mathcal Sx$. Also $\mathcal S^2y=2(\mathcal Sy)(\mathcal Sx)/x$ at this fibre, by (14) on the whole family. Direct differentiation of $\log((y-b)/(y+b))$ gives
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
$\ell$ in the second row can be replaced, through the stated degree, by $Y+\alpha Y^q$. Indeed the two contributions from changing $z$ to $\ell$ are $\alpha(2p-1)[z^{2p-1}]g_Xv_X$ and $-\alpha\beta(p-1)[z^{p-1}]g_X$. These are precisely the two terms of the [strict mixed coefficient](../notes/2026-12-07-the-strict-mixed-wild-coefficient-and-two-digit-elliptic-faber-reciprocity.md). The first line retains the full double pole in $\beta^2$. Reduction follows the indicated whole coefficient in each line. If either readout is nonzero, the original sufficient criterion gives finite usual $\Sha(E_{37^j}/\mathbb Q)[p^\infty]$. The two different exponents and the weights $c_X$ remain. A square inside this marked sum does not give a sign or rule out cancellation.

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

## B. 相对二阶传输与完整有限积分


Use the [two original order-$74$ tests, (1)–(4)](../notes/2026-12-07-three-exact-kronecker-functions-on-the-original-order-seventy-four-marks.md). Thus $E:y^2=x^3+1$, $\eta=dx/(2y)$, $D=d/\eta$, $Du=-x$, $V=\partial_u$, and $X$ as a subscript below is an original order-$74$ mark with coefficient $c_X=e_{X+(0,1)}$. We use $p=6l-1>7$, $C=C_p$, $R=D^{p-2}x$ on the special fibre and $K=-C^{-1}$. In particular $DR=C^{-1}$. Formulas on the relative family or with the divided differential operator are taken over the integral ring before reduction.

## The fixed affine curve to base order two

Consider $y^2=x^3+tx+1$ with the actual flex $(r,s)$ deforming $(0,1)$, and put $m=(3r^2+t)/(2s)$, $z=x-r$, $b=s+mz$. Its tangent has triple contact, so $y^2-b^2=z^3$. The canonical extension coordinate at the flex is $-m/3$ by its doubling law. With $T=(y-b)/(y+b)$,
$$
                    f_t=\tfrac16D_t\log T=s/z+m/3 .
$$
For the computation use $r=t^2/12+O(t^3)$, $s=1+O(t^3)$ and $m=t/2+O(t^3)$ from the flex equations. In the affine coordinate ring modulo $t^3$, make the actual change of variables
$$
              x_0=z/b^{2/3},\qquad y_0=y/b,\qquad a=t/6 .
$$
The root of $b$ with constant coefficient $1$ is defined by its binomial polynomial. Thus $y_0^2=x_0^3+1$ exactly in that ring, and $T=(y_0-1)/(y_0+1)$. The change is invertible since it is the identity modulo $t$. With $\eta_0=dx_0/(2y_0)$ one has $\eta_0=x_0 f_t\eta_t$, as follows by differentiating $x_0$ along the fibre. Inverting $x_0=z(1+mz)^{-2/3}$ through $m^2$ gives $z=x_0+2m x_0^2/3+m^2 x_0^3/3$. Consequently
$$
       \eta_t=(1+a x_0)\eta_0,\qquad
       D_t=(1+a x_0)^{-1}D,\qquad
       f_t=(1+a x_0)^{-1}g,\quad g=1/x_0 .                       \tag{1}
$$
This is an affine trivialization; the second-kind differential $x_0\eta_0$ has a pole at $O$. Below $x,y$ without a subscript denote the fixed coordinates $x_0,y_0$ in (1).

The marking also moves. In this affine trivialization its displacement in the fixed elliptic logarithm is $a a_X-a^2 x_Xa_X$ modulo $a^3$, where $a_X$ is the canonical extension coordinate. Indeed $x_0=x_{\rm old}-t x_{\rm old}^2/3+t^2(5x_{\rm old}^3/36-1/12)$ and the [marked derivatives (13)–(15)](../notes/2026-12-07-a-divided-eisenstein-form-and-two-invariant-operators-on-one-fixed-deformation.md) give $x_0'(X)=y_X a_X/3$ and $x_0''(X)=x_X^2 a_X^2/6-x_X y_Xa_X/9$. Use $Dx=2y$ and $D^2x=6x^2$; here $y_X\ne0$.

On the fixed extension write $\Psi F(P,u)=F((P,u)+e)$ with formal horizontal log displacement $e$ defined by $e=a\,u((P,u)+e)$. Thus $e=au-a^2xu$, and scalar evaluation of $\Psi$ at $X$ is exactly evaluation at the moving mark above. Implicit differentiation gives $1+De=(1+a x(P+e))^{-1}$ and $Ve=a(1+De)$. In particular $\Psi D_tF=D\Psi F$ and $V\Psi F=aD\Psi F$ for a scalar $F$ from (1). With the original integral Hasse lift $H_*(t)=\kappa a\bmod a^3$, put $L_t=(D_t^p-H_*D_t)/p$ and $\widehat L=(D^p-\kappa V)/p$. The preceding identities give $\Psi L_tF=\widehat L\Psi F$, and the same equality holds on applying the operators a second time because $L_tF$ is scalar. All equalities take place coefficientwise in characteristic zero through degree two. Finally direct expansion gives $\Psi f_t=g+aD(ug)+a^2D^2(u^2g)/2$. Therefore the actual quadratic coefficient of the complete scalar operator on each moving mark is
$$
       [a^2]\big(L_t^2D_t^{p-3} f_t\big)(X(t))
              =\tfrac12\big(\widehat L^2D^{p-1}(u^2/x)\big)(X,a_X).
                                                                        \tag{2}
$$
The conversion back to the normalized $h_{3,j}$ uses the factors in the linked original test and the complete marked sum. The next computation gives the entire input to the two divided operators in (2).

## Compact Laurent formulas on the flex quotient

Work now in characteristic $p$ on the fixed curve and let
$$
 N=(p-2)/3,\qquad
 T=(y-1)/(y+1),\qquad P(T)=4^{-N}T^{-N}(1-T)^{2N}=x^{2-p}.
$$
Here $x^3=4T/(1-T)^2$ and $DT=6T/x$. Write $P=\sum a_nT^n$. Its constant is $K$: by the central coefficient this is $(-1)^N4^{-N}\binom{2N}{N}$ modulo $p$, or by the residue argument below. Define two Laurent polynomials of support $[-N,N]$,
$$
                  I(T)=\sum_{n\ne0}a_n T^n/n,\qquad
                  J(T)=\sum_{n\ne0}a_n T^n/n^2 .
$$
Every denominator is invertible; $I(1/T)=-I(T)$, $J(1/T)=J(T)$.

The complete function occurring on the right of (2), before applying the two divided operators, is
$$
 \boxed{\displaystyle
 D^{p-1}(u^2/x)=
       -x^p\big(u/x^p+I(T)/6\big)^2
       -\frac{K x^p}{18}\big(J(T)-J(1)\big).}                      \tag{3}
$$
To prove this, $g\eta=d\log T/6$ gives $C_{\rm Cart}(g\eta)=g\eta$ for the Cartier operator, so $D^{p-1}g=-g^p$ by the invariant differential frame on this supersingular curve. Since $D^p=KV$ on the fixed vector extension, write
$$
 D^{p-1}(ug)=-ug^p+V_1,\qquad
 D^{p-1}(u^2g)=-u^2g^p+2uV_1+V_0 .
$$
Applying $D$ gives $DV_1=K/x-x^{1-p}$ and $DV_0=2xV_1$, with $V_1,V_0$ scalar. Both have poles only at the flexes $\pm(0,1)$ and are regular at $O$. For $V_1$, the potentially order-$p$ term at a flex is precisely the separated $-ug^p$, by Leibniz' rule. The same reasoning using the terms with at least one derivative of $u$ bounds the scalar $V_0$ strictly below $p$ at each flex. At $O$ use the regular extension coordinate $u-(-x/y)^{-1}$: $ug$ and $u^2g$ are regular in this frame and the invariant derivation there is regular. Moreover $V_1$ is odd, regular at $O$ and zero there, so $uV_1$ is regular as well.

Let $\partial=T\,d/dT$. Then $6\partial V_1=K-P(T)$. Equivalently this equality of differentials follows directly even before choosing the scalar primitive. Its residues give $K=a_0$, and $V_1=-I/6$. For uniqueness the candidate has pole order at most $3N=p-2$ on the elliptic curve, and the difference is an everywhere-regular $p$th power since both inputs have pole order $<p$ at the two flexes. Oddness kills its constant. Write $V_0=x^p U$. The second equation becomes $3\partial U=P V_1$, and a particular solution is
$$
                U=-I^2/36-K(J(T)-J(1))/18 .
$$
The largest exponent one needs here is $2N<p$. This solution is zero at $T=1$ and its derivative has order at least $2N+1$ there, since $P$ has order $2N$ and $V_1(1)=0$. Thus $x^pU$ is regular at $O$ (indeed the order in $T-1$ is at least $2N+2$: the Laurent polynomial has denominator $T^{2N}$, and a possible undetected term of order $p$ cannot lower this bound). At a flex its pole order is at most $6N-p=p-4$. The remaining everywhere-regular $p$th-power difference is constant and is zero by the nontrivial cubic-unit character of $V_0$ and $x^pU$. This proves (3).

The constant $J(1)$ itself equals $-K\sum_{i=1}^N i^{-2}$. Indeed
$\sum_{n=-N}^N a_n/(s+n)=K s^{-1}\prod_{i=1}^N(1-s^2/i^2)^{-1}$
by partial fractions. Compare the coefficients of $s$. This identifies the constant used in the original normalization. The values $J(T_X)$, the square and both divided operators in (2) still occur on every marked point.

## Relative scalar reduction before the marked transport

The scalar reduction can also be checked entirely on (1). One has
$$
 C_{\rm Cart}(Rg\eta)=0,\qquad C_{\rm Cart}(R^2g\eta)=\mathfrak b_p\eta
$$
for some scalar $\mathfrak b_p\in\mathbf F_p$. Indeed $R$ vanishes at the two flexes, and $g$ has only simple poles there. At $O$ the pole of $Rg$ has order $p-2$, and the possible residue vanishes. For $R^2g$ the possible double pole after Cartier would use the exponent $-p-1$ before it, excluded by the cubic-unit action (the leading term of $R$ is $Y^{-p}$ and $g$ has exponent $2\bmod6$). Again the residue vanishes. The remaining holomorphic term for the first expression is excluded by its character. Apply the invariant Cartier formula and $DR=C^{-1}$ first to $Rg$ and then $R^2g$ to obtain
$$
 D^{p-2}g=-CRg^p,\qquad
 D^{p-3}g=-C^2(R^2g^p+\mathfrak b_p^p)/2.                                  \tag{4}
$$
In particular modulo a constant the latter is the marked Atiyah substitution of $-C^2u^2/(2x)$.

The relative frame in (1) gives $D(D_t^{p-2}f_t)=-g^p+a(Kg-xg^p)$ by the relative Cartier formula, since $f_t\eta_t=d\log T/6$ and the relative Frobenius target is independent of $a$ through degree two. It follows that
$$
 D_t^{p-2} f_t=-C R g^p+a V_1,\qquad
 D_t^{p-3} f_t=-C^2R^2g^p/2+a U_1+a^2 V_0/2+\text{base constants},   \tag{5}
$$
where $U_1$ is the scalar coefficient of $D^{p-2}(ug)=-C u Rg^p+U_1$; differentiation gives $D U_1=V_1-CxRg^p$. The displayed primitives are determined up to base constants: the poles at both flexes are $<p$, and each coefficient before base degree three has pole at $O$ of order $<2p$. For the latter bound expand (1): each of the at most two factors $ax$ beyond the ordinary iterates adds at most two to the pole bound, while each $D$ adds at most one. Any $p$th-power difference therefore has root with at most a simple pole at $O$ and no other poles, hence is constant. The first line is odd and has no such constant. Equations (2)–(5) retain the mark transport and the two divided operators. They do not determine the horizontal nonvanishing of either native readout.
## 原目标的准确接口

对 \(j=1,3\) 的两条固定原曲线，只要存在无穷不同的好惰性素数，使其中至少一条的上述原 \(h_{3,j}\) 或原 \(h_{p+2,j}\) 非零，则有限族抽屉原理给出某条固定秩至少二的曲线在无穷不同素数上整个通常 \(\Sha[p^\infty]\) 有限。这里没有从平方的形式推断正性，没有把逐项非零替换为原加权和非零，也没有在 \(\widehat L^2\) 前任意换提升。后续须继续求整个实际输入，或给其横向非零证明。

研究稿：[三个原函数](../notes/2026-12-07-three-exact-kronecker-functions-on-the-original-order-seventy-four-marks.md)；[完整有限二项式与相对传输](../notes/2026-12-07-a-finite-binomial-square-and-dilogarithm-for-the-true-flex-source.md)。
