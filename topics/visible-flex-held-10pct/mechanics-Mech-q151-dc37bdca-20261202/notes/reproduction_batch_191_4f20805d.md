# 第191批：实际首圈续算、完整细角步往返与半幅松弛

会话 Mech-q151-4f20805d-20261202。沿用 REPORT 的几何、PA12、几何非线性材料线弹性 Koiter 壳和相邻工程响应2%判据。冻结请求 SHA256 为 `d20dcd64e910b3cb278c8345d03770dcdaef3b57e89105ae386e646d4e21822c`；逐件输入提交、字节数和SHA256由[本批收据](../results/source_receipts/public_batch_191_inputs_4f20805d.json)记录。

## 已完成并接收的结果

根从105件原始小文本精确重放七份正式结果：H020固定/同步与H040固定/自由两条自然A握持前缀；H040固定/同步返105°的接触罚参数比较；H010、H040、H080各五个半幅场的实际未完成记录；H060自由相位完整145点的2.5°往返与5°比较。每份生成文本的字节数和SHA256完全相同，不重算已接受物理场。

H020固定/同步已接受0、5、10°；10°每指开口.02493531 N，两端驱动矩约.000098363和.000087803 N m，瓣幅比1.03225394。下一15°保留其真实未完成系数和原力。H040固定/自由已接受0至30°七点，30°每指1.10708705 N、上端矩.02176120 N m、瓣幅比1.20104386；下一35°同样继续原实际场。20°已经过独立G3×512和G5×256读场，30°保留原普通点的检验范围。两者均尚非完整高阶首圈。

H040固定/同步返105°的罚参数128→256，每指开口、上端矩、下端矩分别变化.09350%、.03129%、.04226%，三项共同表面峰变化.27491%、.06421%、.07134%，故这一局部罚参数轴停止加密。接触面积和最大罚穿透分别变化约40.2%和41.6%，另列原量；不把它们误写为手力、应变或物理接触刚度的收敛。256场每指开口2.848573 N，两端矩−.02682295/−.02094988 N m。

H060自由相位细角步从原137个已接受控制接到返0°，现在145点完整；末瓣幅比.9999999963207682，总能2.813171297513285e−17 J。九项整圈峰的5°→2.5°相对差最大4.1886980029059896e−7，即.00004188698%。73个同向同角控制的九项逐点比较共657项：562项过2%，81项因近零分母超过相对门槛，14项细值恰为零，全部保留绝对差，没有把这些项目统称通过。细圈净功−1.3699727675800088e−8 J，粗圈+2.865964339069868e−8 J；在该采样精度下未分辨出耗散滞回，不能据有限精度结果证明连续系统没有窄小跳变。完整角步比较不替代另行进行的材料空间收敛核对。

六个现有CSV共750个实际控制点已逐行重读。每个厚度/尺寸五条路径各25点：0°的已采样最大上升在零幅端，其余24条在满幅端取已采样最高值；30°各有一个低幅谷。所有30条已采样曲线均无严格内部峰，这不排除相邻采样点之间的窄峰，也不替代尚未完成的半幅联合空间比较。十条握持前缀的5°至10°手力、力矩、总能比例另列[实测对照](section11_measured_comparisons_4f20805d.md)，只解释这一有限转角区间。

## 八项必要续算

| 作业 | 原实际状态和本次目的 |
|---|---|
| H020固定/同步首圈 | 保留0、5、10°及实际15°未完成场，继续360°再返0°。 |
| H040固定/自由首圈 | 保留0至30°七点及实际35°未完成场。 |
| H080软指/同步首圈 | 恢复原0至30°履历、原指垫积分权重与35°未完成场。 |
| H010五个半幅场 | 从原69/71/71/71/71次实际迭代继续同一材料源松弛。 |
| H040五个半幅场 | 从原73/75/74/74/74次实际迭代继续。 |
| H080五个半幅场 | 从原67/68/68/68/68次实际迭代继续，保留原材料坐标。 |
| H060半幅45、60、90° | 继续原第152批实际保存的三个74次场。 |
| H060半幅0、30° | 继续原第152批实际保存的67、74次场。 |

H060第177批的0、30°文本虽观察到150、131次迭代，但对应系数工件上传失败，不能声称从那些不可恢复系数接算。另三个方位没有该批新增推进。两个H060作业使用实际可取的原数组，按原方位下标分组，不把方位重新编号。

五项半幅续算只修正数值搜索的步长记忆：原短Krylov搜索的成功单位步不得覆盖普通BFGS步的缩放历史。第177批0°实际有28个单位PCG步、55个普通BFGS步；30°有19和38个，普通步中位数均为1/2048。修正保留原完整能量/梯度、真实源Armijo、普通校正器和回退条件，不增加独立性能任务，也不预称速度提升。三个厚度现有五半幅场均未达到原余力门槛，正式结果明确为0/5驻定。

H080软指/同步第190批在选择指垫权重时提前拒绝，未产生新物理状态。四个原机器数值配置的记录均保留。接续仅导入36个与原H080逐位相同的内部带权重，两个外围带使用H080自己的原生值；原两球中心、材料采样点、支持区域、壳场、两指位移及控制不变。不得导入H020的外围带或手指中心。真正执行时才调用原履历恢复器，避免动态编译函数捕获过期restore。恢复30°时先核原能量、完整余力和两端矩，再继续35°，不重复接受已有点。

## 重现七份小结果

在本工程目录运行。历史文件先按不可变Git对象恢复；大数组仍从原登记工件取得。

```sh
python scripts/restore_archived_run_manifests_4f20805d.py
node scripts/receive_contact_remaining_639_chronological_prefix_4f20805d.mjs . parameters/contact_H020_fixed_sync_actual_first_return_measured_resume_4f20805d.json results/contact_H020_fixed_sync_actual_first_return_measured_prefix_4f20805d.json
node scripts/receive_contact_remaining_639_chronological_prefix_4f20805d.mjs . parameters/contact_H040_fixed_free_actual_first_return_measured_resume_4f20805d.json results/contact_H040_fixed_free_actual_first_return_measured_prefix_4f20805d.json
node scripts/contact_H040_fixed_sync_return105_actual632_penalty256_received_4f20805d.mjs . results/contact_H040_fixed_sync_return105_actual632_penalty256_received_4f20805d.json
node scripts/receive_H150_half_fields_measured_corrector_budget_4f20805d.mjs . parameters/H010_five_measured_half_fields_next_current_source_search_4f20805d.json > results/source_receipts/H010_five_half_fields_actual_G3_search_budget_167_4f20805d.json
node scripts/receive_H150_half_fields_measured_corrector_budget_4f20805d.mjs . parameters/H040_five_measured_half_fields_next_current_source_search_4f20805d.json > results/source_receipts/H040_five_half_fields_actual_G3_search_budget_167_4f20805d.json
node scripts/receive_H080_half_fields_measured_material_axis_search_4f20805d.mjs . parameters/H080_five_measured_half_fields_next_current_source_search_4f20805d.json > results/source_receipts/H080_five_half_fields_actual_material_replay_and_G3_budget_165_4f20805d.json
node scripts/receive_H060_actual_fine_return_to_zero_and_full_angle_step_comparison_4f20805d.mjs > results/source_receipts/H060_actual_fine_return_to_zero_and_full_angle_step_comparison_4f20805d.json
```

本批收据保存八个求解作业的冻结argv，后续请求更新不覆盖这些记录。没有声称本地Python已执行。177个精确重复历史诊断只改为指向相同Git blob原普通文件的相对链接，计划计入后净少484095字节。新8个控制、正式收据、CSV、PNG及所有数值内容保留；历史清单的普通可逆归档按本批收据及既有恢复索引登记，不开数值任务。

第16次两库真实main pull于09:04:50.681956和09:04:53.776727 UTC完成，根README及公库课题README均未变化。REPORT前两个会话的已接受段落和20个原图链接逐字保留。Q0–Q4的剩余高阶整圈、临界厚度和半幅空间比较继续，不把本批接收等同于总任务完成。
