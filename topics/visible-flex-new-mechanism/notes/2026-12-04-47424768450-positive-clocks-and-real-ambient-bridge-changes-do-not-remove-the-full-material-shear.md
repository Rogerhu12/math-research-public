# 47424768450：完整正材料钟与真实ambient桥变形仍未消掉材料张量误差

**数值证据；未完成。** 两正源从474237按hash复原，强收缩逆修解决了474241的Newton两端循环。本次完成第三新源、整个新厚母体的6迹、6×22实际求解评估及最终同一g的两独立读取；没有重复旧两源或旧空间优化。
run 47424768450 / job145362265889 / attempt1；trigger d8ce6e1f2bf6ea77b6bc8e13ce1de27dba634eee。入口e36fd9b64d7a42940057fb559a2abb24b719952c/blob927e1e8f4d3f636d5157546152d33f363210a2ae；修后正钟核55cd7e9c7f7878406a88a7df4c48fd1fa12d3f38/blob92353cb4d0942ec8f868271d97b0bba27676ac91。唯一配置computations/positive-clocks-and-real-ambient-folded-sphere-resume-20261204.json，blob508030bc7da99d6fdda095b813b3f67ce8c0d8ee，SHA-256 04af7699c400381815f39aed063cb1bd4bec19f888a5332521fa31760edd4b11；workflow3ec831ac7f7f6311bb8eff0de6decb93f1f95dc9。
完整工件15890333586/25435820B/sha256:2d07910470d901360064d8dcf3edb91ed410ff78cb454e9446b8e7b377ce3166，summary 19129B/87224da3c3fa6b0a61d14487a04cfd7e1692f36a3ec29f959dce5d6bc65eb33a；科学394583053984ns，含import外层395840150907ns。可恢复定义、全6迹场、全部有限候选与完整OBJ只在Actions工件。

## 真母体与计算接口

b1.035/R1.10/rho.472/eps1=.006/eps2=.012/omega=.008；未变世界D<4.684、整个双向法管.471，严格证明见R938-a-smooth-folded-stadium-has-explicit-material-two-jets-and-a-whole-two-sided-normal-tube.md§5。该原像仍不能仅重标到要求的旋转g。本次保留所有真实ambientXYZ变量，故为实际变形；不把起始法管预算转给变后的候选。
三个正钟的报告下界分别.05872576120900517/.15348303615490352/.02430952507449235。第三个新的正角钟源coeff范围[.19772030602632437,8.133449971582932]。全复合图6迹FD步8e−6时最大相对偏差7.18755e−6；步2e−6时4.64727e−7，实际从一阶差商读取二阶，非重复自己的实现公式。联合世界变形/logGram雅可比方向相对误差5.58705e−9、伴随差2.60209e−18。
96个真实中心×两半径给192个空间基、576个真实XYZ系数；24×3个候选g系数。每源两号最坏相对/实际球缺始终保留，包含当前不穿的接触；真实双球、全云直径另读。硬开领6迹最终差为0。

## 实际结果与局限

起始完整钟图原相对Gram最大25.527707745451266、RMS .8811245079906184，谱范围[.0007134712741066726,26.527707745451266]。真实初κ2.1187078434989486，两个最大球缺均负；新拟参考g有|K|峰6.64415，仍未经存在性验证。
优化用logGram抑制小特征值，但完成指标仍是原相对Gram。六次求解都到22次评估上限，均未收敛。目标下降没有保证最坏原谱误下降：

| 段 | nfev/njev | 工作网原Gram最大 | 真κ最大 | 最小相对谱值 | 真两球穿入平方量 |
|---|---|---:|---:|---:|---|
| 0 | 22/15 | 30.207228301212005 | 2.999773123891337 | 0.0009455273307777521 | 0.0001148916256893321 / 0.016656585030055016 |
| 1 | 22/18 | 57.19813863985361 | 2.8661266761000155 | 0.002263878597236333 | 0.00787773840225578 / 0.0492586240713489 |
| 2 | 22/14 | 57.395419426093326 | 2.8620726328897 | 0.0022672586975988882 | 0.007970293630074135 / 0.049602795480095996 |
| 3 | 22/15 | 63.4302563453908 | 2.901350498618968 | 0.0023722576294791914 | 0.013678453817208544 / 0.05642739979114908 |
| 4 | 22/15 | 72.94094500021484 | 4.847513922718017 | 0.0024949831283684358 | 0.030103550191452805 / 0.06324559465373103 |
| 5 | 22/15 | 76.29107020790504 | 3.091566049718687 | 0.002508260079850909 | 0.02695332999088096 / 0.06166472509717724 |

同一最终完整g及参数的两张独立布局：

| 布局 | 原Gram最大 | 原Gram RMS | 真κ最大 | 最小相对谱值 | D下界 | 两号真球最大缺 |
|---|---:|---:|---:|---:|---:|---|
| 0 | 119.31283705540159 | 2.705527140375105 | 7.381114737998018 | 0.002239310599749332 | 4.752068393518299 | 0.02983218771472612 / 0.07144472618690112 |
| 1 | 148.9587135931461 | 2.8359511807584963 | 10.462762102148488 | 0.0021894992614488727 | 4.753956432634695 | 0.029588334526470028 / 0.07449692178673967 |

最后真实空间位移约.260，故确有改像；但D下界已超过4.71目标，两个独立布局曲率峰位于旧工作q≈.9963/.99558的细领区域，依次u≈3.6250/3.6280。这里不宣称连续场曲率上界、更不宣称全域reach。固定图上采样ambientJac最小奇异值约.404，不当作全域单射证明。
相比旧材料多项式造成的38.2峰，世界导数传递是不同且正确的方向；仍留下巨大的u相关切向张量差。现停止在本组正钟/同一ambient基上调权重。下一方向同时释放真二维前向材料标签与空间变形：在固定真实世界点计算J^{-1}DX，并把g在实际新径标处读回；全域标签导数界保障可逆。另用不同且有更大曲率余量的完整母体，不把再次坐标重标说成实际形状改进。

## 完整可恢复输出索引

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| new-clock-2-source-and-definition.npz | 2081210 | dab566c2a051a537c4d288d0d520d81fd1a2bdb72885e3934728d80f038ac39b |
| new-clocked-reference-fit-and-whole-seed.npz | 2364027 | 34eed28c72b7d2c257513f6edd9e66f833674bb886861db2ead33e4f89772940 |
| new-ambient-stadium-initial-definition.npz | 309747 | d19857e1285e3453ff63f51d74e2b8348cdddfd4f51f0f2db1a399038c55c41e |
| new-ambient-stadium-starting-complete-world.npz | 1112155 | 37d32d86b0125a8dc927f2efff4f3909f212509c1f3f8c26c72f31f245136549 |
| new-ambient-stage-0-selected.npz | 318589 | 5d0ddbb06f73ce2217a7b471455fda689a5a8ca5f5113028fd2116cb79f2e224 |
| new-ambient-stage-0-complete-world.npz | 1190530 | 7a755485be4005c7808ea84f7c36d60d49567abd6f298c2278b9b36e3c4c409e |
| new-ambient-stage-1-selected.npz | 318572 | e2d36f0b6b6e2048274a7d2ec01f3914a25f7f16daa69fd36ddffcd49ebdb105 |
| new-ambient-stage-1-complete-world.npz | 1191067 | 7555ee24bb0cf07c6d2e90fa705627417fe52687f937e9f973bf899863125be2 |
| new-ambient-stage-2-selected.npz | 318546 | 53fe863cbb3401d49a54fcb60feeebca5170f3a9c7ac84ebcda777b19e5ee2ed |
| new-ambient-stage-2-complete-world.npz | 1190934 | 72a5a43b989ddbae560eaf77ee528076e7d7769f046d8df1f41e010787012f25 |
| new-ambient-stage-3-selected.npz | 318549 | dc1b80ca62dae5baaf0aceb9d517b3932ef042f82cfb24a767673ec96f822abf |
| new-ambient-stage-3-complete-world.npz | 1191133 | fe1e9768a32c25d59732a358854bfe38445074612313ba26c86cda0b6ef3a004 |
| new-ambient-stage-4-selected.npz | 318550 | 4af0a1ff82617e13f61e0cbb70088b8a70d0e6549a2bf09025ec1a746db6ec17 |
| new-ambient-stage-4-complete-world.npz | 1191043 | c6e9bd4c6691c7daf0630a13b974377841f92f9bb6700cb408c77da670e3b8d9 |
| new-ambient-stage-5-selected.npz | 318556 | 16d23665298b05c274220d94b47d403dc2c8d9faaf308949278dcf07c167a8b4 |
| new-ambient-stage-5-complete-world.npz | 1191051 | 4747200f9ed1eca00203007b6ec04cc8befbf6aced1a3c6bbd9b00de2385e90e |
| new-ambient-held-world-0.npz | 2272863 | 9eaee5da458e115a44719e77d2c9b3093ac1292ceffea191ca698f01a3d091bf |
| new-ambient-held-world-1.npz | 3812240 | 315bc473a747187aed90938cf6576860c011137186238dbd54cf75edafd18c1e |
| new-ambient-final-world-and-one-metric.npz | 318556 | 16d23665298b05c274220d94b47d403dc2c8d9faaf308949278dcf07c167a8b4 |
| new-ambient-complete-selected-candidate.obj | 973533 | 16e47a4acd4841b39c007ecc7e7eac520780db68f02cd603a33a5b5e9d4cdf2c |

## 本次全部源码

| 路径 | git blob | 字节 | SHA-256 |
|---|---|---:|---|
| scripts/r938_change_a_wider_complete_folded_sphere_in_real_space_after_positive_material_clocks.py | 927e1e8f4d3f636d5157546152d33f363210a2ae | 16763 | 266e51095f44560c3b4e81e9f2781ca643c6084782c723cea423d5a381ebea8b |
| scripts/r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks.py | fa4248da32322000385f180ac2f771de5f4a1fb9 | 9097 | 5054a8e478cb43e0495d568bfef91f952538f02fe54acc1580e7ff3be398f3a8 |
| scripts/r938_exact_two_jet_material_charts_on_star_shaped_skew_polar_parallel_bodies.py | 602a0501216cab89f5ab13e2756c2123276515cf | 9431 | 48eace35b02b2b7578a3190eecda3dfd6b2d86bc346b40bc38268d0a15035c4b |
| scripts/r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric.py | 179b37bf67fc85a17ca71e93ff2bf11f321292ed | 15886 | 68842d85034c3d7cb7832f4ac173032b5900df762247847065040aad00cda5b6 |
| scripts/r938_solve_the_new_complete_tilted_round_carrier_and_its_actual_fixed_metric_reads.py | 675546c1fb43404c93ddbdb6ade854ca2e4df6a4 | 9861 | 686dc213144a88ae64d05918d1f7719e1f82ecf2743c355a01a27ea75cda503d |
| scripts/r938_positive_tensor_material_clocks_with_exact_open_collars_and_actual_inverse_two_jets.py | 92353cb4d0942ec8f868271d97b0bba27676ac91 | 10442 | 89ff1db58c5e33a3441638fecaf6c3b17cf7619a660d88c09a25af9eb5f2b7b9 |
| scripts/r938_pull_smooth_ambient_bridge_directions_back_to_the_complete_material_two_jets.py | dc9f54e89780f82525e37c613ad31435a75d05e3 | 4208 | e55ec03199b9ea476fe19599b2510fabe046a6a39a0ea01a3db9f45ed8eabcdd |
| scripts/r938_change_the_complete_folded_stadium_bridge_and_one_rotational_metric.py | 703f7f99d56e4e8eb0563e336c05db756b5628b8 | 17890 | df70e0a0a34e46ae687bc5c064d9de0ee96084178b26833d95eab939c1297e3c |

源、参数和已有实际输出均充分保留；下一张不同世界与不同变量要另行记账，旧132评估不回算。这里只给未过条件的候选，未构造全时像变族。
