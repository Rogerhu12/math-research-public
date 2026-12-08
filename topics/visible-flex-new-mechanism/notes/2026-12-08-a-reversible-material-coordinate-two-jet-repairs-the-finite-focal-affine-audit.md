# 原二阶相减失败与固定、可逆的物质坐标二阶变换

本条保存一次实际失败及其修正。它不声称新的接受步、全域 reach 或完整共同度量已经得到。

## 真实父态与首次失败

唯一父态是 [原生六步极盘续程的完整二十六步球](2026-12-07-six-real-polar-steps-retain-a-complete-twenty-six-step-sphere.md)，不是另一独立参考物。原 run 47930254220 / job 147016452471 的完整工件16116315056长238577996字节，SHA-256为
914f83ba4d8844c1a3618355e451389ab7ea6e03bec6660ac3dbe1d83ec934d1。
其全域最大绝对对数谱误为 .24808720228633505，Gram 峰 .2815716833023605，540930站与1081856个物理面、球图面均已接受；累计26次 joint 与此前10次物理更新均不重做。

首个有限焦续程 run 47946549895 / job 147073427342、触发提交
41357e919b787b07cfd362a267729fc18103da64，科学外计时66.099276171秒，在新链审计处退出，**新锥零个，接受步零个**。源 blob 为 dc133b41c25fbfd887d88faf50311acfa4e17676，配置 SHA-256 为
29d75c7e438bb138bfbd78c6f7eaedfc991a1cd65d7ba1faded30bf9a358d540。

四份输入均原样恢复并核对哈希。父态对数峰与 Gram 峰的重建差分别为
5.273559366969494e-16与6.661338147750939e-16。原127个随机真六迹的独立有限焦核审计与原极盘审计仅恢复，不重复。

新165站链中，实际仿射场的二阶相减最大残差为
2.1187496201946487e-11，超过保留的2e-12门。实际有限法向公式差
3.3306690738754696e-16，二形公式差1.5504131312127356e-10；
真双焦矩阵减所证内矩阵的最小特征值4.891744939370737e-11；
没有信赖域或半径失败，也没有内约束通过而真约束失败。
该随机方向本身无需可行；这一步检验的是链、公式和界。
失败工件16115469626，3922字节，SHA-256
985bdd5995c8a0bfb64964c009af3ccb8d7fa8af2fa4d45176f9d494185c8af3。
失败记录不删除，也没有将原门槛放宽。

## 固定二阶坐标的精确恒等式

令实际父态在某站的一阶向量为 A_i，二阶向量为 H_ij，G_ij=A_i·A_j。
定义固定系数
$$
\Gamma^k_{0,ij}=(H_{ij}\cdot A_\ell)(G^{-1})_{\ell k}.
$$
在该站，取局部坐标二阶映射
$$
x^k=x_0^k+y^k-\tfrac12\Gamma^k_{0,ij}y^iy^j .
$$
其一阶导为恒等，故为局部可逆坐标。对任意实际标量或向量场 V，全部六迹的变换是
$$
\widehat V=V,\qquad \widehat V_i=V_i,\qquad
\widehat V_{ij}=V_{ij}-\Gamma^k_{0,ij}V_k. \tag{1}
$$
逆变换在二阶槽中加回同一项即可。不同站可以用不同局部坐标；
这只是同一真实物质场各站的喷射表示，并非新增物形自由度，也不需要把这些局部图拼成一个全域线性坐标。

对任意有限试态 F，式(1)减掉的向量总属于该**试态自身**的切平面。因此
$$
\widehat G=G,\qquad
N_{\widehat F}=N_F,\qquad
N_F\cdot\widehat F_{ij}=N_F\cdot F_{ij}. \tag{2}
$$
固定系数不随试态或方向变化。这也使实际 JVP/VJP 保持在同一个仿射空间。
全物点、物理两形、法向、内球中心、真实直径及支撑量均不变。
在父态，式(1)正好消去二阶向量的切向部分；因此可避免用极大的坐标切向项相减来求有限物理增量和第二基本形式。

实际基函数仍是原世界位置上的紧支函数与真实标量软掩膜的乘积。
对 W、球坐标 Y 和标量掩膜同时施加式(1)，再按真实乘积与复合链式法则直接重建全部稀疏列，得到同一原函数的变换后六迹。
单独从已经舍入的稀疏 Hessian 列减去大连接项会保留原消去误差，因此没有采用那种处理。

## 实现与原物质六迹的导出

新源提交472d12073294ea4986c09714bc7321539255097d / blob
3f2d14466cce71319fc9300bdc218012d19d21c1，在
[scripts/r940_continue_the_true_polar_sphere_with_actual_convex_finite_focal_reserves.py](../scripts/r940_continue_the_true_polar_sphere_with_actual_convex_finite_focal_reserves.py)。
连接的2×2逆和式(1)的加减使用 NumPy longdouble，实际尾数位数、原二阶量、连接与变换后量级均由新原生审计报告，不预造量级结论。

两形不变性在整个540930站逐块核验。实际父态的四帽和两闭腰参数固定，父物六迹已包含这六个参数所确定的真实几何；只将它们的**增量**置零，并不删除这些物理部件。所有可动物理、球图、径密度、模数和直径列仍保留。新的 View 与 transpose 明确移除六个不可动方向，避免无用途的全域非线性列。

导出适配源提交ca852aaf3ab47cdef6bad1e40675a3e126745849 / blob
8b06778f4524967bc3b20417bb37408f339ba398，在
[scripts/r940_export_original_material_jets_from_the_polar_joint_continuation.py](../scripts/r940_export_original_material_jets_from_the_polar_joint_continuation.py)。
它从原 polar base 63ed8eafc20cf2c257be6ead21b65da6fe2228ac 仅增加可选导出钩子。

物理导出先逆变换实际增量，再加原父态六迹。因此零变化在原物质坐标仍严格为零。
球图和 Y 六迹同样恢复，再用原线性图变换的逆转回原物质坐标。输出的
physical_six_normalized、world_six_global_rows、pole_six与全部Q/Y字段都不是内部的协变二阶数组。
原始掩膜、物质次序与 source_chart_transform 保留，原硬六迹1e-9导出门再次核验。

## 唯一修后续程

新配置触发 f2b570a9782a0a47d415ba0207f46efa1693f231 / blob
adb146c9179f13dde0feae9e70ccca0ff8962e2e；host
49fe1bdf8da2df124c55023d37d4c816206a5c1e / f5452fe7f828dd19784d69797d7e640d31918a96。
唯一原 run **47951337682 / job 147089905415** 已恢复并核验全部原输入、编译全部固定源码，开始新的科学链。

仿射审计2e-12、JVP/VJP与有限差分、二次焦界、原锥1e-8/实际锥2e-6、全场几何2e-9、硬六迹1e-9和硬度量3e-8等门全部保留。
[有限焦定理](../results/R940-a-convex-quadratic-remainder-enforces-both-finite-step-focal-inequalities-for-an-actual-surface-displacement.md)
只对真实有限仿射增量给出双局部焦矩阵内界；完整连续 reach、全域共同度量和所有最终完成门仍按原任务继续。
