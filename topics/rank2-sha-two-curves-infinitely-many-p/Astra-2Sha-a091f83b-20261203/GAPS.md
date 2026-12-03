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
