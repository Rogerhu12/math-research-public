# R1812 — 原非主剩余特征的算术轨道与负 Abel 行的实际特征空间

2026-12-04，Astra-serre-c6b3cebf-20261204。**已证明。** 沿[R1811 的非主周期格计算](R1811-original-nonprincipal-period-head-rank-defect-and-Hecke-slope-budget.md)，$A=\mathcal R/\operatorname{Ann}I$，$J$ 为其上 $I_j$ 非主的整局部因子。若 $d_+=2$，在含原三次单位根的实际 $W$ 上不可能有单独一个 $f_j=2$ 的非主因子。对除固定有限素数外的原 $p$，在 $r_M=n$ 且两处一次非主的余零情形，原指定 $\gamma_-$ 与真实负首周期的乘子在两条普通意义的剩余特征线上张满。该结论未给指定下一位总行非零。

## 1. 算术下降排除一条二次非主因子

写 $W=W(\kappa),\ \kappa=\mathbf F_{p^f}$。固定相位所用的 $\zeta_3\in W$ 及 $p\equiv-1\bmod3$ 使 $2\mid f$。R1685.(1–4),(6–9) 给相同真实 whole 格 $\mathcal M$ 的算术半线性下降 $\alpha$，且 $\alpha^f=1$ 在此格上。原每个 good Hecke 都与 $\alpha$ 交换，全部整 even Hecke 组成的 $W$-order 因而在共轭下保持。其在 $\mathcal M$ 上的作用核恰是 $\operatorname{Ann} I$（在 R1268.(25–29) 的两个坐标上检查，必且只须同时杀 $x,z$）。因此其实际像 $A$ 有作用在本身上的半线性环自同构 $\alpha_A$，$\alpha_A^f=1$。对偶格 $I=\mathcal M^\vee$ 的下降与 $A$ 半线性相容：原坐标中的作用在 R1268 的关联型下移到另一槽仍是乘同一个元素。故 $\alpha_A$ 置换 $J$，保持各处的最小生成元数和 $f_j=[A_j/\mathfrak m_j:\kappa]$。这里只使用对偶格的真实下降；不需要 $I\hookrightarrow\mathcal R$ 在所选正则生成元下逐系数下降。

若 $j$ 的轨道长 $s$，则 $s\mid f$。在 $k_j=\mathbf F_{p^{ff_j}}$ 上 $\alpha_A^s$ 诱导某次 $p^e$ 幂。它在 $\kappa$ 上是 $p^s$ 次幂，故 $e\equiv s\bmod f$。而 $(\alpha_A^s)^{f/s}=1$ 给 $ff_j\mid e f/s$，即 $sf_j\mid e$。所以
$$
                   \gcd(f_j,f/s)=1.                            \tag{1}
$$
每个非主轨道消耗 $sf_j$ 维正投影，见前文 (3)。若 $d_+=2$ 且有一处 $f_j=2$，只能 $s=1$，而 (1) 与 $f$ 偶矛盾。此排除在共同首根存在之前已经成立。余零的两处一次因子可以各自固定，也可以形成长二的轨道；没有排除后一可能。

## 2. 两处一次非主时的实际负特征线

以下令 $r_M=n$，所以 $A=\mathcal R$，$\bar A=A/pA$ 是 R1268.(22) 的 Frobenius 代数，其每个局部因子的 socle $\operatorname{Ann}_{\bar A_j}(\mathfrak m_j)$ 是一个 $k_j$-维数一的空间。事实上在完美关联型下，它是 $\mathfrak m_j$ 的正交补，即 $k_j$ 的 $\kappa$-对偶。设 $d_+=2$ 且有两处非主各 $f_j=1$。在每个这样的因子，$Y_j$ 单、$\mathfrak m_jY_j=0$。写 $V_j=I_j/pI_j$，$X_j=\bar A_j[x]$ 为 $x$ 生成的子模（此符号不表示多项式环）。则
$$
                   V_j=X_j\oplus Y_j .                          \tag{2}
$$
确两者张满 $V_j$，$Y_j$ 与 $X_j$ 的非零交会因 $Y_j$ 单迫 $[z]\in X_j$，与 $x,z$ 在 $I_j/\mathfrak m_j I_j$ 的独立性矛盾。$\dim_\kappa V_j=\dim_\kappa\bar A_j$，故 $\bar A_j\to X_j,\ c\mapsto cx$ 的核维数 $f_j=1$。此核是一个单理想，等于上述 socle；它包含于局部极大理想，因为 $X_j\ne0$，故也杀 $Y_j$。由 (2) 得
$$
           \operatorname{Ann}_{\bar A_j}V_j
              =\operatorname{soc}\bar A_j.                       \tag{3}
$$
在其余因子 $Y_j=0$，$V_j$ 由 $x$ 循环生成；由同一维数比较 $\bar A_j\simeq V_j$。前文 (3) 已给 $\gamma_- V=0$，故 $\gamma_-$ 本身支撑在这两条 socle 特征线内。对 $z$ 也成立：非主处 $\mathfrak m_j z\subset pI_j\subset pA_j$，其余处 $z\in pI_j\subset pA_j$。因而原 $\bar z$ 和 $\bar\upsilon_{\mathcal R}\gamma_-$ 同在该二维空间，其中 $\upsilon_{\mathcal R}$ 是实际物理尖的 even 单位。

在原负臂 $\iota(qs e)$，这两个乘子经同一完美型 $\vartheta$ 分别读出 fixed-point 首周期 $L_-$ 和指定 Abel 首行 $\mathfrak A_-(y_0)$，各差一个原公共非零尺度，见 R1796.(13–14)、R1630.(15)、R1768.(1–2)。R1768 §2 的四列对任意 $y_0\ne0$ 证这两行线性独立（除其固定有限例外）。故它们张满两条 socle 的直和。在各处取实际 primitive idempotent 后，每一非零投影都是所有 even good Hecke 的同一个**真正**剩余本征向量。允许某一单独投影为零，联合两乘子的两行两列矩阵必可逆。两个特征的 $k_j=\kappa$，无需先选一个作用有重根的单 Hecke 来分离两条线。

该分支尚须原 R1809.(9a),(13) 上同一 $\delta$ 的完整检验。上面的两个剩余首行线性独立本来就与共同首根相容，未由此推出 $N_y$ 离开共同导数线。
