# 47417579394：准确厚 U 母体的首轮全空间求解，以及独立布局揭出的弯曲峰

**启发式/数值证据；未完成。** 全域厚母体的证明仍成立，但下面真实变形后的六个候选没有实现同一旋转度量，也没有保住所要求的法管。特别，不能把工作布局的末曲率 4.2044 当成完整形状的曲率上界：两个独立布局分别读到 38.2391 和 6.10585。

## 唯一官方执行

会话 Astra-new-mechanism-4fe8b2c7-20261202；run [47417579394](https://github.com/Rogerhu12/math-research-public/actions/runs/47417579394)，job 145337283332，attempt 1，trigger 9120d146f602f11648b3207da6b312315258b55f。workflow blob 14a96671b9a1a7a3d055ddbbabcc3bc455fbaad0。配置 [folded-stadium-real-space-common-metric-20261204.json](../computations/folded-stadium-real-space-common-metric-20261204.json)，blob b052742c40a99f10c33a783c4343b6e594a6edd8，SHA-256 3dc55e3a057ee6ad0c247d74230487da9dabec9774483b9fa08c60e91c2eb205。

全部源码在本次 runner 按 git blob 验证；numpy 2.3.5/scipy 1.16.3/Python 3.12.14。科学时间 213488224209 ns，含 import 的入口时间 214021348861 ns。六段各最多 22 次函数评估，共 132 次，六段均达到评估上限，**没有一段报告求解收敛**。这不是某个固定 $g$ 的精化：每一段同时变更真实空间桥和候选度量。

| 源码 | git blob | 字节 | SHA-256 |
|---|---|---:|---|
| scripts/r938_change_the_complete_folded_stadium_bridge_and_one_rotational_metric.py | 703f7f99d56e4e8eb0563e336c05db756b5628b8 | 17890 | df70e0a0a34e46ae687bc5c064d9de0ee96084178b26833d95eab939c1297e3c |
| scripts/r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks.py | fa4248da32322000385f180ac2f771de5f4a1fb9 | 9097 | 5054a8e478cb43e0495d568bfef91f952538f02fe54acc1580e7ff3be398f3a8 |
| scripts/r938_exact_two_jet_material_charts_on_star_shaped_skew_polar_parallel_bodies.py | 602a0501216cab89f5ab13e2756c2123276515cf | 9431 | 48eace35b02b2b7578a3190eecda3dfd6b2d86bc346b40bc38268d0a15035c4b |
| scripts/r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric.py | 179b37bf67fc85a17ca71e93ff2bf11f321292ed | 15886 | 68842d85034c3d7cb7832f4ac173032b5900df762247847065040aad00cda5b6 |
| scripts/r938_solve_the_new_complete_tilted_round_carrier_and_its_actual_fixed_metric_reads.py | 675546c1fb43404c93ddbdb6ade854ca2e4df6a4 | 9861 | 686dc213144a88ae64d05918d1f7719e1f82ecf2743c355a01a27ea75cda503d |

## 真正起点及解析导数

新母体参数 $b=1.006,R=1.02,\rho=.47$，两种正部平方平滑宽 .0005，弯率平滑宽 .001。其全局 $D<4.492,\operatorname{reach}\ge.469$ 的完整证明为 [解析回折球](../results/R938-a-smooth-folded-stadium-has-explicit-material-two-jets-and-a-whole-two-sided-normal-tube.md)。本次实例的展开长度 5.2174245066615885，上下中心半高 1.0200000136165577，未折弯球的严格半径界 0.4699999516440981。

首完整工作场有 5896 个含硬盘检查点：实际点云直径下界 4.43875327685、最大主曲率 2.12765969502，两号最大球缺陷均为约 $-3.46\cdot10^{-8}$。这些有限读数与严格母体证明一致。材料图根残差不超过 $1.123\cdot10^{-15}$，射线横截斜率至少 .12903257，弯曲坐标因子至少 .53921569，方向行列式至少 .31370212。

位置的一、二阶六迹全部从真隐式根及实际折弯链式法则计算。13 个新核验点的差商步长由 $8\cdot10^{-6}$ 降至 $2\cdot10^{-6}$，最大相对一、二阶读差由 $2.60\cdot10^{-8}$ 降至 $1.63\cdot10^{-9}$。32/64 个固定 Gauss 节点的弯率积分在这 13 点的六迹差为数值零。新目标的方向导误差 $3.741\cdot10^{-10}$，伴随误差 $5.43\cdot10^{-18}$。

起点的角平均候选度量很差：参考拟合得到 lapse 范围 .9598 至 19.2928、纬半径范围 1.003 至 3.54184；首场最大相对 Gram 误差 29.43655、RMS 1.25113。**准确空间法管并未自动给出准确共同度量。**

## 实际空间变化与同一候选度量的末读

空间自由度为 24 个径向样条乘 21 个角模乘三个 Cartesian 分量，共 1512；另 16 组 lapse/radius/connection，共 48 个度量系数，总计 1560。所有形变在两端开硬领上消去位置二阶迹。球约束从第一步就包含每个源点、每个符号的最坏比例和实际缺陷对，包括初始未接触的近对；每段重新选取，连同全点云最远对和真实球穿深一起进入目标。没有用包围球替代全直径。

| 段 | 函数/雅可比评估 | 最大相对 Gram 误差 | Gram RMS | 工作最大 $|\kappa|$ | 实际 $D$ 下界 | 两号最大球缺陷 |
|---|---:|---:|---:|---:|---:|---|
| 0 | 22/20 | 14.09998441 | 0.79247099 | 3.36452002 | 4.38298078 | 0.01302686 / 0.06303795 |
| 1 | 22/17 | 11.78820098 | 0.72345057 | 3.81477962 | 4.38155107 | 0.01765778 / 0.07224055 |
| 2 | 22/16 | 11.15737703 | 0.70569522 | 3.93664993 | 4.37836108 | 0.01720722 / 0.07553555 |
| 3 | 22/18 | 10.50404853 | 0.68767406 | 4.08825605 | 4.37510055 | 0.01690198 / 0.07821486 |
| 4 | 22/14 | 10.19572747 | 0.67908979 | 4.16726091 | 4.37420499 | 0.01587852 / 0.07869636 |
| 5 | 22/15 | 10.08878150 | 0.67585124 | 4.20437391 | 4.37415735 | 0.01537664 / 0.07870496 |

工作布局中的 RMS 降低，但最小度量特征值已经降到 .00013177，最小面积从 .41009 降到 .12613，表现为很强的各向压缩。两号实际球缺陷也从母体的非正值增加到 .01538/.07870。因此不能用目标下降来声称已保住厚度。

末控固定后，两个独立布局均使用**同一组候选度量系数**：

| 实际读数 | 79×127 加硬领站 | 107×167 加硬领站 |
|---|---:|---:|
| 最大相对 Gram 误差 | 7.97784431478 | 7.45573375894 |
| Gram RMS | .66954392474 | .67044880091 |
| 最小度量特征值 | .00012761164 | .00011352004 |
| 最大主曲率绝对值 | 38.23905722205 | 6.10584670789 |
| 最大曲率材料 $(q,u)$ | (.9054050633,3.8723716313) | (.6404392523,5.0953622932) |
| 点云直径下界 | 4.38251431797 | 4.38491844851 |
| 第一号球缺陷 | .01834479455 | .01788670681 |
| 第二号球缺陷 | .08268988533 | .08180831341 |

两端硬领六迹改量为数值零。已输出完整封口 OBJ 974290 字节，但它只是失败候选网格，不是合格连续族。两种独立布局的显著曲率差要在后续真实几何上解析定位，不能取较小值或只加密没有最坏点的布局。

## 保存账与下一次实际变化

本轮未重算旧倾盘或旧 U 距离试验。完整首参考训练场、六阶段实际字段、所有阶段控制、两末场和完整网格均在唯一工件：ID 15883823639，13817865 字节，ZIP SHA-256 f2747a3ece6ed4da6da48910b11da5a7e4babc9035e7503d12c6e7416b32f2de。summary.json 17407 字节，SHA-256 2d30c17a8a13b4bcd5a003349d1ed34e48565ff8c2e9bca6c6e939a93464ae14。可重算数组不进 git 或 Release。

| 已完成文件 | 字节 | SHA-256 |
|---|---:|---|
| new-stadium-reference-fit-and-complete-seed.npz | 1979521 | 686660351023de867fd65ce1e9d0dc1d21ad014dc6e7443dd2dda3fedc56261d |
| new-stadium-initial-controls.npz | 3823 | e0b464e2011c8ecae80d897c9f2e13a59305da55cc8dceb95095e84c847a45ba |
| new-stadium-starting-complete-world.npz | 776741 | 3cf21b93f5ac44d38c69d5b8e18def1b8b3cb0f2e1006bac54caa346c22ba268 |
| new-stadium-stage-0-selected.npz | 26993 | d23167c02ef09e38b5634767101ea1c9a0c882737ffc1b75458cd991e6771157 |
| new-stadium-stage-0-complete-world.npz | 834372 | 35f381ed7d0c150ce5424e2eef3768b0aa40c5c4ba91885b615ed68675ae1516 |
| new-stadium-stage-1-selected.npz | 26965 | 5cd37dcbdde14e9c12d9c9dd2f7f715ec416d1dfc4a9bf548d5ee1f9545b7c8e |
| new-stadium-stage-1-complete-world.npz | 834484 | c0f4d55ce790aace49880bf8cf51d168915b34821a520ef1b093ca223d8dba58 |
| new-stadium-stage-2-selected.npz | 26969 | a229677b3c8bc6013f58a5f0e28c2b2ec4c0cd8283693f6b06407405ffafea4a |
| new-stadium-stage-2-complete-world.npz | 834379 | 78c97f69d889a651ad298cfd2a4986bb8aa1638bba07c2f972c74b24ea735a6c |
| new-stadium-stage-3-selected.npz | 26989 | bbde812932747addc31db462088ca8f8ac670ef1b355edcbf61bbf6c98c2b5d4 |
| new-stadium-stage-3-complete-world.npz | 834421 | af538d4ae2dda544bb8176c4c0b1c19b155e43518be5e2438e021df10f9caf9e |
| new-stadium-stage-4-selected.npz | 26987 | bf2d2aa30e5ba546594dcc2b9bc8dae5a028e54b384759432207dfdad3512a2f |
| new-stadium-stage-4-complete-world.npz | 834447 | b126e14df2c795c6df2152559ed16fb0832104ea901b987065b1c096e294fa19 |
| new-stadium-stage-5-selected.npz | 26989 | 505f2cca9e45fe88b1debae09ea929c92f9fac85f962605e380e54bc690f0566 |
| new-stadium-stage-5-complete-world.npz | 834409 | 3ca29d7ad080e10dce3ee3db5afba22cba7d60adefb9b094ef57e39155ec2bdf |
| new-stadium-held-world-0.npz | 1895067 | 1633faa05aa60a541f6353f2fde9a40d47dae91d1e3c2f25b681304b80826118 |
| new-stadium-held-world-1.npz | 3314645 | 938e115734098cf6404180b1b8062c46491907a9541e7edfe0a3b63aa51281fc |
| new-stadium-final-controls-and-one-metric.npz | 26989 | 505f2cca9e45fe88b1debae09ea929c92f9fac85f962605e380e54bc690f0566 |
| new-stadium-complete-selected-candidate.obj | 974290 | 63aae275933cf01aecc46db2428d8f07b7d12ec3b7853110a230aecdf99af72e |

不继续对这 24 个材料径向样条简单调权重。下一次组合首先从已存准确厚母体字段构造正的角、径材料密度，以单调逆图改善材料坐标；它仍是同一个固定 U，故只用来改善后续空间求解的坐标，绝不把重标当成越过其内距障碍。随后用实际空间中的平滑变形场改变整桥，保留硬盘开邻域；这使薄转角中的大切向坐标二导随物理变形一起传递，避免把材料样条的低代价误当成低实体曲率。需要同时记录真实度量、全部曲率热点、两号球缺陷和直径，任何一项都不从母体证明移植给已改变的候选。
