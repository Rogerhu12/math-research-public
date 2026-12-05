# 47550510790：八个存量完整谱锥的更严求解仍没有通过原完整门

**数值证据，零新几何、零新线性化、零接受材料层。**

[九实际时刻47548559876](2026-12-05-47548559876-nine-actual-times-with-the-complete-material-spectrum-and-one-gated-real-layer.md)中八个模型的原始矩阵、rhs、目标和参考全部按哈希恢复。这次只各求解一次，设置从2e−9收紧至2e−11，直接线性求解的迭代精化相对／绝对阈值1e−14、最多20步。变量、边界、所有Lorentz锥和外部2e−8门均未改变。

run **47550510790**，job **145768885338**，trigger **c0b3c4fc0fa6457c8029d50e7ba09fc61981a2a4**；[脚本](../scripts/r939_refine_the_retained_eight_material_spectral_cones_at_stricter_solver_tolerances_without_changing_any_original_gate.py) blob **5b1cafe3a0d814c3d634186e8733185c3dc6fd3d**，[参数](../computations/20261205-one-stricter-solve-of-eight-retained-nine-time-material-cones-with-original-gates.json) blob **95e7e08f49ab1f418bdca3a3f49a9c142ce01719**。设置字段以[Clarabel官方设置文档](https://clarabel.org/stable/api_settings/)为据，运行版本仍0.11.1。

| 索引/层 | 旧最大raw缺陷 | 新最大raw缺陷 | 新状态 | 完整原门通过 |
|---|---:|---:|---|---|
| 8/1 | 4.47478e-8 | 1.41269e-8 | AlmostSolved | 否 |
| 4/0 | 2.75375e-8 | 4.16008e-9 | AlmostSolved | 否 |
| 2/0 | 3.83402e-7 | 3.80957e-7 | AlmostSolved | 否 |
| 6/0 | 2.53353e-8 | 1.11277e-8 | AlmostSolved | 否 |
| 1/0 | 3.68885e-8 | 6.38193e-9 | AlmostSolved | 否 |
| 3/0 | 3.71401e-8 | 1.23584e-7 | AlmostSolved | 否 |
| 5/0 | 2.31781e-8 | 2.16008e-8 | AlmostSolved | 否 |
| 7/0 | 1.78332e-5 | 5.88171e-7 | AlmostSolved | 否 |

其中8/1、4/0、6/0、1/0的新raw最大缺陷已小于2e−8，但均返回AlmostSolved。原门还要求Solved，因此没有将这四个方向改称成功，也没有用于新真实几何。2/0、3/0、5/0、7/0还有超限raw残差；尤其3/0等式余量变差，故不能说收紧停止阈值必然提高所有外部精度。

恢复H与原base_W/reference_G的最大差不超过1.34e−15，重复SOC坐标行差精确为零。E00/E01/E11直接由保留A的两号锥恢复，不重算任何物理导数。八个raw向量、完整Q与冻结base-Rayleigh Q0、独立PSD参数参考载荷、全部当前／参考压力和无截断双锥特征值都保存。

科学段 **97.995741718 s**，外层 **98.454637556 s**。8次更严solver，0新完整模型、0物点、0非线性试幅，0原门放松。工件 **15945975767**，**60431840 B**，SHA-256 **e8bc800e40d304e4f1adfa136ea9ad4bf15da8039141b0c4738513d7892bc72f**。summary18681 B，SHA-256 **8e1690e9a5fa7613c04c55daccbfc251d8a99d939bf2f7d3a705625637466bf2**；[全回执及成员](../computations/20261205-stricter-eight-cone-return-and-complete-raw-transfer.json)。

## 下一种实质求解改变

不重复相同容差试探。由旧点的精确Lorentz余量及dual载荷选完整三行锥，保留全部线性／边界行，求解原问题的约束子集。每轮在原完整A检查遗漏锥并加入实际违约者；子集dual回填原索引，遗漏锥dual置零，遗漏slack取原b−Az，所有raw子解与索引保存。只有子解Solved且原完整模型的同一外部门全部通过才交真实四布局试幅。

这没有换参考、换原有限问题或将采样谱方向削成几条射线。若原问题写成各自独立的正交锥积，则一个子问题的可行最优解同时满足所有遗漏约束，且它的对偶零扩展满足原平稳性时，原问题的同一原始／对偶目标给出同一个最优值；原完整KKT检查就是这里有限数值实现必须验证的内容。若未过仍保留为数值失败。
