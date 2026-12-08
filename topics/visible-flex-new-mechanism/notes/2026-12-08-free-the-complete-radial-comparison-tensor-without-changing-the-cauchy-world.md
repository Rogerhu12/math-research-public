# 固定真肩构造后，释放完整径向比较度量

本次从真肩连接的实际末物816d4b81出发。这里的变量只改变比较用的 \(g\)；
世界中已经使用的构造Q64、十六个完整材料层和构造靶55053572保持原定义。
不能把后续比较靶带回 \(u=\arg Q+\psi(s)\)、\(z=(A_f-A)/(2\pi R)\) 的世界构造。

## 一张全域正定张量

沿用[既有正矩阵控制及双Loewner证明](../results/R940-one-fixed-positive-material-metric-has-a-uniform-error-on-the-complete-thick-torus-and-two-actual-areas-force-a-registration-independent-lower-bound.md)
的非负基分割方法；其准确正文blob为4f5b1d91619092318770e952e6988dfebd708d8f，
正控制实现f7402b2cde816eb92860c3798d251ce995e99d43。
没有把逐点独立最优矩阵冒成全域目标，也不重做既有正定性定理。

在真实比较材料坐标 \(q\) 上取 \(s=|q|^2\)，令 \(E=(e_r,e_\theta)\)，
\(g_{0,p}(s)\) 为旧完整靶的极正交分量，\(S_0=g_{0,p}^{1/2}\) 为对称正平方根。
新靶为
\[
g(q)=E S_0(s)T(s)S_0(s)E^T,\qquad T(s)=\sum_j B_j(s)C_j.
\]
\(B_j\) 是非负五次clamped样条基，48个控制，径端为 \(s_c=97/100\)。
所有 \(C_j\) 为正定对称2×2矩阵；\(C_0=cI\)，最后五个控制严格为 \(I\)；
在 \(s\ge s_c\) 定义 \(T=I\)。
共有127个真正独立的标量控制，面积密度和三个张量分量一起改变。

\(C_0=cI\) 与变量 \(s=r^2\) 保证各向异性分量是 \(O(s)\)；
乘 \(\cos2\theta,\sin2\theta\) 后变成 \(x^2-y^2,2xy\) 的光滑径函数倍，
故原点不存在人为极坐标奇性。最后五个恒等控制令径端的前四阶导为零，
足以与外侧恒等场接成 \(C^2\)。原 \(g_0\) 的既有 \(C^2\) 正则性保持。
每一张保存的binary64控制矩阵按精确dyadic数重新计算首主子式及行列式，
给出整个 \(T\) 的正下界；正基方法与参数浮点优化的可行性报告分开记账。

真肩数学内芯为 \(z\le .02\)。为保证它全在未改变区域，本次只验证一个小的
有向不等式 \(z(s_c)>.02\)，不重复整个 \(A_f\) 积分。若 \(s_f\) 是旧平领端，
旧 \(\alpha=H P+(1-H)\log(R^2/s)\)，则在 \([s_c,s_f]\) 用原密度样条
控制的下界 \(P_{\min}\)、单调开关上界 \(H_{\max}\) 得
\[
 \alpha\ge L_{\min}
 +H_{\max}\min(0,P_{\min}-L_{\min}),\qquad L_{\min}=\log R_{\min}^2.
\]
于是
\[
 z(s_c)\ge
 {(s_{f,\min}-s_c)\exp(\alpha_{\min})\over 2R_{\max}}.
\]
源码用224位Arb及已付真 \(R\) 包围检验该式；未通过就不得输出新靶。
内侧密度变化虽然会改变总面积 \(A_f\)，但在固定尾部
\(A_f^{new}-A^{new}(s)=\int_s^{s_f}\pi\rho_0\)，故真肩的面积深律不变。

## 完整两侧谱锥

记真实物理Gram为 \(G\)，旧比较Q的导数为 \(J\)，置
\(B=J E S_0\)、\(\mathcal A=B^{-1}G B^{-T}\)。
固定 \(\epsilon\) 时，完整要求恰好为
\[
 (1-\epsilon)T(s_i)\preceq\mathcal A_i
 \preceq(1+\epsilon)T(s_i).
\]
两式均为控制矩阵的线性2×2半正定锥。以
\(((a+c)/2,(a-c)/2,b)\) 表示对称矩阵即为三维Lorentz锥。
旧靶外任何角点、交叉项、面积密度都没有从约束中删除。
二分 \(\epsilon\) 时的可行性只说明当前有限问题；
每个提案必须回到完整真实点库重价，并将新坏足加入下一轮。

## 实际曲率门及其导数

设新极正交分量为 \(\begin{pmatrix}a&b\\b&c\end{pmatrix}\)，
\(D=ac-b^2=\rho^2\)、\(W=sc\)。真正高斯曲率为
\[
 K=-{2W_{ss}\over D}+{D_sW_s\over D^2},\quad
 W_s=c+sc_s,\quad W_{ss}=2c_s+sc_{ss}.
\]
对任意真实控制方向的导数是
\[
 \delta K=-{2\delta W_{ss}\over D}
 +{2W_{ss}\delta D\over D^2}
 +{\delta D_sW_s+D_s\delta W_s\over D^2}
 -{2D_sW_s\delta D\over D^3}.
\]
\(\delta D=c\,\delta a+a\,\delta c-2b\,\delta b\)，
\(\delta D_s\) 是这条完整乘积式的导数。
在冻结 \(S_0\) 后，新 \(g\) 的值及前两阶径导对控制是线性的，
所以这条曲率一阶门可以与完整谱锥一起求解。
源码再以非线性行列式实际差分审计该列，并对每个实际步重新计算
全径网曲率；不能把线性曲率门自动当非线性真值。

取 \(|K|\) 的限幅略严于 \(1/r^2\)，是以后同一 \(g\) 达到厚嵌入的必要条件。
本次有限曲率网和有限谱价均不声称连续证书；最终仍须对同一冻结张量的
整径曲率与整材料/全时双谱不等式作有向验证。

实现为
`scripts/r940_fit_a_free_complete_radial_tensor_while_freezing_the_genuine_shoulder_construction.py`。
所有拟合都保存实际控制、坏足、每个提案与逐步真价。
