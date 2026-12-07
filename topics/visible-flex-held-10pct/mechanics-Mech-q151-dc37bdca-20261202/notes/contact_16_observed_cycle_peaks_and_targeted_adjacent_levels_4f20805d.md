# 十六种手持工况的循环读数与待核角段

[完整原文](https://github.com/Rogerhu12/math-research-public/blob/f91d6cf659ae4a9324e44042f1c40eb1346d82ce/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/contact_16_observed_cycle_peaks_and_targeted_adjacent_levels_4f20805d.md)，15615 字节，SHA-256 `0acee058aa47b05a58145eab5a331cca14e96065972c61ef86640d899fd4b37d`。

[当前报告](../REPORT.md) · [逐项精度](global_4f20805d/GAPS.md) · [604个受理控制](../results/source_receipts/sixteen_grip_load_bounds_with_actual_604_controls_4f20805d.json)

四种厚度、四种握法的原首圈均以5°为一步，16圈共2320个受持点和146个去重释放点。原表分别登记两个指垫的开力和上／下／合矩；各自峰角、去程和返程均沿本场前驱读取。下面保留原圈同场细读网的应变峰角。

0.2 mm四种握法在粗圈首返0°时都留下材料位置偏移，第二圈再返0°则重复到首返形。按固定自由、固定同步、软指自由、软指同步排序，两次返零之差分别为4.019×10⁻⁶、3.389×10⁻⁶、3.038×10⁻⁶、1.011×10⁻⁵ mm。软指自由两圈中间同角能相差约1.67 mm，端点重复只回答返零行为。其余12个粗圈的首返0°对自然A的材料位置RMS均≤1.33×10⁻⁶ mm。[固定自由第二圈](../results/contact_H020_fixed_free_second_turn_received_4f20805d.json) · [固定同步](../results/contact_H020_measured_phase_and_second_turn_received_4f20805d.json) · [软指自由](../results/contact_H060_source2048_H080_sync_pad_H020_second_turn_4f20805d.json) · [软指同步](../results/contact_H020_compliant_sync_second_turn_received_4f20805d.json)

原整圈同场的独立角向读峰也可直接沿用。在.2、.4、.8全部12案及.6两固定案，九项原读数的全圈离散采样包络均在相邻读网2%内。这只确定这些已存场的角向读值。按各自细读网的同场包络，14案的中/外/内峰角如下（度，去与返分别写出）。

| 壁厚 | 固定自由 | 固定同步 | 软指自由 | 软指同步 |
|---|---|---|---|---|
| .2 | 返165 / 返90 / 去90 | 返165 / 返90 / 返270 | 返145 / 去65 / 去65 | 去35 / 返115 / 返115 |
| .4 | 返150 / 返275 / 去75 | 返330 / 返95 / 返285 | 去150 / 返275 / 去85 | 去330 / 去95 / 返95 |
| .6 | 去30 / 去95 / 去80 | 去30 / 去85 / 返100 | 原级跨面最大在返90 | 原级跨面最大在返270 |
| .8 | 去50 / 去90 / 去80 | 去230 / 返270 / 返80 | 去315 / 去90 / 去90 | 去135 / 返90 / 返90 |

.6两软指在表中列的是原力矩配对CSV同时记录的跨面包络，三面独立的峰位仍须分别读取。不同握法各自的力与矩不合并为同一个峰。两软指.6的L1→L2最大曲线矩差13.8%左右；固定两案约52.3%，这些相邻级同时变了空间、角步与接触离散，仍有实际辨认意义。[四案独立全圈峰表](../results/contact_held_cycle_peak_sampling_4f20805d.json) · [.2软指自由全圈峰](../results/contact_h020_compliant_free_cycle_peaks_4f20805d.json) · [粗层完整对照](HAND_CYCLES_STATUS_0655_4f20805d.md)
