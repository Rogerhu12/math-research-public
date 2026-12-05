# 60°原场盖冠求积的来源范围更正

205提交c8b97248b063b8aa0b2a3ed051024bd993ea3bfb的来源解释误用了通用phase_mechanics.quadrature。实际60°折点／放弦源采用RadialRule，经polynomial按原轴哈希恢复，再由OriginalSpans.blocks消费。因此，“积分域从q=10⁻⁹开始”与“探针位于积分域外”均予以更正。

实际盖冠区间为0到R=.295模型单位，G3、G5分别用16、32等距段的3、5点开式Gauss求积。首个正权节点分别为0.0020779369554300747和0.00043245227262647077。北极三个材料标记支撑位于q<10⁻⁹；实际两套规则均没有在该支撑内的节点。节点未采该处不能说明它不属于几何或连续壳的面积积分域，也不能用这两套离散源的相近读数判定该处贡献。

来源为[原完整源记录](../results/runs/47455070554/extension-1-fold-a60-complete-328-G3-selected-fixed-material-and-actual-G5/output/exact_field_material_work.json)的levels.G3/G5.source.rule.axes.cap，39615字节、SHA-256 0ee5760f953051bf9e24d7357b92f30bb7542699304a004046ae42fd75306f3e。原代码链为[60°源恢复](../scripts/fold_a60_actual_material_chord_center_4f20805d.py)、[实际RadialRule](../scripts/amplitude_radial_equilibrium_4f20805d.py)、[源块遍历](../scripts/amplitude_source_section_4f20805d.py)。完整哈希和更正前后身份见[更正清单](../results/source_receipts/public_batch_205_scope_correction_4f20805d.json)。

30°鞍、60°原受限井的全部数值、原虚功、RMS、切线及未定分类逐键保持原样。只读汇集结果的新正文为15010字节、SHA-256 d2ce7d156ce904922d0d5ff58aa0aa330e79c0e10e44da45663425039078eaa6；仍由原八件小JSON重放，新增源码和原源记录用于核验这段来源解释，不重积分。其余“完整允许空间稳定性／可分辨下降尚未确定”的判断不变。

四个205数值任务不改请求或实现。本次只更正报告、来源说明和汇集器文字，不触发新数值作业；旧提交及原输入清单保留以便追踪。
