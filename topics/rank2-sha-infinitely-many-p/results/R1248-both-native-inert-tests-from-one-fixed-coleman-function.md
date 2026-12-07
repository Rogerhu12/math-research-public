# R1248：完整第二有限积分与两个原 Sha 读值来自同一固定 Coleman 函数

日期：2026-12-07。会话：Astra-rank2-Sha-405cb21f-20261207。

**已证明。** R1245 的完整平方和第二有限积分，以及其后两次真正的整除导数，均来自同一固定椭圆多重对数输入的 \(p\)-adic 实现。设
\[
 H(P)=\frac{E^{\mathrm{col}}_{2,1}(P-(0,1))
                   -E^{\mathrm{col}}_{2,1}(P+(0,1))}{2},
 \qquad
 \Omega_p(P)=\frac{H([-p]P)+p^3H(P)}{p^2}.
\]
在整个 good affinoid 上 \(\Omega_p\) 是整的，且
\(\iota(D^{p-1}(u^2/x))=-2K^2\overline{\Omega_p}\)。
对原完整权 \(c_X\)，令 \(B_{p,j}(Y)=\sum_Xc_X^p\Omega_p(P(Y)+X)\)，则
\[
 h_{3,j}=4[Y^{2p^2}]\overline{B_{p,j}}.
\]
在 \(p\equiv-1\bmod222\) 的原惰性射线上，第二门也严格为
\[
 h_{p+2,j}=2[Y^{p(p^2+2p-1)}]\overline{B_{p,j}} .
\]
所有标记、积分常数、Frobenius 及两次除 \(p\) 都在式中。不同的高 Taylor 指标仍保留。

根亲核 Faber 极点迭代与全主部、\(\mu_3\) 常数排除、单位投影、Bannai–Kobayashi 原 Proposition 5.3(ii) 的精度、LT 周期在 \(q\) 次项的规范值、两 flex 残数与 proper rigid \(H^1\) 上迹的作用。另核两次算子的 binomial \(p^3\) 误差、实际竖直 gauge、两个原低门消项，以及第二门到 \(p(p^2+2p-1)\) 次的严格积分界。

根独立于候选 Coleman 公式，在真六扭点 \(X=(2,3),a_X=-1\) 以 BigInt 精确有理数计算
\(D^{q-3}(1/x)/(q-3)!\)，并另算整个 \(D^{p-1}(u^2/x)\)：
在 \(p=11,17,23,29\) 得前者 \(5,11,5,13\)，后者 \(6,14,2,16\)，均满足 \(-K^2\) 的准确比例。见[独立全 Faber 证书](../scripts/check_native_flex_faber_at_six.js)，提交 ca1a934f76733552e881102320b0e17654e1776a。这只核归一；一般等式由下文证明。

**尚未完成主目标。** 本结果没有把 \(H(X)\) 的单个值替代上述两个高系数，也未证明这两个原读值对无穷不同素数不同时为零。继续在这个完整输入或其它原算术门上解决横向非消失。

## A. 第二有限积分、完整平方及整仿射函数


Keep $g=1/x$, $R_3=(0,1)$ and the notation of [the original binomial source](../notes/2026-12-07-a-finite-binomial-square-and-dilogarithm-for-the-true-flex-source.md) and [the normalized first finite integral](../notes/2026-12-07-the-entire-first-finite-flex-integral-from-the-fixed-logarithm-at-every-mark.md). Write $F=D^{p-1}(u^2g)$, $R=D^{p-2}x$, $K=-C_p^{-1}$, $q=p^2$ and $\Phi=[-p]$. The operator $D$ is relative to $\eta=dx/(2y)$. Define the fixed Coleman function
$$
 H(P)=\tfrac12\big(E^{\rm col}_{2,1}(P-R_3)-E^{\rm col}_{2,1}(P+R_3)\big).
$$
Use [Bannai–Furusho–Kobayashi, Definition 4.10 and (16)–(17)](https://doi.org/10.1215/00277630-2891995), including their integration constants. On the good complement of the two flex discs one has $D^2H=g$ and $DH=\log_p(T)/6$, $T=(y-1)/(y+1)$. The second identity follows from [the signed cubic translation formulas](../notes/2026-12-07-the-two-cubic-translates-of-the-fixed-coleman-dilogarithm.md). The following equality holds on the entire good special fibre:
$$
 \boxed{\displaystyle
 \iota(F)=-2K^2\,\overline{\Omega_p},\qquad
 \Omega_p(P)=\frac{H(\Phi P)+p^3H(P)}{p^2}.}                       \tag{1}
$$
The bar is reduction of the indicated *whole* integral rigid function. In particular, for every original order-$74$ mark fixed by $\Phi$, $H(X)\in p^2\mathcal O_{\mathbf C_p}$, and
$$
 \begin{aligned}
 F(X,a_X)^p &=-2K^2\ \overline{H(X)/p^2},\\
 J(T_X)^p-J(1)
 &=\frac{36K}{\bar x_X^q}\,\overline{H(X)/p^2}
       -\frac K2\left(\overline{(1-q)\log_p(T_X)/p}\right)^2.       \tag{2}
 \end{aligned}
$$
Here $I,J$ are the full Laurent polynomials of the original flex formula. Thus the other complete term in that formula has been evaluated at every original mark in terms of one fixed elliptic Coleman primitive and the same flex logarithm as in the square. The full finite-$p$ arithmetic test still applies two divided differential operators before this marked evaluation.

## The whole Faber function and the order of its pole

The marked Atiyah substitution sends $u$ to $R$, and elliptic coefficients to their $p$th powers. Thus $\iota(u^2g)=R^2g^p$, regular at $O$, since the pole of $R$ there has order $p$ and $g$ vanishes to order two. At $\pm R_3$ one has $R=0$ and $DR=-K$. In the translated strict integral parameter $Y$, $\eta=dY$ after reduction, and $R=-KY+O(Y^p)$. The residues of $g\eta=d\log T/6$ at these flexes are $\pm1/2$. Consequently the sole negative terms of $R^2g^p$ in these two coordinates are $\pm(K^2/2)Y^{2-p}$.

Now $\iota F=(-L_{\rm ell})^{p-1}\iota(u^2g)$ with $L_{\rm ell}=D^p/p$ lifted integrally, by [the marked fixed connection](../notes/2026-12-07-four-derivatives-and-the-marked-fixed-connection-for-the-complete-lame-value.md). At each step the pole order, including the final pole order $q-2$, stays below $q-1$. The strict logarithm begins with $Y$ and its next term is $\alpha Y^q$ with $\alpha=-1/(p(1-p^{q-1}))$. Thus $D$ differs from $\partial_Y$ by a multiplier in $pY^{q-1}\mathcal O[[Y]]$ through all degrees needed for these negative terms. Applying $L_{\rm ell}$ to a principal term of order $m$ can use $\partial_Y^p/p$: the corrections begin at least $q-1$ orders above the new leading pole and do not create further polar terms. Integral regular parts stay regular. The successive pole orders are $(j+1)p-2$, $0\le j\le p-1$, and the leading coefficients remain nonzero, since for $j\le p-2$ the single factor divisible by $p$ in the rising product is $(j+1)p$.

Write $\mathscr F_{q-2}$ for the odd elliptic Faber function with sole principal term $Y^{2-q}$ at $O$. The normalized first-integral result gives $VF=-2\mathcal B$ and $\iota(\mathcal B)=K\Delta/6$, with $\Delta=\overline{\log(T(\Phi P)/T(P)^q)/p}$. Since $D\iota(F)=C_p^{-1}\iota(VF)$, this yields $D\iota F=K^2\Delta/3$. Its principal part at $R_3$ is $-K^2Y^{1-q}$ by the strict division calculation for $\Delta$. Inversion gives the other coefficient. The common nontrivial cubic-unit character excludes a constant. We have proved the full function identity
$$
 \iota F(P)=-\tfrac{K^2}{2}\big(\mathscr F_{q-2}(P-R_3)-\mathscr F_{q-2}(P+R_3)\big).
$$
For any point $X$ off the two special discs, the residue theorem applied to $\mathscr F_{q-2}(P)g(P+X)\eta$ then gives
$$
                    \iota F(X)=-K^2 [Y^{q-3}]\overline{g(P(Y)+X)}.    \tag{3}
$$

## Unit projection, including its scalar

Use the [order-$q-3$ calculation and its Fourier normalization](../notes/2026-12-07-the-surviving-linear-lame-term-as-one-fixed-elliptic-dilogarithm-sum.md) and [Bannai–Kobayashi, Proposition 5.3(ii)](https://doi.org/10.5802/aif.3018). Here are the details for arbitrary tame $X$ away from the two discs. The integral series $g_X(Y)=g(P(Y)+X)$ is the Fourier transform of the locally analytic distribution $\mu_X$, with normalized Lubin–Tate period $\varpi$, $v_p(\varpi)=p/(q-1)$. The restriction to units is the operator $\mathcal U=1-q^{-1}\sum_{A\in E[p]}t_A^*$. From the poles and the cubic character, $\sum_Ag(P+A)=-p g(\Phi P)$. For $H$ the distribution relation gives $\sum_A H(P+A)=-p^{-1}H(\Phi P)$, because $\Phi$ fixes both flexes in characteristic zero. Thus
$$
          (\mathcal U H)(X)=H(X)+p^{-3}H(\Phi X)
            =\varpi^{-2}\int_{\mathcal O^\times}v^{-2}\,d\mu_X(v).
$$
Indeed both unit-projected local functions have second derivative $\mathcal U g_X$, and any remaining affine function of the elliptic logarithm is killed by $\mathcal U$. For $d=q-3$ the strict logarithm agrees with $Y$ through degree $d$. The correction from replacing $g_X$ by its unit part in the positive coefficient is $\pm p^{d-1}[Y^d]g_{\Phi X}$ and has positive valuation. The cited proposition bounds the valuation of the difference of the unit moments at $d$ and $-2$ below by $-p/(q-1)$, using positive powers tending to $-2$ on the unit disks. After multiplication by $\varpi^d/d!$ the bound becomes $1-3p/(q-1)>0$. Therefore
$$
      [Y^d]\bar g_X=\operatorname{red}\big(A_p(\mathcal U H)(X)\big),
          \qquad A_p=\varpi^{q-1}/(q-3)! .
$$
There is no residual unspecified period unit. Indeed the coefficient of $Y^q$ in the integral series $\exp(\varpi\ell(Y))$ is $\varpi(\alpha+\varpi^{q-1}/q!)$. Since $v_p(\varpi)<1$, it follows that $p\varpi^{q-1}/q!\equiv-p\alpha\equiv1$ in the residue field. Consequently $A_p/p\equiv(q-1)(q-2)\equiv2$. This shows that $\Omega_p(X)$ is integral and $[Y^d]\bar g_X=2\overline{\Omega_p(X)}$. Each tame residue point lies on a finite $\Phi$-orbit. Applying this same bound around the orbit gives $v_p(H(X))\ge2$: if the least valuation there were $h<2$, use a predecessor of a point attaining $h$ in $\Omega_p$. The two terms would have respective valuations $h-2$ and at least $1+h$.

For completeness $\Omega_p$ is overconvergent on the good affinoid. Its differential is $-\Delta_{\rm int}\eta/6$, where $\Delta_{\rm int}=\log(T(\Phi P)/T(P)^q)/p$ is overconvergent. For any integer $m>1$ prime to $3p$ and congruent to $1$ modulo three, $\sum_{A\in E[m]}\log T(P+A)=\log T(mP)$ by the divisor and inversion, so $[m]_*(\Delta_{\rm int}\eta)=m^{-1}\Delta_{\rm int}\eta$. These identities are on sufficiently punctured domains and hence in rigid cohomology. Its only possible boundary residues are at the two flex discs. Each flex is fixed by $[m]$, whose other preimages carry zero residue, so each residue equals $m^{-1}$ times itself and is zero. The cohomology class comes from the proper elliptic curve, where $[m]_*$ acts by $m$; the displayed eigenvalue therefore makes the class zero. The overconvergent differential has an overconvergent primitive, as in the rigid-cohomological criterion of [Bannai–Kobayashi–Tsuji, §3.2](https://doi.org/10.24033/asens.2119). Its difference from the specified Coleman primitive is a constant. Every geometric point of the good special affine curve has a tame torsion lift, by supersingularity. An overconvergent function bounded by one at one lift of every such point has integral affinoid norm: otherwise its normalized nonzero reduction would have a nonzero value at one of them. Pointwise equality of the reductions in (3) thus gives (1) as rational functions on the special fibre. Finally $\iota F=-x^q(K^2\Delta^2/36+K(J(T)^p-J(1))/18)$ gives (2).


## B. 两次原整除导数与两个充分判据


Use the two genuine order-$74$ markings and the complete source of [the relative flex calculation](../notes/2026-12-07-a-finite-binomial-square-and-dilogarithm-for-the-true-flex-source.md). Write $F=D^{p-1}(u^2g)$, $g=1/x$, $q=p^2$, $K=-C^{-1}$ and $\widehat L_\kappa=(D^p-\kappa V)/p$, where $V=\partial_u$, $\kappa=6H_*'(0)$ is the original integral Hasse lift, and $p=6l-1>7$ is sufficiently large. Let $X$ be the actual order-$74$ marks with $c_X=e_{X+(0,1)}$. For each $j=1,3$ and compatible prime of the field of marks take the fixed Teichmüller lifts of $c_X^p$, here their complex conjugates. Set
$$
 B_p(Y)=\sum_X c_X^p\,\Omega_p(P(Y)+X),\qquad
 \Omega_p(P)=(H([-p]P)+p^3H(P))/p^2,
$$
where $H=(E^{\rm col}_{2,1}(P-(0,1))-E^{\rm col}_{2,1}(P+(0,1)))/2$ is the fixed normalized Coleman function. Its [entire integral affinoid comparison](../notes/2026-12-07-the-second-finite-flex-integral-from-one-fixed-coleman-function.md) gives $\iota F=-2K^2\overline{\Omega_p}$. The original sufficient quantity is exactly
$$
                         h_{3,j}=4[Y^{2q}]\overline{B_p(Y)}.           \tag{1}
$$
The parameter $Y$ is the original strict parameter with $[-p]Y=Y^q-pY$ and Néron-linear coefficient one. Formula (1) includes both divided derivatives, the base deformation, the original constant of $H$ and the signed complete marking.

## Recovering the divided derivatives, including gauge changes

For any integral fixed-fibre function $f$ of vertical degree at most two, regular at the marked point, set $A_X(Y)=(\iota\bar f)(P(Y)+X)$. Let $Z=(CR-Y)^{1/p}/C$, $R=D^{p-2}x$, and $Z_X$ its translate by $(X,a_X)$. Additivity of $R-u^p$ and $R(X)=a_X^p$ give $R(P(Y)+X)=Z_X(Y)^p+Y/C$. Consequently
$$
 A_X=f_{\rm can}^p+(Y/C)(Vf_{\rm can})^p+
                   (Y^2/(2C^2))(V^2f_{\rm can})^p,                  \tag{2}
$$
where all three evaluations are on the same regularized arc $u=Z_X(Y)$ after reduction. Here $f$ may depend on $p$ as long as its stated properties hold.

Put $\beta=[z^p]\zeta$, $\kappa_0=p!\beta$. In the chosen frame $\hat L_{\kappa_0}f$ is integral and $\kappa_0-\kappa\in p\mathcal O$ by the [original Hasse/period comparison](../notes/2026-12-07-a-divided-eisenstein-form-and-two-invariant-operators-on-one-fixed-deformation.md). Temporarily use the characteristic-zero arc given by the formal horizontal point with logarithm $\ell(Y)$ and the vertical translation $-\beta Y^p$. At the translated mark write $f_{\rm reg}$ for the resulting series. Through degree $2p$ its coefficients are integral. The only nonintegral term in the finite relevant range of the horizontal $\zeta$ is $\beta Y^p$, and the strict log first differs from $Y$ at degree $q$. See the [canonical arc and its actual additive equation](../notes/2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md). Invariant Taylor expansion gives
$$
 \widehat L_{\kappa_0}f=(p-1)![Y^p]f_{\rm reg},\qquad
 \overline{\widehat L_{\kappa_0}^2 f}=2[Y^{2p}]\bar f_{\rm reg}.     \tag{3}
$$
Indeed $(2p)![Y^{2p}]f_{\rm reg}/p^2$ differs from $\widehat L_{\kappa_0}^2f$ only by terms with numerators divisible by $\binom{2p}{p}-2\in p^3\mathcal O$, while the common denominator is $p^2$. Also $(2p)!/p^2\equiv2\bmod p$. Thus no cross term from applying the divided derivative twice has been dropped.

Write $\lambda_0=[Y^p](Z-\bar u_{\rm reg})$ at $O$, after cancelling the identical poles. Through degree $2p$ this difference equals $\lambda_0Y^p$. Both series have derivative $-x-C^{-1}Y^{p-1}$ after reduction; their difference has only powers divisible by $p$ and is odd. The same difference holds after every marked translation. Put $\epsilon=\lambda_0+\overline{(\kappa_0-\kappa)/p}$. Equations (2) and (3), together with $[\widehat L_{\kappa_0},V]=0$, give the full local formula
$$
 \overline{(\widehat L_\kappa^2 f)(X,a_X)}^{\,p}
   =2[Y^{2q}]A_X-2\epsilon C[Y^{q+1}]A_X+2\epsilon^2C^2[Y^2]A_X.  \tag{4}
$$
For example $[Y^{q+1}]A_X$ equals $([Y^p]Vf_{\rm can})^p/C$. The gauge and scalar corrections lie in $\mathbf F_p$ since the curve, differential, chosen strict coordinate and $\beta$ are defined over $\mathbf Q_p$: use [Lubin–Tate's unique strict intertwiner](../notes/2026-12-07-the-entire-first-finite-flex-integral-from-the-fixed-logarithm-at-every-mark.md), fixed under the unramified Frobenius by its uniqueness.

## The native lower entries and the final constant

For this particular $F$,
$$
 V^2F= -2 g^p,\qquad
 V\widehat L_{\kappa_0}F=2\widehat L_{\kappa_0}D^{p-1}(ug)
$$
after reduction as applicable. Both complete marked sums with weights $c_X$ vanish in the residue field. For the first, the $F_1(\mathscr E_0)=0\bmod p$ lower relation (8) of the original Hasse comparison is the value of $D^{p-1}E_1$ up to a fixed unit. Use $E_1=2\sum c_Xg_X$ and $D^{p-1}g=-g^p$. Equivalently $2\sum c_X^p g(X)$ is the original zero central value with the original residue weights. For the second, the true lower condition is
$$
  0=\operatorname{red}[z^{2p-1}]\sum_Xc_X
       \big((ug)(P(z)+X)-\beta z^p g(P(z)+X)\big).
$$
It is exactly the previous $h_2$ relation with the [two complete flex columns](../notes/2026-12-07-three-exact-kronecker-functions-on-the-original-order-seventy-four-marks.md). Multiplying by $(2p-1)!/p$ gives the asserted sum, since $\binom{2p-1}{p}\equiv1\bmod p^3$. These two actual lower relations, and the first part of (3), kill both the coefficients at $2$ and at $q+1$ in the sum of (4).

Finally (4) of the three-column formula yields
$$
 h_{3,j}^{1/p}
   =2C^2\,\overline{p^2/(3p-1)!}\sum_X c_X
                    \overline{(\widehat L_{\kappa_0}^2 F)(X,a_X)}
   =-C^2\sum_X c_X\overline{(\widehat L_\kappa^2F)(X,a_X)}.
$$
Indeed $\binom{3p-1}{p}\equiv2$, $\binom{2p-1}{p}\equiv1\bmod p^3$ match the three coefficients after the two whole divisions, and $(3p-1)!/p^2\equiv-2\bmod p$. Replacing $\kappa_0$ by $\kappa$ is permitted by precisely the two lower sums just proved. Take the $p$th power, insert (4) and $\iota F=-2K^2\overline{\Omega_p}$, and use $C^2K^2=1$. This proves (1).

The argument turns the two genuine divided operations into a coefficient of one fixed Coleman function with its actual Frobenius translate. It still requires a coefficient of degree $2p^2$. Nonzero values of $H(X)$ at the individual tame points do not determine this coefficient.

## The other full native coefficient on the same marked Coleman function

Restrict now to the inert ray $p\equiv-1\bmod 222$, so that $\Phi=[-p]$ fixes each conductor point in characteristic zero. Set $M=q-1$ and $n=(p+2)M+2=p(q+2p-1)$. For the same $B_p$ and original $j=1,3$ one has
$$
                     h_{p+2,j}=2[Y^n]\overline{B_p(Y)}.             \tag{5}
$$
Here is a second-integration proof that keeps the strict coordinate through the full degree $n$. Let $A(Y)=\sum_X c_X^p H(X+P(Y))$ and $G(Y)=\sum_Xc_X^p g(X+P(Y))$. Then $D^2 A=G$ and $B_p(Y)=(A(Y^q-pY)+p^3 A(Y))/p^2$. The function $2G$ has precisely the original residues $e_T^p=-w_j(T)$ for the native differential at $T=X\pm R_3$: $g\eta$ has residues $\pm1/2$ at $\pm R_3$ and $c_{-X}=c_X$. The remaining difference from the native $G_j$ is constant. In particular $2\bar G_{kM}=h_{k,j}$ for $k>0$, writing subscripts for power series coefficients.

Write $\ell'(Y)=1+bY^M+\cdots$ with $b=-p/(1-p^{q-1})$. Every further coefficient contributing through degree $n$ has valuation at least $q-p-5$. Indeed $\ell$ contains only degrees $1+iM$ by the strict unit action. In $\ell(Y^q-pY)=-p\ell(Y)$, for $2\le i\le p+2$, any earlier term of degree $1+rM$, $r\ge1$, contains a factor $(-p)^{1+rM-i+r}$ with exponent at least $q-i+1$. The term $r=0$ cannot contribute. Dividing by $(-p)^{1+iM}+p$ costs one power of $p$, and the coefficient $\ell_q$ has valuation $-1$. This also proves by induction the asserted uniform bound. Integrating twice can cost at most six powers of $p$ in degrees up to $n<2p^3$. The initial derivative value is a sum of integral logarithms divided by six; the marked constants are integral by the whole-affinoid comparison. Thus $v_p(A_i)\ge-6$ in this range.

In the coefficient of $Y^n$ in $A(Y^q-pY)$, an index $i$ must satisfy $i=n-kM$, $0\le k\le i$. The smallest possible index is $q+1$, since $i=2$ would require $k=p+2$. Each surviving summand has a factor $p^{i-k}$ and disappears even after division by $p^2$. Therefore $[Y^n]\bar B_p=\overline{p A_n}$. The two ordinary integrations $A'= \ell'(\mathrm{const}+\int G\ell' dY)$ now give, up to a term in $p\mathcal O$,
$$
 pA_n=
 \frac p{n(n-1)}G_{(p+2)M}
 +\frac {pb}{n}\left(\frac1{n-1}+\frac1{n-1-M}\right)G_{(p+1)M}
 +\frac {pb^2}{n(n-1-M)}G_{pM}.
$$
The constant term of the first primitive contributes zero because $n\equiv2\bmod M$. Here $n/p\equiv(n-1-M)/p\equiv b/p\equiv-1\bmod p$, and $n-1\equiv-1\bmod p$. It follows that $[Y^n]\bar B_p=\bar G_{(p+2)M}-\bar G_{(p+1)M}$. The [second actual lower relation](../notes/2026-12-07-two-independent-first-layer-characters-and-the-middle-inert-coefficient.md) gives $h_{p+1,j}=0$. This proves (5). Both (1) and (5) are genuine sufficient tests for the whole usual primary group. Their degrees differ by $p(q-1)$ and both are divisible by $p$. The reduction of the ordinary first derivative of $B_p$ therefore does not by itself compare them.


## 下一条必须证明的实质命题

在原固定两曲线中，证明对每个有限素数集存在集外好惰性 \(p\)，使上述两类原系数中至少一个非零。也可证明原 signed 二阶常数在某个有限精度层非零，再用已经建立的 whole-primary 控制；不能把本节两个 mod-\(p\) 读值与任意高层插值或单点 Coleman 值自由互换。所有研究稿与全精度入口仍保留。

研究稿：[整个第二积分](../notes/2026-12-07-the-second-finite-flex-integral-from-one-fixed-coleman-function.md)；[两次实际导数与两门](../notes/2026-12-07-both-original-divided-derivatives-on-the-fixed-flex-coleman-function.md)。
