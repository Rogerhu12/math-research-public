# 第272批：四项已有实场上的局部幅值核对

会话：Mech-q151-4f20805d-20261202。

本批与第271批握持任务分别调度，使四项局部材料核对可并行执行。没有新的测量结果先行计入REPORT；每个状态完成后仍按原两独立源、原驻点和相邻2%要求逐量接收。第271批的新正式结果已写入报告和复现入口。

| 作业 | 只处理的实际缺口 | 复用的原场 |
|---|---|---|
| 0.1 mm、0°第8幅值控制 | 旧级膜能仍高于已核零端，是唯一剩余的明确竞争峰候选 | 原G3第7步及同x的G5游标、23个原源行、已接受i6/i7/i24 |
| 90°M13第二厚度鞍侧 | 厚0.0021146 mm鞍侧首截面的G5已完成537/556块，从余19块继续同支鞍搜索 | 原负反力中场、原G3及完整材料块、本厚已接受井 |
| 30°K81/M13局部折点 | M9→M11厚度差3.69249%仍未过2%，需下一相邻级 | 本角M11的真实G3/G5场、各自完整旧切线，保留原5628系数；M13为6600系数 |
| D150/.6 mm的30°、60°满幅 | 原2985→3045中面峰差5.28495%、2.68251%，补本场3009中间级 | 这两场原同x G3/G5力、D150自然参考、已接受3045场；45°/90°及五半幅不重算 |

第8幅值控制实际比较已核i6、i7与i24的膜能；不重开全部25个控制。90°第二厚度只接实际鞍侧，原井不重新求解。30°折点把原972个新增方向的作用与旧块分开记录，厚度、幅值及响应各自比较。D150按本件尺寸和原材料行求中间级，不借用H150或半幅的场。

稳定单项参数如下，可用REPRODUCE中的通用Python启动器执行：

- [0°竞争膜能峰](../parameters/H010_zero_angle_membrane_energy_i8_from_seventh_actual_iterate_4f20805d_job.json)
- [90°第二厚度真鞍侧](../parameters/fold_a90_M13_second_wall_saddle_from_its_measured_537_G5_source_blocks_4f20805d_job.json)
- [30°下一相邻折点空间](../parameters/fold_a30_K81_M13_local_fold_from_its_two_measured_M11_source_fields_4f20805d_job.json)
- [D150两个实际中间级](../parameters/amplitude_D150_two_measured_full_fields_at_the_intermediate_3009_material_level_4f20805d_job.json)

[完整脚本、参数、原提交、SHA和argv](../results/source_receipts/public_batch_272_sources_4f20805d.json)
