# 全局缺口草稿：Astra-ShaPair-4ec5e805-20261203

更新：2026-12-03 07:28 UTC。只写临时草稿，供主会话整合；不修改来源仓库，不代发 issue。执行环境恢复后原 /tmp 文件已消失，本稿依本代理实际读过的原文、已发布结果和远端提交重建。

## 1. 完成标准对应的唯一首阶段缺口

对 $d\in\{137,219\}$ 定义通常 $p^\infty$-Selmer 的余秩
$$s_d(p)=2+\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty].$$
两个有理秩二证书已登记。主部余有限生成，所以通常主部有限等价于 $s_d(p)=2$。首阶段的准确待证命题为
$$\boxed{\forall X>0\ \exists\text{素数 }p>X:\quad s_{137}(p)=2\ \lor\ s_{219}(p)=2.}\tag{G0}$$
其否定是存在 $X_0$，对每个 $p>X_0$ 两条曲线的通常主部都无限。正根数和 $p$-奇偶性使这时两个 $s_d(p)$ 都至少为4。可以直接证明在无穷多个 $p$ 上 $s_{137}(p)+s_{219}(p)<8$；这只是可选充分条件，并非必须建立新平均理论。

目标不要求预先指定哪条曲线，不要求正密度、所有惰素数、所有素数，也不要求该主部为零。有限曲线的抽屉原理在 G0 后给同一条曲线的无穷集合。不能让曲线在无限族中随 $p$ 改变。

## 2. 已关闭的辅助门及仍未改变的部分

- **本会话 R1，提交 1ecbd4f50910fb11fa35e72883bd9c035053bb3e：已发表、正文已读。** Greenberg 1985 定理1用于两个固定导子和正根数，四个 $j=p+1,2p+2$ 的指定中央复值对所有充分大惰 $p$ 实际非零。此项删除了这些特定值可能恒为零或无限多次恰为零的分支；没有给它们在移动素数 $p$ 处的估价上界。
- **本会话 R2，提交 c80fb57f7d2b69bcb598e99595c49a762466a7ed：已发表、正文已读。** E219 的原完整 Robert 单位、2/3/73坏地方、JLK全局复形、原周期和通常 Kummer 格都已支付，所有深度的比较没有加性常数。E219 这一转移门应从 open 首部的待办句中删除。
- **本会话 R3，提交 42f36bc9e398705008683eb9579293ca2c53f692：已发表、正文已读。** 原 E219 权 $p$ 最高临界值在共轭 CM 分支上控制完整 usual residual Selmer；精确周期和原平滑均匹配 #16 的 $c_p(219)$。所以 #16 固定 $\Phi_3$ 的所有充分大有理素数上的算术接口也已闭合。
- **本会话 R4，提交 9aa887db97a6011c66de1e1db91734e30c814036：已发表、正文已读。** E219 的原完整 Fourier 行以 E3 为参考的两中央平方类、同一 Frobenius 相位、原通常 residual 比较均已闭合。
- **本会话 R5，提交 996bf5314e7d9cdc3a6fe84cf8485fe6117a0d62：已发表、正文已读。** 对 $(d,b,\lambda)=(137,1,137),(219,3,73)$，$M=p+1$，所有 $1\le j\le p-1$ 都满足 $(R_{jM}/p)^2\equiv j^2\lambda^{2j-2}(R_M/p)^2\bmod p$。因此原 $H_d/p^2$ 首位是单位乘同一个平方，首层测试覆盖所有充分大惰素数。它也证明这 $p-1$ 个短权没有提供独立非消失机会；仍无移动素数处的频率结论。
- **本会话 R6，提交 119d0638ea05bfd790c5c394cc003e88db9a684e：已发表、正文已读。** 一个固定、真正的有理 Coleman norm unit 保留两原二次标记；其实际 primitive Mellin 零阶和首项估值精确取两原来源的较小者。联合 Mellin 的构造门现已关闭，剩余为低阶系数的无限素数非同时消失。
- **#14 R1，提交 f642e762b971e7a0a0263662598cb3d791df063e：已发表、正文已读。** 固定 $L(\bar\psi_{219}^{3},2)\ne0$、原始 plus 模符号测试为 $8\bmod3$，完整原横向导数为固定非零代数数。它保留原 $n_0^2-n_0$ 的3因子；相邻权 $2p-1$ 的惯性不同于原权一/共轭分支，因此没有支付原 $C_{219,p}$ 或最高临界 $c_p(219)$ 非零。
- **G0 的无穷量词仍未证明。** 最近结论关闭了原对象转移和确切复零的有限辅助门；共同系数、同场类群和几何实现目前是在重述或约束同一个剩余横向问题。

## 3. 超奇异全深度入口：维持原宽阈值

对充分大的惰好素数令 $q=p^2$、$N=q-1$、$B\ge1$、$m=p^{B-1}$、$k=1+Nm$。两曲线都有原完整系数
$$A_m^{(d)}=\frac{p^{m-1}h_k^{(d)}}{\binom{p^2m-1}{m-1}},\qquad
v_p(A_m^{(d)})\ge 2B+\log_p|\Sha(E_d/\mathbf Q)[p^B]|.$$
E137 引母题 R1082 完整全深度结果，E219 引本会话 R2。因此下式足以推出 G0：
$$\boxed{\forall X>0\ \exists p>X\text{ 惰且好}\ \exists d\in\{137,219\}\ \exists B\ge1:
\quad v_p(A_{p^{B-1}}^{(d)})<4B.}\tag{G2}$$
$d,B$ 均可依赖 $p$。不应把此式改强成第一层、估价恰为2或任何首位必须是单位。若有更强的 $\le2B+1$，则得到整个该主部为零。

#16 的已发表 R3（9d32fde1b74347ffb43320a2786ba750ecadd7a2）在一个固定标记函数 $G$ 中给出所有奇 $n>2$ 的
$$J_n=137^{n/2}c_n(137)+(1+i)219^{n/2}c_n(219),\qquad
v_p(J_n)=\min_d v_p(c_n(d))$$
（每个惰 $p$ 的每个上方素位）。这也能保留 G2 的所有深度。按原完整最高临界表达式
$h_k^{(d)}=24 f_d^k(u_d^2-u_d^k)c_k(d)$，固定有限例外外、上述 $k,m$ 上额外因子和二项式均是单位，故
$$\min_d v_p(A_m^{(d)})=m-1+v_p(J_k).$$
所以共同固定 $G$ 的等价读数为
$$v_p(J_{1+(p^2-1)p^{B-1}})<4B-p^{B-1}+1.$$
这是标准化之后的接口，不是一个已经取得上界的定理。

### 不混同权 $p$ 与权 $p^2$

#16 R4（a92c52d358066d9757881ae46aac87788bfc4f96）构造固定 $\Phi_3$，对所有充分大有理素数给
$$[Y^{p-1}]\Phi_3\in p(\mathcal O_L\otimes\mathbf Z_p)
\iff c_p(137),c_p(219)\in p^4\mathbf Z_p.$$
这是权 $p$ 的最高临界数，G2 在 $B=1$ 则使用权 $p^2$。普通分裂素数的原有限性由 CLS I 支付；惰素数上 E137 的比较在母题，E219 的同一原 $c_p(219)$ 比较现由本会话 R3（42f36bc9e398705008683eb9579293ca2c53f692）完整支付，给 $v_p(c_p(219))\ge\dim_{\mathbf F_p}\operatorname{Sel}_p(E_{219}/\mathbf Q)$。故无穷多个 $p$ 满足 $[Y^{p-1}]\Phi_3\notin pR_p$ 足以推出 G0；反过来，G0的否定迫使该指定系数对所有充分大 $p$ 都属于 $pR_p$。这仍只是可选充分路线，未证明这样的全素数整除不可能；不要将它声称为 G0 的必要判据。

## 4. 原有理 Mellin 入口：不要求单位

母题完整原文
- R1082-the-primitive-supersingular-mellin-moment-and-the-finite-order-of-the-original-arithmetic-zero.md；
- R1082-the-value-of-weight-p-squared-and-the-leading-digit-of-the-true-arithmetic-point-second-derivative.md；
- R1082-global-upper-bounds-for-the-original-supersingular-residual-selmer-dimension-and-arithmetic-mellin-order.md

均已实际读过。原完整分布在单位群上的解析函数为
$$M_{d,p}(U)=\mu_{g_d}(1_{\mathcal O^\times}
 \exp((p^2-1)U\log\langle x\rangle)).$$
E137 来源给 $M\not\equiv0$、有限阶 $e_d(p)=\operatorname{ord}_0M\ge s_d(p)$，以及
$$C_{d,p}=\frac p2 M_{d,p}''(0)
=\lim_{a\to\infty}A^{(d)}_{p^a}/p^{2a}.$$
E219 的原 $g_{219}$、同一局部分布和原归一尺度趋于 $p$ 已由 R6 明文承接；R2 已支付原全深度通常比较。此处不再保留待转移门。

一个可选待证命题是无穷多个许可惰 $p$ 上
$C_{137,p}\ne0$ 或 $C_{219,p}\ne0$。它只要求有理非零，容许任意有限估价。更宽的充分命题是其中一条的 $e_d(p)\le3$，也即其二、三阶导数不同时为零：由偶 Selmer余秩和 $s_d\le e_d$ 即得 $s_d=2$。若能证明二阶非零当然已经足够，但它不是任务的必要条件。

来源首位公式仅给
$$C_{137,p}/p^2\equiv h_{p^2}^{(137)}/p^2\pmod p.$$
首位为零不说明 $C$ 为零；Greenberg 的复临界值非零也不说明这个原二阶分布矩非零。原 Mellin 函数整体非零只给有限零阶。母题 R1082-a-fixed-weight-torsion-fourier-sum-bounds-the-order-of-the-original-arithmetic-zero-by-the-cyclotomic-degree.md 的完整正文进一步给
$e_p\le(3/4+O_E(1/\log p))\varphi(p^2-1)\le(1/4+o(1))p^2,$
且每个固定 $\epsilon>0$ 都有正 Dirichlet 密度的惰素数使 $e_p<\epsilon p^2$。其原盘 $U=2/(p^2-1)$ 的固定权三 torsion Fourier 和确实非零；这不是原 $U=0$ 二阶导数的非零。上界仍远未到3。母题另有较强残余维数随 $\varphi(p+1)$ 的上界，不能自动变成原 $e_p$ 常数上界。

### 已完成的单一实际来源

R6 取固定域 $L=\mathbf Q(i,\sqrt{137},\sqrt{219})$、几何承载 $E_1$，由完整带符号标记定义
$R_d(Y)=\prod_b\left(\frac{1+u_{d,b}Y}{1-u_{d,b}Y}\right)^{\gamma_{d,b}},
\quad Y=-\bar\lambda/(y/x),\quad
R_*=R_{137}R_{219}([i]^*R_{219}).$
它是实际有理函数而非形式线性张量。所有许可惰 $p$ 有 $\operatorname{Norm}_{[-p]}R_*=R_*$，更一般 primary $\alpha$ 有 $\operatorname{Norm}_{[\alpha]}R_*=R_*^{\sigma_\alpha}$；其 $n\equiv1\bmod(p^2-1)$ 的原矩为 $h_n(R_*)=-4J_n$。各自 Fourier period 无需相等：三套归一比例都趋于 $p$，用每个 $a$ 的精确估价最小式给
$e_J(p)=\operatorname{ord}_0M_{J,p}=\min(e_{137}(p),e_{219}(p)).$
故可选的剩余充分命题是无穷许可惰 $p$ 的
$([U^2]M_{J,p},[U^3]M_{J,p})\ne(0,0).$
G0 的否定迫使二者在所有充分大惰 $p$ 都为零；没有证明这种共有限消失不可能。$R_*$ 虽在 $E_1$ 上，两个系数/挠点除子投影仍是137和219角色，不能移用 $E_1/\mathbf Q$ 平凡角色的秩零有限性。一般 norm relation 加固定极点亦不足以自动给常数阶界，因为同类 elliptic-unit 来源也用于更高秩 CM 扭曲。

## 5. 其他已支付接口；每条仍缺什么

### 同场类群（#16）

已读 #16 的 R1（896ca04b5003eaf972164e0d760f780da903df50）和 R2（f3dad4f59682178f17b5ad2efb04a83cd70aa904）正文。固定 $K=\mathbf Q(i)$、$D=K(\sqrt{30003})$，两曲线的 $\mathfrak p^h$-除点域合成 $D$ 后相同。其两个指定二次符号块的归一长度对普通及超奇异素数满足
$$h+\log_p|\Sha_d[p^h]|\le\ell_{d,h}
\le h+\log_p|\Sha_d[p^h]|+c_{d,p},$$
$c_{d,p}$ 与 $h$ 无关。因此原主部有限等价于某个 $h$ 有 $\ell_{d,h}<3h$。这是确切、容许非零有限主部的接口；旧 GAPS 的 split-only 文字已被正式 R2 扩大。

仍需在无穷多个研究素数上有这样的指定符号块上界。总类群平均、固定底域类数、变化扭曲平均均不能直接替代。同样，若能证无穷 $p$ 上两块极限斜率之和小于6也足够，但并非必要。#14 的正式 R2（185a3a5cd988254f24f174cf1ccf40f1b4aaf7be，正文已读）在完整二维挠点合成域上给所有严格有限层不变量因子的实际同变商及精确 Hom；其中 $v_p h(L_n)\ge4n+2\sum_d\log_p|\Sha_d[p^n]|$。它与单 CM 方向的双向长度比较不同，且没有给所需上界。其四扭共同域上 $E_1,E_{30003}$ 的指定 Hom 块余有限为零，但这两个 rank0 标签是 $\tau,\tau ab$，目标是 $\tau a,\tau b$；Weil 镜反保持标签，未把两个已知零块搬到目标块。

### 固定 adelic 局部分裂对象（#16，已读两份新增笔记）

提交 cdfc974dac9fee98632079c39a64e181ac6cb471 的 notes/fixed-adelic-locally-split-class-module.md 取 $A=K^{ab}$、$\Delta=\operatorname{Gal}(A/K)$，
$C=G_A^{ab}/\overline{\langle\text{全部分解群}\rangle},$
这是一个独立于曲线、$p$ 和层数的固定紧群。对每个 CM 线 $V_{d,\mathfrak p}$ 有
$\dim_{K_\mathfrak p}\operatorname{Hom}^{cont}_\Delta(C,V_{d,\mathfrak p})
 =1+\delta_{d,p},\qquad \delta_{d,p}=\operatorname{corank}_{\mathbf Z_p}\Sha_d[p^\infty].$
G0 的否定等价于存在有限集外的连续满射
$C\twoheadrightarrow\prod_{p\notin S}
(T_\mathfrak p(E_{137})^{\oplus3}\oplus T_\mathfrak p(E_{219})^{\oplus3}).$
这给确切固定对象；其不同 $p$ Sylow 作为抽象紧阿贝尔群仍互不约束，未取得禁止该满射的算术定理。

提交 a4ae93cc8fd68c4b073c57d168c192d4ae665ca2 的 notes/fixed-locally-split-mordell-weil-intersection.md 令 $M/A$ 为四个固定独立有理 MW 点的全部除点域、$U/A$ 为 $C$ 定义的扩张、$J=M\cap U$。证明每个好 $p\ge5$ 有
$\operatorname{Gal}(J/A)^{(p)}\otimes\mathbf Q_p
 \simeq V_p(E_{137})\oplus V_p(E_{219}),$
并把每个上述 Hom 限制到 $C_M$ 的核精确识别为一维局部对数关系；其限制像维数恰为 $\delta_{d,p}$。没有声称限制到 $C_M$ 的 Hom 满射，也没有给剩余像的无穷 $p$ 上界。这分离了已知 MW 四维，但不是 $\delta$ 的跨素数独立性证明。

### 原 Heegner 属类的素因子支持（#14）

母题 R1082-partial-integral-order-bounds-the-usual-sha-exponent.md 的全文已读。原固定 $X_0(32)$、原 $D=\mathbf Q(\sqrt{-959})$、原完整属类 $\alpha_q$ 满足：若 $p^j\parallel q+1$ 且 $b=v_p(\operatorname{ord}\alpha_q)>0$，则
$p^{j-b}\Sha(E_{137}/\mathbf Q)[p^\infty]=0$。任意正阶都足够，不必满阶。

故另一足够的准确存在性命题是
$$\bigcup_{\text{原可用 }q}\operatorname{Supp}(\operatorname{ord}\alpha_q)
\text{ 为无限集合}.$$
这里的 $q$ 是辅助素数，素因子 $p$ 才是研究素数。反面假设给原整方程 $4Y_q=(\sigma-1)Z_q$、$NZ_q=0$ 在整条指定 Dirichlet 射线上成立；该整方程的不可能性尚未证明。#14 已认领此方向。其 R3（ea06557c57e5144bb1f51a340a39d9457b13c80a，正文已读）证明原 $\alpha_q$ 在辅助 $q$ 的整个局部整商中为零：形式范数零部分上的 $\sigma-1$ 可逆，反射条件也自动成立。因此增加任何 $q$ 进形式深度都不能检出全局方程的失败。全局类通过变化维数的范数核 abelian variety 的 $\Delta$-Kummer 映到 $H^1(H,E[q+1])$；这没有自动构成一族固定动机或兼容 Selmer 扩张。

#14 R4（85b9c754e5aa5a19d81fb1493bbb1736eb84709a，正文已读）进一步用实际点 $Y^*=(s+s^{-1}-2)Y$ 说明：在相同真实扩张中保持每个非平凡角色的非零支撑、所有模挠稳定子及 $O(\log q)$ 高度，却有整类为零，并且每个生成元都有整二阶差分及反射见证。因此这些粗输入不能区分原指定点与邻近零整类点。其一般乘子范数界给仅知深度 $r$ 时最佳统一平方高度因子至少为 $p^{-2r/(p-1)}$；近中点深度的原高度论证不能直接下降到第一层。这是对特定输入的严格限制，没有否定对原指定标记点取得更强算术信息的可能。


#14 R5（0a9c38b4b6ad5cfab73d30b995d8a6153b501489）给真正 CM 包的整饱和界
$[U^{sat}:U]\le v_r^{-1}(2\sqrt{H_*/c})^r.$
固定数量、$H_*\ll\log q$ 的实际样本在 $p\ge q^\epsilon$ 时同时 $p$-饱和，且 $r\le(1-\delta)\log p/\log\log q$ 也适用。但完整圈模型每个至多 $p-2$ 子样本均 $p$-饱和而整圈指数恰 $p$，因此没有闭合原整圈 $\alpha_q$ 的非零。它还明确原 norm-zero raw Fourier 和先天在 $\pi$ 中，除以 $\pi$ 后的首位才是实际加权导数；prime-to-$p$ 角色的模 $p$ 非消失结果不能抹去这一层。

#14 R6（478bef3c9e3b904c4379715bcce82a44abd1a228）强化普适高度边界：当 $p^r<2^{(p-1)/2}$ 时，仅凭 $S\in\pi^rP$、对未知频谱权要求统一高度估计的所有非零普适整乘子，最佳平方高度因子**恰为1**，等号只有单位根乘法。特别首层 $r=1,p\ge7$ 不能取得统一压缩。实际指定点的频谱仍可能给更多信息，不能把该限制解释为全题不可能。这两条正文已读，仍未得到原整类无穷素支持。

### 固定曲面与共同覆盖（#16）

R5（5cf8fa0bc963aa0bf96312dd39e388ba9ce85dc0）和 R6（91eb10e6d53b947d648cde20698f9f291ba84843）正文已读。固定乘积 Kummer 曲面的奇 Brauer 商为零，而两原 Sha 的奇部反变保存在乘积的代数 Brauer 群，故该固定曲面界不控制它们。两实际局部可解 torsor 的阶为 $n_a,n_b\ge3$ 时，乘积内同时支配两因子的光滑几何整有理除子的最小亏格恰为 $1+n_an_b$；一般共同覆盖只得到线性下界。缺的是同一对象上独立的亏格上界或其他矛盾；没有由此得到新的 p 上界。

## 6. 已核不应重复的界限

1. 母题 R1082-a-single-fixed-hecke-weight-carries-the-whole-integral-selmer-bounds-at-all-of-its-supersingular-arithmetic-primes.md 已在同一权 $n$ 支付全部 $p^2-1\mid n$ 的原全深度下界。额外坏余秩强迫因子的对数只有 $O_\epsilon(n^\epsilon)$，原标量的阿基米德量级为 $n\log n+O(n)$。只把这些因子相乘不产生矛盾。
2. 固定辅助素数上的 Strassmann 非零不能单独给移动 $p$ 的估价上界；R1 已从已发表 Greenberg 定理得到所需复非零，若固定5方案没有增加别的输入就无需重复。
3. 以 Bost 或 $p$-curvature 作全局反证，必须构造满足其整个约化闭合条件的固定代数对象。#16 当前自然椭圆对数图在 ordinary $p$ 不满足所需闭合；一个指定系数模 $p$ 为零不等价于整个连接的 $p$-curvature 为零。此点约束现有构造，不证明所有替代构造不可能。
4. Fellini–M. Ram Murty, arXiv:2508.08472v2 (2026-02-11), Th1.2/1.3 的 fixed-base non-Wieferich 无穷性分别依赖 number-field abc 或有限 super-Wieferich primes。不能把用户可用 RH/Dirichlet GRH 当成其定理中已经支付的替代假设；未声称本题等价于 Wieferich。
5. Burungale–Disegni, AIF70(2020),2077–2101, Th1.1 的 generic height 非零是固定 $p$、沿 anticyclotomic 角色变化、sign−的入口。Bertrand 单点高度非零不等于秩二矩阵行列式非零。
6. Kezuka–Zagier 的 BSD dichotomy 原文 Conjecture1(1) 才是 $t_d(p)$ 与 $p$ 无关；其奇偶性定理不能把已知2主部为零搬到所有奇素数。无需为本题默认这一猜想。
7. OpenAI/math 的完整 Selmer余秩≤1与低秩扭曲平均没有覆盖固定秩二，Lean catalogue/README 的边界保持此前文献核查结论。搜索未检得不等于证明某结果不存在。

8. BCGS, *Non-vanishing of Kolyvagin systems and Iwasawa theory*，作者2026-01-02原文 Theorem A / Corollary A，提供 ordinary、满足 Heegner 条件的整个系统非消失，且 $\operatorname{ord}\kappa=\max(r^+,r^-)-1$。整个系统非零不保证单辅助素数的第一阶类非零；另一分量余秩1与目标余秩4仍和阶3相容。其 Kato Theorem C 明确要求 non-CM。Sweeting arXiv:2012.11771v3 引言亦明确 non-CM；“残余 dihedral”不等于允许 CM 本身。这些原文已实际读取，不能据非消失标题替代原 $\alpha_q$ 素支持。

9. 新核 Calonge Fabregat arXiv:2611.09192v1 的 Theorems A/B 已假设通常主部有限及高度非退化；辅助Heegner §5.1(H5)为$c_2(p)\ne0$，Lemma5.2再据此推出有限性。其新坐标恒等式不能循环付本题二阶非零。BSW arXiv:2603.20886v2 的多点log矩阵Theorem1.2则依赖structural rank猜想；无条件单点Theorem1.1不等于rank2 regulator非退化。两文实际主陈述已读并记入literature-repos.md。

## 7. 后续全群有限性

G0 后仍须对同一条曲线证明几乎所有 $p$ 的 $\Sha[p]=0$，并证明余下有限素数的整个主部有限。前者本身不能排除某个剩余素数上的可除部分；无穷多主部有限也不意味着余有限多个为零。这是完成标准的后续目标，不能提前宣布完成。

## 8. 协调与执行状态

- #17：R1–R7 已实际发布且正文已读，已完成 E219 两类原比较、E3 参考、全短权关系、实际联合 Coleman/Mellin 来源及全范数/平方类变体限制。#16 评论7370097703与 #17 评论7370097397已用119d0638的完整路径和SHA同步 R6，无需重复协调。
- #16：R1–R8及两份固定 adelic 局部分裂/MW 交域笔记均已发布且正文已读。其固定 G 已由 #17 R6 接到真实 norm unit。尚无横向上界；其 H/GAPS 早期范围以正式 R2 为准。
- #14：R1–R11 均已正式发表且正文已读；新增有界真实包饱和、首层普适高度无压缩、原Gaussian源分类和真实mixed方向Hesse接口。原 $\alpha_q$ 素因子支持仍未证。
- 本会话 pair_mechanism 另核 motives/adelic Selmer/兼容系统方向；已交流上述几何和四标签结果。CM Tate 模兼容并不自动提供由各 $p$ 独立 Selmer 扩张类拼成的兼容扩张系统；任何适用的 $\ell$ 独立定理都要核此来源前提。
- 私库 QUEUE 已由 #14 实际推送90cee728f17893548293549263bc7686ebfdf7a5，不重复登记。题 README 保留 #17 的原文。
- 公根 README blob b9484a599d60e395cafa7258690df32bca330fc2，题 README blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b。本代理远端读取不计作 git pull；主会话负责实际拉取记录。
- 根新规18要求的专职全局角色持续保持。本代理不承担局部推导、不写仓库或 issue；必要协调由主会话执行。

## 9. 本轮新增后的精确全局状态（尚无新的横向非消失）

- #17 R7（cab1a12c4c9124d7d2cc0463e1c70c048366c5cc）已发表、正文已读：取非实73-isogeny两方向差分，保全部既有范数、二次标记、正中央值非零及原参考平方类，却使真实 Mellin 在每个惰 p 多二重零。对照确切改变73原始除子以及 Iwasawa 生成元的单位性，故原本题仍不受反例否定；这项只排除从所列粗不变量推出阶≤3，未证明新的目标 p。
- #14 R7（530b73fb858ac417c7ef473efc730cb4fd41f9c0）已发表、正文已读：四固定点对数与1的代数线性无关、各同曲线二元齐次代数式非零。有限权代数归一值不可能等于非零代数线性log式；真正 C2 没有被证明代数，若能将它识别为非零标量乘上述二元式才新增目标非零。文内没有这条互反律。
- #14 R8（e8dc05adb1a398dce71b970b986d43e32ce8c4b2）已发表、正文已读：其“共同导子”数列与 #17 J 的归一化不同。μ_N/μ4 完整投影的旋转极点分离给不 D-finite 和全整数权无多项式线性递推；稀疏权 p^a 的复双指数渐近排除系数属于 C_p(a,p^a) 的有限移位递推。不排 p 幂同余、特殊首项关系或 Mellin 低阶零。
- #14 R9（2bd8a3197d00d0b8dc123080ab8c08ba831c84fe）已发表、正文已读：真正 R_* 的137分量原除子纯阶548，不在任何整数 a>1 的 [a]^*−a 除子像中。其 Mellin 虽可在闭盘除以单零乘子，这个商也不能来自同曲线同框架的任何有理strict单位，即使允许依p选择；完整权值和μ4投影给出该加强。它精确识别原始性，但“中央高阶消失⇒有理差分来源”尚未证明。
- #16 R7（6f56665a7dda13d6c36cc628e12ccbcad64d6c9b）已发表、正文已读：真正 R_* 的每个非零有限加法Fourier包都有精确固定椭圆有理函数式 mB_m(ℓ)=H_c(βu_mℓ/m)，c=m mod M。每个原始 p^n 包实际非零，估价为 −n+ν_c/((p²−1)p^{2n−2})，且 mB 的Weil高度一致有界。有限包门已关闭；原二、三阶量仍由乘法主单位对数加权并有局部导数矩，需要控制它们的真实极限相消。
- #17 拟议完整 tame 投影的最小交换代数群实现维 φ(N)/2：在所读母题最新目录与索引、#14和#16全文范围，未见同一结论。母题R23可直接复用形式图闭包为代数子群引理，#14R8/R9可复用旋转极点逻辑。新尺寸论断仅针对整个投影函数的局部群同态加有理函数实现，不能推成单个 scalar Mellin jet 没有固定几何来源。

BKT 正面接口现在要保留 R_* 的完整 signed 原除子，在增长的 j=(p²−1)p^a 对称幂中识别负指数 syntomic 坐标，并再取二/三阶归一极限。发表版 Bannai–Kobayashi–Tsuji ASENS43(2010) 的 Th4.19/Th5.7（预印本编号另核）确含惰素；普通 Katz 比较在其后另加 ordinary。母题 notes/2026-11-12-bkt-frobenius-and-positive-theta-reference.md（blob565603482d370af1023c7de5cbe18519c7b5d973）已读过此范围，其 E17 positive-theta 半径边界不自动作用于当前 R_*。母题 notes/2026-11-27-fixed-highest-cycle-and-polylogarithm-index.md 只排特定 H³(2) 的负 Eisenstein 次数表示，不排本 pro-polylog。

当前真正需要的是所指定原 pro-polylog 低阶权导数在无穷多个 p 非零，或不用该充分判据而直接付 G0。有限层坐标恒等式、每包非零、全函数超越、全范数和原始性都没有单独付这项。无需另造联合函数、重做有限 Fourier 包或把两个固定曲线扩成任意扭曲族。

协调：#14已在#16评论7370634784认领从固定Φ3单prime系数消失提升到真正完整p-curvature条件；#16在#17评论7370576516认领一阶局部矩的普遍向量扩张。#17 mellin_joint继续本 signed pro-polylog 的原坐标/固定深度接口；pair_mechanism继续不同的motivic/adelic兼容性。现阶段仅有问题结构的精确化，没有遗漏一个已证横向频率定理。


### 全局使用时保留两项区分

若 G0 失败，则每个充分大 p 的两通常余秩至少4；在惰 p，原 M_J 有至少四阶零且每个 B 都有 v_p(A_{p^{B-1}})≥4B。这个 cofinite、全深度原始输入比固定 Φ3 的单个模p系数为零强。应允许未来全局方法同时消费这些约束，不默认仅剩第一位。

整个 tame 投影函数的随p最小实现维数与不 D-finite 结论，不排除**未投影**固定 Φ3 在含 ellipticlog 的有限维非线性代数叶状结构中实现。单个 prime 系数消失到整个 p-curvature 条件的提升仍须证明；不能用旧全函数边界直接排除此方向。

普通分裂新入口由 pair_mechanism 正在合成，尚未当已刊结论：e 为 primitive Agboola–Howard anticyclotomic Katz F^- 的零阶（坐标 X=T,Y=(1+T)^−1−1），不是惰素 M_J。其 e=2 iff δ=0 的拟议反向使用母题R40的全 B^- 配对及R37非退化交替MW块：δ=0 时整个矩阵即该块。尚须主会话审完137/219的原导子、所有usual局部、twist/Euler归一化；不由泛称主猜想或有理点值皆平方推出反向。


### #14 R10/R11 的新完整接口

R10（6e22493f041d4b92f63096848d016f98ebbb1ce2）和R11（b2a2862435318f462a73e418256a0537e6221fa2）正文均已完整读取。

R10把完整primary标记及单一精确Gaussian湮没理想上的 Π1 除子线证明为一维。逐个升导的真实因子为 π exp(NU log〈π〉)−χ_d(π)，重复素幂为 π exp(NU log〈π〉)，中央均非零，故整条标记线的未知Mellin阶与原最小导子线相同。只保纯加法阶及两个Galois标签却不够：两个不同Gaussian理想的升导可合成真有理严格单位，在所有惰p恰增阶一，且仍保持对每个整数isogeny差分的原始性。两原全Mellin函数在整数伸缩字符生成的分式域上线性独立，但这不排它们二/三阶同时零。

R11在各自完整primitive来源上证明 pM_g(U)=R(U)L(aU,iaU)，a=p(p²−1)，L为原global maximal-minor localization向量，R为随权变的原local Mellin行。两个扭曲同为(1,i)切向，不是两条独立方向。设 ∂=∂t+ +i∂t−、R=ΣRjU^j，则
C2=(a²/2)R0∂²L(0)+aR1∂L(0)，
C3=(a³/6)R0∂³L(0)+(a²/2)R1∂²L(0)+aR2∂L(0)。
真正usual余秩r给global首齐次分量被R0杀，从而r≥3/4分别迫C2/C3零。不能拿ordinary纯轴的非退化交替MW块替代该mixed切向与原local行导数。其结论和R6两不同标签的min估价相容：切向相同不使global来源相同。

#14公告中的R12固定Φ3四步整叶及p⁴ Smith尚待正文读取；这里只记已认领，未把该结构等同p-curvature闭合或G0。


### #16 R8 已给真正 scalar jet 的固定曲面迹接口

R8（133e60e4aafff9faab76d9113cea1681a7b76a6d，07:20:50 UTC）已发表、正文已完整读。路径为其 results/R8-original-low-mellin-coefficients-as-division-traces-on-the-universal-vector-extension.md。

它用原有限包 α_a 与 ∂f 的包 β_a 定义 B_a=β_a/α_a=p^nW(P^natural)。在同一固定 E_1 的 universal vector extension 上，一对固定有理函数 H,W 已同时适用于每个惰 p 与每个 n，不再依赖任选的log-digit整数提升。实际
T_{s,n}=(-p)^{-n}Σ_primitive H(P)log_p^s W(P^natural)
的误差≥n−O_{p,s}(1)，且
limT2=N^−2 M_f''(0)，
limT3=N^−3 M_f'''(0)+3log_pΩ·N^−2 M_f''(0)。
因此两个原jet同时为零，准确等价于这两个真实迹极限同时为零。固定曲面、H/W、有限unipotent log幂的接口已支付，不能再列为缺口。

严格范数给 Tr_[p]H=−pH、Tr_[p](HW)=−HW；第二条在整个E^natural的有理函数域内成立。新的迹增量首项为基椭圆曲线上有理方差V_p乘logW系数，且尾估价≥2n−O_p(1)。它没有把符号不定的完整加权迹变成正量，也没有证明任一极限非零。此固定曲面极限式与全tame函数的最小群实现维数随p增长完全不冲突。

式(6)还确实给固定数域中的代数数
p^{−p^{b+1}}Σ_a α_a B_a^{Np^b}；
原阶≥4时其估价≥min(4b−O_p(1),b+n−2c0−εn)。
此前提出的精确Galois协变问题在这一内在中心构造中已支付，应从待办删除。但幂指数Np^b及p^{−p^{b+1}}归一化带来的通常高度远大于线性b；固定次数本身没有完成product-formula矛盾。真正剩余的正面输入可表为：这两个固定曲面log迹的极限在无穷多个p不同时零；或一个足以利用cofinite坏假设的高度/范数压缩；或它们与固定点非零period的精确互反式。

执行状态：终端在07:20前后已恢复，显式workdir="/"、shell="/bin/bash"、login=false可执行。本文及两份文献/私库摘要已实际重写/tmp；未修改仓库或git状态。三份README的当前内容经git-blob SHA1计算均等于此前已读blob。本代理API核读不计真pull，主会话自行维护pull记录。
