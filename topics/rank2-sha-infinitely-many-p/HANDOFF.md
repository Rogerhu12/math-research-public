# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：fc222019cce558419f9f4f057c40beaea58e1afd

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- 主曲线 $A:y^2=x^3+225$，$K=\mathbf Q(\sqrt{-3})$。R1944 用秩零 $R_+:y^2=x^3+5625$，在两型研究素数及所有深度以原二元矩生成通常群的第零 Fitting 理想。仍须无穷多个 $p$ 在某精度原矩非零。
- R1996 的同一 CM 轨道交替产生 $A$ 与秩一 $B:y^2=x^3+2025$ 的导数。R2011、R2012 交换源 $C_0:y^2=x^3+25$ 与 $A$ 得真实伴点商。R2016、R2017、R2022 给原分裂辅助的中心值与通常群。R2028 在所有精度有同一个 $c(p)\in\mathbf Z_p$，$2v_p c(p)$ 恰为通常主部长度，两列固定的环类点除以 Galois 差分所得有理向量，其分母的素数支撑各自就是 $c(p)\ne0$ 的素数集（去固定例外）。须证其中一列有无穷多个分母素数。
- 惯性研究素的原判据是度 90 截面 $C=a_{225}$ 的 $N_p(0)\ne0$ 或原整图坐标 $F'_p(0)\ne0$。R1991 在原反圆塔内至多一条通常 Tate 线主化。R2004 的 Robert 类已除以单个 $F_p$ 成为整全局类。R2014、R2015、R2020、R2024、R2025 由充分高反射域的联合迹核读原 Selmer 所有层。R2029 以同一 theta 杀整余挠格。R2030、R2031 给真实野层商及其有向一次项。R2034 至 R2036 由两塔定下同一跨素数标尺。R2038 给实际全局整点逆差分的临界分母。R2042、R2044 付深层原权分离与超越性。R2049、R2053 给三条原值的双塔标尺，取比时反圆因素约掉。R2057、R2061 证三曲线大惯性素数 $p$ 的全体奇层 $n\ge40\sqrt{\log p}\log\log p/\log\log\log p$ 真本原值非零。仍须使原整类在无穷多个 $p$ 的底层非零。
- R1984、R1987、R1993 给原角微分减 CM 列的整超收敛原函数与单点余式。R2008 至 R2010、R2018 付物理参考与两轴精度。R2000 用合数导子乘积读多处任意位，R2001 的固定有理级数前缀分母增长指数是所保留的通常主部有限的惯素数个数的一半。仍缺超多项式增长。
- R2006、R2007 用标记四元球将单一 $\pi_{144}\Omega_n$ 首系数 $X_n$ 化为两固定 Hurwitz 导数除以真实四变量范数。$6\mid n>0$ 的 $u_n(C)$ 全非零。R2013 的 $v_p(X_{(p+1)p^j})$ 最终斜率为 $1+\mathrm{ord}_0 N_p$。R2019、R2021、R2023 给全二项式的进位与移位。R2026、R2027 在同一 $n=J!$ 读每个保留惯性处的原极限、普通处的实际 Euler 因子及同时分子下界。R2032、R2033 识别真实范数为单个伴随值且定下其有理整数尺度。R2037、R2047 付 Kronecker 偏对角全部负整数项及首个强制非零项，R2056 读全部正移位的反角色，仍缺无穷多个 $p$ 处零点斜率恰一。
- R2039、R2040、R2045 给原分裂辅助的单射线与 Poincaré 比较。R2046 去掉全部辅助异常，固定行 $J_s^3/(s-1)$ 的分母支撑恰读通常群有限的素数。R2041、R2043、R2048 用混合权一与同一截面的权七 CM 形式读真实首位。R2052、R2054、R2058、R2060 用原标记的导数、单个 Fourier 系数和完整 Cartier 列读同一首位。
- R2050 的整数表 $w(a,b;\pi)$ 只用模 $720$ 的旧标签，在 $N(a)+N(b)=s$ 给真乘积 $Z_s^*$，其阶的素数支撑恰是通常主部有限的素数（去固定例外）。R2051、R2055、R2059 给范一提升、全局平方与 $89$ 的无界阶，排固定有限生成群仍未排阶的素数支撑有限。
- 另有固定 $389\mathrm a1$ 的 R1958 分歧二次矩，须无穷多个 $p$ 使原 theta 阶恰二。R1995 的判别式 $-119$ 混合迹、同时同阶辅助素簇的 Heegner 导数点无界阶、同域的标记单位和原整 Brandt 二元表保留在问题页。计算只在公开仓库 Actions 跑，复算入口见各结果。

终端多次断开时由 Actions 部分克隆续推，恢复后接回终端。

## 新增数学结论

### R2057：Primitive wild central values at logarithmic depth and separation at every positive power of the study prime

在所有充分大惯 p，奇层 n≥80 log p/loglog p 即三曲线每个真 primitive 中央值皆正且三对 Hellinger 重叠均≪1/√loglogp；n≥p^ε 时原 Heegner 商无需重标也两极分离。真角异常核的秩、支撑及单、双 Fourier 测试均统一控制。[完整证明](results/R2057-primitive-wild-central-values-at-logarithmic-depth-and-separation-at-every-positive-power-of-the-study-prime.md)。

### R2058：A single cusp coefficient on a fixed elliptic modular curve returning the original supersingular tangent

把原指定超奇异切向量准确化为固定椭圆模曲线 Y²=X³−1728 的唯一 cusp 在指数 p 的有标记 Fourier 系数。固定双极选择函数及 η⁻⁴ 消掉其余留数；另证未加权 T_p 返回为固定权四 Serre 导数，并指出承载指定切向的 exact 项需要加权。[完整证明](results/R2058-a-single-cusp-coefficient-on-a-fixed-elliptic-modular-curve-returning-the-original-supersingular-tangent.md)。

### R2059：An integral square at eighty-nine and unbounded orders modulo every fixed finitely generated group

在固定 $89$ 用两个任意深分裂导子的同一行列式和紧 Poincaré 提升，得到 $[T_s^2]\mathcal L_s=u_{89}\#A(\mathbf F_s)H_s^2/s$，其中 $u_{89}\in\mathbf Z_{89}^\times$ 同时适用所有深度。深的中心换位固定每个常数的根式，使三表除去任意固定有限生成乘法群（可取全部共轭、全部幂）后仍有无界 $89$ 阶。未由此排除固定有限素支撑。[完整证明](results/R2059-an-integral-square-at-eighty-nine-and-unbounded-orders-modulo-every-fixed-finitely-generated-group.md)。

### R2060：The complete Cartier return and Hecke–Faber moments of the original supersingular tangent

原双极标记函数可取三阶稳定子等变，完整加权迹经 U_p 等于原超奇异一导首位乘固定对数微分。降到 j 直线给所有循环 Hecke–Faber 系数的整同余；附以取原函数作标记的方法，将费马商微分移到固定 cusp 函数。[完整证明](results/R2060-the-complete-cartier-return-and-hecke-faber-moments-of-the-original-supersingular-tangent.md)。

### R2061：Oriented products and primitive CM values below logarithmic depth

真三曲线的全部奇层本原中心值非零窗口降为 $n\ge 40\sqrt{\log p}\log\log p/\log\log\log p$。分向取乘积保留完整高度，用随 $p$ 增长的除数函数与短核的独立坐标同时控制均值上下界，得到全窗口两两 Hellinger 重叠 $O((\log\log p)^{-1/2})$。[完整证明](results/R2061-oriented-products-and-primitive-cm-values-below-logarithmic-depth.md)。

### R2062：Positive rational traces for every digit of the original wild derivative norm

任取 m 个不同奇层，原伴点商以正权有理迹恢复导数范数模 p^m。原 E225 互反定号行清一次固定分母后，每个本原值除 2−ζ−ζ⁻¹ 是实全局代数整数；整 Fejér 权给正普通整数，模 p^m 精确读取判别通常主部的原二次系数平方。[完整证明](results/R2062-positive-rational-traces-for-every-digit-of-the-original-wild-derivative-norm.md)。

### R2063：The fixed linear symbol at eighty-nine and its full distribution on the central Galois group

用 $s=19$ 的三元分裂壳证明 $\kappa$ 是 89 单位，以两导子全混合矩阵固定跨导子符号，得 $J_s=\lambda c_{89}(\alpha_s-1)H_s$ 全深等式。给定任意固定扩张，若其与扭点域的复合不包含完整五维 Heisenberg 除法塔（特别是相对 Lie 维数小于五），条件于任意有限层及两椭圆坐标后，原 $Z_s$ 仍在含固定开中心的陪集上均匀。[完整证明](results/R2063-the-fixed-linear-symbol-at-eighty-nine-and-its-full-distribution-on-the-central-galois-group.md)。

### R2064：A fixed harmonic Jacobi series, two fully divisible rows, and simultaneous prime-power returns of the original tangent

在真实固定谐 Jacobi 核取一个同时消去权二原行及其 Serre 导数的双极选点函数，原标记维持不变；行 p 与 2p+1 可不加 Hasse 修正而全部整除 p。全多项式的外分母逐行指数有界，任意权可把所有原生惯素的真实进位、Newton 加深与完整 Fourier–Hecke 列作同时整除。[完整证明](results/R2064-a-fixed-harmonic-jacobi-series-two-fully-divisible-rows-and-simultaneous-prime-power-returns-of-the-original-tangent.md)。

### R2065：Simultaneous Hasse ideals and a nonzero discriminant determinant of the original harmonic rows

原整谐多项式在每个普通与惯性素位都满足 (p,T_p) 的全阶理想整除，并有显式 Smith 坐标。取 R=ℓ+4（ℓ 分裂）可限制全部特征零根的重数，构造同一非零 Sylvester 判别式系数，含外分母的归一对数范数介于 R²logR/12−O(R²) 与 R²logR/6+O(R²)。[完整证明](results/R2065-simultaneous-hasse-ideals-and-a-nonzero-discriminant-determinant-of-the-original-harmonic-rows.md)。
