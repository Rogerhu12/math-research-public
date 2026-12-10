# 0.6 mm 固定指距、下端自由 80°：第一条试探方向的拉伸代价

以下 $t$ 仅为一次迭代的无量纲步长因子，端角不动。取原4197场嵌入4221方向的 G5/8192 初值和同一方向上已拒绝的 $t=1/2,1$ 两次试算。只读原始能量差。采用 N·mm，1000 N·mm 为 1 J；膜能和总势始终分开。

## 三个已有读数还能约束哪些试点

[原控制器](../scripts/contact_source_predict_correct_4f20805d.py) 的 trial 在固定指距下取 $x(t)=x(0)+tWv$。Koiter 一阶基本形式关于一阶导数是二次的；参考度量、线弹性模量和正权积分均固定。将每个材料点的膜应变乘以该点含权弹性二次型的平方根再堆叠，记为 $e(t)$，则 $U_m(t)=\|e(t)\|^2$，且 $e$ 为至多二次的向量多项式。取 $z=e(0),v_*=e(1/2),u=e(1)$，相应范数为 $Z,V,U$。在精确仿射路径上有

$$
e(t)=(1-3t+2t^2)z+4t(1-t)v_*+t(2t-1)u.
$$

由原场的膜能 5.98979619 及两点增量 56445.53113、686878.45341 得 $Z,V,U$ 约 2.447406、237.595288、828.784920。取 $0\le t\le1/2$，反三角不等式给

$$
\|e(t)\|\ge\max\{0,-Z+(4V-U+3Z)t+(2U-4V-2Z)t^2\}.
$$

右侧二次式在正半轴递增，在 $t\approx0.07877025$ 已达到初始总势 145.604442 的平方根。用这些有限精度数估计，约从该点至半步，膜能单项足以排除总势下降；如 $t=.1$ 的膜能估计下限为 .305179 J。这个点是插值下界的例子，没有进行新的积分。接触、弯曲、弹簧仅用了能量非负性。

## 原点附近的二次项

令 $d=\|u-4v_*\|$，$|U-4V|\le d\le U+4V$。膜能的 $t^2$ 系数为

$$
Q=d^2+13Z^2+\langle z,10u-32v_*\rangle.
$$

末项绝对值不超过 $Z\sqrt{20U^2-256V^2+80d^2}$。根式在区间左端为 $|10U-32V|=684.800$，超过 $40Z=97.896$，故上下界对 $d^2$ 都递增。得到 $Q$ 的数值范围约 $1.319\times10^4$ 至 $3.204\times10^6$ N·mm。该范围较宽，只描述这一个方向的膜能，不给出总势 Hessian 或缩步后的驻定结论。

## 与实际缩步的关系

[原步长代码](../scripts/contact_H080_soft_neighbour_equilibrium_in_explicit_physical_coordinates_4f20805d.py) 中 Armijo 右端是 $10^{-4}t\,s$，给起始总势方向导数 $s=-.05241406661$ N·mm。对两次实际配对功 $\Delta\Pi(t)$，原式 $-st^2/[2(\Delta\Pi(t)-st)]$ 分别给出 $3.81353\times10^{-8},1.15736\times10^{-7}$。从全步起算，取二者与 .25 的最小值，再应用单次缩步因子下限 $10^{-7}$，下一对为 $10^{-7},5\times10^{-8}$。

以上仅为保存材料点和数据的数值诊断，实算相加、乘法及配对功有舍入；没有做向外舍入包围。若改变方向、接触工况或重做自由形状松弛，就不能外推这些数。尤其不能把这个固定端角的试探代价当成手转角或改瓣幅的能垒。

[起始场](../results/runs/48506522938/extension-1-read-H060-F51-615-committed-paired-work-and-spline-observations/output/actual_H060_mobile_F51_accepted_fields_and_compensated_material_work.json) · [同向全、半步](../results/runs/48562492346/extension-1-H060-free80-F51-continue-the-original-4436-tile-material-pair/output/search/step_0000/group_000/decision.json) · [复算脚本](../scripts/H060_80_membrane_cost_on_the_rejected_search_ray_4f20805d.mjs) · [数表](../results/H060_80_membrane_cost_on_the_rejected_search_ray_4f20805d.json)。在工程目录运行 `node scripts/H060_80_membrane_cost_on_the_rejected_search_ray_4f20805d.mjs --check`。
