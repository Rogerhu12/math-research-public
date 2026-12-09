# q151 工程复现入口

会话 Mech-q151-4f20805d-20261202。[截至538完整复现说明](https://github.com/Rogerhu12/math-research-public/blob/91a3cab40fd2d3cf227bf600288fec8d2c89a977/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)（5533 B，SHA256 `e605225182913f737e0bd142342fee233778cdcbdf9020b588e9f95003c801fa`）；含截至532及更早的原命令、来源、环境和哈希。[报告](REPORT.md) · [缺口](notes/global_4f20805d/GAPS.md) · [当前运行](HANDOFF.md)。

## 原模型与接受条件

沿用H150/D150、PA12 E=1300 MPa、ν=.38和几何非线性/材料线弹性Koiter；原驻定2e−5及相邻2%门槛保持。每个物理计划绑定真实脚本、参数、run/job/source与归档三签，未发生的执行/归档留空。大数组只在运行归档，Git为生成代码、参数、小JSON/CSV/PNG；不提交PDF。

## 539保留的实际输入

539的 `parameters/extension_jobs_4f20805d.json` 只有H040软270°六步/1555块续算。入口仍 `scripts/contact_H040_soft_free270_fine_gram_with_the_exact_embedded_K20_parent_4f20805d.py` /476b0b40…；job为 `parameters/H040_soft_free270_continue_6_steps_and_1555_tiles_with_fixed_K20_ancestry_4f20805d_job.json`。命令中的outer、transport、inner逐级SHA绑定，原4 rings、270 min、0 cache保持。未来pure模板保存，但actual execution/archive均为null。

actual/restore直接来自538原字节交付目录 `results/runs/48239841748/extension-1-receive-H040-soft270-pure-JSON-from-original-532-archive/output/original_532_reader/`。该目录的三个H040_original_radial_and_angular_archive附件与原consumer记录完全相符，继续同目录解引用。真正数值来源是516物理ZIP，原纯读是532；538只是交付，不是重算。不要改变这三者的来源角色。

H080软同步657当前实际文件在537的 `extension-1-read-H080-soft-sync90-657-after-the-518-signed-geometry-continuation/output/`，actual45323 B/2fd09b9a…、restore2174 B/b5eb472f…。42步仍未驻，共同中面尚空。H060仅完成K12输入：同537诊断输出的index11370 B/4630c78b…，余八级未完成，不可绑定F51。

## 历史源码和过程文件

执行前现有Step6按 `parameters/registered_historical_reception_source_locations_4f20805d.json` 恢复322历史源码原文；恢复器 `scripts/restore_registered_historical_reception_sources_4f20805d.py` 校验原字节/SHA/blob与定位三签，索引保持定位版本。注册表99409 B/07e6c4af…、恢复器5116 B/762dce35…，具体完整签名见固定复现说明。

15份历史行政notes的短JSON只含固定原件位置和三签；完整原件仍在固定91a3cab40fd2d3cf227bf600288fec8d2c89a977的同一路径。需要历史审阅时读取该固定原文并核bytes/SHA/blob。此处理不涉及原数值输入；H020_524真实执行输入明确排除。其完整科学来源与原数值契约保持。

两库规则任务仍做实际部分克隆及main pull，每次核根README、有变才读差异；不更改课题README、QUEUE或研究会话。令牌只在原生CLI环境使用，不进入源码/提交。GitHub限流时统一退避，数据保留在原归档/固定Git，恢复后续算。

## 本批540的准确入口

当前master含四项job，完整参数/SHA、对应原作业和静态核验见 `notes/batch540_registered_continuations_and_original_input_recovery_4f20805d.json`：H040返105°唯一完整行锚修复、H060已真K12后原K16顺序、265°原522档纯读、275°原537失败pure JSON交付。每个job的args可按原workflow替换{task}/{cache}/{grid}/{out}执行；future pure模板的实际新run/archive留空。

第一Step6新增 `scripts/restore_H080_soft_sync90_657_historical_semantic_pages_4f20805d.py`（6708 B/41279506…），按 `parameters/H080_soft_sync90_657_historical_semantic_page_locations_4f20805d.json`（4576 B/32f4d598…）还原旧516九页。完整原文固定Git、原/定位bytes/SHA/blob和原actual签名均在表中；只操作对应九条工作树路径，前后索引须相等。可单独执行恢复器的 `--verify-only`，或正常运行后使用旧消费者。当前537页面不在表中。

275纯交付准确CASE加入两个Step6的现有早退集合，其它CASE恢复顺序保持。交付仍核原run/job/source、步骤结论、ZIP三签和真实成员，不运行原pure或物理求解。R26实pull和规则记录见run48067951205的extension-26-rules-refresh；README无差异。

## 541的精确续算与纯读

541前三项：[参数与来源](notes/batch541_preserved_grip_work_and_total_gradient_continuations_4f20805d.json)保存各job完整路径/SHA。657真实原537 restore b5eb472f…绑定42步，旧i42继续；新近四个TOTAL梯度对仅产生未来提议，原能量验收及门槛保持。此独立producer的初始plan固定，后续恢复只在job的resume参数更新，不能换旧历史owner。native表只为新worker增加原始网格的同一保存入口。

265沿原f67dec31…worker，plan只换真实prior_receipt与continued；无cursor的当前五候选仍保留，由原Epoch.group处理，不能臆造已有积分进度。275新pure读取原519 ZIP16253125197/647335 B/85795675…；540是失败pure JSON的交付来源，不能代替物理归档。新reader严格核指定旧state的退休链，其它来源与缺失检查均沿原e5ef177e…。

旧487五页由scripts/restore_H080_soft_sync90_657_487_semantic_pages_4f20805d.py按parameters/H080_soft_sync90_657_487_semantic_page_locations_4f20805d.json在第一Step6恢复。表列固定Git完整原件及定位文件的bytes/SHA/blob；恢复只改工作树，前后索引须同。当前537页面不在表中。

第四项仅从R27真实小ZIP取回rules.json；参数receive_R27_rules_JSON_from_the_original_completed_pull_4f20805d.json逐项绑定真实run/job/attempt、步骤结论、ZIP三签，输出original_R27_reader/rules.json。两Step6只对此准确CASE早退，不影响275纯读或两物理续算。旧506三个actual已签侧页按parameters/H040_return105_506_semantic_record_locations_4f20805d.json在第一Step6恢复，helper及三签见本批记录。

## 542准确入口

当前master四项依次为pressure36原ZIP保全、275原成功pure JSON交付、H020原526档纯读、H060零嵌入原点检验。[逐文件签名](notes/batch542_same_point_gate_and_original_work_recovery_4f20805d.json)列全部参数/job。保全复用9303 B/3d259dea…及原transport/rate，只存Actions小NPZ、0积分/0平衡；确切CASE在两Step6早退。275输出original_541_reader内原actual/restore，519是物理来源、541是pure、542是交付。H020原pure不改，原manifest空时从真ZIP核origin/STOP/工作。

H060原F51目标是4197→4221；2.0489539%属于历史4185→4197。同点入口34748 B/652cc50e…从原4192/4436续244块，独立保存原checkpoint和其余51件；仅在零嵌入原x/d核保留壳/接触/primary TOTAL身份后复用原4197投影，新24真实方向单独计算TOTAL作用。原三源2e−5、96×512面网、共同G5中面2%门保持；不驻或身份不符则保存工作，不关闭原门。原grid_spec NPZ8963635 B已仅改为三个小于5 MB原字节容器，顺序恢复完整SHA再核shape/dtype/raw；另77件不变，pure实核78/78可恢复。原21个其它函数逐字保持，完整回读和独立静审通过，尚无数值执行结论。

未来pure模板实际执行字段保持null。原既有阈值、科学数据与REPORT保持；原worktree恢复不等于已实测索引前后。

## 543：275实际回执、原输入及规则

542提交6ecdd611fbb36966e5093adbae9280c346f83341（49件核验，B199778522 B），run48259074655。275原JSON已完整核回：actual42774 B/4689827e…、restore610 B/3ae54571…、delivery4829 B/438498a2…，固定7408acd8b3841f3d0d2fa35d022d2c733b9cfb32。原0→3两次受理已核，r=1.6036664459733398、每指9.466048343282141/9.46605237991903 N，膜/弯/总势.0040336942814406225/.08367582768076899/.17943833189434355 J。旧组4436块全，新五候选3616/4436，独立源/面网空，仍未驻。原actual/restore逐字补回真实541路径，原SHA和worker严格receipt_path检查保持；275新计划已备，但依赖缺失原M20输入，未放master。265同样继续精确原输入恢复，不伪替A/W。

pressure36保全148148113902全部成功，原ZIP1033268 B/230a0383…逐字往返，新ZIP16262043092/1034344 B/f43c4519…，回执2209 B/7faecbae…。本批master仅R28原JSON交付和H6两原档保全；0新平衡。R28 job148147316609 Step7于08:14:26成功、10/11成功、12失败，原ZIP16262047796/1670 B/99f4b5be…待交付实际pull时间。

46闭合旧reader完整固定530保留，表192→238、原192不变，helper仅两常量，净减370709 B。报告仅更新275两数；共享其它三工况和657不变，原前60820/尾4754 B及25图保持。H2 pure148148113835、H6同点148148113948已在542建立；五原物理继续。[完整来源](notes/batch543_original_275_readback_and_preserved_reference_inputs_4f20805d.json)。

## 544：保全原M20输入

复用已实际成功的原字节保全器，保存同步M20原ZIP15826895782：107978860 B，SHA256 4c66f99aada874ccf75bb6bd895ed00cc28ded7141e9d67469945a1d414eafaa，原run47303600032/job144941003656/sourceca4a6f3813828663e9d7f92f3e84183d75e25095；官方到期2026-12-09T09:19:26Z。只核完整原ZIP并分27个小于5 MB的Actions容器，Git仅小JSON，0材料积分/0新平衡。原同步和自由M20的整H0登记raw相同，A/W不同；原数组实际恢复与分块核验前不把候选档标成整个缺档的替代。两Step6只对此确切CASE加早退，科学程序不改。

543的67件在08:25:55 UTC main提交前遇GitHub primary403；全部已签暂存于35946c7853b1eb32db8d23506f2b6d4401627927。退避期间本批参数由缓存完整文本离线重建，bytes/SHA/blob全匹配原审阅；恢复后按真实main重新合入，实际发布身份见[本批记录](notes/batch544_preserve_original_M20_before_expiry_4f20805d.json)。275准备job仍待原M20完整恢复，不重复旧失败；H2/H6及其余五个物理作业延续原运行。

## 545：原进度记录与实际保全输入

本批两个准确job在 parameters/extension_jobs_4f20805d.json。H060新入口 `scripts/measure_H060_F51_embedded_4197_forces_with_the_signed_material_cursor_4f20805d.py`（35091 B，e0be3618…）只修原输入读取：唯一含cursor的行先严格等于原三键签名加done=4192及原owner/payload，随后核实际文件；其余51行仍按原全行比较。原4192检查点另存，后续材料、零嵌入同场投影、原2e−5驻定和2%共同中面比较不变。原542尚未积分，不把其退出当作物理失败。未来pure模板的新run/job/archive/solver均为null，实际完成后再绑定。

H020使用原9381 B/6d95206a…交付器，绑定542成功pure原ZIP16262406852及原run/job/source和7/10/11/12结论。输出 `original_542_reader` 中每个原JSON，逐字保留；不运行原reader或重算526。两Step6只为此确切交付CASE增加早退，物理恢复顺序不改。

M20新保全档16262888201（108078409 B，dfefdabab23cd8a1c0ebf9ca0abb8e518e8f286a2c309ea8149698234cbb171a）含27个原字节容器。按固定c49bb2fc143d58549ac5507a3011659e987b3b0d的544保全回执11783 B/17b38113…核每个容器、uint8载荷、offset、count，再拼回原107978860 B/4c66f99a…ZIP。H060两原档保全回执4005 B/cadb2aaf…同样核源与往返；它们不是新的物理场。详细完整签名见[本批记录](notes/batch545_signed_material_cursor_and_original_H020_readback_4f20805d.json)。

545容量补充40个已闭合读回脚本，原238行不变，所有完整原文均在同一固定de90998d…路径；helper仅更新登记bytes/SHA。净减311110 B。未来275 pure `read_H080_soft_free275_retained_snapshot_generations_and_original_material_work_4f20805d.py` 只区分原current/previous两代合法退休；pointer写入次数是下界，不能当作全部Armijo接受步数。实际执行、档与solver字段仍空，原物理尚待原M20输入。

## 546：H020 原输出总预算

原9381 B/6d95206a…JSON交付器不变；新参数 `receive_H020_free295_original_542_all_JSON_with_recorded_publication_budget_4f20805d.json` 只把publication_budget_bytes从150000改为500000。原545日志在collect总量检查处失败，尚未发布任何原JSON；这不是原526物理或542纯读失败。每个原JSON仍须完整UTF8且<100000 B，原ZIP36480 B/fd05f2a0…身份保持。同一准确CASE已经在两个Step6早退，无须改恢复器。读回完成后再从实际原JSON决定后续物理输入。

另44源码位置按既有恢复机制加入，原278行及同一source de90998d…均不变，322行表99409 B<100000。完整原文由代理整读核三签，root重建所有定位并核原current Git元数据。未新增科学运行或接受门。

## 547准确入口

当前master四项：H020原11步和376材料块续算；M20同H0与A前六行的纯抽取；530 free50原档纯读；12phase及几何原ZIP保全。逐文件完整签名见[notes/batch547_eleven_step_contact_continuation_and_original_matrix_inputs_4f20805d.json](notes/batch547_eleven_step_contact_continuation_and_original_matrix_inputs_4f20805d.json)。H020仍318949d2…入口，仅三个已读来源对替换；546复制目录内原paired侧页与谱系证明同级，供原reader逐字展开。未来pure模板真实执行、档、solver均留null。

M20入口9e358ff1…通过原f691520e…materializer的四个原函数字节码载入544保全的107978860 B原ZIP，仅在独立命名空间绑定这个原件及其真实保全请求。24个H0原NPZ逐字保留，按原12个自由行块和whole raw核定；A取同步原矩阵前六行并核原自由A raw。此作业不构造自由W、不做材料积分或平衡，任何不符保留已核输出并明确停止。

H8free纯读使用原ed2ba867…，actual run48226643053/job148039945346/source de90998d…和ZIP16265935159的真实三签；物理TimeoutError不丢原工作。保全两原档沿9303 B/3d259dea…入口，全部原字节仅进Actions，Git只有小JSON。

## 548：47步的同场接续

[参数](parameters/contact_H080_fixed_free50_continue_47_accepted_steps_and_913_uniform_tiles_4f20805d.json)仅更新received、archive、expected_parent_execution、previous_outer_request。使用原f0bf2436…worker，已签当前场、旧方向、全部历史游标逐字保留；i47α1从913/2218继续。未来pure模板执行号、ZIP及结果保留null，待真正运行才填。[本轮完整来源](notes/batch548_actual_free50_47_steps_and_preserved_historical_dependencies_4f20805d.json)。

历史依赖第二页只改变存放方式：125原程序仍在固定de90998d5c5f67f8eaebc627ba095501d972a193，原bytes/SHA/blob与小位置记录逐项在表中。第一Step6于原精确早退后调用新helper恢复worktree，随后原读取顺序不变；不运行被恢复程序、不改索引或科学结果。H2过期原summary另按原JSON签名恢复，不把其当成旧ZIP。

## 549：原输入的单成员恢复与未驻场的新方向

[H020实际参数](parameters/contact_H020_soft_free295_measured_total_secants_from_eleven_steps_and_original_839_summary_4f20805d.json)继承原11步接收文本和原父读取器；实际新入口08a6fea4…仅在原数学执行上下文增加已签原summary视图，并保留已审TOTAL割线逻辑。单成员恢复不改变canonical archive模块或native别名。[恢复与方向说明](notes/H020_original_839_summary_access_and_measured_total_secants_4f20805d.md)。未来纯读模板只填实际参数和job，执行号、归档与solver状态留null。

[同步回程原532纯读](parameters/read_H080_fixed_sync_return310_actual_532_native_cycle_continuation_4f20805d.json)使用run48231524558/job148056342223/source a4460e23d04dd6bca90cb9c297e4860c256e104f及原真实4254541 B归档。没有从失败状态推定任何新平衡。

[H8新坐标与原尺度推导](notes/H080_same_physical_space_and_original_residual_scale_4f20805d.md)和16688 B/9faa37ee…模块已静审并整文回读，记录所有数值余量而不称证明；独立源保留G5/4096、G3/4096、G5/8192。[完整签名](notes/batch549_original_H020_summary_and_total_secants_with_sync310_readback_4f20805d.json)。

## 550：两个邻点的明确新坐标世代

实际参数为[265°](parameters/contact_H080_soft_free265_from_retained_field_in_explicit_physical_coordinates_4f20805d.json)与[275°](parameters/contact_H080_soft_free275_from_retained_field_in_explicit_physical_coordinates_4f20805d.json)，除degree、current、field archive和对应固定来源外逐字相同，共用94635f17…物理入口。主源及两个独立源不变。原父梯度直接bind，开始点不新积材料；此后的每块配对工作、已接受场和新方向保存于独立coordinates/search/verification空间。

[原有限输入清单](notes/H080_3027_finite_physical_input_inventory_after_M20_A_H0_recovery_4f20805d.json)保存原ZIP、每个必要小成员及raw身份；base A/H0取547实际复制，12phase与geometry取547真实备份，pressure36取543真实备份。每个原件恢复后再核整ZIP并按4 MB容器保留在Actions中，Git只有小记录。14,000 MiB是磁盘缓存上限并留2 GiB磁盘余量，非内存额度。

[原尺度推导](notes/H080_same_physical_space_and_original_residual_scale_4f20805d.md)对应当前17102 B/218629f9…实现；unsupported仍允许优化但不放行。measurement完成、三源驻定、非零比较2%与全案结论分列，全案状态保持null，待实际联合读回才填。[本轮签名](notes/batch550_H080_two_neighbours_in_the_same_physical_space_4f20805d.json)。
