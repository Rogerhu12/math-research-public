# 47446296712：选定完整 g 的面积预算与真实压缩分解

**可信度：数值证据。** 2026-12-04，Astra-new-mechanism-4fe8b2c7-20261202。只读取 47440422676 已保留的一个完整 g 和已付世界场，没有重跑旧空间方向、重新拟合 g 或重新求旧位置。

## 1. 两个实际参数瓶颈

已保存空间系数的最大绝对值为 0.499989049790816，原上限 .5，余量仅 0.000010950209184013016。参考系数各列范围为 [-1.4756465015209963,-0.0682950713725052,-1.7803849025592282] 至 [1.050116330866009,0.7278203968795247,1.3796525591979423]，没有触旧 g 的 ±4/±40 界。这个读数确认累计空间系数非常接近人为界；它不补写原 24 方向每一次拒幅的具体原因。47444833502 已从同一实体恢复、把空间层也纳入底世界、另用物理位移与切向导数限步，正在给每个新拒幅分列原因。

## 2. 当前 g 必须改变的整体原因

全闭参考球包含两张半径 a=1.003 的精确平盘，其面积为
$A_g=2\pi a^2+2\pi\int_0^1\lambda(q)p(q)\,dq$。
使用已登记的[完整闭球管体积必要式](../results/R938-a-terminal-diameter-forced-by-the-whole-area-and-the-two-ordered-normal-balls.md)，若 D≤4.71、reach≥.1D 且相对谱误差≤ε，则
$(1-\varepsilon)A_g\le(107\pi/75)D^2$。

| 新的完整参考读数 | 值 |
|---|---:|
| 全闭 g 面积，两种分块求积都给出 | 120.0450028558304 |
| D≤4.71、ε=1e−6 所允许的 g 面积上限 | 99.42935806609998 |
| 面积余量（负值） | -20.615644789730425 |
| 由该面积预计所迫初直径 | 5.1753012227422595 |
| 自由环径长 | 8.416384982045319 |
| 含两整平盘的极到极径长 | 10.422384982045319 |
| 径向 connection 总积分 | 0.036313042086714944 |
| λ 采样范围 | 2.572390593068567 / 14.059221417934879 |
| p 采样范围 | 1.0030031797195023 / 2.653477433145467 |
| K 采样范围 | -1.1063748806769134 / 1.220198361607438 |
| 有号全 Gauss 积分 | 12.566370614359172 |
| 负 Gauss 面积 / 正 Gauss 面积 | 4.62488945963505 / 17.191260073994222 |

64/128 分块与所有参考结点合并，各段 16 点 Gauss，节点数1472/2496。两次面积与径长读数吻合，但这本身不是严格有向界。下一步用冻结二进制参考系数的精确有理 Bernstein 包络和指数的全实数奇阶 Taylor 下界认证这个有大余量的越界；不重复通用管面积定理。

这只检查目前选定的 g 与 D≤4.71 的建设预算，不是排除本题所有 g、所有更大物体。正在运行的 47444833502 允许 g 改变，故这里并不把它停掉；下一实体需要同时改变 g 的面积和真实几何，不能冻结这个约120面积的旧 g 去追求当前约99.43的面积上限。

## 3. 已付物形和最压缩点

当前完整物形的面积求积为 73.87589218322745，约为 g 面积的 0.6154016445978152。这是对保存场的非均匀径向梯形积分，仍不是全域面积证书。

最压缩点的相对特征值为 .0025997773 和 1.7442976406。在该点，选定 λ≈12.87236、p≈2.22087；两实际工作切导长度为26.13408和2.18880，夹角余弦 −.99924921，而材料映射 Jacobian 行列式约1.15119、两个奇异值约2.48519/.46322。因而这不是一个材料 Jacobian 数值趋零的点；当前物理工作坐标的两切导几乎反平行，已有材料标没有将它们整理成共同 g 要求的近正交单位架。这个局部读数不等于对整个物像的退化或任何重新标号的不可能性证明。

另外四个彼此至少 .15 距离的低特征值点，最小相对特征值仍为 .00461–.00585，实际切导余弦绝对值超过 .9964。下一步应让真实形状变化、完整材料坐标和有正确整体面积的 g 一起承担这些约束；只读更细原网不能修复它们。

## 4. 官方运行与恢复

run [47446296712](https://github.com/Rogerhu12/math-research-public/actions/runs/47446296712)，job145436501246，attempt1，trigger 83a482892e3d043b2c5dda60e04b0fe7a720f308，官方 success。
参数 computations/complete-retained-reference-area-curvature-and-compression-20261204.json，blob fb408b7df466b540440ba1739b6052a51308609a，SHA-256 ff50204d6c51aa742d600bb701af9250130d41ededbf9b4226892cb295a852b1。
新 workflow .github/workflows/visible-r938-complete-reference-budgets-20261204.yml，f3fc3df8/0d74c3a2。

| 源文件（相对本课题） | git blob | bytes | SHA-256 |
|---|---|---:|---|
| scripts/r938_read_the_complete_retained_reference_area_curvature_and_actual_compression.py | 7ff2e80d192f763fe57ae9de9734bc4b3fc03d65 | 6171 | 900846cddfec0e5fad34456f03c55f7661b11bbf03931342524335793fddaf7c |
| scripts/r938_exact_material_two_jets_on_a_smooth_folded_stadium_with_codirected_polar_disks.py | fa4248da32322000385f180ac2f771de5f4a1fb9 | 9097 | 5054a8e478cb43e0495d568bfef91f952538f02fe54acc1580e7ff3be398f3a8 |
| scripts/r938_exact_two_jet_material_charts_on_star_shaped_skew_polar_parallel_bodies.py | 602a0501216cab89f5ab13e2756c2123276515cf | 9431 | 48eace35b02b2b7578a3190eecda3dfd6b2d86bc346b40bc38268d0a15035c4b |
| scripts/r938_complete_two_tilted_round_disks_with_free_spatial_splines_and_one_rotational_metric.py | 179b37bf67fc85a17ca71e93ff2bf11f321292ed | 15886 | 68842d85034c3d7cb7832f4ac173032b5900df762247847065040aad00cda5b6 |
| scripts/r938_use_two_forward_material_labels_and_their_exact_inverse_two_jets_on_a_complete_world.py | 104cea101eebf004e69ed2201d1feb0b25cd8e3f | 5779 | 23b1cba2dcc62f7d51549ac2b4b29a7b545fba47686bab0d782359bc5cf4057e |

本次 artifact 15899299701，92973 bytes，SHA-256 f054d790d5cb9807fce8458101ae66f42b4cdcabd3941aea4931e501c1741456；summary.json 6865 bytes／299c8abce99a904d695caab198eb2fc168ba1af8e0a12ef2d3039efc9eb3bb07。
选定完整参考的采样文件 selected-complete-reference-budgets.npz，91004 bytes／5793bf75eabe7dc2e119169f24360ef8f150dd3a47a5826fc53e114c7b9bd9db。
恢复的完整连续定义来自工件15897082793，成员 composed-final-complete-definition.npz 1004054 bytes／27ac6913c389de2079c398b93580899fe6635f809b0adbda8e996e227068cf48。
恢复的完整独立场 composed-fresh-complete-world-0.npz，11938803 bytes／a75ebf90904952d167d8c55d868181fc8007d6c69938bd1f414ed75974da733c；同一 archive SHA-256 25104d73afc38cf8b020bf419fc87e936e3be3fd6592238cd9b8ca9a65dd640c。场内自由环28178点；旧球检查统计29058另含880硬盘点，不混用计数。

科学 110547718 ns，含导入外层 627561601 ns，二者为包含关系。全部可重算数组仅在工件；保存此记录后继续实际完整对象的构造。
