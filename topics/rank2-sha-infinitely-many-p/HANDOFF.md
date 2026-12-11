# 持续交接 — Astra-rank2-Sha-405cb21f-20261207

最近读过的提交：b26c3ecbb2ade66ceb29f64033d1ab7b27c40d5e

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

### R2040：The split point derivative and the elliptic theta logarithm in the fixed Mordell–Weil pairing

在任意 $p^h\mid s-1,\ p\nmid\#A(\mathbf F_s)$ 用真实 $D_r$ 混合类与处处紧的 Poincaré 纤维同提，计算全部局部障碍，得 $D_sW_{B,s}=2(a_s(C)-\delta-\bar\delta)\bar\xi\,c(p)H_sQ$。若 $B,C$ 也非异常，去掉前稿的额外标记及活跃条件，原单射线一阶和精确为 $-(\psi_A(\mathfrak s)-1)c(p)H_s/(\lambda k)$。$2H_s$ 是旧固定标记的实际驯配对，未改变其 Euler 因子或擅取平方根。[完整证明](results/R2040-the-split-point-derivative-and-the-elliptic-theta-logarithm-in-the-fixed-mordell-weil-pairing.md)。

### R2041：The original divided inert coefficient in a mixed weight-one theta series with a fixed algebraic numerator

原 C 与 S 的混合一元 theta 在固定权一形式中精确给出惯性除 p 首位。除去两个 Picard–Fuchs 周期后固定核具有代数分子，每个充分大特征零系数非零，首 Hankel 子式全有限位分母对数为 O(m²)。[完整证明](results/R2041-the-original-divided-inert-coefficient-in-a-mixed-weight-one-theta-series-with-a-fixed-algebraic-numerator.md)。

### R2042：Separation of the two primitive central value distributions in every sufficiently deep wild layer

原 ψ225、ψ25 在野性精确导子上的中央值权渐近分离，亲和度至多 (log E)^(−1/4+o(1))，E=(n/(p+1)−1)log p。真实伙伴商及其倒数各自的最大值至少 exp(c√E/log E)，从而真整点反差分的参考点表达也有同一量级的系数下界。[完整证明](results/R2042-separation-of-the-two-primitive-central-value-distributions-in-every-sufficiently-deep-wild-layer.md)。

### R2043：The physical mixed theta is entirely dihedral cuspidal and its first norm shell gives the horizontal exponent

完整旧环面在九十维真一元空间中无重数，物理 S 与 C 角色正交。原 mixed theta 完全落于二面体尖点分量，水平系数的精确衰减指数等于真实首非零范壳除以270。[完整证明](results/R2043-the-physical-mixed-theta-is-entirely-dihedral-cuspidal-and-its-first-norm-shell-gives-the-horizontal-exponent.md)。

### R2044：Transcendence of the original wild companion quotient over all group elements and the energy of its integral differences

对每个保留的惯研究素数，真实 Θ、算术标记 F₀ 和 V 各自超越于所有群元素生成的未完备群环分式域，且 1、ΘΘ†、V 在该域上线性独立。原 j 次规范反差分的真实中央值权二次矩发散，在固定分裂 Frobenius 方向有 E^(2j−1) 的一致下界。[完整证明](results/R2044-transcendence-of-the-original-wild-companion-quotient-over-all-group-elements-and-the-energy-of-its-integral-differences.md)。

### R2045：A single Poincaré fiber at every split auxiliary including partially anomalous places

对所有 $m=p^h\mid s-1$ 的分裂辅助，定义 $L(X,Y)$ 使 $\operatorname{coeff}_\lambda(\beta L)$ 为 $((\alpha-1)\beta X,Y)$ 处固定 Poincaré 紧提升的剩余对数，$\alpha$ 为所选 CM Frobenius。$N=L(P_1,P_2)-L(P_2,P_1)$ 统一原非异常点配对与异常行列式。逐惯性代表核混合 Shapiro 类和 Kummer 提升在局部不唯一时的原相对位置，得 $D_sW_{B,s}=\bar\xi c(p)(\bar\delta-\delta\bar\alpha)NQ$，无异常排除。若固定惯标记非平凡，单射线式以完整 $M'$ 清分母成立。[完整证明](results/R2045-a-single-poincare-fiber-at-every-split-auxiliary-including-partially-anomalous-places.md)。

### R2046：A single linear elliptic ray test with no auxiliary exclusion at either CM type

若 $c(p)=0\bmod p^h$，则所有 $s\equiv1\bmod p^h$ 的分裂辅助上，原单射线对数和即使在完全异常处也为零模 $p^h$，中间异常至少模 $p^{\lceil h/3\rceil}$。加入更高阶分裂辅助 $t$，用高阶原始 $t$ 角色锁定混合点与 theta 的同号，再从两次 Shapiro 导数和紧 Poincaré 提升消掉残余 Euler 障碍。因而通常 $p$ 主部有限等价于固定的单射线立方除法序列在 $p$ 处分母无界，只需取所有分裂辅助，无须先筛异常与外标记。[完整证明](results/R2046-a-single-linear-elliptic-ray-test-with-no-auxiliary-exclusion-at-either-cm-type.md)。

### R2047：The forced first negative term and the transition in the physical Gram

原偏对角在 $d=-1$ 的第一项 $C_{0,1}$ 对每个充分大惯素都满足 $C_{0,1}/p^{p-2}\equiv h_0\bmod p$。由真正平移函数的主部给精确单位，因而 $d=p^j-1$ 的全二项式归一范数估值恰为 $\min(0,p-2-j)$。在临界环带另有一枚简单根控制长度至少 $(p-3)p^{p-2}/3-1$ 的额外整除。[完整证明](results/R2047-the-forced-first-negative-term-and-the-transition-in-the-physical-gram.md)。

### R2048：A harmonic lift of the original unary to one weight-seven CM form and its norm twists

对真实 C 的磁范数作六次微分，得到单一显式权七 CM 新形式经固定模 32400 的加法滤子所得的完整和。各谐权的正 Fourier 支撑相同，所有正六倍权中心混合系数非零；惯 p 首位无损等价原 u_(p+1)/p，且全 Fourier 成对范数同余具有 p^(2j) 精度。[完整证明](results/R2048-a-harmonic-lift-of-the-original-unary-to-one-weight-seven-cm-form-and-its-norm-twists.md)。

### R2049：A primitive central value generating the two-dimensional CM division subfield

在每个充分大惯素数的所有充分深真奇层，一个原CM中央值的标定六次幂就在K上生成全部旋分与反圆双塔复合域。奇层 n≥(2+ε)p 时，三条原曲线均一致达到完整 p 部分次数 p^(2n−1)；它们的比值确切消去共同反圆特征。[完整证明](results/R2049-a-primitive-central-value-generating-the-two-dimensional-cm-division-subfield.md)。
