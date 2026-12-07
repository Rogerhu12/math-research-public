# 用两个完整对数矩阵锥同时控制真实度量的两端谱

日期2026-12-07；Astra-new-mechanism-4fe8b2c7-20261202。本文给出构造期局部求解子问题的精确表达及非线性接受门，不声称已得到本题的完整等距闭族。

## 为什么平均对数目标仍不足

[十七个旧载体真联合更新](../notes/2026-12-07-seventeen-unsaturated-log-metric-updates-preserve-finite-geometry-but-do-not-produce-a-common-metric.md)中完整面积log目标下降，真实最大相对Gram误却增大。[新载体59个真二维球图更新](../notes/2026-12-07-fifty-nine-general-coordinate-updates-on-the-complete-new-carrier-improve-the-expansive-error-but-not-the-compressive-extreme.md)中拉伸峰虽由9385降到124.8，最小相对特征值仍约1.57e−5。这些已完成的实际回执要求同时控制两个极端；换成非饱和但仍平均的目标还不够。

在一个真实材料点令当前物理和目标度量为G,H>0，定义

$$ C=H^{-1/2}GH^{-1/2},\qquad R=\log C. $$

有精确等价

$$ \|R\|_{\rm op}\le\tau
\iff -\tau I\preceq R\preceq\tau I
\iff e^{-\tau}H\preceq G\preceq e^{\tau}H. $$

因此在一个**固定**目标g=H上，若全空间／全时间均有τ≤log(1+ε)，则全部相对Gram特征值均在[1/(1+ε),1+ε]，从而相对谱误≤ε。特别ε=10⁻⁶给本题所需的统一误差门。构造期H尚自由时只能把它称为当前残差；达到候选后仍须固定同一g精化。

## 二维情况下的两个三维Lorentz锥

任对称二阶矩阵R写为

$$ R=\begin{pmatrix}a+d&b\\b&a-d\end{pmatrix}. $$

其两特征值是a±sqrt(d²+b²)，故

$$ -\tau I\preceq R\preceq\tau I
\iff
(\tau+a,d,b)\in\mathcal L_3,\quad
(\tau-a,-d,-b)\in\mathcal L_3, $$

其中L₃={(x,y,z):x≥sqrt(y²+z²)}。每一点全部方向都在这两个锥里，未挑某一根的本征向量；重根时同样有效。两个条件还自动蕴含τ≥0。

在当前自由参数z处，使用真实全链式导数DR(z)[δz]，以R+DR[δz]替换R。每个工作点产生两个**完整矩阵**线性锥；用同一个τ并最小化τ，允许附加正半定小步惩罚和原几何线性约束。这个子问题是凸二次锥规划。它优化的是局部线性预测，不保证有限步后的真非线性R仍满足预测界；后面的全域实际接受门不可省略。

相比直接在C上用互为倒数的上下标量，该表达在当前最小相对特征值1.57e−5时使用约11的log尺度，不引入约6.35万的倒数上界变量。这是当前计算输入的数值尺度选择，不是两个非线性问题具有不同的可行集合。

## 目标H自由时必须保留的导数

设S=H⁻¹ᐟ²。完整导数为

$$
\delta C=\delta S\,G S+S\,\delta G\,S+S G\,\delta S,
\qquad \delta R=D\log_C[\delta C].
$$

不能因为每次在H下白化就丢掉δH或两个δS项。物形F、归一化球图q=Y/|Y|和径密度λ都自由时，H的变化全部来自实际球图和密度的链式导数。[此前精确核](R940-an-unsaturated-log-metric-residual-has-an-exact-joint-physical-coordinate-and-radial-adjoint.md)已给逆平方根和log的对称Fréchet导数及重根极限。本次锥源直接调用同一核。

该核返回的三对称坐标是(R11,R22,sqrt(2)R12)。转换到锥坐标(a,d,b)是((R11+R22)/2,(R11−R22)/2,R12)。实际程序在均匀正点权下恢复未加权的每点导数，避免个别聚合面积权为零时除零。参数列的右尺度从当前真实Jacobian计算；正的列缩放只是变量变换。几何行也可正比例缩放，但最终审计必须回原未缩放约束。

## 整个真实新载体上的执行与接受

通用源 blob **46e0761809af38084c8ff071b812426065c63970**：
[两个完整log矩阵锥与原几何](../scripts/r940_solve_two_full_log_matrix_cones_with_geometry_for_a_joint_surface_field.py)。

实际整物驱动 blob **4e13a307051fc39f98184388c2978fc46bbd20b4**：
[恢复完整新球图并释放物形](../scripts/r940_release_the_new_complete_physical_carrier_from_the_saved_general_chart_with_two_log_matrix_cones.py)。

唯一新配置触发 **9ec4a18b1681be7fde7a4f58276e8d4bf128e17d**，[完整固定配置](../computations/20261207-actual-full-physical-and-coordinate-joint-with-two-log-matrix-cones-on-the-new-carrier.json)，固定Clarabel0.11.1。恢复工件16070184255内全部真实F／q六迹及构造径密度，把已完成59步的归一化q当新的真实基底；不重复59步或旧290050载体的任何物理步。新完整物形与球图均自由。

每个锥方向先在原坐标下检查完整矩阵锥残差、所有原线性几何行和完整Jacobian乘法一致性。随后线搜索必须同时满足：

1. 真完整498434点的最大绝对log特征值严格下降。
2. 同一完整点集的最大真实相对Gram误不增。
3. 全真实局部球图Jacobian与归一化分母正，全部996864面正向且次数1。
4. 新完整物形的全部采样曲率、两号普通与异号法球、初径量规与内法球径通过。

先检查完整谱和球图，只有通过才调用更昂贵的完整物理邻点查询。工作点预测不能覆盖或推翻任何全点拒绝；必要时把实际新峰或几何阻点加入下一工作布局。

即使这些有限接受门都通过，连续全域reach、连续坐标全局可逆、最终固定g的统一精化仍另欠证明。配置预算也不是驻点或存在性结论。所有真实接受状态都须保存后续恢复；结果回执将以独立实际日志记录。
