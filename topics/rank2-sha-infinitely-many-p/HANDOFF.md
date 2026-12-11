# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：38eb382e1b573622b23841951cfd8558573dbfd7

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- 主曲线 $A:y^2=x^3+225$ 的通常主部仍未在无穷多个素数上证有限。R1944 用秩零 $R_+:y^2=x^3+5625$。两型研究素数及所有深度的原二元矩生成通常群的第零 Fitting 理想。已付同一有限组可共用行列式单位的辅助素数和参考行。仍须无穷多个 $p$ 在某精度原矩非零。
- 在 $K=\mathbf Q(\sqrt{-3})$ 的惯性研究素数，主目标等价于实际度 90 截面 $C=a_{225}$ 的 $N_p(0)\ne0$ 或整图坐标 $F'_p(0)\ne0$ 在无穷多处成立。$F_p$ 用真实参考 $a_{5625}$。R1991 在原反圆塔内至多一条通常 Tate 线主化。R2004 将 Robert 类除以单个 $F_p$ 得到真正整全局类，须证明无穷多处底层非零。R2014、R2015 给原高层点格的绝对指数、实参数上的整下降及有理品种的 Tate 格。固定 $p$ 的深层非零仍未传到底层。
- R1984、R1987 证整个原角微分减固定 CM 列后有整超收敛原函数。物理参考 $R_*=a_{22500}/a_{22500}(0)$ 保同一导数。R1993 在 $E:y^2=x^3+144$ 的仿射管上得到单点余式，R2008 给真实参考项单位的显式阶乘比，R2009 用一个二挠轨道除点平均插值。R2010 把模曲线原物理列的整消去行精度损失精确压到 $\lfloor\log_{p^2}k\rfloor$，R2018 给全精度的两轴取值理想。R2000 由一个合数导子圆锥乘积读多处任意位，R2001 的固定有理级数前缀分母增长指数是原主部有限的保留惯性素数个数的一半。仍缺超多项式增长。
- R2006、R2007 用原标记四元球将单一 $\pi_{144}\Omega_r$ 首系数 $X_r$ 化为两个固定 Hurwitz 导数除以真实四变量范数。正六倍权的 $u_r(C)$ 全非零。R2013 在 $r=d(p+1)$ 无进位 $d+(pd+1)$ 的全族读准分母，在 $d=p^j$ 上斜率为 $1+\mathrm{ord}_0 N_p$。仍须无穷多个研究素数斜率恰一。特征零非零和许多分裂外素分母已排除，均不足以代替此项。
- R1996 的同一 CM 轨道交替产生 $A$ 与秩一 $B:y^2=x^3+2025$ 的导数。R2002 以 $Q=(-9,36)$ 和一个标量 $c_p$ 给出整组模 $p$ 一阶。R2003、R2005 给重复导数旧素修正及伴点提升。R2011 交换源曲线 $C_0:y^2=x^3+25$ 与 $A$，比较同一域的两个增强指数。R2012 在一个分裂辅助素的同一自由伴点模得到商，增强一次项为固定单位乘 $\overline{\xi c_p}$ 和可逆行列式。R2016、R2017 给真实商的中心值及原 Fitting 比较，须无穷多个研究素数上在某深度检测非零。
- 另有固定 $389\mathrm a1$ 的 R1958 分歧二次矩，研究素在 $\mathbf Q(\sqrt{-p})$ 分歧，须无穷多处原 theta 阶恰二。R1995 的判别式 $-119$ 混合迹、同时同阶辅助素簇的 Heegner 导数点无界阶、同域的标记单位和原整 Brandt 二元表保留在问题页。计算只能在公开仓库 Actions 跑，复算入口见相应结果。

终端中断时由 Actions 部分克隆续推，终端短暂恢复后又断线，登记继续。

## 新增数学结论

### R2021：One overconvergent kernel and arbitrarily long consecutive carries in the original marked Gram

构造原四变量 Gram 的单一 p 进超收敛核，与角权倍数 d 无关；全部双 Taylor 余类在变量代换后具有同一次幂。由此付清任意连续进位的真实分母：在 d+pd 无进位时可精确容许再加一产生任意长的进位；特别 n=p^{2h}−1 的原首系数具有最高分母幂 p^{2h−1} 恰等价于原除 p 首位为单位。[完整证明](results/R2021-one-overconvergent-kernel-and-arbitrarily-long-consecutive-carries-in-the-original-marked-gram.md)。

### R2022：Simultaneous two-row split primes and the entire usual primary in the cubic point derivatives

在每个分裂辅助同时指定两行通常 Selmer 值，并使不同字母的四个交叉 Frobenius 全平凡。两共轭素内部无需平凡。原 $B$ 点完整 $k$ 重混合导数的系数范数估值下界是通常 Selmer 最小 $d-2k$ 个长度之和截于 $h$，另选一个有序素数块可在全部前缀同时取等。最小非零模 $p$ 重数为 $d/2$，全深度给出整个通常主部。[完整证明](results/R2022-simultaneous-two-row-split-primes-and-the-entire-usual-primary-in-the-cubic-point-derivatives.md)。

### R2023：The full binomial divisor of the marked Gram at all angular residues

全部权 $n=b+(p+1)d$ 的真实四元范数中，无须假定 $d+pd$ 无进位，即可在一列明示的窄同余类之外除去整个 $\binom{n+1}d$，余商模 $p^{1+v_p(d)}$ 等于 $\mathcal G_b/b!$。一固定正移位 $b$ 满足对所有充分大惯素及一切 $j\ge1$，$p^{2j}X_{(b+1)p^{2j}-1}\equiv X_b\in\mathcal O_p^\times\bmod p$。[完整证明](results/R2023-the-full-binomial-divisor-of-the-marked-gram-at-all-angular-residues.md)。

### R2024：Recovering every finite level of the original Tate–Shafarevich group from joint primitive trace kernels of Mordell–Weil rank one over their order

对任意 r 个充分高的真秩一层，构造定义于 Q 的联合迹核 U_D，证明 #Sha(U_D)[p∞]=p^{2rλ_H}·#M_fin^Q[p^r]^2，同时 # (Sha(U_D)[p∞]/Z)=p^{2i_r}·#Sha(C)[p^r]。i_r 是原点处通常 Selmer 局部像的余指标且对 r 有界；给出原通常群每个 p^r 层的准确秩一合包读数。[完整证明](results/R2024-recovering-every-finite-level-of-the-original-tate-shafarevich-group-from-joint-primitive-trace-kernels-over-the-reflection-fields.md)。

### R2025：The original Selmer group at every finite exponent inside the complete primary group of rank-zero reflection trace kernels

在相反的充分高秩零层，联合迹核的整个通常主部对偶严格等于同一个有限自由 Zp 格 Y_− 模 p^r；固定算子 Z 的核就是原曲线真正的 Sel_{p^r}。两端都用原本地有限线，故无局部标尺损失，并可由 Z 的 Smith 型逐次恢复原 Sha 的全部有限初等因子和可除余秩。[完整证明](results/R2025-the-original-selmer-group-at-every-finite-exponent-inside-the-complete-primary-group-of-rank-zero-reflection-trace-kernels.md)。

### R2026：Simultaneous Gram comparison at factorial weights and the original inert derivatives

取同一权 n=J!，付清原 Gram 在全部充分大惯素数 p≤J−1 的共同高阶整除及任意中间进位。真投影 (n+1)X_n/n 在每个固定惯位收敛至该处已校准的原有号导数，在复位趋零；若原坏素数余有限，则同一非零系数的惯素数分子对数至少为 (1+o(1))log(J!)。[完整证明](results/R2026-simultaneous-integral-gram-comparison-at-factorial-weights-and-all-original-inert-derivatives.md)。

### R2027：The exact ordinary unit mass of the physical four-variable Gram on every split ray

原四变量 Gram 的所有普通单位矩有两个精确 Euler 因子；每处分裂中心质量非零，且仅 E144 的迹为 −1 时恰一价。阶乘权精确覆盖所有小分裂素位。Lichtman 定理在同一分裂类的带权应用给 J^(32√e/15−o(1)) 量级的同一非零原系数对数分子下界，每个所选素数在几乎处处坏时再增加一层。[完整证明](results/R2027-the-exact-ordinary-unit-mass-of-the-physical-four-variable-gram-on-every-split-ray.md)。

### R2028：One signed adelic coefficient without precision loss and the denominators of canonical ring class points

按 R2002 的有向 Tate 行，在所有深度无精度损失地得到同一 $c(p)\in\mathbf Z_p$。更深辅助实现全部旧行，迫交错映射落在通常 Selmer 可除部。所有合格惰、活跃裂点导数及一阶商均有带符号等式，$2v_p(c(p))$ 恰为通常主部长度。系数为零还控制一切裂辅助，故两条固定有理除点序列各自的分母素支撑恰为有限通常主部的素数集（去固定例外）。[完整证明](results/R2028-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md)。

### R2029：An integral single-theta annihilator and the two rational Mordell–Weil directions in the complementary signed lattice

真秩零反射域合包上的 p 单位极化和 Cassels–Tate 配对推出单 theta 原因子 F 杀实际整余挠格 Y。余因子 Δ=F/Z 在整个 Y 上等于由两枚原有理点与有符号高度组成的有向秩二算子；原全局 theta 类的初值就是 Δ 作用于一枚指定本地行。有限情形给真实 usual 主部及 regulator 的整估值恒等式。[完整证明](results/R2029-an-integral-single-theta-annihilator-and-the-two-rational-mordell-weil-directions-in-the-complementary-signed-lattice.md)。
