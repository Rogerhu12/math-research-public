# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：74ae9651dc91fb39c6f83d6bbc8736fb08e46cab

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

### R2026：Simultaneous Gram comparison at factorial weights and the original inert derivatives

取同一权 n=J!，付清原 Gram 在全部充分大惯素数 p≤J−1 的共同高阶整除及任意中间进位。真投影 (n+1)X_n/n 在每个固定惯位收敛至该处已校准的原有号导数，在复位趋零；若原坏素数余有限，则同一非零系数的惯素数分子对数至少为 (1+o(1))log(J!)。[完整证明](results/R2026-simultaneous-integral-gram-comparison-at-factorial-weights-and-all-original-inert-derivatives.md)。

### R2027：The exact ordinary unit mass of the physical four-variable Gram on every split ray

原四变量 Gram 的所有普通单位矩有两个精确 Euler 因子；每处分裂中心质量非零，且仅 E144 的迹为 −1 时恰一价。阶乘权精确覆盖所有小分裂素位。Lichtman 定理在同一分裂类的带权应用给 J^(32√e/15−o(1)) 量级的同一非零原系数对数分子下界，每个所选素数在几乎处处坏时再增加一层。[完整证明](results/R2027-the-exact-ordinary-unit-mass-of-the-physical-four-variable-gram-on-every-split-ray.md)。

### R2028：One signed adelic coefficient without precision loss and the denominators of canonical ring class points

按 R2002 的有向 Tate 行，在所有深度无精度损失地得到同一 $c(p)\in\mathbf Z_p$。更深辅助实现全部旧行，迫交错映射落在通常 Selmer 可除部。所有合格惰、活跃裂点导数及一阶商均有带符号等式，$2v_p(c(p))$ 恰为通常主部长度。系数为零还控制一切裂辅助，故两条固定有理除点序列各自的分母素支撑恰为有限通常主部的素数集（去固定例外）。[完整证明](results/R2028-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md)。

### R2029：An integral single-theta annihilator and the two rational Mordell–Weil directions in the complementary signed lattice

真秩零反射域合包上的 p 单位极化和 Cassels–Tate 配对推出单 theta 原因子 F 杀实际整余挠格 Y。余因子 Δ=F/Z 在整个 Y 上等于由两枚原有理点与有符号高度组成的有向秩二算子；原全局 theta 类的初值就是 Δ 作用于一枚指定本地行。有限情形给真实 usual 主部及 regulator 的整估值恒等式。[完整证明](results/R2029-an-integral-single-theta-annihilator-and-the-two-rational-mordell-weil-directions-in-the-complementary-signed-lattice.md)。

### R2030：The integral wild companion quotient and its exact norm at every odd layer

惰性研究素数处把两套真实伴点在奇层逐级整除偶次分圆因子，原点与交换点得唯一整商 $\Theta$。底层 $Q$ 以互反直接生成放宽的整体模，在同一局部 Kummer 线上证交换源的另一投影全零。每个奇层本原角色都有 $|\Theta(\chi)|^2=D_0 L(\psi_{225}\chi,1)/L(\psi_{25}\chi,1)$，常数与裂辅助完全相同。[完整证明](results/R2030-the-integral-wild-companion-quotient-and-its-exact-norm-at-every-odd-layer.md)。

### R2031：The exact wild linear term of the companion quotient from the original inert rows

同一野层伴点商满足有向等式 $\Theta'_Z(0)=2\lambda\bar\xi\,c(p)h_Z(P_1,P_2)$。取真实惰辅助一导兼野塔整类，惯性一阶乘反 CM 的负号，以严格第二槽消去研究处边界。得到 $c(p)/s_{\rm nat}(p)$ 与两条固定角系数的一阶有向比较，未取范数平方根。[完整证明](results/R2031-the-exact-wild-linear-term-of-the-companion-quotient-from-the-original-inert-rows.md)。

### R2032：The physical Hermitian Gram is the CM Taylor expansion of a fixed weight-two Eisenstein series

由完整旧球 Hermitian 密度的 Weyl 变换，把真实 G_n 识别为一固定权二四元 theta 在显式 CM 点的全部 Taylor 系数。旧范一不变性及整范 l 球证明该 theta 全落相等角色 Eisenstein，由此给出含所有旧非单位层与六个主理想生成元的固定 Hecke 临界值有限和，精确确定原投影外部分母的输入。[完整证明](results/R2032-the-physical-hermitian-gram-is-the-cm-taylor-expansion-of-a-fixed-weight-two-eisenstein-series.md)。

### R2033：The exact adjoint Hecke value in every sixfold physical Hermitian norm

比较同一原 Gram 与 Bannai–Kobayashi 原定理在所有普通分裂旧射线的两个 Euler 因子，将上一稿的有限 Hecke 临界值和逐个 Fourier 分离到唯一 η144^−2 角色。2、3、5 的全部局部项在 6 倍角常定，得到完整 G_n/G_0=(n+1)! c^n L(1,Ad f_n)/L(1,Ad f_0) 及消周期的二倍角比。 全部比例降到正有理数，2、3 亦只有固定分母；以初等格点角估算及 Euler 正性精确给出清分母整数的总对数到 O(log log n)。[完整证明](results/R2033-the-exact-adjoint-hecke-value-in-every-sixfold-physical-hermitian-norm.md)。

### R2034：The fixed square of the two directed Selmer coefficients and the full wild companion norm

两条原有向 Selmer 行的平方仅差一个固定非零有理数。完整野层点商范数、两秩零 Rubin 行的增广归一及原单 theta 同时给出整条函数等式；利用两研究素数的深原始周期和每个惯素处首个实际非零系数，使标尺下降到有理数。允许底层两行均为零。[完整证明](results/R2034-the-fixed-square-of-the-two-directed-selmer-coefficients-and-the-full-wild-companion-norm.md)。

### R2035：The single companion line on mixed wild layers and its interpolation in each prime

固定任意多个惯素数奇野层，另选第三类素数作两次真实辅助导数，证明交换伴点非零时同角色点空间恰一维、互补投影为零。商的复共轭相位与高度比例常数均固定。再加任一新野素时可用同一组全局 Kummer 评价作分式插值，含旧非平角色的原点和例外专化。[完整证明](results/R2035-the-single-companion-line-on-mixed-wild-layers-and-its-interpolation-in-each-prime.md)。
