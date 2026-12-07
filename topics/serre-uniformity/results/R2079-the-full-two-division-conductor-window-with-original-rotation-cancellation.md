# R2079：变化原同商的二分点导子窗与完整旋转消惯性

2026-12-07（台北），Astra-serre-272e3495-20261206。以下所有域、角色、惯性和分母都来自同一原非 CM \(E/\mathbf Q\) 与同一异常 \(p>37\)。

## 正式结论和真实新增范围

设原 \(p\)-Cartan 二次商域
\[
 K=k=\mathbf Q(\sqrt{J-1728}),\qquad J=j(E),\qquad
 D=|\operatorname{disc}k|,\qquad H_2=\mathbf Q(E[2]).
\]
原二挠像为 \(S_3\)，取 \(H_2/k\) 的任一非平三次角 \(\theta\)。令 \(f\) 为 \(\theta\) 的真实去 \(p\) 环类导子，**包括三处因子**。假设 \(2\) 在 \(k\) 惰。

若下列任一条件成立，则对每个固定 \(\varepsilon>0\) 和全部充分大的原 \(p\)，
\[
 \boxed{\qquad \sqrt D\,f>p^{3/4-\varepsilon}.\qquad}
\]

| 原二处情况 | 所用实际输入 |
| --- | --- |
| \(H_2/k\) 在 \(2\) 未歧 | 裸二分点角 \(\theta\) 的两个主系列奇偶型先迫原 \(J\) 整 |
| \(H_2/k\) 在 \(2\) 分歧，且原 \(E[p]\) 的射影惯性在 \(2\) 含三阶元 | 原完整三初旋转 \(\rho\) 与 \(\theta\) 在同一个二处相消，所生成两标源先迫整 |

特别地，\(3\nmid v_2(J)\) 时第二个总条件自动成立；若此时 \(\theta_2=1\)，仍按表中第一行处理。结论允许全部原有理分母，不要求 \(K=M=\mathbf Q(\sqrt{-3})\)、类数一、三分点域匹配、三初旋转阶有界或分母的三次类有界。未覆盖的二处情形为 \(\theta_2\ne1\) 而原三初射影惯性在二处平，除非已有别的结果适用。

本条先证整性，再用已经登记的整数点结果排除**整个**窗口。原先提出的整数必要界 \(D^{5/4}f\ge p^{1-o(1)}\) 已由 R1837 推出；二歧、Gaussian 和原整数点窗口也有旧覆盖，均不另计新增。本条的新输入是未整化的原有理点，及上述同时二处三阶分歧时的原两标旋转消除。

## 乘积角本身的更强整性断言

在表中第二行，即 **\(\theta_2\ne1\) 且 \(\rho_2\ne1\)**，令
\[
 L=3^{v_3(p+1)},\qquad \rho:C_p\twoheadrightarrow\mu_L
\]
为原射影旋转群的完整三初角。两处角色都在
\(\mathbf F_4^\times\) 上忠实、在主单位和有理均匀子上平凡，所以可选 \(j\in\{1,-1\}\) 使
\[
                         \Omega=\theta\rho^j,\qquad \Omega_2=1.
\]
若 \(\Omega=1\)，必 \(L=3\)，原二分点 \(S_3\) 域等于原旋转三商，[R2056](R2056-an-effective-prime-bound-for-original-two-division-rotation-entanglement.md) 已给绝对排除。否则 \(\Omega\) 满 \(\mu_L\)。令 \(f_\Omega\) 为它的真实去 \(p\) 环类导子，仍包括三处。则一致地
\[
 \sqrt D\,f_\Omega\le p^{3/4-\varepsilon}\Longrightarrow J\in\mathbf Z,
 \qquad f_\Omega\le C f
\]
其中 \(C\) 为绝对常数。

这里第一式只断言原点整性，不能在 \(f\) 很大时把它改成原点不存在。排除式使用的是原裸二分点导子 \(f\)。若 \(\theta_2=1\)，本段不声称存在这样的 \(j\)；那一行直接由裸周期完成。

导子比较来自原惯性：在 \(q\ge5,q\ne p\) 的潜乘处，原射影 \(p\) 惯性平；在潜好处，三初旋转可能非平只有三/六阶型，其三阶子群在 \(E[2]\) 上忠实，因而裸 \(\theta\) 已经分歧。三处的全部三阶局部角色导子有绝对上界。没有添入仅属于原分母或仅属于 \(D\) 的远素数。

## 同一个原两标源与整性证明

真有向群为
\[
 \ker\!\left[A_3\times C_p\longrightarrow\mu_L,\quad
                   (z,t)\longmapsto z\rho(t)^j\right].
\]
保留完整算术标量和 Weil 分量后，原点在 \(\Omega\) 切出的 \(H/k\) 上，满足 \(\sigma P=uP\)，宽为 \(2p\)。源不含一个额外三分点标记。

在 Hamilton–Hurwitz 固定最大阶中，测试环面是变化的原 \(k\)，真实角色为 \(\Omega\)。二处 \(\Omega_2=1\) 给 Steinberg；\(p\) 处每个主系列型都含真实测试角 \(\Omega_p\)。同一固定迹零三元格的表示数与有限群 Plancherel 给
\[
 \#\{\alpha:\alpha^2\ne1,\ w_\Omega^\alpha=0\}
 \ll p^{o(1)}\left(1+\frac{D f_\Omega^2}{p}\right).
\]
它保留全部类的均匀子值、二处 \(\mathbf F_4\) 取向、实际 \(p\) 角和两种奇偶；常数不随 \(L\) 增长。

Nekovář 在指定的 \((g,\Omega)\) 联合嵌入上给秩零。原 \(p\) 在 \(k\) 惰，主系列排除 CM by \(k\)；奇旋转二面体域 \(H\) 只有二次子域 \(k\)，支付其余 CM 条件。在每个原极点 \(q\)，Tate 与 \(K=k\) 给 \(q>p+1\) 及 \(2p\mid v_q(\operatorname{den}J)\)。用同一个尖、同一个 \(\kappa=\rho^{\pm j}\) 和同一个剩余域，零积分使所有好型的真实首槽消失。

R2076 的 Hadamard 对角恒等式对任意完整 \(\kappa\) 都给至少 \(\gg\sqrt p\) 的 Fourier 支撑；与上式在 \(\sqrt D f_\Omega\le p^{3/4-\varepsilon}\) 内矛盾。因此原 \(J\) 整。这里不需要另构造随 \(L\) 增长的无穷处短格；后面的整数消费已经足够。

## 接已有整数结论，排除整个有理窗口

对整 \(J\) 记
\[
 A=\prod_{\substack{q\ge5\\3\nmid v_qJ}}q,\qquad
 B=\prod_{\substack{q\ge5\\2\nmid v_q(J-1728)}}q.
\]
真实三阶惯性在 \(E[2]\) 上忠实给 \(A\mid pf\)，而 \(B\mid D\)。[R1837 (2)](R1837-original-Rankin-separation-and-all-Cartan-depth-product.md) 的实际整数支撑 \(R=\operatorname{rad}(AB)\le pDf\)，并满足 \(R\gg_\eta p^{2-\eta}\)。

若 \(J\) 非立方且 \(K=k\ne M\)，[R2042 (1)](R2042-cubic-resolvent-and-all-depths-for-every-non-eisenstein-original-quotient.md) 给
\[
 DA\gg_\eta p^{8/3-\eta},\qquad
 DA\le pDf\le p(\sqrt D f)^2\le p^{5/2-2\varepsilon},
\]
矛盾。若 \(K=k=M\)，则 \(D=3\)，R1837 与
\(R\le3pf\ll p^{7/4-\varepsilon}\) 矛盾。若 \(J\) 是立方，则 \(A=1\)，R1837 已给 \(D\gg_\eta p^{2-\eta}\)，又与 \(D\le(\sqrt D f)^2\) 矛盾。R2042 的全有理非立方定理和 R1837 的普适 (2) 均已根重读；没有把 R1837 限 \(p\equiv1\bmod12\) 的特殊 (3) 外推。

对非整 \(J\)，若全部极点赋值为三倍，则 R2042 的 \(A\) 仍由分子给出，这一子情形在 \(K=k\ne M\) 本已有上述排除。新整性接口真正支付了还含非三倍极点的原输入；此时同商只迫极点为 \(2p\) 的倍数，并不使裸 \(f\) 看见这些极点。

## 局部未歧行的精确范围和冻结源

第一行进一步必要地有 \(p\equiv2\bmod3\)、\(v_2J\ge14\)、\(v_2J\equiv2\bmod3\)。完整证明见下文：[Freitas–Kraus，Proposition 6、Table 5](https://arxiv.org/pdf/1607.01218#page=31) 的原页已根直接核，\(e=4\) 的判别式奇赋值不合未歧平方类；二扭消中央号后，\(e=3,v_2J=4\) 的唯一行又有判别式单位 \(-1\bmod4\)，仍使二号分歧，故必须剔除。未把局部例子当成原全局异常点。

完整源按下列顺序保留：
1. [原两标旋转消惯性](../notes/2026-12-07-cancelling-the-two-cubic-inertias-on-the-original-two-marked-rotation-curve.md)，**791994538b49ccf119efb3e78cb1c4355fdb5943**，blob **6b55bb794eb5422d15519be229be7172e0931e64**。
2. [裸二分点周期](../notes/2026-12-07-the-bare-two-division-period-for-a-varying-common-cartan-field.md)，**161f1a753e31e54f2535f8aa88bdbaec44d72101**。其中整数高度界保留为有效证明，不计作新覆盖。
3. [全有理消费者与逐支去重](../notes/2026-12-07-the-original-rational-points-excluded-by-the-bare-two-division-period.md)，**a03d8e667b1457097ba35d4ec910de1203889acf**，blob **cfbe72949a65b8f8687b392a86bce1fad541b2ae**。

root 已全文核三源、原惯性导子比较、两个奇偶的同一点投影及整数消费。第一份旧稿 bfdbe401 的“第二种情况”已在冻结修订中明确为两个二处角都分歧；主结论不变。


## 完整证明一：两标旋转

### Cancelling the two cubic inertias on the original two-marked rotation curve

Let $E/\mathbf Q$ be non-CM and $p>37$ an original nonsplit-normalizer exceptional prime with quadratic quotient $K=k=\mathbf Q(\sqrt{J-1728})$, $J=j(E)$. Let $D=|\operatorname{disc}(k)|$, $H_2=\mathbf Q(E[2])$, and $\theta$ either nontrivial character of $\operatorname{Gal}(H_2/k)$. Let $f$ be its true prime-to-$p$ ring-class conductor, including the factor at $3$. Suppose $2$ is inert in $k$.

**Theorem.** For every $\epsilon>0$ and all sufficiently large original $p$, the inequality
$$
                         \sqrt D\, f>p^{3/4-\epsilon}                  \tag{1}
$$
holds if **either** $H_2/k$ is unramified above $2$ **or** the projective inertia of $E[p]$ at $2$ contains an element of order three. In particular it holds whenever $3\nmid v_2J$. There is no bound on the denominator of $J$, and no condition on the actual three-division representation, its cubic partition character, the class number, or the power of three dividing $p+1$. The new case has simultaneous cubic ramification at $2$ in $H_2/k$ and in the original $p$-rotation.

We prove a stronger **integrality** assertion for the product character itself when **both** $H_2/k$ and the three-primary projective $p$-rotation ramify at $2$. When $H_2/k$ is unramified at $2$, the bare two-division period gives (1) directly. Put $L=3^{v_3(p+1)}$ and let $\rho$ be a faithful character on the full three-primary quotient of the projective Cartan rotation, pulled back to $G_k$. There is a choice $j=\pm1$ with $\Omega=\theta\rho^j$ trivial at $2$. If $\Omega=1$, R2056 already bounds $p$ absolutely. Otherwise $\Omega$ has order $L$. Write $f_\Omega$ for its true prime-to-$p$ ring-class conductor, including $3$. Then
$$
 \sqrt D\,f_\Omega\le p^{3/4-\epsilon}\quad\Longrightarrow\quad J\in\mathbf Z,
 \qquad f_\Omega\le C f                                                \tag{2}
$$
for an absolute constant $C$. The implication with $f_\Omega$ still applies when the two separate factors have larger conductors. To get the exclusion (1) we use the conductor of the actual two-division character after proving integrality.

## The local cancellation

Since $k_2/\mathbf Q_2$ is unramified, the actual projective inertia at $2$ is in the rotation group. The original $J$ is $2$-integral. The finite inertia acts through the automorphisms of a potentially good elliptic curve, and its projective cubic part has order at most three. The finite image on $E[p]$ is faithful on the geometric prime-to-$p$ inertia image. When $3\nmid v_2J$, the identity $v_2\Delta_{\min}=3v_2c_4-v_2J$ shows that a good-reduction ramification index must be divisible by $3$, since its product with $v_2\Delta_{\min}$ is a multiple of twelve. This gives a nontrivial element of order three in the projective rotation (the scalar finite inertia has order at most two). The full rotation is $\mathbf F_{p^2}^\times/\mathbf F_p^\times$, by the original full-normalizer reduction for sufficiently large $p$. It follows that $3\mid p+1$, and its full $L$-primary character $\rho$ is nontrivial on that actual dyadic inertia. Its restriction there has order exactly three even when $9\mid p+1$.

In the new case $\theta_2$ is nontrivial as well. Both local characters kill $\mathbf Q_2^\times$ by anticyclotomic transfer; their wild principal-unit characters are trivial since the character orders are odd. The residue quotient is $\mathbf F_4^\times$, cyclic of order three, and a uniformizer is rational. Thus one of $\theta_2\rho_2,\theta_2\rho_2^{-1}$ is trivial on the entire local group. If $L>3$, multiplication by the cubic character cannot reduce the global order $L$. If $L=3$ and the selected product is trivial, the whole $S_3$-field of $E[2]$ is the original rotation cubic with its reflection. R2056 gives $p<8\,000\,000$ in this case. [R2056](R2056-an-effective-prime-bound-for-original-two-division-rotation-entanglement.md).

For $q\ge5$, $q\ne p$, potentially multiplicative reduction gives trivial projective $p$ inertia. At a potentially good prime the cyclic finite inertia has order $1,2,3,4$ or $6$. An odd three-primary part of the rotation can ramify only in the cases $3,6$, in which the order-three subgroup acts nontrivially on $E[2]$ (the integral reduction kernel is pro-$2$). The order-three subgroup survives in $G_k$ and $\theta$ is already tamely ramified there. Thus the prime-to-$6p$ conductor of $\Omega$ divides that of $\theta$. At $3$ the cubic part of geometric inertia in the elliptic automorphism group has order at most three. The character $\theta$ itself has order three, so $\Omega$ has exponent at most three on local units. Uniformly in all quadratic completions of degree at most two, $1+3^c\mathcal O$ consists of cubes for a fixed absolute $c$ by the $3$-adic logarithm. This bounds the ring-class conductor exponent, including at split $3$ on both sides. These facts prove the conductor inequality in (2) with no factor from a prime dividing only the denominator of $J$ or only $D$.

## The original two-marked point

At $2$ take the three nonzero two-points, and at $p$ the original full projective Cartan marking. On their two oriented groups form
$$
 G^0=\ker\big[A_3\times C_p\longrightarrow\mu_L,\quad (z,t)\longmapsto z\,\rho(t)^j\big],\qquad C_p=\mathbf F_{p^2}^\times/\mathbf F_p^\times .
$$
Use the complete inverse image of this subgroup in the two full level groups, including all scalars at $p$. Identify $A_3$ with $\mu_3$ using $\theta$. The determinant is full: the kernel of $\rho$ contains the $L$-th power of a generator of $C_p$, still of nonsquare determinant because $L$ is odd, while scalars give all squares. Simultaneous reflection inverts both coordinates. The arithmetic modular quotient $Y$ is therefore connected on a Weil-pairing component with its usual descent; over $k$ the marking has a true residual $L$-deck generated by a $p$-translation $u$. Pulling back $G^0$ to $G_k$ gives precisely $\ker\Omega$. If $H/k$ is the field cut out by $\Omega$, the original marked elliptic curve therefore gives $P\in Y(H)$, with $\sigma P=uP$ for a generator $\sigma$ of $\operatorname{Gal}(H/k)$ (choose the matching generator and direction). $H/\mathbf Q$ is dihedral with odd rotation degree $L$. A cusp has width $2p$: the $p$ unipotent cannot lie in the Cartan and the odd two-line transposition cannot lie in $A_3$. This is the two-level construction; no three-division mark has been put on the curve. [Full rotation and Galois descent with simultaneous markings, R2076 §§1, 3](R2076-uniform-conductor-windows-for-the-full-three-primary-rotation-and-two-low-marks.md).

## The varying torus and the fixed rational pole

Use the Hamilton quaternion algebra, ramified at $2,\infty$, its class-number-one Hurwitz maximal order and the embedding of $\mathcal O_k$. Give it spherical level away from $2,p$ with vertices of multiplier order $\mathbf Z+f_\Omega\mathcal O_k$. At $2$ the toric character is trivial and the full division units give the transfer Steinberg up to unramified twist. At $p$ take each principal type $V_\alpha=\operatorname{Ind}_B^{\mathrm{GL}_2(\mathbf F_p)}(\alpha,\alpha^{-1})$ with $\alpha^2\ne1$. The local test line belongs to the actual unit character $\upsilon=\Omega_p$ in the nonsplit torus; that torus acts regularly on the projective-line basis, so all $\upsilon$ occur. The class sum uses the entire original character, including each class's uniformizer values. Its support in a Hecke system implies $L(g_k,\Omega,1)\ne0$ by the toric period formula.

Put $S'=\sqrt D f_\Omega$. The bad-type count for this single class sum is
$$
              \#\{\alpha:\alpha^2\ne1,\ w^\alpha_\Omega=0\}
                   \ll p^{o(1)}(1+(S')^2/p).                        \tag{3}
$$
We recall its uniformity in both $D$ and $L$. The oriented integral Hurwitz axes have norm $D f_\Omega^2$; after geometric unit stabilizers their number is comparable to $h(\mathcal O_{f_\Omega})=(S')^{1+o(1)}$, with the usual arbitrary exponent losses from the class-number formula. The order is maximal at $2$, with the same embedding of $\mathbf F_4$ at each axis. A Hurwitz unit preserves this residue action; thus it cannot reverse a rational axis. Equal orientations give the same class and weight by the principal-idèle relation, also in the presence of cubic units. The diagonal squared mass is comparable to the class number. If two axes merge modulo $p$, the trace pairing forces them parallel over $\mathbf Q$ when $4(S')^2<p^2$, as holds in (2). For the nonparallel pairs, group their relative frames into torus double cosets in $\mathrm{PGL}_2(\mathbf F_p)$ with pairing $v$ modulo $p$. The fixed Hurwitz ternary-lattice representation bound and the divisor sum for the content give $\sum_v m_v^2\ll p^{o(1)}((S')^2+(S')^4/p)$ for the number of pairs. For the torus idempotent $e_\upsilon$ the off-diagonal group-algebra element has the form $e_\upsilon(\sum\bar c_i c_j[g_i^{-1}g_j])e_\upsilon$. All weights have modulus one and are independent of $\alpha$. Each of its double cosets has size $\gg p^2$, and each principal type has dimension $p+1$. Finite-group Plancherel divided by the diagonal mass squared gives (3). These arguments retain the actual $\upsilon$ throughout and their constants are independent of its order. [Varying-field Hurwitz calculation](../notes/2026-12-07-the-bare-two-division-period-for-a-varying-common-cartan-field.md), [full character in the same projector, R2076 §2](R2076-uniform-conductor-windows-for-the-full-three-primary-rotation-and-two-low-marks.md).

Every nonzero $w^\alpha_\Omega$ supplies a system $g$ in the indicated type which gives zero on the **specified** $\Omega,\Omega^{-1}$ Mordell–Weil components over $H$. Indeed no such $g$ is CM by $k$, as its $p$-component has distinct individually Frobenius-invariant principal inertia characters whereas $p$ is inert in $k$. The only quadratic subfield of the odd dihedral $H$ is $k$. Nekovář's Theorem A′ therefore applies. The relevant order-$L$ and Hecke embeddings are fixed together. No claim about other components of the same $g$ is needed.

At a pole $q$ of $J$, the original Tate condition gives $q>p+1$, $p\mid v_q(\operatorname{den}J)$. The two-division discriminant sign $k=K$ is unramified at a Tate prime and a Tate transvection on $E[2]$ would be odd, hence $2\mid v_q(\operatorname{den}J)$ as well. Projectively both marks become unramified. In the same marked cusp the parameter $t_q$ has $v_q(t_q)=v_q(\operatorname{den}J)/(2p)\ge1$. All subsequent tests use this one cusp, one extension and one residue embedding.

Explicitly put $D_\infty=j^*(\infty)$ and $Z=[(\deg j)P-D_\infty]$. Then $\sigma^v Z=u^v Z$. On the good $g$ and the chosen coefficient embedding the $\Omega$ or inverse idempotent applied to any matching Eichler–Shimura image of $Z$ is zero after tensoring the point group with $\overline{\mathbf Q}$. Such homomorphisms on the full arithmetic level are obtained by the two transverse marked $2p$-isogenies (dual of the first followed by the second), full-level translations, and trace to the kernel subgroup. The composite is cyclic of order $(2p)^2$; at each prime its kernel has rank one modulo that prime because the two lines are distinct. They span the finite local vector realization at the indicated $g$, as in R2076 §3. The $q$-adic Abelian logarithm and Manin–Drinfeld at the cusp therefore give zero integral on the physical $\kappa=\rho^{\pm j}$ line at $p$ and the matching nontrivial $A_3$-line at $2$. Division by $L$ is a $q$-unit. Both parities of $\alpha$ have a $\kappa$-line on this oriented source for the same $\Omega$ choice, since $V_\alpha$ restricts to the regular representation of the nonsplit torus; inversion, if used, inverts all labels simultaneously.

At $2$ the weight on the three lines is proportional to $(1,\zeta_3,\zeta_3^2)$ up to permutation or conjugation. Pairing at the actual cusp with a nontrivial unipotent frequency subtracts the two interchanged entries, a $q$-unit. At $p$, normalize by the split-torus reference vector. With $\tau^2=d$ nonsquare in $\mathbf F_p$ and a fixed $b\ne0$, the normalized first coefficient is a $q$-unit times
$$
 \sum_x\alpha^{-1}(x^2-d)\kappa([x+\tau])\zeta_p^{b x}.
$$
The normalization uses a nonzero Gauss sum with $q$-unit norm. Every other coefficient is $q$-integral at the same full-marked cusp, as the projectors divide only $2,3,p,p\pm1,L$. The positive integral valuation of $t_q$ and the inequality $(n-1)v_q(t_q)-v_q(n)\ge1$ for $n\ge2$ force the displayed sum to vanish in the residue field. Thus for the one function
$$ F(v)=\sum_{x^2=d+v}\kappa([x+\tau])\zeta_p^{b x},\quad v\in\mathbf F_p^\times,$$
its multiplicative Fourier support in $\overline{\mathbf F}_q$ has size $s$ bounded above by (3) plus two. This uses all $\alpha$ for the same physical $\kappa$ and never varies the Tate parameter.

For a nonsquare $\lambda$, let $U$ consist of nonzero square $u$ such that $T(u)=1+\lambda u$ is also a nonzero square. Then $4|U|=p-2+(-1/p)$. The matrices with entries $F(-du/v)$ and $F(-dT(u)/T(v))$ for $u,v\in U$ each have rank $\le s$ by Fourier expansion. When $u\ne v$ the two prospective square terms have nonzero ratio $\lambda v/T(v)$ or its inverse, a nonsquare; at least one entry vanishes. The diagonal of the entrywise product is the constant $F(-d)^2=\kappa([\tau])^2\ne0$. Thus $s^2\ge |U|$ in every residue characteristic $q>p+1$. This contradicts (3) in the window in (2), proving integrality. [Hadamard argument and finite coefficient normalization, R2076 §3](R2076-uniform-conductor-windows-for-the-full-three-primary-rotation-and-two-low-marks.md).

Finally, if $\sqrt D f\le p^{3/4-\epsilon}$ then (2) gives integrality for large $p$, reducing the exponent margin slightly to absorb $C$. The integral argument of R2042 for noncubes with $k\ne\mathbf Q(\sqrt{-3})$ and R1837 otherwise now excludes the original point. The unramified two-division case in (1) was already proved by the bare period; the new argument cancels the other possible cubic inertia at the same prime. [Complete integral comparison and the earlier unramified dyadic case](../notes/2026-12-07-the-original-rational-points-excluded-by-the-bare-two-division-period.md).


## 完整证明二：裸二分点周期

### A conductor bound from the original two-division field when its sign is the Cartan field

Let $p>37$ be an exceptional prime for a non-CM elliptic curve $E/\mathbf Q$, and $J=j(E)$. Suppose its original Cartan sign field $K$ equals $k=\mathbf Q(\sqrt{J-1728})$, that $2$ is inert in $k$, and that $\mathbf Q(E[2])/k$ is unramified at $2$. Write $D=|\operatorname{disc}k|$, $H=\mathbf Q(E[2])$, and let $\theta$ be either nontrivial character of $H/k$. The sign field is imaginary, $H/\mathbf Q$ is $S_3$, and $p$ is inert in $k$ by R5. Let $f$ be the prime-to-$p$ ring-class conductor of $\theta$ (including its factor at $3$). Then for each $\epsilon>0$ and all sufficiently large $p$ the following hold uniformly in $k,E$:
$$
\begin{split}
 \sqrt D f\le p^{3/4-\epsilon}&\quad\Longrightarrow\quad J\in\mathbf Z,\\
 J\in\mathbf Z&\quad\Longrightarrow\quad D^{5/4}f>p^{1-\epsilon}.
\end{split}                                                     \tag{1}
$$
In particular one exceptional prime is excluded whenever the two upper windows in (1) hold together. For $k=\mathbf Q(\sqrt{-3})$ these are the three-quarters and near-linear windows for the **two-division field itself**. Its cyclic cubic quotient is a different input from either of the two comparisons between the original small division fields. The bounds apply without a hypothesis on the original three- or four-division image, the rotation cubic at $p$, the factorization of $p+1$, or the denominator of $J$. The constants can be ineffective for varying $D$.

## The marked point and the two distinct local characters at $p$

On the full arithmetic modular curve take the group $1$ at $2$ and a nonsplit Cartan $C$ (including scalars) at $p$. Its determinant is full. Write $X$ for this connected curve over $\mathbf Q$ and $A$ for its Jacobian. Thus $X$ is the normalization of $X(2)\times_j X_{\rm ns}(p)$, with the orientation at $p$ retained. The actual $E$ with an ordered two-marking gives $x\in X(H)$ since $H$ contains $K=k$. A generator of $\operatorname{Gal}(H/k)$ acts on $x$ by the order-three deck transformation $u$ on the full two-marking, with a single fixed choice of orientation. This automorphism is defined over $\mathbf Q$; the full group of the two-marking is the constant $\mathrm{GL}_2(\mathbf F_2)$. The cusp width is $2p$, its field is contained in $\mathbf Q(\zeta_{2p})$, and the genus and $j$-degree are $O(p^2)$.

Use the weight-two newforms $g$ with trivial central character, an unramified twist of Steinberg at $2$, and true principal type $V_\alpha$ at $p$, where $\alpha^2\ne1$ is a character of $\mathbf F_p^\times$. Their level is $2p^2$. The full-two local space is the standard representation of $S_3$, and the physical $p$-vector on $X$ is the $C$-fixed line for **both** parities of $\alpha$. The vector on the quaternionic test torus below can have the different character $\upsilon=\theta_p|_C$. At $2$ the nontrivial additive Whittaker functional in the standard representation, written on the three permutation coordinates, is proportional to $(0,1,-1)$. On the two $u$-eigenlines it has values proportional to $\pm(\zeta_3-\zeta_3^2)$. This can be checked in the integral augmentation lattice of the three lines: a transvection fixes one line and interchanges the other two. The reference Whittaker newform has coefficient $a_1=1$; transporting the three split vectors only introduces fixed factors supported on $2,3$. Both eigenlines are present on $X$, and $1-u$ multiplies their coefficients by $1-\zeta_3^{\pm1}$. This argument also works at every other cusp after applying the same two-marking change to the vector. There is no three-marking on this source.

## Optimal embeddings and a uniform count with a varying quadratic field

Use the definite rational quaternion algebra ramified at $2,\infty$ and its Hurwitz maximal order $\mathcal O$. The inertness of $2$ gives an embedding $k\hookrightarrow B$. Choose it to embed $\mathcal O_k$ optimally into $\mathcal O$: locally choose maximal orders with this property, and use class number one of the Hurwitz order to conjugate the resulting maximal order to $\mathcal O$. The class-number-one calculation follows as well from the Euclidean norm on the Hurwitz lattice. The fixed quotient of its units by $\{\pm1\}$ has order twelve.

The anticyclotomic character $\theta$ kills the rational ideles. For example the transfer from the abelianization of $S_3$ to its index-two $C_3$ is trivial. At $2$ it is thus identically one, since it is unramified and $2$ is a local uniformizer. Both division-algebra extensions of the unramified-character type at $2$ restrict trivially to $k_2^\times$ (norm valuations are even). At $\ell\mid f$ use the translated spherical test vector corresponding to the lattice with multiplier order $\mathbf Z_\ell+\ell^{v_\ell f}\mathcal O_{k,\ell}$. At the inert $p$ use the unit $\upsilon$-line in $V_\alpha$. It occurs exactly once since $C/\mathbf F_p^\times$ acts simply transitively on the lines of $\mathbf F_p^2$. All other local vectors are spherical. The Riesz vector of the actual $\theta$-integral is the sum over $\operatorname{Pic}\mathcal O_f$ and left units of phases times $\pi_\alpha(g_i)w_\upsilon$, obtained by putting each class idele times the test frame in the unique quaternionic ideal class. All phases and frames except the realization in $V_\alpha$ are independent of $\alpha$. Principal torus units contribute the prescribed character, compensating the phases of the test vectors. The only extra unit stabilizers have bounded order.

Here and below write $S=\sqrt D f$. The associated integral trace-zero axes are the images of $f\sqrt{-D}$, of reduced norm $Df^2$. Coincident oriented axes give the same ideal class and differ only by the stabilizer: the comparator centralizes $k$, and the frame stabilizer on its ideles is $\widehat{\mathcal O}_f^\times$ up to rational scalars at the local places. Reversal is impossible. Indeed all class representatives may be chosen away from $2$, the local frames at $2$ are division units up to a central power of $2$, and conjugation by each such unit acts trivially on the residue field $\mathbf F_4$. The two embeddings of the unramified $k_2$ induce the two different residue embeddings of $\mathbf F_4$. Comparing only the reductions of the trace-zero generators would lose this distinction.

For any auxiliary prime $r\nmid2pDf$ the vertical neighbor sum is a nonzero scalar multiple of the ring-class column of conductor $fr$. If $r$ is inert, all $r+1$ neighbors are vertical. If it splits, the two horizontal neighbors transport the original class by the two ideals above $r$ and have total contribution $(\theta(\mathfrak r)+\theta(\bar{\mathfrak r}))W_f$ in the unnormalized Hecke sum. Each horizontal move is multiplication by the corresponding torus idele in the torus period, so it has exactly this character factor. The other $r-1$ lines form one $k_r^\times$-orbit with order-$r$ unit stabilizer, giving the claimed vertical column with its positive normalization. Consequently every vertical column belongs to the Hecke span of $W_f$. This allows use of **all** primes in $[R/2,R]$ prime to $2pDf$, with no uniform least-inert-prime assumption. The same discussion applies to the unamplified column $r=1$.

Here are the uniform Gram bounds, including the dependence on $D$. Throughout their application $D,f,R$ are polynomial in $p$. There are $h_{fr}=(Sr)p^{o(1)}$ weighted axes in a column, allowing upper and lower $p^{o(1)}$ factors. This follows from the ring-class formula, the divisor bounds and the quadratic Siegel lower bound $h_k=D^{1/2+o(1)}$, with bounded discriminants handled directly. For columns $r,s$ put $T_0=Df^2rs$. If two normalized axes agree up to sign modulo $p$, then $p^2\mid\operatorname{Nrd}(sX_i\mp rX_j)$, hence $p^2\mid 2T_0\mp\operatorname{Trd}(X_i\bar X_j)$. When $4S^2R^2<p^2$, positivity and the trace bound force true parallel axes. The optimal multiplier order distinguishes conductors $fr,fs$, so only the true positive diagonal remains, with squared mass $\asymp h_{fr}$.

Omit parallel pairs. If $m_v$ is the number of remaining ordered pairs with trace pairing congruent to $v\bmod p$, the fixed-ternary-lattice binary-representation bound gives
$$
         \sum_v m_v^2\ \ll\ p^{o(1)}(T_0+T_0^2/p).
$$
For detail the two norms are $Df^2r^2,Df^2s^2$ and the integral trace pairing $t$ has $|t|\le2T_0$. The number of independent pairs with these data is at most $p^{o(1)}\max\{u:u^2\mid\gcd(Df^2r^2,Df^2s^2,t)\}$, up to a fixed lattice factor. Sum over divisors $u$ of the largest common square divisor's square root. The number of allowed $t$ for one residue is $O(1+T_0/(pu^2))$ and its sum over all residues is $O(1+T_0/u^2)$. Divisor Cauchy and $u^2\le T_0$ give the bound. All constants in this lattice step refer to the **fixed** Hurwitz ternary lattice. [ELMV, Proposition 3.4](https://ems.press/content/serial-article-files/44237#page=22).

On $G=\mathrm{PGL}_2(\mathbf F_p)$ apply Plancherel to $e_\upsilon Xe_\upsilon$ where $X=\sum^*\bar c_i c_j[g_i^{-1}g_j]$ and $e_\upsilon$ is the torus character projector. Every represented double coset has size $\gg p^2$ and determines its residue pairing up to sign. The normalized group-algebra squared norm is at most $O(p^{-2}\sum m_v^2)$. The summand for $V_\alpha$ has dimension $p+1$. After division by the true diagonal masses $h_{fr}h_{fs}$, averaging over any prescribed order family of cardinality $p^{1-o(1)}$ yields normalized squared Gram error
$$
       \ll p^{o(1)}(p^{-1}+S^2R^2/p^2).                      \tag{2}
$$
Summing at $r=s=1$ over all $\alpha$ instead of averaging gives at most $p^{o(1)}(1+S^2/p)$ zero columns, including the two low types as exceptions. If $R=p^{O(1)}$, $4S^2R^2<p^2$, and $R/p+S^2R^3/p^2\le p^{-\delta}$ for a fixed $\delta>0$, sum (2) over the $O((R/\log R)^2)$ Gram entries. For polynomially growing $R$ the excluded divisors of $2pDf$ remove only $O(\log p)$ primes. Some single type of large exact order has Gram rank $\gg R/\log p$: the average squared Hilbert–Schmidt distance to the identity is $o(R/\log p)$. Hence that many **distinct** Hecke eigenvalue systems of the exact same type support the torus functional. The toric nonvanishing formula and Jacquet–Langlands give $L(g_k,\theta,1)\ne0$ for every contributing $g$. At the inert $p$ its two distinct principal-series inertia characters are individually Frobenius-fixed, excluding CM by $k$. Nekovář's Theorem A′ gives finite nontrivial $C_3$-part in $A_g(H)$, including the inverse cubic character. A rational Hecke orbit has the same corresponding Mordell–Weil vanishing. [Nekovář, Theorem A′](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4). [Toric class sums and Plancherel normalizations](../notes/2026-12-07-the-hurwitz-toric-period-for-ramified-low-division-comparisons.md).

## Removing the actual cusp-field torsion without an index depending exponentially on $p$

More generally suppose $A$ is the Jacobian of a full-determinant modular quotient of level $N$ and $H/\mathbf Q$ is finite Galois of bounded exponent $e$. The following two good Hecke factors annihilate $A(H\mathbf Q(\zeta_N))_{\rm tors}$ and act nontrivially on every weight-two eigenform. We give the construction for even $N$, which includes $2p$. The two coprime residue classes $1,1+N\bmod 2N$ are disjoint and both $1\bmod N$. Linnik's theorem gives distinct primes $r_1,r_2\ll (2N)^C$ in these classes. They are prime to $N$. [Linnik, The basic theorem](https://www.mathnet.ru/eng/sm6196).

Define $P_{0,r}=2,\ P_{1,r}=X,\ P_{j,r}=XP_{j-1,r}-rP_{j-2,r}$ and $U_r=P_{e,r}(T_r)-(1+r^e)$. For a prime $l\ne r$, on $T_l A$ at a good such $r$ the Eichler–Shimura relation reads $T_r=\mathrm{Fr}_r+r\mathrm{Fr}_r^{-1}$: the diamond and component action of $r$ are trivial on level $N$ since $r\equiv1\bmod N$. This relation can equally be read on the full marked good special fiber, where the $r$-isogeny correspondence consists of Frobenius and its transpose, and descended to the quotient. A lift of this Frobenius acts trivially on the cyclotomic cusp field and its $e$-th power is trivial on $H$. The recurrence shows $U_r$ kills the $l$-primary torsion defined over their compositum. This does not require unramifiedness of $H$ at $r$. Consequently $V=U_{r_1}U_{r_2}$ kills **all** that torsion. At every weight-two system the two local roots have absolute value $\sqrt r$ and product $r$, since the diamond is trivial. Therefore $|U_r(a_r)|$ lies between $(r^{e/2}-1)^2$ and $(r^{e/2}+1)^2$. The good Hecke operators are self-adjoint here and $\log(2+\|V\|)=O_e(\log(2N))$ in the Petersson or Rosati metric. These are integral endomorphisms; their degree as auxiliary Hecke words need not be bounded independently of $N$. [Diamond–Im, Eichler–Shimura in §§8.5, 11](https://wstein.org/edu/Fall2003/252/references/diamond-im/Diamond-Im-Modular_forms_and_modular_curves.pdf).

## The two original estimates

At a pole $q$ of $J$ one has $q>p+1$ and the pole valuation is divisible by $p$. It is also even. Indeed a nontrivial Tate transvection on $E[2]$ would generate the transposition in $\operatorname{Gal}(H/\mathbf Q)$; the Cartan sign $K=k$ would then ramify at a potentially multiplicative place, contrary to the original sign criterion. Thus $H$ is unramified there, projective marks are defined over an unramified extension, and $v_q(q_E^{1/(2p)})\ge1$. Let $c$ be the cusp with this specialization. On each good system the image of $(1-u)(x-c)$ is torsion: $x-ux$ has norm zero over $H/k$, and $c-uc$ is cuspidal torsion. Its good unramified formal image at $q$ vanishes. The primitive coefficient at the two-marking was calculated above; at $p$ the physical $C$-line gives in the same residue field the multiplicative Fourier transform of
$$
        F(v)=\sum_{x^2=d+v}\zeta_p^{a x},\qquad d\text{ a nonsquare},\quad a\ne0 .
$$
The cusp frame, $d,a$ are fixed for all $\alpha$. This use of the formal image is the integral full-marked comparison of R2071, with only a fixed two-level factor and the prime $q>p+1$, so the local group projectors and the normalized first Fourier functional have $q$-unit denominators. [R2071, §§I and IV](R2071-all-prime-integrality-and-exclusion-in-the-eisenstein-cubic-conductor-window.md). Thus the Mellin support has size at most $p^{o(1)}(1+S^2/p)$. The two affine matrices of R2071 have entrywise product the identity of size $(p-2+(\frac{-1}p))/4$: here $F(-d)=1$. Hence this support has square at least $(p-3)/4$ in the very same residue field. These estimates are incompatible when $S\le p^{3/4-\epsilon}$. This proves the first part of (1).

Suppose next $D^{5/4}f\le p^{1-\epsilon}$. Choose $R=p^{\epsilon/4}\sqrt D$. Then $R\ge p^{\epsilon/4}$, $R/p\le p^{-c_\epsilon}$ and
$$
             S^2R^3/p^2=(D^{5/4}f)^2p^{-2+3\epsilon/4}
                    \le p^{-5\epsilon/4}.
$$
The separation hypothesis $4S^2R^2<p^2$ follows too. At the archimedean cusp of the original point the first physical Mellin sum at some conjugate of a large exact order $D'\asymp p$ has $|S_\alpha|\gg\sqrt p$ by the fixed-conic mean square of R2070 §IV, with $\kappa=1$. The same systems occur at conjugate types. For the visible type there are $k_0\gg R/\log p$ good systems. After twisting to level $O(p)$ the total number of weight-two Hecke systems at the type is $O(p)$. The short integral source-correspondence construction in R2062 §§V–VII excludes every other system, including the old ones at two. It gives an integral endomorphism $T$ supported on good rational orbits, nonzero on a visible system, with $\log(2+\|T\|)\ll (p/k_0)\log p$. Use the two-prime endomorphism $V$ with $e=6$. Then $VT(1-u)(x-c)=0$ in the source Jacobian; $T(x-ux)$ is $H$-rational torsion and $T(c-uc)$ is torsion over $\mathbf Q(\zeta_{2p})$. On a potentially repeated automorphic system, its multiplicity space at this full arithmetic level is constant for Galois descent: the good-prime eigensystem corresponds to copies of the usual $A_g$ in the standard adelic weight-two realization, and full two- and $p$-translations are over the full arithmetic model. Thus the rank-zero assertion applies on the entire $T$-image of the nontrivial cubic part. This is the same source realization as in R2062, with the three-marking omitted.

The source shortest-period bound $\gg (2p)^{-6}$, the polynomial first-term and tail estimates, and the integral $VT$ now give
$$
       1+\log^+|J|\ll p^2(\log(2p))^2/R.
$$
Indeed the Abel–Jacobi integral from $c$ to $x$ after $VT(1-u)$ is a true period. If the $2p$-cusp parameter has absolute value below $\exp(-C(p/k_0)\log p)$ its norm forces that period to vanish, contradicting the visible differential's nonzero first term. The added $V$ costs $O(\log p)$ in the logarithm, and is invertible on every complex cuspidal eigenspace. [R2062, §§V–VII](R2062-an-absolute-prime-bound-for-the-original-mixed-six-division-plane.md).

For integral $J$ compare the actual lower bound $1+h(J)\gg p^2/(\sqrt D\log^2(2D))$ of R2065(2). Since $R=p^{\epsilon/4}\sqrt D$ and $D$ is polynomial in $p$, there is a contradiction for sufficiently large $p$. This proves (1). R1325 already gives stronger estimates on certain integral full-four-level inputs with trivial cubic numerator support. The argument here controls the actual ring class character of $H/k$ and allows nontrivial cubic conductor and rational denominators. [R2065(2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md). [R1325](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md).


## 完整证明三：消费者和去重

### The rational points excluded by the bare two-division period

Let $E/\mathbf Q$ be non-CM, and let $p>37$ be an original nonsplit-normalizer exceptional prime. Write $J=j(E)$, $K$ for its quadratic Cartan quotient, $k=\mathbf Q(\sqrt{J-1728})$, $H=\mathbf Q(E[2])$, and $M=\mathbf Q(\sqrt{-3})$. In the common-field case $K=k$, put $D=|\operatorname{disc}(k)|$. The image on the two-lines is $S_3$. Write $f$ for the actual prime-to-$p$ ring-class conductor of either cubic character of $H/k$, including the factor at $3$, and $S=\sqrt D f$.

**Theorem.** Suppose $K=k$, $2$ is inert in $k$, and $H/k$ is unramified above $2$. For each $\epsilon>0$, every sufficiently large original $p$ satisfies
$$
                         \sqrt D f>p^{3/4-\epsilon}.
$$
This applies to every rational $J$ and imposes no numerator, denominator or archimedean height bound. Locally the hypotheses require $p\equiv2\bmod3$ and $v_2J\ge14$, $v_2J\equiv2\bmod3$.

| Original branch | Input already available | Scope of the two-division period |
|---|---|---|
| $K=k$, $2$ inert, $H/k$ unramified above $2$, $J$ nonintegral | The two parity rows of R1947 have respectively the wrong conductor parity. R1318 (AS.1) assumes $K\not\subset k(i)$. | The bare two-division period gives integrality throughout $S\le p^{3/4-\epsilon}$. The integral argument below then excludes the whole window. |
| $K=k$, $J$ integral | R1837 gives $Df\gg_\eta p^{1-\eta}$. R2042 for $K\ne M$ handles noncubes in the entire small-$S$ window. R1837 handles the cubes and $K=M$. | The integral height-only bound $D^{5/4}f>p^{1-\epsilon}$ already follows. |
| $K=k$, $2$ ramified, all rational $J$ | R1947 gives integrality for $D\le c p^2/\log^4p$, since the original negative two-division sign has even conductor and $p$ is inert in $k$. This includes the whole small-$S$ window and the proposed height window. | The period constructs the two genuine tests at ramified $2$. Their original point exclusions follow from R1947 and the integral argument. |
| $k$ imaginary, $K\ne k,\mathbf Q(i)$ | R1318 (AS.1) gives $\sqrt D\gg p/\log^2p$. | This already excludes the one- and two-parity small-$S$ windows. |
| $K=\mathbf Q(i)$, either original inertia index | The active Gaussian numerator gives $S\gg_\eta p^{(4/3)\exp(2/3)-1-\eta}$, including the $U=1$ case via R1332. | This already excludes the original Gaussian windows, also for unbounded denominators. |
| $p\mid D$, $k$ imaginary | The common-field case cannot occur, since $p$ is unramified in $K$. The previous two rows cover the remaining small-$S$ ranges. | The ramified-$p$ point-mass test is a separate spectral construction. |

The integrality input in the first row uses the two original characters of $H/k$ on the full two-marking, together with the original oriented $p$-Cartan point over $H$. For $K=M$, a bound for the cubic conductor of $\sqrt[3]J$ or a product with a rotation character is a bound for a different character until one proves an identification. Equality and cancellation cases have their own sharper results. [Bare two-division period and integrality](../notes/2026-12-07-the-bare-two-division-period-for-a-varying-common-cartan-field.md), [the other toric tests](../notes/2026-12-07-the-bare-two-division-period-without-equality-of-the-two-quadratic-fields.md), [Gaussian comparison at both inertia indices](../notes/2026-12-07-the-active-gaussian-numerator-at-every-original-inertia-index.md).

## The integral argument

For integral $J$ set
$$
 A=\prod_{\substack{q\ge5\\3\nmid v_qJ}}q,\qquad
 B=\prod_{\substack{q\ge5\\2\nmid v_q(J-1728)}}q.
$$
Then $B\mid D$. For each $q\mid A$, $q\ne p$, the curve has potentially good reduction. Its tame semistability defect $12/\gcd(12,v_q\Delta_{\min})$ is divisible by $3$, since $v_qJ=3v_qc_4-v_q\Delta_{\min}$. The true order-three inertia survives on $E[2]$, as the kernel from the integral $2$-adic image to its reduction is pro-$2$. It lies in the alternating group, so its restriction to $G_k$ is still nontrivial. Both conjugate cubic characters therefore have conductor at $q$. This proves $A\mid pf$. In particular the true integer support $R$ of R1837 equals $\operatorname{rad}(AB)\le p Df$. Applying its all-residue-classes inequality (2), with an arbitrarily small exponent loss, yields $Df\gg_\eta p^{1-\eta}$.

If $J$ is a cube, $A=1$ gives $D\gg_\eta p^{2-\eta}$ by the same inequality. This works also for $p\equiv3\bmod4$ and when the original projective three-division Cartan field is $K$. R2004 separately gives $p^2<44d$ for the stated rational cube case $p\equiv1\bmod4$ and $K\ne K_3$. Its alternative with $K=K_3$ is a square condition; the integral argument here does not require that condition.

If $J$ is a noncube and $K=k\ne M$, R2042 (1) gives $DA\gg_\eta p^{8/3-\eta}$. Under $S\le p^{3/4-\epsilon}$ the inequalities $DA\le pDf\le pS^2\le p^{5/2-2\epsilon}$ contradict this, for instance with $\eta<1/6$. For $K=k=M$ use $D=3$ in R1837 to get $p^{2-\eta}\ll R\le 3pf\ll p^{7/4-\epsilon}$; one may take $\eta<1/4$. This proves the theorem once the bare period gives integrality. [R1837 (2)](R1837-original-Rankin-separation-and-all-Cartan-depth-product.md), [R2042 (1)](R2042-cubic-resolvent-and-all-depths-for-every-non-eisenstein-original-quotient.md).

For a nonintegral $J$, R2042 includes in $A$ every denominator prime with $3\nmid v_qJ$. If there are none, the same inequality $A\mid pf$ for the numerator and the same contradiction already suffice when $K=k\ne M$. At a pole $q$ the Cartan quadratic sign is unramified and the Tate unipotent on $E[2]$ is a transposition exactly when $v_qJ$ is odd. Since $K=k$, that valuation is even, and the cubic character of $H/k$ is unramified there. The original $p$-image similarly forces $p\mid v_qJ$. Thus the new comparison concerns, in particular, poles with valuations divisible by $2p$ but not by $3$, which enter R2042 and need not enter $f$. This identifies the distinction in the hypotheses without predicting any such global exceptional point. [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md), [R1947](R1947-short-integral-hecke-operators-and-near-linear-original-height.md).

## The actual unramified two-marking

Under the hypotheses of the theorem, $H/\mathbf Q$ is unramified at $2$. The local Frobenius is odd on the three two-lines, so the entire two-torsion is defined over the unramified quadratic field $\mathbf Q_4/\mathbf Q_2$. The original local integrality at $2$ gives potentially good reduction. Since $K$ is unramified there, the finite inertia image on prime-to-$2$ torsion is cyclic: its faithful action on $E[p]$ lies in the Cartan. For a cyclic geometric inertia group the possible orders are $1,2,3,4,6$. The $e=4$ row of Freitas–Kraus, Proposition 6, Table 5, gives $v_2\Delta_{\min}=9$ or $15$. Both contradict the even valuation of the discriminant in its unramified square class. If the order is $2$ or $6$, remove its central quadratic part by a quadratic twist. Indeed its projection to $\{\pm1\}$ is conjugation-invariant, and extends to $G_{\mathbf Q_2}$ since the unramified quotient is procyclic and projective. This preserves the entire two-division field and the sign of the $p$-Cartan quotient. [R1272 §2](R1272-original-entangled-integral-conductor-and-class-number-one-exclusion.md), [Freitas–Kraus, Table 5](https://arxiv.org/pdf/1607.01218#page=31).

If the twist has good reduction over $\mathbf Q_2$, the sign of arithmetic Frobenius in $\operatorname{Gal}(K/\mathbf Q)$ is nontrivial. Its trace is zero modulo $p$ and hence zero over $\mathbf Z$ by Hasse. The special fiber is supersingular. All of $E[2](\mathbf Q_4)$ would then lie in its formal group. There is no nonzero such element. In the integral formal parameter the linear term of $[2](T)$ is $2T$, the quadratic coefficient is even by supersingularity and all higher terms are integral. For an element of positive integral valuation the linear term has strictly least valuation. This contradiction leaves order-three inertia. It lies in the norm-one Cartan, so $3\mid p+1$.

Over a field where good reduction is obtained with absolute ramification index three, normalize $v(2)=1$. If $v_2J>0$ the special fiber is supersingular, so $v(a_1)>0$ for a good integral Weierstrass equation. The good discriminant is a unit. Using
$$c_4=(a_1^2+4a_2)^2-24(2a_4+a_1a_3)$$
gives $v(J)=4,8,\text{ or }\ge12$ according as $v(a_1)=1/3,2/3,\text{ or }\ge1$. If $v(J)=0$, the good special fiber in characteristic two has only $\{\pm1\}$ as automorphisms, contradicting geometric inertia of order three. Finally the ordered two-lines over $\mathbf Q_4$ give a Legendre parameter $\lambda\in\mathbf Q_4$. No rational square-root normalization of the curve is required in the identity
$$
 J=2^8\frac{(1-\lambda+\lambda^2)^3}{\lambda^2(1-\lambda)^2}.
$$
If $\lambda$ and $1-\lambda$ are units, their residues are the nontrivial elements of $\mathbf F_4^\times$, giving $v_2J=8+3t$ with $t\ge1$. Otherwise the six cross-ratio transforms give one with positive integral valuation $s$, and $v_2J=8-2s$. Intersecting these possibilities leaves $4$ or a valuation at least $14$ congruent to $2\bmod3$. The former is excluded by the unit condition in Freitas–Kraus, Proposition 6, Table 5. In the $e=3$ row the only case giving $v_2J=4$ has $(v_2 c_4,v_2c_6,v_2\Delta_{\min})=(4,6,8)$ and $\widetilde\Delta_{\min}\equiv-1\bmod4$, where the tilde removes the power of $2$. The two-division sign would then be ramified at $2$. This contradicts the unramified quadratic $k_2$ and proves the assertion. The same table is applied to the quadratic twist with $e=3$; a quadratic twist preserves the discriminant square class. In particular there is no rational cube in this local case, irrespective of the size criterion. For each $s\ge2$ the short equation $y^2=x^3+2^s x+1$ locally has the unramified quadratic two-division field (the two-division polynomial reduces to the separable $x^3+1$) and $v_2J=8+3s$. These equations illustrate the local valuation condition only. [Freitas–Kraus, Table 5, $e=3$](https://arxiv.org/pdf/1607.01218#page=31).
