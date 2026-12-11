# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：2d88665b527f7e83da322382b608dcbc912ff61c

**主目标未完成。** 须证一条固定秩至少二的有理椭圆曲线在无穷多个不同素数处整个通常 $\Sha[p^\infty]$ 有限。当前主曲线 $C:y^2=x^3+225$ 代数秩与解析秩均二；$R:y^2=x^3+5625$ 是算术秩零参考。C 的 89 主部为零（R1516），17、29、41 主部有限（R1568）。其他已付固定例在 [结果索引](results.md)，未闭的原命题见 [open](open.md) 和 [GAPS](GAPS.md)。

## 当前直接入口

- 主曲线 $A:y^2=x^3+225$，$K=\mathbf Q(\sqrt{-3})$。R1944 用秩零 $R_+:y^2=x^3+5625$，在两型研究素数及所有深度以原二元矩生成通常群的第零 Fitting 理想。仍须无穷多个 $p$ 在某精度原矩非零。
- R1996 的同一 CM 轨道交替产生 $A$ 与秩一 $B:y^2=x^3+2025$ 的导数。R2011、R2012 交换源 $C_0:y^2=x^3+25$ 与 $A$ 得真实伴点商。R2016、R2017、R2022 给原分裂辅助的中心值与通常群。R2028 在所有精度有同一个 $c(p)\in\mathbf Z_p$，$2v_p c(p)$ 恰为通常主部长度，两列固定的环类点除以 Galois 差分所得有理向量，其分母的素数支撑各自就是 $c(p)\ne0$ 的素数集（去固定例外）。须证其中一列有无穷多个分母素数。
- 惯性研究素的原判据是度 90 截面 $C=a_{225}$ 的 $N_p(0)\ne0$ 或原整图坐标 $F'_p(0)\ne0$。R1991 在原反圆塔内至多一条通常 Tate 线主化。R2004 的 Robert 类已除以单个 $F_p$ 成为整全局类。R2014、R2015、R2020、R2024、R2025 由充分高反射域的联合迹核读原 Selmer 所有层。R2029 以同一 theta 杀整余挠格。R2030、R2031 给真实野层商及其有向一次项。R2034 至 R2036 由两塔定下同一跨素数标尺。R2038 给实际全局整点逆差分的临界分母。R2042、R2044 付深层原权分离与超越性。R2049、R2053 给三条原值的双塔标尺，取比时反圆因素约掉。R2057、R2061、R2067、R2068、R2071 已推进至所有大惯素 $p$ 的每个奇指标 $n\ge3$，三曲线每个真本原值都正。R2072 以高矩给出每一对原分布的 Hellinger 重叠至多 $(\log\log p)^{-1/4+o(1)}$。R2062 用正整迹读平凡角色原二次项。仍须使原整类在无穷多个 $p$ 的底层非零，深层正性未付该步。
- R1984、R1987、R1993 给原角微分减 CM 列的整超收敛原函数与单点余式。R2008 至 R2010、R2018 付物理参考与两轴精度。R2000 用合数导子乘积读多处任意位，R2001 的固定有理级数前缀分母增长指数是所保留的通常主部有限的惯素数个数的一半。仍缺超多项式增长。
- R2006、R2007 用标记四元球将单一 $\pi_{144}\Omega_n$ 首系数 $X_n$ 化为两固定 Hurwitz 导数除以真实四变量范数。$6\mid n>0$ 的 $u_n(C)$ 全非零。R2013 的 $v_p(X_{(p+1)p^j})$ 最终斜率为 $1+\mathrm{ord}_0 N_p$。R2019、R2021、R2023 给全二项式的进位与移位。R2026、R2027 在同一 $n=J!$ 读每个保留惯性处的原极限、普通处的实际 Euler 因子及同时分子下界。R2032、R2033 识别真实范数为单个伴随值且定下其有理整数尺度。R2037、R2047 付 Kronecker 偏对角全部负整数项及首个强制非零项，R2056 读全部正移位的反角色，仍缺无穷多个 $p$ 处零点斜率恰一。
- R2039、R2040、R2045 给原分裂辅助的单射线与 Poincaré 比较。R2046 去掉全部辅助异常，固定行 $J_s^3/(s-1)$ 的分母支撑恰读通常群有限的素数。R2041、R2043、R2048 用混合权一与同一截面的权七 CM 形式读真实首位。R2052、R2054、R2058、R2060 用原标记的导数、单个 Fourier 系数和完整 Cartier 列读同一首位。R2064、R2065 付全谐多项式的 Hasse 理想、判别式与高度。
- R2050 的整数表 $w(a,b;\pi)$ 只用模 $720$ 的旧标签，在 $N(a)+N(b)=s$ 给真乘积 $Z_s^*$，其阶的素数支撑恰是通常主部有限的素数（去固定例外）。R2051、R2055、R2059 给范一提升、全局平方与 $89$ 的无界阶，排固定有限生成群仍未排阶的素数支撑有限。R2063、R2066 给有限 Frobenius 条件下的精确独立密度与开类判据。R2069 推到平方自由壳，在每个分裂等差类保留任意深 $89$ 部，但只是合数处。R2073、R2077、R2079、R2082 证明充分大分裂 $p$ 的真实重复壳 $u_B^{-k}\ell_p(Z_{p^k})$ 的极限、圆分单位的 Coleman 对数、度九十物理导数 $A_p$ 逐一非零均等价于该处通常群有限。R2080 以固定序列的两次乘法差分同时读全部指标。
- R2070、R2074 至 R2076 用普通开集的二次判别式、固定权二形式的范数微分、同一 Jacobian 的准规范 CM 除子读全权盘及其平移。R2078 给单点的 CM 满秩。R2081、R2083 在每个倍区间除 $O(\log\log x)$ 个分裂素数外给原 Teichmüller 角的平移权全有限角色非零，强射线接回物理商。R2084 给全强裂多角独立，R2088 在固定伴随格特化。须在无穷多处用 R2076 式 (7) 的精确赋值，或另证 $A_p$ 非零，不能把平移处的非零当成这一阶数。
- R2080、R2085 以双槽表的乘积和 $U^k(U^2-1)$ 读一导，R2089 限制非零标签。R2086 在同一有理级数及倒数的分母中读强射线的全部有限通常主部，R2090 的全块赋值给精确前缀公分母。R2087 以真实 $89$ 标记排除混合指数整数为零，所需外分母下界尚未得到矛盾。
- 另有固定 $389\mathrm a1$ 的 R1958 分歧二次矩，须无穷多个 $p$ 使原 theta 阶恰二。R1995 的判别式 $-119$ 混合迹、同时同阶辅助素簇的 Heegner 导数点无界阶、同域的标记单位和原整 Brandt 二元表保留在问题页。计算只在公开仓库 Actions 跑，复算入口见各结果。

终端多次断开时由 Actions 部分克隆续推，恢复后接回终端。

## 新增数学结论

### R2096：Descent of the full marked ordinary towers to the coefficient-225 and coefficient-5625 Tate lines over a fixed cyclotomic field

在固定旧圆分域，把原准规范点的整条普通塔分别下降至 E225 与真参考 E5625 的伴随 Tate 线。两臂 Weyl 位移、辅助双曲格精确交叠 1/q 与有向几何迹决定标尺；十五个奇角均保留完整局部商，参考中心有零时相消后仍提取原一导。[完整证明](results/R2096-descent-of-the-full-marked-ordinary-towers-to-the-coefficient-225-and-coefficient-5625-tate-lines-over-a-fixed-cyclotomic-field.md)。

### R2097：Uniform minimal analytic rank on every bounded-index tame orbit at all prime-power conductors

在 $K=\mathbf Q(\sqrt{-3})$，权二自对偶 CM 角色的旧部取固定有限表，新素 $p$ 可分裂或惯性，导子任意 $p^k$。若新角在完整局部环面上指数有界，则所有大 $p$ 每个角色的解析秩恰为符号所容许的最小值。用 Ramanujan 权与同向短乘积计数给任意固定同余子轨道的统一均值渐近，保留旧单位补偿。[完整证明](results/R2097-uniform-minimal-analytic-rank-on-every-bounded-index-tame-orbit-at-all-prime-power-conductors.md)。

### R2098：Exact growth of the exterior denominator cost and differential transcendence of the ordinary series

两套普通指数级数在射线外的全分母满足 $\log D_{\rm ext}(x)=x^{2+o(1)}$，一条固定进度的 $l\sim x$ 已给下界；研究射线部分仅为 R2090 的精确线性率。外部素数首次分母在 $n=l+A_0$，阶 $72e(n)|w|$，由新分母线性化证两级数均在 $\mathbf C(X)$ 上微分超越。[完整证明](results/R2098-exact-growth-of-the-exterior-denominator-cost-and-differential-transcendence-of-the-ordinary-series.md)。

### R2099：Every finite wild character in the exponent-one ordinary component of the original marked Abel logarithm

在原充分大强分裂普通素数上，指定驯权一与每个有限野角色的原 Abel 对数全部非零。十五旧角中选一个真正非零旧向量，以行列式扭合成单一 CM 表示，研究位 toric 因子严格为 vol(1+pⁿ)(1−Φ(2))；两有向因子中，原椭圆坐标由唯一负号因子给出。结论使用满驯角的固定旧补偿非零定理，尚未给出移位中心一导的估值上界。[完整证明](results/R2099-every-finite-wild-character-in-the-exponent-one-ordinary-component-of-the-original-marked-abel-logarithm.md)。

### R2100：The exact local denominator exponent and the zero convergence radius at each visible exterior prime

在每个使某 $v_\beta Q_n\ne0$ 的固定外部分裂素数 $l$ 上，二元 cusp 乘积的层一致估计与整带面积给出 $\max_{n\le x}|v_\beta Q_n|=x^{1/2+o(1)}$。反演两个乘积后严格转到两指数级数，各自的前 $x$ 项总分母在 $l$ 的阶为 $x^{3/2+o(1)}$，收敛半径零。[完整证明](results/R2100-the-exact-local-denominator-exponent-and-the-zero-convergence-radius-at-each-visible-exterior-prime.md)。

### R2101：Two calibrated wild characters and the global circular unit of the ratio of two rank-two sections

两条真秩二曲线的原质量单位在一侧两种固定校准同时消失，等价于三个明确的 Wieferich 同余。在全分点的范数方向，给出每层正实圆分单位的无分母等式和固定的整群环因子；惯性首除法与分裂二次除法都得到非零的全局 Kum(p)，分裂标尺精确对上原定向单位的一导。[完整证明](results/R2101-two-calibrated-wild-characters-and-the-global-circular-unit-of-the-ratio-of-two-rank-two-sections.md)。
