# 47444833502：真空间层与材料层三次重基均精确保留，但整体数值候选退步

状态：**已完成这次新试算，未达到课题标准；保留失败实体，不把下降的混合目标函数称为共同度量进步。** 会话 Astra-new-mechanism-4fe8b2c7-20261202。公开 Actions run **47444833502**，job **145431516631**，唯一触发 **96bce3bca14d5ae76de93a7d7f56fef89ca2eac6**。旧方向和旧空间源均零次重做。

## 1. 原输入与真正新增的变量

从 run47440422676 的完整定义、五张完整六迹场、三层正时钟、五层已认证正材料映射及完整 OBJ 精确恢复。原始参考 g、完整世界及材料六迹在零新变量处不变。不是把源几何的严格法管证明移给修改后的实体。

新空间核取 96 个自由空间中心的两种半径加 32 个已付曲率峰中心，共 224 个空间基函数、672 个 XYZ 系数；材料双标仍用 468 系数，参考用 72 系数。真平盘硬区仍全零；物理掩膜的全释放距离由 .25 改为 .14。该改动确实释放更多自由区域，也使独立网格在近帽区域读到更高曲率。

原保存空间系数最大 .499989049790816，距原 .5 人工限仅 .000010950209184013016；这次限放到 4，并按实际空间位移与当前切平面上方向导数缩放每个新方向，限分别为 .10 与 .35。两者是方向尺度控制，不是整域曲率或嵌入证明。所有试探仍单独检查真实曲率。

每个阶段后，把已取的整个空间映射和材料外层一起纳入递归完整定义，再以零新 XYZ 和恒等新外层继续。三次重基的世界六迹最大差均为 **0**，材料六迹最大差均为 **0**，g 系数原样。这确认了重基的实现恒等式，不确认后续方向有益。

## 2. 实际返回

新联合非零方向差分相对误差 **5.4904043069872746e-9**，伴随误差 **1.1275702593849246e-17**。包含真实 XYZ、双材料标、参考系数和真实 Gauss 曲率；只作为导数实现检查。

32 个新线性方向，26 个取步，共 128 个幅值。102 个因工作网真实曲率门被拒；其余 26 个均取。没有一个由空间系数限、g 系数限或材料整体格门拒绝。因此本轮不能再归因为旧 .5 参数墙。

| 阶段 | 新方向／取步／幅值 | 工作网相对 g 最大误差 | 最小谱值 | 工作网最大主曲率 | 直径下界 | 两侧球最大缺陷（r=.48） |
|---|---:|---:|---:|---:|---:|---|
| 0 | 8/8/15 | 4.786763041007334 | 0.0059997278882028176 | 2.8645005525254614 | 4.905574678807691 | 0.06135115601877594 / 0.08119119181278678 |
| 1 | 8/5/47 | 4.357018319559456 | 0.006377780415382331 | 2.921779902133517 | 4.878317696718354 | 0.04618250443619687 / 0.06475149242064782 |
| 2 | 8/5/53 | 4.367246468894734 | 0.006494957835735789 | 2.9801816126043104 | 4.842832961865107 | 0.04097167460259543 / 0.049795284654190475 |
| 3 | 8/8/13 | 4.290621436509008 | 0.006095386659264038 | 2.9413001018954534 | 4.854132382559543 | 0.04215154024396228 / 0.1438174844344008 |

初始工作网 g 最大误差 3.297390536850388、最小谱值 .002559712975151436、最大主曲率 2.957538626325701。虽然最压方向的谱值变大，末全谱最大误差增加到 4.290621436509008；不能以局部解压或混合目标下降抵消这个失败。

最后同一保存 g 的五张独立完整布局：

| 场 | 相对 g 最大误差 | 最小谱值 | 最大主曲率 | 直径下界 | 两侧球最大缺陷 |
|---|---:|---:|---:|---:|---|
| spatial-retained-complete-world-0.npz | 4.564349453850564 | 0.0062709237884845176 | 5.211408582265853 | 4.85339722091285 | 0.042712893526705153 / 0.14316322411928395 |
| spatial-retained-complete-world-1.npz | 5.140845287056873 | 0.010122497892861715 | 5.892947048597682 | 4.847166156020845 | 0.03879614269920684 / 0.139025700178532 |
| spatial-retained-complete-world-3.npz | 5.420209955387358 | 0.006549482779916147 | 4.785888646700066 | 4.854540483427806 | 0.04352677112495951 / 0.144779040021341 |
| spatial-retained-complete-world-4.npz | 5.873222703105188 | 0.006080694928816141 | 5.851667614883738 | 4.854152756072401 | 0.04378045809219788 / 0.14403879931965036 |
| spatial-fresh-complete-world-0.npz | 5.730976687443084 | 0.006280298921074504 | 5.293221926994997 | 4.853416981690108 | 0.04315815713504245 / 0.14561741511201765 |

最坏曲率出现在工作径坐标约 .980–.982、角约 3.55–3.60；工作网的曲率滤器漏掉了这片近帽峰。最大真实空间移动约 .418。硬世界及硬材料六迹误差均 **0**。所有最后直径下界均已超过 4.71 构造预算，有限球读数也失败。没有完整时间族、整域 reach 或 1ppm 声明。

## 3. 下一输入必须处理的具体缺口

本轮降低的混合目标没有控制最大相对谱误差，也没有覆盖独立网的近帽曲率峰。停止原权重、原采样、原空间掩膜的同基延长。完整退步实体和较平的父实体都保留；重新选择从哪一个实体出发必须写明，不能称回滚为新方向。

与本轮独立完成的严格参考面积结果见 [所选完整参考的面积排除](../results/R938-the-selected-complete-reference-requires-a-larger-diameter-than-the-current-thick-budget.md)。它排除了 run474404 的冻结旧 g 与 D≤4.71、reach≥D/10、1ppm 的组合；本轮在构造中允许 G 变化，因此不能把该旧 g 排除自动套给本轮的新 G。新的参考选择要联立实际完整面积，且所有独立布局必须用同一 g；整域证明仍另欠。

## 4. 可恢复对象及时间

完整工件 **15901548211**，161267637 字节，SHA-256 **f1a8c6f2c7b2df7929fa33700d4aac07fb389f492b0715c09b85707e570d1e5f**。所有数组仅在公开 Actions 工件中。科学时间 **1716046053219 ns**；含 import 外层墙时 **1716449611731 ns**。summary.json **143799** 字节，SHA-256 **3e3706b41a158b2e685d3b2c2d664e337b7c04ad241985b58698c484635cac83**。

| 对象 | 字节 | SHA-256 |
|---|---:|---|
| spatial-initial-definition.npz | 1341144 | 0e0879a4662c6a1151f00fe53b937187581605524162b1dd7a4962ceabb52c9b |
| spatial-before-rebase-0.npz | 1358565 | 6c001882f4f2b5ce1e24ffee38257b6500ab2e54f94b9456c41020d5775898f5 |
| spatial-after-rebase-0.npz | 1700692 | 051597bffa31c727baf75447e7a5cb366193d8fc1e0da15fa47eb1cb5888e752 |
| spatial-before-rebase-1.npz | 1718123 | efa7f9531e8a99217ffccf5a97bcea294b726b73dd41b08b1f63b622c16aa34f |
| spatial-after-rebase-1.npz | 2065313 | 93cc45fe41b472d504f474d8ba455603bbdd68e5354990ca7ad4860299209acd |
| spatial-before-rebase-2.npz | 2082728 | 93b48e04d253566bbd6b8bd94434df7b1b04e7324a8c2e8bd89e7ca9933798f3 |
| spatial-after-rebase-2.npz | 2435001 | 498167a1badd6a53cf11cbb1a821fe2dd234adee8cb82f9c1d18f55750c7d21d |
| spatial-stage-0-complete-world.npz | 9333857 | 596933d032433cf3a885b355a0c2bcf9c9b32683d20d7aca2bad174c0fd73820 |
| spatial-stage-1-complete-world.npz | 9334842 | b3eb704efbd7c600d6d2b711466977f2030f87d42a7f310c56a543636b0f8a73 |
| spatial-stage-2-complete-world.npz | 9334468 | a0079dcb3b2cf80bea1988ed84dc968f219d7552472bf9edc7e77f24ba1ac385 |
| spatial-stage-3-complete-world.npz | 9336550 | a97175e814f688758a1758cbe5f5713a33857a5da5f7e1af1cbd6f0dc87aa3af |
| spatial-retained-complete-world-0.npz | 5551801 | c144a99f94fbe1b7e6fa8588f0a195951306b6fdad5c524a905a47b843997b38 |
| spatial-retained-complete-world-1.npz | 2914283 | 18e83e535ea53044766e01f0c3f95b4693b06de7258e61ca458cba76dc84fdf1 |
| spatial-retained-complete-world-3.npz | 14530360 | 0c9767f9a1b5430e0a0817bbffdf15e39e2c7df1e85987ebd4acb1d44f6a685b |
| spatial-retained-complete-world-4.npz | 11946442 | 67e2e24b9d29bba59d92ce20378d3c2f529771c45ea5788d8747fa551bd7f92d |
| spatial-fresh-complete-world-0.npz | 13227360 | d0546164fa3f64b65487fc340cd29386dc5f13f505e7df91f61ea985b9742f02 |
| spatial-final-complete-definition.npz | 2452439 | 3cb33f25cc92b180c70aa4f1d4175aa733a112c3008074e2b730193d2d4197fa |
| spatial-complete-selected-world.obj | 1039024 | f2737611b38c2e11c442e02083f3fec2e6970708a0bfa59939b7e46278313781 |

入口 scripts/r938_rebase_true_spatial_layers_and_material_charts_with_measured_physical_step_limits.py；配置 computations/retained-complete-world-with-spatial-and-material-rebases-20261204.json，SHA-256 **b6a6704042a5ff87854f25d0578acf19d91514353ac6622a931b8e87632f8332**。工作流 .github/workflows/visible-r938-retained-world-spatial-and-material-rebases-20261204.yml，发布提交 **b186196f65f9dac13ea6432a6b3272c422cd4946**、blob **dc52d9f6480214c3f8eaceda349a6822e9f9c683**。

本次实际加载源（入口与依赖，实际 git blob／字节／SHA-256）：

| 源 | git blob | 字节 | SHA-256 |
|---|---|---:|---|
| scripts/r938_rebase_true_spatial_layers_and_material_charts_with_measured_physical_step_limits.py | e1eadc18d30dc4e804c8f252c3b2c203d2f964e9 | 24906 | 26f1b2d7143dbfade007d42721753eb08da7b2faa9c8ba7dc2ca54180a671ff9 |
| scripts/r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks.py | fa4248da32322000385f180ac2f771de5f4a1fb9 | 9097 | 5054a8e478cb43e0495d568bfef91f952538f02fe54acc1580e7ff3be398f3a8 |
| scripts/r938_exact_two_jet_material_charts_on_star_shaped_skew_polar_parallel_bodies.py | 602a0501216cab89f5ab13e2756c2123276515cf | 9431 | 48eace35b02b2b7578a3190eecda3dfd6b2d86bc346b40bc38268d0a15035c4b |
| scripts/r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric.py | 179b37bf67fc85a17ca71e93ff2bf11f321292ed | 15886 | 68842d85034c3d7cb7832f4ac173032b5900df762247847065040aad00cda5b6 |
| scripts/r938_solve_the_new_complete_tilted_round_carrier_and_its_actual_fixed_metric_reads.py | 675546c1fb43404c93ddbdb6ade854ca2e4df6a4 | 9861 | 686dc213144a88ae64d05918d1f7719e1f82ecf2743c355a01a27ea75cda503d |
| scripts/r938_positive_tensor_material_clocks_with_exact_open_collars_and_actual_inverse_two_jets.py | 92353cb4d0942ec8f868271d97b0bba27676ac91 | 10442 | 89ff1db58c5e33a3441638fecaf6c3b17cf7619a660d88c09a25af9eb5f2b7b9 |
| scripts/r938_pull_smooth_ambient_bridge_directions_back_to_the_complete_material_two_jets.py | dc9f54e89780f82525e37c613ad31435a75d05e3 | 4208 | e55ec03199b9ea476fe19599b2510fabe046a6a39a0ea01a3db9f45ed8eabcdd |
| scripts/r938_change_the_complete_folded_stadium_bridge_and_one_rotational_metric.py | 703f7f99d56e4e8eb0563e336c05db756b5628b8 | 17890 | df70e0a0a34e46ae687bc5c064d9de0ee96084178b26833d95eab939c1297e3c |
| scripts/r938_change_a_wider_complete_folded_sphere_in_real_space_after_positive_material_clocks.py | 927e1e8f4d3f636d5157546152d33f363210a2ae | 16763 | 266e51095f44560c3b4e81e9f2781ca643c6084782c723cea423d5a381ebea8b |
| scripts/r938_use_two_forward_material_labels_and_their_exact_inverse_two_jets_on_a_complete_world.py | 104cea101eebf004e69ed2201d1feb0b25cd8e3f | 5779 | 23b1cba2dcc62f7d51549ac2b4b29a7b545fba47686bab0d782359bc5cf4057e |
| scripts/r938_fit_true_world_shape_two_material_labels_and_one_metric_in_the_same_jacobian.py | 6df8725e4b083b866f979cf5259a9f672d73d582 | 6544 | eca32dc9637a9216c7ef68c5ff3ff49faf51b7bf35936b455bf3014302498fc9 |
| scripts/r938_change_a_thicker_closed_sphere_with_two_globally_guarded_material_labels.py | 85f1b508ccfc7b13e5931cc57f460ae6dc4515ff | 12984 | 9767e01199624f94b9a38d5bfdf8fbc554075137490868b8ac83d5ae30a59728 |
| scripts/r938_guard_the_complete_two_label_chart_on_every_radial_bernstein_and_angular_cell.py | 3fe9f9f2223147d55b6d371e5e649e54b3b698e7 | 3008 | ba819eea8df0ff377d64af795ab1538256191672e4bdc6d0e1b0a3b872b6e886 |
| scripts/r938_put_new_material_labels_after_the_exact_inverse_of_the_three_retained_positive_clocks.py | b56dd3a1bb1ac33c8c5ff3ac568026ccc57339fe | 7285 | b08f4f4d325ba3b55f67a2bf31327fa808d9b96535dd88c0da6e38838e10be58 |
| scripts/r938_compose_certified_positive_maps_after_the_retained_better_material_chart.py | d6d672e84a82a85d6089332c733c28a046299c06 | 5750 | 0469910edd963b10c420311b74dff8fc9dc095dcee87ab85198a78e20f0cc0c0 |

旧完整输入及对比见 [474404 唯一记录](2026-12-04-47440422676-composing-the-good-material-chart-preserves-the-reference-and-lowers-the-complete-world-error.md)。不重新运行已登记的 32 方向。
