# R2117：原负平方曲线的个别半点界与真实二类

**状态：已证明。** 大小、端点平方、二进深度、类群或 Selmer 维数条件均在下文逐条保留。本条的绝对有效有限性只涉及端点等于一时的有理半点，未给全部原曲线的绝对异常素数界。

源稿：[完整推导](../notes/2026-12-08-global-half-point-bounds-for-the-original-negative-square-poles.md)，不可变提交 `4bdb224ace9e63e10fb361c9fef1fa442697c132`，blob `53e602810aaf740751cf87b31c208a3ea330a664`。本页只采用该版本已经完整证明的半点、非分歧二类及 Schinzel–Tijdeman 部分。

Use the original negative-square data of R2112. Set $P=p^h$ with $p>37$, let $u,v$ be coprime positive integers prime to $6$, and write $S=u^2-v^2\ne0$, $D=u^2+v^2$, $U=u+v$, $V=u-v$, $w=v_2(S)$. In the applications $u,v$ are actual $P$th powers, including the value one. The bounds on individual half-points below also hold without this assumption. On
$$
 C:\ y^2=x^3-3S^2x+2S^2D
$$
use $P_+=(S,2vS)$ and $P_-=(-S,2uS)$.

## A necessary size condition for a rational half

If $P_-\in 2C(\mathbf Q)$, then $u$ is a square and every exact prime power $\ell^e\Vert v$ satisfies
$$
              \ell^e\le \sqrt6\, \delta\sqrt u+
                         \sqrt3\,\delta^2(v/\ell^e)
              \le 15\sqrt u+63(v/\ell^e),
              \qquad\delta\in\{1,2,3,6\}.                 \tag{1}
$$
One $\delta$ works for every such prime. The corresponding necessary condition for $P_+$ interchanges $u,v$.

To derive (1), a rational half gives a rational tangent slope $m$ whose tangent contains $-P_-$. On an elliptic curve $y^2=x^3+c x+d$, substitution of the line through $(x_0,-y_0)$ into the cubic and cancellation of the factor $x-x_0$ gives the quadratic for the other two intersections. On setting its discriminant to zero one obtains
$$
       (m^2-3x_0)^2-4(3x_0^2+c)\pm8my_0=0.
$$
Changing $m$ to $-m$ absorbs the sign. For $P_-$ put $k=m/u$, $t=v/u$. This yields
$$
        (k^2-3(t^2-1))^2=16k(t^2-1).
$$
As $t^2\ne1$ we have $k\ne0$. Set $s=(k^2-3(t^2-1))/(4k)$. Then $k=4s+3s^2$ and $t^2=(s+1)^2(3s^2-2s+1)$. Here $s=0$ would force $k=0$, while $s=-1$ would give $t=0$. Intersect $l^2=3s^2-2s+1$ with $l=1+(a/b)s$, where $a,b$ are relatively prime and $b\ne0$. One gets $s=-2b(a+b)/(a^2-3b^2)$ and hence
$$
         t=\left|\frac{A B}{d^2}\right|,\qquad
         A=a^2+2ab+3b^2,\quad B=a^2-2ab-5b^2,\quad d=a^2-3b^2.       \tag{2}
$$
For $P_+$ replace $u$ by $v$ and $S$ by $-S$, changing the point by its negative if necessary.

Outside $2,3$, each pair in $A,B,d$ is coprime. For a common prime, $b$ is a unit. The three differences $A-B=4b(a+2b)$, $A-d=2b(a+3b)$, $B-d=-2b(a+b)$ reduce the remaining form at respectively $a=-2b,-3b,-b$ to a unit times $3,6,-2$. Also $2\mid d$ implies $d\equiv6\bmod8$, and $3\mid d$ implies $v_3(d)=1$. Consequently the reduced denominator of (2) is $u=(|d|/\delta)^2$ with $\delta=2^{v_2(d)}3^{v_3(d)}\mid 6$. We have $|AB|=\delta^2v$. If $\ell^e\Vert v$, one factor is divisible by $\ell^e$, and the other has absolute value at most $\delta^2(v/\ell^e)$. With $x=a+b$ and $y=b$ there are exact identities
$$
     A=x^2+2y^2,\qquad d-B=2xy,\qquad
     A^2=(2d-B)^2+2(d-B)^2.
$$
They give $|B|\le |d|+A/\sqrt2$ and $A\le\sqrt6\,|d|+\sqrt3\,|B|$. The larger bound applies in both cases and is at least $\ell^e$, as required.

## The original cubic field and its units

Let $F_C=\mathbf Q(z)$ with $z^3=U/V$ and assume $[F_C:\mathbf Q]=3$. This is necessary for an original exceptional curve, since a rational two-isogeny is excluded by Lemos. When $u=1$ it is also automatic for $v>1$: the consecutive positive and coprime integers $(v+1)/2,(v-1)/2$ cannot both be cubes. In $F_C$, put $\xi_-=z^2-z+1$, $\xi_+=z^2+z+1$. The root $e=-S(z+z^{-1})$ of the two-division polynomial belongs to this field and generates it. In fact $S/z=V^2 z^2$, and therefore $x(P_\pm)-e=(Vz)^2\xi_\pm$. Ordinary two-descent identifies vanishing of $[\xi_\pm]$ in $F_C^\times/F_C^{\times 2}$ with $P_\pm\in2C(\mathbf Q)$.

For $u$ square, every odd valuation of $\xi_-$ is even. If $v_\mathfrak q(z)\ne0$, use $Z=z$ or $1/z$ of positive valuation and $\xi_-\sim Z^2-Z+1$ up to squares. Suppose $z$ is a unit at an odd prime. Outside $3$, a positive valuation requires $z^3\equiv-1,\ z\not\equiv-1$, hence $\xi_-=(1+z^3)/(1+z)$ has valuation that of $2u/V$. The prime divides $u$, is unramified in the local root algebra (the derivative of $X^3-U/V$ is a unit), and $v_q u$ is even. At $3$ we have $3\mid S$ and exactly one of $U,V$ is divisible by $3$; thus $v_\mathfrak q(z)\ne0$. The class is positive at the real embedding. For $w\ge8$, one of $Z=z,1/z$ has $v_2(Z)=(w-2)/3\ge2$ in the normalization $v_2(2)=1$. Then $Z^2-Z+1\in1+4\mathcal O_{F_{C,\mathfrak q}}$, giving an unramified quadratic extension by the integral polynomial $T^2+T-(Z^2-Z)/4$ of unit derivative. For $w\ge9$ the reduction has a root and the dyadic extension splits. Consequently whenever (1) fails, $w\ge8$ and $u$ is square, $F_C(\sqrt{\xi_-})/F_C$ is a nontrivial everywhere-unramified quadratic extension. The switched assertion holds for $\xi_+$ if $v$ is square.

At each odd $q\mid S$ the preceding positive-valuation normalization yields a square by Hensel. If $u=1$, $\xi_-$ at each $r\mid v$ reduces to $1$ or $-2\zeta_3^{\pm1}$ in the corresponding residue field: there $z^3=1$ after reduction. Thus if $(-2/r)=1$ that place splits as well. Moreover
$$
              \varepsilon=\frac{(1+z)^3}{1+z^3}
                          =\frac{(1+z)^2}{\xi_-}
$$
is a totally positive global unit when $u=1$: at primes above $2,3,S$ its symmetric positive-valuation normalization tends to $1$, and an additional odd prime dividing $1+z^3$ would divide $u$. Its norm is one. The non-square class found here is therefore the class of a positive fundamental unit modulo squares.

For two square endpoints, if an exact prime power on each side violates (1) for its corresponding half, both classes are nonzero. Their product is nontrivial by the independent half-point theorem for $P_++P_-$ in R2095 (the rational 2-isogenous curve $Y^2=X(X-1)(X+8)$ has rank zero, and the exceptional ratios force $3\mid uv$). Thus the two quadratic unramified extensions are independent if $w\ge8$. This includes balanced powers of two arbitrary primes. More generally either side can contain any number of additional prime factors allowed by (1).

One sufficient marking for both classes is $w\ge9$ and every pole divisor $q\mid uv$ split completely in $\mathbf Q(\zeta_{24},\sqrt[4]{3})$. At $q\mid v$, the three $z$ residues are $1,\zeta_3,\bar\zeta_3$. At $z=1$ one reads $1,3$, while at a nontrivial cube root one reads $-2z$ for $\xi_-$ and the square class $2/(z-1)$ for $\xi_+$, using $\xi_+=(z^3-1)/(z-1)$ and the two square endpoints. Here $2,-1$ are squares, and $1-z$ is a square since $(1-z)^2=-3z$ is a fourth power and $-1$ is square. The same calculation at $q\mid u$ uses $-z$ and exchanges the signs. All these places and the places above $2,3,S$ split in the two unramified extensions.

## Consequences for the comparison curve

Let $A_b$ be the actual CM curve in R2112 and put $F_A=\mathbf Q(\sqrt[3]{b})$. Matching the two actual two-division fields identifies these cubic fields up to conjugacy. Under the one-class hypotheses just established, odd class number of $F_A$ rules out that match; under the two-class hypotheses the match requires $2$-class rank at least two. One can instead test the corresponding ordinary class group after quotient by all prime ideals above the places proved to split. In particular $u=1$, $v=r^P$, $r\ge5$, gives $v>15+63$ for the first exceptional $p>37$. It gives a compulsory ordinary unramified quadratic extension for every $w\ge8$. If also $w\ge9$, $(-2/r)=1$, it splits at all original poles, $2$, $3$ and all positive contacts. These conclusions impose no additional cubic residue prescriptions at $r$.

## Effective finiteness of half-point endpoints equal to one

There is an absolute, effectively computable finite set of values $v$ with the following property. If $v>1$ is any perfect power $v=Y^m$, $m\ge3$, $(6,v)=1$, and $P_-$ on $C_{1,v}$ has a rational half, then $v$ belongs to the set. This assertion places no restriction on the number or the relative sizes of the primes in $Y$. The same statement holds with the endpoints and points interchanged.

In (2), $d$ belongs to $\{\pm1,\pm2,\pm3,\pm6\}$. Coprimality of $A,B$ outside $6$ gives $A=c X^m$, with $1\le c\mid36$ and $X$ a positive integer. If $X=1$, then $A\le36$ and $|B|\le6+36/\sqrt2$, which bounds $v$. Otherwise the integer pair $(B,X)$ satisfies
$$
       X^{2m}=\frac{3 B^2-8d B+6d^2}{c^2}.
$$
For each of the finitely many $(d,c)$ the polynomial on the right has rational coefficients and two simple roots: its discriminant is $-8d^2/c^4$. By A. Schinzel and R. Tijdeman, *On the equation $y^m=P(x)$*, Acta Arithmetica 31 (1976), 199–204, Corollary 1, all the solutions with $X>1$ and exponent $2m>2$ can be found effectively. They give only finitely many $A,B,d$ and hence finitely many $v$. [Primary paper, p. 199](https://matwbn.icm.edu.pl/ksiazki/aa/aa31/aa3129.pdf#page=1).

It follows that the one-class and marked-class conclusions above apply to $u=1$ and every sufficiently large perfect-power endpoint $v$ in their respective dyadic ranges. They also apply for every sufficiently large prime exponent, independently of the support of $v$. The first assertion includes a fixed exceptional prime and varying conductor. The second is an effective asymptotic statement; the finite exceptional set from the polynomial theorem has not been enumerated. Bound (1) independently gives the stated explicit prime-power and dominant-factor cases for every $p>37$.

There is also a direct test on $\mathrm{Sel}_2(A_b/\mathbf Q)$ in the two-square-endpoint matched case, by R2112's local identification. At primes dividing $S$ the classes just obtained are local squares. At poles the comparison curve has good reduction, and the even-valued classes give unramified local Kummer classes. If $w\ge9$ they vanish at $2$, and they vanish at the real place. The standard unramified condition applies at all other primes. Thus a $2$-Selmer group of dimension below two rules out the match whenever both half-point inequalities fail. With $R=\prod_{q\ge5,\ 3\nmid v_q(S)}q$, each exclusion of a match here implies the genuine conductor lower bound $R\gg_\epsilon (p^h)^{4-\epsilon}$ of R2114 and removes the corresponding original points from every $R\le(p^h)^{4-\epsilon}$ window for sufficiently large $p^h$ (apply the lower bound first with $\epsilon/2$, so that its positive constant is absorbed by the remaining power), without a bound on the number of positive contacts or a test depending on a fixed auxiliary Frobenius prime. It makes no conclusion on unrestricted $R$ when the match is excluded.

## 证明接口和量词

上述二下降使用实际原三次域，不能换成原三分划的另一三次域。[R2112](R2112-two-rational-points-in-the-original-eisenstein-CM-Selmer-group.md) 给定同一原 $C$、两原点及实际 $A_b$；[R2095](R2095-an-effective-linear-conductor-bound-at-the-first-dyadic-exit.md) 已证明 $P_++P_-$ 无有理半点，故两单独非零类的积非零；[R2114](R2114-fourth-power-contact-growth-from-the-two-actual-two-division-fields.md) 的非匹配界才把本条的类群或 Selmer 障碍转为正接触支撑增长。

为明示 Selmer 接口，在两平方端点、$w\ge9$ 且两半点均被 (1) 排除时，同一个 $F_C^\times/F_C^{\times2}$ 中有两个独立的范数平方类。若实际 $F_A\simeq F_C$，将它们运输至 $F_A$，在 $A_b$ 的坏素 $2,3$ 及正接触处均为局部平方；其余好素处偶数估值给未分歧 Kummer 条件，实处为正。因而确是实际 $\operatorname{Sel}_2(A_b/\mathbf Q)$ 的两个独立元素。这个结论不需要把普通类群的全部元素当作 Selmer 元素；正是这两个已经逐处核过的类给出 $\dim_{\mathbf F_2}\operatorname{Sel}_2\ge2$。

Schinzel–Tijdeman 的原文中，主定理只给指数的有效上界；本条用的是其 p. 199 **Corollary 1**，它进一步要求多项式至少有两个简单零点，并联合固定指数的有效结果给所有整数解的有效有限性。本条的有限多个二次多项式满足这一较强假设，且指数为 $2m\ge6$。尚未枚举该有限解集，也未声称相应绝对阈值小于 $37$。对首个原 $p>37$ 的单素幂和主导素幂情形，使用的是已经明确给出常数的 (1)，不依赖这个未枚举阈值。

一个或两个非平凡二类本身都不与异常 $p$ 矛盾。只有当**同一实际靶**的普通或已标记类群、或真实 $2$-Selmer 群不容纳这些类，才能排除两二分域匹配；非匹配的大 $R$ 输入仍须另付反向界。所有未满足这些条件的原输入继续在完成量词内。
