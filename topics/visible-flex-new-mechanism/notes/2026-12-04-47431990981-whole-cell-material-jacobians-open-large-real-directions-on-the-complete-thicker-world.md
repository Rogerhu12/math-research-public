# 47431990981：完整厚折回球面的逐材料区间坐标门与新实际曲率方向

**状态：启发式／数值证据；未达到完成标准。** 会话 Astra-new-mechanism-4fe8b2c7-20261202，2026-12-04 UTC。

本次恢复 run 47429947207 已保存的完整空间曲面、两个正向材料标、一个候选旋转度量和三份全场，既没有重新生成旧全场，也没有重做旧方向。前次独立布局的最大相对 Gram 误差为 21.4154、22.7610；旧全局扰动范数门 0.9 在实际材料 Jacobian 仍约 0.79 时阻止了后续步骤。本次更换这个充分门，并加入新的真实空间形变。以下都是同一最终候选的实际读数，不是固定度量的加密收敛证明。

## 1. 可复现入口

- workflow `.github/workflows/visible-r938-retained-world-cellwise-material-jacobians-20261204.yml`，提交 `43eb05c2630e208468b8d012fb342508765acf9f`，blob `14b68f66d61a25f020a00798555a3b0753473d6a`。
- 参数 `computations/retained-complete-world-with-cellwise-material-jacobians-20261204.json`，触发提交 `8473cb9d0534563de02b202a3332a79a6aaef62d`，blob `cf20aa942065e898326a246d40faa11de4add026`；文件 SHA-256 `bd12043d7ca7fb281909a19ba6f5083bebd5e711fd00f6fc6c70cb2f426f43b3`。
- [官方 run 47431990981](https://github.com/Rogerhu12/math-research-public/actions/runs/47431990981)，job 145387369284，attempt 1，官方结论 success；这仅表示程序成功完成。
- Artifact 15894375754，56476455 bytes，ZIP sha256:a21b8c5ed2b24453798fed641dde7e6ba240805628cdc5528b610ff2a41c753d；全部可重算 NPZ/OBJ 只在 Actions artifact 内，不入 git 或 Release。
- 实际科学运算 376905360762 ns；包含导入的外层计时 377444621676 ns。summary.json 51940 bytes，SHA-256 `75017d8e4a11b87f6532c756a5e340031693dccd81bf58b5727a99bf261cab33`。

固定的完整来源表如下；主入口校验全部 Git blob、Python 编译和下表 SHA-256。

| 文件（均相对于本课题） | Git blob | bytes | SHA-256 |
|---|---|---:|---|
| `scripts/r938_continue_the_complete_world_with_cellwise_material_jacobians_and_real_curvature_centres.py` | `f6e306bb334ad2498dc81e9ad9cfbde659ef7751` | 16614 | `bcd9cbc8c7f6221d009def89645cd2b87898a206d9a4d2211d01b6933beaf7c7` |
| `scripts/r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks.py` | `fa4248da32322000385f180ac2f771de5f4a1fb9` | 9097 | `5054a8e478cb43e0495d568bfef91f952538f02fe54acc1580e7ff3be398f3a8` |
| `scripts/r938_exact_two_jet_material_charts_on_star_shaped_skew_polar_parallel_bodies.py` | `602a0501216cab89f5ab13e2756c2123276515cf` | 9431 | `48eace35b02b2b7578a3190eecda3dfd6b2d86bc346b40bc38268d0a15035c4b` |
| `scripts/r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric.py` | `179b37bf67fc85a17ca71e93ff2bf11f321292ed` | 15886 | `68842d85034c3d7cb7832f4ac173032b5900df762247847065040aad00cda5b6` |
| `scripts/r938_solve_the_new_complete_tilted_round_carrier_and_its_actual_fixed_metric_reads.py` | `675546c1fb43404c93ddbdb6ade854ca2e4df6a4` | 9861 | `686dc213144a88ae64d05918d1f7719e1f82ecf2743c355a01a27ea75cda503d` |
| `scripts/r938_positive_tensor_material_clocks_with_exact_open_collars_and_actual_inverse_two_jets.py` | `92353cb4d0942ec8f868271d97b0bba27676ac91` | 10442 | `89ff1db58c5e33a3441638fecaf6c3b17cf7619a660d88c09a25af9eb5f2b7b9` |
| `scripts/r938_pull_smooth_ambient_bridge_directions_back_to_the_complete_material_two_jets.py` | `dc9f54e89780f82525e37c613ad31435a75d05e3` | 4208 | `e55ec03199b9ea476fe19599b2510fabe046a6a39a0ea01a3db9f45ed8eabcdd` |
| `scripts/r938_change_the_complete_folded_stadium_bridge_and_one_rotational_metric.py` | `703f7f99d56e4e8eb0563e336c05db756b5628b8` | 17890 | `df70e0a0a34e46ae687bc5c064d9de0ee96084178b26833d95eab939c1297e3c` |
| `scripts/r938_change_a_wider_complete_folded_sphere_in_real_space_after_positive_material_clocks.py` | `927e1e8f4d3f636d5157546152d33f363210a2ae` | 16763 | `266e51095f44560c3b4e81e9f2781ca643c6084782c723cea423d5a381ebea8b` |
| `scripts/r938_use_two_forward_material_labels_and_their_exact_inverse_two_jets_on_a_complete_world.py` | `104cea101eebf004e69ed2201d1feb0b25cd8e3f` | 5779 | `23b1cba2dcc62f7d51549ac2b4b29a7b545fba47686bab0d782359bc5cf4057e` |
| `scripts/r938_fit_true_world_shape_two_material_labels_and_one_metric_in_the_same_jacobian.py` | `6df8725e4b083b866f979cf5259a9f672d73d582` | 6544 | `eca32dc9637a9216c7ef68c5ff3ff49faf51b7bf35936b455bf3014302498fc9` |
| `scripts/r938_change_a_thicker_closed_sphere_with_two_globally_guarded_material_labels.py` | `85f1b508ccfc7b13e5931cc57f460ae6dc4515ff` | 12984 | `9767e01199624f94b9a38d5bfdf8fbc554075137490868b8ac83d5ae30a59728` |
| `scripts/r938_guard_the_complete_two_label_chart_on_every_radial_bernstein_and_angular_cell.py` | `3fe9f9f2223147d55b6d371e5e649e54b3b698e7` | 3008 | `ba819eea8df0ff377d64af795ab1538256191672e4bdc6d0e1b0a3b872b6e886` |

## 2. 新的连续物体和材料门

空间物体是新的环境映射与前次已经改变过的完整物体的复合。原来的三次正材料时钟、全部环境层和当前正向双材料标都保存在递归定义中；并非只保存若干点或互不相容的六导数组。新环境基包括 96 个覆盖中心的两种支撑半径，加上旧三份全场里 16 个真实曲率峰中心，共 208×3 个 XYZ 系数；另有 18×13×2 个材料标系数和 24×3 个度量系数。所有形变在两个真正硬平盘的开邻域为零。

设旧工作坐标为 $(q,u)$，新材料坐标为 $(Q,A)$。新的门在每个径向 Bernstein 子段和每个角区间同时界住 $Q_q,A_u,Q_u,A_q$，要求

$$Q_q>0.01,\qquad A_u>0.01,\qquad Q_qA_u-Q_uA_q>0.003.$$

38 个径向段 ×256 个角区间覆盖整个闭环带。径向 B 样条转为各段 Bernstein 多项式；角函数在区间中心的值加上全段一阶导数的绝对上界，得到每项上下界。每项还加 $2\cdot10^{-11}(1+\sum|c|)$ 的浮点余量。这是程序采用的解析区间公式及浮点保护；尚未把此次浮点包界写成有向舍入的严格数值证书。

全局单值性的数学依据是：固定 $u$，$Q_q>0$ 且两边界固定，故可全局解出 $q=q(Q,u)$；在固定 $Q$ 的角圈上，$dA/du=(Q_qA_u-Q_uA_q)/Q_q>0$，并且周期提升次数为一，故 $(Q,A)$ 是全环带的微分同胚。这个论证不要求整个扰动的 Lipschitz 范数小于一。

初始全局旧范数为 0.8997589174876649，新整区间行列式下界为 0.7607760590969662。实际完整联合 Jacobian 的非零探针方向误差为 7.604451059413711e-9，转置配对误差为 3.903127820947816e-18；包括真实 XYZ、两材料标、参考度量及实际 Gauss 曲率各列。

## 3. 二十个新方向

14 个方向得到非零接受幅度，6 个方向的全部试探被门或下降条件拒绝。每个线性 LSMR 调用用了 160 步并返回 stop=7，不能把它们称作已收敛的线性解。每个完整中间定义均已保存。

| 阶段 | 次数 | 接受幅度 | 工作网最大相对 Gram 误差 | 实际最大主曲率 | 整区间 Jacobian 下界 |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 0.5 | 12.3339303 | 2.61181221 | 0.291157072 |
| 0 | 1 | 1 | 4.91715147 | 4.37428572 | 0.0437335426 |
| 0 | 2 | 1 | 2.96611961 | 2.90736118 | 0.0468025121 |
| 0 | 3 | 1 | 2.38541912 | 2.81716742 | 0.0242420702 |
| 0 | 4 | 0.5 | 2.33565541 | 2.70477172 | 0.0509647111 |
| 1 | 0 | 1 | 2.31771836 | 2.44554912 | 0.0606429628 |
| 1 | 1 | 0.25 | 2.31636197 | 2.36679211 | 0.0473212441 |
| 1 | 2 | 0.125 | 2.31679787 | 2.34323228 | 0.0242571414 |
| 1 | 3 | 0.125 | 2.31686628 | 2.32640754 | 0.00553298894 |
| 1 | 4 | 0.015625 | 2.31700644 | 2.32423380 | 0.00370716173 |
| 2 | 0 | 0.00390625 | 2.31712074 | 2.32372111 | 0.00326520167 |
| 2 | 1 | 未接受 | 2.31712074 | 2.32372111 | 0.00326520167 |
| 2 | 2 | 未接受 | 2.31712074 | 2.32372111 | 0.00326520167 |
| 2 | 3 | 0.00390625 | 2.31706639 | 2.32341411 | 0.00307531252 |
| 2 | 4 | 未接受 | 2.31706639 | 2.32341411 | 0.00307531252 |
| 3 | 0 | 未接受 | 2.31706639 | 2.32341411 | 0.00307531252 |
| 3 | 1 | 未接受 | 2.31706639 | 2.32341411 | 0.00307531252 |
| 3 | 2 | 未接受 | 2.31706639 | 2.32341411 | 0.00307531252 |
| 3 | 3 | 0.015625 | 2.31703716 | 2.32324967 | 0.00302601024 |
| 3 | 4 | 0.00390625 | 2.31702429 | 2.32317399 | 0.00300244882 |

工作网从前次的 19.67053 降到 2.317024293242702，但最小归一度量特征值仍约 $1.5\cdot10^{-3}$，所以没有接近等距完成线。最终扰动的旧全局范数达到 7.162486，仍被新的正 Jacobian 门容许，表明前次范数门确实过强。后几步却又碰到整区间行列式下界 0.00300245；这不能据此推出实际材料图已退化，因为三份独立布局的实际最小 Jacobian 仍大于 0.148。

## 4. 一个最终度量的三组完整读数

前两组布局已在前次全场中保存，且其曲率点用于新基选择，故称为保留比较布局。第三组 137×211 主布局及不同的两端 collar 站是真正新采样布局。它们均读同一个最终候选度量；均包含两个硬盘和全部接体，未用低误差子区代替全体。

| 读数 | 布局 0 | 布局 1 | 新布局 2 |
|---|---:|---:|---:|
| 相对 Gram 最大误差 | 5.01848380 | 5.11702639 | 4.79420298 |
| RMS | 0.439539975 | 0.449957251 | 0.457529663 |
| 最小度量特征值 | 0.00131809735 | 0.00129714376 | 0.00135212656 |
| 实际最大主曲率 | 2.92097163 | 2.83180335 | 3.08086619 |
| 实际 Gauss 与参考 Gauss 最大差 | 4.32984248 | 4.36290403 | 4.36753214 |
| 实际最小材料 Jacobian | 0.148718701 | 0.156865765 | 0.148320302 |
| 实际直径下界 | 4.72550736 | 4.72692311 | 4.72698284 |
| 半径 .471 的第一向法球最大穿透 | 0.0117600102 | 0.0129893266 | 0.0127331487 |
| 半径 .471 的另一向法球最大穿透 | 0.00297746627 | 0.00351621198 | 0.00388017646 |
| 本次实际最大空间位移 | 0.354730215 | 0.354732059 | 0.354878294 |

三网均违反所需厚度：曲率超过 $1/.471$，双向法球存在正穿透；直径下界 4.72698 还超过配置上限 4.71。因此原始未变种子的严格 $D<4.704$、双侧管半径 .499 不能转用于这里的曲面。两个硬盘位置及一、二导变化在检查中为零，双材料标的一、二导改动也为零。这只保护了硬片，并未补齐中间区域。

## 5. 全部恢复对象

| 对象 | bytes | SHA-256 |
|---|---:|---|
| `new-forward-initial-definition.npz` | 645644 | `079b6a53b3ff8498baf912730907f46611c0dc2606ea1ebb140cec71e320d7ae` |
| `new-forward-full-jacobian-direction.npz` | 788037 | `2fc61bdc1a1f57b897f2f6a16411ba16ac384d3c9dbe6e8557466bc02ff7edb6` |
| `new-forward-stage-0-complete-world.npz` | 2912086 | `b4e7f4ae83f3ba9447dc0d39e92ada4da80748e47694ffebbe2e1fbb89b8bf65` |
| `new-forward-stage-1-complete-world.npz` | 2912084 | `1ab26cca607d350bed5a94ae24974b82181355e1269942ba9b48fe32a1bb4796` |
| `new-forward-stage-2-complete-world.npz` | 2911969 | `27a001a70c2f508556d7364a7d9a3d5308e5628ab8e0f16846a68970984fc358` |
| `new-forward-stage-3-complete-world.npz` | 2912015 | `cd962c7bbb43eb3408ec25c9878d412f507a02777f7b2ad65fcc5be3596e7a8e` |
| `new-forward-held-complete-world-0.npz` | 5548740 | `b08e4bd3e71a68261ae550fec316dd146077ccc4c126e389a0523748a07a2458` |
| `new-forward-held-complete-world-1.npz` | 9330621 | `0dd5d1559463819507dc9f8fe8074ec1fe22e6c7b63b915534f63febd9a9b64a` |
| `new-forward-held-complete-world-2.npz` | 14522475 | `56e3be5f0fe86ecba05dc351dd2f7475ff15f71497b0439e82927ccdcfc256d1` |
| `new-forward-final-complete-definition.npz` | 655148 | `59ff935df633f9f9847ad97707fdd6dcaa37caa3e8b7d1c61958a413e00f1020` |
| `new-forward-complete-selected-world.obj` | 1037835 | `6353ef2e258711efd785e976dd29053013722a1a27876d16299c1f57e7a00d23` |

后续可以直接恢复最终连续定义和四份全场；不需要重做任何上述来源或二十个方向。需分别解决：坐标区间界的过保守性；真实曲率、非局部法球和直径的失败；以及尚有数量级 5 的同一度量误差。单独放松坐标门或改变罚权都不是完成证明。保留原世界的全部数据，下一方向须用实际空间新变量或有定量依据的新材料构造，不能把此次候选搜索改称固定度量加密。
