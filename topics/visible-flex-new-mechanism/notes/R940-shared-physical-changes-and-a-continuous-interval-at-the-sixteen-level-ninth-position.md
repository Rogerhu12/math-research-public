# 十六层第九姿附近的整时段和共同靶

**离散试算。** 从[十六层五姿一 ppm 证书](../results/R940-all-five-sixteen-level-spheres-pass-one-ppm-on-the-whole-material-domain.md)恢复真实物理位置。两份输入为 Actions 存档 16602995023 的 pivot-1.npz 和 16693264218 的 local-0.npz，SHA-256 依次为 5942790f92722618220befc2fcbd3d9fac09b523be2e8bd3d369476e1827768a 和 cf80568159958aa2f18aeebb2bb4ac0f736d21a25fe82d5809617f6c932f3858。均按真实系数恢复到独立采样位置。只取原第 0、9、18 姿，另两姿由交换 $x,y$ 和材料角反射得到。第 18 姿在此反射下不变。

记三个独立位置为 $P,X,C$，增加一整段 $X+sW,\ 0\le s\le1$ 及其交换段。新增的标记截距差是 $h=W_x(0,0)-W_y(0,\pi/2)$。记 $g_U=dU^T dU,\ B(U,V)=(dU^T dV+dV^T dU)/2$。整段的二次 Bernstein 控制张量为
$$
                 g_X,\quad g_X+B(X,W),\quad g_{X+W}.
$$
与 $g_P,g_C$ 及交换对应张量同价。因为误差球凸，控制张量全过即整段全过。空间仍需全域检查。下文均以修改前的 $C$ 所诱导的度量作正交架，矩阵用 $(A_{11},\sqrt{2} A_{12},A_{22})$ 三实数表示。固定比较张量可以随空间点改变。所有自由拟合均允许更换固定比较张量，故各行之间无同靶断言。

## 同时修正三个独立原姿和增量

[Run 49230050001](https://github.com/Rogerhu12/math-research-public/actions/runs/49230050001) 的[原生脚本](https://github.com/Rogerhu12/math-research-public/blob/f5fc79bb2d0b40af6fa78b8379cf683fc8a24540/topics/visible-flex-new-mechanism/scripts/r940_joining_the_actual_sixteen_level_anchors_to_a_free_affine_segment.py)恢复位置后，把原 344 个径向结中每第三个同第一层原结及末结合并，得到 142 结。角 22 段，每片三个方向样条加极点三个自由度，四个场共 37440 列。第 18 姿增量取真实交换对称投影。原第 0、9 姿截距差分别锁在 $.89645173269745,.53368615543421$，$h$ 作为第三个严格线性约束。用相对 $g_C$ 的四个控制张量差的一阶线化去联解四场。每步在 86 角段、三径偏网拟合，在全 344 结、两径偏、218 角段的分离网上查。最后加到四径偏、448 角段。

重估自由靶时先取九个控制张量均值。误差超过 1 ppm 与均值峰八成中较小者的点，取最坏至多 15000 个，逐点做 36 步谱球投影更新。其余点沿用均值。表内误差是原正交架下对该选靶的绝对差谱范峰，**并非**最优靶下界。原五姿在这个保守方法的估计为 1.356 ppm，已知其更好选靶严格通过一 ppm。焦乘积只取三个原姿、新端及新段中点的采样最大绝对主率乘 $.298654$。

| $h$ | 步号从零起 | 谱峰 ppm | 焦乘积 |
|---:|---:|---:|---:|
| −.00025 | 1 | 3.33124 | 1.08871 |
| −.00050 | 5 | 5.69325 | 1.31346 |
| −.00100 | 7 | 11.47015 | 1.57674 |
| −.00100 | 8 加密复查 | 12.76190 | 1.61871 |

九步累计字段按每步全系数以小端 binary64 依次串联的 SHA-256 为 9f4c6d69bc820e8362576deee90f85d61392594d9c33ce9df852e54e5965c658。这里连局部短段也没有达标，需改变最小二乘准则并在求解时同步控制曲率。

## 直接在四场内迭代加入自由共同张量

[Run 49230381629](https://github.com/Rogerhu12/math-research-public/actions/runs/49230381629) 的[脚本](https://github.com/Rogerhu12/math-research-public/blob/f5b52bf3ed5b21fec9453e1360d5bbe8f353a59a/topics/visible-flex-new-mechanism/scripts/r940_a_free_common_tensor_for_all_three_bernstein_controls_of_a_new_label_nine_affine_interval.py)沿用上一节四个位置未知场、严格截距条件、空间网与复查方法。每步的固定 Jacobian 分解后做 42 次反射投影迭代。共同张量相对中央真张量作增量，强制交换对称，并投到以零为圆心的谱球内。各控制误差投到以这同一个增量为圆心的谱球。每三次更新一次真实二次余项，最终用真实修正位置重新评价。

| $h$ | 正则权 | 投影半径 ppm | 复查谱峰 ppm | 焦乘积 |
|---:|---:|---:|---:|---:|
| −.00012 | .000006 | .92 | 2.01553 | 1.00375 |
| −.00025 | .000002 | .94 | 2.06724 | 1.04664 |
| −.00040 | .0000008 | 1 | 3.97803 | 1.14604 |
| −.00055 | .0000005 | 1.1 | 4.67200 | 1.19115 |
| −.00075 | .0000005 | 1.3 | 6.42156 | 1.33179 |

加密最后一行得 6.43278 ppm、焦乘积 1.33179。五步累计字段按上一节相同顺序的 SHA-256 为 e520eeef37fe5cc4df3df20543c2721bda72b2fc24c476981b84c57b89f8bf46。同样的 $.00025$ 截距改变所需的试算谱峰下降，但曲率和谱误两项仍超。

## 以旧第九姿为中心的两个独立端点与焦限制

[Run 49230907989](https://github.com/Rogerhu12/math-research-public/actions/runs/49230907989) 的[脚本](https://github.com/Rogerhu12/math-research-public/blob/0c1937c5a83c1a3c65ae3310820a622410ca0cc4/topics/visible-flex-new-mechanism/scripts/r940_cooptimizing_both_endpoints_of_a_short_interval_at_the_ninth_anchor_with_focal_constraints.py)固定第 0、18 姿，替换第 9 姿为 $X+U$ 至 $X+V$ 的连续仿射段。截距改变量分别锁为 $-h,+h$，两个修正可独立改变。令 $D=(V-U)/2$。把两端的度量与各自减去 $2g_D$ 的度量同时放入共同张量的谱球约束，后二者的平均正是中间 Bernstein 控制。加入原绝对焦乘积大于 .982 处的线性主方向限制，终价取 .997。共 802 个焦方向。用 46 角段、原 142 径结、19416 列，正则权 $10^{-5}$，每个 $h$ 独立做 64 次迭代。

重新计价时弃用最坏 15000 点的截断，均值误差超过 .92 ppm 的所有点均做 58 步中心投影，再除以该靶相对旧中央架的最小本征值下界。这是所选靶相对谱误的采样上估。原五姿复算 .99420 ppm。全段焦乘积另用 $X_s$ 的未单位化法向量与二喷相乘的三次多项式。其四个 Bernstein 控制的谱范乘 $.298654$ 再除以 $(1-\eta)^2$，其中 $\eta$ 由同一旧架的三个度量控制给出。这两个 $(1-\eta)$ 各控制法向量长和切向长度平方。第一张复查网为 216 角段及每个完整径段两个偏置。对最佳行改用 438 角段和四个偏置。

| 截距全宽 | 求解投影半径 ppm | 相对谱峰 ppm | 新段全时焦乘积 |
|---:|---:|---:|---:|
| .00015 | .937 | 1.73654 | .998793 |
| .00027 | .966 | 1.87640 | 1.001978 |
| .00041 | 1.02 | 2.39779 | 1.019579 |
| .00015 加密 | .937 | 1.77933 | .999071 |

三个试解两端系数按小端 binary64 顺序串联的 SHA-256 为 de45aae7f47805e7aff2c1ab37a72d4a52156350d9ca1eb260a6c9cf127d3209。最短段的焦乘积在复查网全时过，谱误仍超出一 ppm。未检全法管。

## 静态物形和单位腰速联调

[Run 49231241488](https://github.com/Rogerhu12/math-research-public/actions/runs/49231241488) 的[原生脚本](https://github.com/Rogerhu12/math-research-public/blob/9b8e7a3a623f19918849659e1dc952a2f2958a8e/topics/visible-flex-new-mechanism/scripts/r940_tuning_the_actual_three_independent_spheres_together_with_a_unit_velocity_at_label_nine.py)恢复四个独立场，仍锁前三个截距。第四场 $V$ 的截距为 $h$。这次把 $g_P-g_C,g_X-g_C,2B(X,V)$ 合成一个最小二乘问题，允许 $X$ 的改变直接影响一阶可动性，并带上三个静态姿的线性焦限制。换成 26 角段，92 角段三径偏训练。表中一阶速度指 $2B(X,V/h)$ 在原中姿正交架的谱峰。此处 $h$ 是一阶项的权，无实际时间宽度含义。静态用上一节加密投影方式重估。

| 步号 | $h$ | 静态 ppm | 静态焦乘积 | 一阶速度谱峰 |
|---:|---:|---:|---:|---:|
| 0 | .0006 | 1.79486 | .99757 | .019813 |
| 1 | .0006 | 1.75662 | 1.00246 | .019960 |
| 3 | .0012 | 4.85996 | 1.05072 | .029719 |
| 5 加密 | .0025 | 19.19087 | 1.98876 | .055415 |

六步摘要 4308f7ec3536453cf096c73622aca1f62fd889212d52eefc17893d215e270eab。这个联合方向连续加权后失稳，线性焦限制也被更新后的真焦破坏。尚无精确单位速度核。

## 保留全部原五姿的真实短段

**数值。** [Run 49231527529](https://github.com/Rogerhu12/math-research-public/actions/runs/49231527529) 的[脚本](https://github.com/Rogerhu12/math-research-public/blob/90d1241813bb98d4778b28678031b5c1cf10e8e4/topics/visible-flex-new-mechanism/scripts/r940_active_material_sites_for_a_true_symmetric_velocity_through_the_ninth_position.py)第一次在这里保留完整原五姿并把第 9、27 姿各自扩成一个连续段。在独立加密网得到单个共同张量上估 $.997360$ ppm、段内焦乘积上估 $.999889$。这是所有时刻的 Bernstein 估计在离散材料点上的结果。两个短段与三个静态姿之间仍未连通，不是完整运动，未作空间区间证书、全管检验或冻结连续靶求精。

取第九姿的真实物理修正 $X+\sigma Z$，$-1\le\sigma\le1$，锁截距速度 $h$。原姿在 $\sigma=0$，第二十七姿取交换。三个控制张量是
$$
    g_X+2B(X,Z)+g_Z,\qquad g_X-g_Z,\qquad g_X-2B(X,Z)+g_Z.
$$
用原五姿的共同谱球中心作初靶，在 252 角段、每径段三偏的所有位置计算各控制相对初靶的误差及最不利主方向。每轮取最坏至多 5000 个超限方向，前六轮阈值 .974 ppm，后六轮 .986 ppm。对真控制张量直接线化。在截距不变的子空间，以正则化的应变和焦方向平方和作二次型，解非负乘子问题，逐步线搜真值。角 56 段，仍用 142 径结。正则权 $.00001$，焦方向平方法权 $.000001$。初始单位截距速度按这一二次型取极小者，随后每个试验用前一试验的缩放速度。初靶残差与最后独立重估靶的残差可有差别，二者均未断言最优。

| $h$ | 初靶控制峰 ppm | 全集重估 ppm | 整段焦乘积 |
|---:|---:|---:|---:|
| .00003 | .975739 | .993170 | .999889 |
| .00005 | .981408 | .993221 | 1.001704 |
| .00008 | 1.013432 | 1.000527 | 1.003754 |
| .00012 | 1.111919 | 1.067734 | 1.013165 |
| .00003 加密 | — | .997360 | .999889 |

最后一行重新生成 438 角段、每径段四偏的全五姿与两段，从头重选单一靶。修正后截距范围 $[.53365615543421,.53371615543422]$，第一姿截距仍为 $.89645173269745$ 左右。四次试验的系数按小端 binary64 顺序的摘要 cc7902d6d7e0956cc1e0576553aeb3345392088f7312f36b754890d83dfffdc5。共同张量的数值余量很小，方向约束还须和焦方向一起加密。

## 链接与并行工作

[旋转轴弦长仅三种](../results/R940-three-axial-chord-lengths-suffice-to-test-image-change-on-any-symmetric-embedded-sphere.md)给三镜实际仿射段任四时中的换像保证。前史如下。

[整球真实时间](../notes/R940-recovering-the-entire-material-clock-from-physical-parallels.md)。自由腰材.30062，23段12阶自由1434 ppm，冻结双十阶靶2315→1456 ppm，两者空间网全时管余量正。

[第十一端对](../results/R940-an-exact-large-isometric-noncongruent-pair-on-a-single-thick-sphere-motion.md)实际管>.21245、终材>.6383、同g非全等，正片反号。[切向峰也排除](../results/R940-the-focal-bound-closes-the-tangential-exception-for-all-single-rotation-modes.md)旋转中面任单模相反端有初焦界及正片不反号则材幅<.298D。二六混模仍翻号。

[凹高芯与双桥三证](../notes/R940-three-concave-height-bridge-certificates-and-the-original-B-cap-index.md)。整腰、双桥同g，D初<9.562、管>.99、材>3.156。壁桥间初路<1.254而末弦>1.330，四盘须改初形。


