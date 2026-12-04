# 47429947207：更厚闭球的双前向材料标签真联合求解，以及粗导数界的具体瓶颈

**数值证据，未完成。** 本次是不同物理母体$b=1.024,R=1.09,\rho=.50$、eps1=.006/eps2=.012/omega=.008；完整严格初态D<4.704、reach≥.499，见R938-a-smooth-folded-stadium-has-explicit-material-two-jets-and-a-whole-two-sided-normal-tube.md§6（28578a7edead61c8632aea4c9908329b67e29d3b/d7666e07149fb5db33fa4ea22bdcfdbddea8a90b）。旧三个正参数映射只从完整定义复原，未重新生成其源；所有新物理6迹首次另算。
run 47429947207/job145380277056/attempt1；trigger 46bcaf041c6942d86b7f80822a9818e685ed17d4。入口97bafee862b8d96bd77b17ee278ef4bfdb53e348/blob85f1b508ccfc7b13e5931cc57f460ae6dc4515ff；配置computations/thicker-complete-world-with-two-forward-material-labels-20261204.json，blob209831aa299a6a8224827f9176c6b23772bc174b，SHA-256 380cf3708d98fb565dcf562d3011379d925df4f7b2cc1da0cd1733ba5f4066b4。
工件15893336957/38607396B/sha256:c1fa0ee5b2f95f0a47f6d5098561b2e3e2325234bd927188dd523779256ab5ab；summary 39856B/6b959dd99bedc90431f22a9503710d66f6486f09b42d2b8879ee55e42becc522；科学196885914890ns，外层197257934180ns。全部大场/定义/OBJ仅在Actions。

## 新自由度与真实梯度

在固定世界取点$(x,u)$保留完整XYZ6迹，前向物料标为$(q(x,u),a(x,u))$。用$J^{-1}DX$和减去$D^2q\,X_q+D^2a\,X_a$后的准确逆Hessian得到真正物料6迹；标签变化不移动真实曲率与双球取点。参考$\lambda(q),P(q),\alpha(q)$在当前真实新径标处读取，包括它们的链式导数。
18径×13全角×2给468个新标签变量；192个真实空间中心基给576 XYZ变量，24×3给72参考变量。三者连同$K_{\rm world}-K_g(q)$在同一个matrix-free Jacobian里变化。非零联合探针实际方向相对误差3.461132848041607e−10、伴随差1.734723475976807e−17；不是只测试零标签。
先用正BSpline分割/Fourier系数绝对和给全$(x,u/2\pi)$导数扰动范数上界，接受阈为.9。它确实保证整张材料图全局可逆，但会把不同位置、角度、矩阵项的最坏值相加；本次瓶颈由实际新评估明确暴露。

## 完整结果

初全g谱最大24.423566940286683、RMS .8747212864667442，谱最小.000821803482229223；真初κ2.000053774844062、全云D下4.633891570619555、双号最大球缺均负。参考初Gauss偏差8.25643，拟g尚不具存在性。
四组各4个新方向，共16个方向，接受7步；另9个方向都被相同粗全域范数阈挡住，均如实记录无取步。并非16次都改了形。
各组真实工作读取：

| 组 | 接受比例（空为未取步） | 原Gram最大 | 原Gram RMS | 真κ最大 | 全域粗导数上界 | 样本最小材料Jac |
|---|---|---:|---:|---:|---:|---:|
| 0 | 0.0625, 0.125, 0.015625, 0.0078125 | 19.917740211246624 | 0.7590635629270472 | 3.037334795010932 | 0.8958995626429165 | 0.8050792063101765 |
| 1 | —, —, 0.0078125, — | 19.81168104394144 | 0.7576439472414491 | 3.0306174452314756 | 0.8982464174219783 | 0.8050735780409267 |
| 2 | —, —, —, 0.03125 | 19.692937132610147 | 0.7565954638552174 | 3.005602749009197 | 0.8994930656616198 | 0.8050840270431229 |
| 3 | —, —, —, 0.00390625 | 19.67053332229785 | 0.7563846159312102 | 3.002668097935576 | 0.8997589174876649 | 0.805085570395965 |

最终工作范数上界.8997589174876649给严格解析形式的det下界约.0100483；实际工作Jac最低.80508557。这说明粗阈已卡满，不能从这里推断真正材料图接近折叠。连续证据仍是那个有效但保守的下界，不把样本Jac当全域证书。
同一最终g/空间/材料标的两个独立布局：

| 网 | 原Gram最大 | RMS | 真κ最大 | 真Gauss偏差 | 最小材料Jac | D下界 | 两号真法球缺 |
|---|---:|---:|---:|---:|---:|---:|---|
| 0 | 21.41539889352203 | 0.8222502092588542 | 3.0923104272151773 | 6.742493686758394 | 0.791113832347267 | 4.622715431766902 | 0.00016945451842946286 / 0.015557602488408984 |
| 1 | 22.76101010252181 | 0.8419928874208839 | 3.0863249082933977 | 6.886088078336123 | 0.7921854112815424 | 4.622743500598331 | 0.00011115142405912926 / 0.01591816940259877 |

真实最大空间位移约.0614；两个准确硬开领的世界6迹差和前向标6迹差均0。这个候选的g误、曲率、双球仍都未过，不能移用原母体.499管径。完整OBJ小于1MB。

## 按真正瓶颈继续

将同一已存全场、当前材料标签与候选g按hash复原，不重做原源/初拟g/16个方向。新的材料保护在每个径向Bernstein区间与每个角区间给$q_x,a_u,\det J$连续下界：只要$q_x>0$、$\det J>0$且边界identity，先定角解唯一径标，再沿固定径标解单调全圆角，便给全局逆；不要求一个把四项最坏值相加的范数小于.9。正$a_u$是额外充分条件。
连续标核b86820708882d66353ce44c399436dfad6e942de/blob3fe9f9f2223147d55b6d371e5e649e54b3b698e7把原径格再二分、五次插结到Bernstein，并用全角导数误差包覆盖角区间；原粗上界仍另记作诊断。这里只给新保护定义，新的实际最小盒界须由续run返回。
同时以已付两独网的真实曲率峰选择16个新的物理中心，不把只修标签当作改善法球。真实新ambient变化复合在当前世界上，原全6迹作基底；完整函数的每一层系数递归保存，可在新第三布局首次读取。续配置computations/retained-complete-world-with-cellwise-material-jacobians-20261204.json（8473cb9d0534563de02b202a3332a79a6aaef62d/cf20aa942065e898326a246d40faa11de4add026）钉全部恢复字段和源。

## 完整保留字段

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| new-thicker-complete-working-source.npz | 914005 | 397fdc36b22e6c4d542e7b10f22eacc1d8c8c0aa9c010ae7343b30df67fc0316 |
| new-clocked-reference-fit-and-whole-seed.npz | 2365302 | 210b44463207d9bcdcb926f46aec3a474ee20875e588bf0e54eea62831f81c05 |
| new-forward-initial-definition.npz | 310411 | 492d908a3000f781c7a23ce360fd5674658def0d199db42835ebbfa97af09674 |
| new-forward-full-jacobian-direction.npz | 748977 | c20ec5e11c4f25f92fd8e76f5374ffe15407bf4c45e5bdcf8b366f2aaf87aa93 |
| new-forward-stage-0-iteration-0.npz | 326440 | 15c98d4bb846836db04aa6ed01084a62d7446c38ddb2fa76f5e0720f4ecc4693 |
| new-forward-stage-0-iteration-1.npz | 326401 | a5c0eb928f892ba6e300e79bb08c5b514b4d59871b43775c06ef0eb6835e0fcf |
| new-forward-stage-0-iteration-2.npz | 326406 | 85ef21a80f8bdfa481b728a88e22cc3936efbb1d36d5c47343a46e5f2f2f45ad |
| new-forward-stage-0-iteration-3.npz | 326392 | e3fc86a37b09f2a92db91f280a8dc67643352314ab44e6ce9ce169ee5f625107 |
| new-forward-stage-0-complete-world.npz | 2898649 | 739b70d0faf436655e96613031df01eb1b5dc2fdd1b8142ca6fa390e56338dba |
| new-forward-stage-1-iteration-0.npz | 326392 | e3fc86a37b09f2a92db91f280a8dc67643352314ab44e6ce9ce169ee5f625107 |
| new-forward-stage-1-iteration-1.npz | 326392 | e3fc86a37b09f2a92db91f280a8dc67643352314ab44e6ce9ce169ee5f625107 |
| new-forward-stage-1-iteration-2.npz | 326389 | 1bda40e4a463611231d7ceb315961417f6a1fa1d98c9402771fe78a526ab99e0 |
| new-forward-stage-1-iteration-3.npz | 326389 | 1bda40e4a463611231d7ceb315961417f6a1fa1d98c9402771fe78a526ab99e0 |
| new-forward-stage-1-complete-world.npz | 2898461 | 3134dd2d27ff40ccd0a9c9f8d6abd5e9874da84a785a5d73c17d896b5ba91f1d |
| new-forward-stage-2-iteration-0.npz | 326389 | 1bda40e4a463611231d7ceb315961417f6a1fa1d98c9402771fe78a526ab99e0 |
| new-forward-stage-2-iteration-1.npz | 326389 | 1bda40e4a463611231d7ceb315961417f6a1fa1d98c9402771fe78a526ab99e0 |
| new-forward-stage-2-iteration-2.npz | 326389 | 1bda40e4a463611231d7ceb315961417f6a1fa1d98c9402771fe78a526ab99e0 |
| new-forward-stage-2-iteration-3.npz | 326408 | 1d79419ba48b43567ef86efe5a0a1a2c27b439ce05a85b36233a99f1073ca853 |
| new-forward-stage-2-complete-world.npz | 2898718 | 7e5b4b8174accd8bbc0c870560f2256c052813fd7db7a479a373b065d4df3ed0 |
| new-forward-stage-3-iteration-0.npz | 326408 | 1d79419ba48b43567ef86efe5a0a1a2c27b439ce05a85b36233a99f1073ca853 |
| new-forward-stage-3-iteration-1.npz | 326408 | 1d79419ba48b43567ef86efe5a0a1a2c27b439ce05a85b36233a99f1073ca853 |
| new-forward-stage-3-iteration-2.npz | 326408 | 1d79419ba48b43567ef86efe5a0a1a2c27b439ce05a85b36233a99f1073ca853 |
| new-forward-stage-3-iteration-3.npz | 326392 | 0803fd0b1f8842bb0871cec3afddbd83fa4a753260ff6f587566061ab33397be |
| new-forward-stage-3-complete-world.npz | 2898868 | d5dd86167c5453ee71b909d04d7ac3d4dbd5aa97a667de30cfc9920f9b4288f6 |
| new-forward-held-complete-world-0.npz | 5525598 | bd1074e8b63bb9a0c5d4d8fb48f312eb1e18b8f56e9b0bc77a3fbbfd0dfa5675 |
| new-forward-held-complete-world-1.npz | 9287582 | bfd65963d2f312e1d67507f75244b87a50843c6655e82242dcca4c4b4cbe36a1 |
| new-forward-final-complete-definition.npz | 326392 | 0803fd0b1f8842bb0871cec3afddbd83fa4a753260ff6f587566061ab33397be |
| new-forward-complete-selected-world.obj | 973603 | 09a3dc4af1d8a5560ab7574bfc0883bbd3eb9ffe8d28e1ceb162e3b15e1e8b2c |

## 本次源码

| 脚本 | git blob | 字节 | SHA-256 |
|---|---|---:|---|
| scripts/r938_change_a_thicker_closed_sphere_with_two_globally_guarded_material_labels.py | 85f1b508ccfc7b13e5931cc57f460ae6dc4515ff | 12984 | 9767e01199624f94b9a38d5bfdf8fbc554075137490868b8ac83d5ae30a59728 |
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
