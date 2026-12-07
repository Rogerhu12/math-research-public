# R2094 — 原正分子支撑、首二进脱层及全部异常深度的有效必要界

## 1. 原对象、准确量词与新增覆盖

固定同一条非 CM 椭圆曲线 $E/\mathbf Q$，写 $J=j(E)$。只使用它的真实 Galois 像、真实二挠点域及真实异常非分裂 Cartan 商。每个异常素数均大于 $37$；$\Pi_K$ 表示同一二次商 $K$ 的最高整数正规化子层之积，$P_{\rm all}$ 表示所有这些层之积。证明对任意有限子积成立，故没有预设异常素数个数的上界。

令 $k$ 为原二挠作用的二次符号域，非平凡时 $D=|\operatorname{disc}k|$；平凡时约定 $k=\mathbf Q,D=1$。定义
$$
 U=\prod_{\substack{q\ge5\\v_qJ>0,\ 3\nmid v_qJ}}q,\qquad
 B=\prod_{\substack{q\ge5\\v_q(J-1728)>0,\ 2\nmid v_q(J-1728)}}q,
$$
$$
 V_e=\prod_{\substack{q\ge5\\v_qJ<0,\ v_2(-v_qJ)=e}}q,\qquad
 V_{(16)}=\prod_{\substack{q\ge5\\v_qJ<0,\ 16\nmid v_qJ}}q .
$$
空积为一。$U$ **只有正赋值的三次活动素数**；任意极点，不论其三整除性，都不计入 $U$。

**定理 A（不同二号商的正分子）。** 设 $k$ 为真正二次域，$K\ne k$。对每个 $\epsilon>0$，存在有效的 $\eta(\epsilon),c_\epsilon>0$，使
$$D\le\Pi_K^{\eta(\epsilon)}
 \quad\Longrightarrow\quad U\ge c_\epsilon\Pi_K^{4-\epsilon}. \tag{A}$$
允许实 $k$，特别包含 $k=\mathbf Q(\sqrt3),K=\mathbf Q(\sqrt{-3})$；也允许 $K=\mathbf Q(i)\ne k$。若单个异常 $p\mid U$，相应 $U/p\gg_\epsilon p^{3-\epsilon}$。$K=k$ 不在 (A) 的量词内。

**定理 B（同二号商的实际首脱层）。** 若 $K=k$ 是原异常商，则 $k$ 为虚二次域，实际二进像存在首个不含于非分裂正规化子的层 $2^m$，其中 $m\in\{2,3,4\}$。每个 $q\ge5$ 的极点赋值都被 $2^{m-1}$ 整除。对每个 $\epsilon>0$ 有有效 $\eta,c_\epsilon>0$，使
$$DU\le\Pi_k^\eta
 \quad\Longrightarrow\quad
 V_{m-1}\ge c_\epsilon\Pi_k^{4-\epsilon}. \tag{B}$$
因此 $V_{(16)}$ 满足同一下界。所选实际赋值层依次为 $2\bmod4$、$4\bmod8$、$8\bmod16$；不任取三者中有利的一层，也不要求原模四投影已经满。

**定理 C（同一曲线的全部商）。** 对任意原 $k$，包括实域和平凡号，令 $P_{\ne k}$ 为商不同于 $k$ 的最高层子积。有绝对有效常数
$$P_{\ne k}\ll(6DU)^C,\qquad
 P_{\rm all}\ll(6BUV_{(16)})^C. \tag{C}$$
且对每个 $\epsilon>0$ 有有效 $\eta,c_\epsilon>0$：
$$DU\le P_{\rm all}^\eta
 \quad\Longrightarrow\quad
 V_{(16)}\ge c_\epsilon P_{\rm all}^{4-\epsilon}. \tag{D}$$
对充分大的 $P_{\rm all}$，(D) 的前提会迫使 $k$ 是该曲线的虚二次异常商，而且 (B) 的同一个实际层 $V_{m-1}$ 已满足 (D)。

以上均为全部有理 $J$ 的必要界。(C) 仍允许 $B,U,V_{(16)}$ 随原曲线增长，(A)、(B)、(D) 的小判别式或小支撑前提不能删除。本条没有证明绝对异常素数界。

## 2. 原始来源核对与完整证明的接口

两份下附证明分别固定自：

- 正分子证明：提交 1d388f10cb2e6369a79705f9de4a8462007708c7，blob bd9290f7e3c79defc0fadf99f1596b13c6c5812c，[原 note](../notes/2026-12-07-a-short-positive-numerator-witness-over-the-varying-two-division-sign-field.md)。
- 首脱层及全商证明：提交 cae86bbeede53d3b47ead4dddbd3a50601de3002，blob 404d62b034c8aa5fb3cecf9720696e4a2723db50，[原 note](../notes/2026-12-07-a-fourth-power-obstruction-on-even-nonquartic-poles-in-the-common-cartan-field.md)。

root 已全文核读这两个版本；首脱层群商、迹的准确二进赋值及原极点惯性另经 kummer 独立核对。下附正文保留全部短理想和、单位扇区、真实惯性及 Tate 素数估量，不仅登记结论。

### 2.1 有效粗起步与全商合并使用的原定理

root 已直接读 [Thorner–Zaman, *An explicit bound for the least prime ideal in the Chebotarev density theorem*, Theorem 1.1, pp.1136–1137](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-p.pdf)。其 $\mathcal Q(L/W)$ 是所选阿贝尔子群的**最大单个角色导子范数**，而非所有角色导子的积；$W$ 是该子群的固定域。定理给出的最小无歧、剩余次数一素数满足
$$
 q\ll D_W^{694}\mathcal Q^{521}
       +D_W^{232}\mathcal Q^{367}[W:\mathbf Q]^{290[W:\mathbf Q]},
$$
常数绝对有效。用于全商时，取 $L=H_2T\mathbf Q(\zeta_{24})$、
$Z=H_2\mathbf Q(\zeta_{24})$、
$A=\langle g\rangle\operatorname{Gal}(L/Z)$。
核为中央指数二群，故 $A$ 阿贝尔；$W=L^A\subset Z$ 的次数有绝对上界。
每个角色的阶与小处基域局部次数都有绝对上界，故二、三处导子亦一致有界；其余素数均为温和导子，给
$D_W,\mathcal Q\ll(6DU)^{O(1)}$。
因此估量不随被合并的 $K$ 数目而恶化。

同一定理也独立支付下附两份证明中的有效粗起步：在那里合成域总次数本就有绝对上界，可取包含所指定元素的循环子群，判别式及最大导子均为实际 $DU$ 或 $DUV$ 的固定次幂。故不需另借未经核读的 least-prime 版本。下附第一源保留其原 LMO 引用，正式证明的此接口由这里已核的定理直接提供。

### 2.2 首脱层确实存在，且产生实际满商

root 已全文核读 [R1934, Proposition 2(2) 及 §5](R1934-integral-cubes-on-eight-Cartan-and-six-CM-values.md)，并直接核读 [Rouse–Zureick-Brown 原文 Theorem 1.1、Remark 1.5 及双值表](https://users.wfu.edu/rouseja/cv/2adic.pdf) 与作者 [X441 页面](https://users.wfu.edu/rouseja/2adic/X441.html)。$X_{\rm ns}^+(16)$ 的两个非 CM 非尖有理值为
$$-\frac{3\cdot18249920^3}{17^{16}},
\qquad
-\frac{7\cdot1723187806080^3}{79^{16}}.$$
其既约极点赋值为 $16$，和原异常 $p>37$ 在每个极点所需的 $p\mid -v_qJ$ 不相容。这是整套分类给出的原像限制，不是数值搜寻。

对首脱层 $m$，$G=(1+2^{m-1}M_2(\mathbf F_2))N_m$、
$N'=1+2O$ 给
$$G/N'\simeq
 (M_2(\mathbf F_2)/\mathbf F_4)\rtimes S_3\simeq S_4.$$
原二挠像满 $S_3$。一个仍满射到 $S_3$ 的真子群只能是补群，而其阶三正规子群固定唯一仿射点，所以补群共轭于 $N_m$ 的像；这违背首脱层定义。因此得到的是实际满 $S_4$。
四循环在前一层位于外半线性陪集，故迹被 $2^{m-1}$ 整除；若再被 $2^m$ 整除，Cayley–Hamilton 会使其平方为被 $N'$ 杀去的标量，和四循环矛盾。准确迹赋值为 $m-1$。

### 2.3 极点、最高层和有效性的保全

正分子比较在原 $k$ 上使用 $\theta$ 与
$\mu\theta$，其中 $\mu=\chi_K\circ N_{k/\mathbf Q}$；奇处 $\mu$ 未歧，三次角的活动恰是 $U$。其理想和模数范数为 $U^2$，所以短和阈值为 $U^{1/2+\delta}$，而实际非零 Frobenius 迹满足 $\Pi_K^2\le4q$。

首脱层比较在原二挠点三次域上使用两个分划稳定子角色。只有所选 $V_{m-1}$ 在大模数中贡献两个非平剩余槽，范数为 $V_{m-1}^2$。非纯三次域的单位扇区估量只依赖签名 $(1,1)$、判别式的多项式界及这两个真实槽，不需假设根式生成元。乘法约化的四循环只给 $\Pi_k\mid q+1$，已用实际 $d_4$ 系数估量剔除，其余见下附完整证明。

全商合并对每个兼容符号指定同一个原三循环，取得同一非零迹能承载的最高层积，再在真正多二次 Galois 群上平均对数。没有假设所有二次字符可以同时取负。最终用 $D\ll B V_{(16)}$，其中奇数赋值极点已经包含于 $V_{(16)}$。全部有效常数来自短和、固定次数非实角色/高重数留数以及上述有效最小素数定理；本条不借 Siegel 无效常数。

## 3. 完整证明 A：正分子支撑

### A fourth-power lower bound on the positive cubic support over a slowly varying two-division field

Let $E/\mathbf Q$ be non-CM with rational $J=j(E)$ and let $k$ be its quadratic two-division sign field. Write $D=|\operatorname{disc} k|$, and let $K\ne k$ be an actual exceptional nonsplit-Cartan quotient. Write $P=\Pi_K$ for the product of the highest integral levels of all exceptional primes $p>37$ of this same curve with this same quotient. As usual it suffices to handle any finite subproduct. Put
$$U=\prod_{\substack{q\ge5\\v_q J>0,\ 3\nmid v_q J}}q.$$
For every $\epsilon>0$ there are effective constants $\eta(\epsilon)>0$, $c_\epsilon>0$ such that
$$                 D\le P^{\eta(\epsilon)}\quad\Longrightarrow\quad
                    U\ge c_\epsilon P^{4-\epsilon}.                              \tag{1}$$
No prime in the denominator of $J$ contributes to $U$, regardless of its valuation. For an individual exceptional $p$ in this range, $U/p\gg_\epsilon p^{3-\epsilon}$ if $p\mid U$. For fixed $k$ the result holds for all sufficiently large $P$. In particular the real mirror $k=\mathbf Q(\sqrt3), K=\mathbf Q(\sqrt{-3})$ and the imaginary Gaussian quotient $K=\mathbf Q(i)$ with $k\ne K$ are allowed. The independent-sign case $K\not\subset k(i)$ already has a fourth-power bound on $D$ alone, with an ineffective constant. The present result supplies a different, effective obstruction on the positive numerator, including the mirror and Gaussian cases where that sign comparison does not apply. The common field $K=k$ is not covered.

#### The two actual characters on $k$

The preceding nonabelian comparison is [R1325, §§1–3](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md). For the curve in question $H=\mathbf Q(E[2])$ has group $S_3$, because the mod-two image is transitive and has nontrivial sign. Take a faithful cubic character $\theta$ of $H/k$; its conjugate under the other embedding of $k$ is its inverse. Let $\mu=\chi_K\circ N_{k/\mathbf Q}$. This is nontrivial since $K\ne k$. At every odd prime of $k$ it is unramified: each odd prime ramifying in $K$ ramifies in $k$ by [R1318 §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md), and over an odd local field the two ramified quadratic characters have the same inertia character. The dyadic conductor of $\mu$ is bounded absolutely, including when $2$ ramifies in $k$. For a nontrivial archimedean sign we use totally positive generators below.

At $q\ge5$ the conductor of $\theta$ occurs precisely when the original geometric inertia on $E[2]$ has order three. At a pole of $J$ the Tate representation stabilizes a nonzero two-torsion line and its inertia has order at most two. At a potentially good prime the semistability defect is $12/\gcd(12,v_q\Delta_{\min})$. The order-three inertia acts faithfully on $E[2]$; for example the reduction kernel in $\operatorname{GL}_2(\mathbf Z_2)$ is pro-two. Thus the third-power condition is exactly $v_qJ>0$, $3\nmid v_q J$. At all these primes $k/\mathbf Q$ is unramified, since the nontrivial mod-two inertia is a cyclic group of order three. Both primes over a split $q\mid U$ ramify with conductor exponent one, and at an inert $q$ its degree-two prime ramifies with exponent one. This also holds at an exceptional prime itself when it belongs to $U$. The same assertions apply to $\xi=\mu\theta$. All conductors at $2,3$ are bounded powers of $6\mathcal O_k$: the local fields and characters occur in extensions of uniformly bounded degree at these fixed primes. Hence the conductor norm away from $6$ of either $\theta$ or $\xi$ is $U^2$.

Compare ideals over $k$ using $\zeta_k L_k(\xi)$ and $L_k(\mu)L_k(\theta)$. An unramified prime ideal can have unequal local factors only if $\mu=-1$ and $\theta\ne1$. Such a prime ideal away from $2,3,D,U$ has residual degree one over $\mathbf Q$, since $\chi_K(q^2)=1$. Its rational prime $q$ is split in $k$, inert in $K$, and a Frobenius lift makes a three-cycle on $E[2]$. Tate reduction is impossible since the trace on $E[2]$ would be $1+q=0\bmod2$. As in R1325 preserve this Frobenius lift in a finite totally ramified good-reduction extension: its good special fiber over $\mathbf F_q$ has an odd integral trace $a_q$. The residue prime $q>3$ cannot itself be exceptional by potential supersingularity and the prime-field trace zero there. At every integral Cartan level in $P$ the same element lies outside the Cartan, so $P\mid a_q$ and $P^2\le4q$.

#### Short ideal sums on quadratic fields of either signature

Write $H_0=20+U$. We show, for each $0<d<1/20$ and a sufficiently small effective $a_d>0$, that for $D\le H_0^{a_d}$ and $Y_*=H_0^{1/2+d}$,
$$
 \sum_{N\mathfrak a\le y}^{(S)}\chi(\mathfrak a)\ll_d y H_0^{-c_d}
 \quad (Y_*\le y\le H_0^{30}),\qquad
 \sum_{N\mathfrak a>Y_*}^{(S)}\frac{\chi(\mathfrak a)}{N\mathfrak a}
       \ll_d H_0^{-c'_d}\qquad(\chi=\theta,\xi).                       \tag{2}
$$
Here $S$ consists of all prime ideals above $6DU$. Constants throughout are effective. We give the varying-field details, complementing [the norm disk calculation over the Eisenstein integers](R2086-fourth-power-conductor-scales-from-the-original-cubic-and-four-cycle-detectors.md) and [the unit sectors over a pure cubic field](../notes/2026-12-07-the-pure-cubic-ideal-lattice-and-fourth-power-contact-for-the-eisenstein-quotient.md).

Choose a representative $\mathfrak b$ of each (narrow in the real case) ideal class with norm $n\ll D^{3/2}$. In the real case multiply an ordinary Minkowski representative, when necessary, by the principal ideal of $\sqrt d_0$ for $k=\mathbf Q(\sqrt{d_0})$, which has opposite signs at the two embeddings and norm $d_0\le D$. Every ideal in the associated inverse class is $(\alpha)/\mathfrak b$, with $\alpha\in\mathfrak b$. In the imaginary case take one complex sector modulo the finitely many roots of unity. In the real case use both real embeddings positive and restrict
$$
   t(\alpha)=\tfrac12\log(\sigma_1\alpha/\sigma_2\alpha)
      \in[0,R^+),
$$
where $R^+=\log\varepsilon^+$ for a fundamental totally positive unit with first embedding greater than one. Split this interval into $\lceil R^+\rceil$ equal subintervals of lengths bounded away from zero and at most one. The product of class number and number of sectors is $D^{O(1)}$ by the quadratic class number formula (the upper bound on $L(1,\chi_k)$ is effective). $R^+$ is bounded below absolutely because the trace of such a unit is an integer at least three. A real sector starting at $t_j$ is normalized by $g_j=(e^{-t_j},e^{t_j})$. In both signatures the body $|N\alpha|\le Y=yn$ in a sector becomes a region of diameter $O(\sqrt Y)$, with boundary length $O(\sqrt Y)$ and a uniform Lipschitz parametrization. The real determinant is one. In either normalized metric distinct points in a coset of an integral ideal $\mathfrak h$ have separation $\gg (N\mathfrak h)^{1/2}$ by the nonzero norm bound. Therefore lattice counting gives volume divided by covolume with error $O(1+\sqrt Y)$, uniformly also in a translate; a boundary strip of width $w$ contains $O((w+1)\sqrt Y+(w+1)^2)$ points. [Widmer, Theorem 2.2](https://www.math.tugraz.at/~widmer/Publications/Narrow_Lipschitz.pdf).

Split $\alpha$ into residues modulo $L\mathcal O_k$ where $L=6^C n^2$ with an absolute sufficiently large $C$. This determines membership in $\mathfrak b$ and gives a fixed local phase (possibly zero) for the ideal at all conductor primes above $6n$. Indeed choose one positive $\alpha_0\in\mathfrak b$ with the same local valuations as $\mathfrak b$ at every conductor prime by weak approximation; compare the unit residues of $\alpha/\alpha_0$. At the primes dividing $6n$, $v(L)\ge v(\mathfrak b)+v(\mathfrak f_{\rm small})$; at the others $\alpha_0$ is a unit. For each fixed residue the remaining coefficient is a constant of modulus at most one times a primitive character on $\mathcal O_k/\mathfrak m$, with $Q=N\mathfrak m=m^2$ and $U/n\le m\le U$. This character is nontrivial on both components over each split $q\mid m$ and on the degree-two residue field at each inert one. We first only delete primes over $6$.

Put $\lambda=d/100$, fix an integer $r>100/\lambda$, and let $V=\lceil Q^{1/(2r)}\rceil$. For the shifts $\alpha\mapsto\alpha+Luv$ use rational integers $1\le v\le V$ and algebraic integers $u$ from the same real sector as $\alpha$ (any fixed full-width sector in the imaginary case), with $U_1/2<|Nu|\le U_1$ and $(u,\mathfrak m)=1$. Their count is $\gg U_1D^{-1/2}H_0^{-o(1)}$ for $U_1\ge H_0^{3\lambda}$ and $a_d$ sufficiently small, by the preceding count and ideal Möbius inclusion-exclusion. Its error is $O(H_0^{o(1)}(1+\sqrt{U_1}))$. The boundary error per shift is $O(YH_0^{-\lambda})$ provided $L^2V^2U_1\ll Y H_0^{-2\lambda}$.

The complete $2r$-moment over $\mathcal O_k/\mathfrak m$ is
$$
 \sum_x\left|\sum_{v\le V}\chi_{\mathfrak m}(x+Lv)\right|^{2r}
 \ll_{r,\gamma} H_0^\gamma \big(QV^r+\sqrt Q\,V^{2r}\big).
$$
For tuples with no singleton use the first term. Otherwise fix one singleton $v_i$. In the two finite fields above a split prime or the one quadratic residue field above an inert prime the Weil bound saves a rational factor $q$, unless a difference $v_i-v_j$ is $0\bmod q$. Summing losses over $d'\mid(m,\prod_{j\ne i}(v_i-v_j))$, distribute its primes to $d'_j\mid v_i-v_j$. The actual differences are nonzero; hence a condition with $d'_j>V$ costs no tuples and any other costs at most $2V/d'_j$ choices. The remaining factor is $H_0^{o_r(1)}$. This is valid for real quadratic $k$ and complex quadratic $k$ alike.

For $Y<\sqrt Q H_0^\lambda$, take
$$ U_1=\min\{Y/(C L^2V^2H_0^{2\lambda}),\ Q/(CY)\}. $$
With $C$ sufficiently large, then $a_d$ sufficiently small, one has $U_1\gg H_0^{3\lambda}$ and $YU_1\gg\sqrt Q H_0^{4\lambda}$. For two equal ratios $\alpha/u\bmod\mathfrak m$ the difference $\alpha u'-\alpha'u$ has absolute norm $O(YU_1)<Q$ by using $g_j^2$ on the real products. Thus the ratios are equal in $k$. There are $O(YU_1)$ possible nonzero cross products, each with $H_0^{o(1)}$ choices of the two ideal factorizations. The unit multiplicity per factor is bounded by the length-one sector and the unit spacing. Thus $\sum I^2\ll YU_1H_0^{o(1)}$ for the ratio multiplicities, and $\sum I\ll Y|\mathcal U|$. Hölder gives after averaging shifts a bound
$$
 Y\left[O(H_0^{-\lambda})+D^{O(1)}H_0^{o(1)}
      \left((Q/V^r+\sqrt Q)/(YU_1)\right)^{1/(2r)}\right].
$$
For $Y\ge\sqrt Q H_0^\lambda$ use just one allowed $u$ with $U_1=H_0^{3\lambda}$. A ratio coset contains $O(1+Y/Q)$ points by separation; the parenthesis in the display is then replaced by $(Q/V^r+\sqrt Q)(Y^{-1}+Q^{-1})$. This saves a fixed power. Summing $D^{O(1)}$ classes, sectors and residue classes and using $Y\le D^{O(1)}y$ gives (2)'s first assertion before deleting all of $S$. For the remote tail, splitting into the complete $\mathfrak m$ residues makes the volume main terms cancel; the bound is $\ll D^C H_0^2(1+\sqrt y)$ for absolute $C$. Additional Möbius deletion over $S$ costs $H_0^{o(1)}$ terms. For the intermediate estimate separate divisors of norm above $H_0^{d/2}$ (use $\sum_{N\mathfrak a\le z}1\ll z\log(2z)$) and use the intermediate estimate with $d/2$ for the others. The remote bound survives with this $H_0^{o(1)}$ factor. Partial summation up to $H_0^{30}$ and then the convergent remote tail prove (2).

#### Returning to a degree-one prime of good type

The same class/sector count with the bounded finite character $\mu$ or the principal character gives
$$
 \sum_{N\mathfrak a\le y}^{(S)}1=\varkappa_S y+O(D^C H_0^{o(1)}(1+\sqrt y)),\qquad
 \sum_{N\mathfrak a\le y}^{(S)}\mu(\mathfrak a)=O(D^C H_0^{o(1)}(1+\sqrt y)).
$$
Before the additional Möbius deletion, each finite residue and sector has a linear main term; their total coefficient is the residue of its Hecke series at one by partial summation, hence zero for $\mu$. For the principal character $\varkappa_S\gg D^{-1/2}H_0^{-o(1)}$ effectively by the quadratic class number formula and the removed Euler factors. The additional divisors cost at most the number of squarefree ideal divisors over $6DU$, which is $H_0^{o(1)}$.

Fix a small $\delta_0>0$, put $X=H_0^{1/2+\delta_0}$, and take $d<\delta_0/8$. For each convolution sum over $N(\mathfrak a\mathfrak b)\le X$, first remove the long variable of $\theta$ or $\xi$ beyond $Y_*$, using (2) at its two endpoints; the cost is $O(XH_0^{-c_d}\log^2(2X))$. With that variable short, count $\mu$ or the principal variable by the last display. The aggregate error is $\ll D^C H_0^{o(1)}(Y_*+\sqrt{X Y_*})$, since the number of ideals of norm $n$ is at most $d_2(n)$. Restore $L_k^{(S)}(1,\xi)$ by (2). Thus the two rationally normed sums have difference
$$ X\varkappa_S L_k^{(S)}(1,\xi)+O(XH_0^{-c}) $$
after shrinking $a_d$. The residue is effective: $HK/\mathbf Q$ is normal of group $S_3\times C_2$, its discriminant is $(2DU)^{O(1)}$ by the actual tame inertia types and bounded local degrees at $2,3$. The irreducible selfdual degree-two induction of $\xi$ occurs twice in its zeta function, so it cannot carry the possible simple exceptional zero; the standard effective near-one logarithmic lower bound applies exactly as for the higher-multiplicity Artin factor of [R2040 §2](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md). Alternatively use the nonreal sixth-order Hecke-character lower bound of [R251 §3, Lemma 251.2](R251-joint-euler-detector-and-uniform-integral-j-conductor-growth.md) with varying quadratic discriminant in the analytic conductor. Removing $S$ loses only $H_0^{o(1)}$. Choosing $a_d$ still smaller ensures the factor $D^{-1/2}$ is absorbed by the error saving. At least one prime ideal of the desired type therefore exists through $X$, for sufficiently large $H_0$, and §1 gives $P^2\le4X$.

Finally no ineffective preliminary lower bound on $U$ is needed. If $D\le P^\eta$ but $D>H_0^{a_d}$ for the fixed exponent just obtained, a coarse **effective** bound $P^2\ll (2DU)^C$ suffices to exclude this case for small enough $\eta$. Indeed the character $\mu$ and $\theta$ are independent quadratic and cubic characters on $G_k$. Specifying $\mu=-1,\ \theta\ne1$ is a nonempty conjugacy class in $\operatorname{Gal}(HK/\mathbf Q)$ with three-cycle on $E[2]$ and $K$-sign negative. Pass to the compositum with $\mathbf Q(\zeta_{24})$ and choose the conjugacy class of any lift. Both 2 and 3 ramify in this compositum. The effective least-prime theorem of [Lagarias–Montgomery–Odlyzko](https://doi.org/10.1007/BF01390234) supplies an unramified rational prime $q\ge5$ of this class with $q\ll(2DU)^{C'}$. The same degree-one trace argument applies. An initial bound $P\ll(2DU)^C$ implies $U\gg P^{1/(2C)}$ when $\eta$ is small; then $D\le H_0^{a_d}$. Bounded conductors give finitely many such fields, with the same effective prime bound. Renaming $\delta_0,\epsilon$ proves (1).

The earlier bound [R1325 (VL.1)](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) allowed general $D$ with a weaker exponent on $U$. Bounds on the rational cubic class of $J$ count poles of valuation not divisible by three; they cannot be substituted for the positive support in (1) when denominators are unrestricted.


## 4. 完整证明 B–D：首脱层、极点赋值层与全部原商

### The positive cubic support and poles of valuation two modulo four in the common-field case

Let $E/\mathbf Q$ be non-CM, $J=j(E)$, and suppose its nontrivial quadratic two-division sign field $k$ is an actual exceptional nonsplit-Cartan quotient $K$. Write $D=|\operatorname{disc}k|$. Let $P=\Pi_K$ be the product, for this same $E,K$, of the highest integral normalizer levels at the exceptional primes $p>37$. The proof works for every finite subproduct. Put
$$
 U=\prod_{q\ge5,\ v_qJ>0,\ 3\nmid v_qJ}q,\qquad
 V=\prod_{q\ge5,\ v_qJ<0,\ v_qJ\equiv2\bmod4}q .
$$
Let $N$ denote the actual $S_4$-factor of the projective four-division field, as constructed in [R1321 §1](R1321-original-projective-four-torsion-sextic-and-entangled-discriminant.md). Here “factor” specifies a fixed homomorphism to $S_4$ and allows a proper image. For each $\epsilon>0$ there are effective $c_\epsilon,\eta(\epsilon)>0$ such that
$$
 D U\le P^{\eta(\epsilon)},\quad \operatorname{Gal}(N/\mathbf Q)=S_4
 \quad\Longrightarrow\quad V\ge c_\epsilon P^{4-\epsilon}.                 \tag{1}
$$
The final two sections remove the image hypothesis by retaining the first escaping level among four, eight and sixteen, and give the corresponding bound for all exceptional primes of the same curve. At level four alone, without the full-image hypothesis, the conclusion is $V=1$ or the same lower bound. In fact $V>1$ forces the required image to be full. All primes in $V$ are different from every exceptional prime of the curve. Thus even a pole of valuation divisible by four makes no contribution to the lower bound. If $D$ and the positive cubic support are fixed, every sufficiently large exception with $V=1$ must have proper four-division projection.

#### The original inertia and four-cycle

The transported action on the nonzero points of $E[2]$ is surjective onto $S_3$: a rational two-isogeny is excluded for an exceptional $p>37$, and the sign is nontrivial. The quotient $\operatorname{GL}_2(\mathbf Z/4)/\{\pm I\}=S_4\times C_2$ of R1321 has reduction $S_4\longrightarrow S_4/V_4=S_3$; the second direct factor reduces to one. The sign of the $S_4$ permutation is $\chi_k$. Consequently the image in $S_4$ surjects onto $S_3$. Its intersection with $V_4$ is either trivial or $V_4$, since $S_3$ permutes the three nonzero elements transitively.

At a rational $q\ge5$ of potentially multiplicative reduction the projective tame inertia on $E[4]$ is generated by an upper unipotent with upper entry $-v_qJ$; a quadratic Tate twist is projectively trivial. The determinant on inertia is one. At each such pole $k=K$ is unramified: potential multiplicative reduction at a prime different from the exceptional $p$ gives scalar inertia projectively at $p$ (the unipotent has order one in the prime-to-$p$ normalizer), and the curve is potentially good supersingular at the exceptional prime itself. Because $k=\mathbf Q(\sqrt{J-1728})$, $v_qJ$ is even. If it is two modulo four the four-division projection is a nontrivial translation in $V_4$, hence a double transposition; otherwise it is trivial. This proves that $V>1$ forces the full $S_4$. At a potentially good $q\ge5$ the semistability defect is $12/\gcd(12,v_q\Delta_{\min})$. Geometric automorphisms give projective inertia of order three only at $q\mid U$, and order two only for an order-four automorphism. Its square is $[-1]$; it acts on $E[2]$ as a transposition (an element of $1+2M_2(\mathbf Z_2)$ has square congruent to $I\bmod4$). Thus this last case has $q\mid D$ and its projective $S_4$ inertia is a transposition. Projective inertia of an automorphism of order six is of order three and maps to a three-cycle on the two-division points. It follows that outside $6DU$ the only ramified primes in $N$ are precisely $q\mid V$, with inertia generated by a double transposition. The sets of primes dividing $D,U,V$ are pairwise disjoint outside $2,3$. There is a uniform estimate $|\operatorname{disc}N|\ll(2DUV)^C$, by tame ramification away from $2,3$ and the fixed degree bound at $2,3$.

Suppose henceforth that the $S_4$ image is full. A four-cycle of its arithmetic Frobenius at $q$ lifts to an element on $E[4]$ with even trace. If its trace were zero modulo four, Cayley–Hamilton would give a scalar square, whereas the projective element has order four regardless of the independent determinant sign. Thus the trace is two modulo four and its $K=k$ sign is negative. For a potentially good $q\ge5$ one may choose the same actual lift and reach good reduction over a totally ramified extension, preserving the residue field $\mathbf F_q$ and this Frobenius: after quotient by the kernel of finite inertia on a prime-to-$q$ Tate module, the closure of the chosen lift maps isomorphically onto the procyclic residue Galois group. The chosen closed subgroup has finite index in that quotient. Néron–Ogg–Shafarevich gives the desired model. Its integer trace $a_q$ is two modulo four, and $q$ differs from each exceptional $p$ by supersingularity at $p$ and the trace-zero criterion over $\mathbf F_p$, $p>3$. At each highest normalizer level the outer coset has trace zero, so $P\mid a_q$ and $P^2\le4q$. At a pole $q$, the trace at every exceptional level is $\pm(1+q)$ and hence $P\mid q+1$. These two statements apply to the same prime and the same original curve.

#### The cubic field, two local conductor slots, and the uniform short sum

Let $F$ be the cubic field of a nonzero two-division point, equivalently one fixed by a partition stabilizer $D_8\subset S_4$. Its quadratic resolvent $k=K$ is imaginary, so $F$ has signature $(1,1)$. The primes of $V$ are unramified in $F$. At an odd tame prime of the cubic field the discriminant exponent equals the index of inertia in the three-letter permutation action. Thus $|\operatorname{disc}F|\ll D U^2$: at $q\mid D$ there is one transposition, at $q\mid U$ one three-cycle; the factors at $2,3$ are bounded absolutely.

On $D_8$ take $\nu$ cutting out its rotation subgroup of order four, and put $\mu=\chi_k\circ N_{F/\mathbf Q}$. The two induced representations $\operatorname{Ind}\nu=\rho$ and $\operatorname{Ind}(\nu\mu)=\sigma$ are the rotational and standard $S_4$ representations, with $\rho=\sigma\otimes\chi_k$. Indeed an alternating coordinate line of the standard representation for the chosen partition has three monomial translates spanning the representation, and tensoring its character by $\chi_k$ gives $\nu$. For the three partitions any double transposition belongs to the rotation subgroup of exactly one stabilizer and acts by $-1$ under $\nu$ on the other two. Since $F$ is unramified at $q\mid V$, the local conductor at such a $q$ consists of two degree-one primes or one degree-two prime; each of its residue-field characters is nontrivial quadratic. The residue ring is respectively $\mathbf F_q^2$ or $\mathbf F_{q^2}$. Both $\nu$ and $\mu\nu$ have this same large conductor of norm $V^2$ away from $6DU$. At every $q\ge5$ dividing $DU$ the two quadratic characters are tame, so their remaining conductors divide $C_0\operatorname{rad}(DU)\mathcal O_F$, where $C_0$ is a fixed power product of $2,3$. We can increase $C_0$ when deleting full local factors.

We detail the uniformity needed to apply the three-dimensional ideal-sum calculation in [the pure cubic ideal-lattice proof, §§2–3](../notes/2026-12-07-the-pure-cubic-ideal-lattice-and-fourth-power-contact-for-the-eisenstein-quotient.md). It uses one real and one complex place, a polynomial bound on discriminant, and the two nontrivial residue slots just proved. It does not require a power basis or a radical generator. Put $T=2DU$, $H=20+V$, and $S=\{q:q\mid6DUV\}$. For any fixed $d>0$ one can choose effective $a_d,c_d>0$ so that $T\le H^{a_d}$ implies, for $\chi=\nu,\mu\nu$,
$$ \left|\sum_{N\mathfrak a\le y}^{(S)}\chi(\mathfrak a)\right|
 \ll_d y H^{-c_d}\quad(H^{1/2+d}\le y\le H^{30}),                         \tag{2}$$
and the tail of $L_F^{(S)}(1,\chi)$ after $H^{1/2+d}$ is $O_d(H^{-c'_d})$.

To see the exact substitutions, choose ordinary ideal-class representatives $\mathfrak b$ of norm $n\ll T^C$ by Minkowski. The effective class-number and regulator upper bound $h_F(1+R_F)\ll T^C$ follows from the class-number formula and the effective near-one upper bound for $L(s,\operatorname{Std}_{S_3})$ in $\zeta_F=\zeta L(s,\operatorname{Std}_{S_3})$, or the classical fixed-degree upper bound. Positive real generators of $\mathfrak a\mathfrak b$ run through one unit interval of length $R_F$. Partition it into $O(1+R_F)$ pieces of length at most one and bounded below absolutely; the shortest nontrivial degree-at-most-three unit has height bounded away from zero effectively. The sector transform $(e^{-t},e^{t/2})$ leaves norm and real covolume unchanged, for both the domain and the integral translates. For the two products in the energy estimate use its square.

Resolve each generator into classes modulo $L=C_0\operatorname{rad}(DU)n^2$; this freezes all small Euler and character data, and costs at most $T^C$ classes. At $q\mid n$ the factor $n^2$ allows the valuation of the chosen class representative as well as its tame conductor; for simple coprimality tests one may also multiply $L$ by a further constant supported at $2,3$. At the remaining modulus $\mathfrak m$, $Q=N\mathfrak m=m^2$ with $V/n\le m\le V$. For each singleton integer shift $v_i$ in the completed $2r$-th moment the exceptional rational primes divide $\prod_{j\ne i}(v_i-v_j)$. The product residue ring above loses at most $q$ from the square-root bound for each exceptional $q$. Assigning its divisors among genuinely nonzero differences costs $H^{o(1)}$ and gives $O_{r,\gamma}(H^\gamma(Q W^r+\sqrt Q W^{2r}))$ for $1\le v\le W=\lceil Q^{1/(2r)}\rceil$. In the preceding proof's formula (6) every class, sector, modulus and translation-boundary factor outside this expression is now at most $T^{O(1)}$. More explicitly take $\lambda=d/100$, $r>100/\lambda$, $Y=ny$. If $Y<\sqrt Q H^\lambda$ use same-sector averaging with $N u\le \min(Y/(C L^3 W^3 H^{3\lambda}),Q/(CY))$. These choices give $Y\max Nu\gg\sqrt Q H^{4\lambda}$ and keep every normalized shift $Luv$ within the stated Lipschitz boundary budget. Coinciding quotients give the exact equality $\alpha u'=\alpha'u$ since the norm of the difference is $<Q$. The normalized products yield $O(Y\max Nu\, H^{o(1)})$ for the energy; each ideal factorization contributes only $O(1)$ units in the fixed logarithmic piece. For larger $Y$ use a single coprime multiplier selected in the same sector with $N u\le H^{3\lambda}$ and residue multiplicities $O(1+Y/Q)$. The resulting saving survives all the $T^{O(1)}$ factors after shrinking $a_d$. The direct period bound in the remote range is $T^C H^2(1+y^{2/3})$, integrable after partial summation from $H^{30}$. The rational-prime Möbius deletion at $S$ costs $H^{o(1)}$ as in the cited proof, applying the $d/2$ estimate for short divisors. This proves (2) and its tail with effective constants.

#### The rational coefficients, Tate primes and the conclusion

Compare the actual rational Euler products
$$\zeta^{(S)}(s)L_F^{(S)}(s,\nu),\qquad
  L^{(S)}(s,\chi_k)L_F^{(S)}(s,\mu\nu).$$
Their local virtual trace is $4$ on four-cycles and zero elsewhere. A power of a permutation in $S_4$ can be a four-cycle only if the permutation itself is one, so at every other unramified prime their entire Euler factors agree. The $\rho$ factor occurs three times in $\zeta_N$ and all other nontrivial $S_4$ factors are entire Hecke inductions or twists thereof. The effective Stark bound of [R2040 §2](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md), applied to this actual $N$, gives $L_F(1,\nu)\gg 1/\log(3DUV)$. Removing $S$ loses at most $H^{o(1)}$ when $T\le H^{a_d}$.

For a small fixed $\delta>0$ take $X=H^{1/2+\delta}$ and $d=\delta/10$ in (2). The sharp-cutoff difference of the rational coefficients through $X$ is
$$ X\prod_{q\in S}(1-1/q)L_F^{(S)}(1,\nu)+O_\delta(X H^{-c_\delta}).$$
Indeed the cutoff for the cubic factor on the positive side is $H^{1/2+d}$ by (2); the principal rational count for each shorter ideal carries just $O(2^{|S|})$ error. For the negative side every rational interval of $\chi_k$ after deletion has sum $O(D\,2^{|S|})$, by periodicity and Möbius. Rational variables longer than $H^d$ contribute $O(X D H^{-d+o(1)}\log^2(2X))$ after summing the short ideals; the remaining long cubic variables are bounded at both endpoints by (2), and the two short ranges together cost $O(H^{1/2+2d+o(1)})$. Shrink $a_d$ to absorb $D$ in the first estimate. The main term therefore dominates and, with effective constants, the difference is $\gg_\gamma X H^{-\gamma}$ for every fixed $\gamma>0$.

If no potentially good four-cycle has $q\le X$, every nonzero rational coefficient difference is supported on an integer multiple of a prime $q\equiv-1\bmod P$ by §1. Each side is bounded by the ordinary four-fold divisor function $d_4(n)$, giving total
$$ \ll X\log^3(2X)\sum_{2\le lP-1\le X}(lP-1)^{-1}
 \ll X\log^4(2X)/P .$$
Here the sum includes $l=1$ when $P-1\le X$. This is the genuine potentially multiplicative sieve of [R2042 §3](R2042-cubic-resolvent-and-all-depths-for-every-non-eisenstein-original-quotient.md) in rational-prime variables; it uses $d_4(qm)\le4d_4(m)$. If $P\le H^{1/8}$, $P^2\le X$ already; otherwise the preceding bound contradicts the main term with $\gamma<1/8$. Hence $P^2\le4X$.

To reach the small-$T$ hypothesis effectively from $DU\le P^\eta$, first prescribe a four-cycle in $N$ and lift it to $N(\zeta_{24})$ to exclude residue characteristics $2,3$. Effective least-prime Chebotarev gives $q\ll(2DUV)^C$, and either $P\le2\sqrt q$ or $P\le q+1$. Thus $V\gg P^{c_0}$ when $\eta$ is small, for some absolute effective $c_0>0$. Now $T\le H^{a_d}$ for sufficiently small $\eta$. Taking $\delta$ sufficiently small in $P^2\ll H^{1/2+\delta}$ gives (1).

[R1325 §5](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) gives the earlier four-torsion trace comparison for integral $J$; [R1327 §1](R1327-original-fixed-two-division-sign-and-cube-class-genus-two.md) handles failure of full mod four for a fixed pair of two-division sign and rational cube class. Formula (1) allows arbitrary denominators and puts only the poles of valuation two modulo four on its right. In the proper-image branch it makes no assertion that $D$ or the rational cube class stays fixed.

#### The first failure of the nonsplit normalizer removes the image hypothesis

Write $V_e=\prod_{q\ge5,\,v_qJ<0,\,v_2(-v_qJ)=e}q$ and $V_{(16)}=\prod_{q\ge5,\,v_qJ<0,\,16\nmid v_qJ}q$. For the same original $K=k$ there is $m\in\{2,3,4\}$ determined by the actual two-adic image such that every pole at $q\ge5$ has $2^{m-1}\mid v_qJ$ and
$$ D U\le P^{\eta(\epsilon)}\quad\Longrightarrow\quad
               V_{(16)}\ge V_{m-1}\ge c_\epsilon P^{4-\epsilon}.           \tag{3}$$
Thus the first possible valuation stratum is itself large when $DU$ is small. In the two cases where level four fails the strata are $4\bmod8$ and $8\bmod16$, respectively.

At level two the nonsplit normalizer is all of $\operatorname{GL}_2(\mathbf F_2)$. At level sixteen the actual image lies in no conjugate of the nonsplit normalizer by [R1934, Proposition 2(2) and §5](R1934-integral-cubes-on-eight-Cartan-and-six-CM-values.md). The complete list of non-CM rational $j$ values on $X_{\rm ns}^+(16)$ has reduced denominator valuation $16$ at $17$ or $79$, incompatible with the Tate condition at an exceptional prime $>37$. See [Rouse–Zureick-Brown, Theorem 1.1, Remark 1.5 and §8.3](https://users.wfu.edu/rouseja/cv/2adic.pdf). Take the first $m$ for which there is no such containment at $2^m$. Lift the basis of the preceding containment to $R=\mathbf Z/2^m$ and set $O=R[\zeta_3]$. Its normalizer is $N_m=O^\times\rtimes\langle\sigma\rangle$, where $\sigma$ is the unramified involution. The normalizer maps onto the normalizer at the preceding level. Its full preceding-level preimage is $G=K_*N_m$, where $K_*=1+2^{m-1}M_2(\mathbf F_2)$. The subgroup $N'=1+2O$ is normal in $G$: it is the kernel of $N_m\longrightarrow N_1$ and commutes with $K_*$ since it reduces to the identity. Also $K_*\cap N_m=1+2^{m-1}O$. Hence
$$ G/N'=(M_2(\mathbf F_2)/\mathbf F_4)\rtimes
             (\mathbf F_4^\times\rtimes\langle\sigma\rangle)\simeq S_4.   \tag{4}$$
In fact $\operatorname{End}_{\mathbf F_2}(\mathbf F_4)=\mathbf F_4\oplus\mathbf F_4\sigma$. On the quotient a scalar $z\in\mathbf F_4^\times$ acts by $z/\bar z$ and the involution by conjugation. This is the faithful $S_3$ action on the two-dimensional translation space; (4) acts on its four affine points. The sign of (4) is the mod-two sign. The actual image surjects onto $S_3$. Every proper subgroup of (4) mapping onto $S_3$ is a complement since the translation module is irreducible. Its normal subgroup of order three fixes a unique affine point, hence the complement stabilizes that point. All these stabilizers are conjugate to the image of $N_m$, and have as preimages exactly conjugates of $N_m$. The defining choice of $m$ excludes every one of them. Thus the image of the actual Galois group in (4) is full.

Every odd scalar belongs to $N'$. If a representative of a four-cycle had trace zero modulo $2^m$, Cayley–Hamilton would make its square a scalar, contrary to (4). Its trace actually vanishes modulo $2^{m-1}$ since it belongs there to the nontrivial semilinear coset of the Cartan. Thus the exact trace valuation is $m-1$. For §1 it suffices that the trace is nonzero. To identify inertia let $n=-v_qJ>0$ at a pole $q\ge5$. The common-field condition makes $n$ even, as in §1. If $e=v_2(n)<m-1$, reduce the preceding normalizer containment to $2^{e+1}$. Upon removing its scalar sign, the genuine tame transvection is $1+2^e X$, with $\bar X$ a nonzero rank-one nilpotent. It reduces to the identity modulo two; therefore it would be in $O^\times$ at this level and its last nonzero layer would belong to $\mathbf F_4$. That field contains no nonzero nilpotent. Hence $e\ge m-1$. When $e=m-1$, $\bar X$ is nonzero modulo $\mathbf F_4$, giving a nontrivial translation, hence a double transposition in (4). When $e\ge m$, inertia is trivial. At potentially good primes $q\ge5$, an order-four automorphism still has scalar square and mod-two transposition, hence projects to a transposition. An automorphism of projective order three maps to a three-cycle on the two-division points. Scalar inertia maps to one. This also handles reduction at the exceptional primes using the two-adic representation there.

The cubic field $F$ of a nonzero two-division point still has signature $(1,1)$ and $|\operatorname{disc}F|\ll D U^2$. The two partition-stabilizer characters of (4) again induce the rotational and standard representations. Their large conductor at every $q\mid V_{m-1}$ has precisely two nontrivial residue slots of total degree two; at $q\mid DU$, $q\ge5$, both conductors are tame and divide the rational local prime ideal. At $2,3$ absolute bounded field degrees give the same $C_0$. The true $S_4$ field has discriminant $\ll (6DUV_{m-1})^C$. Hence the class-representative bound, sector proof (2), finite modulus $C_0\operatorname{rad}(DU)n^2$ and the $D$ periodicity cost on the rational side all carry over with $V_{m-1}$ replacing $V$. The effective Chebotarev initialization over the $S_4$ field with $\mathbf Q(\zeta_{24})$ again gives $P\ll(6DU V_{m-1})^C$. Under $DU\le P^\eta$ this starts the Burgess estimate, the effective positive residue and the Tate-prime sieve exactly as in the preceding sections. This proves (3). The earlier level-eight trace calculation in R1939 treats a special integral branch; here the bound is uniform in all rational denominators and gives the actual valuation stratum.

#### All exceptional primes of the same curve at once

Allow the original two-division sign $k$ to be any quadratic field, or trivial with $D=1$. For the product $P_{\rm all}$ of all highest exceptional prime powers of the same curve, one has, with effective constants,
$$ DU\le P_{\rm all}^{\eta(\epsilon)}
       \quad\Longrightarrow\quad V_{(16)}\ge c_\epsilon P_{\rm all}^{4-\epsilon}. \tag{5}$$
For large $P_{\rm all}$ satisfying this hypothesis, $k$ is in fact an imaginary exceptional quotient of the curve and one of $V_1,V_2,V_3$ satisfies the same bound. With no smallness hypothesis there are absolute effective constants such that
$$P_{\rm all}\ll(6 B U V_{(16)})^C,\qquad
 B=\prod_{q\ge5,\, v_q(J-1728)>0\ {\rm odd}}q.                            \tag{6}$$
Thus poles of valuation divisible by sixteen can be removed from this uniform support bound. [R2008](R2008-original-level-twenty-seven-traces-and-support-discriminant-power-bound.md) removes poles of valuation divisible by twenty-seven from a different bound.

For the proof let $P_{\ne k}$ denote the subproduct with exceptional quotient different from $k$. We first show
$$ P_{\ne k}\ll(6DU)^C.                                                     \tag{7}$$
Take any finite collection of such quotients and put $T=k\prod K$. The extension $H_2=\mathbf Q(E[2])$ is $S_3$ with quadratic subfield $k$, or cyclic cubic if $k$ is trivial, by transitivity. In either case $H_2\cap T=k$. For every $s\in\operatorname{Gal}(T/k)$ prescribe $s$ on $T$ and a three-cycle on $H_2$. These restrictions are compatible. Lift them to $g\in\operatorname{Gal}(L/\mathbf Q)$ where $L=H_2 T\mathbf Q(\zeta_{24})$. All conjugates restrict to the same $s$ and to a three-cycle.

Put $Z=H_2\mathbf Q(\zeta_{24})$. The kernel $\operatorname{Gal}(L/Z)$ is central of exponent at most two, since all its action is on the abelian $T$. The subgroup $A=\langle g\rangle\operatorname{Gal}(L/Z)$ is abelian, and $W=L^A$ lies in $Z$. Thus $[W:\mathbf Q]$ is bounded absolutely, with $|\operatorname{disc}W|\ll(6DU)^{C_1}$. All ramification of $L$ is over $6DU$, by the true two-division inertia and [R1318 §1](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) putting the odd ramification of each Cartan sign inside $D$. Every character of $A$ is tame at $q\ge5$; the odd degree-three part of this group divides $[Z:\mathbf Q]$, which itself has only prime factors two and three. Consequently its conductor norm away from $2,3$ is bounded by $\prod_{q\mid DU} q^{[W:\mathbf Q]}$. At $2,3$ the exponent of $A$ is at most $2[Z:\mathbf Q]$ and $[W:\mathbf Q]$ is bounded. For a character of order dividing a fixed $M_0$, the logarithm on $1+\mathfrak p^t$ for $t>e_v/(q-1)$ shows that $1+\mathfrak p^{t+e_v v_q(M_0)}$ consists of $M_0$-th powers. Hence the local conductor there is bounded absolutely as well. The maximum individual conductor norm $\mathcal Q(L/W)$ is $\ll(6DU)^{C_2}$ regardless of the number of fields in $T$.

[Thorner–Zaman, Theorem 1.1](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-p.pdf) applied to the conjugacy class of $g$ and the above abelian subgroup bounds its least unramified rational prime by a constant times
$$D_W^{694}\mathcal Q^{521}+D_W^{232}\mathcal Q^{367}[W:\mathbf Q]^{290[W:\mathbf Q]}.$$
It is thus $\ll(6DU)^C$ uniformly in $s$ and is $q>3$ because of $\mathbf Q(\zeta_{24})$. The three-cycle on $E[2]$ excludes potential multiplicative reduction, whose semisimple trace would be $1+q=0\bmod2$. At a potentially good prime the chosen Frobenius over a totally ramified good extension has odd trace, excluding $q$ equal to any exceptional prime by supersingularity. The product $P_s$ of all exceptional levels whose field character takes value $-1$ at $s$ therefore divides a nonzero trace, giving $P_s\le2\sqrt q\ll(6DU)^C$. For each field in $P_{\ne k}$ the restriction of its character to $\operatorname{Gal}(T/k)$ is nontrivial and negative on half the elements. Average $\log P_s$ to obtain (7) with absolute effective constants.

When $k$ is not an exceptional quotient, (7) bounds the entire product and rules out $DU\le P_{\rm all}^{\eta}$ for large $P_{\rm all}$ on choosing $\eta$ small. Otherwise $P_k=P_{\rm all}/P_{\ne k}\gg P_{\rm all}^{1-C\eta}$; select $\eta$ small enough to meet the hypothesis of (3) for $P_k$, and to lose at most $\epsilon/2$ in the exponent when replacing $P_k$ by $P_{\rm all}$. Taking $\epsilon/2$ in (3) proves (5). For (6), the effective Chebotarev initialization at the first escaping level gives $P_k\ll(6DUV_{(16)})^C$ for unrestricted $DU$. Combine with (7) and observe that a prime $q\ge5$ of $D$ comes only from $B$ or a pole of odd valuation, the latter already in $V_{(16)}$. The $2,3$ parts of a quadratic discriminant are bounded. This proves (6) for all finite subproducts. The support $B U V_{(16)}$ may still grow without bound on the original curves.
