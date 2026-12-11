# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：6bef6f4e660d2fe64db31a9b4a14d3b67372b5fa

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- 主曲线 $A:y^2=x^3+225$，$K=\mathbf Q(\sqrt{-3})$。R1944 用秩零 $R_+:y^2=x^3+5625$，在两型研究素数及所有深度以原二元矩生成通常群的第零 Fitting 理想。仍须无穷多个 $p$ 在某精度原矩非零。
- R1996 的同一 CM 轨道交替产生 $A$ 与秩一 $B:y^2=x^3+2025$ 的导数。R2011、R2012 交换源 $C_0:y^2=x^3+25$ 与 $A$ 得真实伴点商。R2016、R2017、R2022 给原分裂辅助的中心值与通常群。R2028 在所有精度有同一个 $c(p)\in\mathbf Z_p$，$2v_p c(p)$ 恰为通常主部长度，两列固定的环类点除以 Galois 差分所得有理向量，其分母的素数支撑各自就是 $c(p)\ne0$ 的素数集（去固定例外）。须证其中一列有无穷多个分母素数。
- 惯性研究素的原判据是度 90 截面 $C=a_{225}$ 的 $N_p(0)\ne0$ 或原整图坐标 $F'_p(0)\ne0$。R1991 在原反圆塔内至多一条通常 Tate 线主化。R2004 的 Robert 类已除以单个 $F_p$ 成为整全局类。R2014、R2015、R2020、R2024、R2025 由充分高反射域的联合迹核读原 Selmer 所有层。R2029 以同一 theta 杀整余挠格。R2030、R2031 给真实野层商及其有向一次项。R2034 至 R2036 由两塔定下同一跨素数标尺。R2038 给实际全局整点逆差分的临界分母。R2042、R2044 付深层原权分离与超越性，仍须使原整类在无穷多个 $p$ 的底层非零。
- R1984、R1987、R1993 给原角微分减 CM 列的整超收敛原函数与单点余式。R2008 至 R2010、R2018 付物理参考与两轴精度。R2000 用合数导子乘积读多处任意位，R2001 的固定有理级数前缀分母增长指数是所保留的通常主部有限的惯素数个数的一半。仍缺超多项式增长。
- R2006、R2007 用标记四元球将单一 $\pi_{144}\Omega_n$ 首系数 $X_n$ 化为两固定 Hurwitz 导数除以真实四变量范数。$6\mid n>0$ 的 $u_n(C)$ 全非零。R2013 的 $v_p(X_{(p+1)p^j})$ 最终斜率为 $1+\mathrm{ord}_0 N_p$。R2019、R2021、R2023 给全二项式的进位与移位。R2026、R2027 在同一 $n=J!$ 读每个保留惯性处的原极限、普通处的实际 Euler 因子及同时分子下界。R2032、R2033 识别真实范数为单个伴随值且定下其有理整数尺度。R2037、R2047 付 Kronecker 偏对角全部负整数项及首个强制非零项，仍缺无穷多个 $p$ 处零点斜率恰一。
- R2039、R2040、R2045 给原分裂辅助的单射线与 Poincaré 比较。R2046 去掉全部辅助异常，固定行 $J_s^3/(s-1)$ 的分母支撑恰读通常群有限的素数。R2041、R2043、R2048 用混合权一与同一截面的权七 CM 形式读真实首位。须在变研究处给原量非零。
- 另有固定 $389\mathrm a1$ 的 R1958 分歧二次矩，须无穷多个 $p$ 使原 theta 阶恰二。R1995 的判别式 $-119$ 混合迹、同时同阶辅助素簇的 Heegner 导数点无界阶、同域的标记单位和原整 Brandt 二元表保留在问题页。计算只在公开仓库 Actions 跑，复算入口见各结果。

终端多次断开时由 Actions 部分克隆续推，恢复后接回终端。

## 新增数学结论

### R2049：A primitive central value generating the two-dimensional CM division subfield

在每个充分大惯素数的所有充分深真奇层，一个原CM中央值的标定六次幂就在K上生成全部旋分与反圆双塔复合域。奇层 n≥(2+ε)p 时，三条原曲线均一致达到完整 p 部分次数 p^(2n−1)；它们的比值确切消去共同反圆特征。[完整证明](results/R2049-a-primitive-central-value-generating-the-two-dimensional-cm-division-subfield.md)。

### R2050：One fixed integer Brandt table and a product of residue directions detecting every usual primary

将 225 与 25 同射线相乘，用主元归一的酉 Brandt 作用及两轴 Fourier 得单张模 $720$ 整数反对称表 $w$，$Z_s=\prod j^{w_s(j)}\in\mathbf F_s^\times$。点、角一阶式给 $\ell_s(Z_s)$ 在活跃及非异常两型的精确值。令 $Z_s^\ast=Z_s^{a_s(A)-\delta_s-\bar\delta_s}$，则每个充分大 $p$ 的通常主部无限时 $p$ 从不整除这些阶，有限时有无界 $p$ 部分。全程任意分裂辅助，权从固定旧格读出。[完整证明](results/R2050-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md)。

### R2051：The directed norm-one product and independence from any fixed list of algebraic units

用同一整数旧表构造 $Q_s=\prod_{Na+Nb=s,ab\ne0} b^{w(a,b;\pi)}$，有 $NQ_s=1$ 且 $Q_s^2=Z_s^{12}$ 于所选剩余域，列出各分裂素位的实际模形式系数。固定任意有限非扭代数数表，借紧 Poincaré 提升的满 Heisenberg 交换子与常数 Kummer 独立性，可迫 $Z_s,Z_s^*$ 都为 $p$ 次幂而候选及所有共轭无一为之。反向可迫常数全是 $p^h$ 次幂、真实 $H_s$ 为单位，若该主部有限则真表读数的阶有无界 $p$ 部分。[完整证明](results/R2051-the-directed-norm-one-product-and-independence-from-any-fixed-list-of-algebraic-units.md)。

### R2052：An integral Rankin–Cohen form returning the original divided digit at the supersingular CM point

构造真正整的权 7p+2 Rankin–Cohen 模形式，全部 Fourier 展开仅用固定权七 CM 形式、Euler 差及五个 p-单位原函数。除六次 Hasse 后在原超奇异 CM 整局部环正则，取值估值精确等于 v_p(u_(p+1)(C))−1；其未除 Hasse 的截面在完整超奇异除子上另有无条件非零点。[完整证明](results/R2052-an-integral-rankin-cohen-form-returning-the-original-divided-digit-at-the-supersingular-cm-point.md)。

### R2053：A positive circular unit giving the exact anticyclotomic descent of the three primitive CM central values

对每个惯 p 以正圆单位逐层给出原反圆分域的精确 Kummer 生成元，付清惯性变号、首层本原性及全层互反定向。三条原 CM 中央值除以同一单位根后进入实圆分域，有限除子整降并成为主理想。[完整证明](results/R2053-a-positive-circular-unit-giving-the-exact-anticyclotomic-descent-of-the-three-primitive-cm-central-values.md)。

### R2054：A weight-two theta series and the original tangent on its fixed zero divisor

用显式奇截面及共轭晶格变换，将原惯素数除 p 首位精确化为权 p+1 伴随模形式在固定权二尖点形式零除子上的一阶微分。完整 Fourier 公式含原双数 Hecke 角色、非单位 V_(p²) 项与 Hasse 修正，U_p 的一次、二次返回均为精确等式。[完整证明](results/R2054-a-weight-two-theta-series-and-the-original-tangent-on-its-fixed-zero-divisor.md)。

### R2055：The rational square at all split auxiliaries and unbounded residue orders at eighty-nine

单分裂位 Yang 矩阵积分给精确因子 $s$，从两个互素辅助的射线域降出统一正有理数 $\kappa$，故 $\ell_s(Z_s)^2=-12d_0^2\kappa\,\#C(\mathbf F_s)[T^2]\mathcal L_s$。用 R1516 原 89 零主部和 Jaswal 一阶配对，可令三表的 89 阶赋值恰为 $h-e$，同时避开任意含扭固定有限代数数表的所有约化。尚未排除仅限有限素支撑。[完整证明](results/R2055-the-rational-square-at-all-split-auxiliaries-and-unbounded-residue-orders-at-eighty-nine.md)。

### R2056：A complementary diagonal for every nonzero angular residue

以加法式确定超奇异有理原函数的全首窗，进而把 $b>0$ 时 $C_{b,1}$ 的首位精确化为反角色在 $a=p-1-b$ 的真实偏对角。每个固定 $a\equiv4\bmod6$，所有充分大惯素都有 $v_p C_{p-1-a,1}=a-1$，从而在 $n=(p+1)p^j-a-2$ 给出不要求低权范数为单位的精确分母公式。[完整证明](results/R2056-a-complementary-diagonal-for-every-nonzero-angular-residue.md)。

### R2057：Primitive wild central values at logarithmic depth and separation at every positive power of the study prime

在所有充分大惯 p，奇层 n≥80 log p/loglog p 即三曲线每个真 primitive 中央值皆正且三对 Hellinger 重叠均≪1/√loglogp；n≥p^ε 时原 Heegner 商无需重标也两极分离。真角异常核的秩、支撑及单、双 Fourier 测试均统一控制。[完整证明](results/R2057-primitive-wild-central-values-at-logarithmic-depth-and-separation-at-every-positive-power-of-the-study-prime.md)。

### R2058：A single cusp coefficient on a fixed elliptic modular curve returning the original supersingular tangent

把原指定超奇异切向量准确化为固定椭圆模曲线 Y²=X³−1728 的唯一 cusp 在指数 p 的有标记 Fourier 系数。固定双极选择函数及 η⁻⁴ 消掉其余留数；另证未加权 T_p 返回为固定权四 Serre 导数，并指出承载指定切向的 exact 项需要加权。[完整证明](results/R2058-a-single-cusp-coefficient-on-a-fixed-elliptic-modular-curve-returning-the-original-supersingular-tangent.md)。
