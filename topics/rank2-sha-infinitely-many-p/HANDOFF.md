# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：ea7d80269477a697e8183e1b09d481d707c885ef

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

### R2016：The split ring class system of companion quotients and its exact central value ratio

任意多个合格分裂辅助的同伴曲线点群在整群环上由交换源自由生成。两个源的商满足逐个忘去辅助的分布式。对每个满支撑特征，Yuan–Zhang–Zhang 公式把商的绝对值平方精确化为 $A/C$ 的原始 CM 中心值比乘固定常数，分母和公共 $B$ 导数均非零。各分裂处的归一局部积分同为 $s/(s-1)^2$。[完整证明](results/R2016-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md)。

### R2017：The exact usual primary in the first split coefficient of the actual companion quotient

对任一足够大 $p$ 和任意 $h$，选 $\mathrm{Fr}_{\mathfrak s}|A[p^h]=1$、三次标记和点行列式非零的分裂辅助。原商一阶 $a$ 满足 $(a\bar a)=\mathrm{Fitt}_0(\Sha(A/\mathbf Q)[p^h])$。单导测试行的消失消掉了跨 Frobenius 修正和两条纯二次轴。特别地 R2002 的 $c_p\ne0$ 当且仅当 $\Sha(A/\mathbf Q)[p]=0$。[完整证明](results/R2017-the-exact-usual-primary-in-the-first-split-coefficient-of-the-actual-companion-quotient.md)。

### R2018：Both parities and the complete two-column ideal for physical derivative tests

任意精度 $t$、极点预算 $k\ge36(t+3)$，置 $M=\min(t,\lfloor\log_p k\rfloor)$。杀全导数的整行在原 $f^0,V f^0$ 两列的同时取值理想恰为 $p^{\lceil M/2\rceil}R_t\times p^{\lfloor M/2\rfloor}R_t$。两轴独立可达，原 $Y$ 生成的循环子模长度也由此确定。[完整证明](results/R2018-both-parities-and-the-complete-two-column-ideal-for-physical-derivative-tests.md)。

### R2019：The exact double carry in the original Gram and a reduced denominator at weight index $p^2-1$

对充分大惯素数，首个进位 d=p−1 的原四变量 Gram 整归一恰有二阶 p 因子。故原单 π 在 p²−1 权指数的简约分母含 p 恰等价于 p+1 权的原第一除 p 系数非零，此时 usual 主部有限；证明保留全部旧张量和每一非零 Taylor 余类。[完整证明](results/R2019-the-exact-double-carry-of-the-original-gram-and-the-denominator-at-weight-index-p-squared-minus-one.md)。

### R2020：The eventual order of the whole usual primary group of the primitive trace kernels over the reflection fields

对每个充分大惯性研究素数，所有充分高秩一奇偶层的真反射域迹核 A_n 满足 #Sha(A_n/Q)[p∞]=p^{2(λ_H+t)}，等于原单 theta 类在 Mordell–Weil 格中的指数平方。实变形的整 Poitou–Tate 对偶在专化前识别伴随矩阵两侧格缺陷，逆不同处理实际 Tate 对偶；原曲线无穷素数上的非零仍待证。[完整证明](results/R2020-the-eventual-order-of-the-whole-usual-primary-group-of-the-primitive-trace-kernels-over-the-reflection-fields.md)。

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
