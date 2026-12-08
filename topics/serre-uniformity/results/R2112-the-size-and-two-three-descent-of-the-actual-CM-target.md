# R2112 应用补充：同一 CM 靶的大小、二三下降与有条件的原曲线排除

**状态：已证明。** 本页从原曲线的同一 $p^h$ 比较靶出发；所有支撑大小、极点数、剩余和类群条件均属于结论的假设。§3 单活动素的原曲线覆盖已由既有 R2114/Bennett–Vatsal–Yazdani 排除，此处保留其局部计算和显式常数作后续下降的组成部分，不另计新覆盖。§7保留独立的解析秩判定及Reg/Sha下界；原先依赖未支付Wan–Xiang–Xu预印本的rank1实数大小排除已移回open，不计已证明覆盖。

来源全文：ce930c6197c3f5cff1f92f43d840be5c5c6431d6 / blob 76e46b5aa51e6983f25290d8fccc949224634e26；37249 字符已由 root 全读、逐式核。§6 重新给出固定 CM 角度的完整权重、六次矩及 Taylor 导数证明，并改正源稿的 Nelson 引用编号。接续 [R2112](../results.md) 的同一原两点与真实 Selmer 转运。

## Setting

Let $p>37$, and let $p^h$ be an attained nonsplit-Cartan depth for a non-CM rational elliptic curve in the negative-square pole case of the square-$c_4$ comparison. In the coprime signed pole coordinates of that result assume $a=u^2,\ b_0=-v^2,\ u,v>1,\ (u,v)=1,\ (uv,6)=1$. Put
$$
 S=u^2-v^2,\qquad D=u^2+v^2,\qquad
 C:y^2=x^3-3S^2x+2DS^2 .
$$
The sign convention exchanges $u,v$ without affecting the assertions. We use the two-point result in [the original tangent note](../notes/2026-12-07-two-horizontal-tangents-and-the-selmer-group-of-the-original-eisenstein-comparison.md) and [its component-mass refinement](../notes/2026-12-07-the-split-pole-mass-and-the-two-rational-eisenstein-selmer-classes.md). The original Cartan field on this branch is $M=\mathbf Q(\zeta_3)$. Let $t$ be the number of split multiplicative primes of $C$ in that result, let $s=v_p S$, and set
$$
 R=\prod_{\substack{q\ge5\\3\nmid v_q S}}q,\qquad e=\max(0,h-\lfloor(s-1)/3\rfloor).
$$
Here $s\ge2h$ by the original Tate conditions on $u,v$. The elementary constants in Sections 1–5 are absolute and effective. The estimates in Sections 6–7 have constants depending on the indicated saving, with no explicit threshold claimed.

## 1. Two quantities belonging to the same curve

There is a positive cube-free integer $b$ such that the true $p^h$-comparison target, up to a rational 3-isogeny, is
$$
 A:y^2=x^3+b^2 .
$$
It has the rational point $T=(0,b)$ of order three. The isogeny has degree prime to $p$ and preserves the Selmer groups and the orders of the two transported point classes. The tangent result on $\mathbf Q$ gives a subgroup of $\operatorname{Sel}_{p^h}(A/\mathbf Q)$ of cardinality at least $c p^{2h}/(1+t)^2$. Its localization contains an element of order $p^e$ at $p$. Write $R_2=\prod_{q\mid R,\ v_qb=2}q$. The actual parameter satisfies $b\le36 R R_2$. The bounded factors here come from 2 and 3. Local signs which give the two possible exponents of a prime dividing $R$ belong to this one $b$.

We recall the local arguments for the precise normalization. At 2, $w=v_2 S\ge5$ in this original case. Over an unramified extension one may choose $\sqrt{D/2}$ since $D/2\equiv1\bmod4$. For $\lambda^3=4S\sqrt{D/2}$ substitute $x=\lambda^2 X,\ y=\lambda^3(Y+1/2)$. The new equation is $Y^2+Y=X^3-3S^2\lambda^{-4}X$, whose last coefficient has positive valuation $(2w-8)/3$. Thus the true inertia is killed by a tame cubic extension. The reference $y^2=x^3+1$ is also good over a tame cubic at 2. In the two actual CM models all automorphisms used in comparing sixth roots commute with $\mathcal O_M$. Therefore the quadratic component of their quotient character is unramified at 2. At every odd $q\ge5,\ q\ne p$, away from $S$ the target has unramified inertia or the source is Tate with its full $p^h$-torsion unramified. At $q\mid S$ the source inertia has order one or three, read by the good $j=0$ model after scaling. At $p$, the true finite-level comparison with $y^2=x^3+2DS^2$ gives the same quadratic component, which is unramified since $p\mid S$ and $2D$ is a square unit. For this last comparison the inertia quotient of the two basic good CM characters has order $p+1$ and remains nontrivial after the common tame good extensions of degree dividing six. Matching the two CM lines cannot switch this quotient on that subgroup. This gives $v_p b\equiv v_pS\bmod3$ on the square-coefficient model, including $p\mid b$. The only rational squareclasses supported at 3 and unramified at 2 are $1,-3$. The 3-isogeny of the $j=0$ model sends its constant term $d$ to $-27d$, so one member has square constant term. At $q\ge5,\ q\ne p$, the cube-free $b$ has $v_q b=0$ if $3\mid v_qS$, and $v_q b\equiv \pm v_qS\bmod3$ otherwise. This follows by comparing the two true inertia characters of the $j=0$ good model, with $\mu_3$ faithful on $p^h$-torsion. See also [the proof of the rational three-kernel for this comparison](../notes/2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md).

## 2. Central nonvanishing gives a uniform upper bound

If $L(A,1)\ne0$, then
$$
 \#\Sha(A/\mathbf Q)
 \ll b^{1/3} R^{1/2}\log(2R)
 \ll R^{5/6}R_2^{1/3}\log(2R).                                      \tag{1}
$$
This inequality includes the primes of additive reduction, in particular the case $p\mid b$. Burungale–Flach, Corollary 2 and the sentence following its proof, proves the full rank-zero BSD formula for this rational CM curve. Its real Néron period is at least $b^{-1/3}\Omega(y^2=x^3+1)$. Indeed the displayed integral equation scales to that curve over $\mathbf R$, and the global minimal differential is a positive integral multiple of the displayed differential up to sign. Each Tamagawa factor is at least one and rational torsion has absolute bounded order. At $q\ge5$ only primes dividing $b$ may occur in the conductor, each with exponent two. The universally bounded conductor exponents at 2 and 3 give $N_A\ll R^2$. In the nonzero case the root number is positive, and the Mellin split of the weight-two newform at $1/\sqrt{N_A}$ gives
$$
 L(A,1)=2\sum_{m\ge1}\frac{a_m}{m}\exp(-2\pi m/\sqrt{N_A}).
$$
The bound $|a_m|\le d(m)\sqrt m$, followed by partial summation of $\sum_{m\le x}d(m)\ll x\log(2x)$, gives $|L(A,1)|\ll N_A^{1/4}\log(2N_A)$. These estimates in the exact BSD formula give (1).

Rank zero and $A(\mathbf Q)[p]=0$ identify the original Selmer subgroup with a subgroup of $\Sha(A/\mathbf Q)[p^h]$. Since the latter is finite the Cassels pairing is perfect and alternating on its full $p$-primary group. An element of order $p^e$ implies a group order divisible by $p^{2e}$. If the measured subgroup is nonzero, the group order is divisible by $p^2$ even when the measured cardinality bound is smaller than $p^2$. Consequently in the nonzero $L$-value case one has
$$
 \max\{p^{2e},\, c p^{2h}/(1+t)^2\}\ll
 R^{5/6}R_2^{1/3}\log(2R).                                           \tag{2}
$$
If $e>0$ or $1+t<c_0p^h$ for a sufficiently small absolute $c_0$, one may add $p^2$ to the maximum. Thus, under either condition, $R\le p^{12/7-\epsilon}$ forces $L(A,1)=0$ for sufficiently large $p$. By the CM rank-zero 3-converse of Burungale–Tian, Theorem 1.1, the $3^\infty$-Selmer group of this **actual** $A/\mathbf Q$ then has positive corank. A computation showing minimal 3-Selmer rank excludes the original point. Corollary 8 of Burungale–Flach also directly gives BSD for the weight-two CM newform attached to $A$. Their Corollary 2 applies over $M$ with fixed field $\mathbf Q$ and proves the stated rational formula at every prime.

## 3. A one-prime descent and the existing primitive Fermat exclusion

This one-prime application gives an explicit analytic bound for the two possible CM curves. The original one-prime locus in this section already has a stronger direct exclusion. Indeed R2 gives $u=x^{p^h}$, $v=y^{p^h}$. The two integers $u-v,u+v$ have greatest common divisor two, and their 2-adic valuations are $1,w-1$. If only one prime $\ell\ge5$ has a noncubic valuation in $S$, one of the two integers has all its odd valuations divisible by three under $3\mid v_3S$. Since $3\mid w-1$, it is a signed cube or twice one. Bennett–Vatsal–Yazdani, Theorem 8.1, excludes both equations $X^p+Y^p=C_0 Z^3$ for $C_0=1,2$ and $|XY|>1$. In particular the later numerical case $\ell=p$ supplies no additional original point exclusion. Independently, when $p$ is the only active prime, the off-$p$ conductor in the ramified comparison can be trivial. Section 4 allows different active primes in the two factors.

Assume in addition that $w=v_2S\equiv1\bmod3$, $3\mid v_3S$, and $R=\ell$ is a single prime with $\ell\equiv2,5\bmod9$. Then $b=4\ell^j$ for one $j\in\{1,2\}$, and $L(A,1)\ne0$. In particular (2) holds with right side $C\ell^{1/2+j/3}\log(2\ell)$. For either $s\le3h$ or $1+t<c_0p^h$, this proves
$$
                   p^2\ll \ell^{7/6}\log(2\ell).                     \tag{3}
$$
When $j=1$ the exponent is $5/6$. In the local alternative $s\le3h$ the assertion has no restriction on the number or size of the poles. For example it excludes $\ell=p$ with $s=2,h=1,\ p\equiv2,5\bmod9$ for all sufficiently large $p$ under the displayed contact conditions.

For the 2-part, $3\mid w+2$ makes the above cubic scale available over the maximal unramified extension. Thus $C$ and its matching $A$ have good reduction after an unramified extension. The integral discriminant $-432b^4$ of $A$ then has valuation divisible by 12, which gives $v_2 b=2$ for cube-free $b$.

Here are details at 3, including units. Since $u,v$ are prime to 3, set $s_3=v_3S\ge1$ and choose $b'=S\sqrt{2D}\in\mathbf Q_3$ by $2D\equiv4v^2\bmod3$. Let $\gamma^3=-b'^2,\ \lambda^4=3\gamma^2$. In $x=\gamma+\lambda^2X,\ y=\lambda^3Y$, the reference $A_{b'^2}$ has equation $Y^2=X^3+(3\gamma/\lambda^2)X^2+X$. The scaled $C$ differs by a linear coefficient of valuation $2s_3/3$ and a constant of valuation $2s_3/3-1/2$, both positive. This gives the same smooth special fibre and the same descent action. The affine translation in that action is integral since $v_3(\zeta_3-1)=1/2$. The two models therefore give isomorphic representations on the prime-to-3 torsion at the specified $p^h$. On inertia over $M_3$ the reference $A_1$ has only scalar characters, since it has good reduction over the tame quartic $\lambda^4=3,\ \gamma=-1$, with the quadratic tame subextension contained in the maximal unramified extension of $M_3=\mathbf Q_3(\sqrt{-3})$. It follows that the cubic Kummer characters of $b,b'$ coincide or are inverse on this inertia. If one is trivial the other is trivial there as well. Their quotient with the appropriate sign is unramified and anticyclotomic, hence trivial on $G_{M_3}$ because $M_3/\mathbf Q_3$ is ramified quadratic. Restriction of rational cubic Kummer classes to $M_3$ is injective. Thus $v_3 b\equiv\pm s_3\bmod3$, which gives $v_3 b=0$. This proves the asserted list of two possible $b$'s.

The local sign at 3 can in fact be fixed before the descent. In $M_3=\mathbf Q_3(\sqrt{-3})$ take $\lambda_0^2=\sqrt{-3}$. Over the totally ramified quadratic extension $L=M_3(\lambda_0)$ the reference $y^2=x^3+1$, in the coordinates $x=-1+\lambda_0^2X,\ y=\lambda_0^3Y$, reduces to $Y^2=X^3-X$. Its four $\mathbf F_3$-points give Frobenius polynomial $T^2+3$. A degree-one Frobenius lift from $G_L$ therefore has unequal cubes on the two reference CM lines modulo every $p>37$. The cubic twisting characters of $b$ and $b'$ disappear on cubing. A switch of the two lines in the local comparison would interchange these two unequal cubes. This rules out a switch and proves $[b]_3=[b']_3$ with the fixed algebraic CM orientation. Cubic Kummer classes on $\mathbf Q_3$ inject after extension to $M_3$. These statements use the prime-to-three $p^h$-comparison at 3. For $s_3=v_3S\ge2$, choose the square root satisfying $\sqrt{2D}\equiv 2v\bmod9$, possible since $2D=4v^2+2S$. Then $[b/S]_3=[2v]_3$. In Section 4, $3\mid s_3$ and $n_0=b/4$, so the test $n_0\equiv\pm1\bmod9$ is equivalent to
$$
                    (v/2)(S/3^{s_3})\equiv\pm1\bmod9.
$$
This uses only the original integers.

For either $j$, do the descent over $M$ using $\phi=1-\zeta_3$. Its kernel is generated by $T=(0,b)$, and the descent function $f=y-b$ has divisor $3(T)-3(O)$. The function $f$ computes the dual-isogeny Kummer map. Over $M$ the dual is $\bar\phi=1-\zeta_3^2=-\zeta_3^2\phi$; this unit isomorphism identifies its image with the $\phi$-image. With this identification, and up to inversion of the chosen kernel character, the descent image lies in $M^\times/M^{\times3}$. At good primes away from 3 it is unramified. There is good reduction at 2, and the only candidates are therefore represented by
$$
        \zeta_3^i(1-\zeta_3)^k\ell^l \qquad (i,k,l\bmod3),
$$
using class number one and the inertness of $\ell$. At the prime above 3, $b$ is a unit. A positive valuation of $y-b$ leaves $y+b$ a unit, so $(y-b)(y+b)=x^3$ forces that valuation to be a multiple of three. If $y-b$ has negative valuation then $2v(y)=3v(x)$, with the same conclusion. The exceptional evaluations at $T,O$ also have valuation zero, since $f(-T)=-2b$ and the descent map is a homomorphism. This forces $k=0$. At the prime over $\ell$, the local Kummer image has size three by the local isogeny index formula: the differential multiplier $1-\zeta_3$ is a unit and the local kernel has order three. The value $f(-T)=-8\ell^j$ generates that image by its valuation. Since $9\nmid\ell^2-1$, the unit $\zeta_3$ is not a cube in the residue field; thus $i=0$. The single remaining line is generated by the global torsion value $\ell^j$. Hence $\operatorname{Sel}_\phi(A/M)$ has exactly three elements. The Mordell–Weil quotient already contains the indicated torsion class, so it has no free $\mathcal O_M$-part and $\Sha(A/M)[\phi]=0$. Since $\phi^2$ is an associate of 3, the $3^\infty$-Selmer group has corank zero. The quadratic restriction to $M$ preserves the vanishing of that corank over $\mathbf Q$. Theorem 1.1 of Burungale–Tian now gives $L(A,1)\ne0$, proving (3).

### The bound for $\ell\le p$ has no unspecified threshold

For the two curves in Section 3 a global integral model is
$$
 Y^2+\ell^jY=X^3,\qquad \Delta=-27\ell^{4j}.
$$
At 3 the conductor exponent is at most three by the minimal discriminant bound (or Ogg's formula), at $\ell$ it is two, and all other primes are good. Thus $N_A\le27\ell^2$. The rational torsion has order three. Indeed for every auxiliary inert prime $q\ge5$ of good reduction, the group has $q+1$ elements. By Dirichlet one can choose such $q$ with $v_3(q+1)=1$, and, for any prescribed prime $r\ge5$, with $r\nmid q(q+1)$. There is no rational point of order two because $16\ell^{2j}$ is not a rational cube. At $\ell$ the displayed model is minimal, since the discriminant valuation is four or eight. The rational 3-torsion point specializes to its singular point. Its image in the component group has order three, so $c_\ell\ge3$.

Let $\Omega_1=\int_{-1}^\infty dx/\sqrt{x^3+1}$. The intervals $[-1,0],[0,1],[1,\infty)$ give $\Omega_1\ge1+1/\sqrt2+\sqrt2$. The differential of the displayed model is twice that of the short equation $y^2=x^3+16\ell^{2j}$ under $x=4X,\ y=8Y+4\ell^j$. In particular its minimal real period is at least $2\cdot4^{-1/3}\ell^{-j/3}\Omega_1$. With $X_0=\sqrt{N_A}/(2\pi)$, comparison with the integral of the decreasing function $x^{-1/2}e^{-a x/(2X_0)}$ gives
$$
 \sum_{b_1\ge1}b_1^{-1/2} e^{-ab_1/X_0}
 \le e^{-a/(2X_0)}\sqrt{2\pi X_0/a}.
$$
Writing $d(m)=\sum_{ab_1=m}1$ in the Mellin series, and using $e^{-z}\le(1+z)^{-1}$, gives
$$
 |L(A,1)|\le 2\sqrt{2\pi X_0}\log(1+2X_0)
 \le 2\,27^{1/4}\sqrt\ell\log(1+\sqrt{27}\ell/\pi).
$$
The exact rank-zero BSD formula, with rational torsion of order three and the Tamagawa factor $c_\ell\ge3$, therefore yields
$$
 \#\Sha(A/\mathbf Q)<3.5\,\ell^{1/2+j/3}\log(1+1.66\ell).
$$
For $p\ge41$ and $\ell\le p$ this is smaller than $p^2$. Indeed $3.5\log(1+1.66\cdot41)<41^{5/6}$ and $x^{-5/6}\log(1+1.66x)$ decreases for $x\ge41$. Hence no $p>37$ on this single-prime locus can have $s\le3h$ and $\ell\le p$. The same conclusion holds whenever the rational transported subgroup is nonzero, including the stated small-$t$ alternative.

## 4. Two inert contact primes in different factors

Assume $w\equiv1\bmod3,\ 3\mid v_3S$, and $R=\ell_1\ell_2$ for distinct primes inert in $M$, at least one of which is $2$ or $5\bmod9$. Allow $\ell_1\mid u-v,\ \ell_2\mid u+v$, or the reverse. Write $b=4n_0$, $n_0=\ell_1^{j_1}\ell_2^{j_2}$ with $j_i\in\{1,2\}$. If $n_0\equiv\pm1\bmod9$, then $L(A,1)\ne0$. In particular, if $s\le3h$ or $1+t<c_0 p^h$, then
$$
            p^2\ll n_0^{1/3}(\ell_1\ell_2)^{1/2}
                        \log(2\ell_1\ell_2).                          \tag{4}
$$
Taking $p\nmid R,\ s=3,\ h=1$ gives a local alternative requiring no information about the split multiplicative primes. In this case the original two-division angle at $p$ is unramified, since after a quadratic twist the source has good reduction there. The bare two-division near-linear window and (4) have different exponents. The ramified-direction theorem R2091 instead requires the two-division angle to ramify at $p$. Statements about noncubic poles in R2040 and R2086 still charge such primes dividing $uv$. Both $S$ and $D$ are allowed to have noncubic valuations in (4).

To prove the descent, its candidates over $M$ are $\zeta_3^a\ell_1^{d_1}\ell_2^{d_2}$ after the valuation test at 3. At an inert $\ell_i$ with $9\nmid\ell_i^2-1$, the other rational prime is a local cube, as is every rational $\ell_i$-adic unit. The same local index and torsion calculation as above gives $a=0$. At 3, $n_0\equiv\pm1\bmod9$ is a cube in $\mathbf Q_3$, so scaling by its cube root reduces the descent to $y^2=x^3+16$ and preserves the classes of the descent function. The nontrivial rational unit subgroup of $\mathbf Q_3^\times/\mathbf Q_3^{\times3}$ is generated by 2 and meets the image of this descent over $M_3$ trivially. Indeed an image class 2 would imply
$$
                           V^3-4U^3=16,\qquad U,V\in M_3 .
$$
Write $\pi=1-\zeta_3$. Every integral unit cube is $\pm1\bmod\pi^3$. If one of $U,V$ has negative valuation then both have that valuation, say $-k$; the valuation of $(V/U)^3-4$ is zero or two, while the equation requires $3k$. Otherwise $U^3,V^3\bmod\pi^3$ are in $\{0,1,-1\}$. The rational integers modulo $\pi^3$ give $\mathbf Z/9$; no difference of an element of this set and four times another is $16\bmod9$. This proves the assertion. One $\ell_i$ is not a local rational cube at 3, so the two-dimensional rational exponent space has a one-dimensional kernel under this necessary local condition. Its nonzero torsion line $n_0$ belongs to the kernel. Thus the whole $\phi$-Selmer group consists of that line and the same converse as in Section 3 gives $L(A,1)\ne0$.

The criterion $n_0\equiv\pm1\bmod9$ can also be certified using only the original integers without searching amongst possible matching curves. Suppose $7\mid S$ and the local class of $vS/2$ is trivial in $\mathbf Q_7^\times/\mathbf Q_7^{\times3}$. Suppose further that an isomorphism
$$
       (\mathbf Z/9)^\times/\{\pm1\}\ \simeq\
                    \mathbf F_7^\times/\mathbf F_7^{\times3}
$$
takes each of $\ell_1,\ell_2$ to its reduction in the group on the right. These two hypotheses imply $n_0\equiv\pm1\bmod9$ for the actual exponents. To see this take $b_7=S\sqrt{2D}$ over $\mathbf Q_7$, using the square root congruent to $2v\bmod7$. Scaling $C$ by $\lambda^3=b_7$ gives the same good $j=0$ reduction and the same descent action as scaling $A_{b_7^2}$; the extra linear coefficient has valuation $2v_7S/3>0$. In the canonical pair of CM lines the Frobenius of $y^2=x^3+1$ at 7 has eigenvalues $-2\pm\sqrt{-3}$, of norm 7 and trace $-4$. Switching these lines in a comparison between the two cubic twists would require the ratio of these eigenvalues to be in $\mu_3\bmod p$; their cubes differ by $18\sqrt{-3}$, so this cannot happen for $p>37$. Consequently $[b]_7=[b_7]_7=[2vS]_7$. This makes $n_0=b/4$ a cube at 7, hence a cube at 3 by the displayed agreement on each factor. The local small-prime conditions do not force the two active primes into the same one of $u-v,u+v$. The bound applies with both primes variable. No existence of exceptional curves with these parameters is asserted.

The condition on $R$ only tests positive contacts in $S$. For the noncube graphs, conductor bounds which count every pole $q$ with $3\nmid v_qj(E)$ can charge independent primes dividing $uv$. Estimate (3) does not charge their product. It imposes the stated alternatives on their number or on the actual depth at $p$. It gives no unrestricted conclusion when both alternatives fail.

## 5. One inert prime and split contact primes

Keep $w\equiv1\bmod3$ and $3\mid v_3S$. Suppose first that $R=r\ell$, where $r\equiv2,5\bmod9$, $\ell\equiv1\bmod9$, and $r$ is a noncube modulo $\ell$. Then $L(A,1)\ne0$ for every choice of the actual two exponents in $n_0=b/4=\ell^i r^j$. In particular (4) holds with these two primes whenever $e>0$ or $1+t<c_0p^h$. The local unit of $n_0$ at 3 may be any of the three rational unit classes. The two indicated primes may divide different factors of $u^2-v^2$.

Write $\ell=\lambda\bar\lambda$ with the two primary generators of the prime ideals of $\mathcal O_M$, each congruent to $2\bmod3$. At $\lambda$ the conjugate generator $\bar\lambda$ is a cube. Here is a derivation using the version of cubic reciprocity for unequal prime norms. Let $T=\lambda+\bar\lambda$, a rational integer prime to $3\ell$. The character $\chi_\lambda$ takes the same value on $T$ and $\bar\lambda$. Factor the rational ideal $(T)$ into its primary prime factors. Their generator product differs from $T$ by a sign, since the factors of split rational primes come in conjugate pairs and those of inert primes are rational. Cubic reciprocity on these factors therefore gives $\chi_\lambda(T)=\chi_{(T)}(\lambda)$. Complex conjugation sends this last value to its inverse and to $\chi_{(T)}(\bar\lambda)$. Since $\bar\lambda\equiv-\lambda\bmod T$ and $-1$ is a cube, the values coincide. Thus both are one. This also covers $T=\pm1$. The unequal-norm reciprocity statement used here is (1.1) of Friesen, Spearman and Williams.

The global $\phi$-Selmer candidates over $M$ are generated by $\zeta_3,r,\lambda,\bar\lambda$. The good model at 2 and the valuation of $y-b$ at 3 prove this just as in Section 3. The image defined by $y-b$ is stable under complex conjugation, since the function and $T=(0,b)$ are rational. The conjugate isogeny differs from $\phi$ by a unit of $\mathcal O_M$. As 2 is invertible on this $\mathbf F_3$-space, a Selmer class has its invariant and anti-invariant parts separately in Selmer. The respective candidate spaces are
$$
             \langle\ell,r\rangle,\qquad
             \langle\zeta_3,\lambda/\bar\lambda\rangle .
$$
At each prime above $r\ell$, the entire local image is the line generated by $f(-T)=-8n_0$, by the local index calculation of Section 3. Its valuation is nonzero modulo three. For an invariant candidate $\ell^x r^z$, divide by $n_0^{x/i}$ to get a unit at $\lambda$, where $x/i$ is computed modulo three. Its residue $r^{z-jx/i}$ must be a cube, so $z=jx/i$. This leaves exactly the torsion line. For the anti-invariant candidate $\zeta_3^a(\lambda/\bar\lambda)^d$, removal of $n_0^{d/i}$ leaves the unit class
$$
                  \zeta_3^a\bar\lambda^{-2d}r^{-jd/i}.
$$
Here $\zeta_3$ is a cube because $\ell\equiv1\bmod9$, and $\bar\lambda$ is a cube by the preceding calculation. The noncubic residue of $r$ forces $d=0$. Finally $\zeta_3$ is a noncube at $r$, where the unit part of the local line is trivial, so $a=0$. The global Selmer group is precisely the torsion line. Section 3 now gives $L(A,1)\ne0$. This argument is independent of the signs occurring in the original inertia comparisons.

The same criterion works with any number of split contact primes. Let $R=r\prod_{i=1}^m\ell_i$, with $m\ge1$, the same residue conditions for every pair $r,\ell_i$, and primary $\ell_i=\lambda_i\bar\lambda_i$. Suppose both $\lambda_j,\bar\lambda_j$ are cubes modulo $\lambda_i$ for $i\ne j$. Write $n_0=r^j\prod_i\ell_i^{i_i}$, with all exponents 1 or 2. At $\lambda_i$ the invariant constraint on $r^z\prod\ell_i^{x_i}$ is $z=jx_i/i_i$. The anti-invariant constraint on $\zeta_3^a\prod(\lambda_i/\bar\lambda_i)^{d_i}$ forces $d_i=0$ independently at each $i$. The place $r$ kills $a$. Again only the global torsion class survives, giving
$$
             p^2\ll n_0^{1/3}R^{1/2}\log(2R)
$$
under the same condition on $e$ or $t$, with the absolute constant of (1). The residue conditions themselves permit arbitrarily many unbounded contact primes. Inductively choose a new split prime completely split in the normal closure of the ray class field of $M$ of modulus $9\prod_{i\le m}\ell_i$. Its primary generator is $-1$ modulo that modulus after choosing a generator of its trivial ray class. Cubic reciprocity in both conjugate primes gives the required pairwise cubes. Once the split primes have been chosen, Dirichlet's theorem gives an $r$ in the required class modulo nine and in a noncube class modulo every $\ell_i$. This constructs residue data for the test and makes no assertion that an exceptional curve realizes them.

## 6. A conductor bound from the CM character

Let $\chi=\psi_b|\cdot|^{-1/2}$ be the unitary Hecke character of $M$ whose central value is $L(A,1)$. Its angular character is fixed. Write $Q=\prod_{q\mid R}q^2=R^2$. Its conductor outside 2 and 3 has norm $Q$. Indeed at each such rational prime dividing $b$ the inertia twist is cubic and tame, at both primes if it splits and at the unique prime of degree two if it is inert. Its conductor at 2 and 3 is bounded absolutely. For every $\epsilon>0$,
$$
 |L(A,1)|+|L'(A,1)|\ll_\epsilon R^{1/3+\epsilon}.                    \tag{6}
$$
Here the derivative is of the finite Hasse--Weil $L$-series in its arithmetic normalization. We give the fixed-local-type argument for (6), since the statement of Nelson's Theorem 1.6 requires trivial infinite component.

Use the 77-page version arXiv:1911.06310v3 of Nelson. The numbered inputs used below are Lemmas 2.1 and 2.9, Theorems 2.10 and 3.1, Proposition 3.3, equations (4.3)--(4.6), Theorem 14.1, and Proposition 15.5 with Lemma 15.6 and the proof in Section 15.5. We give the extension to the fixed nontrivial CM angular character explicitly; it is not an application of the statement of Theorem 1.6 with its trivial-infinite-component hypothesis omitted.

Put $S_0=\{v:v\mid6\text{ or }v\mid\infty\}$ and let $S_1$ be the primes of $M$ over $R$. For $v\in S_0$, all local representations
$$
 \mathcal I(\chi_v|\cdot|_v^{it}),\qquad |t|\le2,
$$
lie in a fixed compact subset of the unitary generic dual. At 2 and 3 the unit characters range over a finite set and the unramified phases range over compact circles. At the complex place the angular weight is fixed. Lemma 2.9 provides a pre-Kuznetsov weight $h_v$ nonnegative on the unitary generic dual and at least one on this compact set. Theorem 2.10 makes it admissible. By Lemma 2.1 its dual is bounded with bounded conductor support at a finite place and decreases faster than any fixed power of the analytic conductor at the complex place. These weights are fixed independently of $b,R,p,h$.

At $v\in S_1$, set $Q_v=Nv$. The true character $\chi_v$ has conductor exponent one. Use the weight of Section 3.2.1. Theorem 3.1 gives nonnegativity, the bound
$$
 h_v(\mathcal I(\chi_v|\cdot|_v^{it}))\gg Q_v^{-1},
$$
and vanishing on unramified representations. Proposition 3.3 gives
$$
 |\widetilde h_v(\eta_v)|\ll
 \begin{cases}
 1,&C(\eta_v)=1,\\
 Q_v^{-1},&C(\eta_v)=Q_v,\\
 0,&C(\eta_v)>Q_v.
 \end{cases}
$$
Its atypical case cannot occur for conductor exponent one. In particular, this conclusion uses the actual tame cubic character at each active prime, including an inert active prime $p$.

Here is a direct fourth-moment bound in the fixed field $M$ that supplies (4.6) in the precise form needed. Let $\mathfrak m$ be supported on $S_0\cup S_1$, with bounded exponents at $S_0$ and exponent at most one at $S_1$. For fixed archimedean angular weight $k$ and continuous parameter $t$, first fix the exact finite conductor $\mathfrak c\mid\mathfrak m$. The smooth approximate functional equation for $L(1/2,\eta)^2$ has two sums of length
$$
 X\ll N\mathfrak c\,(1+|k|+|t|)^{C}
$$
with arbitrarily decreasing tails. Apart from smooth weights, their coefficients are
$\tau_M(\mathfrak n)\eta(\mathfrak n)/(N\mathfrak n)^{1/2}$. The root number has modulus one, so the two squared absolute values can be bounded separately. Since $\mathcal O_M$ is principal, choose one generator of each ideal in a fixed angular sector. For fixed $k,t,\mathfrak c$, its angular and norm factors are coefficients independent of the finite character. The permitted finite characters form a subset of all characters of $(\mathcal O_M/\mathfrak c)^\times$; positivity permits enlarging to all of them.

For a dyadic range $N\mathfrak n\asymp B$, every residue class of generators modulo $\mathfrak c$ contains $O(1+B/N\mathfrak c)$ terms. Indeed $\mathfrak c$ is a scaled triangular lattice, and the corresponding disk has radius $O(\sqrt B)$. Character orthogonality and Cauchy--Schwarz therefore give
$$
 \sum_{\eta_{\rm fin}}
 \left|\sum_{N\mathfrak n\asymp B}
     a_{\mathfrak n}\eta_{\rm fin}(\mathfrak n)\right|^2
 \ll (N\mathfrak c+B)\sum_{N\mathfrak n\asymp B}|a_{\mathfrak n}|^2
 \ll_\delta (N\mathfrak c+B)B^\delta
$$
for the normalized divisor coefficients. Here the last estimate follows from the divisor bound in the fixed quadratic field. The smooth tails and a dyadic decomposition yield
$$
 \sum_{\substack{\eta:\ \operatorname{cond}_{\rm fin}\eta=\mathfrak c\\
                 \eta_\infty\text{ fixed by }k,t}}
 |L(1/2,\eta)|^4
 \ll_\delta (N\mathfrak c)^{1+\delta}
               (1+|k|+|t|)^{C_\delta}.
$$
The norm-power branch of the trivial finite and angular character can instead be bounded by the usual polynomial vertical-strip bound for the fixed Dedekind zeta function; its approximate-functional-equation residue terms do not affect this estimate. Summing over $\mathfrak c\mid\mathfrak m$ costs $(N\mathfrak m)^{o(1)}$. Summing over $k$ and integrating in $t$ against the arbitrarily decreasing fixed archimedean dual weight gives the required fourth moment $O_\delta((N\mathfrak m)^{1+\delta})$. Thus no uniformity in an unbounded CM angular weight is being assumed.

In the dual integral (4.4), partition the characters according to the subset $T\subseteq S_1$ where they ramify. With $Q_T=\prod_{v\in T}Q_v$, the dual weight supplies $Q_T^{-1}$, while the preceding fourth moment supplies $Q_T^{1+\delta}$. The resulting contribution of each $T$ is $O_\delta(Q^\delta)$. The number of subsets, all omitted local Euler factors and the products of local absolute constants are $Q^{o(1)}$. Hence the whole dual integral is $O_\delta(Q^\delta)$, after renaming $\delta$.

If $R>1$, at least one $S_1$ weight vanishes on all unramified representations. Theorem 14.1(i) makes the first seven degenerate terms zero. Proposition 15.5 bounds the remaining eight by
$$
 \exp(O_\alpha(|S_0\cup S_1|))
       \prod_{v\in S_0\cup S_1}N_\alpha(f_v).
$$
Lemma 15.6 gives $N_\alpha(f_v)\ll Q_v^{O(\alpha)}$ on $S_1$. On the fixed set $S_0$ these seminorms are finite and fixed; this is exactly the use of $S_0$ in Section 15.5. Choosing $\alpha$ sufficiently small proves the same $O_\delta(Q^\delta)$ bound for these terms. When $R=1$, there are only finitely many cube-free $b\le36$, and all required estimates follow by increasing the constant.

The nonnegative primary spectral side of (4.3)--(4.4) is now $O_\delta(Q^\delta)$. Retain its continuous-spectrum family
$\sigma_t=\mathcal I(\chi|\cdot|^{it})$, $|t|\le2$. Its numerator is
$$
 L(\sigma_t,1/2)^3=|L(1/2+it,\chi)|^6.
$$
Up to fixed normalization, its regularized Rankin--Selberg denominator is
$$
 \zeta_M^{(S),*}(1)^2
      |L^{(S)}(1+2it,\chi^2)|^2\ll_\delta Q^\delta.
$$
The character $\chi^2$ has nontrivial fixed angular weight, so this $L$-function has no pole; the standard bound on the line $\Re s=1$ suffices. The removed Euler factors cost $Q^{o(1)}$. The product of primary weights is at least $Q^{-1-o(1)}$ on this whole interval, and the spectral parameter measure is a fixed multiple of $dt$. Consequently
$$
 \int_{-2}^{2}|L(1/2+it,\chi)|^6\,dt\ll_\delta Q^{1+\delta}.       \tag{6a}
$$

Both the pointwise and derivative estimates follow directly from (6a). Set $f(t)=L(1/2+it,\chi)$. For every real $|t_0|\le1$, the functional equation and convexity bound $f$ by $O(Q^{B_0})$ on the complex disk $|t-t_0|\le1/2$, for an absolute $B_0$. Fix $\eta>0$, put $\rho=Q^{-\eta}$, and choose a fixed integer $m>(B_0+2)/\eta$. The Taylor polynomial $P(x)$ of $f(t_0+\rho x)$, of degree $m$, has remainder $O_m(1)$ on $[-1,1]$, by Cauchy's estimates. Equivalence of norms on this fixed finite-dimensional polynomial space yields
$$
 |P(0)|+|P'(0)|\ll_m \|P\|_{L^6[-1,1]}
 \ll_m 1+\rho^{-1/6}Q^{(1+\delta)/6}.
$$
Since $P(0)=f(t_0)$ and $P'(0)=\rho f'(t_0)$,
$$
 |f(t_0)|+|f'(t_0)|
 \ll_{m,\delta}Q^{1/6+\delta/6+7\eta/6}+Q^\eta.
$$
Choose $\delta,\eta$ sufficiently small in terms of the requested saving. This proves (6) for the finite arithmetic $L$-function, since its center is shifted by $1/2$ and differentiation in $t$ changes only a factor of absolute value one. No estimate for the derivative was assumed in deriving the sixth moment.

For comparison, Yang, Corollary 1.2, independently bounds the central value of any unitary Hecke character by $O_\delta(Q^{3/16+\delta})$. The sharper exponent above comes from the actual first-conductor local characters and the fixed local types of this CM family.

Consequently, if $L(A,1)\ne0$, the maximum on the left of (2), including $p^2$ under its stated nonzero-subgroup hypothesis, satisfies
$$
 \max\{p^{2e},\,c p^{2h}/(1+t)^2\}\ll_\epsilon
                   R^{2/3+\epsilon} R_2^{1/3}.                         \tag{7}
$$
Thus $R\le p^{2-\epsilon}$ forces $L(A,1)=0$ whenever $e>0$ or $1+t<c_0p^h$, for all sufficiently large $p$ depending on $\epsilon$. Bounded $R_2$ permits $R\le p^{3-\epsilon}$. The same improvements apply in Sections 4 and 5 when their descent proves nonvanishing. The previously explicit elementary constant in Section 3 does not use any subconvexity theorem. No numerical value for the power-saving thresholds in (7) is asserted.

## 7. The two-division field of the comparison curve

Suppose $b\notin\mathbf Q_3^{\times3}$, and put $F=\mathbf Q(\sqrt[3]b)$. This is the cubic field of a nonzero point of $A[2]$, since the roots of $X^3+b^2$ have the same fields as the corresponding cube roots of $b$. If the two division fields of $A$ and $C$ agree, $F$ is also a cubic field of an actual nonzero point of $C[2]$. The cubic field of the three-partition of $C[3]$ is a different construction.

If the ordinary class number of $F$ is odd, the following statements hold.

* If the root number of $A$ is $+1$, then $L(A,1)\ne0$. In particular (7) applies.
* If the root number of $A$ is $-1$ and $v_2b=2$, then the analytic rank and the Mordell--Weil rank of $A/\mathbf Q$ are both one.

Here is a direct verification of the two-descent. The Kummer map in $F^\times/F^{\times2}$ uses $x-\alpha$, where $\alpha^3=-b^2$, with square norm. The local classes have even valuations at all prime ideals. If $q\mid b$, the cubic polynomial is irreducible over $\mathbf Q_q$, because $3\nmid v_qb$. Its root field is totally ramified by the denominator of the root valuation. The square norm forces the unique valuation to be even. The same argument applies at 3 when $3\mid b$. If $3\nmid b$, the noncube assumption again gives irreducibility at 3. Its degree-three root field cannot be unramified, since the unramified cubic extension is Galois whereas the polynomial's nonsquare discriminant has squareclass $-3$. Thus 3 has a single place with residue degree one. For every other prime, including 2 if $b$ is odd, the integral root algebra for $X^3+b^2$ is unramified with separable reduction. If $v_qx<0$, then $2v_qy=3v_qx$, so all valuations of $x-\alpha$ are even. If $x$ is integral, at most one place can divide $x-\alpha$; that place has residue degree one, and its valuation is even by the square norm. The usual value at a local two-torsion point follows by continuity from nearby points. These calculations yield the upper bound
$$
        \dim_{\mathbf F_2}\operatorname{Sel}_2(A/\mathbf Q)
              \le 1+\dim_{\mathbf F_2}\operatorname{Cl}(F)[2].
$$
Indeed the square ideal defines a 2-class, and its kernel is contained in the units positive at the unique real embedding modulo squares, of dimension one. This is the elementary upper-bound direction of the cubic-field description of two-descent; compare Barrera Salazar, Pacetti and Tornaría, *On 2-Selmer groups and quadratic twists of elliptic curves*, §2.

When the class number is odd, the unconditional parity theorem of Dokchitser--Dokchitser, *On the Birch--Swinnerton-Dyer quotients modulo squares*, Theorem 1.4, and $A(\mathbf Q)[2]=0$ give Selmer dimension zero for root number $+1$, and one for root number $-1$. The former case gives the first assertion by Burungale--Tian, Theorem 1.1, which allows every prime, including 2. The equality of finite-Selmer parity and Selmer-corank parity uses the alternating Cassels pairing on the finite quotient; no finiteness of the entire Tate--Shafarevich group is assumed at this step. In the latter case the nonzero Selmer class is a totally positive unit modulo squares. If its localization at 2 vanished, this unit would be square in every completion over 2. Its square root would give a nontrivial quadratic extension of $F$ split at the dyadic and real places and unramified at all odd places. This contradicts the odd class number. Consequently the class has nonzero localization at 2. If $b=4b_1$ with $b_1$ odd, the rational model $Y^2+b_1Y=X^3$ has good supersingular reduction at 2. Burungale and Skinner, Corollary A.2 in the appendix to Alpöge--Bhargava--Shnidman, now gives the second assertion with genuine analytic rank one. Both local hypotheses of their corollary have been used. Remark A.5(i) explicitly allows the prime 2, and Remark A.5(ii) supplies finiteness of the Tate--Shafarevich group. Supersingularity here can also be checked from the good model: over $\mathbf F_2$, $Y^2+Y=X^3$ has three points, so its trace is zero.

### Rank-one lower bounds independent of a BSD formula

Assume that $A$ has analytic rank one. Gross--Zagier--Kolyvagin, or the preceding converse in its stated hypotheses, gives Mordell--Weil rank one and finite Tate--Shafarevich group. No rank-one BSD formula is used in the next two lower bounds.

The regulator is bounded below by an absolute positive constant. Indeed a generator maps under the cubic-twist isomorphism to a nontorsion point of $y^2=x^3+1$ of degree at most three, with unchanged canonical height. Northcott finiteness gives the positive lower bound on this fixed curve. A stronger lower bound of order $\log(2R)$ follows directly: its new $x$-coordinate is $x_0/b^{2/3}$ with $x_0\in\mathbf Q^\times$. For every $q\mid R$, the valuation of $x_0^3/b^2$ is nonzero. Half the sum of the absolute logarithmic valuations is the rational logarithmic height, so $h(x_0^3/b^2)\ge(\log R)/2$. The bounded difference between the fixed curve's canonical height and half its $x$-height gives the assertion for large $R$.


More explicitly the fixed-curve height comparison gives $\widehat h\ge(\log R)/12-O(1)$, which together with the Northcott lower bound yields $\operatorname{Reg}(A/\mathbf Q)\gg\log(2R)$ for all $R$.

The rank-one rational Mordell--Weil quotient modulo $p^h$ has size $p^h$. Therefore
$$
        \#\Sha(A/\mathbf Q)[p^h]\ge c\, p^h/(1+t)^2 .
$$
When $1+t<c_1p^{h/2}$, this group is nonzero and the alternating Cassels pairing forces $p^2\mid\#\Sha(A/\mathbf Q)$.

These are lower bounds. A rank-one analogue of the real-valued upper bound (7) is **not proved here**. The former use of the full rank-one BSD preprint is isolated in [the exact unpaid input](../notes/2026-12-08-the-unpaid-rank-one-BSD-size-input.md), including the conditional calculation. The odd-class-number and dyadic hypotheses still force analytic rank zero or one according to the sign. They do not, on the negative-sign side, exclude the original point merely from $R\le p^{2-\epsilon}$ and $1+t<c_1p^{h/2}$.

## References

* P. D. Nelson, *Eisenstein series and the cubic moment for PGL(2)*, arXiv:1911.06310v3 (77 pages): Lemmas 2.1 and 2.9; Theorems 2.10 and 3.1; Proposition 3.3; §§4.1–4.2, equations (4.3)–(4.6); Theorem 14.1; Proposition 15.5, Lemma 15.6 and §15.5. https://arxiv.org/pdf/1911.06310v3
* T. Dokchitser and V. Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Annals of Mathematics 172 (2010), 567–596, Theorem 1.4. https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf
* L. Yang, *Relative trace formula and twisted L-functions: the Burgess bound*, Corollary 1.2. https://arxiv.org/pdf/2305.10719#page=3
* D. Barrera Salazar, A. Pacetti and G. Tornaría, *On 2-Selmer groups and quadratic twists of elliptic curves*, §2. https://arxiv.org/abs/2001.02263
* A. Burungale and C. Skinner, Appendix A, especially Corollary A.2 and Remark A.5, in L. Alpöge, M. Bhargava and A. Shnidman, *Integers expressible as the sum of two rational cubes*. https://people.math.harvard.edu/~alpoge/papers/integers%20expressible%20as%20the%20sum%20of%20two%20rational%20cubes.pdf#page=48

* C. Friesen, B. K. Spearman and K. S. Williams, *Another proof of Eisenstein’s law of cubic reciprocity and its supplement*, Rocky Mountain Journal of Mathematics 16 (1986), equation (1.1). https://people.math.carleton.ca/~williams/papers/pdf/141.pdf

* M. A. Bennett, V. Vatsal and S. Yazdani, *Ternary Diophantine equations of signature (p,p,3)*, Theorem 8.1. https://personal.math.ubc.ca/~bennett/paper33.pdf
* A. Burungale and M. Flach, *The conjecture of Birch and Swinnerton-Dyer for certain elliptic curves with complex multiplication*, Theorem 1.1 and Corollary 2. https://arxiv.org/abs/2206.09874
* A. Burungale and Y. Tian, *A rank zero $p$-converse to a theorem of Gross–Zagier, Kolyvagin and Rubin*, Theorem 1.1, Annals of Mathematics 203 (2026), 1–13. https://annals.math.princeton.edu/2026/203-1/p01



## 8. A classical replacement at analytic rank one

The [complete classical rank-one proof](R2112-a-classical-real-rank-one-bound-for-the-actual-CM-target.md) now gives, for the same actual $A_b$ at analytic rank one,
$$
 \#\Sha(A_b/\mathbf Q)^{(6)}\operatorname{Reg}(A_b/\mathbf Q)
 \ll_\epsilon R_1^2|b|^{2/3}(2R)^{7/3+\epsilon}
 \ll_\epsilon(2R)^{5+\epsilon},
$$
where $R_1=\prod_{q\ge5,\ v_qb=1,\ q\equiv1(3)}q$. The theorem includes the actual original $p$-primary subgroup even when $p\mid b$. Its proof constructs a fundamental Heegner discriminant of size $\ll N\prod_{q\mid N}(1+q^{-1})$, controls the actual Manin multiplier and period simultaneously, and uses a single integral Heegner index for all primes away from six. No rank-one full-BSD assertion is used. If $R_1=1$ the exponent is $11/3+\epsilon$. If the actual two- and three-Selmer dimensions equal one and two, respectively, the same bound applies to the entire Sha group.

Consequently the lower bounds of this page give
$$
 \frac{P\log(2R)}{(1+t)^2}\ll_\epsilon(2R)^{5+\epsilon};
 \qquad
 p^2\log(2R)\ll_\epsilon(2R)^{5+\epsilon}
 \quad\text{when }1+t<c_1\sqrt P.
$$
The small-$t$ original analytic-rank-one branch is excluded for sufficiently large $p$ in the window $R\le p^{2/5-\delta}$, for any fixed $\delta>0$. If $R_1=1$ use $R\le p^{6/11-\delta}$. This independently proved replacement does not reinstate the stronger universal $p^{2-\delta}$ window withdrawn above. Arbitrarily large $R,t$ and higher analytic rank remain.

## 9. The independent mixed-Cartan replacement

The [complete mixed-Cartan rank-one proof](R2112-mixed-Cartan-Heegner-maps-and-the-actual-rank-one-Mordell-bound.md) now proves, for every cube-free noncube $b$ and actual analytic-rank-one $A_b$, without a local three-isogeny-ratio condition,
$$
 \#\Sha(A_b/\mathbf Q)^{(6)}\operatorname{Reg}(A_b/\mathbf Q)
 \ll_\epsilon2^d|b|^{1/3}(2R)^{1/3+\epsilon}
 \ll_\epsilon\#\mathrm{Cl}(\mathbf Q(\sqrt[3]b))[2](2R)^{1+\epsilon},
$$
where $d=\dim_{\mathbf F_2}\operatorname{Sel}_2(A_b/\mathbf Q)$. All three dyadic valuations and the case $p\mid b$ are included. The proof uses separate auxiliary Heegner twists to control the two small-prime denominators of the same rational quotient, an exact three-adic degree computation for actual nonsplit-Cartan correspondences, and the established potentially ordinary BSD theorem to remove the ordinary part of the Manin coefficient. Its arithmetic appendices include the rank-zero formula and the complete period comparison. It does not use the withdrawn full rank-one BSD preprint.

Under this page's original marked classes, regulator and $1+t<c_1\sqrt P$ hypotheses, bounded $d$ now gives the independent exclusion $R\le p^{2-\eta}$ for sufficiently large $p$. In the negative branch where the actual two-Selmer group has dimension one, this restores that precise small-$R$ window. With unrestricted $d$, the pure cubic two-class bound gives $R\le p^{2/(1+2\theta)-\eta}$ for the published $\theta=0.2784\ldots$. These improvements supersede the weaker windows of §8 in their stated ranges. If the actual Selmer dimensions are one and two at $2,3$, respectively, they bound the entire Sha; otherwise they bound its prime-to-six part.

## Remaining original inputs

The result excludes the original point only under the stated hypotheses. It supplies no absolute upper bound for $R$, no absolute bound for the actual split-pole count $t$, and no universal oddness of the class number of $\mathbf Q(\sqrt[3]b)$. The nonvanishing criteria concern the actual single $b$ and its one collection of local orientations. They cannot be applied by choosing a different twist independently at each prime. Arbitrarily large compatible support, nontrivial cubic-field 2-class groups, higher analytic rank and the other original branches remain part of the problem.
