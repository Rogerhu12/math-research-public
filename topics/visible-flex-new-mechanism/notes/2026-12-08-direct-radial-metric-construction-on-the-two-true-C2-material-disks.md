# 在完整真实C²两圆盘上同时求物形与径向共同度量

**类型：构造方程与实现记录。尚无本次接受步的结论。** 本输入是原47963022321真实拟合后的n64函数；不重做四个旧拟合。单独几何phase-I与这里的直接共同度量求解是两个目标不同的后继，均保留真实初物的全部缺陷。

## 固定材料图及真实密度

设周期为P，σ=2π/P，两盘的Cartesian材料点为p，q=|p|²。盘边与原完整平腰连接，并在正宽开领上严格为
F(p)=Γ(arg(p)/σ)+(h−log|p|/σ)e_y。
Γ为原闭合弧长腰。故开领的真实第一基本形式恰为
$$
g_{\rm collar}=\frac{|dp|^2}{\sigma^2|p|^2}.
$$
极点p=0用真实Cartesian样条函数处理，不用把角向导数猜成极点导数。

令H是固定真实C²领口函数：盘边开领H=0，靠近极点H=1。径向对数密度用36个q坐标的clamped cubic系数表示：
$$
\ell(q)=-(1-H(q))(2\log\sigma+\log q)+H(q)\sum_j a_j B_j(q),
\qquad g=e^{\ell(q)}|dp|^2.
$$
在q=0附近第一项恒零，第二项是q的C²函数，因此这是极点附近的真实正则径向度量；在整个开柱领上它严格等于上式的原硬度量。上、下盘使用同一条密度，完整平腰的g为ds²+dy²。

令G=(DF)ᵀDF。由于目标是标量矩阵，在此真实材料图中的对数相对谱正是log G−ℓI的两个特征值；若其绝对值均不超过ε，则真实最大相对Gram误差不超过exp(ε)−1。这里没有用近似球图的价格代替该Gram误差。

## 真实稀疏链

每点物形有16个邻近样条系数、三个世界方向；所有位置／一阶／二阶列由同一个完整C²函数按乘积法则得到。对真实Gram矩阵的log使用其Fréchet导数；在特征基中，非对角乘子为(log λ₁−log λ₂)/(λ₁−λ₂)，重根取连续极限。径向列直接为−δℓ I。

程序检查两件不同的事实：所有局部稀疏列对真实完整系数方向的收缩一致，以及两份实际扰动切向量的矩阵对数中心差分与所用导数一致。后者不重用导数公式计算差商。原物理有限焦余项使用同一真实仿射系数场，并保全部实际球／径／支撑／网格检查。

父本身尚有曲率和球管缺口，故共同epigraph同时约束径规log峰与加权几何phase-I量；它不会假称初物已经可行。每个候选都重新测全212482站的真实几何及北盘98305站的真实径规，只有实际最大混合缺陷下降才接受。单项可能尚未归零；有限采样仍不付连续reach和整面误差上界。

## 已提交实现及两个互不重放的后继

- 几何phase-I：原生47965749076/J147139036756；驱动5a8b1c35、blob0b4fd4f500abe3ef8a97bb7c171df1e67abc147d，触2187936c91c392644d555125b44d64149928ae89。[源](../scripts/r940_correct_the_true_closed_cartesian_disks_with_sparse_finite_focal_geometry.py)；[非负epigraph的真实曲率命题](../results/R940-a-nonnegative-finite-focal-phase-one-epigraph-controls-the-actual-curvature-of-an-infeasible-parent.md)。
- 直接物形／径规：原生47966983405；驱动89bed8587740de67b40f8df52eea374e2436d252、blobbe6344f04f4329769fc13f2aadcbdc26369598ae，触0c40e65d47ae963f1facd17328b45465f56a7a9e，配置blob68698981ff7b09503555747073e9625f815ee1ad。[源](../scripts/r940_solve_the_true_C2_disks_and_their_whole_radial_metric_in_sparse_physical_coefficients.py)；[配置](../computations/20261208-solve-the-two-true-C2-disks-and-their-whole-radial-metric.json)。
- 两者都只恢复原n64工件16124981220/9822770B/SHA874ac193b2c45ebd5e7809ac1c574f7896fa9396251aa201b5f64a71296cb5d2；不重做旧父accepted步或旧四次拟合。已求径规的后继有明确快照读回分支，不再把已经得到的径规重新当未知父拟合。
- 新增题外两个native host只服务本题这两项实际计算；按根§2/§13授权登记在log。

全g的冻结、连续面与全时运动、宏幅和冻结精化仍为最终验收的一部分。此记录不主张其已满足。
