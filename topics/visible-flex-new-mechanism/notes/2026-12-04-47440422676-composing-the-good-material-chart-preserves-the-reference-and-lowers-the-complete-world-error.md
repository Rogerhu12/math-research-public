# 47440422676：保留较好材料图并逐层复合，实际完整世界继续改善但仍不合格

**可信度：启发式／数值证据；没有得到完成对象。** 会话 Astra-new-mechanism-4fe8b2c7-20261202，2026-12-04。完整科学只在公开 Actions；本文件保存定义、结果及恢复哈希，不保存可重算数组。

## 1. 本次真正改变的输入

上一较好完整对象为 47431990981。保留它的全部实际世界二阶场、已经选定的同一个参考度量及全部材料二阶场。新材料映射是 $T\circ M_0$，$T$ 从恒等开始，不采用已失败的 47436147669 原始坐标重拟合。初始完整读数精确恢复原工作比较场：最大相对度量误差 5.018483804892665、最小相对特征值 0.0013180973475680016、主曲率 2.9209716273104784；初始六材料迹差为 0，原始科学求解和度量拟合都重复 0 次。

空间仍独立使用真 XYZ 变形，96 个一般中心的两种半径与 24 个实际曲率峰中心，共 216 个空间标量基、648 个真坐标参数；两材料坐标 468 个参数和一个参考度量的 72 个参数联立。实际作用的二阶拉回全部进入同一 Jacobian。每阶段使用 12 个 Rademacher 伴随积估计列尺度，只改变线性求解器预条件，不改变所求残差。

每个阶段结束后将已接受的新 $T$ 写入基图链，再令新的外层 $T$ 为恒等。三次重设都直接比较已经保存的完整材料二阶场，最大差全为 0；实际世界和参考度量不变。最后外层与四层基图全部写入同一个完整定义。

## 2. 新方向和实际几何检查

四阶段各 6 个新方向，总计 24 个方向、157 个实际试幅，其中 17 个方向接受（各阶段 6、4、4、3）。所有线性 LSMR 都以 stop 2 结束；不是此前一直触迭代上限的旧求解。实际试幅还检查工作网格真实主曲率上限，该上限逐阶段为 3.0378104924028975、2.7113881820088714、2.701113114436143、2.5552741161333787。这只是当前网格的实际几何限制，不是全域曲率证书。

同一新联立 Jacobian 在一个非零探针上与双边差分比较，相对误差 1.3145105824886665e-8，伴随配对误差 7.19910242530375e-17。它包含真 XYZ、两材料标、同一个 g 和实际 Gauss 曲率的联合变化。

工作网格的最大相对误差逐阶段为 2.7562414579461487 → 2.6973453208293776 → 2.0479883175137 → 2.0457550115375955；实际最大主曲率为 2.6071040211623764 → 2.5972241484962915 → 2.456994342435941 → 2.4572159758729053。最终空间最大位移约 .682（相对恢复的 474319 世界）。同一阶段末的完整定义重新读在三个已经保留的比较网格和一个首次出现的 121×193 偏移布局及极端领点上：

| 完整布局 | 最大相对 g 误差 | 最小相对特征值 | 最大实际主曲率 | 直径下界 | r=.471 的两向法球最大缺陷 |
|---|---:|---:|---:|---:|---:|
| 1: 8008 points | 2.1852254971324694 | 0.0035994934217536186 | 2.4839200300781688 | 4.802941660126847 | 0.018127394590585433 / 0.02367674894376448 |
| 2: 22924 points | 3.297390536850388 | 0.002559712975151436 | 2.957538626325701 | 4.812526208338772 | 0.019039287453962772 / 0.027651712348276236 |
| 3: 35062 points | 3.35381493308709 | 0.0026133710400087656 | 2.643250247025381 | 4.812401743062995 | 0.019380557847027746 / 0.027861286213163083 |
| 4: 29058 points (new layout) | 2.987752457623203 | 0.00259977728251665 | 2.6411220716916652 | 4.813026134911706 | 0.019556212042073473 / 0.028022204659256755 |

正的法球缺陷表示不满足该球条件。四张网格共用最后选定的同一个 g，没有在每张网格重新拟合。比较网格上的误差并未降到 $10^{-6}$，最小相对特征值约 .0026 表明仍有严重压缩；也没有保持 g 和物体参数的真正精化收敛结果。直径、曲率和法球仍未满足共同目标，不能拼接原母体的 reach 证明来宣布这些变形后的对象具有同样法管。

## 3. 材料正性与下一实际修改

最终新外层 $T$ 的全 cell 行列式保守下界 0.9979693323815426；基图四层乘积下界 0.0010585692227675276，完整复合下界 0.001056419620524958。径向与角向导数下界均接近 .998；四比较网格的实际完整 Jacobian 下界约 .184 至 .191。此处全 cell 浮点 Bernstein/Fourier 包络仍带原代码的显式浮点垫量，并没有冒称 Arb 有向舍入证书。

最后两阶段大量试幅在 admissible 检查中被拒，但外层图远离正性门。现有回执没有分开记录坐标系数上限、g 系数上下界与材料门各自的拒绝原因，因此不能把拒绝归因于实际几何障碍。下一步从本次保存的完整世界、图链和 g 直接恢复，先输出原系数界的实际余量；把真正接受的空间层也纳入完整基世界后从零的新 XYZ 层继续，并逐项记录拒绝原因。参考度量保持原初值，不重复已付方向。新方向要同时针对全比较布局的压缩峰、真实曲率和两向法球；全新的物理一步必须由实际几何量控制。

真硬盘上的世界六迹和材料六迹改变量均为 0。完整连续空间定义、所有正材料图层、参考系数和单个完整网格都已保留。因此这是一张明确的完整闭候选及其可复用场，并非局部片；但其数值缺陷仍大，尚没有满足 README 的全时间等距弯曲。

## 4. 复现与唯一输出锚点

- run [47440422676](https://github.com/Rogerhu12/math-research-public/actions/runs/47440422676)，job 145416409032，attempt 1，trigger 1225cc578fda26c5d6c98ddc7f8e3e4a4ea26b03，官方 conclusion success。
- workflow .github/workflows/visible-r938-retained-world-composed-good-material-charts-20261204.yml，主提交 f974b64a260a9fde79001be7d4df34e64c337cf8，blob f782f2ab8234319569a0997cf6d0a17e2b8663c3。
- 参数 computations/retained-world-with-new-positive-maps-after-its-better-material-chart-20261204.json，blob 76642be8fdbf74c60a1953e7a5174656704d14c4，SHA-256 eda200a12bd0febbbf7b622e302151b81215a5170ecf0c1a07f0c9c35a22ab83。
- 恢复 47431990981 的工件 15894375754，archive SHA-256 a21b8c5ed2b24453798fed641dde7e6ba240805628cdc5528b610ff2a41c753d；各来源成员的 bytes/SHA 均在参数中逐一核验。没有运行旧优化。
- 本次 artifact 15897082793，91252727 bytes，archive SHA-256 25104d73afc38cf8b020bf419fc87e936e3be3fd6592238cd9b8ca9a65dd640c；summary.json 92586 bytes，SHA-256 f1a4e6fb2f2c52a9717a59610c2e5b7fa39ad20b76bbe0010e166ad1d4da87fa。
- 科学内部耗时 885283336665 ns；含导入的外层耗时 885818350110 ns，二者为包含关系，不相加。固定 Python 3.12.14、NumPy 2.3.5、SciPy 1.16.3；上传工件后官方任务完成。

| 连续源文件（相对本课题） | git blob | bytes | SHA-256 |
|---|---|---:|---|
| scripts/r938_continue_the_better_complete_world_by_composing_positive_material_maps.py | 31364a739df795a71893c12267c518387deb040e | 20101 | 39595857c2dbc7a6f712d133e9f318271b928f070cf5cff25f53b5705d83a704 |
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

| 工件中的完整成员 | bytes | SHA-256 |
|---|---:|---|
| composed-initial-definition.npz | 973136 | 8785e0bc8a08ba8eecab01d9d60eaa2be702d6d47e3511f13613bf91a36dd69b |
| composed-after-material-rebase-0.npz | 987595 | 5b71773356d6c3b02f3b6b5d17f55ffe694318a03bc71e8563a9ee049a67cc9f |
| composed-after-material-rebase-1.npz | 992190 | 6cf5f96145975d158ec9730b39dc6023310410989e689ef492af32bac7369fab |
| composed-after-material-rebase-2.npz | 996744 | 526c325d9c460c1a81bc574b91f6a9136ab998f72bde9b00ec09a5721fa7c379 |
| composed-stage-0-complete-world.npz | 5548177 | 03198bdc7a21d07726b291609fc618bf7ee749e931a9c889653f34b022f80be7 |
| composed-stage-1-complete-world.npz | 5548331 | 969a8ae737b6dcd4bc1c54d16903ced32c90999f4d28fb242da5b6089413a40f |
| composed-stage-2-complete-world.npz | 5548526 | fab8f5ebe04eb4aaa2912fde0d59807eef5daf563090e67a1d40f70d0da5a3b7 |
| composed-stage-3-complete-world.npz | 5548629 | 0ec979b34c8eef7143cd5a22c99533b54d0f86fa58da7d9fc9f8b0e422e65918 |
| composed-retained-complete-world-0.npz | 2912096 | 8e078d0f69af723c7aac9759fdfb7cf5b2227910a087451394e2927411f08035 |
| composed-retained-complete-world-2.npz | 9330489 | e87f8ddd7bc6032958de16bec7188fe19fc9eba02fcdc613848f565f046a98c6 |
| composed-retained-complete-world-3.npz | 14522938 | 747c872b9c0d6f6dc65e3cebe51dc033b8f504e3cc0835624c699482fa821332 |
| composed-fresh-complete-world-0.npz | 11938803 | a75ebf90904952d167d8c55d868181fc8007d6c69938bd1f414ed75974da733c |
| composed-final-complete-definition.npz | 1004054 | 27ac6913c389de2079c398b93580899fe6635f809b0adbda8e996e227068cf48 |
| composed-complete-selected-world.obj | 1038066 | 35cf4fb8e4424ba404c76454879811dfa06da29abdd99f9d916c245e0e9b5a75 |
| composed-full-jacobian-direction.npz | 1440406 | 2209561c0a3e5cd9b42c700bdc8878883c819083d0896720c0e5721ba59a37c3 |

各新方向的完整定义及其试幅记录另在同一工件和 summary 中；未将其大数组写入仓库或 Release。下一轮必须恢复这些确切结果，不能重做已登记 24 个方向或重新拟合原初值。
