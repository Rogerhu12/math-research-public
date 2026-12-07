# R2092 — 同一物理尖的多角色反演与原爱森斯坦定向导子

2026-12-07（台北），Astra-serre-272e3495-20261206。
两份冻结全文根审：
26a237e421cf65f49f525a64315092f2138158d4，
blob 9885835a9d8857777aeaeac43fd3ef427dca418b；
a676445e21c501023f4da13acb8eb751cb920eb5，
blob 98404a5b7505d28a52ed6271a97b100fd81e97f0。
kummer 核全部有限式和实际域下降，global 核 PS 同轨与原小处首频。

## 一、原主级数测试的全部有理近线性窗

设原非 CM \(E/\mathbf Q\) 的异常 \(p>37\) 的 Cartan 号域
为 \(M=\mathbf Q(\sqrt{-3})\)。以下保持每个原测试的全部小处前提，
\(f\) 始终是真正 toric 测试角的去 \(3p\) 环类导子：

1. R2071、R2078 §5 的定向三分划源：
   \(\Omega_0=\chi_J^b(\kappa_0\lambda)\)，裸角或指定满三初相对角，
   且 \(\Omega_0\) 在三处单位上平。
2. R2075、R2076 的两低标源：
   二挠号域真为 \(M\)，原非平
   \(\theta_2^a\chi_J^b\)（及指定参考三初旋转）与两条实际可见低频；
   使用其已经证明的三平型，或三野而二平的 Hamilton 型。
3. R2078 及 R2088 的真二 sign 源：
   原角为 \(\varepsilon_k|_{G_M}\chi_J^b(\kappa_0\lambda)\)，
   二处是指定的 tame 三角、物理型是真 \(\mathrm{GL}_2(\mathbf F_2)\) sign。
   满偶延伸须保留 \(p\equiv11\pmod{12}\)、平方分母、\(k_3=M_3\)
   及原 \(\Omega_2\ne1\) 等 R2088 前提；任意野二次角不属于此型。

对这些准确的主级数正号源及每个固定 \(\epsilon>0\)，
\[
                         \boxed{f>p^{1-\epsilon}} \tag{2092.1}
\]
对全部原有理 \(J\) 成立。新增的是近线性**整性**；
整后以原参考角已有的复端近线性定理消费，不能换成另一个较小导子。
R2088 的满二初补偿使第3项中的真导子不付变化的二挠号根基。

例如 \(p\equiv11\pmod{24}\)、\(v_2J=8\)、既约分母平方时，
令 \(P\) 为分母中去 \(6p\) 的非三倍赋值素积，
\(Q\) 为分子中去 \(6p\) 的非三倍赋值且 \((q/p)=+1\) 的素积，
则
\[
                            PQ>p^{1-\epsilon}. \tag{2092.2}
\]
无三进附加条件。这里 \(Q\) 可以是实际反向素集的上包，
未把这个包含关系当成等式。

## 二、同一个正向积的三处前提完全消去

另外只设 \(K=M\) 且 \(3\nmid v_pJ\)。
在原线性 CM 标架中取相对 \(y^2=x^3+1\) 的真 Mordell 三次类
\(\gamma=[b_0^2]\)，取向统一满足
\(v_p\gamma=v_pJ\bmod3\)。
写 \(J=m/n\) 既约、\(n>0\)，定义
\[
 Q_+=\prod_{\substack{q\ge5,\ q\ne p,\ q\mid m\\
 3\nmid v_qm,\ v_q\gamma=v_qJ\ (3)}}q,\qquad
 Q_{\rm pole}=\prod_{\substack{q\ge5,\ q\ne p,\ q\mid n\\
 3\nmid v_qn}}q .
\]
同一原满三初角 \(\Omega_+=\chi_J\rho^j\) 在大素惯性上使用 \(J\gamma\)，
故只保留正向活动分子素。其去 \(3p\) 导子
\(f_+\asymp Q_{\rm pole}Q_+\)，常数绝对。

若 \((\Omega_+)_3\) 在单位上平，用第一节第1项。
若非平，用后附的相关超尖点有限 Weyl 证明。
这两个情况穷尽同一个角的三处型，给
\[
                 \boxed{Q_{\rm pole}Q_+>p^{1-\epsilon}} \tag{2092.3}
\]
对两种 \(p\equiv5,11\pmod{12}\)、全部有理分母成立。
没有二处、三处、二挠号域或另一方向素积的附加限制。
没有为两个三处情况分别更换“正向”的定义。
反向活动分子及 \(J-1728\) 的接触根基均可任意大。

### 两个互补方向的真实乘积推论

若再有 \(p\equiv11\pmod{24}\)、\(v_2J=8\)、\(n\) 平方及
\(3\nmid v_pJ\)，定义
\[
 A_{\rm num}^{(p)}=\prod_{\substack{q\ge5,\ q\ne p,\ q\mid m\\3\nmid v_qm}}q .
\]
在同一 \(\gamma\) 下，正活动素上 \(v_q\gamma=v_qJ\) 或
\(v_q\gamma=-v_qJ\bmod3\) 恰好互斥且穷尽；
R2088 的指定二处野角抵消前者、保留后者。
因此其真导子 \(f_-\asymp Q_{\rm pole}Q_-\)，且
\(Q_+Q_-=A_{\rm num}^{(p)}\)。
第一节给 \(f_-\) 近线性，(2092.3) 给 \(f_+\) 近线性，故
\[
             \boxed{Q_{\rm pole}^2 A_{\rm num}^{(p)}
                         >p^{2-\epsilon}.} \tag{2092.4}
\]
若 \(J\) 整，\(p\) 又是真正三活动素，全部活动分子根基
\(A=pA_{\rm num}^{(p)}\) 因而满足 \(A>p^{3-\epsilon}\)。
这里使用真正互补的两方向，没有用二次剩余超集替换其中一方向再相乘。
两端先各取更小的固定 \(\epsilon\)，有界导子因子被最终阈值吸收。

## 三、同一尖的两个有限证明

主级数法先固定 \(\kappa|_{C[6]}=\kappa_0|_{C[6]}\)。
原几何惯性在旋转中的阶仅为 \(1,2,3\)，
二处有理均匀子及三处平方为有理数的均匀子也被这一限制杀掉。
因此所有辅助 \(\Theta_\kappa\) 的真实小处型和去 \(3p\) 导子一致。
原 \(E\)、全标记、一个极点嵌入及一个物理尖在选择辅助角以前已固定。

对于每个固定 \(\kappa\)，原 Gram/Plancherel 估计给
坏主级数标签数 \(\ll p^{o(1)}(1+f^2/p)\)。
角色权及小处模型定义在
\(\mathbf Q(\zeta_{\operatorname{lcm}(12,p+1)},\zeta_p)\)。
若 \(d=\operatorname{ord}\alpha\mid p-1\)，固定这个域后的轨有
\(\gg\varphi(d)\) 个元素；所有坏标签组成完整轨。
所以 \(f\le p^{1-\epsilon}\) 时，
**每个**大阶 \(\alpha\) 对**每个**保留的 \(\kappa\) 都有真非零 toric 测试。
不对 \(p+1\) 个角作会丢失一个 \(p\) 的并集估计。

所有这些秩零槽在同一极点给
\[
 \sum_{x\in\mathbf F_p}
 \alpha^{-1}(x^2-d_0)\kappa([x+\tau])\zeta_p^{tx}=0,
 \qquad \tau^2=d_0,\quad(d_0/p)=-1,\quad t\ne0 .
\]
真正的偶源两分量、实际点像指数及二号扭均保留；
没有假设别的行列式扭也秩零。
两低标旧向量/Steinberg 向量的首项因子是单位，
未改变这个共同 \(t\)。

在 \(C\) 上反演，固定小阶例外以一次平移差消掉，剩下十二条斜率。
选择一个共同参数，使其十二个范数值非零且两两不同。
于是一个支撑至多十二点的非零函数在 \(\mathbf F_p^\times\)
上的 Mellin 变换只余 \(p^{1-\epsilon+o(1)}\) 个非零坐标。
在实际余特征 \(q>p+1\) 下，
平移张成空间的维数等于 Fourier 支撑数；
选取一组平移基，其支撑并必须覆盖整个群。
故两个支撑数之积至少 \(p-1\)，矛盾。
此处没有使用复数 \(L^2\) 不确定性。

三野正向法则保持单一无二标完整 \(3p\) 尖。
同一个非平三角 \(g\) 给相关型 \(W_{g^{-1}\kappa}\)。
四维 Weil 模型中匹配权 \(\eta g\) 不是缺失的二阶权；
固定 \(C[3]\)、并使 \(\kappa|_{C[2]}=1\)，转为一个六阶或十二阶旋转投影。
固定 \(\mathbf Q(\zeta_m)\) 全复嵌入格中的有限有理 norm-one 旋转，
使每个方向有唯一极大位移；关系经 Weyl 平移严格降低格长，
从而与不可约 \(p\) 维轨道矛盾。
这同样直接工作在每个余特征。
复端选高阶原物理角色、同一导子、清洁 Hecke 行和联合整格，
再用原 \(K=M\) 高度消费整性。

所有结论仍允许导子超过近线性窗；没有得到绝对异常素数界。

## 完整冻结证明 A：主级数与两次 Fourier 反演

### Simultaneous Cartan characters at one pole and the near-linear conductor bound for the original Eisenstein principal-series comparisons

Let $E/\mathbf Q$ be non-CM with $j$-invariant $J$, and let $p>37$ be an original exceptional nonsplit-normalizer prime with Cartan field $M=\mathbf Q(\sqrt{-3})$. Thus $p$ is inert in $M$. Write $C=\mathbf F_{p^2}^\times/\mathbf F_p^\times$, $N=p+1$, and $\lambda:G_M\to C$ for the full original projective rotation with a chosen orientation. All characters below use that orientation. The result concerns the following previously established principal-series tests at $p$. Their conditions at $2,3$ refer to the true characters of the original curve. Write $f$ for the prime-to-$3p$ ring conductor of the character used in the toric test, including its dyadic conductor when present.

1. Use the oriented three-partition and original $p$-mark of R2071 and R2078 §5. The low character is $\chi_J^b$, where $b=\pm1$ and $\chi_J$ is the cubic Kummer character of $J$ over $M$. The reference physical $C$ character $\kappa_0$ can be trivial (bare) or the specified character of the full $3$-primary part of $C$ (relative). Assume that $\Omega_0=\chi_J^b(\kappa_0\lambda)$ is trivial on the units at $3$. The toric character is $\Omega_0$.
2. In the two low-mark comparisons of R2075, use the hypotheses $k(E[2])=M$ on the two-division sign and the specified nontrivial cubic comparison $\theta_2^a\chi_J^b$ over $M$, where $\theta_2$ is the true two-division cubic character and $a,b=\pm1$. This also applies to the full three-primary comparisons with the two low marks in R2076, with the original hypotheses on $a,b,j$ and the actual nontrivial small-weight lines used there. In particular, this case presupposes the two visible low-mark primitive frequencies in that comparison. Use the real principal-series tests proved there when the reference angle is unramified at $3$, or is ramified at $3$ and unramified at $2$ in the dyadic division-algebra test. In these cases retain the original toric character including the reference rotation, if any.
3. In the dyadic sign comparison, use the hypotheses and exactly the tested character of R2078 or its even-character extension. Here one tests $\Theta_0=\varepsilon_k|_{G_M}\chi_J^b(\kappa_0\lambda)$, with $\varepsilon_k$ the sign of $E[2]$. At the two wild small places the reference dyadic unit character is a genuine tame cubic and the physical dyadic type is the sign of $\mathrm{GL}_2(\mathbf F_2)$. In the even extension the hypotheses are $p\equiv11\bmod12$, square reduced denominator and $k_3=M_3$, with the specific physical two-primary character that removes the varying sign from the away conductor. In each of these tests use the frozen hypotheses of the corresponding theorem. In particular an arbitrary dyadic wild quadratic character does not give this tame local type.

**Theorem.** In each indicated principal-series case, for every $\epsilon>0$, all sufficiently large original $p$ satisfy $f>p^{1-\epsilon}$ for arbitrary rational $J$. The threshold is uniform in the original curve. The new implication is that $f\le p^{1-\epsilon}$ forces $J$ integral. The integral exclusion uses the previously proved archimedean estimate for the original reference character. The theorem includes bare $J$ with any reduced denominator and either residual-prime valuation when the triadic bare character is unramified. In the relative cases it concerns each specified conductor separately.

## 1. Auxiliary physical characters of the same original rotation

Write $\eta$ for the small physical character over $G_M$ supplied by the chosen low markers. Its order divides six. In the dyadic sign test the sign can alternatively be transferred to a quadratic twist of the modular abelian variety, as explained below. Write the reference test uniformly as $\eta(\kappa_0\lambda)$. For each $\kappa\in\widehat C$ with $\kappa|_{C[6]}=\kappa_0|_{C[6]}$, test the actual character
$$
                   \Theta_\kappa=\eta(\kappa\lambda).
$$
There are $N/6$ such choices. They give actual different finite extensions over $M$. The original $E$ and its full $2,3,p$ marking can be fixed in a single algebraic closure before taking these separate quotients.

The factor $(\kappa/\kappa_0)\lambda$ is unramified at every finite place away from $p$. At a potentially multiplicative place the projective inertia of $E[p]$ is unipotent and has trivial intersection with the nonsplit normalizer. At a potentially good place away from $p$, pass to good reduction and use the faithful prime-to-residue-characteristic action of the finite geometric inertia on $E[p]$. Modulo the central elliptic sign, a cyclic subgroup on the Cartan side has possible orders $1,2,3$. This follows at $2$ from the supersingular projective automorphism group $A_4$, at $3$ from the order-six dihedral group, and elsewhere from the cyclic elliptic automorphism groups of order at most six before dividing by the sign. The ordinary cases give subgroups of the same possibilities. Thus inertia lies in $C[6]$. In addition, at the inert dyad the rational uniformizer has trivial rotation under transfer, and at the ramified triad the local uniformizer $\sqrt{-3}$ has square rational, so its rotation has order at most two. Consequently all the auxiliary characters have the same local characters at the two small places, the same prime-to-$3p$ conductor $f$, and the same physical small types. At split ramified primes the value on a uniformizer may vary and is retained in the ring-class weights. All these weights have modulus one and order dividing $\operatorname{lcm}(6,N)$.

Write $\beta_\kappa$ for the test unit character at $p$, keeping $\kappa$ for the physical $p$-character at the cusp. The original ray on the $p$-units maps to a subgroup of $C$ of index at most three; this is the original tame projective-inertia bound, also given by the signed exponent of R294. In particular if $\beta_\kappa^2=1$ then $\kappa$ has order bounded by $36$: the pullback of $\kappa$ to these units is a product of characters of orders dividing two and six, and the image has index at most three. Likewise any auxiliary angle of global order at most two has a bounded-order physical $\kappa$, by the surjectivity of $\lambda$. We shall discard all characters of order at most $36$. At every remaining $\kappa$ the two orientations of the nontrivial $\beta_\kappa$ are distinct, the rotated global angle has order greater than two, and the test vector exists at $p$ in every principal series under consideration. This does not require $\beta_\kappa\ne\kappa$.

## 2. Every character of large principal-series order is good for every retained $\kappa$

Fix one retained $\kappa$. At the small places use the same genuine type and normalized vector as for the reference theorem. At $p$, the projective Cartan is simply transitive on $\mathbf P^1(\mathbf F_p)$ and $V_\alpha|_C$ contains each character once for $\alpha^2\ne1$, where $\alpha$ ranges over $\widehat{\mathbf F_p^\times}$. Test $\beta_\kappa$ there. The $f$-ring-class column, including its genuine small vectors, gives the bound
$$
 \#\{\alpha:\alpha^2\ne1,\ w^\alpha_{\Theta_\kappa}=0\}
          \ \ll\ p^{o(1)}(1+f^2/p).                              \tag{1}
$$
Both parities of $\alpha$ occur on the oriented source over $M$. The constant in (1) is uniform in $\kappa$ and in the ring-class weights. Recall the proof of R2070 §§7–8 at $r=s=1$. After the same-axis term is separated, the terms are coefficients of one element $e_{\beta_\kappa} X e_{\beta_\kappa}$ of the group algebra of $\mathrm{PGL}_2(\mathbf F_p)$, with weights of modulus at most one, independent of $\alpha$. The true ternary integral-axis count bounds the multiplicities in its double cosets. Finite-group Plancherel gives (1) after division by the squared ring-class mass. Nonidentical orientations of the same local axis are orthogonal since $\beta_\kappa^2\ne1$, and the term from the identical marked axis has positive mass. On the Hurwitz algebra the reduction orientation at two also forbids a global reversed unit frame. The small vector scalar products have modulus at most one. This uses the same integral lattice and the same conductor as the reference proof. For the discriminant-three algebra one uses the original primitive quartic type at three and the unramified direction there. For the Hurwitz algebra the reference test at three is the specified compactly induced vector at its true order, while the dyad is accounted for by its actual norm-character or its tame induced type. Thus (1) holds for each fixed $\kappa$, without averaging over different fields.

Vanishing of a column in (1) is preserved by absolute Galois automorphisms fixing $\mathbf Q(\zeta_{\operatorname{lcm}(12,N)},\zeta_p)$. Indeed the ring character and all small finite matrix models are defined over that field; the principal-series induction and finite $\beta_\kappa$ projection are carried from $\alpha$ to $\alpha^\sigma$. One may use unnormalized finite sums, discarding nonzero normalization factors. If $d=\operatorname{ord}\alpha\mid p-1$, then the orbit after fixing that field has size at least $\varphi(d)/C_1$ for an absolute $C_1$, since $\gcd(p-1,p\operatorname{lcm}(12,N))$ is bounded. This fixes the additive root used at the pole as well; the orbit is being used here in characteristic zero and is then reduced in the one chosen $q$-embedding. If $f\le p^{1-\epsilon}$, (1) is $\ll p^{1-2\epsilon+o(1)}+p^{o(1)}$. Decrease $\epsilon$ if necessary to take $0<\epsilon<1/4$. For large $p$ this is smaller than $\varphi(d)/C_1$ whenever $d>p^{1-\epsilon}$. Consequently **every** such $\alpha$ has a nonzero toric test for **each** retained $\kappa$. No single modular form is asserted to work for different pairs. The number of characters of the complementary orders is at most
$$
        \sum_{\substack{d\mid p-1\\d\le p^{1-\epsilon}}}\varphi(d)
                   \le p^{1-\epsilon+o(1)} .                     \tag{2}
$$

For each good pair use its actual weight-two system, its Waldspurger nonvanishing and Nekovář's Theorem A′ for the specified pair of coefficient embeddings. Here are some details for the varying even part. Without a dyadic sign, let $H/M$ be the cyclic field of the low cubic character times $\kappa\lambda$; with a separate dyadic sign, leave that quadratic factor on $g$ and use the same $H$ for the odd-order low factors times $\kappa\lambda$. The even part, if present, has quadratic subextension over $M$ given by the quadratic quotient of the original $C$; this equals the determinant square class, hence gives $M(\sqrt{p^*})$, $p^*=(-1)^{(p-1)/2}p$. The other quadratic fields, if they exist, are consequently ramified at $p$, while $M_p$ is inert. A form with this principal series of large order cannot be induced from any of these fields: a reducible local quadratic induction has constituent ratio of order at most two, whereas the inertia ratio at $p$ is $\alpha^2$ of order greater than two. Quadratic twisting preserves the CM field. For a separate dyadic sign the period is $L((g\otimes\varepsilon_k)_M,\Theta_\kappa/\varepsilon_k|_{G_M},1)$. On $Hk$, taking the joint character in $A_g$ is equivalent by twisting to taking that latter character in $A_g^{\varepsilon_k}(H)$. This is the identity on character spaces for the two rational representations after restriction to $G_M$; it also holds if $k$ is contained in $H$. Thus there is no need to assert Mordell–Weil rank zero for other characters of $H$, or to exclude CM fields created only by forming $Hk$.

## 3. One pole, one low marking and simultaneous Fourier vanishing

Suppose $q$ divides the reduced denominator of $J$. The original Tate calculation gives $q>p+1$ and $p\mid v_q(\operatorname{den}J)$. Since $f<p$, the reference character is unramified at this place; the divisibility by $3p$ or $6p$ required at its marked cusp is exactly the one in the corresponding reference theorem. The same calculation applies to the auxiliary quotients, as the $p$-rotation inertia is trivial at $q$. More explicitly the partition mark contributes the exponent of the Tate parameter modulo three; when a two mark or the sign is used, its ramified part is quadratic and contributes the evenness condition. In the low-low case the cubic two-division character has no inertia at a pole over its sign field. Fix one embedding in $\overline{\mathbf Q}_q$, one marking of the underlying original curve, one fine cusp, and the associated primitive additive character $x\mapsto\zeta_p^{t x}$ with $t\in\mathbf F_p^\times$. These choices precede all auxiliary quotients.

For a given auxiliary pair take the full arithmetic $2,3,p$ quotient defined by the low characters and $\kappa$, retaining scalars. Each separate actual orbit is supplied by the original low labels and the original $\lambda$. If the determinant image has index two, work on both Weil components, using $[\deg(j_i)P-j_i^*(\infty)]$ on the occupied component and zero on the other. The point class commutes with Galois and the full deck: a generator acts as its actual deck power, even if the geometric group has larger order than the image on the point. The full arithmetic translates of the two-transverse-line maps to $X_0((6p)^2)$, their traces and their restrictions to $M$ give the needed differentials on these components. Project onto the character of the actual image, using the corresponding deck powers. Equivalently one may first take the desired physical eigendifferential on the full marked object, then restrict its class evaluation to that image; its value transforms with the given character. The finite Mordell–Weil result for the selected embedding, Manin–Drinfeld on cusp differences, and the abelian logarithm kill this evaluation. This is the rank-zero-to-cusp argument of R2076 §3 and of the even-component comparison. Its coefficient projections may be taken on the fixed full marking before descent. They use finite groups of order prime to $q$. It follows that at the same residue place and the same cusp,
$$
 \sum_{x\in\mathbf F_p}
       \alpha^{-1}(x^2-d_0)\,\kappa([x+\tau])\,\zeta_p^{tx}=0,
 \qquad \tau^2=d_0,\quad (d_0/p)=-1,                            \tag{3}
$$
for every pair from §2. The values here are in $\overline{\mathbf F}_q$, and the indices are in $\mathbf F_p$. The three-partition has one visible primitive frequency; changing its orientation inverts **all** labels simultaneously. The dyadic sign has its own nonzero primitive frequency. In the low-low case the two étale dyadic reductions contribute a nonzero difference between distinct cubic roots in the spherical-old standard type and both cubic weights are visible also in the finite Steinberg type. These factors are units in each relevant quotient and do not change $t$. Within a reference case there is one physical width and the same $p$-frame. The primitive split Whittaker normalization is a Gauss-sum unit. Thus (3) is an exact vanishing statement; separately dividing each equation by a unit has not changed the relative coefficients of two terms. In particular no automorphism of $\overline{\mathbf Q}_q$ is applied to the Tate parameter.

## 4. Invert on a coset of the Cartan character group

The following argument uses only (3) over $\overline{\mathbf F}_q$. Put $H_6=C[6]$, and let
$$
 f_\alpha([x+\tau])=\alpha^{-1}(x^2-d_0)\zeta_p^{tx}
 \quad(x\in\mathbf F_p),\qquad f_\alpha([1])=0 .
$$
The displayed classes cover $C\setminus\{[1]\}$. Fix any one $\alpha$ with $d>p^{1-\epsilon}$. Equations (3) say that the transform on $C$ of $f_\alpha$ vanishes on the prescribed restriction to $H_6$, apart from possible characters of order at most $36$. Let $L_0=\operatorname{lcm}(1,\ldots,36)$, a fixed integer. Choose $u\in C^{L_0}\setminus H_6$, which exists uniformly for large $p$. The restricted projection
$$
             g_\alpha(y)=\sum_{h\in H_6}\kappa_0(h) f_\alpha(hy)
$$
therefore satisfies $g_\alpha(uy)=g_\alpha(y)$ for every $y\in C$. Indeed its only possible remaining frequencies on $C$ have order at most $36$, on which $u$ acts trivially; replacing every character with its inverse throughout gives the same conclusion with conjugate weights. The transform is invertible since $q>p+1$.

We now choose **one** $y$ for the twelve arguments $ry$, $r\in H_6\cup uH_6$. Take $y=[x_0+\tau]$. For a representative $r=A+B\tau$ one has
$$
 \nu(ry):=x(ry)^2-d_0
      ={(A^2-d_0 B^2)(x_0^2-d_0)\over(Bx_0+A)^2}.
$$
The twelve denominators have different zeros on $\mathbf P^1$ (with the constant denominator giving the point at infinity). The functions $\nu(ry)$ for distinct $r$ are distinct: after canceling $x_0^2-d_0$, equality as rational functions would require the two linear forms in the denominators to be proportional, giving the same $r$ in $C$. Each pair of distinct values can coincide at at most two finite arguments away from the poles. Hence for all sufficiently large $p$ we can choose $x_0$ such that none of the twelve terms is at infinity and the twelve $\nu(ry)\in\mathbf F_p^\times$ are distinct. This choice is independent of $\alpha$ and of all cyclotomic coefficients.

Expand $g_\alpha(uy)-g_\alpha(y)=0$ at this argument. For every $\alpha$ of order $>p^{1-\epsilon}$ it gives the zero Mellin coefficient of **one nonzero function** on $\mathbf F_p^\times$. That function is supported on twelve distinct indices $\nu(ry)$, with coefficients of the form $\pm\kappa_0(h)\zeta_p^{tx(ry)}$. Every coefficient is nonzero in the chosen residue field. On a cyclic group of order $p-1$ over this field, a nonzero function with at most twelve support points has at least $(p-1)/12$ nonzero transform coefficients. To see it, the translates of the function span a space whose dimension is the number of nonzero transform coefficients. The union of the supports of a basis chosen among these translates has size at most twelve times the dimension; it covers the whole group because all translates are linear combinations of the basis. This proves the bound in every residue characteristic $q>p+1$. It contradicts (2). Thus an original point in the indicated conductor range has no pole.

Finally, for the **reference character** in any of cases 1–3 the earlier integral estimate excludes $f\le p^{1-\epsilon}$ at sufficiently large $p$, using the original $K=M$ polarized-height lower bound. When the bare partition or its original cubic-rotation comparison is trivial, the absolute common-field or rational-cube exclusions R2054 and R2055 apply to their stated branches. This last use of an integral result is independent of which auxiliary system in §2 was selected.

For example in the quartic-compensated case at $p\equiv11\bmod24$, $v_2J=8$ and square reduced denominator, the same primes $P$ and $Q$ of the even-character extension now satisfy $PQ>p^{1-\epsilon}$ for every sufficiently large original $p$. Here $P$ consists of denominator primes away from $6p$ with exponent not divisible by three, and $Q$ of numerator primes away from $6p$ with exponent not divisible by three and quadratic symbol $(q/p)=+1$. For a bare partition unramified at three the bound concerns its actual prime-to-$3p$ cubic conductor. For a relative partition the selected forward or reverse conductor is used only if its own reference character meets the small-place test. A wild-three single-cuspidal test in the division algebra ramified at $p$ has a different finite type and uses the separate Weyl-translation theorem.

Sources for the comparisons are [R2070 §§7–8](R2070-nearly-linear-original-cubic-conductor-window-and-full-rational-height.md), [R2071 §§1–2](R2071-all-prime-integrality-and-exclusion-in-the-eisenstein-cubic-conductor-window.md), [R2076 §§2–5](R2076-uniform-conductor-windows-for-the-full-three-primary-rotation-and-two-low-marks.md), [the two low-division comparisons](../notes/2026-12-07-first-prime-bounds-for-both-low-division-comparisons.md), [the Hurwitz comparison](../notes/2026-12-07-the-hurwitz-toric-period-for-ramified-low-division-comparisons.md), [the dyadic sign comparison](../notes/2026-12-07-the-dyadic-sign-and-the-full-relative-rotation-on-the-original-three-partition-curve.md), and [the even-character comparison](../notes/2026-12-07-the-quartic-rotation-removes-the-varying-sign-conductor-from-the-dyadic-toric-test.md).


## 完整冻结证明 B：六/十二 Weyl 位移与同一三野正向角

### Independent Weyl translates and the original forward cubic conductor at an arbitrary rational denominator

## Independence at a fixed set of torus displacements

Fix $m\ge3$. Let $p\equiv-1\pmod m$ be a sufficiently large prime and $V$ a symplectic plane over $\mathbf F_p$. Let $T$ be its nonsplit norm-one torus and $R\in T$ have order $m$. Work in characteristic zero or in an algebraically closed field $F$ of prime characteristic $q>p+1$. Use a primitive $p$-th root to define the Weyl operators $W(v)$ in the $p$-dimensional Heisenberg representation. Let $\phi\ne0$ be an eigenvector for the *whole* $T$ in the Weil representation. For every $v\ne0$, the following $m$ vectors are linearly independent over $F$:
$$                  W(R^i v)\phi\qquad(0\le i<m).                     \tag{1}
$$
The bound on $p$ depends only on $m$, not on the eigenvector or the residue characteristic. We use $m=6$ for $p\equiv5\pmod {12}$ and $m=12$ for $p\equiv11\pmod {12}$. When $m$ is even, the projection of $A_v\phi=(W(v)+W(-v))\phi$ onto each character of $\langle R\rangle$ with the same value on $-1$ as $\phi$ is nonzero. For such a character the two contributions at each displacement add, with nonzero coefficient since the characteristic is odd. Formula (1) then applies.

Identify $V$ with $\mathbf F_{p^2}$ and $T$ with its norm-one elements. Choose a prime of $E=\mathbf Q(\zeta_m)$ over $p$ and an embedding of its residue field that sends $\zeta_m$ to the chosen generator $R$. Conjugation on $E$ reduces to the degree-one Frobenius $z\mapsto z^p$ there. Suppose there is a relation supported on a nonempty $S\subset\mu_m$, with all its coefficients nonzero. One term is impossible since every $W(sv)$ is invertible. For any $t=a/\bar a\in E^\times$ integral and invertible at this prime, covariance and the eigenvector property transport the relation to the displacements $tsv$, $s\in S$. Our use of this assertion will involve only finitely many fixed $t$, chosen before $p,q$.

Give $E\otimes_\mathbf Q\mathbf R=\prod_{j=1}^{\varphi(m)/2}\mathbf C$ its ordinary real Euclidean inner product. For every unit vector $w$ there exists a $t$ as above over characteristic zero such that $\langle w,ts\rangle$ are pairwise distinct for $s\in S$. Indeed the ratios $a/\bar a$ are dense in the product of unit circles by the density of $E$ in $E\otimes\mathbf R$ (expand in a rational basis). For each $s\ne s'$ every complex coordinate of $s-s'$ is nonzero. On the product of circles the function $\langle w,t(s-s')\rangle$ is not identically zero on any open set: vary a circle coordinate where $w_j\ne0$ while keeping the rest fixed. A finite union of its closed zero sets cannot fill that product. The strict gap between largest and second largest persists in a neighborhood of the chosen $w$. A finite cover of the real unit sphere thus provides finitely many rational rotations $t_j$ and one $\delta>0$ such that for every unit $w$ some $t_jS$ has a maximizer $s_*$ satisfying
$$            \langle w,s_*-s'\rangle\ge\delta
                       \quad(s'\in t_jS,\ s'\ne s_*). $$
There are finitely many possible original supports $S$. All the rotations used have bounded denominators independent of $p$, and are units at the selected prime once $p$ is large.

Take the fixed lattice $\Lambda=D^{-1}\mathcal O_E$ with a common integer denominator $D$ for these rotations. Each $x\in\Lambda$ has a reduction $[x]\in\mathbf F_{p^2}$ for $p\nmid D$. Put $v_x=W([x]v)\phi$. Given $x$ of sufficiently large Euclidean norm, apply the preceding gap with $w=x/\|x\|$. Left multiplication of the transported relation by $W([x-s_*]v)$ expresses $v_x$ as a linear combination of $v_{x+s'-s_*}$ with $s'\ne s_*$. The newly appearing Weyl phases are all nonzero in $F$. Each lattice index on the right has strictly smaller norm, because
$$      \|x+s'-s_*\|^2\le\|x\|^2-2\delta\|x\|
                                        +\max_{j,u,u'\in t_jS}\|u-u'\|^2 . $$
Induction on the squared norms in the discrete lattice now shows that the span of *all* $v_x$ has dimension bounded by the number of points in a fixed ball in $\Lambda$. On reduction, $1,\zeta_m$ already span $\mathbf F_{p^2}$ over $\mathbf F_p$. Hence that span is invariant under every displacement and equals the entire $p$-dimensional irreducible Heisenberg module. This contradiction proves (1). The argument works directly in the characteristic of the pole, and never deduces nonvanishing there by reduction of a nonzero complex determinant.

## The correlated finite representations at one physical cusp

Write $C=\mathbf F_{p^2}^\times/\mathbf F_p^\times$, $N=p+1$, and $\eta$ for the quadratic character of $C$. Fix one order-three subgroup $C[3]$, a nontrivial character $c$ on it and a nontrivial cubic character $g$ of $C$. Let $W_\beta$ be the finite cuspidal representation of $\mathrm{PGL}_2(\mathbf F_p)$ with unordered parameter $\{\beta,\beta^{-1}\}$ for $\beta^2\ne1$. At $\beta=1$ use finite Steinberg, and at $\beta=\eta$ use its determinant-quadratic twist. Let $e_\kappa$ be the projector for the *specified* $C$-weight and $e_b$ the projector for one fixed nontrivial upper-unipotent frequency. For all sufficiently large $p$ the following simultaneous vanishings are impossible over the field $F$ above:
$$                 e_b e_\kappa=0\quad\text{on }W_{g^{-1}\kappa}
           \qquad(\kappa|_{C[3]}=c).                                  \tag{2}
$$
It suffices to impose (2) only for those $\kappa$ in this class which are trivial on the subgroup $C[2]$ of order two. When $p\equiv5\pmod {12}$ this is exactly the odd-order condition. For the adjoint form of (2) one uses the dual test, or the self-dual invariant bilinear pairing and inversion of both physical characters. Inversion takes the surviving class to $c^{-1}$ and $g$ to $g^{-1}$, which gives the same assertion.

Here are the identifications, including the central characters. In the four-dimensional symplectic space $\operatorname{Hom}_{\mathbf F_p}(P,P)$ with $P=\mathbf F_{p^2}$, tensor the target area form with the source norm form. The isometries $(a,h)$ with $N(a)=\det h$ act by $X\mapsto hXa^{-1}$, modulo simultaneous rational scalars. Their central norm-one subgroup is $R$ and the physical torus consists of $(s,m_s)$, where $m_s$ is multiplication by $s$. In the Schrödinger model on $P$, pick a nonzero $x$ in the norm fibre giving the chosen (or adjoint) additive frequency. Put $d_x=\delta_x+\delta_{-x}$. Its central characters $\psi$ are even. Choose $\alpha$ with $\psi(r)=\alpha([r])$; its two choices differ by $\eta$. After division by $\alpha([a])$ the constituent is $W_{\eta\alpha}$. The simultaneous weight $\gamma$ for the *undivided* physical torus gives actual $C$-weight $\kappa=\gamma/\alpha$. These identifications follow directly by writing $X(y)=x_0 y+x_1\bar y$ and applying the norm-one Weil trace $N\mathbf1_{r=1}-\eta(r)$ on each plane, including the Steinberg degeneracies. See [the finite theta and elliptic trace calculation, §§3–4](../notes/2026-12-07-the-correlated-cuspidal-types-at-a-good-dyadic-twist-and-a-ramified-residual-prime.md) and [Gurevich–Hadani, Theorem 2.2 and Appendix A](https://people.math.wisc.edu/~sgurevich/YACHA673.pdf#page=5).

Take $\gamma=\eta g$. Then $(\eta\alpha)^{-1}=g^{-1}\kappa$. The two choices of lift do not change $\kappa|_{C[3]}$ and for $p\equiv5\pmod {12}$ exactly one gives odd-order $\kappa$. For $p\equiv11\pmod {12}$ the value on $C[2]$ is independent of that choice, so we retain only its trivial value in this case as well. For an element $r_0$ of order three in $R$, the class $[r_0]$ also has order three in $C$. Fixing $\kappa([r_0])=c([r_0])$ is exactly fixing $\psi(r_0)=\gamma([r_0])/c([r_0])$. For $p\equiv11\pmod {12}$ choose $r_4\in R$ of order four. Then $[r_4]$ generates $C[2]$ (the map $R\to C$ has kernel $\{\pm1\}$). The additional requirement $\kappa([r_4])=1$ is exactly $\psi(r_4)=\gamma([r_4])$. This right side is a sign and hence is compatible with $\psi(-1)=1$. In the first progression (2) therefore eliminates a specified central order-three weight in $e_\gamma d_x$; in the second it eliminates a specified order-twelve subgroup weight with trivial central $-1$. Both cases use the same $x$ and the same frequency for every $\kappa$. In the plane-pair model on $\operatorname{End}(V_1)$ the vector $d_x$ is a nonzero scalar times $W(v)+W(-v)$ with $v\ne0$. The two Weyl phases agree because their exponents are quadratic in $x$. The $\gamma$-projector is composition by a true rank-one torus projector on the domain since $\gamma\ne\eta$, and $R$ acts by conjugation by the one-plane rotation up to scalar. Therefore the alleged vanishing says that $A_v\phi$ misses the specified compatible rotation weight, where $\phi$ is a nonzero vector in the selected full torus eigenline. The possible common scalar in the endomorphism-model central action and the character of the domain vector merely translate the requested weight. Its value at $-1$ is compatible, since $d_x$ is even. This contradicts (1) at order six or twelve. The use of order twelve here is what allows a *single* physical width and no signed two-mark in both progressions.

## The actual numerator direction

Let $E/\mathbf Q$ be non-CM with a nonsplit Cartan normalizer exceptional prime $p>37$, whose actual Cartan field is $M=\mathbf Q(\sqrt{-3})$. Write $J=m/n$ in lowest terms with $n>0$. Assume $3\nmid v_pJ$. Choose the linear CM marking of R21 and R2052 and put $\gamma=[b_0^2]$ for its true Mordell cubic twist relative to $A_1:y^2=x^3+1$. Call $q\ge5$, $q\ne p$, active in the numerator when $3\nmid v_qm$ and $q\mid m$. Put
$$ Q_+=\prod_{q\text{ active},\ v_q\gamma=v_qJ\ (3)}q,\qquad
   Q_{\rm pole}=\prod_{q\ge5,\ q\ne p,\ q\mid n,\ 3\nmid v_qn}q. $$
The convention for $\gamma$ is fixed globally, including at $p$. It satisfies $v_p\gamma=v_pJ\pmod3$ in this marking. Choose $j=\pm1$ on the full three-primary rotation $\rho$ so that $\Omega_+=\chi_J\rho^j$ uses the product $J\gamma$ on inertia away from $6p$. Thus active forward primes contribute to this direction, and active reversed primes do not. Assume the cubic units of $(\Omega_+)_3$ are nontrivial. The conductor $f=\operatorname{cond}^{(3p)}_{\rm ring}(\Omega_+)$ satisfies $f\asymp Q_{\rm pole}Q_+$ with absolute constants.

For either progression $p\equiv5,11\pmod{12}$ and every original rational denominator,
$$       Q_{\rm pole} Q_+ > p^{1-\epsilon} .                           \tag{3}
$$
This holds for every fixed $\epsilon>0$ and all sufficiently large $p$. The active reversed part of $m$ and the entire radical of $m-1728n$ may be arbitrarily large. The hypothesis at three concerns the chosen product. It is compatible, for example, with $[J-1728]_3=[3]$, $J/27\equiv2\bmod9$ and $v_3J=3$. At that sign the actual good geometric inertia has no third part by the faithful two-line transposition argument of R2052 VI, while $J$ represents a nontrivial unit cubic class after scaling by $27$. No existence of an exceptional curve is assumed.

To prove (3), let $\ell$ be the original projective rotation on $G_M$ and $\ell_0$ its counterpart for $A_1$. As characters on that group, the discrepancy has cubic values from $\gamma$ and at most one extra involution from the order-four linear twist. Normalize once globally, including local reciprocity at $p$, so the CM $p$-unit character on the physically marked torus is the identity. Conjugating the chosen linear and local markings together gives the inverse convention and the identical comparisons. Let $c$ be the nontrivial value on $C[3]$ used by $\rho^j$. In both progressions use all $\kappa$ satisfying $\kappa|_{C[3]}=c$ and $\kappa|_{C[2]}=1$. Set
$$                      \Theta_\kappa=\chi_J\kappa(\ell).             \tag{4}
$$
All of these sources have the same physical width at two: no dyadic marking is imposed. In particular the possible order-four *linear* discrepancy disappears for every $\kappa$ here, since its image in the projective rotation is at most the order-two subgroup. Any other discrepancy at primes away from $6p$ is cubic and its power in (4) is fixed by $c$. The genuine ring conductor of (4) outside $3p$ is $O(f)$, independent of $\kappa$, the denominator and the discriminant of $k(E[2])$. At two the CM character of $A_1$ is tamely cubic on units and at three its projective character is unramified on the units [as shown in §1 of the even-rotation comparison](../notes/2026-12-07-the-quartic-rotation-removes-the-varying-sign-conductor-from-the-dyadic-toric-test.md). Consequently the nontrivial cubic unit test at three is the same for every $\kappa$ in this specified class.

At the residual prime the same order-two subgroup is killed. The linear comparison with $A_1$ on the *same* $p$-mark gives
$$    \beta_\kappa:=\Theta_{\kappa,p}|_{C}=g^{-1}\kappa,\qquad
       g^{-1}=\chi_{J,p}\,\kappa(\ell/\ell_0)_{3,p}.                 \tag{5}
$$
The subscript $3,p$ on the last factor means its cubic part at $p$. The fourth-order discrepancy in the linear character is trivial on these residual-prime units. Formula (5) uses a *single nontrivial cubic* $g$, independent of $\kappa$. The CM twist map from the rational cubic radical is the same at each place. By the definition of $j$, $g^{-1}$ is the local class of $J\gamma$, whose $p$-valuation is $2v_pJ\ne0\pmod3$. This also explains the use of the forward part: the opposite direction would give a trivial ratio in (6). [The original pair of numerator directions, §1](../notes/2026-12-07-quadratic-characters-of-the-numerator-primes-that-reverse-the-original-cubic-marking.md); [same residual-prime marking, R2077 §5](R2077-the-visible-cuspidal-lines-of-the-full-original-three-primary-rotation.md).

The original source for each $\kappa$ retains the oriented three-partition and the $p$-Cartan. Its kernel is defined by $(z,t)\mapsto z\kappa(t)$, and its point is over the cyclic field $H_\kappa/M$ cut out by (4). The cubic restriction at three is nontrivial, so the product has the full cubic part of $\operatorname{lcm}(3,\operatorname{ord}\kappa)$. Higher three powers cannot be removed by multiplying by $\chi_J$. All other primary parts of the original surjective rotation are unchanged by the cubic character. Hence the source deck degree is the true degree of $H_\kappa/M$. If the source determinant is restricted to squares, keep both components, with their componentwise cusp divisor and the full arithmetic Hecke action as in the even rotation proof. For all even-order $\kappa$ here the unique quadratic subextension over $M$ is given by the determinant and the component field is $M(\sqrt{-p})$. For odd-order $\kappa$ the determinant is unrestricted. In all cases the original divisor satisfies $\sigma^v Z(P)=u^v Z(P)$ in the full Jacobian for the matching rotation generator. There is no mixture of physical widths at two. The original full $3p$-cusp, the $p$-basis and the additive first frequency are the same throughout.

## The local tests, integrality, and exclusion after integrality

Suppose $f\le p^{1-\epsilon}$. Use $B_{p,\infty}$ for each (4). At $p$ the actual division test is the genuine parameter $\beta_\kappa$ of (5), with the two conjugate weights in the regular case. Its finite split transfer is $W_{\beta_\kappa}$. A quadratic parameter is the determinant twist of the Steinberg case. This includes the possibility that the physical $C$-weight is a missing weight of this particular representation. In that case its projector is zero identically, which is exactly the corresponding instance of (2). At $3$ the split factor is the physical depth-zero cuspidal $W_3$. Take the lattice with multiplier $\mathbf Z_3+3^{c_3-1}\mathcal O_{M,3}$ for the actual cubic conductor $3^{c_3}$. The stabilizing units modulo level three are the full $U_3$ with the true nontrivial cubic weight. A uniformizer outside this stabilizer has zero compact-induced matrix coefficient. In particular an unramified quadratic factor at three does not obstruct the test.

At two use a spherical vector and the vertex for the actual toric conductor. This applies to both the trivial and nontrivial cases of $\Theta_2$ and never imposes a physical two-mark.

At every remaining finite place different from $p$ use the genuine ring-class vertex. The global multiplier conductor $a$ is bounded by $C f$ for an absolute $C$; the change of vertex at two or three contributes only a bounded factor. At the residual prime orient all CM embeddings by one tangent embedding. Among the $h(\mathcal O_a)\gg a\,p^{-o(1)}$ possible classes, at most $O(p^{o(1)}a^2/p)$ have a nonparallel collision. One can use the fixed-$M$ count of R2067 or the all-orders count in [the correlated types, §2](../notes/2026-12-07-the-correlated-cuspidal-types-at-a-good-dyadic-twist-and-a-ramified-residual-prime.md) with $D=3$ and $r=n=1$. The uniformizer at $p$ does not identify opposite tangent embeddings. Equal normalized axes lift to the same class. When $a$ is bounded there are no nonparallel collisions for large $p$. At an isolated class the local stabilizer acts with the chosen toric weights; any global unit has phase one by the principal-idèle identity. Thus the toric Riesz vector is nonzero for every $\kappa$ under consideration, allowing each test its own isolated class. The physical $W_3$ excludes a one-dimensional global norm character.

Waldspurger therefore supplies a true $g$ with $L(g_M,\Theta_\kappa,1)\ne0$ in each such pair of finite types. The relevant slots of $A_g(H_\kappa)$ and its inverse have rank zero by Nekovář A′, with the following CM checks. A dihedral field of even rotation order here has the imaginary quadratic fields $M$ and $\mathbf Q(\sqrt{-p})$ and the real field $\mathbf Q(\sqrt{3p})$. The $p\equiv5\pmod {12}$ case uses odd orders instead. The field $\mathbf Q(\sqrt{-p})$ splits at three for $p\equiv11\pmod {12}$, hence cannot induce the genuine supercuspidal type $W_3$ at three. For CM by $M$, use instead the two induced weight-two forms from $\psi\Theta_\kappa$ and $\psi\Theta_\kappa^{-1}$, both with nonzero central value, and Theorem B′(a) as in R2077. No assertion about independent twists of the arithmetic $g$ is needed.

At a rational pole $q>p+1$, use a single $p$-frame and additive character for all the marked quotients. Its relevant width divides $3p$ and $3p\mid v_qn$ by the pole formula and $f<p$. The true three-partition $U_3$-weight has a nonzero normalized first coefficient, and there is no physical restriction at $2$. Every translate of a normalized $p$-type vector may be projected before descent to the original componentwise divisor. Its integral is zero on the specified finite Mordell–Weil slot. The rational arithmetical $2,3,p$-level maps, the actual rank-zero Abel–Jacobi relation, the $q$-expansion comparison, and the adjoints are those of [the two correlated markings, §§1–2](../notes/2026-12-07-the-correlated-cuspidal-types-at-a-good-dyadic-twist-and-a-ramified-residual-prime.md) and [the two determinant components](../notes/2026-12-07-the-quartic-rotation-removes-the-varying-sign-conductor-from-the-dyadic-toric-test.md). In particular the physical $p$-frequency is compared on the same branch and at the same width for every type. All projector denominators are units at $q$ and integral tails have strictly higher valuation than the first term. Modulo that same pole this gives (2) for *all* of the indicated $\kappa$ on their actual $W_{g^{-1}\kappa}$, including its inverse form by duality. The single-weight statement proves that there is no such pole.

Finally choose $\kappa$ of order $N/2$ in either progression, with the specified restriction to $C[3]$. This order tends to infinity. Formula (5) gives $\beta_\kappa\ne\kappa,\kappa^{-1}$ since $g\ne1$ and $\kappa^2$ has order greater than three. On the integral curve the single cuspidal physical line now gives the near-linear exclusion at the very same conductor. More explicitly take $R=p^{\epsilon/4}$ and $aR^2<p^{1-\epsilon/3}$. The prime-to-$6p$ Hecke columns at the inert primes in $[R/2,3R/4]$ have $\gg R/\log R$ independent clean labels as in R2067. There is no dyadic geometric projection or oldform change of frequency. Each class value has finite-order phase of modulus one. The $p$-type is the fixed $W_{\beta_\kappa}$ for each pair, with at most $O(p)$ arithmetic Hecke systems. The short rational correspondence and the simultaneous Gram/physical-frequency norm argument of [R2077 §§2–4](R2077-the-visible-cuspidal-lines-of-the-full-original-three-primary-rotation.md) apply over $\mathbf Q(\zeta_{\operatorname{ord}\kappa})$, with the real joint field for the two inverse weights. That field contains the cubic and the full occurring $2$-part, and is disjoint from $\mathbf Q(\zeta_p)$. Its degree multiplies both the number of conjugate slots and the number of variables in the integer trace calculation. The cubic congruence $h\equiv1\pmod3$ retains a fixed half of the embeddings. The two reflection Frobenius Hecke factors of R2076 kill torsion with logarithmic cost $O(\log p)$ independent of the deck order. The integral hypothesis gives $\log^+|J|\gg p^2$ by the actual $K=M$ two-period bound, and the nonzero normalized integral in the selected simultaneous slot contradicts that height as in R2077. Integrality alone would not give (3) without this last step. Absorbing the absolute factor in $a\ll f\ll Q_{\rm pole}Q_+$ by a smaller choice of $\epsilon$ proves the claim.
