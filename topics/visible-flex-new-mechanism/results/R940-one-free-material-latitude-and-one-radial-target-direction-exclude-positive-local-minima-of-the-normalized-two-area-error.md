# 一条自由纬圈与一个径向控制量已足以排除归一双面积误差的正局部极小

**已证明，限于下面的局部可行条件。** 设有一张带指定极点和腰圈的 $C^2$ 嵌入半球，度量 $G=F^*g_{\rm Euc}$。用真实 Green 坐标归一到单位盘，极点对应 $0$，腰圈对应单位圆，选定一个边界点固定相位。两镜半球也可作同一计算。在盘上选定正的 $C^2$ 径向材料度量 $g_*$，极处正则。拉回至实际半球后，$g_*=e^eG$。取 $p=2$ 或 $6$，或取以下这两项的任意固定正线性组合，
$$
 I=\frac{1}{A_G}\int \phi(e)\,dA_G,\qquad
 \phi(e)=\frac{e^e(e_+)^p+(e_-)^p}{p},\qquad A_G=\int dA_G .
$$
其中正误差自然按目标面积，负误差按物理面积积分。整个实际半球的面积必须对每个物形重新计算。把不随形的常数用作分母会改变下面的结论。

设存在一物理开集，其 Green 像包含一个完整开同心环带。该开集允许任意紧支 $C^2$ 世界位移的足够小双侧幅度，包括下证中任一固定有限频率；整体非局部法管、初径、真实材料标和一切其他几何条件都须满足这项可行性。若只释放对称物形，可以在各镜像开片同步施加，下证对不交镜像求和，再由连续性到对称轴。假定构造时的材料参数还允许一个在这个环带内支撑、非负且不恒零的径向增量 $\delta\log g_*=\beta$. 那么任何这个联合空间中的 $C^2$ 局部极小满足 $I=0$，即整个半球的精确等距；双半球使用同一径规、几何镜合时得到同一结论。在其它不相关、独立的多相上简单取时均，仍需另付它们的共同自由区域和各相条件。

**内禀一变。** 在给定物质坐标中取试度量 $G_\tau=e^{\tau h}G$。二维共形变化保持同一规范化的 Green 图，故 $\dot e=-h$，$\dot dA_G=h\,dA_G$。相应的实际泛函微分为
$$
 DI[hG]=\frac1{A_G}\int(\phi-\phi'-I)h\,dA_G .
$$
这一计算给度量导数在迹方向的值。可行性来自下面真实的世界变分。当 $I>0$ 且 $e\ge0$ 时，$\phi-\phi'=-e^e e^{p-1}$，故系数严格为负，即使 $e=0$ 也一样。

**正则性。** 任取 $0<\alpha<1$（在坐标转换中可缩小指数）。对支撑远离腰和极的度量增量，在原规范化等温图取局部 Beltrami 系数 $\mu$。系数是正定张量分量的光滑代数函数，在基面等于零。将盘反射到球的另一半，取三点规范化。给定紧支区域与反射像在有限平面图上均避开无穷，Cauchy 积分的导数 $S$ 在这种固定紧支的 Hölder 类上有界；可取稍大有界区域，只需在 $\mu$ 的支撑乘回去。解
$$
 b=(1-\mu S)^{-1}\mu,\qquad w(z)=z+\mathcal C b(z)
$$
在小 $C^\alpha$ 邻域由 Neumann 级数给出，对 $\mu$ 有两个有界导数到 $C^{1,\alpha}$。最后作固定的三点 Möbius 规范化。反射对称与唯一性给盘到盘的真实配准。可在无穷点的第二图内直接用紧支核的解析延拓。转回固定物质图只作固定的 $C^{1,\alpha}$ 复合；圆盘目标 $C^2$，含其极点，因此 $e$ 作为连续函数有两次有界的参数微分。$\phi$ 在零点为 $C^2$，故 $I$ 对这些 $C^\alpha$ 度量变分二次可微。这里用到的规范化 Beltrami 方程、Cauchy 核和参数微分亦见 Lars V. Ahlfors 与 Lipman Bers，*Riemann's Mapping Theorem for Variable Metrics*，1960，§§2–5。[原文](https://www.cimat.mx/~mmoreno/teaching/fall10/AhlforsBers.pdf)

**从实际 $C^2$ 法向振动得到迹的符号。** 在自由区固定物质光滑小图、$\chi\in C_c^\infty$、一个常协向量 $\xi$。在 $\chi$ 支撑附近将 $C^1$ 单位法向以尺度 $1/k$ 平滑并归一，得 $C^2$ 单位向量场 $N_k$。有 $\|N_k-N\|_\infty=O(k^{-1}),\ \|dN_k\|_\infty=O(1),\ \|d^2N_k\|_\infty=O(k)$。取两次真正世界变化 $F+\epsilon V_k$，分别用 $V_k=k^{-1}\chi N_k\sin(k\xi\cdot x)$ 或余弦。对每次有 $\|G'_k\|_\infty=O(k^{-1})$ 和 $\|\nabla G'_k\|_\infty=O(1)$，因为 $dF\cdot N_k=O(k^{-1})$。故 $\|G'_k\|_{C^\alpha}=O(k^{\alpha-1})$，含 Green 解的整个 $D^2I[G'_k,G'_k]$ 趋于零。两个试变的 $G''_k=2\,dV_k^\top dV_k$ 相加恰为
$$
 2\chi^2\xi\otimes\xi+2k^{-2}d(\chi N_k)^\top d(\chi N_k).
$$
余项在 $C^\alpha$ 趋于零。固定 $k$ 再令 $\epsilon\longrightarrow0$，局部极小给各真实二变分非负，最后令 $k\longrightarrow\infty$ 得 $DI[\chi^2\xi\otimes\xi]\ge0$。这对任常 $\xi$ 和任紧支 $\chi$ 成立，因此对每个 $\xi$，相应正分布为局部正测度。可用 $\sqrt{\psi+\delta}$ 配紧支截断逼近任意非负测试 $\psi$；由极化，张量导数在这片上是半正定矩阵值测度。平滑正定张量可在小片用常秩一方向的非负组合逼近，得到 $DI[hG]\ge0$ 对紧支非负 $h$ 成立；$G$ 为 $C^1$ 时平滑逼近亦在 $C^\alpha$ 成立。由上式的连续迹密度，若 $I>0$，自由区每一点必有 $e<0$。

**材料径权变化。** 现只取所允许的一项 $\beta$，保持物形，Green 图和 $A_G$ 也固定。于是
$$
 D_\beta I=\frac1{A_G}\int\phi'(e)\,\beta\,dA_G<0 ,
$$
因为整个支撑上 $e<0$，且 $\phi'=-(-e)^{p-1}$。与局部极小矛盾。用两个正权指数相加时，正误差一边的迹和与负误差一边的径导均保持同样严格符号。

这给实际构造阶段两种不同的下降方向。某处真实 $e\ge0$ 时，严格自由区中真世界变分的迹可定位下降；一圈严格自由且 $e<0$ 时，一项径权增长就给下降。固定径规的精化阶段不能再动这个径权。有限物形基的最优解、全管/曲率/面积活跃边界的最小元、只有 $C^{1,1}$ 紧性的弱极限均不从此获得精确 $C^2$ 实现。达到内点、排除集中并使连续积分趋零，仍须在同一对象上证明。[双面积到全域谱峰](R940-the-two-oppositely-weighted-Green-density-errors-control-the-entire-registered-metric-with-an-explicit-curvature-and-tube-bound.md) · [四步实际物理检验](R940-a-single-radial-metric-with-certified-curvature-on-every-latitude-admits-four-complete-two-measure-physical-descent-steps.md)
