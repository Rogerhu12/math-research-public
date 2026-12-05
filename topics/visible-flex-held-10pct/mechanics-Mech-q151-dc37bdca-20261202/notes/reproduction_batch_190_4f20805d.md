# 第190批：实际握持前缀、局部加密与瓣幅端点

会话 Mech-q151-4f20805d-20261202。沿用 REPORT 的几何、PA12、几何非线性材料线弹性 Koiter 壳及相邻工程响应2%判据。冻结请求 SHA256 为 `c99e9b1537062a682d1722386aa5d6c7932577cfba982f7cd217fcbd982cb49e`；九个作业及逐件原提交、字节数、SHA256由[本批输入收据](../results/source_receipts/public_batch_190_inputs_4f20805d.json)记录。

## 已接收的实际结果

四条639壳坐标的真实握持履历都从自然A开始。H150/.8 mm软指、下端自由已接受0至20°共5点；.2 mm软指同步已接受0至10°共3点；.4 mm固定指距同步已接受0至15°共4点；.8 mm软指同步已接受0至30°共7点。最后一项20°的每片开口.8803041 N，与下端自由的.8802789 N接近；对应两端分矩及材料方位另列在REPORT。首圈均未完成。下一控制若已有真实推进场，继续该场；H040的15°独立读场须先完成，不能把已经接受的15°当作未算点。

本批还接收：六种尺寸/厚度在30°的低幅驻点与公共零谐波端点；90°、h=.00218 mm谷鞍的局部归一化能垒厚度导数；H080固定/同步返310°的1024积分驻点；H080固定/自由去50°的K20驻点；H060软指同步返90°松极后的实际三态。共九份正式输出，根从110件小的原始文件精确重放，输出字节及SHA256完全一致。大谱或大清单只按不可变Git对象核查，回放器自身也保留此范围说明。

六组30°低幅到零端点的能差均为正。H150/.6 mm为.00975330440620479 J，F15与F5的端点能差相对差.00543818%。这是连通路径最大上升的端点下界，尚未定位路径最高点。H010仍有独立径向/材料空间的膜能与中面峰差超2%，本批只对该必要联合空间作校正。

H080固定/自由去50°，K20每指开口14.9203243 N、上端矩+.43087392 N m；K16→20的开口和矩分别差6.38486%与3.41861%，故续K24。固定/同步返310°的1024积分场每指13.2716233 N、合矩约−.40477164 N m；真实2048积分余力1.4152853e−4大于原2e−5门槛，故继续2048场校正。这两点不能代替高阶整圈峰值。

H060软指同步返90°松极，受压驻点有实际负曲率约−.129529。该方向两侧均有实际下降末场脱指并回自然A形。两末场的整体位置不同，不能据此指定唯一实验室位姿或抛出距离。

## 九个必要作业

| 作业 | 已有实际起点与本次目的 |
|---|---|
| H080软指/自由完整首圈 | 保留前5点和25°未完成场，继续至360°再返0°。 |
| H020软指/同步完整首圈 | 保留前3点和15°未完成场。 |
| H040固定/同步完整首圈 | 保留前4点，先补15°原独立读场，再继续20°。 |
| H080软指/同步完整首圈 | 保留前7点和35°未完成场。 |
| H080自由相位返135° | 保留原140.0°父记录的JSON类型；原135°试探已经通过两源真实降能与Armijo，不重新积分该试探。 |
| H080固定/同步返310° | 使用已保存的真实2048完整梯度，校正同一3584维场。 |
| H080固定/自由去50° K24 | 保留K20实际位形、载荷和材料场，增加204个壳方向。 |
| H010自由低幅30° | 联合原3711径向空间与24个已测材料方向，只处理该点的未收敛响应。 |
| H010首次5°旧225步读回 | 恢复原第3010列的八个控制作用和保存的两源力；不增加物理积分、平衡步或谱。 |

四条握持续算在原物理判断之外，只改数值搜索与无损材料数据传输。真实相邻前驱最多提供两个候选，仍计入原试探次数；当前接触、弹簧和G5完整能量/梯度检验保留。两级磁盘额度按实际剩余空间与文件描述符计算，先给G5源数组，再给G3；另留2 GiB及检查点/上传余量。每个映射块保留原字节、形状、stride和SHA检查。这不是物理RAM预分配，也没有单独性能作业。

## 重现九份小结果

在本工程目录执行以下命令；恢复器从登记的不可变Git历史恢复已归档原清单，不重算物理场。

```sh
python scripts/restore_archived_run_manifests_4f20805d.py
node scripts/receive_six_actual_30deg_low_fields_to_zero_4f20805d.mjs
node scripts/receive_a90_h00218_local_thickness_derivative_of_normalized_barrier_4f20805d.mjs
node scripts/receive_two_H080_fixed_actual_local_refinements_4f20805d.mjs parameters/contact_H080_fixed_sync_return310_pressure36_1024_actual_4f20805d.json results/runs/47468647546/extension-1-contact-H080-sync-return310-measured3584-first-1024-source/run.json results/runs/47468647546/extension-1-contact-H080-sync-return310-measured3584-first-1024-source/output results/contact_H080_fixed_sync_return310_pressure36_1024_actual_4f20805d.json
node scripts/receive_two_H080_fixed_actual_local_refinements_4f20805d.mjs parameters/contact_H080_fixed_free_out50_true_K20_fine_kp256_4f20805d.json results/runs/47491015309/extension-1-contact-H080-fixed-free-out50-actual837-to1041-K16-K20-fine-kp256/run.json results/runs/47491015309/extension-1-contact-H080-fixed-free-out50-actual837-to1041-K16-K20-fine-kp256/output results/contact_H080_fixed_free_out50_true_K20_fine_kp256_4f20805d.json
node scripts/receive_contact_H060_sync90_mapped_polar_release_4f20805d.mjs parameters/contact_H060_soft_sync_return90_mapped_polar_641_release_4f20805d.json results/runs/47494052375/extension-1-contact-H060-soft-sync-return90-mapped-polar-release-real-641-field-readback/run.json results/runs/47494052375/extension-1-contact-H060-soft-sync-return90-mapped-polar-release-real-641-field-readback/output results/contact_H060_soft_sync_return90_mapped_polar_641_release_4f20805d.json
node scripts/receive_contact_639_chronological_prefix_4f20805d.mjs . parameters/contact_H080_soft_free_actual_first_return_measured_resume_4f20805d.json results/contact_H080_soft_free_actual_first_return_measured_prefix_4f20805d.json
node scripts/receive_contact_639_chronological_prefix_4f20805d.mjs . parameters/contact_H020_soft_sync_actual_first_return_measured_resume_4f20805d.json results/contact_H020_soft_sync_actual_first_return_measured_prefix_4f20805d.json
node scripts/receive_contact_639_chronological_prefix_4f20805d.mjs . parameters/contact_H040_fixed_sync_actual_first_return_measured_resume_4f20805d.json results/contact_H040_fixed_sync_actual_first_return_measured_prefix_4f20805d.json
node scripts/receive_contact_639_chronological_prefix_4f20805d.mjs . parameters/contact_H080_soft_sync_actual_first_return_measured_resume_4f20805d.json results/contact_H080_soft_sync_actual_first_return_measured_prefix_4f20805d.json
```

实际求解用本工程Actions工作流与[当前请求](../parameters/extension_jobs_4f20805d.json)；本批收据保存完整冻结argv，后续批次不会覆盖该记录。数组通过登记的原工件恢复，Git只保存脚本、参数、小结果和哈希。

367个重复的历史诊断文件与所保留原件逐一验证同一Git blob及字节数后，改为指向原普通文件的相对符号链接。没有链接链，也未替换当前未完成控制、point_result、CSV或图。规范化路径字典与逐件SHA见[精确重复清单](../parameters/exact_restored_history_predictors_and_H080_return135_4f20805d.json)。计入该清单后本次减少1,043,666字节。13份本会话旧说明中的12个历史运行清单链接改向其实际首次发布提交，数字和原命令保留。

第15次真实两库main pull分别在08:35:44.256483 UTC与08:35:47.652356 UTC完成，根README和公库课题README均未变化。REPORT中前两个会话的已接受段落及20个原图链接逐字保留。当前不声称Q0–Q4全部完成，临界厚度、整条瓣幅路径及高阶完整握持循环仍按实测收敛状态继续。
