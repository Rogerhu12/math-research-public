# 两条固定曲线的全局缺口

2026-12-03 07:50 UTC。通常局部条件指由各地 Mordell–Weil 群的 Kummer 像定义的条件。设 $d\in\{137,219\}$，$D_{d,p}=V_p\Sha(E_d/\mathbb Q)$。固定曲线的 $p$-Selmer 群有限，故 $\Sha[p^\infty]$ 是有限群与有限个 $\mathbb Q_p/\mathbb Z_p$ 的扩张，$D_{d,p}=0$ 等价于整个通常 $p$ 主部有限。

## 完成标准

对每个有限素数集 $S$，找到 $p\notin S$ 使
$$
\min\{\dim_{\mathbb Q_p}D_{137,p},\dim_{\mathbb Q_p}D_{219,p}\}=0.
$$
正密度、指定曲线、指定分解型、$p$ 主部为零和固定控制深度均非必需。取得无限并集后，两曲线中自然有固定一条在无限多个 $p$ 满足结论。现有证明没有排除以下情形：某个有限集外，两曲线的通常群一直同时有正余秩。

## 反设在所有充分大有理素数上给出的算术信息

令 $t_p=p-\chi_{-4}(p)$。它等于高斯范数一代数环面在 $\mathbf F_p$ 上的点数。固定 $(d,b,\lambda)=(137,1,137),(219,3,73)$。在下列匹配权，$R_{d,m}$ 是有理中央根，任意选取符号，规范满足
$$
 R_{d,m}^2=\lambda^{m+1/2}\,
 \frac{L(\bar\psi_d^{\,2m+1},m+1)}
      {L(\bar\psi_b^{\,2m+1},m+1)}.
$$
若目标失败，则对每个充分大的有理素数、两条曲线以及 $1\le j\le p-1$，同时有
$$
 v_p R_{d,jt_p}\ \ge 2.
$$
这个共同结论使用两个不同的局部证明。

- 在惰素，$t_p=p+1$。首个原分点行所读的非零首位足以使原通常主部为零。#17 R4、R5 的整平方及短块刚性给 $(R_{d,jt_p}/p)^2\equiv j^2\lambda^{2j-2}(R_{d,t_p}/p)^2\bmod p$，覆盖 $1\le j\le p-1$。在相应的非零中央分母及固定有限坏素以外使用公式。[#17 R4](../Astra-ShaPair-4ec5e805-20261203/results/R4-e219-e3-matched-central-squareclasses-and-original-row.md) [#17 R5](../Astra-ShaPair-4ec5e805-20261203/results/R5-all-short-central-weights-determine-one-square.md)
- 在分裂素，$t_p=p-1$。#17 R9 的原导子 Katz 商 $A_{d,p}(T)\in\mathbb Z_p[[T]]$ 在 $T_m=(1+p)^m-1$ 插值同一平方乘明确 Euler 单位平方。其零阶 $e_d$ 为偶数并至少为二，且 $e_d=2$ 当且仅当该通常主部有限。因此反设给出对**所有**正整数 $j$ 的强估计 $v_pR_{d,j(p-1)}\ge2(1+v_pj)$。此处使用共同 CM 周期与同一反圆分坐标。已刊的非分裂 Katz 插值在 Andreatta–Iovita 命题 5.9 取正的 $p$-幂导子，并无原素于 $p$ 的这组中央根，不能由此延长惰素短块。[#17 R9，e6f0161](../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md) [Andreatta–Iovita，命题 5.9](https://ems.press/content/serial-article-files/48931)

## 有限节点行列式路线

Matsusaka 预印本定理 1.1 证明 $B_{p-3}$、$B_{p-5}$ 至少一个模 $p$ 非零的素数有无穷多个。引理 2.1 将两值同时为零传到正权至六的所有有限多重 $\zeta$ 值，命题 2.3 用有限对偶恒等式把固定有理矩阵 $K_m$ 约化到有限节点求和矩阵，在覆盖的 $i+j\le p-2$ 区域得到所需条目比较。有限节点比较矩阵的秩至多 $p$。当 $m=4\cdot17^r$ 时，独立的整约化给 $\det K_m\ne0$。全体素数施加的估值下界为 $-(133/4+o(1))m^2$，复估计上界为 $-(24\log4+o(1))m^2$。常数差很小，只使用一半素数或更换分母时须重算。这里使用其证明结构，未把 Bernoulli 结论用于椭圆中央根。[Matsusaka，定理 1.1、引理 2.1、命题 2.3 和 §§3–4](https://arxiv.org/pdf/2611.36287)

本题的径向整块已经覆盖全体充分大有理素数，但 $jt_p$ 只给权的一个同余类。在范数一环面的有限群上，每一个 $jt_p$ 次幂都恒等于 $1$。知道其所有径向读数，不能单靠离散 Fourier 反演恢复各角向残余类，更不能把点数本身作为一份节点求积恒等式。若走行列式路线，须给出同一份固定有理矩阵及以下实际比较。

1. R17/R18已取得全体大素数的无条件全条目比较：固定[t^n]F/(BU)在2(n+M)<p²−1−M、M=p−χ_{−4}(p)时等于真实M节点求积，权为−χ_{−4}(p)(1−z_C)，差属于pO_K。两原twist的节点经t=a³s逐点同一，原微分乘子已对齐。这补上可用的共同有限节点来源，但它对任何整F成立。仍须在反设下，让所用行列指标区间中的条目，与在指定有限节点上计算的形如 $\sum_{x}h_{p}(x)u_{i,p}(x)v_{j,p}(x)$ 的配对同余。须写清分母、模幂与涵盖的条目。只对 $i+j\equiv0\bmod t_p$ 的径向测量不够。
2. 对真正约化后的节点数或矩阵秩给恰当上界，包括秩损失如何提升到行列式估值。若使用分点列及二、三阶矩的迹极限，需证明有限层替代后在目标精度可控，且矩阵确由同一节点集因式分解。
3. 对**同一**固定有理行列式证明无穷个参数上的特征零非零、分母上界、复绝对值上界以及跨素数的总增益。普通与惰素的原周期、Euler 因子和相应素数密度要在这些不等式中保留。用另一条权列的非零、一个有限层或数值的低秩无法替代。

## 已接通的算术比较与现存的水平问题

1. 对充分大惰素及 $B\ge1$，母题 E137 的整比较与 #17 新得的 E219 整比较现在都已接通。它们使用权 $k=1+(p^2-1)p^{B-1}$ 的原最高临界值。写 $A_{d,B}$ 为相应完整读数，则 $v_p(A_{d,B})\ge 2B+\log_p|\Sha_d[p^B]|$。惰素的共同完整导子可在 $\mathbb Z_{p^2}$ 内无抵消地读出两个原值估价之最小值，补入固定 Euler 因子时核查的三个范数为 $16,80,116$。该路线只须对每个有限 $S$，取某个惰 $p\notin S$ 和允许依赖 $p$ 的 $B$，使这个最小值小于 $4B$。两个局部比较已证；横向的严格上界仍待证明。[#17 R2，c80fb57](../Astra-ShaPair-4ec5e805-20261203/results/R2-e219-integral-usual-selmer-bound-at-every-depth.md)

2. #16 R4 把同一固定级数的指定系数与两条曲线**权 $p$** 的 $c_p^+(d)=(\Omega_d^+)^{-p}L(\bar\psi_d^p,p)$ 共同整除联系起来，对所有充分大的有理素数都成立。取第三位时，它测试两值是否同时被 $p^4$ 整除。对分裂素，CLS 的通常群结论对选中的任一曲线适用。惰素方面，母题已经给 E137 的权 $p$ 不等式 $v_pc_p^+(137)\ge\dim_{\mathbb F_p}\operatorname{Sel}_p(E_{137}/\mathbb Q)$；现 #17 R3 已在 E219 本身的共轭权 $p$ 分支直接取得同一估值不等式。故选中哪条曲线都可以收回原通常群；惰素上若估值至多 3，余秩偶性与有限商的 Cassels–Tate 交替配对还给整个 $p$ 主部为零。上项 #17 R2 在 $B=1$ 给权 $p^2$，此处独立评价权 $p$。因此原目标若失败，同一固定级数第三位的指定系数在所有充分大的有理素数处都被 $p$ 整除。仍未证明无限多个 $p$ 的该系数突破整除。Herblot 定义 3.5 按 $[K_v:\mathbb Q_p]\log p/(p-1)$ 加权；所有高斯惰素在此占 $1/2$，在高斯素理想的通常 Dirichlet 密度中为零。命题 3.6 须在指定叶状结构上有实际 $p$ 曲率消失，定理 6.1 另有解析条件。[Herblot，定义 3.5、命题 3.6、定理 6.1](https://webusers.imj-prg.fr/~mathilde.herblot/publi/SL.pdf) [#17 R3，42f36bc](../Astra-ShaPair-4ec5e805-20261203/results/R3-e219-weight-p-highest-critical-value-bounds-usual-selmer.md) [#16 R4，a92c52d](../Astra-2Sha-a091f83b-20261203/results/R4-all-prime-third-digit-from-the-same-series.md) [母题 E137 权 $p$ 原证明](../../rank2-sha-infinitely-many-p/results/R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md)

3. #14 R1 的 E219 固定权四中央值非零，原始整数 plus 模符号为 $8\bmod3$，完整平滑仍含 $n_0^2-n_0$ 的 3 因子。#17 R1 给四个移动中央值的余有限特征零非消失，两者尚无随 $p$ 的估价上界。[#14 R1，f642e76](results/R1-E219-fixed-transverse-nonvanishing.md) [#17 R1，1ecbd4f](../Astra-ShaPair-4ec5e805-20261203/results/R1-greenberg-nonvanishing-of-the-four-fixed-central-values.md)

#17 R6 另构造固定 $L$ 上的一条有理函数 $R_*$，对所有充分大惰 $p$ 为真正范数不变的 Coleman 单位。其原分支上 Mellin 零阶精确等于两个原零阶的最小值；零阶至多三就给至少一个通常群有限。这个充分条件允许二阶或三阶系数在特征零非零而其首位模 $p$ 为零。固定有理函数的范数恒等、非恒定性或局部矩空间有限维度均未给无限多个 $p$ 的三阶上界。尚须独立证明小阶特化，不能仅引用 $R_*$ 的存在。[#17 R6，119d063](../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md)

4. #16 R2 已覆盖普通和超奇异两类素数：在共同 CM 除点域的两种符号上读归一化类群 Hom 长度，误差有界且与深度无关；某层小于 $3h$ 恰好检测该曲线整个通常主部有限。#14 已发表的 R2 的共同完整 $p^n$ 除点域精确商着眼于两个原通常群的全部初等因子。其类数下界为
$$
 v_ph(L_n)\ge 4n+2\log_p\left(|\Sha_{137}[p^n]|\;|\Sha_{219}[p^n]|\right).
$$
这两种描述均尚缺某种真正的横向上界。特别，对固定 $p$ 反复增加 $n$，不能用单调下界推得目标投影小。另一对秩零扭曲在其他特征块中；常规对偶保留相应二次特征，故秩零块的结果还不能界定任一目标块。[#14 R2，185a3a5](results/R2-full-torsion-classgroup-quotient-at-every-depth.md) [#16 R2，f3dad4f](../Astra-2Sha-a091f83b-20261203/results/R2-two-signs-at-all-depths-detect-usual-sha.md)

5. 在 $\mathbb Q(i,\sqrt{137},\sqrt{219})$ 上作共同 CM 模型的四个原有理点，其全部 $p$ 位形式对数像恰有两维。对好普通 $p$，取 Galois 等变的 Hodge 分裂，由全局 idèle 类加性特征所得的高度限制在这四个原有理点上，都是同一圆分高度的数乘，混合项为零。实二次特征 $\chi_{137}\chi_{219}$ 按范数降至 $\mathbb Q(\sqrt{30003})$，基本单位的 $p$ 对数占满反变一维，从而没有提供混合项的全局 idèle 特征。每曲线严格 Selmer 空间模去一维已知点核后仍是 $D_{d,p}$。允许 $[i]$ 旋转会出现反圆分方向；已查特征族非消失、特殊高度非零与有条件的高度公式均未给任一原曲线在无限多个素数的广义 Kato 类非零。Castella 的每素判据因此仍留水平输入。

## 母题的整属类与当前优先方向

设 $I=\mathbb Q(i)$，$D=\mathbb Q(\sqrt{-959})$，$q$ 为在两域都惰的允许辅助素数，$C=\langle\sigma\rangle$ 为阶 $q+1$ 的环类域方向。在母题指定的 $X=X_0(32)$ 与环类域 $H_q$ 上，置 $K_q=\ker(N\colon X(H_q)\to X(H))$。完整属迹给
$$
 Y_q=2(1-c)\sum_a\gamma(a)x_{a,q},\qquad
 \alpha_q=Y_q\bmod(\sigma-1)K_q,\qquad
 \operatorname{ord}(\alpha_q)\mid q+1.
$$
排除母题指定的固定有限例外，若 $p^j\Vert q+1$ 且 $b=v_p(\operatorname{ord}\alpha_q)>0$，则 $p^{j-b}\Sha(E_{137}/\mathbb Q)[p^\infty]=0$。因此只须这些实际整阶的素因子之并无穷。在给定有限 $S$ 后，可从一个允许的 $q_0$ 起固定 $q+1$ 在所有 $s\in S$ 的赋值，使其 $S$ 部分同为 $M_S=(q_0+1)_S$。在这个级数上找到一个 $M_S\alpha_q\ne0$ 即足够。此处尚未证明指定商中有这种非零。该表述允许不预选 $p$，也允许部分 $p$ 次幂损失。[母题统一整阶](../../rank2-sha-infinitely-many-p/results/R1082-one-integral-order-for-all-primes-of-the-original-elliptic-derivative.md) [母题部分整阶的通常群指数](../../rank2-sha-infinitely-many-p/results/R1082-partial-integral-order-bounds-the-usual-sha-exponent.md)

母题另一条 Cartan–Heegner 结果使用 **$K=\mathbb Q(\sqrt{-7})$**，变化的是高斯环类角色 $\eta$ 及相应的模形式 $g_\eta$。它给 136 个标记上的原属 Heegner 点在某些大阶 $\eta$ 中非挠。要用于上项，必须提供到 **$D=\mathbb Q(\sqrt{-959})$** 的 $\alpha_q$ 整商的映射、整饱和及非整除信息；单纯特征零高度为正给不出它们。#14 R3 已证明父属点在原整群中为零，且子层原整类在辅助 $q$ 处的所有深度局部化为零。故优先寻找全局整点格、其他地方的精确检出或整余核的界，不继续加深同一 $q$ 进局部测试。[另一属构造的原文](../../rank2-sha-infinitely-many-p/results/R1082-the-original-137-genus-cartan-heegner-point-at-large-gaussian-orders.md) [#14 R3，ea06557](results/R3-original-genus-class-is-locally-zero-at-q.md)

#14 R4 还在实际同一曲线和环类域中给出 $L_\sigma Y=(\sigma+\sigma^{-1}-2)Y$，完整保持原复特征支撑、稳定子与高度上界量级，却在整商中为零。因而需要能区分指定 $Y$ 与此邻点的算术输入。[#14 R4，85b9c75](results/R4-height-and-angular-inputs-do-not-detect-the-first-integral-class.md)

R5（0a9c38b4b6ad5cfab73d30b995d8a6153b501489）给原有界CM包的polylog饱和指数和缓增样本范围；全p圈即使所有p−2子包均饱和仍可指数p。R6把只凭首级整深度的最佳统一高度因子精确算为1，只有单位根取得等号。这些缩小高度方法的可用输入范围，尚未给原完整圈的无限素支持。

## 已核的全局几何与互反律

Qin 在正特征函数域的定理 1.3 把一个素数的有限性传到其他素数。在数域，正则、固有、平坦算术模型的 Brauer 比较仅给差有限群的正合列
$$0\longrightarrow\Sha(\operatorname{Pic}^0 X)\longrightarrow\operatorname{Br}(\mathcal X)\longrightarrow\operatorname{Br}(\bar X)^{G_K}\longrightarrow0.$$
对 $X=E_d$ 右项已为零，通常 $\Sha$ 仍在左项。对乘积，CM 的几何除子比较同样留下左项。Tankeev 定理 0.3 要求 $H^1(\bar X,\mathcal O)=0$。#16 R5 在固定 Kummer 曲面上对几何 Brauer 商给精确上界，同时定位原通常群在反变代数 Brauer 中。[Qin，正特征定理 1.3](https://arxiv.org/pdf/2012.01681) [Qin，数域定理 1.2、推论 1.3](https://arxiv.org/pdf/2103.06910) [Tankeev，定理 0.3](https://doi.org/10.1070/im2001v065n02ABEH000330) [#16 R5](../Astra-2Sha-a091f83b-20261203/results/R5-fixed-kummer-brauer-and-original-usual-groups.md)

Jossen 一动机 Tate 定理识别已给两动机之间的 $\operatorname{Hom}$；原问题中的 $H^1_f$ 则包括所有有局部条件的扩张，两有理点给出的 Kummer 子空间余核恰为 $V_p\Sha$。任意扩张 $0\to V_pE\to W\to\mathbb Q_p\to0$ 的好处 Frobenius 特征多项式等于两个分次块的乘积，不能检测扩张类。扭点标记开曲线的 Picard 一动机边界 $\operatorname{Div}^0_T(E_1)\to E_1$ 像被固定整数杀死，所给 $\operatorname{div}(R_*)$ 自身的像为零。Chiarellotto–Mazzari 已给 Ogus 局部扩张多于动机扩张的例子。[Jossen，定理 6.0.1](https://www.jossenpeter.ch/PdfDvi/Dissertation.pdf) [Barbieri-Viale–Srinivas，§4.2](https://www.numdam.org/item/10.24033/msmf.400.pdf) [Chiarellotto–Mazzari，命题 3.2、注 3.6](https://arxiv.org/pdf/1912.08091)

对非挠 $P\in E_d(\mathbb Q)$，Ogus 满忠实说明 $[\mathbb Z\xrightarrow P E_d]$ 的任一固定有理 de Rham 截面必在无限多处不同于局部 Frobenius 截面，否则清分母提升出 $NP=0$。局部截面投影到 $\operatorname{Lie} E$ 的坐标正是 $\log_{E,p}(P)$，预定截面的投影代数，所以 #14 R7 的解析子群定理已逐个好 $p$ 排除相等。无从得出原 Mellin 二、三阶非零。[刊本，引理 3.10、定理 3.14](https://www.sciencedirect.com/science/article/pii/S0021869317303368) [预印本 v2，引理 3.3.1、定理 3.3.5](https://arxiv.org/abs/1610.04341v2)

Kings 的 CM Tamagawa 数定理 1.1.5 要求系数 $T_pE(k+1)$ 的 $k\ge0$，原未扭中央系数须 $k=-1$。定理 1.1.7 固定 $p$、变化 $k$。对秩二点 $P,Q$，$\log_p(Q)P-\log_p(P)Q$ 每个 $p$ 都非零。Castella 注 1.3.1 所取 $(P,Q)$ 却是完整 Selmer 空间之基，且 $(2,1,1)$ 位于 unbalanced 权。Darmon–Rotger 关于固定点行列式的比较为猜想 3.12。Burungale–Disegni 固定 $p$ 变反圆分角，Tanaka 的定理 1.1 固定分裂 $p,\ell$ 变化 $\mathbb Z_\ell$ 角色，均未传到原平凡特化的无限研究素数。Kezuka–Zagier 猜想 1(1) 的 $\Sha$ 余秩与 $p$ 无关不能用作定理。[Kings，定理 1.1.5、1.1.7](https://arxiv.org/pdf/math/0003113) [Castella](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf) [Darmon–Rotger，猜想 3.12](https://www.math.mcgill.ca/~darmon/pub/Articles/Research/67.DR2.5/published.pdf) [Tanaka](https://arxiv.org/abs/2611.39345) [Kezuka–Zagier](https://people.mpim-bonn.mpg.de/zagier/files/preprints/BSD_Dichotomy.pdf)

正代数秩时，Çiperiani–Stix 定理 A(3) 与 Harari–Szamuely 定理 1.2 识别每个无限主部对应的具完整 étale 基本群截面的周期 $p$ 挠子。其抽象半直积在选定截面后相同。所需是这类挠子在两条曲线同时出现的素周期有无穷补集。[Çiperiani–Stix](https://web.ma.utexas.edu/users/mirela/CiperianiStix-BashmakovDivSha.pdf) [Harari–Szamuely](https://www.imo.universite-paris-saclay.fr/~david.harari/articles/bash5.pdf)

Burungale–Castella–Grossi–Skinner 定理 A 的系统类指标为某个平方自由 $n$；推论 A 的首个非零指标的素因子数为 $\max(r^+,r^-)-1$，$r^\pm$ 是完整 Selmer 余秩。它不保证指定的一次导数。[BCGS，定理 A、推论 A](https://web.math.ucsb.edu/~castella/Kolyvagin.pdf)

## 原单位、低阶矩与整 Frobenius

对 $a>1$，$[a]^*S/S^a$ 的 Mellin 函数乘上 $a(\exp((p^2-1)U\log_p\langle a\rangle)-1)$，中央阶增加一。#14 R9 用 $R_*$ 权一投影中纯阶 $548$ 的非零除子排除任一整数差分来源；逐 $p$ 允许选择有理 strict 单位也不能在同一载体实现其解析商。要应用这个原始性，仍须证明余有限处高阶强迫某个有理来源差分。

[R7](results/R7-four-fixed-point-logarithms.md) 的四点对数与1代数线性无关只控制固定点表达式；[R8](results/R8-no-polynomial-linear-recurrence-for-common-moments.md) 的两个非递推性结论不控制中央零阶。[R9完整证明](results/R9-isogeny-differences-and-original-mellin-primitivity.md)给上段的真正有理来源区分。主无限性缺口没有因这些限制而消失。

[R10](results/R10-exact-gaussian-torsion-orbits-and-native-mellin.md)把一条完整标记、单一精确高斯湮没理想的来源线分类为一维，并给其所有prime-to-conductor升导的真实Mellin因子；这些因子在中央点非零，所以导子变化不解决最小源的未知阶。若混合两个共轭高斯理想，可保留纯加法阶和原Galois标签而逐惰素增阶，因此纯加法阶仍不足。两原函数在整数伸缩角色分式域上的线性独立控制完整函数，未控制同一中央点的两个低阶jet。缺口清单没有因此缩短为已知非消失命题。

[R11](results/R11-original-inert-direction-and-true-hesse-coefficients.md)把同一原全局minor列L与局部行R保持在等式 pM_g(U)=R(U)L(aU,iaU)，a=p(p²−1)。C2与C3各含全局列和局部行的导数，不能删掉后者。两个原扭曲在共同principal-unit群上有同一(1,i)切向，不能当成两个独立方向。整对称标量F=e^t+e^(-t)+e^s+e^(-s)−4的轴Hessian均为单位而沿(1,±i)均恰四阶，故轴非退化本身不能给原小阶；这一模型未替换原单位。

[R13](results/R13-compatible-fourier-kernels-on-the-whole-weight-disk.md)通过同一真实形式群同构同步primitive dual生成元，给全部U的精确比较 M_d=−6λ√d·S_d·M_Rd。两个最小标记函数除以√d后的商在Frac(Q_p〈U〉)中；Frobenius相位排除所有U∈Z_p的二项相消。因此联合函数在每个这样的点都取原两函数的最小零阶和估价。这控制完整函数的比较，却仍允许在U=0两函数都落入U⁴；没有新增无穷素数非零。

[R14](results/R14-dyadic-involution-and-one-five-division-translate.md)在两原最小标记单位上给固定dyadic对称、完整5分点范数及单一双投影平移的精确Mellin因子。该因子在原权盘上是单位；相同关系给原模四输入行的固定零因子Y⁸−32Y⁴+1280。它们约束同一有理函数，仍未给中央二、三阶的非零。

[R15](results/R15-original-four-character-fay-identity-and-primitive-remainder.md)完整证明两原最小标记微分与两个秩零标记微分的平衡Fay式。对p≡−1 mod120012，两个实际乘积和余项都是固定有限Miller列的原不变微分，满足同一Tr_[−p]h=−ph；其primitive常数恰为(1+p⁻¹)h(O)。余项常数非零，并精确抵消秩零乘积的常数。普通函数点乘在ST下给加法卷积，且混合不同tame角；真实局部Coleman列已给该角混合的非零例。此处得到原对象上的精确关系，未把未消去的余项当低阶非零输入。

#16 R7 的原加法 Fourier 分点包逐包非零。#17 R7 的范数 $73$ 共轭同源差分保留全范数、匹配平方类与横向单位，能将中央阶提高二，同时改变原除子。两条结果共同界定最低阶算术矩所需的数据。[#16 R7](../Astra-2Sha-a091f83b-20261203/results/R7-fixed-dual-functions-for-every-original-additive-division-packet.md) [#17 R7](../Astra-ShaPair-4ec5e805-20261203/results/R7-norm-and-squareclass-data-do-not-bound-mellin-order.md)

[#16 R8](../Astra-2Sha-a091f83b-20261203/results/R8-original-low-mellin-coefficients-as-division-traces-on-the-universal-vector-extension.md) 和 [#16 R10](../Astra-2Sha-a091f83b-20261203/results/R10-one-universal-second-kind-logarithm-for-the-original-two-arithmetic-moments.md) 已在固定 $E_1^\natural$ 上给原二、三阶的全标记迹极限。R10 用同一第二类核 $Q$，满足 $dQ=-x\omega$，在分点上 $Q(P)=E_1^*(P)$。Bannai–Kobayashi–Yasuda 推论 3.8 给原迹的换核，用 $\log_p L_E(t(P)^p)$ 的平方或立方，后者在二阶为零时适用。内层椭圆对数逐点非零，带原标记 $H(P)$ 的二、三阶轨道和及其极限尚无非零定理。#17 R8 证明若在交换代数群上将**整个** tame 投影写为局部群同态拉回的有理函数，最小群维数为 $\varphi(p^2-1)/2$；它不限制上述低阶迹。[#17 R8](../Astra-ShaPair-4ec5e805-20261203/results/R8-minimum-algebraic-group-dimension-of-the-full-tame-function.md)

固定亏格三曲线的两有理点路径给实二次单位 $\epsilon^2$，局部 Kummer 类每个 $p$ 非零。原两步全局 Selmer 集投影到两曲线全部一层通常 $H^1_f$ 满射，到局部晶体集合也满射。全局实二次单位线填满局部混合中心。这条全素非零保存了可能的原 $\Sha$ 可除部分。[#16 R9](../Astra-2Sha-a091f83b-20261203/results/R9-a-fixed-geometric-path-realizing-the-real-quadratic-unit.md)

R12 在固定四步代数系统上得到真正的整提升问题。在所有充分大的有理素数，次数 $p$ 的矩阵 $pI-N_4$ 的 Smith 因子为 $1,1,1,p^4$；唯一阻碍 $S_0+pS_1+p^2S_2+p^3S_3\bmod p^4$ 恰检测两原权 $p$ 量的共同整除。在惰素，它等价于原叶 $Y^{p+1}=0$ 截断上八维系统的规范整水平 Frobenius 提升，预先指定两分次块上的映射为 $\operatorname{diag}(p^3,p^2,p,1)$ 和 $I_4$。在全部充分大的有理素数，最低方程到次数 $3p$ 已有非零模 $p$ 障碍，来自原 $c_3(d)$；与次数 $p$ 同一模四类的 $5p$ 也有障碍，来自原 $c_5(d)$。这一后续失败不决定次数 $p$ 的 Smith 类，却排除用原规范化延长到整条水平叶。惰素的普通泛点 $p$ 曲率也已直接查到非零分量。[R12完整证明](results/R12-original-fourth-divisibility-as-an-integral-resonant-jet.md)

Gros–Le Stum–Quirós 的 $p^m$ 曲率是特征 $p$ 的次数 $p^{m+1}$ 算子。Lam–Litt 定义 2.2.5 须整到 $g(p)$ 且 $g(p)/p\to\infty$，与底行的实际 $3p$ 障碍不容。[Gros–Le Stum–Quirós](https://ems.press/content/serial-article-files/41095) [Lam–Litt](https://arxiv.org/pdf/2501.13175)

算术 jet 的 Fermat 商与几何 Hasse jet 分属不同微分方向。Borger–Saha 的原始 $\delta$ 特征阶一或二；Buium–Poonen 定理 3.5 在固定 $p$ 以允许的 CM 典范提升点辨认 $A(R)_{\rm tors}+pA(R)$。均未比对原次数 $p$ 的 Smith 类或整属余核。[Borger–Buium，注 1.3、§7](https://doi.org/10.1007/s00029-010-0054-7) [Borger–Saha](https://maths-people.anu.edu.au/~borger/papers/_all/IsocrystalsAssociatedToArithmeticJetSpaces.pdf) [Buium–Poonen，定理 3.5](https://math.mit.edu/~poonen/papers/local.pdf)

Kazalicki–Scholl 定理 2.1、5.1 对整全纯权五尖点 Fourier 系数及消去类的纯二维特征多项式 $X^2-A_pX+\varepsilon_pp^4$ 给 $\varepsilon_p a(p)\equiv A_pa(1)\bmod p^4$，且 $|A_p|\le 2p^2$。本处 $a(1)$ 原中央量为零，原 Taylor 坐标并非尖点 Fourier 坐标，未给相应全局模曲线 de Rham 类。[Kazalicki–Scholl，§2、定理 2.1、5.1](https://web.math.pmf.unizg.hr/~mkazal/reprints/rham.pdf)

## 协作状态

截至已在三个会话结果索引取到的正文，#14 R15 已发表，提交 8bf9fabcb2f8be6b812ed42542deb028981aac12。本会话R16、R17也已登记完整证明，分别给真实下一位四次平方形和原period节点的逐条目求积。#16 负责固定级数及真实迹，#17 已完成两原局部权比较和普通 Katz 商。尚无满足完成标准的无限素数集合。当前行列式路线的未付步骤见文首，独立的全局整属类路线仍需突破实际商中的素支持。现有证明不使用 RH 或 Dirichlet–GRH。[#14](https://github.com/Rogerhu12/math-research-public/issues/14) [#16](https://github.com/Rogerhu12/math-research-public/issues/16) [#17](https://github.com/Rogerhu12/math-research-public/issues/17)


[R16](results/R16-quartic-square-profile-of-the-next-original-central-layer.md)保持同一真实Hecke积分投影，证明若首位中央平方零，则下一位归一平方为j²(A_p+B_pj)²，1≤j≤p−1；不能当作p个独立角条件。[R17](results/R17-actual-first-division-period-roots-and-entrywise-quadrature.md)使用真实fine marking的Hecke固定点把全部原惰素p线商识别为B的首圈全部简单零点；外环Gauss估值给逐条目求积，精确Wronskian给权(1−z_C)U_C。原λ_C=L t_CU_C、L为单位且剩余−D，故实际Fourier行的附加角因子为t_C/((1−z_C)s_C)。这个因子高位不能忽略。求积为无条件命题，目标的横向无限性尚未得到。


[R18](results/R18-one-fixed-quadrature-on-the-same-nodes-at-all-primes.md)将无条件逐条目公式扩展到普通分裂素的p−1条非坐标线。它们在共同实际étale商的fine chart上是U的首圈全部简单零点；互补period在外环为单位。故两类p统一用1/(BU)、同一代数权，且t=a³s使两条坏曲线和两条参考曲线真的共用节点。全局应用须固定有限标记共轭并证明相应det非零，再取域范数；未凭节点数得到主无限性。


[R19](results/R19-mixed-miller-vector-with-a-nonzero-original-rank-zero-projection.md)在固定共同tame域中实际构造混合Miller列，使函数因子上的χ30003投影等于非零固定代数倍的原最小秩零列。g=f137 f219/f1²在D-primitive轨不全零，有限Vandermonde给一个固定偶次非零矩；分离各同源逆像极点后可保持simple poles与完整范数。此处没有丢掉角色投影：所得非零primitive常数由补投影在原点抵消。混合运算含普通傅里叶点乘和除法，尚未把两原Mellin的高阶条件传入该投影，因此主缺口不因这个非零固定源消失。


[除Frobenius及5p窗口笔记](notes/divided-frobenius-and-the-fifth-multiple-window.md)区别于R12预定整A₀：最低log层除以p的Dwork校正可整，但保dZ/Z的真正形式Frobenius及原函数在更高次数失整，已给首项。原L₃在固定n≡p mod4分量整到5p−1恰等于原c_p∈p⁴；在此条件下5p系数估值精确−4。不能将这个有限窗口升级为g(p)/p→∞的整性。


[R20](results/R20-fixed-hecke-hankel-transfer-and-unscaled-determinant-bound.md)给固定α、n、m的真实Hecke-Hankel全条目传递。原H对应的一个DFT秩一项估值至少v(H)−⌊n/M⌋；M|n时精确相等。利用每个惯性分量的整格直接得v_p det≥m−n+min(⌊n/M⌋,v_pH−1)，无需假设原条目整。相较秩二已有v(H)≥2，坏行v(H)≥4在该下界只多一或两位，所有相关素数总额外log增益为O(n)。这已支付一个真实条件矩阵的分母，但未达到标准m²矛盾；后续须扩大实际条件传递或使用不同全局估计。


[R21](results/R21-positive-period-gram-and-original-truncation-determinants.md)在同一超几何BU核上证明g(z)=1−1/(BU)为Pick函数，其正矩测度有无限支持且总质量23/54。因此所有裸Hankel都严格正，有D_m≤(23/54)^m4^{−(m−1)²}。更具体，对任何固定原标记germ F首项f_rt^r，取P_i为真实截断至r+i，则固定系数矩阵−[t^{i+j+2r+2}]P_i·barP_j/(BU)的det**精确**等于(f_r barf_r)^m倍的同一对称裸核det；高Taylor系数由三角基变换完全消去。原两germ的r=1非零已登记，故此族非零与复界均已支付。欠缺的是将两坏块传入这些精确截断条目，并控制丢掉的尾项；不能把R20另一份矩阵的局部界挪来直接使用。


[R22](results/R22-all-original-angular-sectors-and-divided-derivative-congruences.md)不再只取中央角：同一真实整Hecke投影逐个r给p^jκ_{jM+r}首位，惰素为c^j·binom(r+j,j)κ_r，分裂为(−c)^j·binom(r,j)κ_r，0≤r<M、j<p。惰素a_n=n!κ_n在n=jp+s的全p×p范围给明确下三角公式，s<j为零；普通未折返区域也有直接公式。这支付了原其他角扇区的真实背景关系。目标坏条件的额外p位只在r=0另给，尚需将其传给可获足够增益的同一固定det；首位全角关系本身对任意整germ成立。

## R21 的整初等因子限制（已证补充）

原截断 Gram = C·裸周期 Gram·bar(C)^t，好素处 C、bar(C) 都是整可逆矩阵（原首横向系数为单位）。因此不只是 det 的高系数消去，全部 Smith 初等因子都完全相同，分数矩阵先共同缩放亦然。若原坏条件能在这族矩阵上给额外秩亏，它必同时给裸核一个算术约束；仍须从完整原截面付出真实尾项或条目恒等式，不能由换基/正性直接得出。

## R23：原中央平方根现在有同一固定截面来源

对 ℓ=137,73，quartic θ(x,y)=α(x/y) 给同一固定权一 AI_Q(i)(θ)。m≡0 mod4 的 toric test ξ_m=(barψ_b/|ψ_b|)^(2m+1)θ^-1 保留原两 Euler 乘积。2、3 的固定完整 torus 线及 ℓ 的 full Kirillov 向量已构造；Hsieh 一般双线性式经精确 ε 相位和 arch 阶乘抵消，给一个固定 c 和 N(u)=ℓ 的 R_m^θ=c·bar u^m·κθ,m/κb,m。它在原径向权是真有理根，只有一次共同符号。于是惰素原短块可从平方同余加强为 R_jM^θ/p≡jℓ^(j−1)R_M^θ/p。

尚未付的是任何无穷素首位非零或原 Mellin 低阶非零。该固定 section 为下一步真 Hecke/多角矩阵提供来源，不允许把它当成已得横向非消失。没有用 Hsieh global (sf)/(ord) 插值定理，也没有把普通 adjoint Katz 的 Artin 简单零换成这里的 elliptic toric 参数。
