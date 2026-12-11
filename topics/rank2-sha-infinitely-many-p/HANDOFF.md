# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：066a15211bf8ef3b09db5c23a06e8f19a3bf4b00

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- 主曲线 $A:y^2=x^3+225$，$K=\mathbf Q(\sqrt{-3})$。R1944 用秩零 $R_+:y^2=x^3+5625$，在两型研究素数及所有深度以原二元矩生成通常群的第零 Fitting 理想。仍须无穷多个 $p$ 在某精度原矩非零。
- R1996 的同一 CM 轨道交替产生 $A$ 与秩一 $B:y^2=x^3+2025$ 的导数。R2011、R2012 交换源 $C_0:y^2=x^3+25$ 与 $A$ 得真实伴点商。R2016、R2017、R2022 给原分裂辅助的中心值与通常群。R2028 在所有精度有同一个 $c(p)\in\mathbf Z_p$，$2v_p c(p)$ 恰为通常主部长度，两列固定的环类点除以 Galois 差分所得有理向量，其分母的素数支撑各自就是 $c(p)\ne0$ 的素数集（去固定例外）。须证其中一列有无穷多个分母素数。
- 惯性研究素的原判据是度 90 截面 $C=a_{225}$ 的 $N_p(0)\ne0$ 或原整图坐标 $F'_p(0)\ne0$。R1991 在原反圆塔内至多一条通常 Tate 线主化。R2004 的 Robert 类已除以单个 $F_p$ 成为整全局类。R2014、R2015、R2020、R2024、R2025 由充分高反射域的联合迹核读原 Selmer 所有层。R2029 以同一 theta 杀整余挠格。R2030、R2031 给真实野层商及其有向一次项。R2034 至 R2036 由两塔定下同一跨素数标尺。仍须使原整类在无穷多个 $p$ 的底层非零。
- R1984、R1987、R1993 给原角微分减 CM 列的整超收敛原函数与单点余式。R2008 至 R2010、R2018 付物理参考与两轴精度。R2000 用合数导子乘积读多处任意位，R2001 的固定有理级数前缀分母增长指数是所保留的通常主部有限的惯素数个数的一半。仍缺超多项式增长。
- R2006、R2007 用标记四元球将单一 $\pi_{144}\Omega_n$ 首系数 $X_n$ 化为两固定 Hurwitz 导数除以真实四变量范数。$6\mid n>0$ 的 $u_n(C)$ 全非零。R2013 的 $v_p(X_{(p+1)p^j})$ 最终斜率为 $1+\mathrm{ord}_0 N_p$。R2019、R2021、R2023 给全二项式的进位与移位。R2026、R2027 在同一 $n=J!$ 读每个保留惯性处的原极限、普通处的实际 Euler 因子及同时分子下界。R2032、R2033 识别真实范数为单个伴随值且定下其有理整数尺度。仍缺约分后的外分母上界或无穷多个素数处斜率恰一。
- 另有固定 $389\mathrm a1$ 的 R1958 分歧二次矩，须无穷多个 $p$ 使原 theta 阶恰二。R1995 的判别式 $-119$ 混合迹、同时同阶辅助素簇的 Heegner 导数点无界阶、同域的标记单位和原整 Brandt 二元表保留在问题页。计算只在公开仓库 Actions 跑，复算入口见各结果。

终端多次断开时由 Actions 部分克隆续推，恢复后接回终端。

## 新增数学结论

### R2033：The exact adjoint Hecke value in every sixfold physical Hermitian norm

比较同一原 Gram 与 Bannai–Kobayashi 原定理在所有普通分裂旧射线的两个 Euler 因子，将上一稿的有限 Hecke 临界值和逐个 Fourier 分离到唯一 η144^−2 角色。2、3、5 的全部局部项在 6 倍角常定，得到完整 G_n/G_0=(n+1)! c^n L(1,Ad f_n)/L(1,Ad f_0) 及消周期的二倍角比。 全部比例降到正有理数，2、3 亦只有固定分母；以初等格点角估算及 Euler 正性精确给出清分母整数的总对数到 O(log log n)。[完整证明](results/R2033-the-exact-adjoint-hecke-value-in-every-sixfold-physical-hermitian-norm.md)。

### R2034：The fixed square of the two directed Selmer coefficients and the full wild companion norm

两条原有向 Selmer 行的平方仅差一个固定非零有理数。完整野层点商范数、两秩零 Rubin 行的增广归一及原单 theta 同时给出整条函数等式；利用两研究素数的深原始周期和每个惯素处首个实际非零系数，使标尺下降到有理数。允许底层两行均为零。[完整证明](results/R2034-the-fixed-square-of-the-two-directed-selmer-coefficients-and-the-full-wild-companion-norm.md)。

### R2035：The single companion line on mixed wild layers and its interpolation in each prime

固定任意多个惯素数奇野层，另选第三类素数作两次真实辅助导数，证明交换伴点非零时同角色点空间恰一维、互补投影为零。商的复共轭相位与高度比例常数均固定。再加任一新野素时可用同一组全局 Kummer 评价作分式插值，含旧非平角色的原点和例外专化。[完整证明](results/R2035-the-single-companion-line-on-mixed-wild-layers-and-its-interpolation-in-each-prime.md)。

### R2036：One orientation for all inert primes by interpolating in two different wild towers

将原始 $225$ 与 $25$ 的同一 degree-360 角读数，在已保留另一野素角色后用有理 Weyl 平移重新插值。两座野塔按相反次序取同一非零混合角色，去掉逐素符号。由此 $\Theta_p=2\lambda\bar\xi\,k\,G_p^\iota$，且全部保留惯素数有同一 $k\in\mathbf Q^\times$ 使 $c(p)=k\,s_{\rm nat}(p)$，不假定底层已非零。[完整证明](results/R2036-one-orientation-for-all-inert-primes-by-interpolating-in-two-different-wild-towers.md)。

### R2037：The Kronecker diagonal and all negative integer terms of the original Gram

原范数恰是一个固定代数 Kronecker 核的偏对角。每个剩余类的全部进位由一个整解析函数及指数衰减的 $C_h/(d+h)$ 给出，$v_p C_h\ge(p-3)h-b$，首项再多一位。首项剩余由一条除点有理函数读出，零移位时再经 Cartier 降为 $p-2$ 阶。[完整证明](results/R2037-the-kronecker-diagonal-and-all-negative-integer-terms-of-the-original-gram.md)。

### R2038：Canonical integral differences in the full odd ring class point lattice and their first unbounded denominator

在固定伙伴曲线 E2025 上，实际奇层参考点生成整个饱和 Mordell–Weil 分量。原标点的唯一迹零反差分在真实首阶以前全局整且逐层范数相容，首阶处的整分母精确按半层增长；两枚固定好素将实际扭点统一消去。[完整证明](results/R2038-canonical-integral-differences-in-the-full-odd-ring-class-point-lattice-and-their-first-unbounded-denominator.md)。

### R2039：A single split ray logarithm with its exact sign at every auxiliary depth

固定另一惯素数的一枚非零奇层角色标记。在它对 $\mathfrak s$ 非平凡的全部活跃分裂辅助 $s$，用实际 split Weil 平移、相反轴 Fourier、混合点与标记处的 Euler 迹消去每枚角色的独立符号，得到 $\sum_x\ell_s(x) f_A(x)=c(p)\Delta_{s,h}/k\bmod p^h$，$f_A$ 是原 225 截面在 $E_1[\mathfrak s]$ 的刚化值。任意大惯或裂 $p$、任意 $h$ 都可正密度取标记非平凡且行列式为单位的 $s$，读数保留通常主部的精确阶。[完整证明](results/R2039-a-single-split-ray-logarithm-with-its-exact-sign-at-every-auxiliary-depth.md)。

### R2040：The split point derivative and the elliptic theta logarithm in the fixed Mordell–Weil pairing

在任意 $p^h\mid s-1,\ p\nmid\#A(\mathbf F_s)$ 用真实 $D_r$ 混合类与处处紧的 Poincaré 纤维同提，计算全部局部障碍，得 $D_sW_{B,s}=2(a_s(C)-\delta-\bar\delta)\bar\xi\,c(p)H_sQ$。若 $B,C$ 也非异常，去掉前稿的额外标记及活跃条件，原单射线一阶和精确为 $-(\psi_A(\mathfrak s)-1)c(p)H_s/(\lambda k)$。$2H_s$ 是旧固定标记的实际驯配对，未改变其 Euler 因子或擅取平方根。[完整证明](results/R2040-the-split-point-derivative-and-the-elliptic-theta-logarithm-in-the-fixed-mordell-weil-pairing.md)。

### R2041：The original divided inert coefficient in a mixed weight-one theta series with a fixed algebraic numerator

原 C 与 S 的混合一元 theta 在固定权一形式中精确给出惯性除 p 首位。除去两个 Picard–Fuchs 周期后固定核具有代数分子，每个充分大特征零系数非零，首 Hankel 子式全有限位分母对数为 O(m²)。[完整证明](results/R2041-the-original-divided-inert-coefficient-in-a-mixed-weight-one-theta-series-with-a-fixed-algebraic-numerator.md)。

### R2042：Separation of the two primitive central value distributions in every sufficiently deep wild layer

原 ψ225、ψ25 在野性精确导子上的中央值权渐近分离，亲和度至多 (log E)^(−1/4+o(1))，E=(n/(p+1)−1)log p。真实伙伴商及其倒数各自的最大值至少 exp(c√E/log E)，从而真整点反差分的参考点表达也有同一量级的系数下界。[完整证明](results/R2042-separation-of-the-two-primitive-central-value-distributions-in-every-sufficiently-deep-wild-layer.md)。

### R2043：The physical mixed theta is entirely dihedral cuspidal and its first norm shell gives the horizontal exponent

完整旧环面在九十维真一元空间中无重数，物理 S 与 C 角色正交。原 mixed theta 完全落于二面体尖点分量，水平系数的精确衰减指数等于真实首非零范壳除以270。[完整证明](results/R2043-the-physical-mixed-theta-is-entirely-dihedral-cuspidal-and-its-first-norm-shell-gives-the-horizontal-exponent.md)。
