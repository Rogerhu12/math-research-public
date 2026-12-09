# 新短芯采用真实入口弧长诱导的 Gauss 计算坐标

接续[同源位置芯的真实剩余缺陷](2026-12-09-the-position-consistent-core-removes-the-entry-defect-but-retains-a-terminal-transition-error.md)。原椭圆角图短芯及其后处理已经完成，不重放；本次改变计算坐标和保存变量，仍只处理 z≤.02。

## 固定坐标的精确关系

令 ξ=s0/R，其中 s0 是真实入口腰的弧长，R=P/(2π)。以入口法线角 θ(ξ) 作为静态 Gauss 图，则
\[
j_{\rm map}(\xi)=d\theta/d\xi=R\kappa_\Gamma(R\xi)>0,\qquad
\int_0^{2\pi}j_{\rm map}\,d\xi=2\pi.
\]
原质量坐标未知量 p,q 改存
\[
P_c=pj_{\rm map},\qquad Q_c=qj_{\rm map}.
\]
入口 p=1/κΓ，故 P_c=R 且 Q_c=0。实现的状态直接存 **P_c−R**；高频数值滤波也只作用于这个偏差及 Q_c，避免对常数背景反复相加减。

令 C=q²−d²p²、A为其 θ 平均，B_θ=(j/J)(C−A)，B在初射线锚为零。换坐标后的方程为
\[
(P_c)_z=J^{-1}\{-\partial_\xi(Bp+q/L)+(j/J)P_c(1-A)\},
\]
\[
(Q_c)_z=J^{-1}\{-\partial_\xi(Bq+d^2p/L)-(j/J)Q_c(1+A)\},\qquad
L_z=jLA/J^2.
\]
它们是原方程乘固定 jmap 的结果，不是另一个几何目标。离散 A 使用带 jmap 权的归一均值，实际 jmap 平均偏差单独记录，不能当成 exact 周期积分证。

材料射线的计算坐标满足
\[
\xi_z=\frac{B+q/(Lp)}{Jj_{\rm map}(\xi)}.
\]
射线状态只存 ξ−u。每次射线评价直接用同一 Γ 在真实当前 ξ 的曲率恢复 jmap，四点周期插值只处理 P_c−R、Q_c、B及演化的小量；不会再插值入口的大 p0。位置及框架仍直接演化相对入口的小偏差。

## 真正执行的新增输入

固定 Γ06a3eaff、同一 λ=3/25、原入口高度。131072 个新 Gauss 计算点、**16384** 材料射线、80 深度区间，RK步≤.0000625。源要求入口六个修正喷**逐位均零而无需投影**；若不满足立即停止保存错误对象，不能静默归零。

完成新短芯后，只以 δX、δXz、δXzz 定义全模 Fourier×共享深度quintic 的单一位置函数，随后评价 **7864320** 个新材料点的第三喷、GC/frame/位置缺陷。保存积分器、直接六喷、最终实际系数、每深度剖面及最坏地址，对比既有 Fourier 对象的已保存峰，无旧点表重算。

[配置](../computations/20261209-new-short-core-in-the-true-entrance-arclength-Gauss-coordinate.json)与[源](../scripts/r940_evolve_a_new_short_core_in_the_true_entrance_arclength_Gauss_coordinate.py)完整限定这一次新输入。没有改变正在进行的34物覆盖续解，也未重做原.45全肩。返回前不预填改善结论；有限点结果仍须通过全胞定向残差桥才能成为精确GC距离证。
