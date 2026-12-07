# 原全实二分三次域上同一新形式的两种中央值和整环面周期

沿用 R2111 的原点。设 $p>37$ 异常、$J>1728$ 非整数、$H=\mathbb Q(E[2])$ 全实且群为 $S_3$，$k=\mathbb Q(\sqrt d)$ 是其二次子域，$d>1$ 正平方自由。令 $\delta=\chi_k$，$\theta$ 为 $H/k$ 的任一忠实三次角色，$W=\operatorname{Ind}_k^{\mathbb Q}\theta$。固定同一个真原极点 $q$ 和完整标架。取 R2111 的偶主系列角 $\alpha$，$\operatorname{ord}\alpha>4$，满足原首系数 $S_\alpha(a)\not\equiv0$ 于上述 $q$ 位。取任一权二、平中心、精确层 $p^2$、$p$ 主系列型 $\{\alpha,\alpha^{-1}\}$ 的新形式 $g$。另可取层 $2p^2$、相同 $p$ 型及 $g_2=\mathrm{St}$ 的新形式：后一原点与秩的输入见同目录《the-two-new-neighbor-packet-and-the-integral-real-quadratic-torus-test》。两者均给真 $K_g$-点空间中的 $W$，其中 $K_g$ 是 $g$ 的 Hecke 域；所取 $g$ 可以逐一指定。

令 $\gamma=1+8p\sqrt d$，$\xi$ 是 $N_{k/\mathbb Q}\gamma=1-64p^2d$ 的二次号。则
$$
 L(g\otimes W,1)\,L(g\otimes W\xi,1)=0. \tag{1}
$$
$\gamma$ 可换为任何在两个实嵌入符号相反、在 $k$ 的 $2,p$ 完成域均为平方的元素。若 $g$ 的精确层为 $p^2$ 且 $p\nmid D_k$，允许取 $\gamma=\sqrt d$，此时第二因子恰为 $L(g\otimes W\chi_{-4},1)$。两项的全局符号在 $p^2$ 层均为正，故至少一项在 $1$ 的消失阶不小于二。$2p^2$ 层就第一种选取两项同号，符号由原 $F=H^{C_2}$ 在 $2$ 的分解决定。

## 一　两张真实权一型

设 $\nu$ 为 $k(\sqrt\gamma)/k$ 的二次角色，$\sigma$ 为 $k$ 的非平凡自同构。Kummer 理论给 $\nu\nu^\sigma=\xi|_{G_k}$，非平凡，因为 $\xi$ 是虚二次号、$k$ 实。$\nu$ 在两个实处一正一负，$\theta$ 全实。权一 Hecke theta series
$$
 a=\operatorname{Ind}_k^\mathbb Q(\nu\theta),\qquad b=\operatorname{Ind}_k^\mathbb Q\nu
$$
均为尖形式：分别有诱导角与共轭之商 $(\xi|_k)\theta^2$、$\xi|_k$，阶为 $6,2$。两行列式同为 $\delta\xi$：诱导的行列式公式中 $\nu$ 的转移是 $[N\gamma]$，$\theta$ 于有理标量平。用限制至 $G_k$ 的张量诱导恒等式得
$$
 a\otimes b=W\oplus W\xi .
$$
这里是实际 Artin 表示的直和，所有有限处的原始局部因子亦分解。$a$ 的射影二面体转动阶六，只有一个指数二循环子群，故只有 $k$ 是二次诱导域。$b$ 的射影群为四元初等二群，自扭为 $1,\delta,\xi,\delta\xi$，后三者中只有 $\delta$ 是偶号。故 $a,b$ 的实乘二次域均只有 $k$。混号诱导解对角张量的一般方法见 Darmon–Rotger 第六节；此处指定原 $H$、伴随号和原 $g$。

在各有限处 $v\ne2$（$p^2$ 层还包括 $2$），$g_v$ 酉归一为互逆两角色 $\mu,\mu^{-1}$ 的和。$W$ 和 $W\xi$ 都自对偶，同一行列式 $\delta$。由局部对偶因子公式，$g_v\otimes W$ 与 $g_v\otimes W\xi$ 的符号均是 $\delta_v(-1)$。实处 $g_\infty$ 的二次符号扭保持参数，$W_\infty=1+1$，两局部符号均正。全局 $\prod_{v<\infty}\delta_v(-1)=1$。在 $2p^2$ 层第一种选取使 $\xi_2=1$，两项在 $2$ 完全相同，故所有有限处张量积符号仍正。个别符号由已证 $w(gW)=(-1)^{1+\#\{w|2\ \mathrm{in}\ F\}}$ 给出。除中央符号外，以下用到的是逐有限处的正号。

## 二　辅助素数与真正系数嵌入

$g$ 非 CM。Steinberg 有非平幺幂，不能来自 CM；在 $p^2$ 的情形若有 CM，诱导域判别式仅可由 $p$ 支撑，故在 $p$ 歧。当地一个二次域诱导能分成两个角色时两者之商只可能是该域的二次号；此处商在惯性上的阶为 $\operatorname{ord}(\alpha^2)>2$。令 $\ell$ 为不除以上各导子、在 $k$ 惰的大素数，要求 $a_\ell(g)\ne0$，$\ell$ 在 $K_g$ 中未歧并避开残表示不可约的有限例外。非 CM 权二新形式的零迹素密度零，大像定理与 Chebotarev 保证可选这样的 $\ell$。在至少一个 $\tau:K_g\hookrightarrow\overline{\mathbb Q}_\ell$ 下 $a_\ell(g)$ 为单位：否则其非零整范数被 $\ell^{[K_g:\mathbb Q]}$ 整除，而 Deligne 界给绝对值至多 $(2\sqrt\ell)^{[K_g:\mathbb Q]}$。取此 $\tau$ 并扩大系数域。好普通权二在 $\ell>3$ 处残惯性的两条半单线分别是平与圆分，故 distinguished。$a,b$ 在惰 $\ell$ 处迹均零，两个根各自可分。没有要求四个乘积特征根互异。

记录原点的非零具体落在哪一局地。$A_g$ 是 Eichler–Shimura 因子，$K_g$ 全实。取原 $W$ 的一个非挠有理系数坐标 $P\in A_g(H)\otimes\mathbb Q$，清分母并乘一个非零整数进入形式邻域。对任一上述 $\tau$，投影 $e_\tau\log P\ne0$。证明如下。$K_g$ 的一个整序作用在 $A_g$ 上；取该序作用在 $P$ 上的有限生成加群的 Zariski 闭包，乘固定整数令其闭包 $B$ 连通。$B$ 正维且受整序稳定。若 $e_\tau\log P=0$，此整轨全落入在 $\overline{\mathbb Q}$ 上定义的 $e_\tau$ 的核（通过固定嵌入解释）。Fuchs–Pham 的 $p$ 进解析子群定理对 $B$ 的每一整格生成点给含其正整数倍的阿贝尔子簇，切空间在该核中。取和覆盖 $B$，遂有 $e_\tau\operatorname{Lie}B=0$。但 $H_1(B(\mathbb C),\mathbb Q)$ 为非零 $K_g$ 向量空间，各嵌入都出现。因嵌入均实，Hodge 分解的一对复共轭部中各嵌入出现的重数相等，故在 $\operatorname{Lie}B$ 中每个嵌入都出现，矛盾。通过局部 Kummer 与形式对数，此证明给真 $W$ 等变类在所选 $\ell$ 位非零：若为零，限制至劈裂域后在有理 $W$ 基下逐坐标为零，与 $P$ 冲突。

## 三　四个局地化与公共层

先在 $p\nmid D_k$、精确层 $p^2$、$\gamma=\sqrt d$ 的口径应用 Bertolini–Seveso–Venerucci，Münster J. Math. 13 (2020)，Assumption 1.3 与 Theorem B。$\nu$ 在 $p$ 未歧，所以 $b$ 也未歧，三母导子公因数为一。上节已付乘积中心字符、辅助好普通和两张权一的逐张正则。这一版定理直接给：若中央乘积非零，则整个 Bloch–Kato Selmer 群等于严格 Selmer 群。上节的带 $W$ 原点落在前者而局地非零，矛盾。$[N\sqrt d]=[-d]$，且 $W\delta=W$，故得文首固定 $\chi_{-4}$ 的版本。

对任意 $k$ 及 $\gamma=1+8p\sqrt d$，$\gamma$ 在 $k_2$ 为平方（$1+8\mathcal O$），在 $k_p$ 亦为平方；同样可用定理所容许的其它 $\gamma$。于是 $b_v=1+\delta_v$ 于 $v=2,p$。即便 $p|D_k$，$p$ 是奇素，$v_p(N_b)=1$；而 $v_2(N_g)\le1$。这给三母导子公共最大因数平方自由，并非在所有 $k$ 下皆互素。这里用 BSV《Reciprocity laws for balanced diagonal classes》，Astérisque 434 (2022)，Theorem B 和其第九节的局地化，而不用前段的互素版本代替。Assumptions 1.1、1.2 由两张权一在惰 $\ell$ 的正则、唯一实乘域和自对偶验证。Assumption 1.7 的每个有限局部符号已在第一节验证。第六节 Assumption 6.3 里的公共层平方自由以及原权二残不可约、ordinary distinguished 条件亦已备。实际辅助 $\ell$ 处三张表皆好，故原文 (3)、(5) 的两项例外均不会发生。

说明为何可由这版定理得到所需严格性。写 $V=V_{g,\tau}\otimes a\otimes b$，取 Kummer 自对偶归一，扩大 $\ell$ 进系数域使两张权一的局部根全分。固定 $g$ 的普通 refinement。$a,b$ 的两组根独立选取，共四次应用 Theorem B。若中央乘积非零，得到四个全局类，每个在 $\ell$ 的像均非晶；类原先的满水平重数空间，可以逐一施 Galois 等变投影到一份 $V$，使相应非零奇像留下。具体地，各母的旧形式重数是平凡 Galois 因子；有限权一在 $\ell$ 的两个单特征线由原 $U_\ell$-选择确定，故投影只选取平凡重数的一个坐标。此步也见 Darmon–Rotger, *Diagonal cycles and Euler systems II*, Prop. 6.5 的相同投影。

四个像在线性上独立需要用 balanced 性。BSV Corollary 8.2、Lemma 9.1 及 (192)–(193) 把此类的奇局地化，经 Bloch–Kato 对偶指数映入 $\mathrm{Fil}^0D_{\rm dR}(V)$。其非零坐标只在 $D_{\rm cris}(V_g^-)\otimes D_{\rm cris}(a^+)\otimes D_{\rm cris}(b^+)$；这正是 (193) 中从 $F^2V$ 投影到 $V^-$ 经过 $V^f$ 的交换性。$a^+,b^+$ 各为此次 refinement 所定一条未歧线。四次选择给四个不同的张量直和项，各维一。即便某些乘积 Frobenius 特征值相同，这四个张量直和项仍是独立的。辅助好处权二 Weil 根的复绝对值为 $\sqrt\ell$，权一根是单位根；故无 $\varphi=1$ 的例外，Lemma 9.1 给上述奇商的四维识别。

每一 $r\ne\ell$ 处 $H^0(\mathbb Q_r,V)=H^0(\mathbb Q_r,V^*(1))=0$：在劈裂两 Artin 因子的有限扩域，权二来自阿贝尔簇，其当地 $\ell$-初挠群有限。用局部 Euler 特征与 Tate 对偶知该处 $H^1$ 为零。故局部互反的总和公式将任一全局有限类在 $\ell$ 的像与四个奇类配对均为零。局部 Tate 对偶在 $H_f^1$ 与自对偶的奇商间完美，遂迫每个全局有限类在 $\ell$ 的像为零；与第二节真 $W$ 类冲突，得 (1)。此推论仅用了严格局地化，并未由单个非晶类推出 Selmer 群本身为零。

## 四　同一实环面上的整除

在容纳 $\theta$ 与 $\theta'=\theta(\xi\circ N_{k/\mathbb Q})$ 的同一有限开紧水平，取 $g$ 的整系数 Betti 特征类；可取其在更细水平的真实退化向量。沿着嵌入的实二次环面，取完其全部有限陪类和全部无穷处符号分量的闭测地周期。用同一个 Haar 测度和同一取向；清除各有限稳定子及积分链分母后，记各整周期为 $I_c\in\mathcal O$，$c$ 走遍同一有限窄类商。定义
$$
 T=\sum_c\theta(c)I_c,\qquad T'=\sum_c\theta(c)\xi(Nc)I_c .
$$
无穷处先保留全部 Betti 分量，以容纳两种实符号。前向环面周期公式给 $T\ne0$ 推 $L(gW,1)\ne0$，$T'\ne0$ 推 $L(gW\xi,1)\ne0$。这里同调特征类在复数上可拆为全纯与反全纯特征微分，非零和给其中一份实际自守形式的环面周期非零（两种互逆角色给相同中央值）；无需在整环内先除两个不同的复周期。可参考 Waldspurger 的 toric period criterion 及 Popa 对实二次测地线的实现。任何一边局部模型无功能时，该边的周期本就为零。由于 $\xi(Nc)=\pm1$，有 $T-T'\in2\mathcal O$。由 (1) 至少一和等于零，于是
$$
 T,\ T'\ \in 2\mathcal O. \tag{2}
$$
这条结论对每一个共同整测试成立，选择不同的整测试和细层不改变论证。要凭此逐点排除，仍要在同一原 $q$ 留下的同一 $g$ 上找出实际周期在 $\mathcal O/2\mathcal O$ 中非零。各 Hecke 特征分量间的投影分母不能凭不同特征形式周期非零消掉。

### 原文

- Bertolini–Seveso–Venerucci, *Diagonal classes and the Bloch–Kato conjecture*, Münster J. Math. 13 (2020), 317–352，尤 pp. 320–321。[刊本](https://www.uni-muenster.de/FB10/mjm/vol_13/mjm_vol_13_09.pdf)
- Bertolini–Seveso–Venerucci, *Reciprocity laws for balanced diagonal classes*, Astérisque 434 (2022)，Assumptions 1.1, 1.2, 1.7, 6.3；Theorem B；Corollary 8.2；§9.1 (190)–(193)。[作者全文](https://esaga.uni-due.de/f/massimo.bertolini/publications/Ast-BSV1.pdf#page=74)
- Darmon–Rotger, *Diagonal cycles and Euler systems II*, Proposition 6.5，Definition 6.8，Theorem 6.10。后面两项清楚区分实二次域中两个奇偶族的非消失问题。[作者全文](https://www.math.mcgill.ca/darmon/pub/Articles/Research/63.DR2/DR2.pdf)
- Fuchs–Pham, *The p-adic analytic subgroup theorem revisited*, Theorem 2.2。[作者全文](https://arxiv.org/abs/1502.00768)
- Popa, *Central values of Rankin L-series over real quadratic fields*, Compos. Math. 142 (2006), 811–866。[作者全文](https://imar.ro/~apopa/spval.pdf)
