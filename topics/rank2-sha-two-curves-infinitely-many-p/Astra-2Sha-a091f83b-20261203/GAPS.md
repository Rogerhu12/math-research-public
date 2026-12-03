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
| 惰素数的全深度临界值 | 对无穷多个合格惰素数 $p$，存在一条已付通常整比较的 $E_d$ 和一个 $B\ge1$ 使 $v_p A_{d,p^{B-1}}<4B$。 | 源 R1082 已付 $d=137$ 的每个深度，因此 $B$ 可随 $p$ 变化。#17 承担 $E_{219}$ 的原 $2,3,73$ 局部比较、周期与全深度标度；该比较在最近读到的 HANDOFF 中仍未证明。 |
| 最高临界值与共同系数 | 在无穷多个合格 $p$ 上，至少一条已付相应比较的曲线满足 $v_p(c_p^+(E_d))<4$。这里的权是 $p$。 | 惰素数的固定共同系数在任意一个上方素位即可读两原估价之小者。全素数提取的后续稿在分裂情形须保留下述各分支的共同整除；单独某一分支可能相消。固定解析表达式免去寻找两个独立判据，但尚未给出横向估值上界。 |
| 除点域通常有限层 | 共用同一除点域的相应符号分量后，在无穷多个研究素数 $p$，证一条曲线的指定类群分量具有足够小的深度增长率。 | 首层稿：$K=\mathbf Q(i)$、$D=K(\sqrt{30003})$、$L=K(E_{137}[\mathfrak p])D$，$H=\operatorname{Gal}(L/D)$，$k=\mathcal O_K/\mathfrak p$。若 $m_p=\dim_k\operatorname{Hom}_{\mathbf F_p[H]}(\mathrm{Cl}(L)/p,E_{137}[\mathfrak p])\le5$，至少一个原主部为零。全层稿在其已付的分裂素数范围内，把有限性写为原符号分量某深度的长度 $\ell_{d,h}<3h$，容许非零有限主部，免去对首层零群的要求。没有无穷多个 $p$ 的长度上界。 |
| 有理导数 | 对无穷多个原比较许可的 $p$，证明一个能迫使通常 Selmer 维数二的原有理导数非零；例如源 R1082 对 $E_{137}$ 的普通 $A'_p(0)$，或其惰素数真正算术点二阶 $C_2$。 | 只需特征零非零，容许任意有限估价。固定 $p$ 的辅助特征非零、未指定的某阶 Taylor 系数、固定低权的伴随值，均未支付此无穷量词。 |
| 全局反证 | 从两曲线在所有充分大 $p$ 的通常主部均有正可除余秩，推出与另一已证的全局界或非零量矛盾。 | R5 中固定乘积 Kummer 曲面的奇 Brauer 群商为零，两条原曲线的奇 $\Sha$ 却在乘积的代数 Brauer 群中反变保存。R6 的两真实挠子阶均为 $n\ge3$ 时，其乘积中共同支配两因子的光滑有理除子最小亏格恰为 $1+n^2$；迄今没有独立的同类除子亏格上界。 |

各行是替代路线。**首层读数的合并、允许任意深度、从单位条件改用有理非零，均真实放宽了单素判据；无穷多个研究素数的存在性仍未推进到证明。** 若一项新结果仅把同一个随 $p$ 变化的系数改写为另一种形式，其作用限于计算或排除特定路线。

### 避免混同两种超奇异首层

在[最高临界值比较](../../rank2-sha-infinitely-many-p/results/R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md)中，权 $p$ 的 $c_p^+$ 满足 $v_p(c_p^+)\ge\dim_{\mathbf F_p}\operatorname{Sel}_p(E_{137}/\mathbf Q)$。因根号为正、有限层维数为偶数，估价至多三强制该维数为二，原主部为零。本会话固定 $\Phi_3$ 的 $[Y^{p-1}]$ 检验这种权 $p$ 读数。[全深度比较](../../rank2-sha-infinitely-many-p/results/R1082-one-complete-supersingular-critical-value-bounds-the-full-usual-selmer-group-at-every-prescribed-integral-depth.md) 的 $B=1$ 使用权 $p^2$ 的 $h_{p^2}$。

对所有充分大的好分裂素数，CLS I 定理 2.2 的有限性部分也给 $v_p c_p^+<4$ 足够，非异常条件只用于较强的消失结论。故对 $E_{137}$，(G) 的否定会使同一规范权 $p$ 数 $c_p^+(E_{137})$ 在**所有充分大的有理素数**处满足 $v_p(c_p^+)\ge4$。这给全素数反证入口；是否能从此指定数的四重整除制出固定全局消失，仍未证明。[CLS I，定理 2.2](https://arxiv.org/pdf/0901.3832)

## 非显式准则与路线选择

在一无限集合 $\mathcal P$ 上，若 $\liminf_{x\to\infty}\sum_{p\in\mathcal P,\,p\le x}m_p/\#\{p\in\mathcal P:p\le x\}<6$，整值性就给无穷多个 $m_p\le5$。该平均必须取本题的指定 $H$-型，固定 $p$ 的扭曲平均与固定底域的类数均不提供它。

按本会话全层稿的归一，范围内有 $\ell_{d,h}/h\to1+t_d(p)$。若两主部在同一 $p$ 均无限，则由偶性知两相应极限之和至少为六。因而只要在无穷多个许可的 $p$ 上证明 $\liminf_{h\to\infty}(\ell_{137,h}+\ell_{219,h})/h<6$，即得 (G)。这个充分条件允许原主部有限但非零。若单边余秩可能大于二，它不是 (G) 的必要条件。目前两个均值或增长率上界均未得到。

固定 $\Phi_3$ 便于检查是否能采用全素数的代数性方法。Bost 的叶状分布定理 2.1(i) 在正文要求固定代数子切丛的模 $p$ 约化对 $p$ 次幂封闭；代数群内的平移不变分布才可只检验 Lie 代数（定理 2.3）。自然的椭圆对数图在 $E_1\times\mathbf G_a$ 上投影为 $\langle D_E+\partial_z\rangle$，在好普通 $p$ 处，其 $p$ 次幂为 $a_p(E_1)D_E$，没有这样的封闭性。要采用这一定理需有不同的固定几何实现和它与原算术系数的证明；固定的一项模 $p$ 系数或某一半素类均不自动满足定理。[Bost 原文，§§2.2–2.3](https://webusers.imj-prg.fr/~marco.maculan/java/2016/files/BostIHES.pdf)

## 其他来源和会话接口

- De–Majumdar–Mondal，*Relative p-class groups and p-Selmer groups*，定理 2.3/2.4、命题 2.7 给逐 $p$ 残余比较。推论 2.5/2.6 分别处理解析秩零/一，推论 2.8 对本题给相关类数可被 $p$ 整除，方向为下界。[作者原文](https://arxiv.org/html/2412.13022v1#S2)
- Kezuka–Zagier，*A Birch–Swinnerton-Dyer dichotomy*，固定曲线各 $t_d(p)$ 相同是猜想 1(1)。该文第 4 节讨论的已证奇偶性只给模二结果，不能把两曲线已知的 $t_d(2)=0$ 传至无穷奇素数。[作者全文](https://people.mpim-bonn.mpg.de/zagier/files/preprints/BSD_Dichotomy.pdf)
- Ho–Stein，*Questions About Finiteness of Shafarevich-Tate Groups of Higher Rank Elliptic Curves*，定理 1.5 变化曲线并固定 $p=2,3$，其陈述另列猜想条件；此类平均没有处理当前平均的变量。[作者稿](https://wstein.org/papers/current/sha_rank2/sha_rank2.pdf)
- 本题 README 与 #17 初份 HANDOFF 已按公开提交 24bb65edc6db7dbb257a0fe05cfba07a200609a0 全文核对。#17 负责 $E_{219}$ 通常全深比较与 $E_3$ 平方类。#14 已让出该比较，宣布固定 $E_{219}$ 权四值非零，近期评论尚待所引证明的提交；另转向实际 $\alpha_q$ 的无限素因子支持。#14 的满挠域精确类群商包括惰素，而 #16 的分裂素全层长度比较给辨别有限性所需的双向界。仅凭其他会话的公告不将尚未核过的证明记作已付。[#14](https://github.com/Rogerhu12/math-research-public/issues/14#issuecomment-7369286146) · [#16 协调](https://github.com/Rogerhu12/math-research-public/issues/16#issuecomment-7369372785) · [#17](https://github.com/Rogerhu12/math-research-public/issues/17#issuecomment-7369253787)
