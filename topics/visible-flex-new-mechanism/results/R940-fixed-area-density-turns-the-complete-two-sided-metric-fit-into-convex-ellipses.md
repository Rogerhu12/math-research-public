# 固定面积密度时，完整两侧度量误差恰是凸椭圆门

考虑一个真实材料点的物理Gram
\[
 G=\begin{pmatrix}U&V\\V&Z\end{pmatrix}>0
\]
及给定正面积密度ρ。用完整张量
\[
 g(c,b)=
 \begin{pmatrix}(\rho^2+b^2)/c&b\\b&c\end{pmatrix},
 \qquad c>0,
\]
所以det g=ρ²，而两个实变量c、b都保留。给0≤ε<1，记
\[
 d=\frac{\det G}{\rho^2},\quad
 T_\epsilon=\min\left\{1+\epsilon+\frac d{1+\epsilon},
                         1-\epsilon+\frac d{1-\epsilon}\right\}.
\]
则完整Loewner条件
\[
 (1-\epsilon)g\preceq G\preceq(1+\epsilon)g
\]
等价于
\[
 (1-\epsilon)^2\le d\le(1+\epsilon)^2
\]
和以下同一个凸二次不等式：
\[
 \begin{pmatrix}c&b\end{pmatrix}
 \begin{pmatrix}U&-V\\-V&Z\end{pmatrix}
 \begin{pmatrix}c\\b\end{pmatrix}
 -T_\epsilon\rho^2c+\rho^2Z\le0. \tag{1}
\]

## 两特征值等价的证明

g^{-1/2}Gg^{-1/2}的正特征值λ_-≤λ_+满足λ_-λ_+=d。固定d，λ_++d/λ_+在λ_+≥√d上单调递增。于是λ_+≤1+ε等价于d≤(1+ε)²及迹≤1+ε+d/(1+ε)；λ_-≥1−ε等价于d≥(1−ε)²及迹≤1−ε+d/(1−ε)。合取正是上述det与迹门。

直接计算
\[
 \operatorname{tr}(g^{-1}G)
  =\frac{Uc^2-2Vbc+Zb^2+\rho^2 Z}{\rho^2c}.
\]
由于ρ²c>0，迹门严格等价于(1)。没有只检查径向或角向，也不把对数矩阵差冒作相对谱误差。

## 显式二阶锥

令
\[
 Q=\begin{pmatrix}U&-V\\-V&Z\end{pmatrix}>0,\quad
 x=\binom c b,\quad
 x_0=\frac{T_\epsilon}{2d}\binom ZV .
\]
将(1)完成平方，得到
\[
 (x-x_0)^TQ(x-x_0)
 \le\rho^2Z\left(\frac{T_\epsilon^2}{4d}-1\right). \tag{2}
\]
满足det兼容门时T_ε≥2√d，右边非负。若Q=L Lᵀ，(2)即
\[
 \|L^T(x-x_0)\|_2
 \le \rho\sqrt{Z(T_\epsilon^2/(4d)-1)} .
\]
右边为零时是一个真正单点约束，不删掉。另保c>0。允许ε=0；这时必须d=1，椭圆缩到g=G。固定ε时可行集为凸集，且随ε单调扩大，因此外层二分与全真实点交换可以求该有限模型中的真正完整相对Gram最小上界。

## 同一面积W靶的应用

在[完整面积坐标度量](R940-cumulative-area-and-curvature-mass-give-a-linear-complete-rotational-metric-design.md)中，先固定真实密度α及ρ=expα、A(s)=π∫₀^sρ。随后
\[
 c(s)=W(A(s))/s,\qquad b(s)=s\zeta(s)
\]
分别是W及ζ样条系数的线性函数。每个真实世界点先经当前完整Q及极向框变换得到G，故(2)是这两组系数的真正二阶锥。极点按已付光滑迹c(0)=ρ(0)、b(0)=0另外检查。

K=−2π²W_AA的整段Bernstein上下界、W的正控制系数、极点依赖系数及平领依赖系数均为线性条件。特别整个最后七段的
\[
 W(A)=R^2+\eta(A_f-A)^4,\qquad
 \eta=(3/25)^2/(96\pi^4R^2)
\]
可用其同一精确blossom系数线性固定。这保留[已证全弱圆弧决定核的焦余量](R940-the-quartic-area-tail-keeps-a-continuous-weak-circle-focal-reserve-before-characteristics-exit.md)。ζ的混项也同时真实拟合，不再只最小化W的单个角向误差。

此处固定ρ的必要点wise下界为max|√d−1|；总面积差还给材料不变的积分门。若这些门限制了改进，需要真实改变密度设计或世界，不能只提高椭圆求解次数。有限点SOC成功不等于连续共同g；浮点曲率控制也须在最终参数固定后作有向支付。本结果给出恰当的完整张量提案与有限最优门，不替代最后的全域证明。
