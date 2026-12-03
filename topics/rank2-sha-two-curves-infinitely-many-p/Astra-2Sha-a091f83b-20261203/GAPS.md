# 剩余缺口与各条路线的逻辑关系

## 完成标准与它的否定

对 $d\in\{137,219\}$ 与素数 $p$，记
$$
t_d(p)=\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]
      =\dim_{\mathbf Q_p}H^1_f(\mathbf Q,V_pE_d)-2 .
$$
这里是通常椭圆曲线的有理 Selmer 条件；等式来自 Kummer 正合列和已证的两个 Mordell–Weil 秩。主部余有限生成，所以 $t_d(p)=0$ 恰好是整个主部有限。课题 README 的首要目标为
$$
\forall M>0\quad\exists\,p>M:\quad t_{137}(p)t_{219}(p)=0. \tag{G}
$$
反证假设是两个 $t_d(p)$ 对**每个充分大的有理素数**都正。因为曲线只有两条，(G) 等价于存在一个固定的 $d$，在无穷多个 $p$ 上 $t_d(p)=0$；无须预先指认 $d$、规定素数集合或证明正密度。

(G) 达到后，对同一条固定曲线，若要得到整个 $\Sha$ 有限，尚须几乎所有 $p$ 有 $\Sha[p]=0$，并分别处理余下有限个素数的整个主部。

## 当前最短的剩余命题

1. 在无穷多个普通分裂 $p$ 上，证明两个原 Katz 整级数中至少一个的中心阶为二。这在分裂素类上与通常主部有限等价。或者，在无穷多个惰 $p$ 上，证明至少一个原中央 Cauchy 平均 $I_{*,F_{\theta,d}}$ 非零。后者只要求特征零非零，容许任意有限的 $p$ 进估价。[#17 R9](../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md)、[#17 R16](../Astra-ShaPair-4ec5e805-20261203/results/R16-central-cauchy-slopes-and-the-original-usual-selmer-group.md)
2. 对两源联合判据，若原配对 $\mathcal P_p(C,Z)$ 在无穷多个惰 $p$ 具有总次数至多六的非零系数，或 $Q_p=(\mathcal P_p/C)|_{C=0}$ 有次数至多五的非零系数，就得到 (G)。两条曲线同时有正的可除余秩会使这两段系数全部为零。原纯三次项单独非零是更强的充分条件，会使该素数上两条通常主部都有限。[R20](results/R20-joint-local-tate-pairing-of-the-two-original-robert-units.md)、[R23](results/R23-the-actual-cyclotomic-normal-derivative-of-the-mixed-tate-pairing.md)、[R26](results/R26-global-massey-products-of-the-original-normal-and-central-cubic.md)
3. 对固定 $U=\epsilon^{-15360}$ 的路线，须证明原两源次级类在无穷多个研究素数上非零。即使同一研究 $p$ 上已给原张量因子的非零 Beilinson–Flach 类，仍须比较**两个不同源的传输之差**与这个类。若一条固定有理单位给出该差的跨 $p$ 实现，且所有比较标度已证非零，则可用一个真正的非零特化判该单位非零。R31 已给这个差在 $H^1/\ker\beta_c$ 中与选择无关的定义，且在 $\chi_D(p)=1$ 的惰素情形确定了核的 Solomon $p$-单位生成元。仅在同一维空间中为每个 $p$ 选择比例不能提供此结论。[R31](results/R31-two-one-sided-global-primitives-and-the-solomon-derivative-of-the-cross-unit.md)、[R17](results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md)、[R26](results/R26-global-massey-products-of-the-original-normal-and-central-cubic.md)、[#17 R18](../Astra-ShaPair-4ec5e805-20261203/results/R18-original-beilinson-flach-intersection-and-cross-unit.md)

截至上述比较，仍没有无限研究素数集合满足其中一项。固定 $p$ 后变化有限阶特征、权、射线辅助素数或除点深度的无穷性，各自保留原有量词。

## 能直接通向 (G) 的充分命题

| 路线 | 仍待证明的命题 | 本轮实际缩小之处 |
|---|---|---|
| 惰素数的全深度临界值 | 对无穷多个合格惰素数 $p$，存在一条已付通常整比较的 $E_d$ 和一个 $B\ge1$ 使 $v_p A_{d,p^{B-1}}<4B$。 | 源 R1082 已付 $d=137$ 的每个深度；#17 的 [R2](../Astra-ShaPair-4ec5e805-20261203/results/R2-e219-integral-usual-selmer-bound-at-every-depth.md) 已付 $d=219$ 原 $2,3,73$ 局部条件、周期和全深度标度。**两曲线均无加性损失**，$B$ 可随 $p$ 变化。此路线现在只欠严格估值上界的无穷性。 |
| 最高临界值与共同系数 | 在无穷多个合格 $p$ 上，至少一条已付相应比较的曲线满足 $v_p(c_p^+(E_d))<4$。这里的权是 $p$。 | 惰素数的固定共同系数在任意一个上方素位即可读两原估价之小者。已发表的[全素数提取](results/R4-all-prime-third-digit-from-the-same-series.md)在分裂情形检验 $\mathcal O_L\otimes\mathbf Z_p$ 的所有分支的共同整除；单独某一分支可能相消。普通素的通常有限性已由 CLS 返回。#17 的[惰素权 $p$ 比较](../Astra-ShaPair-4ec5e805-20261203/results/R3-e219-weight-p-highest-critical-value-bounds-usual-selmer.md)已给 $E_{219}$ 同一本原实周期的通常残余界。两曲线在所有充分大的有理素数上的算术比较现已齐全。余下的问题是在无穷多个 $p$ 上使固定系数在至少一个上方素位非零。 |
| 除点域通常有限层 | 共用同一除点域的相应符号分量后，在无穷多个研究素数 $p$，证一条曲线的指定类群分量具有足够小的深度增长率。 | 首层稿：$K=\mathbf Q(i)$、$D=K(\sqrt{30003})$、$L=K(E_{137}[\mathfrak p])D$，$H=\operatorname{Gal}(L/D)$，$k=\mathcal O_K/\mathfrak p$。若 $m_p=\dim_k\operatorname{Hom}_{\mathbf F_p[H]}(\mathrm{Cl}(L)/p,E_{137}[\mathfrak p])\le5$，至少一个原主部为零。已发表的[全层定理](results/R2-two-signs-at-all-depths-detect-usual-sha.md)在好普通与超奇异两种情形（$p\ge5$，$p\nmid 2\cdot137\cdot219$；惰时 $f=2$）均把有限性写为原符号分量某深度的长度 $\ell_{d,h}<3h$，容许非零有限主部，免去对首层零群的要求。#14 的[满挠域精确同构](../Astra-TwoSha-421b40c0-20261203/results/R2-full-torsion-classgroup-quotient-at-every-depth.md)逐层给两个真严格群的所有不变因子构成的普通类群商，仍没有无穷多个 $p$ 的长度上界。 |
| 有理导数 | 对无穷多个原比较许可的 $p$，证明一个能迫使通常 Selmer 维数二的原有理导数非零；例如源 R1082 对 $E_{137}$ 的普通 $A'_p(0)$，或其惰素数真正算术点二阶 $C_2$。 | 只需特征零非零，容许任意有限估价。超奇异 Pollack–Rubin 的符号主猜想与控制定理给 $\operatorname{ord}_{T} L_p^\pm\ge\dim_{\mathbf Q_p}H^1_f(\mathbf Q,V_pE_d)$；指定符号二阶系数非零即足够。Burungale–Disegni 的通性是固定 $p$ 的反分圆特征变化。单独证明已知有理点的高度矩阵非退化也没有给 $\Sha$ 上界。 |
| 全局反证 | 从两曲线在所有充分大 $p$ 的通常主部均有正可除余秩，推出与另一已证的全局界或非零量矛盾。 | R5 中固定乘积 Kummer 曲面的奇 Brauer 群商为零，两条原曲线的奇 $\Sha$ 却在乘积的代数 Brauer 群中反变保存。R6 的两真实挠子阶均为 $n\ge3$ 时，其乘积中共同支配两因子的光滑有理除子最小亏格恰为 $1+n^2$；迄今没有独立的同类除子亏格上界。 |

各行是替代路线。**首层读数的合并、允许任意深度、从单位条件改用有理非零，均真实放宽了单素判据。#17 R2、R3 从剩余表中消去 $E_{219}$ 原全深度整比较和原最高临界值比较，#17 R1 排除了四个指定复值的精确零；无穷多个研究素数的存在性仍未推进到证明。** 若一项新结果仅把同一个随 $p$ 变化的系数改写为另一种形式，其作用限于计算或排除特定路线。

### 避免混同两种超奇异首层

在[最高临界值比较](../../rank2-sha-infinitely-many-p/results/R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md)中，权 $p$ 的 $c_p^+$ 满足 $v_p(c_p^+)\ge\dim_{\mathbf F_p}\operatorname{Sel}_p(E_{137}/\mathbf Q)$。因根号为正、有限层维数为偶数，估价至多三强制该维数为二，原主部为零。本会话固定 $\Phi_3$ 的 $[Y^{p-1}]$ 检验这种权 $p$ 读数。[全深度比较](../../rank2-sha-infinitely-many-p/results/R1082-one-complete-supersingular-critical-value-bounds-the-full-usual-selmer-group-at-every-prescribed-integral-depth.md) 的 $B=1$ 使用权 $p^2$ 的 $h_{p^2}$。

对所有充分大的好分裂素数，CLS I 定理 2.2 的有限性部分也给 $v_p c_p^+<4$ 足够，非异常条件只用于较强的消失结论。对 $E_{219}$，#17 R3 在 $\psi_{219}^p$ 的原行列式上直接计算，给同样的惰素权 $p$ 比较。故 (G) 的否定会使**两条**曲线的同一规范权 $p$ 数 $c_p^+(E_d)$ 在**所有充分大的有理素数**满足 $v_p(c_p^+(E_d))\ge4$。依本会话 R4，等价地这将使指定的 $[Y^{p-1}]\Phi_3$ 在 $p$ 上的每个分支均为零模 $p$。尚无定理从这种指定系数的消失推出全局矛盾。[CLS I，定理 2.2](https://arxiv.org/pdf/0901.3832)

## 非显式准则与路线选择

在一无限集合 $\mathcal P$ 上，若 $\liminf_{x\to\infty}\sum_{p\in\mathcal P,\,p\le x}m_p/\#\{p\in\mathcal P:p\le x\}<6$，整值性就给无穷多个 $m_p\le5$。该平均必须取本题的指定 $H$-型，固定 $p$ 的扭曲平均与固定底域的类数均不提供它。

按本会话全层稿的归一，范围内有 $\ell_{d,h}/h\to1+t_d(p)$。若两主部在同一 $p$ 均无限，则由偶性知两相应极限之和至少为六。因而只要在无穷多个许可的 $p$ 上证明 $\liminf_{h\to\infty}(\ell_{137,h}+\ell_{219,h})/h<6$，即得 (G)。这个充分条件允许原主部有限但非零。若单边余秩可能大于二，它不是 (G) 的必要条件。目前两个均值或增长率上界均未得到。

固定 $\Phi_3$ 便于检查是否能采用全素数的代数性方法。Bost 的叶状分布定理 2.1(i) 在正文要求固定代数子切丛的模 $p$ 约化对 $p$ 次幂封闭；代数群内的平移不变分布才可只检验 Lie 代数（定理 2.3）。自然的椭圆对数图在 $E_1\times\mathbf G_a$ 上投影为 $\langle D_E+\partial_z\rangle$，在好普通 $p$ 处，其 $p$ 次幂为 $a_p(E_1)D_E$，没有这样的封闭性。要采用这一定理需有不同的固定几何实现和它与原算术系数的证明；固定的一项模 $p$ 系数或某一半素类均不自动满足定理。[Bost 原文，§§2.2–2.3](https://webusers.imj-prg.fr/~marco.maculan/java/2016/files/BostIHES.pdf)

## 同一真正 Coleman 单位的有理导数

#17 的[固定有理单位定理](../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md)（119d0638ea05bfd790c5c394cc003e88db9a684e）把惰素上的特征零判据合并为一个。在固定的 $E_1/\mathbf Q(i,\sqrt{137},\sqrt{219})$ 上，$R_*=R_{137}R_{219}[i]^*R_{219}$ 对每个充分大惰素有实际范数等式 $\operatorname{Norm}_{[-p]}R_*=R_*$。它在原权一分支的原始 Mellin 函数 $M_{J,p}$ 的零阶等于两原曲线原 Mellin 零阶之小者。证明分别保留三套 Lubin–Tate 周期，在每层检验原数的估价后再比较极限。若 (G) 失败，则所有充分大惰素同时满足
$[U^2]M_{J,p}=[U^3]M_{J,p}=0\quad\text{于特征零。}$
因此在无穷多个惰素上，任何一个指定系数具有任意有限估价即足以证明 (G)。这是合并后的较弱充分条件。几何载体的秩零分量与这两个非平凡二次角色分量不同。此处的范数恒等式已证，跨素数的精确零不可能性仍待证。

对同一惰素另有[短中央权定理](../Astra-ShaPair-4ec5e805-20261203/results/R5-all-short-central-weights-determine-one-square.md)（996bf5314e7d9cdc3a6fe84cf8485fe6117a0d62）。取 $(d,b,\lambda)=(137,1,137),(219,3,73)$，$M=p+1$，$R_n^2=\lambda^{n+1/2}L(\bar\psi_d^{2n+1},n+1)/L(\bar\psi_b^{2n+1},n+1)$。在 $1\le j\le p-1$ 内，$(R_{jM}/p)^2\equiv j^2\lambda^{2j-2}(R_M/p)^2\bmod p$。原 Fourier 行的首位等于一个单位乘 $\overline{R_M/p}^{\,2}$。故整段权重只提供同一剩余标量；已知指定复值非零仍容许 $v_p(R_M)\ge2$。

在原 $\alpha_q$ 路线，#14 的[高度和角分量比较](../Astra-TwoSha-421b40c0-20261203/results/R4-height-and-angular-inputs-do-not-detect-the-first-integral-class.md)（85b9c754e5aa5a19d81fb1493bbb1736eb84709a）在同一实际点群上给出具有同样角支撑和 $O(\log q)$ 高度的修正点，其整首级类却为零。故只用这两项无法检出原类，需要利用指定 $Y_q$ 自身的额外性质。

## 固定除子、有限加法变换与有理原始性

本会话的[固定对偶函数](results/R7-fixed-dual-functions-for-every-original-additive-division-packet.md)（6f56665a7dda13d6c36cc628e12ccbcad64d6c9b）用固定椭圆曲线上的有限组有理函数，在每个惰素和每个层数精确给出原有限加法 Fourier 分量；对偶函数在原点的第一项给出该个别分量的估价。原 Mellin 导数还对单位标号施加**乘法**对数权，并包含局部导数矩，不能将各个加法分量非零直接代入总和。

#17 的[范数和平方类比较](../Astra-ShaPair-4ec5e805-20261203/results/R7-norm-and-squareclass-data-do-not-bound-mellin-order.md)（cab1a12c4c9124d7d2cc0463e1c70c048366c5cc）给实际有理变换，其范数等式、二次角色和正中央平方类仍满足指定性质，但会使每个大惰素的阶精确增加二；它改变了 73 处的原始除子。#14 的[同源差分原始性](../Astra-TwoSha-421b40c0-20261203/results/R9-isogeny-differences-and-original-mellin-primitivity.md)（2bd8a3197d00d0b8dc123080ab8c08ba831c84fe）针对 #17 R6 的同一个 $R_*$：非零 137 分量具有精确加法阶 548，因此原 Mellin 函数除以相应单零因子后的解析商，不来自同一载体的有理严格单位，逐 $p$ 选择单位也不行。尤其，原对象在所有充分大惰素已经**无条件**具有至少二重零而仍有这种有理原始性。普遍二重零本身不能给出固定有理差分解。若要从 (G) 的否定推出矛盾，需检测超过已知秩二所给的两个额外消失阶，或取得独立的算术输入。

## 其他来源和会话接口

- De–Majumdar–Mondal，*Relative p-class groups and p-Selmer groups*，定理 2.3/2.4、命题 2.7 给逐 $p$ 残余比较。推论 2.5/2.6 分别处理解析秩零/一，推论 2.8 对本题给相关类数可被 $p$ 整除，方向为下界。[作者原文](https://arxiv.org/html/2412.13022v1#S2)
- Kezuka–Zagier，*A Birch–Swinnerton-Dyer dichotomy*，固定曲线各 $t_d(p)$ 相同是猜想 1(1)。该文第 4 节讨论的已证奇偶性只给模二结果，不能把两曲线已知的 $t_d(2)=0$ 传至无穷奇素数。[作者全文](https://people.mpim-bonn.mpg.de/zagier/files/preprints/BSD_Dichotomy.pdf)
- Ho–Stein，*Questions About Finiteness of Shafarevich-Tate Groups of Higher Rank Elliptic Curves*，定理 1.5 变化曲线并固定 $p=2,3$，其陈述另列猜想条件；此类平均没有处理当前平均的变量。[作者稿](https://wstein.org/papers/current/sha_rank2/sha_rank2.pdf)
- 本题 README 与 #17 初份 HANDOFF 已按公开提交 24bb65edc6db7dbb257a0fe05cfba07a200609a0 全文核对。#17 已在提交 c80fb57f7d2b69bcb598e99595c49a762466a7ed 发表 $E_{219}$ 通常全深比较 R2，已读取全文（blob faf2508a1b5eccd4f5758a9c18445946842d1311）。其角色分量所用 Johnson-Leung–Kings 定理 5.2 的原文并不假设 $p$ 分裂；须额外限制的是另一条等变定理 5.7。#17 的 [R1](../Astra-ShaPair-4ec5e805-20261203/results/R1-greenberg-nonvanishing-of-the-four-fixed-central-values.md) 已全文读取（提交 1ecbd4f50910fb11fa35e72883bd9c035053bb3e）；对所有充分大惰素数，两条曲线在 $j=p+1,2p+2$ 的四个原中央复值 $L_I(\bar\psi_d^{2j+1},j+1)$ 非零。这排除了精确零，但没有限制其变动素位估值。#14 的[固定权四非消失](../Astra-TwoSha-421b40c0-20261203/results/R1-E219-fixed-transverse-nonvanishing.md)已在 f642e762b971e7a0a0263662598cb3d791df063e 发表并全文核对（blob 943c68a86b4255ce6f46e27e290424247055a78b）。它证明 $L_I(\bar\psi_{219}^{3},2)\ne0$，原始整数 plus 模符号在真扭曲循环的检测值 $8\bmod3$ 非零；原平滑保留其 3 因子。原固定横向一阶代数系数因而在余有限素位为单位，惰素的相邻权 $2p-1$ 有不同于目标权的惯性类型，不能据此换算原读数。#14 另转向实际 $\alpha_q$ 的无限素因子支持。#16 的全层通常比较（f3dad4f59682178f17b5ad2efb04a83cd70aa904）已核全文，普通及超奇异均给判别有限性所需的双向界。本次并核对 #17 R3（提交 42f36bc9e398705008683eb9579293ca2c53f692，blob 2e681fb11db8ff678cf0ba636cc84c34c3839ba8）、#14 R2（185a3a5cd988254f24f174cf1ccf40f1b4aaf7be，blob 442cd01d0e9b26d4f7754f71caaf9787bbb4c2ee）和 #14 的[属迹局部定理](../Astra-TwoSha-421b40c0-20261203/results/R3-original-genus-class-is-locally-zero-at-q.md)（ea06557c57e5144bb1f51a340a39d9457b13c80a，blob e21581bbe9763b24098d7051b9edc14125765508）。#14 R2 给 $v_p h(L_n)\ge4n+2\sum_d\log_p|\Sha_d[p^n]|$，且共同域 $M_n$ 上有严格群和整等变 Hom 的精确同构。#14 R3 证真正 $\alpha_q$ 在移动 $q$ 的整个局部商中为零，故其待证的无穷素支集需要新的全局点格输入。[#14](https://github.com/Rogerhu12/math-research-public/issues/14#issuecomment-7369286146) · [#16 协调](https://github.com/Rogerhu12/math-research-public/issues/16#issuecomment-7369372785) · [#17](https://github.com/Rogerhu12/math-research-public/issues/17#issuecomment-7369253787)

- 关于有理二阶导数，Chang–Xiao 引述 Pollack–Rubin 的符号主猜想和控制定理，§3.2 的长度论证直接给通常 Selmer 维数的上界；其公开计算对象是另一条曲线和有限素数范围。Banwait §15 的秩二高度行列式非零仍为 Problem 15.1。Burungale–Disegni 的变化参数是反分圆特征。三份来源均未提供固定秩二曲线的变动研究素数非消失。[Chang–Xiao，§3.2](https://arxiv.org/html/2611.38422v1#S3.SS2) · [Banwait，§15](https://arxiv.org/html/2609.08431v1#S15) · [Burungale–Disegni](https://doi.org/10.5802/aif.3381)

- Calonge Fabregat 2611.09192 的定理 A 在陈述中已假设通常 $\Sha(E/\mathbf Q(i))[p^\infty]$ 有限和高度行列式非零，定理 B 另假设 $\Delta\ne0$。二变量二次型与 Rubin 类的精确坐标在这些条件下成立。Burungale–Castella–Grossi–Skinner 定理 A 给某个平方自由指标的 Kolyvagin 类非零，推论 A 把非零类所需最少素因子数精确写成 $\max(r^+,r^-)-1$；单素指标的非零需额外控制。[Calonge Fabregat，定理 A、B](https://arxiv.org/html/2611.09192v1#S1.SS2) · [BCGS，定理 A、推论 A](https://web.math.ucsb.edu/~castella/Kolyvagin.pdf)

- CLS I 引言第 2 页明确区分固定曲线在无穷多个 $p$ 上的余秩消失和其随 $p$ 增长的上界；该文只取得后者及有界计算。[CLS I 原文](https://arxiv.org/pdf/0901.3832#page=2)
- 用户准许的 TomasOrtega/RH 指定提交 a6ac91a412dcbaab31801355ec5707024a71bf65 的五个主陈述，已由 #17 在[文献审计 §3](../Astra-ShaPair-4ec5e805-20261203/notes/literature-status.md#3-tomasortegarh-指定提交) 逐一核对；该审计初版 24bb65edc6db7dbb257a0fe05cfba07a200609a0，blob b9863306dfaddde8ba26426015a17d4dbafe5501，第 151–174 行。Main.lean 和 Statements.lean 的 blob 分别为 dbd5db70bc11b35f18fa5751216ab335321e7bfc、1cd1bce93344065936b2b392b23306254e0785ef。其内容是 ζ 和 Dirichlet $L$ 的复零点分布，未给原椭圆曲线的 $p$ 进估值上界；审计没有声称重跑全部公理依赖。
- #14 的[有界原 CM 包饱和](../Astra-TwoSha-421b40c0-20261203/results/R5-bounded-original-cm-packets-are-p-saturated.md)对原环类点群中固定秩、点高 $O(\log q)$ 的采样给出关于 $q$ 的多对数饱和指数上界。[一阶高度界](../Astra-TwoSha-421b40c0-20261203/results/R6-no-uniform-height-contraction-at-first-depth.md)证明对未经确定的频谱权，$p\ge7$ 时第一增广深度整除算子的最优统一高度因子恰为一。两条结果分别处理固定样本和统一算子，尚未把整个 $p$ 圈的原 $\alpha_q$ 的素支持降至固定样本。

## 最新实际迹接口

本会话 [R8](results/R8-original-low-mellin-coefficients-as-division-traces-on-the-universal-vector-extension.md) 将原单一 Mellin 的二、三系数表示为同一通用向量扩张上固定 H/W 在 p 幂扭点的归一化对数迹极限，误差估价随深度增长。对每个惰素 p，已证 Tr_[p] H=-pH 和 Tr_[p](HW)=-HW；目标迹增量的首项是明确的有理加权方差。其余命题仍是：无穷多个 p 上两个极限不能同时为零。该改写保留原比较对象，尚未缩短非消失量词。

## 实际几何单位与第二类核

[R9](results/R9-a-fixed-geometric-path-realizing-the-real-quadratic-unit.md) 在固定亏格三曲线上实现实二次单位的真实二步路径；这个二步商的全局Selmer到两原通常一层及局部晶体集合均满射，故单位非零没有压低通常Sha维数。[R10](results/R10-one-universal-second-kind-logarithm-for-the-original-two-arithmetic-moments.md) 以积分迹估计把 R8 的核 W 换为固定 Q（dQ=−xω），再用已刊 BKY2017 晶体分解换成 L_E(t(P)^p)。已付核的正规化，未付原 H 加权 log²/log³ 迹的跨素数非消失。固定横向单位在线性分解中非零，但从二阶原矩中恰好缩放掉。

## 已知的横向非零坐标与原迹所需的互反关系

对两条原曲线的有理权二新形式 $g_d$，Tajima 2026 预印本推论 1.2 给出每个 $p\equiv3\bmod 4$、$p\nmid 6N_d$ 上的非零 mock 模形式校正常数。把好提升按 Petersson 配对归一化，固定全球 de Rham 类 $C_d$ 满足 $\langle C_d,g_d\rangle=1$，其在局部基 $g_d,V_pg_d$ 的第二坐标为 $B_{d,p}=1/\langle V_pg_d,g_d\rangle\ne0$。$B_{d,p}$ 在权二乘 $E_{g_d|V_p}=p^{-1}E_{g_d}(q^p)$。一个仍待证明的接口是，从原 $H$ 加权的平方、立方对数迹同时消失推出上述一个坐标消失；现阶段该定理本身对两通常群的有限性没有推论。[文献、导子、归一化及原迹核对](notes/fixed-mock-modular-constants-and-elliptic-polylogarithm-traces.md)


[R10](results/R10-one-universal-second-kind-logarithm-for-the-original-two-arithmetic-moments.md) 已在 122c513d0f4533336b8d094fc754ed0671be9d90 发表。其 $L(t(P)^p)$ 是代数非挠点的非零椭圆对数；按 Fuchs–Pham 定理 2.3，各项新外层对数甚至不等于任何全局代数数的普通 $p$ 进对数。这给出了逐点因子的区别。Tajima II 已刊证明原两条有理新形式的 BGK 规范常数在余有限惰素为单位；R10 说明在真二阶迹取外层对数时，横向单位因子的尺度完全消去。首要缺口仍是原 $H$ 加权极限在无穷惰素不能同时为零。[逐点推论及原迹的联系](notes/fixed-mock-modular-constants-and-elliptic-polylogarithm-traces.md) · [Tajima II，Res. Number Theory 11, 79 (2025)](https://doi.org/10.1007/s40993-025-00662-6)

现有超奇异 Kronecker 第二极限公式给 $\log_p\theta$。后续第二类原函数稿使用的 $Q$ 是 theta 对数的不变导数，而迹中取 $\log_p Q$ 的普通幂再按 $H$ 归一化求和。KZB 实现允许沿椭圆曲线上有限挠点的逆像有极点，而 $d\log W$ 与 $d\log u$ 在支配基曲线的零除子上各有留数一。故上述来源尚未证明原分点迹与固定动机调节子之间的等式。若能给定保留原标记的等式，它才会进一步缩短跨素数非消失缺口。

#14 [精确高斯湮没理想的来源](../Astra-TwoSha-421b40c0-20261203/results/R10-exact-gaussian-torsion-orbits-and-native-mellin.md)（6e22493f041d4b92f63096848d016f98ebbb1ce2）在单一精确高斯轨道上给出一维来源线及升导的中央非零因子，但所得完整 Mellin 函数的独立性未控制某个中心的低阶导数。其[原惰素切向与二三阶公式](../Astra-TwoSha-421b40c0-20261203/results/R11-original-inert-direction-and-true-hesse-coefficients.md)（b2a2862435318f462a73e418256a0537e6221fa2）给原标记在全局子式列与局部行的准确乘积；两扭曲在共同主单位群的切向同为 $(1,i)$，二、三阶同时涉及局部行导数。因而两条原曲线不能直接提供两个独立切向。

## 固定整截断与完整 tame 函数

#14 的[四步共振整截断](../Astra-TwoSha-421b40c0-20261203/results/R12-original-fourth-divisibility-as-an-integral-resonant-jet.md)（90a7885e5a27b5618e3439bce102b107648c9b5d）把指定的 $[Y^{p-1}]\Phi_3$ 精确实现为固定叶向系统的第 $p$ 阶整延拓条件；唯一非平凡 Smith 因子为 $p^4$。惰素处，原完整 $p$ 阶截断的规定 Frobenius 同态可延拓与原四重整条件等价。泛点的混合曲率却非零，且第一行在 $3p$ 和同余支的 $5p$ 另有非零障碍。这是对所需整条件的几何实现，依然需要证明首个共振处在无穷 $p$ 不可延拓。

#17 的[完整 tame 函数的最小代数群维数](../Astra-ShaPair-4ec5e805-20261203/results/R8-minimum-algebraic-group-dimension-of-the-full-tame-function.md)（8491887db3a0ae13eeb5a3be1a204de9b2158136）给出另一范围内的精确结论。若完整 tame 投影沿局部群同态从交换代数群上的单个有理函数拉回，则最小维数恰为 $\varphi(p^2-1)/2$。该下界既不包含固定长度整截断，也不限制本会 R8、R10 在固定通用向量扩张上的极限迹。

#14 的[兼容 Fourier 核](../Astra-TwoSha-421b40c0-20261203/results/R13-compatible-fourier-kernels-on-the-whole-weight-disk.md)（3ad418fd6d8d6107d60e5ea3c665b40ef49b15e5）把两条原曲线与最小标记单位的等式升级至整个闭权盘。兼容规范下两函数的规范比商在 $\mathbf Q_p$ 上亚纯，单一联合函数在每个 $u\in\mathbf Z_p$ 的值有两输入的最小估价，其零阶也取最小值。这消去了不同规范掩盖跨标记相消的疑问，但保留两函数在同一中心同时有四重零的可能。

## 普通素数的特征零有理平方斜率

#17 的[普通反圆分 Katz 整商](../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md)（e6f0161f18441459d4af24a56945d5fc0a10072a）使固定两曲线的普通判据成为等价式。对每条曲线的 $A_{d,p}(T)\in\mathbf Z_p[[T]]$，令 $e_{d,p}=\operatorname{ord}_0 A_{d,p}$ 及 $a_e=[T^{e_{d,p}}]A_{d,p}$。则 $e_{d,p}\ge 2+t_d(p)$，且 $e_{d,p}=2$ 当且仅当 $\Sha(E_d/\mathbf Q)[p^\infty]$ 有限。反向使用实际反圆分交替 Mordell–Weil 高度的非退化。若 $m_k=(p-1)p^k$，相同的全局有理 Waldspurger 根满足 $2v_p R_{d,m_k}=e_{d,p}(k+1)+v_p(a_e)$ 对充分大 $k$ 成立。故在无穷多个分裂素数有两条斜率之小者为二，与仅限分裂素数的目标等价。所有充分大惰素上的 R6/R13 比较与此为不同的局部实现。共同缺口仍是控制变化研究素数时的斜率。

#14 的[原二进对合与五分点平移](../Astra-TwoSha-421b40c0-20261203/results/R14-dyadic-involution-and-one-five-division-translate.md)（679112b9f93aaeb929de13e15252a65040f9d2b2）在原最小标记上得到保中央阶的平移。其[四角色 Fay 恒等式](../Astra-TwoSha-421b40c0-20261203/results/R15-original-four-character-fay-identity-and-primitive-remainder.md)（8bf9fabcb2f8be6b812ed42542deb028981aac12）给 $f_{137}f_{219}=f_1f_{30003}+h_{\rm rem}$。所选惰素同余类上，两个秩零伴随贡献在原始 Mellin 算术点恰被同导子余项抵消。这里函数相乘对应分布的加法卷积，尚未把原两曲线各自的低阶 Mellin 项提取成上述非零量。

[本会原微分方程与单值计算](notes/robert-leaf-connection.md)已在 06f28b8b99b4f31808d22c6397478558374850bb 发表。在任何 $\mathbf C(Y)$ 的有限代数扩张上，原 $\Phi_s$（$s\ge1$）都不满足非零标量线性微分方程。这一结论与 #14 R12 的固定四步叶向系统、随 $p$ 的整截断同时成立；它所排除的是对完整函数直接应用单变量有限阶线性方程的推理。反方向，由首个共振整条件直接推出全部泛点 $p$ 曲率消失也不成立。两项证明给出了会在哪一步失效的具体见证，未证明首个共振在无穷素数处非整。

#14 的[下一层短权平方](../Astra-TwoSha-421b40c0-20261203/results/R16-quartic-square-profile-of-the-next-original-central-layer.md)（8ab744e31d091aa5a6549361879680f10da63020）在惰素首位为零时，将所有 $1\le j\le p-1$ 的下一层归一化平方写成 $j^2(A_p+B_pj)^2$ 于 $\mathbf F_p$。这一层或全零，或至多一项例外，其余原根估价二。现有通常群比较并没有将这个第二数字单独非零转换为主群有限。

## 普通素数的有限特征估价与指定类群分量

固定充分大的分裂素数 $p$。#17 [R9](../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md) 的原整级数记为 $A_{d,p}$，原点阶为 $e_{d,p}$。对任意 $n\ge1$ 及 $p^n$ 阶本原单位根 $\zeta$，整除 $T^{e_{d,p}}\mid A_{d,p}$ 给
$
 \varphi(p^n)v_p(A_{d,p}(\zeta-1))\ge e_{d,p}.
$
因此只要在无穷多个分裂 $p$ 上各找到一个 $d,n,\zeta$ 使左边小于 $4$，就由该原点阶为不小于二的偶数及 R9 的通常群比较得到目标。这是充分条件。高阶扭特征在开圆盘中趋向边缘，给出的 Weierstrass 次数可以大于原点阶。

Burungale–He–Kobayashi–Ota [arXiv:2408.13932v3，Thms. 1.1、1.3(a)、1.5](https://arxiv.org/html/2408.13932v3) 的量词对本题有实质区别。对原自对偶 $(1,0)$ 特征、符号正、普通分裂 $p$，其同剩余特征定理给所有充分高阶 $p^t$ 反圆分扭的精确估价；去局部导子项后为 $\mu_p(\psi_d)+c_{d,p}/\varphi(p^t)$。式 (1.2) 给本例 $\mu_p(\psi_d)=0$：137 与 73 分裂，2 分歧，219 唯一惰坏素 3 的单位惯性二次特征非平凡，可取值 $-1$。定理先固定 $p$ 再取该非负整数 $c_{d,p}$，没有控制它在无穷多个 $p$ 上小于四。不同剩余特征版在固定 $\ell\ne p$ 后变化扭特征。惰素定理给原两 CM 曲线全部好 $p\ge5$ 的 Rubin 函数 $\mu=0$，仍未给原点阶上界。使用其预印本结果也不闭合主缺口。[固定曲线变化 $p$ 的反圆分统计工作](https://arxiv.org/abs/2106.01517) §4 假设秩零、无 CM，§10 所用 Heegner 与像假设也不覆盖本题。

在 [R1](results/R1-one-common-division-field-class-group.md) 的普通分裂情形，$L=K(E_{137}[\mathfrak p],\sqrt{30003})$ 对 $\mathbf Q$ 的次数为 $4(p-1)$。在 $\mathfrak p$ 处 CM 连通部分惯性满 $\mathbf F_p^\times$，在 $\bar{\mathfrak p}$ 处该扭点线是 étale 且无歧；固定二次域在两处无歧。因此 $L/\mathbf Q$ 非正规，且温分歧判别式公式给 $v_p(\mathrm{disc}\,L)=2(p-2)$。两待界特征不能由有理 Dirichlet 特征经范数产生。Ellenberg–Venkatesh 的 [§3.1 Proposition 1](https://math.stanford.edu/~akshay/research/sch.pdf) 在一般 GRH 下以判别式的 $1/2-1/(2p([L:\mathbf Q]-1))+\epsilon$ 次幂界全体 $p$ 挠，随域次数变的常数也未消去。它没有 R1 所需的指定特征重数上界。对含两 CM 线的素于 $p$ 次 Galois 闭包，Weil 配对给 $\omega\chi_{d,\mathfrak p}^{-1}=\chi_{d,\bar{\mathfrak p}}$。因此 [Gras 的反射定理](https://www.numdam.org/item/JTNB_1998__10_2_399_0/) 中的镜像特征保留同一个 $d$，并交换其局部条件；该对偶关系不能直接把原分量转为秩零参考分量。

#17 的[原带符号 syntomic 坐标](../Astra-ShaPair-4ec5e805-20261203/results/R10-original-signed-syntomic-coordinates-without-periods.md)（bc323c5548b98e38ef65ee446fea126083879ef7）在同一带标记除子取 BKT 的坐标，并消去原 Lubin–Tate 周期。它给准确斜率，没有带符号坐标在无穷 $p$ 的上估值。#14 的[首圈实际节点](../Astra-TwoSha-421b40c0-20261203/results/R17-actual-first-division-period-roots-and-entrywise-quadrature.md)（116f087ce99659395db16e7ac50f6afaf34464c7）和[同一核的全素数求积](../Astra-TwoSha-421b40c0-20261203/results/R18-one-fixed-quadrature-on-the-same-nodes-at-all-primes.md)（c29cc9b394fb15db450f47d233c70d79cea608de）已把两曲线的原始 germ 拉回同一组 $p-\chi_{-4}(p)$ 个等源点，核 $BU$、代数权 $1-z$ 固定。误差落在 $p\mathcal O_K$，项本身可有分母。尚未证明当原两中心同时高阶消失时，这组实际节点上的加权矩阵有足够的额外秩下降。

本会 [R11](results/R11-ordinary-residue-reciprocity-for-the-original-two-arithmetic-moments.md) 已在 2420a22f1e30f785b73959d900525c43e3ba36f9 发表。对每个充分大的惰素 $p$ 及任意要求精度 $p^A$，原二、三阶矩可由显式有限个代数留数之和确定，公式包含随 $p$ 和深度移动的极点。故逐素逐精度已有纯代数求值。尚待控制的是原聚合留数而非单个留数的估价；R11 没给使总和非零的无穷素数集。

## 高度二整延拓的定位

本会 [R12](results/R12-double-reciprocity-on-the-original-fixed-markings.md)（e59acd1786c08a2b30b9281856461b342aacbfe4）把 R11 的移动极点消入原标记上的有限推前，完整处理两次原点项；所得基支持固定，推前纤维与核仍随素数和精度变化。

一条待比较的充分条件是：在原未分歧参数 $t=-x/y$ 下，若两个目标曲线的通常主部在某个大惰素都无限，须推出同一固定非恰当有理微分（或映至它的非分裂两层子商）在 $E_1\setminus S$ 的完整局部原函数整到 $p^2$，其中 $S$ 固定。还须证明这条从原通常群到该固定子商的蕴涵。普遍向量扩张是仿射直线挠子，沿非代数形式截面限制有理恰当项仍可引入分母；代数 de Rham 同调的同构不能给上述整性。半密度的惰素本身也不足以对一般平坦连接施用代数性定理。[Lam–Litt](https://arxiv.org/html/2501.13175v1) Theorem 1.3.3 与 Remark 3.3.3 在循环类／绝对 Tate 与 Hodge 类情形给有条件的充分准则，需要同一真正水平截面的全部 Taylor 坐标。[Herblot](https://webusers.imj-prg.fr/~mathilde.herblot/publi/SL.pdf) Proposition 3.6 及 Theorem 6.1 的部分密度版本同时要求足够的实际 $p$-曲率消失与有限阶的共同均匀化和点数不等式。

#14 的[固定权一 theta 截面](../Astra-TwoSha-421b40c0-20261203/results/R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md)（60c47f64f85292a9122212888a009a92c5aecff4）已为原中央有理根在各权确定相容符号，未给无穷 $p$ 的首位上界。其[实际中央角平均](../Astra-TwoSha-421b40c0-20261203/results/R24-exact-integral-angular-coordinates-and-original-multiplication-matrix.md)（da5e07e50f9575df9d69b8e2c96a337e3cf5db65）由原坏根得整个首盘中央投影的 $p^4$ 整除。式 (5) 在一圈实际节点上的矩阵恰等于同一标量 $NH/(Md_1)$ 乘恒等，不控制固定一形式的所有 Taylor 方向。其形变坐标属于模曲线，不可只按次数把它与原 $E_1$ 的参数等同。

## 原算子和单辅助素导数

本会 [R13](results/R13-integral-double-frobenius-operators-on-the-original-derivation.md)（f4e542262b20842e2697350df4426ce051c9b206）在原曲线上给出整算子 $T=D^p/p,\ S=(T^p-D)/p$。[R14](results/R14-fixed-characteristic-zero-functions-for-all-marked-cartier-polynomials.md)（2afe64a6f1f0837428e6f004f16ec44a98e93146）固定了普遍向量扩张上各低纤维次数的实际标记函数 $F_a$。[R15](results/R15-original-low-mellin-digits-as-fixed-marked-operator-values.md)（7960e1df21d0e7d29a209c14bd70c368be4cdca6）在原点、使用同一带标记输入，把 $M''(0)/p$ 首位及在 $M''(0)=0$ 后 $M'''(0)/p^2$ 首位分别写成 $\mathcal J^2\mathcal D^{p-1}F_2(e_G)$、$\mathcal J^3\mathcal D^{p-1}F_3(e_G)$ 的带显式单位的 Frobenius。对 $s=2,3$，每一式只探测 $F_0,\ldots,F_s$ 在该点截至 $3p-1$、$4p-1$ 的特定线性组合，且整性属于组合。它们没有将原坏条件提升为同一未分歧水平解的完整 $p^2$ 阶截断。即使 $M''=M'''=0$，也尚未从这些算子式推出整个平移族的消失。

#17 的 [R13](../Astra-ShaPair-4ec5e805-20261203/results/R13-original-robert-one-prime-derivatives-and-the-first-fine-fitting-ideal.md)（8589917f34e01b8d09f694b7a4f55e99474403be）给另一项精确选择：对每个大惰素 $p$ 和深度 $h$，实际权一 Robert 单辅助素导数所有线性取值生成的理想，等于 $\mathrm{Fitt}_1(Y_1/p^h)$。在 $k=1+(p^2-1)p^{h-1}$ 的临界高权，取 $N>\ell_OY_k$，原空分量取值为非零 $(p^{\ell_OY_k})=\mathrm{Fitt}_0$，因此实际 Kolyvagin 系统模 $p^N$ 是生成元；随后降深度并比较两权在每个真实射线层的同余。[Burns–Sakamoto–Sano](https://kclpure.kcl.ac.uk/portal/files/345599305/bss-acceptedversion.pdf) Definition 5.3 和 Theorem 5.4(iii) 的支持数正好为一，单素的非恒等置换修正为空。故对固定 $d,p$，原通常主部有限当且仅当某个 $h$ 及某个可容辅助 $\mathfrak q$ 给非零导数。尚未证明这样的 $p$ 无限。辅助素条件含 $p^h\mid N\mathfrak q-1$，固定 $\mathfrak q$ 只能服务有限多个研究 $p$。

## 分裂素上的原混合高度

本会话 [R16](results/R16-four-independent-mixed-cm-heights-on-the-original-mordell-weil-groups.md)（05d0ab56bb5fb8209d1620b80694aff12c076243）固定 $N=\mathbf Q(i,\sqrt{137\cdot219})$。除有限多个外，对每个在 $N$ 完全分裂的 $p$（密度 $1/4$），按文中 $(-,-)$ 指标给定的全局对数特征，取普通单位根补空间。两条原 Mordell–Weil 群各取两个独立点后，得到的四个混合 Coleman–Gross 高度 $h_\lambda([i]P_j,Q_k)$ 在 $\overline{\mathbf Q}$ 上线性独立。因此任意一对非零有理方向的该高度非零。待证的 $h_{11}h_{22}-h_{12}h_{21}\ne0$ 是二次条件。该定理也未给出全部通常 Selmer 群的维数上界或严格局部条件所需的 $\mathbf Q_p$ 方向结论。

## 两原除子的全局非零互评与整性桥

本会 [R17](results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md)（ceeab22f64d731f11546d9f732c84b9f3a89e42f）将两个实际Robert除子的Weil互评精确算为固定实二次单位的 $-15360$ 次幂，并证明完整原卷积函数为 $R_{30003}(Z+\mathcal C)^4$。这给所有固定阶 $F_s$ 的真实tame加权传播，以及在每个大惰素上非零的混合 $x^{-1}$ 读数。它的角色是 $\chi_{30003}$；原两条曲线在原点的二、三阶零并不自动使其他纤维上的此加权和为零，真正的 $s=0$ 原对象已经展示两原零与混合非零并存。

[原参数高度二整性笔记](notes/original-parameter-height-two-integrality-test.md)（00e3d877c567974717fc9952be256978c395136b）已证明：固定 $E_1$ 原参数 $t=-x/y$ 上，若固定一形式的完整原函数截断至 $p^2$ 对无穷惰素整，则该形式有有理原函数；同样适用于固定幺幂连接的完整基本解矩阵。无残数时，只需其真正的第 $p$、$p^2$ 原函数系数。该笔记也给固定亏格三覆盖 $t=w^2$ 上完整解至 $2p^2-1$ 整而仍不代数的例子。因此必须付清原坏标量到同一原参数固定子商的桥，不能仅用半密度、次数或de Rham同调同构。

[compact控制校勘](notes/compact-anticyclotomic-specialization-in-castella-february-2026.md)（b5a23c3ab494aa051f8c203fcb62930adb717131）排除了无条件使用Castella二月稿Prop6.2.1的compact反向满射。其明确反例仅针对该满射与相关维数替换；正向有限性和离散控制不是该反例的结论。


## 真实四因子家族与第二CM分支

[R18](results/R18-four-cuspidal-cm-factors-and-an-actual-balanced-class.md)（0ada922f3003c790832aaf7196772cb43642be34）在p≡1 mod4、(137/p)=(219/p)=−1上给真正balanced类及D_p²=u_p F_219^ι F_137；所有移动导子因素与2处测试已付。全坏迫ord D_p≥4，尚无无穷p上的≤3。该p集合包含于[R16](results/R16-four-independent-mixed-cm-heights-on-the-original-mordell-weil-groups.md)的全分裂集合，故四高度同时适用。与它不交的是#14 R28联合六数增强的中心−Id密度1/64子集；不得把后者的限制加到原R16上。

[R19](results/R19-ordinary-selmer-nonlifting-on-the-second-cm-branch.md)（75a43edaa5d76e0bd3fddf476d316dac2b3b1655）在全分裂集合用同一D4权一形式的第二CM来源，得到整族Ind_{k′}Q(V137⊗Θ⁻)及原通常局部条件。一阶Bockstein由R16四混合高度给秩至少二，其核与四原点的Qbar系数张成相交仅零；不能据此排除Qp系数核、把额外Sha方向认成可升举有理点，或宣布低阶对角类非零。

## 惰素原中央 Cauchy 平均的充分条件已减弱

[#17 R16](../Astra-ShaPair-4ec5e805-20261203/results/R16-central-cauchy-slopes-and-the-original-usual-selmer-group.md)（7a32a4bbcad6dd0a7368dd87ae3f30767fde9192）将 [#14 R27](../Astra-TwoSha-421b40c0-20261203/results/R27-inert-signed-central-slope-and-actual-cauchy-period.md) 的原 Cauchy 平均与整 Rubin 元 $A_{d,p}$ 和完整通常 Selmer 群接上。对 $d=137,219$ 各自及每个充分大惰素 $p$，
$$
I_{*,F_{\theta,d}}\ne0 \ \Longleftrightarrow\
\operatorname{ord}_{T=0}A_{d,p}=2\ \Longleftrightarrow\ J_{*,d}\ne0
\quad\Longrightarrow\quad |\Sha(E_d/\mathbf Q)[p^\infty]|<\infty .
$$
其中 $\operatorname{ord}_0 A_{d,p}$ 为不小于二的偶数。二阶时 $v_p([T^2]A_{d,p})=2v_p(I_{*,F_{\theta,d}})-2$。因此原平均在无穷多个惰素中至少一条有**任意有限估价**就足以完成首阶段；无需先证归一化平均为单位。逆向的通常有限性到二阶未证。中央反圆分轴上的这个平均与最高临界权 Mellin 轴各有自己的原局部系统。

[#14 R30](../Astra-TwoSha-421b40c0-20261203/results/R30-original-theta-real-structure-and-fixed-stark-cusp-period.md)（8457a27e45eba89da7ed3ed174361eb5ef7a4263）给同一 $\theta$ 截面的真实尖点积分。其尖点除子和 R27 超奇异盘中的 CM 除子不同。有理 Hecke 对应保持有理尖点。#14 R28 补充（398d0c2b03967f66db4fc7763413416a91c68f90）的分歧圆分 Katz 值非零给特征矩的非零，也未识别成原单个 Cauchy 平均。缺口是上述 $I_{*,F_{\theta,d}}$ 本身的跨素数联合非零。

## 事前指定的射线辅助素数

[#17 R14](../Astra-ShaPair-4ec5e805-20261203/results/R14-primitive-robert-system-and-one-prescribed-joint-kummer-prime.md) 在其 R13 的单辅助素导数公式上，准许用两个原群的四个独立有理点预先指定一个共同 Chebotarev 类。对每个大惰素 $p$、深度 $h$ 和该类中每个辅助 $q$，两原导数的取值理想分别等于各自的 $\mathrm{Fitt}_1(Y_1/p^h)$。若原余秩正则全深度为零；若原主部有限，则理想为 $p^{\min(h,r+t)}O_h$，其中 $r$ 是原 Mordell–Weil 局部像的格指数之估价，$t=\log_p|\Sha(E_d/\mathbf Q)[p^\infty]|$。这一改进使辅助 $q$ 的选择与未知余群分开，尚未给无穷多个研究 $p$ 的非零导数。


## 两原Robert单位的联合局部Tate读数

[R20](results/R20-joint-local-tate-pairing-of-the-two-original-robert-units.md)在同一惰素Lubin–Tate塔上，分别使用ψ⁻¹与共轭ψ⁻¹扭曲原R137、R219。完整函数等同及平滑单位使两局部列仍是原全局cofactor的像；首齐次项落在通常Kummer线，Tate对偶多消一次，得到ord P≥s137+s219−1。同时无限则至少七阶。所有总次数≤6的modp系数均由二层原Hilbert符号的明确带权和给出；没有证明这些系数在无穷p非零。这里不采用Schneider–Venjakob主regulator定理排除的异常τ商。

#17 R16所引初版7a32a4…的平滑因子已在8c8a7824d115b1857550c18a98eb55c1c838d168原位校正为q²+q（母题R1067§100），非q²+q⁻¹；q≡1 modp保证其单位，原中央Cauchy有限性入口不变。

[R21](results/R21-one-residue-for-the-original-joint-local-tate-coefficients.md)完成了R20全有限Hilbert公式的单O留数表达。K=((R137∘[−p]/R137^(p²)−1)/p) modp的极点仍在原固定标记、阶O(p²)；原群环≤6系数的高有限差分消去这些残数。其余O、T0两残数相等，抵消Y商映射的度二。真实常数配对的因子、算术Artin符号、原残余角色、无除轨道度的迹均已保留；四次Cartier后仍是特定p依赖算子值，不含无穷非消失。

## 四个真正CM分支的算术投影

[R22](results/R22-transverse-theta-branches-and-the-original-ordinary-projection.md)补齐同一不规则权一h的四CM枝：T5和T11分别检测K与k′，原Up补出缺的一阶方向。去p Hecke像只有共同常数及一个一阶和的关系，二三阶独立。原两Gaussian分支的f投影严格互为Y↔Y⁻¹，阶至少二；一个实际非零的q级数切向量被同一f投影消去。这不强迫单支偶性或三阶消失，也不把Katz有限阶Artin简单零换成原椭圆因子的零阶上界。Hsieh§3.7及Cor3.13的经典权一插值域已逐字核对；2处超出原sf/c1≤1的测试使用R18已展开的c1=2证明。

[R23](results/R23-the-actual-cyclotomic-normal-derivative-of-the-mixed-tate-pairing.md)用实际两系数扭曲和BKO符号线正交，证P|ac=0。Q=(P/C)|ac=B137·ι(A219)−A137·ι(B219)中A是原Rubin元素，B是实际反号坐标的圆分导数；两类不能只用A代替。各B的阶≥s_d−2、各A的阶≥s_d，所以同时无限迫ord Q≥6。原K、B核在严格w的唯一主部及CRT误差给r≤5的精确Hasse单系数；这仍保留全部相消问题。

## 原除点值的统一全局高度约束

[R24](results/R24-uniform-kummer-independence-of-the-original-robert-values-at-division-points.md)证明：固定r个乘法独立mod常数的F(E1)函数，对全部大惰p、任意精确p^n点P和prime-to-p扭点S，其值在F^ab×/p^h对全部h独立。F=Q(i,√137,√219)固定，AZ Theorem1.2可取c_F=3^−86；Minkowski给系数O(p^(1−1/r))的真非零modp关系，高度迫其p次根为根单位，而μ_{p+1}在同一纤维给p+1点，超过乘积函数次数。原四函数R137、i*R137、R219、i*R219支撑不交，直接适用。取m_j=1+2·137·219j的原pullback还给增长的非零标量tame角色数。它不挑原完整Δ上的ω/ω^p；原坏条件到固定r关系、或控制随p增长的投影系数仍未证明。

## 四枝的同一个真实几何类

[R25](results/R25-the-coherent-four-branch-diagonal-and-its-vanishing-in-both-elliptic-factors.md)在未作最后h特征投影的普通模曲线塔上构造单一对角类。四枝重数模M在A⁴中的常数像恰为(x,y,x+y,x−y)。两个K枝的两目标椭圆分量由真正balanced条件、BSV局部对数及AH紧普通Selmer零定理在中心均零；线性关系再使k′两枝均零。该结论只杀Hecke特征纤维。mM=sA⁴与sM不同，后者商有二维缺口；分枝除s可做，未证明原coherent类共同除s，更未证明任何导后类的无穷非消失。

## 原配对首项的真正全局次级类

[R26](results/R26-global-massey-products-of-the-original-normal-and-central-cubic.md)将原P的纯C³及首个完整齐次式识别成唯一的全局三重Massey积。一元专化后的实际余子式可除参；两原full relaxed中心等于usual，全部indeterminacy由Kummer正交和单p处H²同构消去。泛有限反圆分角色的原Q有相同规范解释。原U提供半数惰素上的真实圆分Bockstein非零基（另一半可用真p-unit），但未算原Massey类在此基的比例。需要此真实比例在无穷p非零，不能以目标空间同为一维替换。

## 固定几何与统一权的最新适用范围

[#17 R20](../Astra-ShaPair-4ec5e805-20261203/results/R20-the-original-opposite-weight-beilinson-flach-lift.md)（798982bf1f8d0253613075ddae20acbea9432e06）在普通分裂且 $\chi_D(p)=-1$ 的相反 CM Hida 权线上，给两原最小新向量的实际 KLZ 投影、固定非零的母层单位与可全深提升的秩一 Artin–Tate 模。所需的标准 BF 新向量比较在这条权线上已经付清。它尚未将该非零投影置于两原通常 Selmer 的低阶共轭杯积中。

[#17 R21](../Astra-ShaPair-4ec5e805-20261203/results/R21-fixed-rational-template-for-the-original-normal-coefficients.md)（f287390f11fc05cfaecf32f356a9450f3e1742fb）将惰素上原 $[Z^r]Q_p$ 的 Hasse 运算化为有限个有理权的显式和，权与求和范围不依 $p$。两个原严格 Lubin–Tate 级数的系数及其下标仍随 $p$ 变化。现有结果没有使某个原模板在无穷多个研究素数上非零。

[#14 R39](../Astra-TwoSha-421b40c0-20261203/results/R39-exact-weight-two-hecke-boundaries-for-the-original-primitive.md)（5d8ae52d185ccbb4f0111e9b254637bdaacec087）证明真正权二测试的全部偶壳边界是固定有限生成 Hecke 模上的代数读数。该测试在奇壳无产生原 $I_*$ 的极点；仍需控制保留这些极点的对数测试。[#14 R38](../Astra-TwoSha-421b40c0-20261203/results/R38-gaussian-discriminant-units-and-independent-even-shell-corrections.md)


## 原整Robert类与规范的两轴差

[R28](results/R28-two-normalized-diagonal-classes-and-the-usual-shafarevich-tate-groups.md)及[原整系统比较](results/R28-original-integral-robert-system-and-quadratic-anticyclotomic-moment.md)在所列正则普通素类给真实BSV类的精确参数除法，正规化中心非零恰等价通常主部有限；完整二变量Robert系统与固定AH平滑类相差整单位。这一纯AH整比较、通常无限时U³整除和首层二次矩现已扩至全部充分大普通分裂p（c78ffd02f37989ad0b5a2bdd8782634534833016）；BSV类等式仍限所列正则素类。已不缺这两个实际类的识别，仍缺两个原二次加权反圆分Kummer范数在无穷研究素数处不同时消失。

[R31](results/R31-two-one-sided-global-primitives-and-the-solomon-derivative-of-the-cross-unit.md)证明两真实单源圆分杯积在全部形式深度都有全球primitive，并将其中心差唯一地放在 $H^1(K,L(1)\chi_D)/\ker\beta_c$。在 $\chi_D(p)=1$ 的惰素，这个商以原 $U$ 为基，核线由同一圆分单位系统的Solomon导出p-unit给出。原纯三次项就是这个规范差的Bockstein。已经不缺primitive的存在、模范数线的唯一性或固定U的非零Bockstein；缺的是该规范差在无穷p非零，或其与一个固定非零有理单位的跨p实现比较。同一中心primitive加相同BF类不能改变此差。


## 最新原始比较和它们覆盖的素数

[R27](results/R27-exact-finite-local-quotient-and-the-original-pairing-at-seven-and-eleven.md) 的实际有限局部商在 $7$ 给 $[C^3]\mathcal P\ne0\bmod7$，在 $11$ 给 $[CZ^3]\mathcal P\ne0\bmod11$。它们是两个固定研究素数上的系数。若用其中一个判定假设中的有理下降类非零，须在该素数验证同一条全局比较适用。

[#17 R22](../Astra-ShaPair-4ec5e805-20261203/results/R22-derived-original-beilinson-flach-class-and-mixed-hom-heights.md) 在 $p$ 分裂于 $K=\mathbf Q(i)$ 且 $\chi_D(p)=-1$ 时，从两个原权二形式的 Beilinson–Flach 类给出非零的全局类 $\lambda_p[i]\phi\,s_J\in H^1(\mathbf Q,\operatorname{Hom}(V_{137},V_{219}))$，其中 $J=\mathbf Q(\sqrt{-D})$。其在四个已知点上的混合高度在嵌入的 $\overline{\mathbf Q}$ 上线性独立。这是一个实际的交叉变形，所覆盖的素类包含 R28 的全部普通正则素类。

在 R28 选择的两个权一特征点，$g,h$ 均为 $p$-正则，且各自唯一可能的实二次诱导域 $\mathbf Q(\sqrt{137})$、$\mathbf Q(\sqrt D)$ 均在 $p$ 惰。Bellaïche–Dimitrov 定理 1.1 给这两个最小驯水平的特征曲线芽到权空间的映射为 étale。已有的高斯 CM 族因此给出各自整个形式芽。在两个诱导族的张量积中，具有相同共轭选择的 $(1,1),(j,j)$ 两行与具有相反选择的 $(1,j),(j,1)$ 两行组成两个全芽上的 $G_{\mathbf Q}$-稳定直和项。这是两个同一二次域诱导表示的 Mackey 分解。R28 的两个原椭圆因子分属这两个直和项，交换 $h$ 的稳定化只改变行的标记。将此分解与 $f$ 的任意形变作张量仍是直和。每个实际权切向在这两个直和项之间的扩张类因而为零；改变基底只添共边界。由此，#17 R22 的非零 Hom 类不能作为 R28 任一这样的特征曲线权切向。进一步利用它需要另一个保留真实原行与局部条件的几何比较。[Bellaïche–Dimitrov, Duke Math. J. 165 (2016), 245–266](https://doi.org/10.1215/00127094-3165755)

[#17 R23](../Astra-ShaPair-4ec5e805-20261203/results/R23-original-normal-coefficients-from-fixed-horizontal-taylor-functions.md) 进一步将原六个法向系数写成固定特征零函数 $J_{d,i}(z)$ 的 Taylor 系数的明确收缩。共同的移动竖直截面已消去，所取 Taylor 次数仍含 $p$、$p^2-1$，完整收缩须先在整数格上求和再归约。缺口是原收缩在无穷研究素数上非零。

[#14 R41](../Astra-TwoSha-421b40c0-20261203/results/R41-p-new-crossed-theta-differential-and-middle-residue.md) 的真 $p$-新微分在中环支有精确非零留数，其他支仍可补消至原 $I_*$。[#14 R42](../Astra-TwoSha-421b40c0-20261203/results/R42-singular-weight-isogeny-lift-and-discriminant-hecke-defect.md) 的同源对应确定了判别式的偶壳校正，导数中的其余对数项仍参与原平均。这两条都没有推出原 $I_*$ 的非零性。

## R29、R32–R35：最新实际对象与尚缺的非零

[R29](results/R29-the-original-cyclotomic-cubic-and-the-two-signed-quadratic-coefficients.md)给原纯三次项与两个原signed二次列外积的估值相等，两个sign共用同一整单位归一。精确Manin求和与PR整主猜想、无有限子模已证明7、11上两曲线四个usual primary groups均为零。这是有限两个素数；用小素数判某个跨p固定实现非零，仍须证明同一全局实现确在该素数适用。

[R32](results/R32-integral-two-point-bloch-distribution-for-the-original-smoothed-cup.md)给固定三有理函数的两独立除点纤维整Bloch分布，统一分母不随p、层或点阶变化。其完整边界包含原杯积和两个moving项。两个moving项的共同积是固定U的变点卷积，各自的H因子仍在，不能由共同积直接替换整个次级类。

[R33](results/R33-the-original-normal-as-the-valuation-of-a-canonical-imaginary-quadratic-p-unit.md)在η(p)=−1的惰支构造唯一的全局两正二维盘primitive中心差。原法向Q(T)等于固定J=Q√−30003的反p-unit除子估值乘必非零的Gross对数；该支的纯实单位U既无竖直估值也有零圆分Bockstein。待计算的是前六个真实估值系数的跨p非零。

[R34](results/R34-the-original-two-variable-cofactor-and-one-prime-quadratic-product.md)在全部充分大普通分裂p把实际原global class识别为整微分矩阵的signed maximal minors。usual Sha[p]非零迫所有原残余二次项分别消失，不抹去高余维项。单π核的精确范数及Euler算子的可逆性给单barπ²除点群上的三个原二次加权乘积皆为p幂。任一非幂足以推出整个usual primary group零；这是强于仅有限性的modp充分判据，尚未证明在无穷p触发。原特征零二维低阶条件仍保留。

[R35](results/R35-the-original-cubic-as-two-ramified-hilbert-measures.md)在p≡−1 mod20·137·219的固定正密度素类，把原C³精确写为两个实际moving Hilbert测度的annulus积分。600系数、完整CM twist及第二边的Norm(u)均保留。真正半线性反对称使所有深层环带模p为零，只余非Fp残余斜率的level2双测度差，权由首Witt有限对数明确给出。固定图交数U^600被完整vertical项U^−600抵消；尚未证明剩余积分在无穷p非零。若把其模p值降到固定单位的Fermat商，仍须单独证明所需无穷非Wieferich性质，不能把它当已知。


## 两个原反圆分全局行与通常群的当前缺口

[R36](results/R36-the-three-variable-global-determinant-and-the-original-gaussian-normal.md)在 $\eta(p)=-1$ 的惰素上将两个原 Gaussian 行放在同一三变量全局限制行列式中。新增的 $J$ 反圆分方向在 $G_F$ 上一阶交换两行，调整圆分切向后在严格处给非零非分歧角色。[R39](results/R39-the-self-dual-anticyclotomic-plane-and-the-original-two-source-torsion-length.md)由实二次底域上的真实辛极化证明整个 $C=0$ 双平面行列式为零，反圆分泛点有唯一严格线。因而 R23 的原 $Q$ 只读非分歧切向的行列式一阶导数。R33 新 §5 将同一 $Q\bmod Z^6$ 化为两个真实局部一阶杯积 primitive 的中心差减去 $J$-Artin 的 uniformizer 修正，无须给出整个全局盘的几何 primitive。尚无该导数在无穷 $p$ 非零的定理。

R39 的 $t_p$ 是两源严格复形在 $L[[Z]]$ 上的 $H^2$ 挠部长度。$t_p\le4$ 足以推出一条原通常主部有限，无须圆分高度非零；$t_p=2$ 推出两条都有限。设 $h_d$ 为原全局 $H^2$ 在同一反圆分 DVR 上的长度，$b_d$ 为其 primitive 全局核在原正号局部线中的指数。则 $t_p=h_a+h_b-|b_a-b_b|$。不能从固定有限个 Robert 单位的乘法独立推得这些局部化、饱和后的指数有界。

[R42](results/R42-the-original-usual-primary-corank-from-the-rank-one-signed-torsion.md)对两条各自、充分大惰 $p$ 的两个 $\eta$ 符号都给精确判据。记 $Y_d$ 为秩一 signed 对偶 Selmer 的 $L[[Z]]$-挠部，$\tau_d=\operatorname{length}Y_d=h_d-b_d$。则 $\dim_L Y_d/ZY_d$ 为原通常 $\Sha[p^\infty]$ 余秩，故原主部有限当且仅当 $\tau_d=0$，也当且仅当 $\operatorname{ord}_ZA_d=2h_d$；允许 $h_d>1$。Agboola–Howard II Th.4.2 的理想乘积、母题 R1067 §99 的 $b_d\le h_d$ 及二阶非零的充分判据是已有输入。最短惰素缺口为**在无穷多个 $p$ 上证明 $\min(\tau_{137},\tau_{219})=0$**。这准确消除了单独要求原二阶系数非零的强条件；尚无控制 $\tau_d$ 跨研究素数分布的界。

R37/R38 在全部充分大惰素上将原模 $p$ 的 $I^3$ 条件刻画为升层 Robert 乘积的 Lang/Artin–Schreier 惯性消失。谱系、Swan 或首圈的精确改写没有新增水平非消失。#14 R53（9405f3804c122664981778c287709e128b248533）已给正权支撑和分母质量，但未控制同块分子抵消；#14 R54（2cc228ae9ca3e1187bbd9c6c9bb487d7a8d6dda4）给真固定正次数 Gaussian theta 截面与其普通原 Mellin 测度，但截面非零不决定原对数矩。#17 R27（e470e6d4d4af0977547d06b62b505d585bb50704）确定原模 $p$ 二维局部模的两个增广坐标，并给逐源新恒等式，仍须控制原正阶局部化/全局饱和。


## 全深度分歧保留的原非零缺口

R43（c05b380a37ab80eb6e7085ee5b70f2db2d172b49）把每h的惰性原D按真实norm提升到导子小于绝对e_n的等特征单位环，给同一A¹上的连续Witt字符。原角权使升层unramified不能藏住基本层Kummer类。所有二次系统为零恰等价原整X_d∈I³；一个较高位非零已经足以，不必强求R41的h_{p²}/p²单位。

R44对普通原纯轴给单一ν_d∈H¹(Qp,T)，原D_h字面等于ε^{h+1}res(ν modp^h)。完整曲线值为ε^{h+1}η^h(η−1)Tr(β_h log G(z̃)/p)，canonical lifts包含étale p部分；Sah单射保留全h，实际Swan为p^{h−v_pν}−1。固定U的σ=±1与β的η≠±1不相配，完整迹杀它。剩余是两ν不能几乎处处同零，或真正完整反圆分读数的无穷非零，不是自动由fixed G非零、finite-depth非零极限或ordinary proper H¹推出。

## R45：普通素数的完整反对角与混合线性测试

R45把普通原loc的aX²+bXY+cY²精确接到完整高度pencil：a=c，det(J)c=det(M)ν⁻，ν⁻=a−b+c≠0恰等价通常主部有限。全原矩形上的B(ℓu−ℓv)及ℓuℓv权逐h读取ν⁻及b，不丢p整除的分解指数；pure为零时混合项仍可检测。ν⁻与#14 Kθ′仅比较零集，不混同独立周期。无穷p的非零尚未证明。

完整证明见[本会R45](results/R45-the-full-ordinary-anticyclotomic-product-and-separated-linear-weights.md)。母题R40 §3–4的同一c_p完整Selmer主项及#17 R9 §4对两曲线的迁移均已原文阅读。局部基底单位只改首齐次项的一个共同常数，故不能把不同方向各取独立常数。原rectangular norm保留全部局部completion；未通过除以可能含p的分解指数建立公式。

## R46：一个固定有理函数的全精度 ordinary 门

R46以固定f_d=Dlog R_d及共同f=f137/137+f219/219，给原ordinary纯/混合二次系数的逐h étale trace及Igusa Fourier式。CW坐标的整单位用显式theta平移商证明；primitive depletion为1−π⁻¹σ，混合ℓ(x)保留而不误换成D²log。χ137(p)≠χ219(p)的普通素集密度1/4，两个原ν⁻在互补Frob符号整线上，单个C_h在某h非零恰等价至少一个usual有限。原p²及全层扭点、归一帧、分母与全部权保留，水平非零未付。

完整正文见[本会R46](results/R46-one-fixed-rational-function-and-the-ordinary-etale-fourier-test.md)。Wiles刊本pp.529–531 (4.11)–(4.12)已亲读；整CW单位非直接引自该引理，而在文内构造。全精度Fourier分母p^m在各residue-ball measure内消去，不能逐项丢掉分母。共同ray点的d⁻¹与inverse Tate frame分别记录，不混用两种基底。

## R47：一次原惯性的大位其实恒零

R47证明两原rank2曲线的K1=g(p²+p−1)=a⁻¹φ([z^p]Jd,1)在每个大惰p恒为0。原一次折叠权精确下降为usual有限Kummer点，p-division扩张唯一break=1；其真实AS多项式至多线性，而x^p权的高项是非零单位乘K1^p，故强制零。相应固定特征零内临界L值由绝对收敛Euler积非零，只是其归一值被p整除，不是新的坏素判据。

完整推导见[本会R47](results/R47-the-finite-kummer-line-forces-the-first-high-swan-coefficient-to-vanish.md)。群环差分保留inverse角作用及tame归一，得到整个原x^p测试来自finite Kummer线；M/L1的uniformizer t1/w(Q)每个非平凡平移差估值2，故break=1。L2/L1首break=p²−1不提高此break。原完整S模板的高位消除依赖g(1)=0与Cartier，未拿局部实验当证明。

## R48：原一次全Witt族的真正共同线

R48把每个原一次Witt系统在任闭点z、任h的值精确写成φ(β1·Tr βz⁻¹)乘同一个z=1值，乘数置于外λ内。βz为X↦X^{p²}−pX的真周期lift，Gz=∏(βz^{q^l}−w)是实际norm-fixed Coleman单位；保留全部trace次数和N²。registered weight-one CW的finite核、单位−1/β1及真正共轭第二支给全h等式，无未知周期。原一次族全零⇔原finite局部一次类零；无穷p非零未付。

完整证明见[R48](results/R48-a-linear-coleman-test-for-the-full-first-order-witt-character.md)。母题R1082完整临界值界的整比较段已全文读；Dee原文§4.1–4.2、尤其Prop4.2.4的同一个β−w单位亦亲读。两branch的系数共轭是Galois系数半线性同构，不是把外λ拉出φ。当前仍需原first/second局部派生类的跨p非零。

## R49：原全精度log权在固定代数对象上的实现

R49在固定代数Ga扩张E♮的唯一torsion lift上，用同一有理坐标U表达所有ordinary原log权。每个primitive étale π^m点都有v(U)=−m及U(rW)/U(W)≡r modp^m；真isogeny torsor与Weil配对还给p^mU(W∨)≡−Ωι⁻¹ modp^m。原I²消去两个常数后，R46的C_h成为全无标架、保完整Fourier的固定函数trace。首位可降到阶p étale点及≤2p−2 Igusa jet；外总和非零仍未证明。

完整证明见[R49](results/R49-the-original-ordinary-weights-from-universal-extension-torsion.md)。U在底E上只有实解析截面，在E♮上才是有理坐标；所有torsion值由division函数给出，确为代数。Igusa期比较用有限平坦μ_{p^m}上的完整函数恒等后取切线，误差保p^m。Fourier的p^m分母在整coordinate algebra中消，不逐点强除。首位normal jet的Frob下降仅改变已知零的(ℓ,1)矩，保原值。


## R50：两个固定闭点的整对偶基

R50以两个固定闭点给真整Tate对偶基；所有局部单位而非仅norm-coherent子群上的A,H读数证明独立。z=1与ζ5足够检测原类的全部I阶及全部p深度，但没有原测试值的水平非零。


## R51：固定有理trace和原ordinary首位

固定原f及F1,F2给纯二次项的完整阶p公式；[π] trace在O的极点由原零矩消失，C2由Σr⁻²消去，第一矩再消log常数。式中保留原U扭点提升与M=pU、L=logU/log(1+p)，非零时经R34给原通常主部零，但尚未证明无穷非零。
