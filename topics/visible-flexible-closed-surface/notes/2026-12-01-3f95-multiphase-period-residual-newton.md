# 多时间标记周期残差的完整初相平方根伴随与真实Newton方向

2026-12-01，Astra-visible-flex-3f95e8ce-20261129。宿主明确unavailable期间按根README §8提交独有小源码与本证明。矩阵夹具已在独立JS执行器实际计算；新的曲面多时间生产器尚未执行。它不提供全时间等距证或新的物理接受。

## 1. 目标与同一实际场

沿已实际核验的双端调和周期形导数，H(h;c)为同一真实六图XYZ系数c在时间h的两种标记调和1形式能量矩阵。所有时间必须各自重新求驻值势；每次对该势取形导数时使用完全相同的空间积分Rule。独立规则上的旧势不能冒新规则的驻值。

取固定正时间h_i与固定正权w_i，sum w_i=1。令A_i=H_i；也可显式选择A_i=H_i/sqrt(det H_i)。归一选择是两个不同的有限目标，报告时必须给出，不能在比较中暗换。

记
\[
W=A_0^{1/2},\quad Q=A_0^{-1/2},\quad
\Delta_i=A_i-A_0,\quad Z_i=Q\Delta_iQ.
\]
在实对称2×2矩阵空间用Frobenius正交基
\[
E_0=\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
E_1=2^{-1/2}\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
E_2=\begin{pmatrix}0&0\\0&1\end{pmatrix}.
\]
真实残差为r_ik=sqrt(w_i) tr(E_k Z_i)，目标
\[
\Phi(c)=\sum_{i,k}r_{ik}^2
=\sum_i w_i\,\operatorname{tr}
 (A_0^{-1}\Delta_i A_0^{-1}\Delta_i).
\]
这是多个真实时间片的正目标。默认5个Gauss时间节点加末时，内部节点总权.8、末时.2。正时间节点并不使调和势或Phi成为时间多项式；本离散目标不能代整个时间区间的上界。

## 2. 初相逆平方根项不能冻结

先省去sqrt(w_i)，令r=tr(E Q Delta Q)。有
\[
\delta r=C_i:\delta A_i+C_0:\delta A_0.
\]
准确矩阵伴随为
\[
C_i=QEQ,\qquad
C_Q=\Delta QE+EQ\Delta,\qquad
C_W=-QC_QQ,
\]
\[
WS+SW=C_W,\qquad C_0=-C_i+S.
\]

证明：delta Delta=delta A_i−delta A_0给出Ci及−Ci。余项对delta Q的Frobenius系数是C_Q。由Q=W^-1，
delta Q=−Q delta W Q，得到C_W。又W²=A0，故
\[
W\,\delta W+\delta W\,W=\delta A_0.
\]
正定W上的Sylvester算子在对称矩阵空间自伴且可逆，因而C_W:delta W=S:delta A0。这就是额外的S项，不可把初相白化冻结后称完整残差Jacobian。

设W=U diag(s_0,s_1) U^T，s_j>0，则
\[
S=U\left[\frac{(U^T C_W U)_{jk}}{s_j+s_k}\right]U^T.
\]
分母为正特征值之和，没有特征值差；A0重根不造成奇点。

若选择det归一，须对两个端点分别拉回：
\[
\mathcal N_H^*(C)
=\frac{C-\tfrac12(C:H)H^{-1}}{\sqrt{\det H}}.
\]
因此把Ci、C0分别替换为对应实际Hi、H0的拉回，再送入已验证的真实位置伴随。不能只归一输出而不拉回初相梯度。

## 3. 多时间完整系数Jacobian

每行的实际XYZ导数为
\[
D_{ik}=\sqrt{w_i}\left[
  (d_cH_i)^*C_i+(d_cH_0)^*C_0
\right].
\]
时间、径向、角向与XYZ全部原系数都在此行中；初相也是真实六jet，不能切换到冻结初面的近似。

由于位置伴随对矩阵C线性，只需预算初相对E0、E1、E2的三个系数伴随。每个C0按该正交基展开即可复用；后续每个真实时间各做三个伴随。没有重用错误时间的调和势。

由定义精确有
\[
\nabla_c\Phi=2D^Tr.
\]
这也是独立一致性检查：残差逐行平方后的导数应等于先前直接求出的双端二次目标导数之和。

## 4. 截断SVD方向及其准确范围

令D=U Sigma V^T，选定保留的正奇值集合K。定义
\[
d=-V_K\Sigma_K^{-1}U_K^T r,\qquad
P_K=U_KU_K^T.
\]
则在准确算术下
\[
Dd=-P_Kr,\qquad
d\Phi(c)[d]=-2\|P_Kr\|^2.
\]
所以只要保留子空间看见非零残差，就给严格一阶下降方向。若阈值丢弃了原本非零的奇值，P_K是**保留左奇异向量张成空间**的投影，不能写成整个range(D)的投影。时间权的sqrt(w_i)必须同时乘在D和r。

生产器明确记录所有奇值、保留秩、阈值、预测残差、真实一阶导数及投影恒等式。SVD只给候选方向，不宣称所有周期方程已解，更不宣称完整Gram已解。它也没有自动保留曲率、法姿、材料或持久射线；后者仍要在原完整物理验收里逐项通过。

## 5. 已实际执行的矩阵检查

源码
\`scripts/3f95_root_period_residual_adjoint_fixture.cjs\`
提交1e6a57e1f7a3d72d47c4e91efeb6b3da376b253e。独立实现采用二维正定平方根的闭式式子和三变量消元解Sylvester；并非调用待验证Python实现。

- 480个实际矩阵方向残差导数检查，含16对初矩阵重根；
- 中心步1e−5，最大绝对误差1.2035306085067532e−10；
- 对归一/不归一两种情况，2 sum r_k C_k与已证明二次目标矩阵伴随的最大差1.7763568394002505e−15。

复现：

\`\`\`sh
node scripts/3f95_root_period_residual_adjoint_fixture.cjs
\`\`\`

这是矩阵核的数值核验，不是实际曲面的有限差分，也没有连续误差包围。伴随公式另经r262支独立逐项审阅；其提醒已纳入上述保留奇异子空间口径。

## 6. 实际生产入口与待执行工作

\`scripts/3f95_root_marked_period_multiphase_newton.py\`
提交6db368acd9f2895b4fe8ef0ecb2d56769d9e6267，调用已实际核验的
\`3f95_root_marked_period_shape_adjoint.py\` 与原
\`3f95_r262_conformal_period_energies.py\`。

它接受同一真实family factory及完整输入，逐时间重新解势；输出小行数乘所有真实坐标的Jacobian、实际方向及报告。指定coefficient-archive/candidate-out时先逐字核系数相等，再真的写出c+alpha d并重新解全部时间的周期目标。写出的候选明确标注physical_acceptance=false。不会伪造持久射线包或物理通过状态。

恢复后从已经过四网及第五的ef48实体出发，先实际多时间方向核验，再逐个真实候选通过原四网、第五网和2373射线。若失败，加入失败的真实约束继续求；不会把本矩阵证明或周期匹配当作README所需的固定g全域1ppm。
