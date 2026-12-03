# 两条固定曲线的全局缺口

2026-12-03 07:30 UTC。通常局部条件指由各地 Mordell–Weil 群的 Kummer 像定义的条件。设 $d\in\{137,219\}$，$D_{d,p}=V_p\Sha(E_d/\mathbb Q)$。固定曲线的 $p$-Selmer 群有限，故 $\Sha[p^\infty]$ 是有限群与有限个 $\mathbb Q_p/\mathbb Z_p$ 的扩张，$D_{d,p}=0$ 等价于整个通常 $p$ 主部有限。

## 完成标准

对每个有限素数集 $S$，找到 $p\notin S$ 使
$$
\min\{\dim_{\mathbb Q_p}D_{137,p},\dim_{\mathbb Q_p}D_{219,p}\}=0.
$$
正密度、指定曲线、指定分解型、$p$ 主部为零和固定控制深度均非必需。取得无限并集后，两曲线中自然有固定一条在无限多个 $p$ 满足结论。现有证明没有排除以下情形：某个有限集外，两曲线的通常群一直同时有正余秩。

## 已接通的算术比较与现存的水平问题

1. 对充分大惰素及 $B\ge1$，母题 E137 的整比较与 #17 新得的 E219 整比较现在都已接通。它们使用权 $k=1+(p^2-1)p^{B-1}$ 的原最高临界值。写 $A_{d,B}$ 为相应完整读数，则 $v_p(A_{d,B})\ge 2B+\log_p|\Sha_d[p^B]|$。惰素的共同完整导子可在 $\mathbb Z_{p^2}$ 内无抵消地读出两个原值估价之最小值，补入固定 Euler 因子时核查的三个范数为 $16,80,116$。该路线只须对每个有限 $S$，取某个惰 $p\notin S$ 和允许依赖 $p$ 的 $B$，使这个最小值小于 $4B$。两个局部比较已证；横向的严格上界仍待证明。[#17 R2，c80fb57](https://github.com/Rogerhu12/math-research-public/blob/c80fb57f7d2b69bcb598e99595c49a762466a7ed/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R2-e219-integral-usual-selmer-bound-at-every-depth.md)

2. #16 R4 把同一固定级数的指定系数与两条曲线**权 $p$** 的 $c_p^+(d)=(\Omega_d^+)^{-p}L(\bar\psi_d^p,p)$ 共同整除联系起来，对所有充分大的有理素数都成立。取第三位时，它测试两值是否同时被 $p^4$ 整除。对分裂素，CLS 的通常群结论对选中的任一曲线适用。惰素方面，母题已经给 E137 的权 $p$ 不等式 $v_pc_p^+(137)\ge\dim_{\mathbb F_p}\operatorname{Sel}_p(E_{137}/\mathbb Q)$；现 #17 R3 已在 E219 本身的共轭权 $p$ 分支直接取得同一估值不等式。故选中哪条曲线都可以收回原通常群；惰素上若估值至多 3，余秩偶性与有限商的 Cassels–Tate 交替配对还给整个 $p$ 主部为零。上项 #17 R2 在 $B=1$ 给权 $p^2$，此处独立评价权 $p$。因此原目标若失败，同一固定级数第三位的指定系数在所有充分大的有理素数处都被 $p$ 整除。仍未证明无限多个 $p$ 的该系数突破整除。全素系数同余只约束一个指定系数，还未给固定代数联络全部 $p$ 曲率算子消失。若仅用惰素，须分别核所引定理的密度定义。惰有理素在高斯素理想中 Dirichlet 密度为零，在有理素中密度为 $1/2$；Herblot 定义 3.5 按 $[K_v:\mathbb Q_p]\log p/(p-1)$ 加权，故全体惰素在该定义中同样占 $1/2$。后者的命题 3.6 以一个已指定代数叶状结构的实际 $p$ 曲率消失为前提，结论为叶芽的 $(1-\beta)$ 算术性；定理 6.1 的代数化还取决于解析一致化的阶和点的次数。权 $p$ 的单个系数或二、三阶 Mellin 矩的同时消失尚未鉴定成所需的 $p$ 曲率算子。[Herblot，定义 3.5、命题 3.6、定理 6.1](https://webusers.imj-prg.fr/~mathilde.herblot/publi/SL.pdf) [#17 R3，42f36bc](https://github.com/Rogerhu12/math-research-public/blob/42f36bc9e398705008683eb9579293ca2c53f692/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R3-e219-weight-p-highest-critical-value-bounds-usual-selmer.md) [#16 R4，a92c52d](https://github.com/Rogerhu12/math-research-public/blob/a92c52d358066d9757881ae46aac87788bfc4f96/topics/rank2-sha-two-curves-infinitely-many-p/Astra-2Sha-a091f83b-20261203/results/R4-all-prime-third-digit-from-the-same-series.md) [母题 E137 权 $p$ 原证明](https://github.com/Rogerhu12/math-research-public/blob/f642e762b971e7a0a0263662598cb3d791df063e/topics/rank2-sha-infinitely-many-p/results/R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md)

3. #14 R1 已证明固定 E219 权四的真实中央值非零，原始整数 plus 模符号测试为 $8\bmod 3$。完整平滑保留 $n_0^2-n_0$ 的 3 因子。#17 R1 给两曲线四个移动中央值的余有限特征零非消失。这分别消去了固定横向导数和四个指定实际零的障碍。二者均未界定上述随 $p$ 变化的估价。尤其固定权的一个非零代数数在几乎处处为单位，仍须把它传到目标权及原完整局部条件，才能提供所求 $p$。[#14 R1，f642e76](https://github.com/Rogerhu12/math-research-public/blob/f642e762b971e7a0a0263662598cb3d791df063e/topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R1-E219-fixed-transverse-nonvanishing.md) [#17 R1，1ecbd4f](https://github.com/Rogerhu12/math-research-public/blob/1ecbd4f50910fb11fa35e72883bd9c035053bb3e/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R1-greenberg-nonvanishing-of-the-four-fixed-central-values.md)

#17 R4、R5 已把 $(d,b)=(137,1),(219,3)$ 的两对全标记原量分别接入真实平方类。设 $\lambda=d/b$、$M=p+1$，对每个充分大惰素和所有 $1\le j\le p-1$ 同时有 $(R_{jM}/p)^2\equiv j^2\lambda^{2j-2}(R_M/p)^2\bmod p$。因此原第一分点行 $H_d/p^2$ 的首位是一个单位乘 $(R_M/p)^2$；短中央权之间的抵消已排除。每个 $p$ 上所有首位仍可能一齐为零，尚无无限个 $p$ 的非零初值。[#17 R4，9aa887d](https://github.com/Rogerhu12/math-research-public/blob/9aa887db97a6011c66de1e1db91734e30c814036/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R4-e219-e3-matched-central-squareclasses-and-original-row.md) [#17 R5，996bf53](https://github.com/Rogerhu12/math-research-public/blob/996bf5314e7d9cdc3a6fe84cf8485fe6117a0d62/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R5-all-short-central-weights-determine-one-square.md)

#17 R6 另构造固定 $L$ 上的一条有理函数 $R_*$，对所有充分大惰 $p$ 为真正范数不变的 Coleman 单位。其原分支上 Mellin 零阶精确等于两个原零阶的最小值；零阶至多三就给至少一个通常群有限。这个充分条件允许二阶或三阶系数在特征零非零而其首位模 $p$ 为零。固定有理函数的范数恒等、非恒定性或局部矩空间有限维度均未给无限多个 $p$ 的三阶上界。尚须独立证明小阶特化，不能仅引用 $R_*$ 的存在。[#17 R6，119d063](https://github.com/Rogerhu12/math-research-public/blob/119d0638ea05bfd790c5c394cc003e88db9a684e/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md)

4. #16 R2 已覆盖普通和超奇异两类素数：在共同 CM 除点域的两种符号上读归一化类群 Hom 长度，误差有界且与深度无关；某层小于 $3h$ 恰好检测该曲线整个通常主部有限。#14 已发表的 R2 的共同完整 $p^n$ 除点域精确商着眼于两个原通常群的全部初等因子。其类数下界为
$$
 v_ph(L_n)\ge 4n+2\log_p\left(|\Sha_{137}[p^n]|\;|\Sha_{219}[p^n]|\right).
$$
这两种描述均尚缺某种真正的横向上界。特别，对固定 $p$ 反复增加 $n$，不能用单调下界推得目标投影小。另一对秩零扭曲在其他特征块中；常规对偶保留相应二次特征，故秩零块的结果还不能界定任一目标块。[#14 R2，185a3a5](https://github.com/Rogerhu12/math-research-public/blob/185a3a5cd988254f24f174cf1ccf40f1b4aaf7be/topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R2-full-torsion-classgroup-quotient-at-every-depth.md) [#16 R2，f3dad4f](https://github.com/Rogerhu12/math-research-public/blob/f3dad4f59682178f17b5ad2efb04a83cd70aa904/topics/rank2-sha-two-curves-infinitely-many-p/Astra-2Sha-a091f83b-20261203/results/R2-two-signs-at-all-depths-detect-usual-sha.md)

5. 在 $\mathbb Q(i,\sqrt{137},\sqrt{219})$ 上作共同 CM 模型的四个原有理点，其全部 $p$ 位形式对数像恰有两维。对好普通 $p$，取 Galois 等变的 Hodge 分裂，由全局 idèle 类加性特征所得的高度限制在这四个原有理点上，都是同一圆分高度的数乘，混合项为零。实二次特征 $\chi_{137}\chi_{219}$ 按范数降至 $\mathbb Q(\sqrt{30003})$，基本单位的 $p$ 对数占满反变一维，从而没有提供混合项的全局 idèle 特征。每曲线严格 Selmer 空间模去一维已知点核后仍是 $D_{d,p}$。允许 $[i]$ 旋转会出现反圆分方向；已查特征族非消失、特殊高度非零与有条件的高度公式均未给任一原曲线在无限多个素数的广义 Kato 类非零。Castella 的每素判据因此仍留水平输入。

## 母题的整属类与当前优先方向

设 $I=\mathbb Q(i)$，$D=\mathbb Q(\sqrt{-959})$，$q$ 为在两域都惰的允许辅助素数，$C=\langle\sigma\rangle$ 为阶 $q+1$ 的环类域方向。在母题指定的 $X=X_0(32)$ 与环类域 $H_q$ 上，置 $K_q=\ker(N\colon X(H_q)\to X(H))$。完整属迹给
$$
 Y_q=2(1-c)\sum_a\gamma(a)x_{a,q},\qquad
 \alpha_q=Y_q\bmod(\sigma-1)K_q,\qquad
 \operatorname{ord}(\alpha_q)\mid q+1.
$$
排除母题指定的固定有限例外，若 $p^j\Vert q+1$ 且 $b=v_p(\operatorname{ord}\alpha_q)>0$，则 $p^{j-b}\Sha(E_{137}/\mathbb Q)[p^\infty]=0$。因此只须这些实际整阶的素因子之并无穷。在给定有限 $S$ 后，可从一个允许的 $q_0$ 起固定 $q+1$ 在所有 $s\in S$ 的赋值，使其 $S$ 部分同为 $M_S=(q_0+1)_S$。在这个级数上找到一个 $M_S\alpha_q\ne0$ 即足够。此处尚未证明指定商中有这种非零。该表述允许不预选 $p$，也允许部分 $p$ 次幂损失。[母题统一整阶](https://github.com/Rogerhu12/math-research-public/blob/f642e762b971e7a0a0263662598cb3d791df063e/topics/rank2-sha-infinitely-many-p/results/R1082-one-integral-order-for-all-primes-of-the-original-elliptic-derivative.md) [母题部分整阶的通常群指数](https://github.com/Rogerhu12/math-research-public/blob/f642e762b971e7a0a0263662598cb3d791df063e/topics/rank2-sha-infinitely-many-p/results/R1082-partial-integral-order-bounds-the-usual-sha-exponent.md)

母题另一条 Cartan–Heegner 结果使用 **$K=\mathbb Q(\sqrt{-7})$**，变化的是高斯环类角色 $\eta$ 及相应的模形式 $g_\eta$。它给 136 个标记上的原属 Heegner 点在某些大阶 $\eta$ 中非挠。要用于上项，必须提供到 **$D=\mathbb Q(\sqrt{-959})$** 的 $\alpha_q$ 整商的映射、整饱和及非整除信息；单纯特征零高度为正给不出它们。#14 R3 已证明父属点在原整群中为零，且子层原整类在辅助 $q$ 处的所有深度局部化为零。故优先寻找全局整点格、其他地方的精确检出或整余核的界，不继续加深同一 $q$ 进局部测试。[另一属构造的原文](https://github.com/Rogerhu12/math-research-public/blob/f642e762b971e7a0a0263662598cb3d791df063e/topics/rank2-sha-infinitely-many-p/results/R1082-the-original-137-genus-cartan-heegner-point-at-large-gaussian-orders.md) [#14 R3，ea06557](https://github.com/Rogerhu12/math-research-public/blob/ea06557c57e5144bb1f51a340a39d9457b13c80a/topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R3-original-genus-class-is-locally-zero-at-q.md)

#14 R4 还在实际同一曲线和环类域中给出 $L_\sigma Y=(\sigma+\sigma^{-1}-2)Y$，完整保持原复特征支撑、稳定子与高度上界量级，却在整商中为零。因而需要能区分指定 $Y$ 与此邻点的算术输入。[#14 R4，85b9c75](https://github.com/Rogerhu12/math-research-public/blob/85b9c754e5aa5a19d81fb1493bbb1736eb84709a/topics/rank2-sha-two-curves-infinitely-many-p/Astra-TwoSha-421b40c0-20261203/results/R4-height-and-angular-inputs-do-not-detect-the-first-integral-class.md)

## 跨素数的几何比较及其适用范围

Qin 关于从一个素数的主部有限推出整个非特征素部分有限的定理 1.3，基域是有限域上光滑簇的函数域；因而不能从本题的 $2$-下降移植至数域。对应的数域结果要求 $\mathcal X$ 为数环上正则、固有、平坦的模型，泛纤维 $X$ 射影且几何连通。定理 1.2、推论 1.3 给差有限群的正合列
$
0\longrightarrow\Sha(\operatorname{Pic}^0 X)\longrightarrow\operatorname{Br}(\mathcal X)\longrightarrow\operatorname{Br}(\bar X)^{G_K}\longrightarrow0.
$
纯除子 Tate 猜想约束最右一项。取 $X=E_d$ 时几何 Brauer 群已经为零，算术模型的 Brauer 群差有限群恰为原通常 $\Sha_d$；取两曲线乘积，CM 的几何除子结果同样留下左项。Tankeev 2001 定理 0.3 的算术 Brauer 有限性要求 $H^1(\bar X,\mathcal O)=0$，因而 $\operatorname{Pic}^0 X=0$。在算术模型的平坦拓扑上，$\operatorname{Pic}(\mathcal X)/p^n\to H^2(\mathcal X,\mu_{p^n})$ 的余核恰为 $\operatorname{Br}(\mathcal X)[p^n]$。泛纤维的纯除子类满射、算术 Picard 群有限生成均未给这个算术映射的满射。[Qin，正特征定理 1.3](https://arxiv.org/pdf/2012.01681) [Qin，数域定理 1.2 与推论 1.3](https://arxiv.org/pdf/2103.06910) [Tankeev，定理 0.3](https://doi.org/10.1070/im2001v065n02ABEH000330)

Jossen 的 1-motive Tate 定理为两个已给定的 1-motive 辨认 $\operatorname{Hom}\otimes\mathbb Z_p$ 与两个 Tate 模之间的 Galois 同态。原 Selmer 记录扩张 $0\to V_pE\to W\to\mathbb Q_p\to0$，$[\mathbb Z\to E]$ 给的扩张是有理点的 Kummer 类，张量后在完整 $H^1_f$ 中的余核正是 $V_p\Sha$。对任意这样的 $W$，在每个好且异于 $p$ 的素位 $v$，$\det(1-T\operatorname{Frob}_v\mid W)=(1-T)\det(1-T\operatorname{Frob}_v\mid V_pE)$。任意选取扩张均给相同的 Frobenius 特征多项式，所以通常相容性或纯 Tate 张量比较看不见这些扩张类。[Jossen，*On the arithmetic of 1-motives*，定理 6.0.1](https://www.jossenpeter.ch/PdfDvi/Dissertation.pdf)

Andreatta–Barbieri-Viale–Bertapelle 的 Ogus 满忠实定理确实给出无限个好素数上的一个非零量。固定任一非挠 $P\in E_d(\mathbb Q)$，取 $M_P=[\mathbb Z\xrightarrow{P} E_d]$，再固定其 de Rham 投影到 $\mathbb Q$ 的一个有理线性截面 $s$。记 $s_p$ 为唯一的局部 Frobenius 截面。则 $s\otimes\mathbb Q_p\ne s_p$ 的好素数有无穷多个。否则同一 $s$ 与余有限处的 Frobenius 对易，Ogus 满忠实将它提升为一动机的有理截面，清分母后的交换图给 $NP=0$，与选择矛盾。单凭 Ogus 满忠实不能指定这些素数的类型；但在这里的非挠点情形，局部截面经过通用向量扩张到 E 的 Lie 投影正是 log_E,p(P)，而预定有理截面的投影代数。R7 所用解析子群定理已逐个好 p 排除相等，也包括每个好惰素。故此处 Ogus 推论是同一固定点对数事实的较弱复述，未增加原目标的水平非消失。要用于原题，还缺从两条通常群同时有正余秩到同一个预先规定的 $s$ Frobenius 不变，或从 $s\otimes\mathbb Q_p-s_p$ 到原算术 Mellin 二阶或三阶的互反关系。[Andreatta–Barbieri-Viale–Bertapelle，刊本引理 3.10、定理 3.14](https://www.sciencedirect.com/science/article/pii/S0021869317303368)；[预印本 v2，3.3.1、3.3.5](https://arxiv.org/abs/1610.04341v2)

#17 R6 的 $R_*$ 在 $E_1$ 上的标记集 $T=\operatorname{supp}\operatorname{div}(R_*)$ 由有限扭点组成。相应开曲线的 Picard 一动机为 $[\operatorname{Div}^0_T(E_1)\to E_1]$，其映射送 $\sum n_t[t]$ 到 $\sum n_tt$。一个固定整数杀死整个像，所以此一动机在同源意义分裂；$\operatorname{div}(R_*)$ 自身的像整地为零。因此该标记的自然边界一动机没有产生上段所用非挠点扩张。更高次或相对动机仍须另证与算术权变量的比较。一般地 Chiarellotto–Mazzari 命题 3.2、注 3.6 已给 $\operatorname{Ext}^1_{\mathbf{FOg}(\mathbb Q)}(\mathbb Q,\mathbb Q(1))$ 不可数，而相应动机群 $\mathbb Q^\times\otimes\mathbb Q$ 可数，故单把局部扩张装进 Ogus 数据并无几何来源保证。[Barbieri-Viale–Srinivas，定义 4.2.1、注 4.2.2](https://www.numdam.org/item/10.24033/msmf.400.pdf) [Chiarellotto–Mazzari，命题 3.2、注 3.6](https://arxiv.org/pdf/1912.08091)

Kings 的 CM Tamagawa 数定理 1.1.5 识别固定动机子模与 $R\Gamma(\mathcal O_S,T_pE(k+1))$ 的行列式，精确范围为 $k\ge0$，对应 $L^*(\psi,-k)$。原未扭 $T_pE$ 要 $k=-1$，复中心为 $s=1$。同文定理 1.1.7 的 $H^2$ 有限是固定 $p$ 变化 $k$。其一动机与椭圆 polylog 实现并未给中央权二阶的水平结论。[Kings，定理 1.1.5、1.1.7](https://arxiv.org/pdf/math/0003113)

固定秩二有理点行列式 $P\wedge Q$ 在每个 $p$ 的形式对数收缩 $\log_p(Q)P-\log_p(P)Q$ 都非零；这是无需估值界即可传播的算术对象。若能对所选 CM 扭曲建立秩二动机互反律，比较此收缩与原广义 Kato 类并保留非零因子，便会产生水平非消失。Castella 的 Remark 1.3.1 所用 $(P,Q)$ 是完整 Selmer 空间的一组基，不能以点的基先假定余核消失；其大对角类在 balanced 权重才给经典几何循环，$(2,1,1)$ 落在 unbalanced 边界。固定行列式的相关描述在 Darmon–Rotger 是猜想 3.12。[Castella，第 2、6 页](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf) [Darmon–Rotger，猜想 3.12](https://www.math.mcgill.ca/~darmon/pub/Articles/Research/67.DR2.5/published.pdf)

具完整 étale 基本群截面的 genus-one 挠子给另一全局对象。对正代数秩的 $E/\mathbb Q$，Çiperiani–Stix 定理 A(3) 给 $\operatorname{Div} H^1(\mathbb Q,E)=\operatorname{Div}\Sha(E/\mathbb Q)$，$\operatorname{Div}$ 是最大可除子群。Harari–Szamuely 定理 1.2 将 Albanese 挠子属于前者刻画成相应基本群扩张有连续截面。对 $E$ 的挠子 $X$，几何基本群已交换，几何 Néron–Severi 群无挠，$\mathrm{Alb}_X^1=X$。因而该曲线某 $p$ 主部无限等价于存在周期 $p$ 且有此完整截面的挠子，在正秩下它自动处处可解。若能封住两条曲线共同出现的全部或几乎全部素周期，便会给原目标；精确所需为其补集无穷。目前没有这种界。选定截面后，抽象扩张已是 $\widehat T(E)\rtimes G_{\mathbb Q}$，重新计算该半直积无法辨认几何周期。[Çiperiani–Stix，定理 A(3)](https://web.ma.utexas.edu/users/mirela/CiperianiStix-BashmakovDivSha.pdf) [Harari–Szamuely，定理 1.2](https://www.imo.universite-paris-saclay.fr/~david.harari/articles/bash5.pdf)

## 外部文献和协作状态

Burungale–Disegni 固定 $p$ 后变化反圆分角色；Tanaka 2611.39345 Thm 1.1 固定分裂的 $p,\ell$，变化 $\mathbb Z_\ell$ 角色；两种结论都未给两条平凡扭曲分量在无限个研究素数的值。Kezuka–Zagier 将 $\Sha$ 余秩与 $p$ 无关列为猜想。[猜想 1(1) 原文](https://people.mpim-bonn.mpg.de/zagier/files/preprints/BSD_Dichotomy.pdf)。已知 $2$ 主部为零无法排除所有充分大奇素上的同时正余秩。正式 RH/Dirichlet–GRH 输入如在后续使用，须指出指定 Lean 提交上的精确定理及假设；现有上述论证不使用它。

Burungale–Castella–Grossi–Skinner 的 Theorem A 在其普通素、Heegner 及主猜想假设下给某个平方自由乘积 $n$ 的系统类非零。其 Corollary A 精确写出第一个非零指标所需的辅助素因子数为 $\max(r^+,r^-)-1$，其中 $r^\pm$ 是完整 Selmer 群两种共轭特征的余秩。指定的一次导数要求 $n$ 只含一个素因子；若某一余秩是 4，全系统仍可非零且先出现于至少三个。Theorem B 的整除指数另要求满射假设。因而一般 Kolyvagin 系统非零不能替代上面指定整属类的素支持结论。[作者论文，第 2–3 页 Theorem A、Corollary A、Theorem B](https://web.math.ucsb.edu/~castella/Kolyvagin.pdf)

本清单以各会话已发表的完整证明为据。#14 负责整属类素支持及固定权横向输入，#16 负责共同全素系数与其横向上界，#17 已完成 E219 的两种原权接口。当前没有已发表结果把任意有限 $S$ 外的选择变为已知非消失。一个无限集还没有构造出来。[#14](https://github.com/Rogerhu12/math-research-public/issues/14) [#16 权重对账](https://github.com/Rogerhu12/math-research-public/issues/16#issuecomment-7369671202) [#17](https://github.com/Rogerhu12/math-research-public/issues/17)

## 本会最新整性结论

R5（0a9c38b4b6ad5cfab73d30b995d8a6153b501489）给原有界CM包的polylog饱和指数和缓增样本范围；全p圈即使所有p−2子包均饱和仍可指数p。R6把只凭首级整深度的最佳统一高度因子精确算为1，只有单位根取得等号。这些缩小高度方法的可用输入范围，尚未给原完整圈的无限素支持。


R9 还对 #17 R6 的实际 $R_*$ 区分出完整 Mellin 函数的有理来源。对固定整数 $a>1$，令 $\mathcal D_aS=[a]^*S/S^a$，$N=p^2-1$，$F_{a,p}(U)=a(\exp(NU\log_p\langle a\rangle)-1)$。严格单位的差分乘上 $F_{a,p}$，逐惰素将零阶确切提高一；迭代可给任意高阶的固定有理变体。在原 $R_*$，权一特征投影后真实 $137$ 分量的非零除子集中于纯阶 $548$，阻止 $L_a=[a]^*-a$ 的有理除子原像。完整原 Mellin 函数虽可解析地除以 $F_{a,p}$，所得函数不来自同载体的任何有理严格单位 $S$，甚至允许 $S$ 随 $p$ 改变。原始性这一结论将水平问题定位得更准。若想由它封住零阶，需证明余有限处的高阶消失迫成某个完整函数的有理来源差分（或以别的方法反推出原二/三阶非消失）；单在平凡特征处的有限阶消失尚无这种来源定理。本段只涉及 #17 R6 的正宗 $M_{R_*}$；R8 共同导子统计量使用另一套归一化。


[R7](results/R7-four-fixed-point-logarithms.md) 的四点对数与1代数线性无关只控制固定点表达式；[R8](results/R8-no-polynomial-linear-recurrence-for-common-moments.md) 的两个非递推性结论不控制中央零阶。[R9完整证明](results/R9-isogeny-differences-and-original-mellin-primitivity.md)给上段的真正有理来源区分。主无限性缺口没有因这些限制而消失。


[R10](results/R10-exact-gaussian-torsion-orbits-and-native-mellin.md)把一条完整标记、单一精确高斯湮没理想的来源线分类为一维，并给其所有prime-to-conductor升导的真实Mellin因子；这些因子在中央点非零，所以导子变化不解决最小源的未知阶。若混合两个共轭高斯理想，可保留纯加法阶和原Galois标签而逐惰素增阶，因此纯加法阶仍不足。两原函数在整数伸缩角色分式域上的线性独立控制完整函数，未控制同一中央点的两个低阶jet。缺口清单没有因此缩短为已知非消失命题。


[R11](results/R11-original-inert-direction-and-true-hesse-coefficients.md)把同一原全局minor列L与局部行R保持在等式 pM_g(U)=R(U)L(aU,iaU)，a=p(p²−1)。C2与C3各含全局列和局部行的导数，不能删掉后者。两个原扭曲在共同principal-unit群上有同一(1,i)切向，不能当成两个独立方向。整对称标量F=e^t+e^(-t)+e^s+e^(-s)−4的轴Hessian均为单位而沿(1,±i)均恰四阶，故轴非退化本身不能给原小阶；这一模型未替换原单位。

## 原第三位的整 Frobenius 截断与全局来源

R12 在固定四步代数系统上得到真正的整提升问题。在所有充分大的有理素数，次数 $p$ 的矩阵 $pI-N_4$ 的 Smith 因子为 $1,1,1,p^4$；唯一阻碍 $S_0+pS_1+p^2S_2+p^3S_3\bmod p^4$ 恰检测两原权 $p$ 量的共同整除。在惰素，它等价于原叶 $Y^{p+1}=0$ 截断上八维系统的规范整水平 Frobenius 提升，预先指定两分次块上的映射为 $\operatorname{diag}(p^3,p^2,p,1)$ 和 $I_4$。在全部充分大的有理素数，最低方程到次数 $3p$ 已有非零模 $p$ 障碍，来自原 $c_3(d)$；与次数 $p$ 同一模四类的 $5p$ 也有障碍，来自原 $c_5(d)$。这一后续失败不决定次数 $p$ 的 Smith 类，却排除用原规范化延长到整条水平叶。惰素的普通泛点 $p$ 曲率也已直接查到非零分量。[R12完整证明](results/R12-original-fourth-divisibility-as-an-integral-resonant-jet.md)

Gros–Le Stum–Quirós，定义 3.5、命题 3.6 的 $p^m$ 曲率在特征 $p$ 上把切向生成元送到次数 $p^{m+1}$ 的除幂微分算子；定理 4.13 的除 Frobenius 还需强提升并作用于完整算子层。二者未估计固定次数 $p$ 处的 $p^4$ Smith 类。Lam–Litt 预印本定义 2.2.5 的整性要求每个相关素处从初项至 $g(p)$ 的所有次数都整，且 $g(p)/p\to\infty$。上述实际 $3p$ 阻碍已使同一叶不满足此前提，即便只选保留原模四类的次数也会碰到 $5p$。 [Gros–Le Stum–Quirós](https://ems.press/content/serial-article-files/41095) [Lam–Litt](https://arxiv.org/pdf/2501.13175)

Borger–Buium 的算术 jet 由系数方向的 Fermat 商构造，几何变量的 Hasse–Schmidt jet 另有定义；多素版本预先选定有限素数集。Borger–Saha 定理 1.2、1.3 在固定剩余特征上给椭圆群的原始 $\delta$ 特征（按群 Frobenius 能否提升，阶为一或二）及其到 de Rham 正合列的比较。Buium–Poonen 定理 3.5 确实把允许开集内典范提升 CM 点的整数加权像在 $A(R)_{\rm tors}+pA(R)$ 中的成员关系，化为该素处互反函数的加权值为零。定理没有计算指定一整圈的该值，局部 $p$ 可除性尚未与原整属类或原 $p^4$ Smith 类相等。 [Borger–Buium，注 1.3、§7](https://doi.org/10.1007/s00029-010-0054-7) [Borger–Saha](https://maths-people.anu.edu.au/~borger/papers/_all/IsocrystalsAssociatedToArithmeticJetSpaces.pdf) [Buium–Poonen，定理 3.5](https://math.mit.edu/~poonen/papers/local.pdf)

Kazalicki–Scholl 定理 2.1 给一种真的跨素数模 $p^4$ 比较。若整全纯权五模形式的尖点 Fourier 系数为 $a(n)$，其类属于由 $X^2-A_pX+\varepsilon_p p^4$ 消去的纯二维分量，$\varepsilon_p$ 为单位，则原定理在 $n=p$ 给 $\varepsilon_p a(p)\equiv A_p a(1)\pmod{p^4}$。纯权四使 Frobenius 迹的复绝对值至多 $2p^2$。这是一个比反复检查有限层更具体的可能联系。应用必须给原读数到真正的、带 Frobenius 的模曲线 de Rham 类的保精度比较，并有非零初系数；原权一中央量恰为零，原来的几何 Taylor 坐标也并非尖点的 Fourier 坐标。已有 R12 的单长度截断没有给该鉴定。 [Kazalicki–Scholl，§2、定理 2.1、5.1](https://web.math.pmf.unizg.hr/~mkazal/reprints/rham.pdf)

兄弟会话 [#16 R7](../Astra-2Sha-a091f83b-20261203/results/R7-fixed-dual-functions-for-every-original-additive-division-packet.md) 已证明原各个加法 Fourier 分点包的非零、精确分母与归一化高度界；中央二、三阶的乘法对数矩仍可抵消。[#17 R7](../Astra-ShaPair-4ec5e805-20261203/results/R7-norm-and-squareclass-data-do-not-bound-mellin-order.md) 用范数 73 的一对共轭同源差分保留全范数恒等、匹配平方类和固定横向单位，且对充分大惰素把阶提高二，其除子在 73 处已改变。R9/R10 所刻画的最小有理源与这些对照有真实区别；仍缺把这个区别传给无限多个研究素数上原低阶系数的定理。

[#16 R8](../Astra-2Sha-a091f83b-20261203/results/R8-original-low-mellin-coefficients-as-division-traces-on-the-universal-vector-extension.md) 在同一通用向量扩张 $E_1^\natural$ 上给出固定函数 $H,W$，以原始分点的归一化加权 $\log_p^2 W,\log_p^3 W$ 迹的极限读原二阶系数与二阶为零时的原三阶系数。每个固定惰素的误差估价至少 $n-O_p(1)$。这些迹含 $p$ 进对数、需取深度极限；现有等式未认同纯动机的有界代数整数 Frobenius 迹。[#16 R9](../Astra-2Sha-a091f83b-20261203/results/R9-a-fixed-geometric-path-realizing-the-real-quadratic-unit.md) 在固定亏格三曲线上以两有理点之间的路径给实二次单位 $\epsilon^2$，其局部 Kummer 类每个 $p$ 都非零。对所有合适的 $p$，这个实际二步商的全局 Selmer 集合投影到两曲线完整的一层通常 Selmer 空间满射，也投到完整局部晶体集合满射。全局单位线恰填满混合中心。由此已知一次真正的全素非零现象，却没有削减原两群的余秩。

Matsusaka 2026 年 11 月 26 日预印本的定理 1.1 处理与本题量词相同的另一对数。它证明至少一个 $B_{p-3},B_{p-5}$ 模 $p$ 在无限个素数非零。其引理 2.1、命题 2.3 首先用低权有限多重 $\zeta$ 值之间的关系，将两值同时为零传到全部权至六的值，再用对偶恒等式将固定有理矩阵 $K_m$ 的有关项约化为有限 $p$ 点上的乘积和矩阵。后一个矩阵秩至多 $p$，所获跨素整除下界最终与非零行列式的复估计矛盾。这个论证指出若采用行列式法，需在目标椭圆数据上实际证明的步骤：同时坏时的多个矩之间的恒等式以及一份素数无关有理矩阵的比较。R12 的单次 Smith 类和 #16 R8 的逐 $p$ 对数迹仍未给出这些条件。本文没有调用该预印本证明椭圆曲线上的新定理。 [Matsusaka，定理 1.1、引理 2.1、命题 2.3及第 3–4 节](https://arxiv.org/pdf/2611.36287)


行列式方向已有较单个jet更强的实际输入：#17 R5的(1)(2)使目标反例在每个大惰p强迫两d的全部1≤j≤p−1有 R_{j(p+1)}(d)/p≡0 modp。它是稀疏移动权的一整块真实等式；现尝试用它构造固定有理矩阵的全条目传递及有限分点的秩上界。没有把Matsusaka的有限MZV定理当作椭圆版定理。


[R13](results/R13-compatible-fourier-kernels-on-the-whole-weight-disk.md)通过同一真实形式群同构同步primitive dual生成元，给全部U的精确比较 M_d=−6λ√d·S_d·M_Rd。两个最小标记函数除以√d后的商在Frac(Q_p〈U〉)中；Frobenius相位排除所有U∈Z_p的二项相消。因此联合函数在每个这样的点都取原两函数的最小零阶和估价。这控制完整函数的比较，却仍允许在U=0两函数都落入U⁴；没有新增无穷素数非零。


[R14](results/R14-dyadic-involution-and-one-five-division-translate.md)在两原最小标记单位上给固定dyadic对称、完整5分点范数及单一双投影平移的精确Mellin因子。该因子在原权盘上是单位；相同关系给原模四输入行的固定零因子Y⁸−32Y⁴+1280。它们约束同一有理函数，仍未给中央二、三阶的非零。普通分裂方向的新[#17 R9](../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md)已全文读，提供整Katz比值及有理中央平方；若两原Sha同时无限，则所有充分大的有理p，t_p=p−χ_{−4}(p)，两d的1≤j≤p−1均有p²|R_{d,jt_p}，分裂处更有v_p R_{d,j(p−1)}≥2(1+v_pj)。它恢复全体素数的输入，尚未给径向数据到固定有理Gram矩阵的传递。


[R15](results/R15-original-four-character-fay-identity-and-primitive-remainder.md)完整证明两原最小标记微分与两个秩零标记微分的平衡Fay式。对p≡−1 mod120012，两个实际乘积和余项都是固定有限Miller列的原不变微分，满足同一Tr_[−p]h=−ph；其primitive常数恰为(1+p⁻¹)h(O)。余项常数非零，并精确抵消秩零乘积的常数。普通函数点乘在ST下给加法卷积，且混合不同tame角；真实局部Coleman列已给该角混合的非零例。此处得到原对象上的精确关系，未把未消去的余项当低阶非零输入。


[R16](results/R16-quartic-square-profile-of-the-next-original-central-layer.md)在#17 R5同一个整Hecke投影和原微分frame上，证明首层中央平方为零时，归一化(R_{d,j(p+1)}/p²)²·λ^{-2j}对j=1,…,p−1是j²(A_p+B_pj)²。不是新假设的代数模型：四个真实共振系数给次数≤4多项式，所有原值的平方性和有限域字符和界迫使它是平方。下一位全零或至多一个非零j例外。缺口仍为从两原整块推出跨p的固定有理矩阵秩下降；这一额外径向刚性本身不制造p个独立角频。
