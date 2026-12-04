# 不同完整厚母体的两份正材料钟，以及需要强制收缩的逆解区间

**数值执行记录；不是完成解。** 此处与474175的旧窄过渡U不同，真正改变几何参数为b=1.035、R=1.10、rho=.472、eps1=.006、eps2=.012、omega=.008。完整几何与全法管证明是R938-a-smooth-folded-stadium-has-explicit-material-two-jets-and-a-whole-two-sided-normal-tube.md的§5（f1ca33b216bbb8eec41886210ad88de1239ebcc8/847f161043c32af02358c8729f2cedb7509de508）：未变种子D<4.684、reach≥.471，两真半径1.003同向开盘。固定像仍被产品U内距结论排；本次最终任务是实际改变整个自由桥与候选共同g。

## 47423734066：已保存两个新完整源，未做任何空间步

trigger b42cf100b46db50c9aac263d110522d43c1b9f3d；job145358690668；配置computations/positive-clocks-and-real-ambient-folded-sphere-20261204.json（58c00fd4bada60108a303e738b1f69dbd799b83f/9c71aa4df201bfc502f3ecb86f9159e579217cfc）。
角、径两正张量密度均由新的完整6迹场生成，以正三次BSpline系数、周期正三次角基和有准确开领的七次窗定义。构造保证相应角/径映射的导数严格正；实际报告的系数比下界是数值读取，不宣称有向区间包络。
第一角钟导数下界报告.05872576120900517，密度系数范围[.5110250948988883,8.701889671215131]；第二径钟报告.15348303615490352，范围[.33446354053360133,81.62246867673937]。这只改变材料登记，不改变实体。
两份源都保存所有X/Xq/Xu/Xqq/Xqu/Xuu与正钟完整系数：

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| new-clock-0-source-and-definition.npz | 1965173 | d743f0398039077d983b3debd201c2ddaf0663a35583cd6b87ee464b778234fa |
| new-clock-1-source-and-definition.npz | 2078217 | 17892f861e415c6f1866e5341dea2896147d41df00ad8f35e71879875604de4b |

第三新源还未完成，径钟28步Newton/区间算法报逆误差超2e−11而停止。0空间优化、0新共同g求解。完整summary：1539B/7f27c295453ce659eda25f28bebf66875b1d3338a788609fc104d2f0bfa1bb5f；科学3050085115ns、含import外层3558690044ns。
工件15889457989/4043820B/ZIP-SHA256 2064c36a5124164abff11e51e7ce1f95ea3ca8ce1243e33a531cca8b915adb58；只在Actions保留，不入git/Release。

## 47424138313：复原零重算，64步仍出现端点循环

trigger e4b78f5ad7ea0e99fe38d524abe6ebd0a05fbf19；job145360124018；续配置computations/positive-clocks-and-real-ambient-folded-sphere-resume-20261204.json（当时blob5360061f80c09d7016729899201fb5a3c385c6c9）；workflow 798804043c5ee53ef6497779a1a2a9e5882dda1e/3ec831ac7f7f6311bb8eff0de6decb93f1f95dc9。
按ZIP和两完整源各自哈希复原，0重复已付源。核a044b717把迭代上限改64，但仅要求Newton候选处于旧区间内部不足以强迫收缩。实际失败点target=.4516129032258065、source=.4518288218303056、error=−.2784650373674833、导数.509978305696887，最终区间[.45182882183005246,.9978619260956627]。误差远非浮点容差，不降低通过标准。
此记录揭示的是求根器保护条件失效，不能当作正密度的数学反例，也未证明剩余复合图正确。完整复合6迹与原Gram、曲率等仍必须在续算中实际读取。
summary1912B/c8755696bfc4b98460ceed86ac52424b0c7dc9a12bacc6aedf0e57e6a87aa429；科学3967529282ns、外层4473567589ns。入口改为完整源恢复e36fd9b64d7a42940057fb559a2abb24b719952c/blob927e1e8f4d3f636d5157546152d33f363210a2ae，16763B/266e51095f44560c3b4e81e9f2781ca643c6084782c723cea423d5a381ebea8b。

## 继续

55cd7e9c7f7878406a88a7df4c48fd1fa12d3f38/blob92353cb4d0942ec8f868271d97b0bba27676ac91：Newton步必须位于区间中央80%，20次后全部强制二分，共至84次；保原2e−11逆残差检查。余下64次纯二分对[0,1]径区间有明确的几何收缩，不再允许两个几乎不动的区间端点间来回跳。
续配置d8ce6e1f2bf6ea77b6bc8e13ce1de27dba634eee/blob508030bc7da99d6fdda095b813b3f67ce8c0d8ee钉修后核并继续从相同两源读取；只进行尚未完成的第三源、空间变形与共同g求解。每次选定之后报告原相对Gram；logGram仅为抑制μ压塌的目标，不改变课题标准。新的世界ambient基对实际物理坐标求导后拉回材料6迹，硬盘开邻域准确为零。

## 首次完整来源清单

| 脚本 | git blob | 字节 | SHA-256 |
|---|---|---:|---|
| scripts/r938_change_a_wider_complete_folded_sphere_in_real_space_after_positive_material_clocks.py | c3d53515ca17564735a0346ba688235904d9d6fc | 15738 | f72ce9d9c730d2cc6b1e9020f46679b1f9dab498e95653a6fa506fd91a4a7fdb |
| scripts/r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks.py | fa4248da32322000385f180ac2f771de5f4a1fb9 | 9097 | 5054a8e478cb43e0495d568bfef91f952538f02fe54acc1580e7ff3be398f3a8 |
| scripts/r938_exact_two_jet_material_charts_on_star_shaped_skew_polar_parallel_bodies.py | 602a0501216cab89f5ab13e2756c2123276515cf | 9431 | 48eace35b02b2b7578a3190eecda3dfd6b2d86bc346b40bc38268d0a15035c4b |
| scripts/r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric.py | 179b37bf67fc85a17ca71e93ff2bf11f321292ed | 15886 | 68842d85034c3d7cb7832f4ac173032b5900df762247847065040aad00cda5b6 |
| scripts/r938_solve_the_new_complete_tilted_round_carrier_and_its_actual_fixed_metric_reads.py | 675546c1fb43404c93ddbdb6ade854ca2e4df6a4 | 9861 | 686dc213144a88ae64d05918d1f7719e1f82ecf2743c355a01a27ea75cda503d |
| scripts/r938_positive_tensor_material_clocks_with_exact_open_collars_and_actual_inverse_two_jets.py | 6f54dcbebeefc4c6865efbf8475faff5e1301eb1 | 9976 | 807277a0340f3d3bef1b225c96ec4d1f42906c1b8e21fb7f613f9b0054a464dc |
| scripts/r938_pull_smooth_ambient_bridge_directions_back_to_the_complete_material_two_jets.py | dc9f54e89780f82525e37c613ad31435a75d05e3 | 4208 | e55ec03199b9ea476fe19599b2510fabe046a6a39a0ea01a3db9f45ed8eabcdd |
| scripts/r938_change_the_complete_folded_stadium_bridge_and_one_rotational_metric.py | 703f7f99d56e4e8eb0563e336c05db756b5628b8 | 17890 | df70e0a0a34e46ae687bc5c064d9de0ee96084178b26833d95eab939c1297e3c |

首次配置SHA-256 8dd53d4bb43bf64f834cb837b0482290e5210e46b54242dd6a8d1026a780e4c2；64步续配置SHA-256 75082d8158879954bdf31a13c27a7b77b7629e8f88085a30e59ef2997ffe8988。首次与续行的source receipts均在工件receipt.json中；后续源改动已在正文逐一钉定。所有输出只留工件，整个领域或完整族尚无1ppm结论。
