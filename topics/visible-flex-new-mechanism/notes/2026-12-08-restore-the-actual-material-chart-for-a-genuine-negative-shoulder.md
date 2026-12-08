# 真负曲率肩的完整材料坐标输入

旧三次混合物领已由 [严格不相容证明](../results/R940-the-actual-cubic-onset-cartesian-collar-cannot-exactly-realize-the-fixed-negative-quartic-tail.md) 退役。本请求不再优化该物领，只恢复新肩必须使用的实际材料图和完整同一目标。

原 Q64 的实际任点接口为 `C2DiskMaterialChart`（blob `2adb190681383f472daf5eeefaab6ef4e1e271bb`）与按原顺序前置复合的 `ComposedDiskChart`／`CompactDiskMap`（`92eede5ecaca4cf00a483e1b486e25d4b454f9e0`）。从真实八步末物 `d51c1aa0` 原样恢复基系数、全部紧支图和已付证书，再后置真实十六完整层 `d16a0674`；不重新拟合、不重新接受旧优化步。恢复的六喷先与原完整 `2b367c78` 检查点库的确定非平凡子集比对。

对原完整目标 `55053572`，记 \(s=|Q|^2\)、\(\rho=e^\alpha\)、\(A_s=\pi\rho\)、切向半径平方 \(W\) 及原极正交标架交叉项 \(b\)。坐标

\[
 u=\arg Q+\psi(s),\qquad
 \psi_s={b\over2W},\quad\psi(s_f)=0,\qquad
 z={A_f-A(s)\over2\pi R}
\]

严格把该目标改写为

\[
 g=W\,du^2+{1\over J^2}\,dz^2,\qquad J^2=W/R^2.
\]

在当前负尾，\(J^2=1+\lambda^2z^4/6\)、\(\lambda=.12\)，正好是 [全圈 Cauchy 新肩](../results/R940-a-curvature-mass-coordinate-develops-the-entire-nonconstant-waist-through-an-explicit-negative-area-law-shoulder.md) 的同一个度量。所有首二导通过实际 Q 的六喷链式计算，故内芯不是仅沿原经线或仅匹配角张量。

新脚本保存任点恢复接口、原已付参数、确定参考六喷及完整张量坐标检查；原点不属于肩坐标域。另在整个新肩环带用 \(257\times131\) 个独立点价完整两特征值。数值剪切原函数由 DOP853 计算，报告其实际误差门；这不是 Cauchy 世界场的连续误差证明。

外世界后继采用真 Cauchy 问题的解作为基线，并允许外世界改变；平滑切换用两端所有阶平坦的指数函数。近似 Cauchy 场的各六迹不能无验证地拼成同一物理函数导数，数值实际世界采用同一位置函数的导数重价，同时保留到真 Cauchy 解的误差。原连续管不迁新物。完整共同 \(g\)、全时管和最终冻结精化仍未完成，继续执行。
