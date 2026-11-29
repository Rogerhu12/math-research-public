

# R295 续：原 S 的指定惰性极与 Cartier 读者

接 [原固定CM投影续卷](R295-original-fixed-cm-projection-and-oriented-hecke-readers.md) §§39–40，保同一原S、标号与通常全Sha目标。


## 41. 原惰性 q-log 的指定最高极与真实野字符提升

### 41.1 固定输入、同一分支与逐系数恒等式

接§§39–40，固定原高斯数据 $b,\Phi$、标号 CM 点 $A$、微分及全部 tame 算子；不更换原 $S$ 或物理有限字符。设 $p\equiv11\pmod {12}$，去掉这些固定数据的有限坏素。沿同一 fine tame 模曲线 $X$ 写

$$
\Delta_p=\frac{h_{p+1}^{-}-h_{p+1}^{+}}p,\qquad
\mathcal L_p=\frac{p^2-1}{p\sqrt b}
 \sum_{x\ {\rm p\text{-}unit}}\Phi(x)
 \log_p(x/\bar x)\,q^{Nx/b}.
$$

前式是整模形式，后式是§40的实际原 $q$-范数极限。固定 cusp 参数与宽度，$\theta=q\,d/dq$ 对实际指数 $Nx/b$ 相乘，不以整数指数替换物理指数。对 $p$ 单位 $z$，$z/\bar z$ 的剩余范数为一，所以 $(z/\bar z)^{p+1}\in1+p\mathcal O_{K_p}$，并且

$$
\frac{z^{p+1}-\bar z^{p+1}}p
 \equiv Nz\,\frac{p+1}p\log_p(z/\bar z)\pmod p.
$$

这里先用 $\exp(v)-1\equiv v\pmod {p^2}$，再用 $\bar z^{p+1}\equiv Nz\pmod p$。非单位项在 $\bar\Delta_p$ 中为零。保留行列式 $b$ 后逐项得到

$$
\bar\Delta_p=\kappa_p\,\theta\bar{\mathcal L}_p,\qquad
\kappa_p=\frac{(b/p)}{p-1}\in\mathbb F_p^\times .
\tag{41.1}
$$

因子来自 $b^{-(p-1)/2}(p+1)/(p^2-1)$，故不是可随意丢弃的常数。$(b/p)$ 对固定有理 $p$ 单位 $b$ 取 Legendre 值。

### 41.2 原 q-log 的有理延拓

令 $H$ 为 weight $p-1$ 的 Hasse 截面，固定 Tate 框下 $H(q)=1$。fine level 下其超奇异零点均简单。记 $D_k$ 为 Serre 导数，定义对有理截面同样有效的

$$
\Theta_k(f)=H D_kf-\frac{k}{p-1}fD_{p-1}H.
\tag{41.2}
$$

两项中的 quasimodular 部分抵消，故此为 weight $k+p+1$ 的真截面；其 $q$ 展开是 $\theta f$。定义

$$
F_p=\kappa_p^{-1}H^{-(p+1)}\Theta^{p-2}\bar\Delta_p.
\tag{41.3}
$$

分子 weight 为 $p^2$，所以 $F_p$ 是原 $X$ 上 weight one 的有理截面。原 $\mathcal L_p$ 只有 $p$ 单位指数，故 $\theta^{p-1}\bar{\mathcal L}_p=\bar{\mathcal L}_p$；(41.1)–(41.3)给

$$
q(F_p)=\bar{\mathcal L}_p,\qquad
\Theta_1F_p=\kappa_p^{-1}\bar\Delta_p .
\tag{41.4}
$$

第二式由同一分支的 $q$ 展开原则成立。这里证明的是同一原 $q$-log 的有理延拓，并未给出§40已排除的通用连续跨超奇异读者。在此前 DLR 普通变形确已识别的射线上，(41.3)也就是该实际普通函数降模后的有理延拓，不能把另一 Hecke 等型混入。

### 41.3 只有两种允许的极阶，原门就是指定点的最大极

设 $P$ 为几何超奇异点。由 (41.3)，$F_p$ 在 $P$ 的极阶至多 $p+1$。迭代 (41.2)时权为

$$
k_j=p+2+j(p+1)\equiv 2+j\pmod p,\qquad0\le j\le p-3.
$$

在 $H=0$ 处首项消失，而 $\prod_{j=0}^{p-3}(2+j)=-1$。于是精确地有

$$
(H^{p+1}F_p)(P)=
 -\kappa_p^{-1}\bigl(D_{p-1}H(P)\bigr)^{p-2}
 \bar\Delta_p(P).
\tag{41.5}
$$

$D_{p-1}H(P)\ne0$，因为 Kodaira–Spencer 将其识别为 Hasse 简单局部方程的微分，框变化只乘非零单位。

还须控制较小极。选 $\omega$ 的局部基 $e$，以 $h=H/e^{p-1}$ 为局参。若 $F_p/e$ 的极阶为 $t>0$，则 (41.2)的首极系数为同一 KS 单位乘 $(1-t)$；其余项较高。由于 $\Theta_1F_p$ 全纯，$t\equiv1\pmod p$。结合 $t\le p+1$，可能的极阶恰只剩

$$
t=1\quad\hbox{或}\quad t=p+1.
\tag{41.6}
$$

对原标号 $A$，因 $12\mid p+1$，§39的原整个截面识别与正支零给

$$
\Delta_p(A)=
 c_G\,34^{-(p+1)/2}\frac{(p+1)!}{p}\,s_{p+1}.
\tag{41.7}
$$

固定例外外前面系数是单位。因此

$$
F_p\text{ 在原 }A\text{ 有精确 }p+1\text{ 阶极}
\iff s_{p+1}\in\mathbb Z_p^\times .
\tag{41.8}
$$

右侧由原 R303(29)足以推出通常 full $\Sha(E_{17}/\mathbb Q)[p^\infty]$ 有限。必须保留原标号、原有限平均及原微分；在其他超奇异点出现最大极，或整个 $F_p$ 非零，都不支付 (41.8)。

### 41.4 同一原 q-log 的真实 wild weight-one 实现

令 $\delta^2=-3$。对远离 $p$ 的主理想 $\mathfrak a=(z)$，定义

$$
e_p(\mathfrak a)=
 \frac{(z/\bar z)^{p+1}-1}{p\delta}\pmod p
 \in\mathbb F_p .
\tag{41.9}
$$

$6\mid p+1$ 使其与生成元的根单位选择无关。共轭将分子的一阶项取负，除以 $\delta$ 后落在 $\mathbb F_p$；主单位的一阶乘法给加法，且有理单位取零。该字符由模 $p^2$ 数据决定；$z=1+p\delta$ 时值为 $2$，所以其导子恰为 $p^2\mathcal O_K$。因此

$$
\chi_p=\zeta_p^{\,e_p}
$$

是真实的 $p$ 阶反圆分 Hecke 字符。

对原 weight-one theta 表示的每个固定有限字符分量 $\mathcal A$，$\theta(\mathcal A\chi_p)$ 是真实尖点形式：wild pro-$p$ 上 $\chi_p$ 与其共轭 $\chi_p^{-1}$ 不同。$K_p/\mathbb Q_p$ 未分歧二次，故其有理 $p$ 导子指数为 $4$。两项均用同一个 $p$ 外理想支撑；于是

$$
\frac{\theta(\mathcal A\chi_p)-\theta(\mathcal A)^{[p]}}
 {\zeta_p-1}\pmod{\zeta_p-1}
 =
 \sum_{\mathfrak a}\mathcal A(\mathfrak a)e_p(\mathfrak a)q^{N\mathfrak a}.
\tag{41.10}
$$

这里 $(\zeta^j-1)/(\zeta-1)\equiv j$，没有更换 character 或使用任意 wild $L$ 值。又

$$
e_p(\mathfrak a)\equiv
 \frac{p+1}{p\delta}\log_p(z/\bar z)\pmod p.
$$

所以 primitive $q$-log
$(p^2-1)p^{-1}\sum\mathcal A(\mathfrak a)\log_p(z/\bar z)q^{N\mathfrak a}$
恰为 (41.10)的 $(p-1)\delta$ 倍。施以原固定有限字符分解、全部 tame 算子及 $b^{-1/2}$，正好恢复 (41.3)的同一个 $F_p$。

这给出了原指定最大极门的真实模 $p$ 算术实现；尚未证明它在无穷多个 $p$ 处非零，更未把一般 wild theta 的非零移作原 $J'_S(0)$ 非零。

原典：N. M. Katz, *p-adic properties of modular schemes and modular forms* (1973), Lecture Notes in Mathematics 350, pp. 69–190, §§1.6、2.0–2.1 及 Appendix 3，
<https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf>；原 full-Sha 充分门仍为 R303(29)。本节全部为手工推导，无新增数学执行。

## 42. 两次绝对 Cartier 将指定最大极压到固定空间

### 42.1 固定第三类微分，不更换原标号

固定§41的 fine tame 曲线 $X$、Hodge 线丛 $\omega$、cusp 除子 $C$、原标号 $A$ 和一个选定 cusp $C_0$。一次扩固定数域 $F$，使这些对象及所需参数、框都有定义；仅去掉固定模型坏素、分母及标号相撞的有限集合。

在固定数域上选择第三类微分 $\eta_A$，其唯一的极为 $A,C_0$，均简单，残数分别为 $1,-1$。此选择确实存在：残数列

$$
\Omega_X^1(A+C_0)\longrightarrow F\oplus F
 \longrightarrow H^1(X,\Omega_X^1)
$$

的末箭头经 Serre 对偶就是残数和，故 $(1,-1)$ 有原像。由 Kodaira–Spencer

$$
\omega^2\simeq\Omega_X^1(\log C)
$$

将其记为固定 weight-two 截面 $Z_A$。作为模形式，$Z_A$ 在全部 cusps 正则，唯在 $A$ 有简单极。有限例外外，这些性质和残数在约化后保持。

置

$$
V_p=F_p\,\bar Z_A.
\tag{42.1}
$$

它为 weight three，在 cusps 正则。在其他超奇异点极阶至多 $p+1$；在 $A$ 处，极阶为 $p+2$ 当且仅当 $F_p$ 有§41的原最大极。否则该处极阶至多二。

### 42.2 同一曲线上的半线性算子

在同一几何纤维 $X_k$，$k=\overline{\mathbb F}_p$，取 Kummer 盖 $I$ 的正规化

$$
a^{p-1}=H.
$$

非超奇异处它是 $\mu_{p-1}$-torsor，超奇异处因 $H$ 简单零而为完全驯分歧。记

$$
\beta=\operatorname{KS}(a^2),
$$

其中底曲线微分须真正拉回 $I$。对有理 weight-three 截面定义

$$
U(f)=\frac{a^3}{\beta}\,
 \mathcal C\!\left(\frac f{a^3}\beta\right),
\tag{42.2}
$$

$\mathcal C$ 是 $I$ 上绝对、逆 Frobenius 半线性的 Cartier 算子。变换 $a\mapsto\zeta a$ 使输入一形式取角 $\zeta^{-1}$；$\zeta\in\mathbb F_p^\times$，故 Cartier 保持此角，而 $a^3/\beta$ 的角 $\zeta$ 将其抵消。因此 (42.2)下降到原 $X_k$，且

$$
U^j(f)=\frac{a^3}{\beta}\,
 \mathcal C^j\!\left(\frac f{a^3}\beta\right).
\tag{42.3}
$$

这不是另选 Frobenius 标号的截面。在固定 Tate cusp 和同一框下，令参数为 $t$、宽为 $w$，取 $q=t^w$；固定根单位可并入既选参数。此处 $a$ 是 canonical Tate differential，$\beta=dq/q=w\,dt/t$，且 $w\in\mathbb F_p^\times$。于是

$$
[t^n]U^j(f)=\bigl([t^{p^j n}]f\bigr)^{1/p^j}.
\tag{42.4}
$$

(42.4)对系数施逆 Frobenius；若把等式整体升 $p^j$ 次幂，后续线性泛函的系数也必须升 $p^j$ 次幂。普通点无新增极，cusps 的对数微分条件由 Cartier 保持。

### 42.3 精确局部次数与指定极系数

在几何超奇异点 $P$ 取 $\omega$ 的基 $e$，置

$$
h=H/e^{p-1},\qquad u=a/e,\qquad h=u^{p-1}.
$$

$h$ 是底曲线局参。写 $\operatorname{KS}(e^2)=k(h)\,dh$，其中 $k(0)\ne0$。真正拉回后

$$
\beta=(p-1)k(u^{p-1})u^p\,du.
\tag{42.5}
$$

若 $f/e^3$ 在底曲线有 $t$ 阶极，则 $(f/a^3)\beta$ 的阶为

$$
p-3-(p-1)t.
\tag{42.6}
$$

对 (42.1)，除 $A$ 的可能例外外，此阶严格大于 $-p^2-1$。在 $A$ 恰等于 $-p^2-1$，当且仅当原 $F_p$ 极阶为 $p+1$。Cartier 平方逐项为

$$
b_{jp^2-1}u^{jp^2-1}\,du
 \longmapsto b_{jp^2-1}^{1/p^2}u^{j-1}\,du.
\tag{42.7}
$$

故只有前述指定例外产生二阶极。与此同时，$u^{-1}du$ 的 deck 角为零，与输入一形式的 $-1$ 角相斥，因而不存在一阶极项。

将 (42.7)乘回 $a^3/\beta$：二阶极变为上方 $1-p$ 阶，恰下降为底曲线的简单极。若 Cartier 后的一形式正则，乘回后上方阶至少 $3-p>-(p-1)$；由于其确已下降，底曲线必须正则。这也可从正确 deck 角的首个非负次数至少 $p-3$ 直接看出。

保留框的精确系数。令

$$
b_{\rm top}=\frac{(H^{p+1}F_p)(A)}{e^{p^2}},\quad
z_{-1}=[h^{-1}](Z_A/e^2),\quad c_0=(p-1)k(0).
$$

则

$$
[h^{-1}]\bigl(U^2(V_p)/e^3\bigr)
 =\frac{(c_0\,b_{\rm top}z_{-1})^{1/p^2}}{c_0}.
\tag{42.8}
$$

残数归一恰给 $k(0)z_{-1}=1$。因此

$$
U^2(V_p)\in H^0(X_k,\omega^3(\bar A)),
\qquad
\text{它在原 }A\text{ 有极}
 \iff s_{p+1}\in\mathbb Z_p^\times .
\tag{42.9}
$$

所有其他点包括 cusps 都正则。再作用一次 $U$ 会消去这枚简单极：此时 (42.6)最差为 $-2$，而 Cartier 唯一可能保留的负次数 $-1$ 又被 deck 角排除。

### 42.4 固定维、固定读数个数，仍须证明原极非零

令固定数域空间

$$
W=H^0(X,\omega^3(A)).
$$

因为 $\Omega_X^1=\omega^2(-C)$ 且 $\deg\omega>0$，Serre 对偶给

$$
H^1(X,\omega^3(A))
 =H^0(X,\omega^{-1}(-C-A))^\vee=0,
$$

并同样有 $H^1(X,\omega^3)=0$。这在所有好纤维成立，故基变换把 (42.9)放入同一个固定空间的约化；$W/H^0(X,\omega^3)$ 为一维。

一次固定 $A$ 的局参与框，取简单极系数为 $W$ 上 $F$-线性泛函。选整数 $B\ge\deg\omega^3(A)$。在原选定 cusp 处，系数 $[t^0],\ldots,[t^B]$ 分离 $W$：非零截面在单点的消失阶至多线丛次数。因此一次选定 $d_0,\ldots,d_B\in F$，把极部泛函表达为这些系数的固定线性组合；仅需再排除固定插值矩阵的分母。

由 (42.4)，原单位门等价于

$$
\sum_{n=0}^B\bar d_n\,
 \left(
 [t^{p^2n}]\bigl(\bar{\mathcal L}_p(t)\bar Z_A(t)\bigr)
 \right)^{1/p^2}
 \ne0.
\tag{42.10}
$$

若整体升 $p^2$ 次幂，系数须换成 $\bar d_n^{\,p^2}$。读数的**个数**固定，指数为真实 $p^2n$；每项仍含原有限物理平均、反圆分 log 和固定 $Z_A$ 的完整卷积。不能把它换成固定低阶系数，也不能由固定维性、整个 $\mathcal L_p\ne0$ 或其他点有极推得 (42.10)。

本节把指定非零门压到了一个固定的 weight-three 空间，并给出实际极部泛函；没有支付该泛函在无穷多个素数处非零。全部为手工几何推导，无新增数学执行。

## 43. The characteristic-zero full Hecke norm and the original toric residue on each supersingular disk

Use the fixed fine tame component, the marked equianharmonic point $(A,\omega_A)$, the toric theta forms $h_m^\pm$, their actual difference $D_r$ and the logarithmic q-expansion $L$ of the preceding inert notes. Write $h=p-1,\ d=p+1,\ n=p^r,\ k_r=hn,\ m_r=hdn$. We take $p\equiv11\bmod12$, deleting the fixed bad primes of the tame chart, all specified algebraic normalization coefficients and its number field. When using the DLR identification take $p\equiv23\bmod24$. Geometric points and congruences can be read after finite unramified extension to split the marked special points. Arithmetic specialization of roots is in a finite extension when necessary.

### 43.1. The genuine all-neighbour product

Let $H=E_{p-1}$, the normalized characteristic-zero level-one Eisenstein series. Its integral expansion is $1\bmod p$ by the Bernoulli denominator at $p$; its reduction is the Hasse invariant by the q-expansion principle. Its zeros mod $p$ at supersingular points on the fine curve are simple. Define the level-one form of weight $hd$
$$
 B_p(E,\omega)=p^{-h}\!\!\prod_{\substack{C\subset E[p]\\ |C|=p}}
   H(E/C,(\varphi_C^*)^{-1}\omega).
$$
This product is a Galois-invariant symmetric product on the cyclic isogeny correspondence, hence is algebraic on the generic fibre. Each factor is regular away from the cusp. On a Tate curve the multiplicative subgroup contributes $p^hH(q^p)$, and the other $p$ quotients, inducing the identity on the multiplicative differential, contribute $H(\zeta_p^a q^{1/p})$, $a\bmod p$. Thus
$$
 B_p(q)=H(q^p)\prod_{a\bmod p}H(\zeta_p^a q^{1/p}).
$$
The coefficients are integral and the powers are integral by periodicity; its constant is one. In weight $hd$ it reduces to $H^d$ on the curve. At $A$, $H(A,\omega_A)=0$ in characteristic zero: a CM automorphism has order six and $6\nmid h$, with $p\equiv11\bmod12$. Reduction simplicity gives the unique $H=0$ point in the marked residue disk by Hensel.

For Néron generators on $A$ and $A/C$, $v_p(\varphi_C^*\omega_C/\omega_A)=1/d$ from the $p-1$ nonzero kernel parameters each of valuation $1/(p^2-1)$. Andreatta–Iovita, Lemma 3.1, give $v_p(H(A/C,\omega_C))=1/d$, strictly less than one so independent of the integral lift of Hasse. The normalized H evaluation of each factor in the product therefore has valuation $p/d$. Consequently
$$
 b_p=B_p(A,\omega_A)/p\quad\hbox{is a unit}.
$$
At $A$, the geometric roots in its disk are exactly the curves admitting an isogeny to the equianharmonic characteristic-zero lift (with the induced marking on the appropriate component). Indeed the reduced codomain of every order-$p$ quotient of a supersingular curve is its Frobenius twist: the special-fibre subgroup of order $p$ is unique. This twist still has $j=0$ at $A$; the $H=0$ lift of every resulting marked $j=0$ point has the equianharmonic underlying curve. The converse follows from the product and the dual isogeny. Multiplicities and markings throughout the divisor calculation are on the fine curve.

Write $t=H/e^h$ at the marked disk, for an integral local Hodge frame $e$ with $e(A)=\omega_A$. Simplicity makes $t$ an integral relative parameter centered at $A$. Then
$$
 B_p/e^{hd}=t^d+p b(t),\qquad b(0)=b_p\in\mathcal O^\times .
$$
All $d$ geometric zeros are simple and have valuation $1/d$ in this parameter. In fact, for $\tau^d=p$, substitution $t=\tau y$ and division by $p$ gives reduction $y^d+\bar b_p$, with $d$ distinct nonzero roots. Hensel lifts them all; the Weierstrass degree is $d$. At every root $v_p((B_p/e^{hd})')=(d-1)/d$ from $d t^{d-1}+p b'(t)$. This separates the full $d$ physical neighbouring points after marking even when coarse $j$-values repeat.

### 43.2. The original all-depth limit on the original Néron differential

The meromorphic form $R_r=D_r/B_p^n$ has weight one and all its poles are supported on the same finite divisor for fixed $p$. It is cuspidal at all cusps, since $B_p$ is level one with constant one. Its q-expansions at the original cusp converge to $L$ in coefficient supremum norm: $B_p(q)\in1+p\mathcal O[[q]]$, so $B_p(q)^n\to1$. In the preceding factorial identity put $w_r=-k_r!/p^{n-1}$, $w_r\to w_p$, $u_r\to\beta_p$ with both limits units. Then
$$
 R_r(A,\omega_A)=-{c_G w_r u_r\over17p b_p^n}\,
                   {J_p(k_r)\over p^{r+1}}.
$$
Take $r$ through multiples of the residue degree of $b_p$, so $b_p^{p^r}\to[\bar b_p]$. Since $k_r/p^{r+1}=(p-1)/p$, the true value converges to
$$
 K_pJ_p'(0),\qquad
 K_p=-{c_G w_p\beta_p(p-1)\over17p^2[\bar b_p]} .
$$
The root locations are fixed in $r$, but the multiplicities of allowable poles grow with $n$. No continuity assertion for this evaluation on the ordinary space follows.

### 43.3. A fixed principal part with a provably nonzero cusp residue

Let $\omega$ denote the Hodge bundle. Kodaira–Spencer identifies a pair of weight-one forms with a differential with at most the log poles at the cusps. There exists a single algebraic meromorphic weight-one form $W$ whose only possible poles as a section are at $A$ (simple) and the chosen cusp $\infty$, such that for every weight-one $f$ regular at $A$
$$
 \operatorname{Res}_A(\mathrm{KS}(fW))=f(A,\omega_A).
$$
Specify the nonzero principal part at $A$ using its algebraic differential and the perfect local KS pairing. At a cusp of width $w$ with parameter $u=q^{1/w}$, use the Tate frame, so the differential factor is $w\,du/u$. The Serre-dual obstruction to lifting weight-one principal parts pairs with $S_1=H^0(\omega(-{\rm cusps}))$. Finitely many fixed positive coefficients $[u^{a_i}]$, for $a_i$ distinct, span this dual by the q-expansion principle. The list can be empty. Fix a sufficiently large split prime $q_0=Nz$ in the two-orbit ray of the preceding toric-difference note and its shell $a_0=wN\beta q_0/b$, avoiding $a_i$ and the finitely many primes supporting the norms of their input shells or the fixed tame data. This choice is independent of $p$. Specify the negative powers of $W$ at $\infty$ to be
$$
    u^{-a_0}+\sum_i c_i u^{-a_i}.
$$
The fixed algebraic coefficients $c_i$ can cancel the full obstruction of the prescribed poles since the small coefficient functionals span it. The principal-parts sequence then gives $W$ over one fixed number field. Spread it out after excluding finitely many primes. Its regular part at $\infty$ cannot affect a residue against the cuspidal forms $R_r$.

The limit of the actual cusp residue equals
$$
 C_{\infty,p}=w\bigl([u^{a_0}]L+\sum_i c_i[u^{a_i}]L\bigr)\ne0.
$$
Indeed the first coefficient is the nonzero tame orbit difference times $6(p^2-1)/(p\sqrt b)\log_p(z/\bar z)$, by the two-orbit calculation. Every other coefficient is a finite linear combination of logs of algebraic $p$-units $x/\bar x$ which have zero valuations above $q_0$. Discard finitely many $p$ to make all inputs units. The first log is rationally independent of the vector space of the latter logs: exponentiating an integral linear relation would give a local unit with zero log and hence a root of unity, contrary to the nonzero valuation at $z$. Choose a rational basis of the remaining logs. Brumer's theorem on algebraic linear independence of rationally independent $p$-adic logarithms, applied after raising all the inputs to powers in the exponential neighbourhood, proves the claim. Other cusps contribute zero. The algebraic part of this construction is fixed in $p$, and the common factor in the logs is exactly the one displayed in the toric note.

### 43.4. Exact local extraction and separately convergent disk sums

Globally the residue theorem gives
$$
 R_r(A,\omega_A)+\operatorname{Res}_{\infty}\mathrm{KS}(W R_r)
 +\sum_{Q\in{\rm div}_0(B_p)}\operatorname{Res}_{Q}\mathrm{KS}(W R_r)=0.
$$
For a root of multiplicity $e_Q$, an ordinary local parameter $x$ and a local frame, the last residue is the literal coefficient of $x^{e_Q n-1}$ of the framed $W D_r$ times the KS differential factor and the negative $n$-th power of the unit $(B_p/{\rm frame}^{hd})/x^{e_Q}$. There are no pole-order truncations independent of $r$ in this formula.

For each geometric supersingular point $P$, choose a frame $e$ of $\omega$ and the parameter $t=H/e^h$ centered at the unique zero of $H$ in its disk. Set $B_p/e^{hd}=t^d+p b_P(t)$; let $f_{P,r}(t)dt$ be $\mathrm{KS}(W D_r/e^{m_r})$. This is in $t^{-1}\mathcal O[[t]]dt$, with the possible negative power only on the disk of $A$. Write $S_{P,r}$ for the sum of all residues on this disk, including the possible pole at $A$. For $|p|^{1/d}<|t|<1$ expand the reciprocal by a convergent binomial series. All roots in the open disk have $|t|\le |p|^{1/d}$ by the integral equation. The Laurent residue on this outside annulus equals the sum of the residues inside: after removing the finite principal parts the form is analytic there and in the disk, and $(t-a)^{-j}dt$ contributes one for $j=1$ and zero for $j>1$. Therefore
$$
 S_{P,r}=\sum_{j\ge0}p^j\binom{-p^r}{j}
    [t^{d(p^r+j)-1}]\bigl(f_{P,r}(t)b_P(t)^j\bigr).
$$
The coefficients under extraction are integral. The series converges and the terms with $j\ge1$ are divisible by $p^{r+1}$, since $(1+pX)^{-p^r}\equiv1\bmod p^{r+1}$. In particular
$$
 S_{P,r}\equiv c_{P,r}:=[t^{dp^r-1}]f_{P,r}(t)\pmod {p^{r+1}} .
$$

These are actual Cauchy sequences on individual marked disks. For $r\ge s-1,\ s\ge1$, the toric q-expansions yield $D_r\equiv L\bmod p^s$: for a local unit the quadratic and higher terms in the exponential of $p^r\log(x^{p^2-1})$, after dividing by $p^{r+1}$, are divisible by $p^{r+1}$; the determinant power differs from one by a multiple of $p^{r+1}$; nonunits give multiples of $p^s$. As $H(q)\equiv1\bmod p$, the integral equal-weight q-expansion principle now gives on the whole component
$$
 D_r-H^{\,d(p^r-p^{s-1})}D_{s-1}\ \in
       p^s M_{hdp^r+1}.
$$
Dividing by the chosen frame and multiplying by $W$ gives
$f_{P,r}-t^{d(p^r-p^{s-1})}f_{P,s-1}\in p^s t^{-1}\mathcal O[[t]]$, and extraction gives $c_{P,r}\equiv c_{P,s-1}\bmod p^s$. Thus $S_P=\lim_r S_{P,r}$ exists without taking a subsequence. On the ordinary completed coordinate ring $D_r/H^{dp^r}$ has the same compatible reductions and q-expansion $L$. Its product with $W$ gives the same formal boundary Laurent residue $S_P$ by the extraction just proved. On the DLR ray this agrees with the outside-annulus residue of the actual overconvergent $L$: its restriction has the same q-expansion on the ordinary component, and the successive reductions in the completed Laurent ring determine the residue coefficient. This last identification does not assume convergence of $R_r$ on any fixed supersingular annulus.

In particular, along the residue-degree subsequence at the original disk,
$$
 S_A=K_p J_p'(0)+
       \lim_r\sum_{Q\in{\rm div}_0 B_p\ \cap{\rm disk}(A)}
                             \operatorname{Res}_{Q}\mathrm{KS}(W R_r).
$$
All other disks have separately known ordinary boundary residues, and $\sum_P S_P=-C_{\infty,p}\ne0$. Neither this nonzero total nor the simplicity of the $p+1$ original neighbouring points separates their limiting sum from $K_pJ'_p(0)$. Proving the required noncancellation for infinitely many primes remains open.

Primary references: Andreatta–Iovita, “Katz type p-adic L-functions for primes p non-split in the CM field”, Comment. Math. Helv. 99 (2024), Lemma 3.1, https://ems.press/content/serial-article-files/48931?nt=1 . A. Brumer, “On the units of algebraic number fields”, Mathematika 14 (1967), 121–124, https://doi.org/10.1112/S0025579300003703 . For the ordinary fixed-weight identification see the preceding DLR note and its primary sources.

## 44. The original neighbour residues under the full cyclic isogeny trace

Keep the notation of the full Hecke norm and individual disk residue note. Thus $h=p-1,\ d=p+1,\ n=p^r,\ k=m_r+1=(p^2-1)n+1$, $B=B_p$ has weight $hd$, and $R_r=D_r/B^n$. All geometric modular evaluations below use the pulled-back differential, without any choice of a square root of a degree. The tame CM data and the weight-one test $W$, with a normalized simple pole at $A$, are fixed. Take an unramified coefficient extension when choosing frames and marked supersingular lifts.

### 44.1. The exact returning and nonreturning factors

For an order-$p$ subgroup $C$ of a marked elliptic curve $P=(E,\omega)$, let $Q_C=(E/C,\omega_C)$ with $\omega_C=(\varphi_C^*)^{-1}\omega$ and induced tame marking. For an order-$p$ subgroup $D$ of $E/C$ use $Q_{CD}$ with the twice-transported differential. Put
$$
 U_C(P)=\prod_{D\ne\ker\widehat\varphi_C}H(Q_{CD}).
$$
These are the $p$ distinct nonbacktracking paths starting at the given edge. The backtracking path is $[p]$ on $E$, so its differential at the endpoint is $\omega/p$ and its level marking is multiplied by $p$. Since $H$ is level one its value there is $p^h H(P)$. The normalization of the full neighbour product therefore gives the exact identity
$$
                B(Q_C)=H(P) U_C(P).
$$
Both original Gaussian forms come from representations unramified at $p$ with $a_p=0$ there (inert quadratic CM induction), and the bad right translates commute with the operator at $p$. Hence $\sum_C D_r(Q_C)=0$: in the geometric full Hecke trace the scalar or the common normalization multiplying this zero does not matter. On fine components the induced markings are those of the isogeny, including their determinant change. Using $D_r=B^nR_r$ now gives the literal meromorphic trace identity
$$
               \sum_C U_C(P)^n R_r(Q_C)=0.
$$
For example this is the $B$-twisted weight-one full trace after the common factor $H(P)^n$ has been removed. On the ordinary Igusa locus the canonical quotient contributes $p^{k}$ in the original geometric trace when using canonical Tate frames; the other $p$ noncanonical quotients have unit differential transport. At the ordinary cusp their sum divided by $p$ reads $U_p L=0$ in the limit, directly also from the $p$-depleted support of the original $L$. This latter assertion concerns coefficient convergence, without extending it to the supersingular disk.

### 44.2. All neighbour residues as one literal trace of a germ

Let $A_*$ be the unique characteristic-zero $H=0$ lift with special marked point the inverse Frobenius of $\bar A$, on the appropriate determinant component. Its curve has $j=0$, since the unique root is the lift with CM by $\mathcal O_K$. All its order-$p$ quotients have special marked point $\bar A$. Their duals have equianharmonic codomain and so all have $B=0$. They are distinct marked generic-fibre points: if two such isogenies with kernels $C_i,C_j$ have isomorphic marked codomains via $\iota$, then $\widehat\varphi_j\iota\varphi_i\in\operatorname{End}(A_*)=\mathcal O_K$ has norm $p^2$. It is $p$ times a sixth root of unity since $p$ is inert. On the fixed full tame level it is $[p]$, forcing that unit to be one. In $\operatorname{Hom}\otimes\mathbf Q$ this gives $\iota\varphi_i=\varphi_j$ and $C_i=C_j$. These exhaust the $p+1$ roots of the norm on the original disk, all simple by its tangent polynomial. The distinction between $A_*$ and the original marking $A$ is essential.

Vary $P$ analytically very close to $A_*$, so the $d$ cyclic branches split and both degeneracy maps are étale there in characteristic zero. Under the isogeny, the precise KS identity for the transported frame is
$$
 \pi_2^*\operatorname{KS}(\omega_C^2)
      =p^{-1}\pi_1^*\operatorname{KS}(\omega^2).
$$
It holds over the generic modular correspondence, for instance by checking the Tate curve on the component: on the noncanonical quotients $q'\!=\zeta_p^a q^{1/p}$ with transported Tate frame, and on the canonical quotient $q'=q^p$ with transported differential equal to $1/p$ times the Tate frame. Both give the factor $1/p$. Homogeneity permits every other frame. The sum of the original $d$ residues is therefore exactly
$$
 \operatorname {Res}_{P=A_*}
 \left\{\frac{H(P)^{-n}}{p}\,
   \sum_{C\subset E[p]}
   \frac{W(Q_C)D_r(Q_C)}{U_C(P)^n}
                 \operatorname{KS}(\omega^2)\right\}.                  \tag{44.1}
$$
Every branch is evaluated at the corresponding transported differential. The only singular factor at the center displayed outside the sum is $H^{-n}$; the functions in the sum are regular near this center since $W$ has its interior pole at $A$, not at the distinct order-conductor-$p$ points. Also $U_C(A_*)\ne0$ by the valuations below. Thus (44.1) extracts an actual $(n-1)$-jet on a single central disk after taking the full trace. Its branchwise amplitudes are $W(Q_C)U_C(P)^{-n}$; the unweighted trace of $D_r$ is zero.

### 44.3. An exact ramified nontrivial character in the leading amplitude

Use $t=H/e^h$ on the original $A$-disk, with a good frame defined over the unramified coefficient field. Write $t_i=t(Q_{C_i}(A_*))$. In the preceding note $t_i/\tau$ reduces to the $d$ distinct nonzero solutions of $y^d+\bar b_p=0$, where $\tau^d=p$. Over the maximal unramified extension all $d$ points split over the tame cyclic extension generated by $\tau$, and inertia acts transitively. The frame $e_i$ evaluated using this integral $e$ is a Néron generator. Relative to it the transported differential is $e_i/\alpha_i$ with $v_p(\alpha_i)=1/d$. Because the simple-pole principal coefficient of $W$ at $A$ is a unit outside fixed bad primes, $v_p(W(Q_i,e_i))=-1/d$. Hence the weight-one value in the transported differential is a unit. All these objects are Galois equivariant. The isogeny kernel is determined by the marked target as proved above, so it and its quotient are defined over the same splitting extension.

Each of the $p$ factors of $U_i(A_*)$ is an order-conductor-$p^2$ CM value in the twice-transported frame. Its Hasse valuation in a Néron frame is $1/(pd)$; the two-step differential has valuation $(1+1/p)/d$ from the cyclic Lubin–Tate kernel. Consequently its value of $H$ in the transported frame has valuation $1/(pd)+h(1+1/p)/d=p/d$. In particular $v_p(U_i(A_*))=p^2/d$. Set $\mathcal A_i=W(Q_i)U_i(A_*)^{-n}$. Then $v_p(\mathcal A_i)=-p^2 n/d$. Writing $\xi(\sigma)=\overline{\sigma(\tau)/\tau}$, inertia acts on the first nonzero graded terms by
$$
 \overline{\sigma(\mathcal A_i)/\mathcal A_i}
           =\xi(\sigma)^{-p^2 n}=\xi(\sigma)^{-n}.
$$
The formula follows by dividing $\mathcal A_i$ by $\tau^{-p^2n}$: inertia acts trivially on residues of units. Since $p\equiv-1\bmod d$, this is one of the two faithful characters $\xi,\xi^{-1}$. In particular the amplitudes cannot be a common scalar on the branches even in their first nonzero graded term. The unweighted identity $\sum_C D_r(Q_C)=0$ does not by itself remove them from (44.1).

One may read the tame character by means of a primitive Lubin–Tate $p$-torsion parameter $z$ for $A_*$. It has valuation $1/(p^2-1)$. The graded character on $\tau$ is the same as on $z^{p-1}$, since their ratio is a unit and inertia fixes its residue. For the local CM unit $u$ acting by $[u]$ on this parameter, $\xi(u)=\bar u^{\,p-1}$, where the bar in this expression denotes reduction to the residue field. On the global sixth roots of unity $\xi^{-n}(u)=u^{2n}$, with order three on $\mu_6$. Reversing local reciprocity reverses all the characters and leaves this nontriviality in place. Thus promoting this leading angle to an algebraic global Hecke twist requires a compensating archimedean or tame character on the global units if the rest of the toric input is held fixed. The principal-part result concerns the actual local test $W$, without making that global transport.

### 44.4. Exact cost of an inverse even sphere

For $A_j=A_*/C_j$ with $C_j$ cyclic of order $p^j,\ j\ge2$, set $a_j=1/(p^{j-1}d)$. Its Hasse valuation is $a_j$. Of its $p+1$ order-$p$ neighbours, $p$ continue to $A_{j+1}$ with differential valuation $a_j/p$ for the last step. Each $H$ transported from such a neighbour has valuation $a_j/p+h a_j/p=a_j$. The unique up-edge to $A_{j-1}$ is dual to a final down-edge with valuation $a_j$, so has differential valuation $1-a_j$. Its transported $H$-value has valuation $p a_j+h(1-a_j)=h+a_j$. Deducting the $h$ in the norm gives
$$
 v_p(B(A_j,\omega_j^{\rm Ner}))=d a_j=p^{1-j}.
$$
In the frame transported all the way from $A_*$ add $hd\cdot p(1-p^{-j})/(p^2-1)$. The resulting valuation is exactly $p$ for every $j\ge2$, whereas $v_p(B(A_*,\omega_*))=1$.

In length two the sum of all paths of $D_r$ is zero by its Hecke equation. Removing the $p+1$ returning paths gives precisely
$$
 \sum_{C,D\ne {\rm dual}}D_r(Q_{CD})
      =-(p+1)p^k D_r(\langle p\rangle A_*,\omega_*).
$$
If one solves this for the weight-one normalized central value, the transported $R_r(Q_{CD})$ coefficients (including the $B^n$ ratio) have valuation
$$
        -k+(p-1)n=-(p^2-p)n-1.
$$
The tame central diamond marking must be retained; its $B$ has the same level-one value. The above is the precise denominator in each term before angular cancellation. In particular the depth-$r+1$ ordinary congruence by itself cannot absorb it. The formula does not estimate the cancellations in the full sphere. The original goal still requires noncancellation between (44.1) and the ordinary boundary residue on the specified disk for infinitely many distinct $p$.

## 45. Nonvanishing in the specified faithful angular component on a positive-density progression

Keep the marked physical point $(A,\omega_A)$, the norm roots $Q_C$ in its disk, and the inverse-Frobenius marked equianharmonic lift $A_*$ of the preceding notes. Use $h_{24}^-$, the actual, undepleted weight-25 theta form with the fixed tame toric test. R295's Gaussian comparison gives $h_{24}^-(A,\omega_A)=c_G\,34^{-12}24!\,s_{24}\ne0$: the hand certificate for $p=23$ in the inert digit note gives $s_{24}\equiv14\bmod23$ and hence establishes algebraic nonzero in characteristic zero. We will use the common reduction at the original $A$, independently of the value of this form at $A_*$.

Choose one fixed finite normal number field $F$ containing $K$, the fields of definition of the marked data, the weight-25 form, and the differentials and marked conjugate lifts of $A$. The finitely many $A_*$ are among these conjugates: at good unramified places arithmetic inverse Frobenius sends the good marked curve to the specified special point, and its characteristic-zero conjugate has $j=0$ and hence $H=0$; uniqueness of the simple lift identifies it. One can further enlarge the finite field to deal with any fixed tame normalization. Exclude its ramification and bad-model, numerator and denominator primes of the given fixed data including $h_{24}^-(A,\omega_A)$. For each good inert $p$ fix a place of $F$ and an extension to $\overline{\mathbf Q}$ with its $p$-adic realization. Put $d=p+1$; our roots of unity and tame inertia characters have algebraic values via this realization.

### 45.1. The raw Fourier coefficient with its first ramified term

Choose a Néron generator $\omega_*$ over $F$ for the fixed lift $A_*$, and parameterize its $d$ distinct cyclic $p$-isogenies by the lines $C$ of $A_*[p]$. Give $Q_C$ the induced marking and the differential $\omega_C=(\varphi_C^*)^{-1}\omega_*$. Write
$$
     V_C=h_{24}^-(Q_C,\omega_C).
$$
The full $d$ points $Q_C$ are exactly the roots in the original disk. In the regular frame $e$ with $e(A)=\omega_A$, their Néron values $h_{24}^-(Q_C,e(Q_C))$ have the common nonzero residue $h_{24}^-(A,\omega_A)$. Write $\varphi_C^*e(Q_C)=\alpha_C\omega_*$, so $v_p(\alpha_C)=1/d$. Weight homogeneity now yields $v_p(V_C)=25/d$ for every $C$. All these values and the isogenies defining them are global algebraic.

Let $L_p=F(\text{the lines of }A_*[p])$. All the $V_C$ belong to $L_p$ and are permuted equivariantly by its Galois group. Since $F$ contains $K$ and all endomorphisms of $A_*$ are defined there, the Galois action commutes with $\mathcal O_K/p=\mathbf F_{p^2}$ on a one-dimensional $\mathbf F_{p^2}$-space. Its action on lines embeds $\operatorname{Gal}(L_p/F)$ into the cyclic group $\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$ of order $d$. The local orbit at our chosen prime already has size $d$: every $Q_C$ has $v_p(t(Q_C))=1/d$, and the points split over the maximal unramified extension adjoined $\tau$ with $\tau^d=p$ by the tangent polynomial of the previous note. Equivalently inertia of the Lubin–Tate extension acts transitively on all lines. It follows that $L_p/F$ is cyclic of order $d$, with its whole Galois group inertia at this prime. Its subextensions of positive degree are all ramified there. All assertions about ramification use $F_v$ unramified over $\mathbf Q_p$.

In the local prime-to-$p$ tame splitting write
$\xi(\sigma)=[\,\overline{\sigma(\tau)/\tau}\,]$, the root-of-unity lift of the tangent character of the cyclic inertia group. It descends from absolute inertia to the group acting on the $d$ lines: over the maximal unramified extension the line field is exactly that generated by $\tau$. For any $x$ in this splitting with $v_p(x)=a/d$, inertia acts on its initial term by $\xi^a$, since inertia fixes the residue of $x/\tau^a$. Consequently for any base line $C_0$
$$
      \sum_{\sigma\in\operatorname{Gal}(L_p/F)}
                \xi(\sigma)^{-25} V_{\sigma C_0}\ \ne0 .
$$
Indeed division by $\tau^{25}$ reduces the sum to $d$ times the common nonzero initial coefficient of $V_{C_0}$. Changing $C_0$ multiplies the sum by a root of unity.

### 45.2. Global Galois transports the true coefficient to the requested angle

Let $M$ be a conductor such that $F\cap\mathbf Q^{\rm ab}\subset\mathbf Q(\mu_M)$. Take the fixed progression
$$
 p\equiv23\bmod144,\qquad
 p\equiv1\bmod\ell\quad
       (\ell=5\ \text{or } \ell\ge5,\ \ell\mid M).
$$
Its class is reduced by CRT and contains a positive Dirichlet density of primes. It is contained in the inert $p\equiv23\bmod24$ ray. Then $v_2(d)=3,\ v_3(d)=1,\ (25,d)=1,\ (M,d)\mid24$. Because $25\equiv1\bmod24$, the exponent $25^{-1}\bmod d$ fixes $\mu_{(M,d)}$, and therefore its cyclotomic automorphism is the identity on $F\cap\mathbf Q(\mu_d)$. Here one uses $\mathbf Q(\mu_M)\cap\mathbf Q(\mu_d)=\mathbf Q(\mu_{(M,d)})$. It extends to an automorphism of $F(\mu_d)/F$.

This last extension is unramified at the selected prime over $p$. Hence $F(\mu_d)\cap L_p=F$, by total ramification of the cyclic line field. Extend its automorphism to the compositum fixing every element of $L_p$. It fixes each $V_C$ including every physical normalization on the selected quotients; it need not fix the $p$-adic valuation. Applying it to the nonzero algebraic sum gives
$$
       \boxed{\quad
       \sum_{\sigma\in\operatorname{Gal}(L_p/F)}
                 \xi(\sigma)^{-1}
              h_{24}^-(Q_{\sigma C_0},(\varphi_{\sigma C_0}^*)^{-1}\omega_*)
                     \ne0 .
                    \quad}                                             \tag{45.1}
$$
This is the specific faithful character occurring in the initial amplitude of the even-$r$ original neighbour residue. No freedom to choose a different angular component at each prime remains. Formula (45.1) establishes an actual nonzero finite period on this progression, still at a fixed weight. The complete $(p^r-1)$-jet, the difference of the two weight branches, and the original $J_p'(0)$ are not implied by it.

The same proof with any fixed weight $m_0+1$, $24\mid m_0$, requires a fixed nonzero algebraic evaluation at $A$, a spherical vector at all but fixed primes, and all original marking and differential conventions above. Add the odd prime divisors of $m_0+1$ to the congruences $p\equiv1\bmod\ell$; none equals 3. Then $(m_0+1,d)=1,\ m_0+1\equiv1\bmod24$, and the same exponent transport gives its $\xi^{-1}$ coefficient. This last observation does not itself assert any further nonzero global evaluation.

## 46. The reversed CM torus and its two actual conductor-p central factors

Use the positive-density progression and the nonzero faithful Fourier sum in the preceding note. We use the ideal normalization of R295 §§38–39: $K=\mathbf Q(\sqrt{-3})$, $A_0$ is the weight-one finite-order Artin inducing character, $\chi=A_0^c/A_0$, $\psi_0$ and $\psi$ are the elliptic characters of $E_1,E_{17}$, and $\eta=\psi_0/\bar\psi_0$. The curve $A$ denotes the marked original equianharmonic evaluation point, and $A_*$ its inverse-Frobenius lift. Distinguish $A_0$ from this point. All weight indices below are positive multiples of 24, with $k=m+1$. They include the fixed $m=24$ and the true $m=(p^2-1)p^r$.

### 46.1. Algebraic character and orientation of the cyclic neighbours

Via the same fixed $p$-adic realization of roots of unity as for $\xi$, define the ideal character, on fractional ideals prime to $p$,
$$
       \Lambda_p((a))=(\bar a/a)\,[a/\bar a\bmod p].
$$
Here $[\,]$ is the Teichmüller lift of the residue of the indicated unit, of order dividing $d=p+1$. The two factors cancel exactly on $\mathcal O_K^\times=\mu_6$. Class number one therefore gives an algebraic Hecke character, of ideal type $(-1,1)$, trivial on rational ideles, with conductor $p$. In the idele convention that a good uniformizer gives its ideal value, its $p$-unit component is $[\bar u/u]$, and its unitary archimedean component is $z/\bar z$. Indeed imposing triviality on principal ideles gives precisely these two inverse corrections to the displayed ideal formula. It is unramified at every other finite place. For the original $\mu_m=\psi\psi_0^m/A_0$, use the adjusted character
$$
       \mu_{m,p}^*=\mu_m\,\Lambda_p\,\eta^{-m}.
$$
It has ideal type $(0,k)$. The auxiliary factor has trivial restriction to the rational center. At finite units away from $p$, $\eta^m$ is trivial since $6\mid m$ kills the finite unit character of the CM generator $\psi_0$. Thus the original compact tame toric projections remain exactly those for $\mu_{m,p}^*$. The same applies to the other theta branch in §38. At $p$ the new unit character is the single faithful $[\bar u/u]$, independently of $m$.

Here are the two markings and the sign in this equality with the physical angular reader. Give $A_*$ the CM action obtained by applying the selected inverse Frobenius $\sigma$ to the original endomorphisms of $A$, including the tame level basis. Then at every fixed tame matrix the action on the marked Tate-module coordinates is the same as before: $\sigma[a]\sigma^{-1}$ in the basis $\sigma\eta_{\rm level}$ has the same constant coordinates as $[a]$ in $\eta_{\rm level}$. Its multiplier on the characteristic-zero tangent is conjugated because $\sigma|_K=c$. These statements hold also for local integral torus units by continuity. All resulting $A_*$ belong to a fixed finite set; it is unnecessary to impose scalar Frobenius on the whole tame field.

To check the sign without identifying a column action on a period vector with the induced action on lines, use the following explicit convention. If the real torus matrix multiplies the complex period column $(\tau,1)^t$ by $b(t)$, then in the finite adelic argument $t g_C$ the line transforms by the inverse multiplier. Indeed the period lattice for that argument is the row lattice $\widehat{\mathbf Z}^2g_C^{-1}t^{-1}$ evaluated on the period column. The holomorphic unitary extreme vector transforms under the real torus by $(b(t)/|b(t)|)^{-k}$, by the usual determinant factor and $j(g,\tau)^{-k}$. This is the $k$-th power of the phase by which the torus acts on the above lines. Calibrate the parameter $t$ by the actual ideal character $\mu_m$ of §38: its unitary archimedean component is $(t/|t|)^{-k}$. The original period is nonzero at $m=24$, so these two angles cancel. This determines the original line action on the connected norm-one torus as $t$, and its conjugate at $A_*$ as $\bar t$, up to rational scalars which act trivially on lines. Equivalently one conjugates the parameter in the period-column matrix whose displayed eigenvalue is $t$; simultaneous contragredient conventions conjugate the whole formula, not just the $p$-weight. The conjugated archimedean extreme vector now cancels the $(0,k)$ character just constructed. At $p$, with this labeled torus acting on lines by the physical $[\bar t]$, the Lubin–Tate tangent of a line has character $(\bar t)^{p-1}=t/\bar t$ in $\mathbf F_{p^2}$. Thus $\xi^{-1}$ on this orbit is *exactly* the finite unit value $[\bar t/t]$ of $\mu_{m,p}^*$.

The full class-number-one toric integral can be performed over compact finite units and the archimedean circle modulo the center and global units. Its integrand is invariant under the global units by the just checked characters. At the tame primes the actual vector already has the inverse compact-unit character from the toric projection in §39; equivalently retain its entire fixed finite average. At other good primes the spherical vector is invariant under compact units. Start at $A_*$ and put the actual single neighbouring translate $g_{C_0}$ at $p$; units there then traverse the $d$ lines with equal measure. Quotienting by global units makes no variable correction because the entire integrand descends. Hence the period is a common nonzero scalar times
$$
       \frac1d\sum_{t\in\mathbf F_{p^2}^\times/\mathbf F_p^\times}
         [\bar t/t]\; h_m(Q_{t C_0},(\varphi_{t C_0}^*)^{-1}\omega_*),
                                                               \tag{46.1}
$$
where $tC_0$ uses the just specified torus action. The normalizing scalar is independent of the line. In fact, in the lattice model $A_*=\mathbf C/(\mathbf Z+\tau_*\mathbf Z)$ with $\omega_*=\Omega_* dz$, the $p$ superlattices have bases $1,(\tau_*+a)/p$, and the last has basis $1/p,\tau_*$. In the first $p$ charts the differential is still $\Omega_*dz$; in the last chart $p\tau_*$ it is $(\Omega_*/p)dz$. Accordingly the weight normalization $(\sqrt{\operatorname{Im}\tau}\,\Omega/(2\pi i))^k$ gives exactly $(\sqrt{\operatorname{Im}\tau_*}\,\Omega_*/(2\pi i\sqrt p))^k$ on *every* term. These positive upper triangular representatives introduce no line-dependent rotation; matrices yielding the same local lattice differ on the right by the spherical stabilizer. The residual Haar normalization and the original tame marking are common to all terms. Tame translations of $A_*$ are handled using its labeled embedded torus above, so the argument does not require the two markings $A,A_*$ to coincide.

### 46.2. The first actual GL1 constant and the signed fixed-weight reader

Apply (46.1) to $h_{24}^-$. The preceding faithful Fourier lemma proves that the actual toric period is nonzero. Waldspurger's period formula in Cai–Shu–Tian (2-1), pp.2542–2543, with the complex conjugate vector in the contragredient and the unitary character, implies its central Rankin $L$-value is nonzero. Here one needs only the implication from a nonzero genuine period of a cuspidal representation; $m=24>0$ makes the induction cuspidal. Using the general vector identity avoids any inference that an uncomputed test-vector constant is one.

The deunitarized central GL1 factors are obtained by multiplying $\mu_{m,p}^*$ by $A_0\psi_0^m$ and by $A_0^c\bar\psi_0^m$, and dividing by $N^m$ to put the center at 1. They are
$$
       \psi\Lambda_p,\qquad \psi\chi\,\eta^{-m}\Lambda_p
                                                   \qquad(-\text{ branch}).
$$
For the other induction $A_0^c\psi_0^m$ they are
$$
       \psi\chi\Lambda_p,\qquad \psi\,\eta^{-m}\Lambda_p
                                                   \qquad(+\text{ branch}).
$$
Thus, on the entire positive-density progression apart from finitely many exceptions,
$$
       L(\psi\Lambda_p,1)\ne0,\qquad
       L(\psi\chi\,\eta^{-24}\Lambda_p,1)\ne0.                \tag{46.2}
$$
These are the actual characters of the opposite-CM-type period with the physical faithful weight. Finite central Euler factors, if using an incomplete presentation, cannot vanish by purity at a good place; here one can work directly with the full Rankin base change.

At the same fixed weight the *signed* angular reader (46.1) with $h^-_{24}-h^+_{24}$ is also nonzero. Indeed $h^+_{24}(A)=0$, so in a Néron frame in the original disk its values at $Q_C$ have valuation at least $1/d$; its transported values have valuation at least $26/d$. The minus branch has valuation $25/d$. Thus the signed sum with $\xi^{-25}$ has the same nonzero initial term as the minus-only sum. The global automorphism of the previous note fixes every individual value of both forms and transports this assertion to $\xi^{-1}$. A nonzero *difference* alone would not give the two separate $L$-values; (46.2) uses the minus-only period.

### 46.3. A second test supplies the other fixed factor on the same progression

Put $\nu=\psi\chi$. This is the character of the rank-zero elliptic curve $E_{-136}$, with the exact nonzero central modular-symbol value recorded in §35. Use the auxiliary ordinary split prime 7 only to choose a single fixed positive weight. Katz interpolation for $\nu\eta^m$, on the correct split-CM weight direction and $24\mid m$, gives a continuous 7-adic branch nonzero at $m=0$ by $L(\nu,1)\ne0$. At 7 both modified Euler factors are nonzero by their complex sizes, and all tame omitted Euler factors are likewise nonzero. This is the same interpolation as §38 (or its conjugate with conjugate embedding); $\nu$ is unramified at 7 and its conductor is prime to 7. For example $m=24\cdot7^j\to0$ stays in the same Teich branch. Consequently some fixed $m_0=24\cdot7^j>0$ has $L(\nu\eta^{m_0},1)\ne0$. No explicit numerical choice of $j$ is needed.

Take the auxiliary cuspidal theta induction $\pi'=\operatorname{AI}(\psi_0^{m_0})$ and the toric ideal character $\mu'=\nu\psi_0^{m_0}$. Its two original central factors are $\nu\eta^{m_0}$ and $\nu$, both nonzero. At finite places the inducing character is unramified since $6\mid m_0$ kills the finite unit image. At nonsplit places its unramified restriction is Galois-invariant and extends to a character of $\mathbf Q_\ell^\times$ via the norm (on uniformizers take a square root if needed), so the induction there is principal series; at split places this is automatic. For a nonsplit torus in a principal series, restriction to the torus modulo its center is the regular induced model with its central character: the torus acts transitively on $\mathbf P^1(\mathbf Q_\ell)$ with stabilizer the center. Every compatible smooth torus character occurs. At split good places with unramified data the spherical toric functional is nonzero. All finite ramification of $\mu'$ is in the nonsplit original tame set. At infinity the required compact character is the holomorphic extreme weight on the split matrix algebra exactly as for the original point. Thus one can choose local test vectors in the split representation, spherical at every good finite place, with nonzero local toric factors. Applying (2-1) in the other direction gives a nonzero original toric period. At bad compact finite units take the $\mu'^{-1}$ projection of a finite translate of a newvector with nonzero local functional. These projected vectors and the corresponding holomorphic modular form $h'$ are defined over a fixed number field after adjoining their finitely many algebraic normalization constants. As in §38 the period, with its actual tame projection included, is exactly a nonzero scalar times $h'(A,\omega_A)$.

Enlarge $F$ once to include $h'$, its level and all these coefficients. Extend the fixed principal tame level at $A$ if necessary, applying the earlier arguments on that fine cover, and remove its bad primes. Apply the last paragraph of the faithful Fourier lemma both to this fixed $m_0$ and to the original 24. Use the conductor of the enlarged abelian part in the congruences and append $p\equiv1\bmod\ell$ for the prime divisors of $m_0+1$. These are all odd and different from 3. The resulting fixed, reduced progression still has positive density. Formula (46.1) for $h'$ with $\mu'_{p}=\mu'\Lambda_p\eta^{-m_0}$ is nonzero at each remaining $p$. Waldspurger and base change give
$$
        L(\nu\Lambda_p,1)\ne0,\qquad
        L(\nu\,\eta^{-m_0}\Lambda_p,1)\ne0.                  \tag{46.3}
$$
In particular (46.2)–(46.3) give nonzero for *both* fixed-in-$m$ factors in the two genuine branches for the same infinitely many distinct primes.

For every such fixed $p$, the two moving GL1 factors $L(\psi\eta^{-m}\Lambda_p,1)$, $L(\psi\chi\eta^{-m}\Lambda_p,1)$ are likewise nonzero for all but finitely many distinct $m=(p^2-1)p^r$. Use Katz interpolation now at the auxiliary 7 with the conjugate CM type: the $m=0$ weights have type $(0,1)$; after conjugation the weights for $m\ge0$ have type $(1+m,-m)$, the same classical chamber as §38. The prime $p$ is a fixed tame conductor for this invocation of the 7-adic measure. At $m=0$ (46.2)–(46.3) give nonzero; there is no exceptional zero at 7 since the normalized modified Euler factors of a pure character of total weight one are nonzero in characteristic zero. The restriction to $6\mid m$ is one analytic 7-adic disk because $\eta$ is unramified in its finite unit type to that power and the split local Teich order divides six. A nonzero bounded one-variable Iwasawa function has finitely many zeros on this sequence: in the parameter $m=6x$ the analytic exponential gives a restricted power series on the closed $x\in\mathbf Z_7$ disk, hence Strassmann applies. Distinct positive $m$ give distinct weights. The interpolation factors and primitive-versus-imprimitive corrections at the classical points are nonzero by purity, or one may simply use that a nonzero interpolated product implies the underlying $L$-value is nonzero. This conclusion is for the genuine Rankin factors. It does not identify the complete $p$-adic high-jet limit of the two-branch difference with any one of these central values.

Primary sources: Li Cai, Jie Shu and Ye Tian, “Explicit Gross–Zagier and Waldspurger formulae”, Algebra & Number Theory 8 (2014), pp.2542–2543, (2-1), https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf . The split 7-adic interpolation used above is the Katz formula in the normalization of F. Castella, Theorem 2.1.1, https://web.math.ucsb.edu/~castella/Kato-cm.pdf ; the weight and Euler-factor conventions at the elliptic characters are those of R295 §38.

## 47. The actual signed faithful Fourier period at almost every even weight depth

Use the conductor-$p$ neighbour note, its labeled opposite CM torus, and its positive-density progression. Write $h_m^\pm$ for the actual two normalized tame theta forms, $d=p+1$, $Q_C=A_*/C$ with transported algebraic $\omega_C$, and
$$
        Z_p(m)=\sum_{\sigma\in G_p}\xi(\sigma)^{-1}
              (h^-_m-h^+_m)(Q_{\sigma C_0},\omega_{\sigma C_0}),
       \qquad   G_p=\operatorname{Gal}(L_p/F).
$$
The fixed physical nonzero $Z_p(24)\ne0$ was proved using the $25/d$ initial coefficient of $h^-_{24}$ and the strictly higher coefficient valuation of $h^+_{24}$, and then transporting $\xi^{-25}$ to $\xi^{-1}$ by the global automorphism fixing every individual value. No fixed-weight arithmetic nonvanishing theorem for the *difference* of two square roots is invoked.

### 47.1. A split auxiliary prime with identical local operators

Use the independent ordinary prime $\ell=19$. It splits in $K$ since $19\equiv1\bmod3$, and $\chi_{-8}(19)=1$ since $19\equiv3\bmod8$. All original tame data have conductors supported at $2,3,17$. Hence $A_0$ and $A_0^c$ agree on the uniformizers of *both* places over 19, by $A_0^c/A_0=\chi_{-8}\circ N$. The two local representations of the primitive branches $\operatorname{AI}(A_0\psi_0^m)$ and $\operatorname{AI}(A_0^c\psi_0^m)$ at 19 have identical arithmetic Satake roots $\alpha_m,\beta_m$, and we select the ordinary unit root in each. The fixed finite tame translations commute with the 19-operators. A single auxiliary prime is used for every target $p$; in particular $19\ne p$ on the indicated progression.

At 19 the complete depletion of each original tame form is
$$
 h_m^{\pm,[19]}=(1-\alpha_m V_{19})(1-\beta_m V_{19})h_m^\pm,
       \qquad V_{19}f(q)=f(q^{19}).
$$
It arises from the ordinary stabilized Hida family by applying $1-V_{19}U_{19}$. Evaluate its corresponding toric period using the canonical ordinary marking at 19. That local torus is split. Diagonalize it in the integral basis whose first coordinate is the canonical prime $\mathfrak l$ at $A_*$; this may interchange the two labels under the reversed CM type and causes no issue if the same choice is used throughout. The geometric $V_{19}$ in the unitary automorphic model is $19^{-k/2}R(\operatorname{diag}(19^{-1},1))$, for $k=m+1$. Since the diagonal element belongs to the actual torus, variable substitution in the full toric integral multiplies its value by $19^{-k/2}\mu^*_{m,p}(\mathfrak l)/19^{k/2}$, using the ideal normalization for $\mu^*_{m,p}$. The same scalar applies to both branches, even if their periods vanish. Equivalently their common full depletion factor is
$$
  E_{p,m}^{(19)}
    =\prod_{\lambda\in\{A_0\psi_0^m,A_0^c\bar\psi_0^m\}}
          \bigl(1-\lambda(\mathfrak l)\mu^*_{m,p}(\mathfrak l)/19^k\bigr).
$$
The same formula upon switching the two ideal prime labels uses that same switch in the normalization of $V_{19}$. The two Satake roots of the plus branch give exactly the same unordered pair because $\chi(\mathfrak l)=1$. Each subtracted term has complex absolute value $19^{-1/2}$, as $\lambda$ has total weight $m$ and $\mu^*_{m,p}$ has total weight $k$. Thus $E_{p,m}^{(19)}\ne0$ for every classical $m$ in use. This argument keeps both Euler factors and is independent of any putative equality of the two *global* toric periods.

The actual period of each 19-depleted form is obtained by the same finite sum as in the preceding opposite-torus note, with the canonical 19-marking on its points. Indeed the split compact 19-units lie in the stabilizer of the canonical Igusa direction and of the indicated Iwahori vector at the required cyclic marking. The original multiplicative comparison factor between adelic and algebraic evaluations is identical for the depleted and the undepleted vector at this weight. More intrinsically, choose one Igusa trivialization on $A_*$ at the auxiliary prime. Every $\varphi_C$ has degree $p$ prime to 19, and transports the entire formal-group trivialization to $Q_C$. It transports the canonical differential by exactly the same rule $(\varphi_C^*)^{-1}$ as the algebraic differential. Consequently the comparison of Igusa and algebraic weight-$k$ evaluations is one common nonzero period power $\Omega_{19,*}^{k}$, independent of $C$ and of the branch. With $\Omega_{19,*}$ defined in the convention of R295 §38, the signed finite sum at the Igusa frames of the two depleted forms specializes to
$$
                \Omega_{19,*}^{\,m+1} E_{p,m}^{(19)} Z_p(m).
                                                               \tag{47.1}
$$
The nonzero $1/d$ and ordinary toric Haar and archimedean scalars cancel when comparing the depleted and undepleted finite sums. If one writes the Igusa period in the reciprocal convention (47.1) changes by the reciprocal in both branches.

### 47.2. The full selected weight sequence

Fix $p$ in the progression. The marked $Q_C$, the induced Igusa trivializations and the $d$ coefficients $\xi^{-1}$ are fixed throughout the following auxiliary 19-adic interpolation; embed their finite algebraic field at 19. The split ordinary CM Hida families at 19 for the two stated inducing characters, with their $q^1$-normalization, specialize to the stated ordinary stabilizations at weights $k=m+1$. Evaluation of an ordinary family of $p$-adic modular forms on one fixed ordinary Igusa point specializes compatibly. Use this at those $d$ points after $1-VU$ and the same finite tame operators defining the actual physical forms; this is the ordinary Katz/Igusa realization used in R295 §38, with 19 now auxiliary. The tame determinant half-powers from those fixed unitary translations are analytic on $m\equiv24\bmod36=2(19-1)$. Powers of each fixed 19-unit in that translation have a fixed Teich part on this branch, and their principal-unit powers vary by the usual exponential. All these operations are bounded on the corresponding weight disk. The finite signed $\xi^{-1}$-sum therefore gives one analytic function on $m=24+36x,\ x\in\mathbf Z_{19}$. In the weight parameter, the integral ordinary power series restrict to a restricted power series on this closed $x$-disk: the weight-space parameter $(1+19)^{36x}-1$ has norm at most $19^{-1}$. The finite extension of 19-adic coefficient fields for the chosen target $p$ is harmless.

It specializes at every positive classical weight on this branch to (47.1). At $m=24$ it is genuinely nonzero by $Z_p(24)\ne0$ and the common nonzero $E_{p,24}^{(19)}$. Hence Strassmann's theorem gives at most finitely many zeros on the closed $x$-disk. For $p\equiv23\bmod144$ we have $p^2-1\equiv24\bmod36$. If $r$ is even then $p^r\equiv1\bmod3$, whence
$$
                  m_r=(p^2-1)p^r\equiv24\bmod36.
$$
These are distinct positive integers. We conclude, for each fixed $p$ in the positive-density progression, that for all but finitely many even $r$
$$
   \boxed{\ \sum_{\sigma\in G_p}\xi(\sigma)^{-1}\,
         D_r(Q_{\sigma C_0},(\varphi_{\sigma C_0}^*)^{-1}\omega_*)\ne0\ .\ }
$$
Here $D_r=(h^-_{m_r}-h^+_{m_r})/p^{r+1}$ is the original divided form. Only algebraic nonzero is transferred when making this last division; no uniform $p$-adic lower valuation follows from the 19-adic argument. The finite exceptional depths may depend on $p$. This is the genuine signed angular reader on the specified $p+1$ neighbours, in the original growing weights, not the $(p^r-1)$-jet with the full variable amplitude $W/U_C^{p^r}$. The problem of passing its nonvanishing to the original $J_p'(0)$ remains.

Primary references: the split CM/Igusa specialization in the form used in R295 §38 is discussed in F. Castella, “On the $p$-adic variation of Heegner points”, (2.3) and Proposition 2.5, https://web.math.ucsb.edu/~castella/Heegner.pdf . The toric translation and the ideal normalization are in the preceding opposite-torus note and R295 §38.

## 48. A directed cyclic-isogeny residue identity with the original center and the nonzero signed angle

Use the fine modular curve with its full fixed tame level including full level two, the physical $A,\omega_A$, and the inverse-Frobenius CM lift $A_*,\omega_*$. Use the positive-density progression and the nonzero signed angular theorem of the §§45–47. Fix $p$ on this progression. Set $h=p-1,\ d=p+1,\ n=p^r,\ m=(p^2-1)n,\ a=(m-h)/2$, a nonnegative integer. Work on the compactified fine modular curve $Y$ parametrizing directed cyclic $p$-isogenies $Q\to R$ with the prescribed tame level on the source and its transported level on the target. Write $\pi_Q,\pi_R$ for the two degeneracy maps. Work on the component determined by the chosen source determinant, extending the coefficient number field to contain all the finitely many points used below. This field is fixed in $r$ but may depend on $p$. In characteristic zero both projections are étale in the interior. All denominators here are actual modular sections with their indicated frames.

### 48.1. The denominator with fixed interior pole orders

On the fixed full-two cover use $G(E,\omega)=x(T_1)-x(T_2)$ for two of its distinct labeled nonidentity 2-torsion points. The Weierstrass coordinates for a given differential are unique up to translations of $x$, which cancel in this difference. Scaling the differential gives weight two. Two distinct nonzero 2-torsion points have distinct $x$, so $G$ is nowhere zero in the smooth interior; it is meromorphic at the cusps by the Tate formula for torsion coordinates, or by its algebraic extension as a meromorphic section on the compact curve. On a good integral model of a smooth curve of residue characteristic prime to 2 and 3 its Néron value is a unit: the three roots of the smooth Weierstrass cubic remain distinct. Use $H=E_{p-1}$, of weight $h$. On the fixed tame fine curve every zero of characteristic-zero $H$ is simple. Indeed $H$ has unit cusp value, reduces to Hasse with a simple zero in each supersingular disk, and has a unique simple characteristic-zero zero in each such disk by the étale local parameter $H/e^h$. It has no other zeros by its integral model and properness.

Choose a single directed point $y_0=(A\to A/C_0')$ for an arbitrary fixed analytic line $C_0'$ (an algebraic choice after finite extension). Its target is not an $H$-zero: the Néron $H$-value at a conductor-$p$ neighbour of the equianharmonic lift has valuation $1/d$. Also write $Q_i=A_*/C_i$ for the distinct full set in the original disk. The directed reverse edges $y_i=(Q_i\to \langle p\rangle A_*)$ have these $Q_i$ with their transported tame marking as sources; the target marking has the indicated central diamond because the two-step composition is $[p]$. Every $y_i$ lies over a simple $H=0$ on the target. The target zero and all its incoming marked edges on this component are precisely the displayed ones: reversing the isogeny recovers one of the $d$ cyclic quotients of the fixed lift, and conversely. The $y_i$ do not coincide with $y_0$. The $y_i$-source differential for evaluation below is $\omega_i=(\varphi_i^*)^{-1}\omega_*$.

Take a meromorphic section $W_p$ of the source Hodge line $\pi_Q^*\omega$ on this directed curve, with one simple interior pole at $y_0$ and any further section poles supported at one fixed cusp. Impose
$$
 \operatorname{Res}_{y_0}\pi_Q^*\operatorname{KS}(W_pD)=D(A,\omega_A)
$$
for every source section $D$ of weight one regular at $A$, and interpret this by trivializing any extra weights with $\omega_A$ for the forms below. Prescribe $W_p(y_i,\omega_i)=\xi(\sigma_i)^{-1}$ relative to one reference line and the fixed $p$-adic embedding of roots of unity. At every other directed point whose target is an $H$-zero prescribe $W_p=0$. All these constraints are on finitely many pairwise distinct interior points. Over a finite splitting field they are ordinary algebraic principal-part and value constraints. At the one allowed cusp let the allowable pole order be sufficiently large to make the corresponding $H^1$ vanish by Serre duality. Evaluation onto all the specified jets is then surjective, proving existence of one $W_p$ independent of $r$. There is no requirement that this choice descend to $F$; if desired the desired values on the $y_i$ over $F(\mu_d)$ may be scaled by a single nonzero cyclic eigenvector $b$ with $\sigma(b)=\xi^{-1}(\sigma)b$. Fixing the single source edge already allows splitting the necessary finite data. This construction does not change the branch, toric labeling, or the given $D_r$.

### 48.2. Exact global identity

On an edge $Q\xrightarrow{\varphi}R$, transport the source frame to $\omega_R=(\varphi^*)^{-1}\omega_Q$. Use the meromorphic differential
$$
 \mathcal D_r=
 \frac{W_p(Q\to R,\omega_Q)D_r(Q,\omega_Q)}
      {H(R,\omega_R)G(R,\omega_R)^a}\,
                    \pi_Q^*\operatorname{KS}(\omega_Q^2).
$$
It is independent of $\omega_Q$, since $D_r$ has weight $m+1$ and $h+2a=m$. The only interior residues are the simple residue at $y_0$ and simple residues at the specified $y_i$. Indeed $G$ has no interior zeros or poles, every target $H$-zero is simple, and every other possible pole from such a zero is removed by the prescribed vanishing of $W_p$. This argument works independently of the number and field of definition of other supersingular points.

Write $R_0=A/C_0'$, $\omega_{R_0}=(\varphi_{C_0'}^*)^{-1}\omega_A$. The exact coefficient of the original Néron-frame value at $y_0$ is
$$
     c_{p,m}=\{H(R_0,\omega_{R_0})G(R_0,\omega_{R_0})^a\}^{-1}\ne0,
 \qquad v_p(c_{p,m})=-\frac{m+1}{d}.
$$
Here $v_p(H)=p/d$ and $v_p(G)=2/d$ in the transported frame at $R_0$. Keep $c_{p,m}$ itself, not just its valuation.

For the other residues, parametrize locally by $P$ near $A_*$ and its $p$-neighbour $Q_i(P)$ followed by the returning edge to $\langle p\rangle P$. There is exact transported differential $\omega_R=\omega_P/p$ on this final target. On the first edge $\operatorname{KS}(\omega_{Q_i}^2)=p^{-1}\operatorname{KS}(\omega_P^2)$ after pullback to the parameter curve. These two identities give
$$
  b_{p,m}=p^{-m-1}\,G(\langle p\rangle A_*,\omega_*)^{-a}
       \operatorname{Res}_{A_*}
                    \frac{\operatorname{KS}(\omega_P^2)}{H(P,\omega_P)}
       \ne0 ,
$$
where the local frame $\omega_P$ takes the stipulated value at $A_*$. The residue is nonzero since $H$ has a simple zero; it is a local-frame expression whose normalization is fixed throughout. The $d$ terms use the same $b_{p,m}$. All section poles on $Y$ and all zeros or poles of $G$ not accounted for in the interior lie at a fixed finite set of cusps. The residue theorem now reads exactly
$$
 c_{p,m}D_r(A,\omega_A)
  + b_{p,m}\sum_{\sigma\in G_p}\xi(\sigma)^{-1}
                D_r(Q_{\sigma C_0},\omega_{\sigma C_0})
  + \sum_{z\ {\rm cusp}}\operatorname{Res}_{z}\mathcal D_r=0 . \tag{48.1}
$$
For all but finitely many even $r$ the entire middle term is nonzero by the auxiliary-19 signed angular result. All constants in (1) are stated using the physical isogenies.

Each last residue in (1) is a classical cusp Fourier coefficient. Namely choose a cusp parameter $u$, source and target Tate frames $e_Q,e_R$ and let $\varphi^*e_R=\alpha_z e_Q$. Then at that cusp the contribution is the constant coefficient of
$$
    w_Q\,W_p(u)D_r(Q(u))\,
               \alpha_z^{-m} H(R(u),e_R)^{-1}
                            G(R(u),e_R)^{-a}.
$$
Here $\pi_Q^*\operatorname{KS}(e_Q^2)=w_Q\,du/u$; keep the source ramification index in $w_Q$ and the actual source and target Tate parameters (root-of-unity factors included). The canonical and the $p$ other isogeny charts have their usual Tate transports; the formula does not erase a power of $p$ in the canonical chart. The possible cusp pole orders can grow linearly with $m$, even though all interior pole orders are one.

Finally, $R_r(A)=D_r(A)/B_p(A)^n$ has the known nonzero-scalar limit $K_pJ'_p(0)$ on the residue-degree subsequence. Divide (1) by $c_{p,m}B_p(A)^n$ on that subsequence. This gives a characteristic-zero expression for the original high-jet limit whose only possible cancellation is now between the specified nonzero genuine angular sum and the explicit cusp Fourier sum. The identity alone gives no bound preventing such cancellation, and makes no new assertion of nonzero for $J_p'(0)$.

## 49. The literal minus-one specialization of the original Rubin coefficient and its four Robert coefficients

Let $p\ge11,\ p\equiv5\bmod6,\ p\ne17$, subject below to the positive-density progression when a prior nonvanishing is quoted. Fix $K=\mathbf Q(\sqrt{-3})$ and its given $p$-adic embedding, $q_0=p^2,\ d=p+1,\ \mathcal O=\mathbf Z_{p^2}$. We reserve $q_{\rm ac}$ for the anticyclotomic generator of R303 (12), $v_p(q_{\rm ac}-1)=1$. Write $\psi_j$ for the actual CM ideal character of $E_j,\ j=1,17$, and $\psi_j((b))=\varepsilon_j(b)b$ for generators prime to the appropriate conductor. We use one generator $F=34\sqrt{-3}$ of the common tame modulus, extending $\varepsilon_1$ to that modulus when necessary. Write $[x]$ for the Teichmüller lift of a nonzero residue in $\mathbf F_{p^2}$. The character $\Lambda_p((b))=(\bar b/b)[b/\bar b]$ is the one in the §46.

### 49.1. The original one-variable Iwasawa specialization

For each $j$ set
$$
 \Theta_j=[\,\psi_j/\bar\psi_j\bmod p\,],\qquad
 \eta_{\rm pr}=(\psi_j/\bar\psi_j)/\Theta_j .
$$
These are equalities of $p$-adic characters. The first is a finite character of the tame ray $pF$, since its value at $(b)$ is $\varepsilon_j(b)^2[b/\bar b]$. The second is independent of $j$ (the two elliptic characters differ by a sixth-order character), and $\eta_{\rm pr}^{-1}=\Lambda_p$ on all prime-to-$pF$ ideals, hence for their $p$-adic realizations. In particular
$$
 \bar\psi_j\,\Theta_j=\psi_j\Lambda_p,\qquad
 \psi_j\,\Theta_j^{-1}=\bar\psi_j\Lambda_p^{-1}.
$$
The special point on the original pro-$p$ anticyclotomic branch is $T_*=q_{\rm ac}^{-1}-1$. In R303's convention a specialization at $\chi$ tensors $T_j^{-1}(1)$, of character $\bar\psi_j$, with $\chi^{-1}$. Thus its specialized character here is precisely $\bar\psi_j\Lambda_p^{-1}$.

Since R303 (25) gives $v_p\mathcal A_p(q_{\rm ac}^{dk}-1)=2v_pJ_p(k)$ for every positive integer $k$, continuity gives
$$
 v_p\mathcal A_p(T_*)=2v_pJ_p(-1/d).
$$
Indeed approximate $-1/d$ by positive $k\in\mathbf Z$ in $\mathbf Z_p$; each nonzero limit makes the valuation eventually constant, and a zero limit has valuations tending to infinity. If $J_p'(0)=0$, R303 (6) gives $T^4\mid\mathcal A_p(T)$ in the integral Iwasawa algebra, hence $v_p\mathcal A_p(T_*)\ge4$. Thus $v_p\mathcal A_p(T_*)<4$ implies the usual full Sha conclusion at $p$.

### 49.2. One finite character on Kato's original weight-two elliptic motive

Use Kato, Astérisque 295 (2004), §15.8 and Proposition 15.9, in particular (15.9.1–2) on pp.258–260, with $r=1$, the original $\psi_j$ and the finite Hecke character $\Theta_j$ on $K'=K(pF)$. In this convention the Betti/étale line $V(\psi_j)$ has arithmetic character $\psi_j^{-1}$ before the Tate twist; Kato §15.8 states the action on prime-to-$pF$ Frobenius explicitly. The class to which $\exp^*$ is applied is obtained from the original smoothed ray-class elliptic units by tensoring with the indicated Betti basis and applying $e_{\Theta_j^{-1}}=|G|^{-1}\sum_{\sigma\in G}\Theta_j(\sigma)\sigma$, $G=\operatorname{Gal}(K'/K)$, followed by finite-character descent. In particular the descended coefficient is $\bar\psi_j\Theta_j$: a $\Theta_j^{-1}$-eigenvector is invariant after tensoring with $\Theta_j$. The finite level has degree prime to $p$, since $|G|$ divides $|(\mathcal O_K/F)^\times|(p^2-1)$, with fixed tame prime divisors 2 and 3. This allows the normalized antisymmetrizing idempotent and descent integrally. Working at a common larger tame level for the reference only adds the Euler factor at 17. The same corestriction, specialization and tensor identities for the original full ray units are those of R303 §4.1. One may use the fixed smoothing ideal $(5)$: it is good and inert, $\psi_j((5))=-5,\ \Theta_j((5))=1$, so Kato's finite smoothing scalar is $25+5=30$, a unit at the primes considered. One need only divide after taking the indicated branch, exactly as in R303.

There is a semilinear identification with the specialization in §49.1. Apply *coefficient* Frobenius $b\mapsto b^\sigma$ of $\mathcal O/\mathbf Z_p$ to the just described finite-character construction. This map is the identity on the input $\mathbf Z_p(1)$ Kummer cocycle of the ray units and on its Galois arguments. It sends scalar character values $\bar\psi_j\mapsto\psi_j,\ \Theta_j\mapsto\Theta_j^{-1}$. Consequently the resulting line has character $\psi_j\Theta_j^{-1}=\bar\psi_j\Lambda_p^{-1}$, not its inverse. On the full ray tower both constructions are the original identical Kummer class tensored with this character relative to the initial $\mathbf Z_p(1)$ twist. The two tensor lines with that character are identified by sending their chosen basis to the chosen basis; the Betti/Tate generators are primitive and coefficient Frobenius preserves primitivity. Functoriality of coefficient change, corestriction and restriction then gives the same localized class, up to the harmless generator units. In particular this operation neither applies complex conjugation to the points of the ray field nor replaces the variable $g$ by $g^{-1}$. Bloch–Kato maps commute with this coefficient change. The integral map $F_\theta$ of R303 (9) identifies the two local character lines for $j=17,1$, also after the coefficient Frobenius, since $\theta$ and its conjugate are both units.

For more detail on the scalar read by $\exp^*$, Kato's Proposition 15.9 gives an actual algebraic element $z_j\in S(\psi_j)\otimes_K K'$ after the local exponential. Its period read is
$$
   \sum_{\sigma\in G}\Theta_j(\sigma)
               \operatorname{per}_{\psi_j}(\sigma z_j)
      = L_{pF}(\bar\psi_j\Theta_j,1)\,\gamma_j .
$$
Use the original Néron differential and the same primitive CM Betti generator as in R303, for which $\operatorname{per}_{\psi_j}(\omega_j)$ evaluates to $\varpi_j$ on that generator. The degree-one maps are precisely the ordinary integration map in Kato §15.8; changing from the canonical CM-pair to the indicated curve at the common tame modulus changes the relative integral generator by a $p$-unit, as in R303 §4.2. In a common completion of $K'$ evaluate this finite sum on these bases. Dividing by $|G|$ is a unit. If one descends from that completion and trivializes the rank-one de Rham line of the finite-character twist, the two local finite characters $\Theta_1,\Theta_{17}$ are identical: $F_\theta$ is defined over $K_p$ and gives equality of the two local elliptic characters. The same finite extension, the same scalar resolvent and the same vector may be used on both lines, so no valuation of a Gauss sum remains in their ratio. Equivalently compare the undescended displayed finite sums in the common completion itself. Restriction of a descended class is identified after multiplying by the same unit group order and the same finite character generator; hence this comparison computes the same ratio. Coefficient Frobenius is isometric and does not change its valuation. The differential factor $\theta^{\pm1}$ in the ratio is a unit. There is no factorial or extra Tate period at $r=1$. The $p$ factor is already absent on both sides since $\Lambda_p$ has conductor $p$. The reference's deletion at the good inert 17 costs $1+1/17=18/17$, since $\psi_1((17))=-17,\Theta_1((17))=1$; this too is a unit here.

Thus if the reference read is nonzero the actual unit-coefficient identity of R303 (16), specialized at $T_*$ and with the same exponential on both sides, gives
$$
 \boxed{\quad
   v_p\mathcal A_p(T_*)=
     v_p\!\left(
       {L(\psi_{17}\Lambda_p,1)/\varpi_{17}
          \over L(\psi_1\Lambda_p,1)/\varpi_1}
     \right) .\quad}                                                    \tag{49.A}
$$
The period quotients are algebraic inside the chosen realization, by precisely the displayed finite-character formula. On the progression in the §46 the numerator is nonzero. This alone forces the local reference exponential and $\mathcal A_p(T_*)$ both to be nonzero by the same class equality. The elementary calculation below also supplies direct nonzero for the reference, with its exact local valuation.

### 49.3. Fixed Robert functions and first-layer additive points

There is an independent explicit formula for the right side of (49.A). It also fixes the conductor scaling. On $E_j=\mathbf C/(\varpi_j\mathcal O_K)$ take the meromorphic logarithmic derivative
$$
   g_{5,j}(z)=25\,\zeta_j(z)-5\,\zeta_j(5z)
             =25E^*_{1,j}(z)-5E^*_{1,j}(5z).
$$
The quasi-periods cancel. It is $d\log(\sigma_j(z)^{25}/\sigma_j(5z))/\omega_j$; multiplication by an arbitrary normalization constant has no effect. The indicated function inside the logarithmic derivative is elliptic (including its signs), with divisor supported on $E_j[5]$, and integral good logarithmic differential away from the fixed primes. Its physical rescaling under $F_\theta$ is a $p$-unit and can equivalently be retained on each curve separately.

Write $\alpha_j=\varpi_j/(pF)\bmod\varpi_j\mathcal O_K=P_j+T_j$, where $P_j$ is the primitive $p$-part and $T_j$ the primitive $F$-part. These are actual CRT summands, so the $F$-label changes only through $p^{-1}\bmod F$. The scalar $T_j$ here denotes a point only within this finite-sum calculation. Define the analytic function on the formal disk at the identity
$$
     f_j(Z)=\sum_{a\in(\mathcal O_K/F)^\times}
               \varepsilon_j(a)\,g_{5,j}(Z+[a]T_j).
$$
There are only finitely many possible such tame functions as $p$ varies. The translates are regular integrally there outside fixed primes: primitive prime-to-$p$ $F$-torsion is disjoint in reduction from the 5-torsion divisor. All coefficients below are integral over the unramified field of tame definition.

Indeed $\bar\psi_j((b))\Theta_j((b))/N b
       =\varepsilon_j(b)[b/\bar b]/b$. Decompose the Hecke–Eisenstein series at its center into the nonzero invertible classes modulo $pF$, by Hecke regularization at the value of convergence continuation. The partial sums are the completed $E_1^*$ for this lattice. The complex scaling $\mathcal O_K\to\varpi_j\mathcal O_K$ makes the common factor $(6pF)^{-1}$ in $L_{pF}/\varpi_j$. Smoothing by $25E_1^*(z)-5E_1^*(5z)$ multiplies the full character sum by $30$: multiplication by 5 permutes the labels and its character weight is $\varepsilon_j(5)[5/\bar5]=-1$. These are also exactly the CM-pair calculation in Kato (15.9.1) with $\mathfrak a=(5)$. It follows that
$$
  180pF\,{L_{pF}(\psi_j\Lambda_p,1)\over\varpi_j}
     = \sum_{u\in\mathbf F_{p^2}^{\times}}[u]^{\,1-p} f_j([u]P_j).
                                                                    \tag{49.B}
$$
In $[u]P_j$ the notation is scalar multiplication on $p$-torsion via $\mathcal O_K/p$, independent of the chosen integral lift. The exponent $1-p$ comes from the *residue* character $b/\bar b$, and the tame weight in $f_j$ is $\varepsilon_j$, not $\bar\varepsilon_j$. The factor six divides out the common global units. In particular (B) uses the full first $p$-division fibre and the full original tame ray.

### 49.4. Exact series and reference valuation

Use an integral strictly identified Lubin–Tate coordinate $s$ on the equianharmonic height-two formal group with
$$
     [-p]s=-ps+s^{q_0},\qquad [v]s=v s\quad(v\in\mu_{q_0-1}).
$$
An isomorphism to this Lubin–Tate group exists for the $\mathcal O$-module of the good CM curve: $[-p]$ reduces to the $q_0$-power Frobenius on $E_j$, since the inert good elliptic curve has trace zero, and an integral starting parameter over $\mathbf Z_p$ has the same reduction. Lubin–Tate's strict isomorphism for two series for the same uniformizer gives the specified coordinate, using $F_\theta$ for compatible coordinates if desired. The Teich linear maps commute with $-ps+s^{q_0}$ and are the unique lifts with the indicated tangent multiplier. Write $\omega_j=\ell'_j(s)ds$ with leading coefficient one (or a fixed unit if changed); $\ell'_j\equiv1\bmod p$. Indeed differentiation of the formal logarithm identity yields $\ell'_j(s)=(1-p s^{q_0-1})\ell'_j(-ps+s^{q_0})$, and reduction forces a power series with constant term one to equal its substitution at $s^{q_0}$, hence to be constant.

Write $f_j(s)=\sum_{\ell\ge0}a_{j,\ell}s^\ell$, and $s_j=s(P_j)$, so $s_j^{q_0-1}=p$. Orthogonality over the full Teich group in (49.B) gives exactly
$$
 180pF\,{L_{pF}(\psi_j\Lambda_p,1)\over\varpi_j}
   =(q_0-1)s_j^{p-1}\,{\mathcal R}_{j,p},\qquad
 {\mathcal R}_{j,p}=\sum_{v\ge0}p^v
                     a_{j,p-1+v(q_0-1)} .                         \tag{49.C}
$$
All series converge absolutely $p$-adically; this equality does not require a truncated formal logarithm at its convergence boundary. Both $s_j^{p-1}$ have valuation $1/d$, and the identical conductor factor $p$ on the left must be kept before taking the ratio.

There is an actual unit in the reference $\mathcal R_{1,p}$ outside fixed primes. Modulo $p$ its first coefficient is read by the Cartier operator on the meromorphic differential $f_1\omega_1$ at zero, because $\ell'_1\equiv1$. Cartier fixes logarithmic differentials of rational functions and is inverse-Frobenius-semilinear in scalars; the unit norm characters satisfy $\varepsilon_1^{1/p}=\bar\varepsilon_1$. Hence $a_{1,p-1}$ is, up to the fixed frame unit, the $p$-th power of the residue-field value of
$\sum_{a}\bar\varepsilon_1(a)g_{5,1}([a]T_1)$ at zero. The same unsupplemented Hecke–Eisenstein sum at modulus $F$, this time with the standard weight $\varepsilon_1^{-1}$, expresses that number as $180F L_F(\bar\psi_1,1)/\varpi_1$ times a sixth root of unity from reindexing $T_1=p^{-1}\varpi_1/F$. In fact $L(\bar\psi_1,1)=L(\psi_1,1)$ by conjugating ideals. R302 gives $L(\psi_1,1)/\varpi_1=(1-\omega)/6$; the only added deletion is $18/17$. All displayed factors are units for our primes. Identically the first-coefficient test for $j=17$ reduces to the ordinary $L(\psi_{17},1)=0$ with its conjugated tame coefficients. It follows, for the chosen normalization, that
$$
 v_p(\mathcal R_{1,p})=0,\quad
 v_p\bigl(L_{pF}(\psi_1\Lambda_p,1)/\varpi_1\bigr)=1/d-1,\quad
 v_p(\mathcal A_p(T_*))=v_p(\mathcal R_{17,p}).
$$
The first equality is stronger than just reference nonzero. All the finite-character and CM periods common to the ratio have been accounted for.

Combining these formulas gives the finite, original sufficient certificate
$$
 \boxed{\quad
 \sum_{v=0}^{3}p^v a_{17,p-1+v(p^2-1)}
             \not\equiv0\pmod {p^4}
 \quad\Longrightarrow\quad
 J'_p(0)\ne0\quad\Longrightarrow\quad
 \Sha(E_{17}/\mathbf Q)[p^\infty]\ \text{is finite}.
 \quad}
$$
The untouched tail is in $p^4$. R303 additionally implies that the valuation of the full $\mathcal R_{17,p}$ is even when finite and at least two from the known central vanishing and its integral Iwasawa order. Thus a successful certificate has valuation exactly two. In fact R301 (24), evaluated at the unit $-1/d$, identifies this test with the original first-coefficient unit condition $s_{p+1}\in\mathbf Z_p^\times$. The different feature is its expression by four coefficients of finitely many fixed rational logarithmic derivatives on the physical CM curve. On the progression with §46’s opposite-torus nonvanishing, the full $\mathcal R_{17,p}$ is nonzero. That statement provides no uniform upper bound of three on its valuation. Establishing such a bound at infinitely many distinct $p$, or reaching $J'_p(0)\ne0$ by the other original readers, is still required.

Primary source: K. Kato, “$p$-adic Hodge theory and values of zeta functions of modular forms”, Astérisque 295 (2004), §15.8 and Proposition 15.9, in particular (15.9.1)–(15.9.2), pp.257–260, https://archive.numdam.org/item/AST_2004__295__117_0.pdf . The original integral local isomorphism, primitive coefficient and positive-weight valuation identity are R303 (9), (16), (25).
