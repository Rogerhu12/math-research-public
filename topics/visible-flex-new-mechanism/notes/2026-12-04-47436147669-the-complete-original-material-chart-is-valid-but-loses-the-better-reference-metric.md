# 47436147669：保留完整实物而重建原始材料底图，未得到更好的共同度量

**状态：启发式／数值证据；失败候选已完整保存。** Astra-new-mechanism-4fe8b2c7-20261202，2026-12-04 UTC。

本次从 47431990981 的实际完整曲面及四份已保存全场开始；没有重算旧空间场或旧优化方向。把新的双材料标放在三次已证正时钟的准确逆复合 $S$ 之后，即用 $T\circ S$ 作为新材料图。此前的好参考度量与材料图没有被当作这个新图的解；本次确实重新选择了一个候选 $g$。结果显示这次重建损失了此前误差约 5 的已有进展，不能只因去掉旧坐标挤压就认为更接近等距。

## 1. 官方运行与完整来源

- [Run 47436147669](https://github.com/Rogerhu12/math-research-public/actions/runs/47436147669)，job 145401681111，attempt 1，触发 `1024367b3415c6697745aab80d916a1324ed2d7b`。
- 配置 `computations/retained-world-with-material-labels-in-the-original-smooth-coordinates-20261204.json`，blob `c17e992bfadc80320ff114b0a059c31e5f728b82`，SHA-256 `7f1d4afcd4bb43779483d43cf070eb9fa46067fbf0e95e2df548c594ed0c6c59`。
- workflow `.github/workflows/visible-r938-retained-world-original-smooth-material-coordinates-20261204.yml`，提交 `9df91cfc19fdf7f7da96e515308dd740e389e3be`，blob `5838c2932b7edbcd3b524ea361062e521a52fd4c`。
- Artifact 15894109147，77026232 bytes，sha256:c7158a72bc70956eef140a03afa175ab38651e5ec0378febd9384277302d0cc9；所有可重算六导数组、定义与 OBJ 只保存在 Actions artifact。
- 科学 830554703131 ns，含导入外层 830931871282 ns；summary.json 73189 bytes，SHA-256 `64a4012ba224edd01c0e34424749605c2e79ce3ac897bff5ba265b21b723bdce`。程序完成，不等于数学目标完成。

| 来源（本课题相对路径） | Git blob | bytes | SHA-256 |
|---|---|---:|---|
| `scripts/r938_resume_the_complete_physical_world_in_its_original_smooth_material_coordinates.py` | `f75b578554eed3b61e0136b05da2dd27226d16d6` | 18955 | `db9c1e6145a389065db5a5e724588613a2a099b0e534090b05248e8836d24b6b` |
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
| `scripts/r938_put_new_material_labels_after_the_exact_inverse_of_the_three_retained_positive_clocks.py` | `b56dd3a1bb1ac33c8c5ff3ac568026ccc57339fe` | 7285 | `b08f4f4d325ba3b55f67a2bf31327fa808d9b96535dd88c0da6e38838e10be58` |

## 2. 真正采用的材料图与检查

旧三个正时钟的逆按其在连续世界函数中的反向次序精确复合。新 $T$ 是全环带的两分量 B5×Fourier 图，在每个径向 Bernstein 子段和角区间保持正径导、正角导和正行列式。该数值门对外层 $T$ 的值与整 $T\circ S$ 的下界分别记录，没有把外层下界冒作整个复合的下界。

本次每个 $T$ 使用 76 个径向段和 512 个角格，原有 468 个新材料系数。参考 $g$ 用新非均匀 24 个内节点，进行一次真实原始材料导下的加权拟合。空间仍另有全 XYZ 方向，新 24 个真实曲率中心，外环境屏蔽全宽由 .25 改为 .14。这些是候选构造，不是固定 $g$ 的精化。

完整非零材料图的两阶有限差分，步长 $2\cdot10^{-6}$ 时各导相对差为
`[1.9228440212822714e-7,9.926526581864098e-8,1.84085687065562e-7,4.1923888048790903e-7,2.2496111333406435e-7]`。
联合 XYZ／双标／度量／真实 Gauss Jacobian 的方向误差 5.53850870924383e-10，伴随误差 1.1102230246251565e-15。这些验证链式和变量线性化；没有证明一个低误差度量存在。

新图的一次初始拟合没有系数截断。真实点态径速范围 .3774–84.4775，角速 .4659–9.7798；新参考径速最小 .70147。初始相对 Gram 最大误差高达 904.0929974688137，RMS 72.42654366951685，最小特征值 .01103。由此可见，恢复原始光滑坐标并不自动提供好的旋转度量。本次不能与旧图下的误差约 5 作同输入收敛序列。

## 3. 十八个新方向

12 个方向接受非零幅度，6 个方向未接受；没有重复此前的方向。首次大步使真实曲率升到 27.655，之后虽下降，最终仍不满足厚度。此前那张更好的完整世界和度量保留在 47431990981 中，本次失败候选不会覆盖其定义。

| 阶段 | 次数 | 接受幅度 | 工作网 Gram 最大误差 | 真实最大主曲率 | 外层整格行列式下界 |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 1 | 337.380154 | 27.6551216 | 0.529290628 |
| 0 | 1 | 1 | 127.110865 | 6.63223113 | 0.199057498 |
| 0 | 2 | 0.5 | 77.2146250 | 5.08824006 | 0.164783221 |
| 0 | 3 | 0.125 | 68.0780281 | 4.82389819 | 0.152939040 |
| 0 | 4 | 0.0625 | 63.9557628 | 4.70071104 | 0.148239388 |
| 0 | 5 | 0.03125 | 62.0008427 | 4.64243904 | 0.146032063 |
| 1 | 0 | 0.015625 | 61.0476092 | 4.61509184 | 0.144971446 |
| 1 | 1 | 0.0078125 | 60.5772737 | 4.60156668 | 0.144453280 |
| 1 | 2 | 未接受 | 60.5772737 | 4.60156668 | 0.144453280 |
| 1 | 3 | 未接受 | 60.5772737 | 4.60156668 | 0.144453280 |
| 1 | 4 | 0.0078125 | 60.1124886 | 4.58844934 | 0.144108226 |
| 1 | 5 | 未接受 | 60.1124886 | 4.58844934 | 0.144108226 |
| 2 | 0 | 未接受 | 60.1124886 | 4.58844934 | 0.144108226 |
| 2 | 1 | 未接受 | 60.1124886 | 4.58844934 | 0.144108226 |
| 2 | 2 | 0.00390625 | 59.8824341 | 4.58207998 | 0.143955443 |
| 2 | 3 | 未接受 | 59.8824341 | 4.58207998 | 0.143955443 |
| 2 | 4 | 1 | 25.1530254 | 3.03837475 | 0.127296699 |
| 2 | 5 | 0.0625 | 24.0339442 | 2.99637122 | 0.125647621 |

最终外层行列式下界 .1256476 并未靠近零，但角导下界 .0204236 又接近本次 .02 的充分门；它不能被误写成整材料图折叠。整个复合图的保守行列式下界为 $8.6410\cdot10^{-7}$，实际新布局的材料 Jacobian 最小约 .106。

## 4. 同一最终候选度量的完整比较

前三列是恢复的旧空间布局在新实际世界与新材料图下的读数，第四列是首次生成的 114×181 主布局及新两端 collar 站。它们都使用本次同一个最终 $g$。

| 读数 | 原工作布局 | 原第二独立布局 | 原第三独立布局 | 新布局 |
|---|---:|---:|---:|---:|
| 最大相对 Gram 误差 | 23.85959606 | 24.87379376 | 29.05550506 | 27.56059594 |
| RMS | 1.860943289 | 2.111916194 | 2.162627609 | 2.127499121 |
| 最小度量特征值 | 0.002042286816 | 0.002019700486 | 0.002033195635 | 0.002033381874 |
| 真实最大主曲率 | 3.215065376 | 3.685619207 | 3.613807793 | 3.537572734 |
| 直径下界 | 4.764256301 | 4.765458277 | 4.765326170 | 4.765355443 |
| 半径 .471 第一向法球穿透 | 0.01028037395 | 0.01064425085 | 0.01067487103 | 0.01065037206 |
| 半径 .471 第二向法球穿透 | 0.01952531588 | 0.02083880723 | 0.02131049089 | 0.02167265299 |
| 本次最大真实位移 | 0.1663627788 | 0.1669339581 | 0.1670915998 | 0.1671394499 |

新布局最压缩的真材料点为 (0.3696728086150241, 4.541951173601866), 原始材料点为 (0.3763212908353018, 4.518244907356088), 其实际位置为 (1.4484643558452395, -1.7406471632166893, 0.9569157580406707)，两特征值为 0.0020333818739852487, 1.1194808929371352。误差仍出现在完整连接区，不是已经保护的两平盘。硬盘世界改动与双标改动的全部六迹均读零。

## 5. 保存与下一种变量

| 保存对象 | bytes | SHA-256 |
|---|---:|---|
| `natural-material-base-and-reference-fit.npz` | 1530853 | `31ad887aff417e21d59446b3ad40e76c70fb8b94ca12b8dcf40a1103e3d78a11` |
| `natural-full-jacobian-direction.npz` | 1481500 | `dd3e71b5dd7cfd97807dac43457968776224b9ce7f0cf5d9c243de71b6399b8a` |
| `natural-stage-0-complete-world.npz` | 5558474 | `9a7a524ac635829a14c26988a52bef3cb73f24a1c985a486fa6cf3a26caa12f6` |
| `natural-stage-1-complete-world.npz` | 5558095 | `ee17dbf652e92b8682e3cfdc2ed485ce31509d7ff33f1284ef000fcc7fc35444` |
| `natural-stage-2-complete-world.npz` | 5558237 | `9202b4962cd43e387e274c9a20bc0dadd4983f53e9aad11b66cd97984931e084` |
| `natural-held-complete-world-0.npz` | 2917914 | `02b9b0cb123c16e3f5628d2e8d056e815bc83666e5403998895590df7a27f193` |
| `natural-held-complete-world-2.npz` | 9347868 | `7e5c6a55d562f3d05342187a16b0c9338f36eb054a24d7ca684593c9ed34be2b` |
| `natural-held-complete-world-3.npz` | 14549351 | `12d37e8f63f2ddf35209280fb796d27152adccf8db69d1aabaca5f6813adcc0c` |
| `natural-fresh-complete-world-0.npz` | 10659709 | `b98644f1f362cbad193c7aab61da32f23c025cd716228fab5da08c927c70b6bc` |
| `natural-final-complete-definition.npz` | 985267 | `ded338f7c66afb164dfb6a806cd0a85fe1838f26abab5ffb39e158e29e41a478` |
| `natural-complete-selected-world.obj` | 1038005 | `96ef6ff5a6253c9725b16624366770d2b95aba0b4018d4c439ad28bf74825c68` |

本次完整连续世界、所有旧环境层、三正时钟、原始材料底图和新标签均在定义内。停止在这个失败新图上仅调整旧权重。下一次回到 47431990981 的较好完整世界及其较好参考度量，让新 $T$ 直接复合在**那个已保存的好材料图**之后，初态严格保持其位置、材料图和 $g$；以后把已经接受的正外图并入底图，再以新的恒等外图继续。只有真实 XYZ 更新改变实物。对大步额外限制实际曲率，避免再次用平均目标换取局部尖峰。这些是新的变量构造；每个旧场和每个旧方向仍保留且不重做。
