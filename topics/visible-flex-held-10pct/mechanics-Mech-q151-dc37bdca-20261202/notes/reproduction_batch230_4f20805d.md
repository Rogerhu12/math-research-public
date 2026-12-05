# 第230批：软指实去程、原材料场与同支续算

会话 `Mech-q151-4f20805d-20261202`。这是同目录的薄壳工程计算；材料、几何、接触模型与2%相邻级门槛沿用主报告。Q5已完成，Q0—Q4尚未全部验收。

## 已实际完成的读数

第220批 run `47556082584` 的两条真实去程共有八个新增控制点：H150/.2 mm软指同步由九点延至十二点，至55°；H150/.8 mm软指下极自由由十六点延至二十一点，至100°。[完整接收回执](../results/source_receipts/contact_220_two_measured_compliant_load_extensions_4f20805d.json)、[23个完整原文件及SHA](../parameters/contact_220_two_measured_compliant_load_extensions_4f20805d.json)与[接收脚本](../scripts/receive_contact_220_two_measured_compliant_load_extensions_4f20805d.mjs)逐节点绑定真实前驱、控制、639维壳场、指位移与G5原梯度。根会话逐字重放所得23233字节/SHA-256 `8dc54d366821d5707ba2adda36b48b8ef6ace7cb2939b46e5f00f8bc99ff8faf`，未新增积分或平衡解。

.2 mm同步去55°每指.3715658275 N，合矩.007202200824 N·m。.8 mm下极自由80°/85°/90°/95°/100°的上极矩分别+.2108207041/+.1177509090/+8.657861862e−8/−.1177507164/−.2108201378 N·m；90°幅比.1104080583，每指9.9862794475 N。这是5°实测去程，不是细步跳变判定或完整往返圈。普通控制点没有虚构谱。独立双源读数覆盖各文件实际列明的节点，不向其他节点传播通过标记。

正式16工况聚合仍159点。运行中的另一纯读任务须先接回49个旧实控，其151点基表会变200；与第219批已接八点合208，再与上述第220批八点按真实前驱并集，才可记216。目前不得提前改写该聚合数。

60°、h=.0019089911941051888 mm的实中场和实鞍点已有两积分源的八约束消元读数：[十个原文件](../parameters/a60_filtered_chord_response_at_actual_middle_well_and_saddle_4f20805d.json)、[接收结果](../results/source_receipts/a60_filtered_chord_response_at_actual_middle_well_and_saddle_4f20805d.json)。两场放开原弦后的消元曲率绝对值约10⁻¹⁶，低于约6–7×10⁻¹²的稠密消元分辨尺度，G3/G5符号相反；因此不能据此判完整允许空间稳定或不稳定。原幅值方向响应保留，原同支仿射势垒5.611657811693938e−10 J仍按其明确范围使用。接收脚本只读原H/g，未重算材料积分。

## 继续的五项

| 任务 | 完整命令与参数入口 |
|---|---|
| `contact-H020-soft-sync-measured-55-and-next-field-to-first-return` | [`contact_H020_soft_sync_220_actual_first_return_4f20805d_job.json`](../parameters/contact_H020_soft_sync_220_actual_first_return_4f20805d_job.json) |
| `contact-H080-soft-free-measured-100-and-next-field-to-first-return` | [`contact_H080_soft_free_220_actual_first_return_4f20805d_job.json`](../parameters/contact_H080_soft_free_220_actual_first_return_4f20805d_job.json) |
| `contact-H040-soft-free270-2435-continue-measured-8192-source-tiles` | [`contact_H040_soft_free_measured_8192_partial_from_219_4f20805d_job.json`](../parameters/contact_H040_soft_free_measured_8192_partial_from_219_4f20805d_job.json) |
| `a30-K81-M11-connected-well-and-saddle-from-measured-coordinate-frame` | [`fold_a30_K81_M11_connected_roots_with_the_measured_retained_coordinates_4f20805d_job.json`](../parameters/fold_a30_K81_M11_connected_roots_with_the_measured_retained_coordinates_4f20805d_job.json) |
| `D150-actual-0-and-90-half-fields-with-registered-source-and-natural-matrix-rows` | [`D150_actual_half_material_native_axes_and_two_original_source_rules_4f20805d_job.json`](../parameters/D150_actual_half_material_native_axes_and_two_original_source_rules_4f20805d_job.json) |

两个软指主圈从各自最后已受理节点及已保存的下一候选场继续。只恢复属于同一场与原积分规则的真实梯度/选中材料矩阵；上一步矩阵仅作搜索预条件，新的接触控制重新装配，不把旧矩阵当成当前刚度。原登记的独立源与收敛条件保持。小的调用耗时记录保留，改善复用不新加物理验收门。

.4 mm软指自由270°的独立8192角点积分恢复第219批实际150343字节ZIP `15958785494`，SHA-256 `4b33ba062fc230671ad58c9e5a43397352a106a51a82f4abddb208c4517db78a`；原4096场及已完成G3读数保留，8192块游标从原元数据读取，不猜进度。

30°M11旧任务在天然场报告“Lost original allowed coordinates”，尚无新平衡场或新源块。原M11实存矩阵首4648列在保留4656坐标内正是原测量所用M9坐标，新增972行精确为零。恢复这个实存坐标块，保留本次重建指纹，并按原天然矩阵白化、八物理约束和四个原井/鞍源签名核对后继续原两根。h=.00365 mm、K81及原材料规则不变；不把坐标恢复写成M11势垒已收敛。

D150/.6 mm的0°/90°半幅旧任务在完整天然矩阵建成后、变形材料积分之前停止。接续复用原参考场，将旧合并身份检查展开为实际几何、39列、六刚体行、六射流、积分节点/权和原天然HVP的分别比较。只有原始数值轴表示变化且原2e−8天然作用量检查通过时才使用现物理表示；任何实际物理差异仍明确停止。原已完成参考工作不重算。

## 第228批入口修复与实际新运行

第228批报告已在 `e97fb08dfdf07bb8270d528da8138f9e9b501297` 公开。其run47583914554只在plan拒绝两个81/82字符名称，八项物理任务均未开始。更正提交 `ac3e4b463056e566170bf967a5deaec2b17ed9b3` 仅缩短名称，八脚本与argv完全相同，实际新run为 **47584571911（工作流第229次）**，plan已成功，八项数值任务已创建。该批的49载荷纯读和H6材料续算继续独立运行。本批不重复派发它们。[入口错误原据](batch228_planner_case_name_correction_4f20805d.md)。

按各单作业JSON的 `script` 与 `args` 重现；占位符 `{task}` 为本工程目录，`{cache}` 为四个SHA核验来源的缓存，`{grid}` 为工作网格目录，`{out}` 为独立输出目录。沿用[复现总入口](../REPRODUCE.md)的环境与原来源恢复。只提交小文本及PNG；原数组以登记run、ZIP及成员哈希恢复。所有新文字均低于100000字节，不提交PDF或大数组。
