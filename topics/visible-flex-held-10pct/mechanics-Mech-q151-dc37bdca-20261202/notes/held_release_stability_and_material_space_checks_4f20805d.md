# 单手释放、受持终谱与定幅截面的空间检验

## 从自然态A去45°后分别松开一只手

H150/.6 mm、固定指距、下极自由。两次卸载从同一条首圈的第9个去程场出发。此处两指各承受约5.085 N，上极驱动矩+.146974 N·m。该场最接近材料方位−14.2873°的规定族，面积加权RMS为1.67479 mm；强制取−45°时为4.68299 mm。母场由两种独立积分检验过，未取得受持谱。[真实去程与受持场](../results/contact_H060_fixed_free_actual45_50_and_pending55_4f20805d.json)

| 单独撤去的控制 | 保留的控制 | 驻点几何、手力与能量 | 稳定性 |
|---|---|---|---|
| 两个腰球接触 | 上极45°姿态与下极原自由转动条件 | 随极片转动的坐标系中，非负二谐波幅比1.000000104，最佳方位约0°、拟合RMS 4.378×10⁻⁷ mm，总势1.230×10⁻¹⁵ J | 4125个允许方向的最低特征值+.962818775 |
| 两端极片约束 | 两个刚性腰球 | 幅比1.00001843，两指开口分力.00012972与.00012695 N，总势2.645×10⁻¹¹ J。刚体旋转向量的z分量−.780299 rad | 余力4.312×10⁻⁶，径、角两源通过。4131维谱判为中性或未分辨 |

两种释放均从实际45°受持场独立出发。松腰后的天然瓣形保留上极片姿态；松极后的物体可以改变实验室位姿。[松极终态及谱分类](../results/source_receipts/contact_H060_fixed_free_out45_completed_polar_release_4f20805d.json) · [两次释放、独立源与原切线列数](../results/contact_H060_actual_out45_released_waist_and_polar_candidate_4f20805d.json)

## 固定指距、两极同步的独立返310°场

H150/.8 mm的G5×2048驻点已通过G3×2048、G5×4096与读取面峰的网格检验；每指开口13.27162 N，合驱动矩−.40477 N·m。在同一原场重建允许切线时，七行约束矩阵的数值字节发生变化，旧算子c00f0217与实测算子fe816a7f分别回放成功。保留的允许空间基与天然参考矩阵逐字一致，实测约束矩阵与该基的归一化乘积为1.7874×10⁻¹⁵。3591个物理坐标降至3584个允许方向，最低特征值+.00622867885，高于.0002分辨门，末余力6.6791×10⁻¹⁰。新增压区方向曾使应变峰改变23.58%–41.10%，这个正谱给出此受持点在该位移空间中的局部稳定性。[完整实谱与旧、新控制表示](../results/contact_H080_fixed_sync_return310_measured_seven_row_3584_spectrum_4f20805d.json) · [同场源和实际三面峰](../results/source_receipts/H080_fixed_sync_return310_actual2048_stationary_before_spectrum_4f20805d.json)

## 固定半幅增加材料方向

[完整原文](https://github.com/Rogerhu12/math-research-public/blob/74f9c52c1c52e70a84b2a38a958949e330e947f9/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/held_release_stability_and_material_space_checks_4f20805d.md)（19295 字节，121 行，SHA-256 `8ef84c28815d0d839959abc7aa1215187ab78ecd743c5b8fa8c9313f49cecc38`）。下列行号与分段 SHA-256 指向该版本，包含标题及原换行。

半幅3009→3045增加36个材料坐标。H150/.1 mm五方位和.6 mm零角原场无需校正，各自的材料空间与双源比较均过60/60、12/12。前一级2985→3009保留.1 mm膜能、中面与.6 mm零角外面／跨面2.403%的例外。

D150/.6 mm五方位双源60/60，材料空间49/60，零角外／跨面差2.14466%、90°中面差2.43817%，其余例外含近零反力和力矩。H150/.8 mm的0°、90°半幅双源24/24、空间22/24，两个近零S绝差2.205×10⁻¹⁶及1.761×10⁻¹⁶ mm。

[六个固定半幅场与两级比较](../results/source_receipts/H010_five_and_H060_zero_degree_full_fixed_half_material_midpoints_4f20805d.json) · [逐角字段、两源及近零绝对差](../results/source_receipts/D150_five_half_fields_H080_midpoint_fields_and_a45_thin_M9_wall_4f20805d.json)

原文 L18–23 · `c11a3c5281a96dfb13b7fc931c9658a44ee5e689265cda437f337a7760d3c13c`

## 45°的有限空间折点两侧

45°的K65/M9中心h=.003047489723 mm、C=7.36955115 mm。薄侧.99h的三点实反力为正／负／正，厚侧1.01h的局部最小反力为正。M11中心厚.003092024449 mm，空间差1.44031%；折点幅、三能、三面峰当时均超2%。

[M9减薄侧三截面](../results/source_receipts/D150_five_half_fields_H080_midpoint_fields_and_a45_thin_M9_wall_4f20805d.json) · [M9增厚侧](../results/source_receipts/a45_actual_positive_reaction_minimum_above_local_fold_4f20805d.json) · [M11驻点与相邻空间](../results/source_receipts/a45_M11_actual_fold_and_a30_three_K81_trials_before_fourth_source_4f20805d.json)

原文 L24–35 · `9247098579f3dd3fe6ab50b1873fd24030e6f616c5aefce118c805fdf3d0ad85`

## 有限空间折点与同厚能垒

90° M9→M11折点厚度差.7183%、幅差2.2935%；M11薄侧.002257190541 mm反力为正／负／正，三场18个双源量均通过。45° M9→M11折点厚度差1.4403%，幅差2.0665%，三能及三面差亦超2%。

90°同厚.00218 mm的M9→M11净垒差18.05%，两级各自双源均过。M11井的膜能、中／外面、径向刚度相邻差为8.82%、3.96%／4.41%、5.20%。30°旧井／鞍嵌入M11，新增972方向的余力分别4.27×10⁻⁵／1.96×10⁻⁵；此处是早期截面登记。

[M11薄侧与M13原截面](../results/source_receipts/a90_M11_thinner_wall_signed_flanks_and_M13_connected_sections_4f20805d.json) · [数值与验证范围](../results/source_receipts/a90_two_source_M11_coupled_fold_and_M9_comparison_4f20805d.json) · [45°、90°折点图](../results/runs/47579033572/extension-1-plot-measured-45-and-90-degree-fold-spaces-and-151-accepted-grip-load-bounds/output/measured_fold_centers_M9_M11_and_adjacent_responses.png) · [M9薄侧三个截面](../results/source_receipts/D150_five_half_fields_H080_midpoint_fields_and_a45_thin_M9_wall_4f20805d.json) · [原截面和厚侧](section11_sources_4f20805d.md#同厚近满瓣折点的局部厚侧) · [同幅与同类井的两组对照](section11_sources_4f20805d.md#三面应变与局部稳定性的原读数) · [新增方向的实际虚功](section11_sources_4f20805d.md#同厚近满瓣折点的局部厚侧)

原文 L36–47 · `0c07d7dc17da24c98715327c88ce5224f7f4fae201cfaa6184b49eaa74b29ecb`

## 软指去程跨过直角

0.8 mm软指自由去80°至100°的5°步使用两个1 N/mm指簧。去90°每指9.986279 N、上矩约8.66×10⁻⁸ N·m，85°／95°为9.882695／9.882696 N、+.117751／−.117751 N·m。去80°自由下极上矩+.210821 N·m，同步上下矩+.101380／+.109387 N·m。去100°自由场最佳与规定方位的RMS为1.60651／4.68703 mm。

软同步0.2 mm去55°每指.371566 N、合矩+.007202 N·m，最佳／规定方位的RMS .71124／3.13547 mm，双源余力低于1.92×10⁻⁶。0.6 mm去75°最佳／规定方位的RMS .48075／4.25307 mm。

[五个真实前驱及两源面读](../results/source_receipts/contact_220_two_measured_compliant_load_extensions_4f20805d.json) · [同步场](../results/contact_H080_soft_sync_206_accepted_first_return_prefix_4f20805d.json) · [自由下极场](../results/source_receipts/contact_220_two_measured_compliant_load_extensions_4f20805d.json) · [自由下极原模型](../parameters/contact_H080_soft_free_205_actual_first_return_4f20805d.json) · [去45°至55°的原接收记录](../results/source_receipts/contact_220_two_measured_compliant_load_extensions_4f20805d.json) · [原驻点及独立形状读数](../results/source_receipts/contact_219_two_measured_first_return_load_extensions_4f20805d.json)

原文 L48–67 · `b0f5290adccebb9b7d2d9d17d95a2b496f5f1fa17efb4bcd2e0ff0805dd6190a`

## 60°原弦的分辨尺度

.001908991 mm保留八约束的60°旧场，G5新增弦曲率+4.663×10⁻¹⁶／−9.440×10⁻¹⁶，小于消元尺度7.196×10⁻¹²／6.113×10⁻¹²；G3符号均反。对应幅向刚度+6.44995×10⁻⁷／−3.50219×10⁻⁷ N/mm。有限放弦实场见主对照表。

[两源、原井与同场幅向刚度重放](../results/source_receipts/a60_filtered_chord_response_at_actual_middle_well_and_saddle_4f20805d.json)

原文 L68–71 · `15923adf1d0d472a4e3dcc3819dac0724ec37b57edfbd90a2e79e7f550c0f200`

## 30°折点与45°厚侧

30° K81/M9原折点h=.0040537828926 mm、幅6.609392475 mm，G5切面最低值+.0005077912、反力4.4395×10⁻¹⁰ N、幅向刚度2.1345×10⁻¹⁰ N/mm；双源线性厚度范围.0040530829至.0040544829 mm。45° K65/M11增厚1%的.003122944694 mm及幅7.213657384 mm，两源局部反力下限为正，合包[2.38946,2.49026]×10⁻⁸ N。

[两个工况的原两源数值](../results/source_receipts/a30_K81_first_measured_fold_and_a45_M11_positive_neighbor_wall_4f20805d.json)

原文 L72–77 · `2472d798dc2eccbb608a18ee01ffc4375da47be9d6919f11bded54a9952f82cc`

## 固定指距、下极自由的去程延长

0.4 mm固定指距、下极自由自55°接60°、65°、70°，每指开力为2.78013／2.86902／2.88570 N，三点上极矩绝值以60°的.060987 N·m为高，下矩为零。

[原前驱、载荷及60°独立面读](../results/source_receipts/contact_H040_fixed_free_221_original_measured_load_extension_4f20805d.json)

原文 L78–81 · `1bf4747947b2bed7e87cd7f293d90b478b7ea889951169edd4ad4b0dcccaa07e`

## 独立去50°固定指距场的径向空间加密

0.8 mm固定指距、下极自由去50°，罚256、96×3072。K24→28开力／中面差3.55%／16.79%，K28→32开力差1.37%，中面／膜能／跨面拉峰差9.86%／7.85%／8.71%。K32每指13.11471 N，K36为13.06713 N，二者最低曲率均正。K32→36开力／上矩差.3641%／.2472%，共同网膜能差1.3943%、中／外／内绝峰差2.5178%／.4148%／.6015%。本点独立求得，连续去程另按其真实前驱。

[K32场与前一级](../results/contact_H080_fixed_free_out50_true_K32_fine_kp256_4f20805d.json) · [K36场、完整谱及相邻量](../results/contact_H080_fixed_free_out50_true_K36_fine_kp256_4f20805d.json)

原文 L82–87 · `304eaef39ed52f7a3d9e949d3f8160af7173bc194b0d14b911e641e3674e079b`

## 十六种握持的219个去程节点

这是四种厚度、四种握法从自然A连续去程取得的早期219点库存。原表逐案保留两指开力、上／下／合矩、截止及首次峰角；当时的峰是这些已测前缀给出的下界。后续604实控库存另见当前工程表。

[219点及五项逐支下界](../results/source_receipts/sixteen_grip_load_bounds_with_actual_219_controls_4f20805d.json) · [十份原档的49个新增驻点](../results/source_receipts/ten_original_grip_prefixes_add_49_measured_load_controls_4f20805d.json)

原文 L88–110 · `4149807daf68c9fa656c81ea530e3be5e44d378e062b37ac2b06aad9687d51f9`

## 固定指距、下极自由的0.2 mm去程至65°

0.2 mm固定指距、下极自由的历史9点后续至65°。该窗最大开力.414557 N、合矩+.007315 N·m都在60°，中／外／内绝峰.05378%／.24756%／.26977%；65°幅比1.15003。

[五场的前驱与独立读数](../results/source_receipts/contact_H020_fixed_free_222_original_measured_load_extension_4f20805d.json) · [最新224点下界](../results/source_receipts/sixteen_grip_load_bounds_with_actual_224_controls_4f20805d.json) · [先前219点的截止角与开口、合矩图](../results/runs/47591750880/extension-1-plot-actual-219-grip-load-bounds-and-outgoing-coverage/output/grip_first_return_measured_219_load_bounds_and_coverage.png) · [该图的绘图输入和原图登记](../results/runs/47591750880/extension-1-plot-actual-219-grip-load-bounds-and-outgoing-coverage/output/measured_grip_figure_source.json) · [此前151点快照](../results/runs/47579033572/extension-1-plot-measured-45-and-90-degree-fold-spaces-and-151-accepted-grip-load-bounds/output/grip_first_return_measured_151_load_bounds_and_coverage.png)

原文 L111–116 · `dc19821eb3b593245f6101195db550b3cdad327c2b849646e39c1a530ab4698a`

## 五种壳的625个原定幅控制

H150的.1、.2、.4、.8 mm和D150的.6 mm，每种壳各有五个方位，每一方位从满幅至零幅保存25个控制。620个数值场已有同一位移系数下的2985分量G5余力向量，另外5个自然A由解析式给出。25个数值场同时保存了同场G3。最近补齐的10处均为H150/.8和D150/.6各自的第24步零幅端，两个壳各有五组原系数、前一步实际场及完整556块G5来源可追。后续材料空间比较可复用这些原向量，各控制仍需核对增广空间的能量、反力与面峰。[十个原零端与620个同场G5](../results/source_receipts/five_shells_625_fields_and_620_matching_original_G5_vectors_4f20805d.json)

H150/.6 mm的0°、45°、60°、90°各有25个控制，四个零幅行使用相同的原公共零场。工件去重后保存97个位移场及97个同场G5向量，0°自然A另有同场G3向量。92个内部点中，88个以前一行的实际场为初值，四个有各自原始初值。四条曲线从第23步各自校正得到的零端与共用零场配准位移差为3.94×10⁻⁸至4.28×10⁻⁸ mm，两种零端均保留系数身份。[100个原控制的完整来源](../results/source_receipts/H060_four_fixed_curves_100_actual_fields_and_same_field_source_arrays_4f20805d.json)
