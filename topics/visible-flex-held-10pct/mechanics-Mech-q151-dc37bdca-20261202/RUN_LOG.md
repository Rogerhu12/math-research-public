# q151 力学计算记录

会话 Mech-q151-4f20805d-20261202。[截至567完整原文](https://github.com/Rogerhu12/math-research-public/blob/b2de4ee934ef1b396ce9af4a441f14d77777f278/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md)（18615 B，SHA256 `9a0cb46338873c2a71742f06ba28aef4d608d8ab8611dfd95036c97dcd832bc1`，Git blob `983b928abbbbe31095b17711731a3b3fc19f46f9`）保留全部较早记录与固定来源入口。当前工程模型、已接受数值和原验收见[REPORT](REPORT.md)，剩余计算见[HANDOFF](HANDOFF.md)与[GAPS](notes/global_4f20805d/GAPS.md)。

## 565 — 恢复中断的H060，保留未绑定配对功实现

561 H060 job148338711291的Step7自13:52:43至14:22:29 UTC标cancelled，归档/签名/提交均skipped，官方本run artifacts=0；不能推断H0完成程度或新物理值。原workflow17483 B/f355044e…规定job350分钟、Step7 310分钟，fail-fast=false且无concurrency/cancel组；本次29分46秒未触及这些时限，原因未确认。14:34:14仅一次原job重派被服务端以“The workflow run containing this job is already running”拒绝。H4同run仍计算。本批因此只复制原561 H6 job/script/plan/全部参数到新run，原545完整场、4436块及78输入保持；不重派H4，不修改模型或门。

原自然H0在84批径向环全部累加及末sym后，才分33个128行容器保存；这次没有上传，无法恢复未登记的新径向进度。重派若产出完整矩阵或正常Timeout档，原pure按实件回收，不能把无档的取消当作科学失败。实际新run/job待官方确认。

8c2c5240…未绑定helper20327 B同时保存：未来新trial才在原uniform和95正子域实际累积膜/弯两点功，组合uniform−原row0+正阶；补偿sum/error一直带到总功fsum，接触双移动中心与簧功各一次。原字段/规则/frame和两个端点均入owner，按tile/span原子保存，显式guard。root与447静审通过，未Python或数值执行；它不选择source/seed/frame，不执行接受，不改旧E/g或旧决定。

R37原JSON已实际收到：公开/私有pull14:21:35.363432/14:21:39.965420 UTC，三README未变；下一15:01:35.363请求、15:21:35.363期限。原生14:32:33仍在pwd前不可用，下一15:04:33。563正矩形作业Step7自14:18:29，14:25仍运行，下一14:40；557两案14:10仍运行。[565来源](https://github.com/Rogerhu12/math-research-public/blob/e18d4feb4f91d48ec0f610c04135b811dcf71658/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch565_restart_interrupted_H060_and_preserve_unbound_paired_work_4f20805d.json)。

## 566 — H080自由50°的原归档纯读

548/run48273504952/job148197242752物理Step7于14:28:18 UTC结束为failure，上传Step10成功，正式ZIP16294886282为17341725 B/1a941471…。小回执提交Step12失败，实际停止原因、新受理步及积分游标尚未读回；原47步/913块仍为有效记录。本批只把原ed2ba867…pure模板的execution/archive绑定这份真实档，其他producer、request、reader与baseline引用逐对象不变，未重跑物理计算。

565中断H6的同合同新任务已实际建立：source5547ff83…、run48325872868/job148380780371，Step5于14:37:04成功并进入恢复；原取消无档、不推断原因。H2在14:36:28仍计算，550两邻点14:38:08仍计算，563同点16/32在14:40:16仍计算。原运行继续，各自按实际归档续接。参数、原档完整身份及当前监控见[566来源](https://github.com/Rogerhu12/math-research-public/blob/e18d4feb4f91d48ec0f610c04135b811dcf71658/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch566_read_original_H080_free50_archive_4f20805d.json)。

## 567 — 两个H080软指邻点的实际存档

550/run48277348273的265°/275°已分别在14:45:39/14:50:24 UTC结束计算，原STOP均为保存实场和完成材料块后的TimeoutError；上传、哈希和小回执提交成功。正式ZIP分别16297421453/231248526 B/d30d3834…和16296538849/230814550 B/57470368…。原坐标支持JSON均supported=true，正下估.003960004814903454；这是原尺度的有限精度预算，不是已达到2e−5或严格证明。两当前指针index1及实际NPZ哈希已读，具体新场/配对功/材料游标等原pure确认。

本批两job只填原0e1350b2…reader模板的实际执行、归档、step和case；physical plan/job和所有科学引用不变。仍先保留旧265八步、275两受理及604整圈载荷，不能用尚未核完的邻点改峰值。完整六原JSON和归档身份见[567来源](https://github.com/Rogerhu12/math-research-public/blob/e18d4feb4f91d48ec0f610c04135b811dcf71658/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch567_read_actual_H080_two_neighbour_archives_4f20805d.json)。

## 568 — 同一657实场的16/32源已回收

563/run48319388235/job148357542866所有步骤成功；原11344 B/2a7511ad…结果确认仍是48步x5852964f…/d53eb2f…，原740工作保持，未产生新平衡。当前uniform2218与旧95矩形基线复用，新的16/32仅同95正子域。r16=.641802466958659、r32=.6434512092233717，整投影差.001648742264712788；对旧8阶差分别.006932954013273207/.005284211748560419，均未达原2e−5。16/32总势.19070503914400053/.190705039143869 J，微小标量差不是配对功或平衡证据。

原H650的2107 B观察成功，只是保存的壳提议矩阵；对角.9527216851814395–2.5444973360113874、最大绝对行和2.570848074581334，不等同当前耦合H。2060 B试步代数观察如实为available=false：命名payload被读取器按列表比较，尚无实际Δx/W抵消数值。只修这段读取，原list材料校验与16/32数据保持，后续不重积这些源。[同点实读来源](results/source_receipts/H080_sync657_same_48_steps_positive16_32_568_4f20805d.json)。

R38实际公开/私有pull15:01:46.458134/15:01:53.117859 UTC，三README未变。原生15:04:50启动前仍不可用，Actions继续。工程树接近原上限：五旧行政JSON保留固定567原文，原151登记不变，仅追加五名及指定原来源，净减80175 B；旧日志/复现原文亦保留固定入口。科学actual/restore与新16/32正文保持。[568完整记录](https://github.com/Rogerhu12/math-research-public/blob/e18d4feb4f91d48ec0f610c04135b811dcf71658/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch568_actual_positive_sources_and_preserved_historical_records_4f20805d.json)。

## 569 — 三个实际续算场与保存数组诊断

566原pure核H080固定/自由50°为53接受步，旧47前缀逐项同；r8=.00006187958955081354、r4=.00006187958965513922，仍未达2e−5。每指13.062899438256956/13.062929539913217 N，上矩+.40694074100172073 N·m；当前i53 α1保存288/2218。19个recent TOTAL模型只在原完整读回和548档中，本批观察器读取原scale/R/unscaled_norm、真实decision与ULP，不重跑原pure、积分或平衡；普通势能相减不冒称配对功。现有条件分支不扩张半径，实际是否截短等原scale读回。

567两个原pure成功：265°和275°各接受一个新Q坐标步，rQ分别.061816490442229144/7.358165477687603；原尺度有限精度上估.19854831702786882/10.01777103593357，不能写成旧W实测余力。真实配对功分别−9.220221243093093e−7/−.015331315221381848 Nmm。两案尚未过原驻定、源、面及邻点门，604整圈峰不变。本批仅把原550合同continued接真实restore，续已存i1 α[1,.5]的1962/4436与1567/4436功块。

551 H020物理Step7于15:11:10 UTC标failure，10/11成功，12失败；正式ZIP16300292164为3147167 B/57366129…已实核。569原纯读模板只填真实execution/archive/step，original_manifest仍null，不猜新步数或停止原因。

657诊断79a3df06…只克隆原读取函数修named payload，保存实际657×650 W及原最后三列；16/32直接读563已完成数组。原740副本放grid，避免重复发布历史正文；原自然frame/材料缺件即失败，不补算或改源。全部原2e−5/2%不变，本地执行器不可用，仅源码和合同静审。[实际场来源](results/source_receipts/held_fields_after_566_567_4f20805d.json)与[569完整记录](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch569_actual_held_fields_and_registered_readonly_diagnostics_4f20805d.json)。

## 570 — 修正原任务名长度合同

569已推c13ed843…，但实际run48339288493的plan job148428922008在15:40:34 UTC读取清单时失败，matrix job148429045987为skipped；五个数值任务均未开始。完整原workflow17483 B/f355044e…规定CASE为[a-zA-Z0-9][a-zA-Z0-9_-]{0,79}，本次两个新邻点名各87字符。570将它们缩为59字符，只改两个job的name及两个future模板内对应job SHA；原worker、plan、CLI、材料块和所有物理数不变。五名、script和args现按原plan全部逐项核对；max-parallel=4允许第五项排队，并无四任务清单上限。三个只读job排前便于先收到诊断，不重派仍在算的旧工况。[完整记录](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch570_original_case_name_contract_and_unchanged_numerical_jobs_4f20805d.json)。

## 571 — 固定历史正文并保留恢复入口

八份558/560/563–568批次行政JSON的120833 B完整原文固定e18d4feb…，当前以精确位置/bytes/SHA256/blob代替；第三页156→164，旧156项、默认来源及旧八个单件来源不变。新表52063 B/30ee3f77…与helper15968 B/23dc3fde…，helper仅两常量和八个明确文件名变化，逆改逐字等原15315 B/42ae00cf…。10件净减112595 B，当前科学actual/restore、物理参数和主清单均不变。当前文档引用已改到固定完整原文。[571记录](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch571_exact_historical_administrative_records_and_rules_R39_4f20805d.json)。

R39实际公开/私有pull15:42:27.030854/15:42:31.199279 UTC，三README未变；下一16:22:27.030请求，16:42:27.030期限。原生15:37:23仍在命令前不可用，Actions续算。

## 572 — 原样接收已完成模型观察并保留历史收据

570/run48340078746/job148431907596的模型纯读Step7在15:45:00–15:45:03 UTC成功，10/11成功、12失败；官方ZIP16304050472为14307 B/788db96d…。本批直接用原6d95206a…接收器复制原JSON，仍按原7/10/11/12实际结论与ZIP SHA校验；不重做19模型统计、原ed2读回或材料积分。输出预算110000 B、单件原JSON仍小于100000 B。具体scale/半径数值待真实正文，不由脚本成功推断。

另15份历史根级contact收据427351 B完整固定dd403dbb…，新位置7521 B；第三页164→179，旧164行和全部来源保持。17件净减414133 B，helper只两表常量和15个明确basename，逆改逐字等原15968 B/23dc3fde…。保留原unfinished/prefix历史标记，当前活动场actual/restore与物理参数不变。当前五文档无这15个名字的直接链接，既有恢复流程继续取完整原件。[逐件来源与接收合同](https://github.com/Rogerhu12/math-research-public/blob/39705b0648ab17787ec0a16c040f4354faf7e513/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch572_receive_original_model_JSON_and_preserve_historical_contact_receipts_4f20805d.json)。

15:52工具运行时重置后，由固定29260934…原helper包恢复，重新核已推571正文、R39实际规则及所有待交文件。未产生新的科学计算或丢弃已存工作；570其它四项继续按原提交运行。

## 573 — 已存模型的实际缩放与两项续算

572原JSON交付已实收：57468 B/5fc21814…，19个原TOTAL方向全部被半径8.33952858e−7截短；18个已完成方向均接受α1却保持该半径。普通势能下降655–1086个父势能ULP，下降/逆BFGS预测为.936844–1.024326；这些不是配对功或全部积分误差界。新外层保留i53及288/2218块，i≥54的TOTAL接受更新恢复原条件扩张；i54仍用旧半径，最早i55才可能用扩大半径。原proposal、退化fallback、Armijo和验收不变，真实外层与旧proposal来源分别标明。CSV由原JSON导出，V8纯函数结果逐字同；完整Node文件CLI未在本地运行。

H2实际12步、r=.00020966231368585927仍未驻；i12两候选α1/.5已积1896/2218，余322，原worker继续270分钟。570两邻点在原search的保存/实时physical_total、travel_total及势能精确一致检查处停止，未接受新步；原1步与1962/1567功块保持。错误不作力学解释，下一步只读比较同点数组。[模型来源](results/source_receipts/H080_free50_models_573_4f20805d.json)；[实场/错误](results/source_receipts/H020_twelve_steps_and_H080_neighbor_restore_failures_573_4f20805d.json)。

573只派两项已核续算；H6自然H0分阶段与657确切geometry原件恢复另批。无本地执行证据，实际Actions结果分别回读后再判断。

## 574 — 原自然矩阵分阶段与同点复读诊断

H6完整4221作业两次平台停止都未留下新H0证据。新20分钟阶段先复用545完整4436材料块和原物理输入，按原d80ad每两个meridian、Cm后Cb、各H+=A.T@A的84批顺序累加；只在整批后检查软预算，每八批/退出存未对称累加矩阵，33个128行块先写，再原子换index，最后删上一已提交代。完成84批才作原(H+H.T)/2。只读工核真实ZIP/生产者、全行及原H0对照；尚无阶段实际结果，不把源码审核算作数值验证。未来完整矩阵接回原4221求解，不重算已接受的材料场。

657原诊断停在geometry15857421710取件。原86712983 B/fdad838b…已保全在16265678089；574窄物化到原调用路径，04032/dfcb的ZIP/member/raw校验原样保留，之后原79a3读已存16/32、完整W与740字段，0新积分。公共native仅追加实际薄入口一行，旧13行保持。

两邻点新只读入口从原570请求恢复550保存的1步、试点和工作块到grid；同一x,d绑定原shell导数，活contact连续测两次，分别保存saved/live/repeat力向量与原三项精确检查结果。search不调用，traversals要求0，原search文件前后全签同，20分钟只观测预算；不替换梯度或放宽任何物理门。

41历史根收据1013655 B原文固定dd403dbb…，当前定位20576 B；第三页179→220，旧179行和全部来源保持，helper仅41名及两常量变化，逆改逐字等原8826…。43件净减977467 B，根核全部新整件、原当前metadata和19当前文档/源的直接引用（0）；这不是全动态依赖证明。原未完/前缀状态保持，当前actual/restore不动。[完整574合同](https://github.com/Rogerhu12/math-research-public/blob/39705b0648ab17787ec0a16c040f4354faf7e513/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch574_ordered_natural_tangent_and_exact_same_point_diagnostics_4f20805d.json)。

R40实际公开/私有pull16:23:52.072907/16:23:59.249864 UTC，三README未变；下一17:03:52.072请求、17:23:52.072期限。573已推ca0ebbf1…，非快进一次后按新main重建成功；run48348392794的H2/H8均已进入恢复步骤，无新物理结果。

## 575 — 完整原自然矩阵接回模板

已准备薄frame适配器：只有target_M28_H0从实际完整84/84阶段的final_matrix取得，逐字复制原33个NPZ及完整INDEX，构造原rows六项索引后仍由原rows核全矩阵。其它rows和原physical_frame沿用；原H0全矩阵/逐块差异、Gamma1024和驻定/空间门原样保留，不因尚未获得原高列而声明匹配。模板completed_natural_stage=null，无绑定job、无新计算。真实完成档与pure核验到达后再填来源；已存阶段或材料块不回算。

根已整读适配器、模板、原c1f3物理框架和afa8入口，核两实际调用点与128行索引合同；这仍是静审。主清单不变；原workflow只监听该清单路径，本次不重派574。 [完整来源](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch575_completed_original_natural_matrix_delivery_template_4f20805d.json)。

## 576 — Free50原几何恢复与六组方位合图

573 free50实际Step7 16:44:53–16:45:38失败，10/11/12成功。6299 B/7f20786a…原STOP指向旧parent/material/15857421710取件；2771 B/770c1ed0…run记录只有8个输入/标记/STOP输出，没有新场或材料块。这不是半径规则的力学结果。原87 MB geometry已在547保全；只给03f8对应native行追加精确capture。Step5有token时先准备真backup16265678089；Step6无token先核同容器全bytes/SHA，再由已有b8fb/d1c3及原loader复原原路径。其余13行和全部原native字段保持；helper逆删61新增行并还原REQUEST SHA逐字同原。03f8 worker、8e79 plan、14fb job完全不变，从原548的53步/i53/288块重新接入。

另六组145点原CSV已逐份登记，合图仅抄原C/C0和C0、加载/返回节点，共870控，输出1个六面板PNG及6个小CSV（预计合46806 B）。原单图和所有源/角步/空间精度限定保持。8个完整Git输入均与登记bytes/blob同，新脚本仅标准库和matplotlib，因此两恢复器只对这一明确绘图CASE提前返回；物理作业仍走原恢复。尚无新PNG或收敛结果。

H2静态性能查未找到有计时证据的主瓶颈；当前显式cache=0、空支撑局部窗已跳过。未据壁钟推单tile速度或修改计算设置。[真实失败与576合同](https://github.com/Rogerhu12/math-research-public/blob/39705b0648ab17787ec0a16c040f4354faf7e513/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch576_exact_original_capture_input_and_six_complete_phase_histories_4f20805d.json)。

## 577 — 完成自然矩阵的独立读回与保留诊断数组

574 H6实际Step7为16:51:52–16:54:03 UTC成功，原INDEX（28830 B/b059b2b3…）记录84/84批、33个未对称块及33个final块，完整H0 raw为0067751b…；原历史整矩阵及33块均未逐位匹配。这个区别保留：本次同一原公式的矩阵可以作新搜索的参考矩阵，但不能将其哈希冒作旧度量。577仅绑定已有121f纯读到正式261627793 B/256af206…归档，逐个核66块、原末次对称化和545的4436既成材料块；不再组装H0，不积分当前场。575完整矩阵接口待真实pure完成后绑定。旧108真列可否定驻定，但单凭它们与Γ1024不能认证未知旧bulk列。

574两邻角只读作业都在result写JSON时发生NumPy布尔类型序列化错误；原17数组NPZ已经写出，原search文件前后签名检查也先完成。下一步只读这两个238 KB归档，检查saved/live/repeat力与和式。活能量标量未落入NPZ，不从梯度补造能差；当前仍各1个接受步，1962/1567材料功块保持，原驻定和2%门不变。

657实际读回完成，全部740旧件保持、0新积分。完整W的末三列强烈放大允许坐标到壳系数的映射；i43受理步的系数差范数为1.4384587127243235e−10，不能用α乘允许坐标范数代替，更不能当作已采样材料点位移。rect32壳投影649分量约−380.588，其绝对乘积和/点积仅约1.001，未见该最终点积内部巨大抵消的证据。后续新32阶真实配对功epoch仍在源码审查；原48步、i48旧工作和验收均保持，尚无新物理结果。

四份572/573/574/576行政原文88012 B完整固定39705，当前四位置2147 B；第三页220→224，旧220项及全部原来源不变，helper逆删四名和还原两常量逐字同，六件净减83680 B。当前文档指向完整固定原文。此次只对23份缓存脚本做直接文件名扫描（0命中），并非全动态依赖证明。[577完整记录](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch577_completed_natural_matrix_readback_and_saved_diagnostic_vectors_4f20805d.json)。

576合图已实际完成：job148494178246的Step7于17:06:34–17:06:36 UTC成功，PNG238729 B/7224494a…、6份小CSV共46806 B、sources4748 B/da9d1af6…。六CSV已整件核SHA/blob与每组145行0→180→0顺序；只绘原C/C₀，0新平衡或积分。已补入[完整往返曲线](notes/actual_phase_history_figures_4f20805d.md#完整往返曲线)。

576 free50已越过geometry15857421710恢复，实际在下一原measured归档15868566190取件处停止；6283 B/79168dbb…原STOP保留。未将此次失败记为半径或力学结论，前一有效场仍为548的53步。下一步先核完整原parent输入链，再接续该场。

R41实读确认公开/私有pull17:06:08.433634/17:06:12.934278 UTC，三README未变；下一17:46:08.433请求、18:06:08.433期限。GitHub读取额度17:31:22恢复；577自然INDEX已由根完整再核，逐块数值读取仍交本批pure。

577实际清单同时包含上述两邻角纯读与557两原物理场的纯读，共五job。557 H8同步Step7在17:25:06退出，ZIP4681559 B/ee3e600f…；H4软指在17:26:08退出，ZIP2263410 B/d4bd3c35…，Step12失败但正式数组档已上传。未猜新步数。新21130 B邻角reader已由根全文核对source绑定、17数组、原difference函数、纯标量JSON和缺失量边界，child独立审关键完整段；没有本地Python运行证据。

## 578 — 保留历史正文并接收两个实际读回

15份历史根级contact收据986819 B的完整原文已在固定39705/dd403核签保留，当前位置说明7410 B。第三页224→239；原224项、source及全部entry_sources不变，helper仅15个确切basename和两登记常量，逆改逐字还原原件。17件精确净减973934 B；当前科学actual/restore与主清单不变。[逐件来源及核验](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch578_historical_record_capacity_and_actual_H060_H080_readbacks_4f20805d.json)。

577实读H8固定同步返310°累计12个接受步，比557输入新增1步；r=6.922745806443195e−5，尚未达2e−5。每指13.27074136198/13.26561371739 N，上/下矩−.19891899426/−.20544546473 N·m；膜/弯能.00994027101858/.09246685127961 J。i12 α1已实际拒绝，α=.2959931973444518保存781/2218块；后续从该点续算，不重已存工作。

H6 pure实际15709 B/f51a130e…核84/84、全部66个累加/最终块及原末次对称化，0当前材料积分。新H0与旧矩阵的差异照实保留，旧尺度支持未凭此关闭。两邻点pure Step7/10/11成功、Step12失败，原数组观察已完成，下一仅接收小JSON。R42实际两仓pull17:50:52.368015/17:50:57.731848 UTC，三README未变；下一18:30:52.368请求、18:50:52.368期限。原生17:49:17仍在pwd前不可用，下一18:21:17；Actions继续。

## 579 — 从已核实存档继续两个物理场

主清单只列三项：原字节保全free50的K32/K36两真实归档；H8同步返310°从实核12步及i12短试步781/2218续原a85e/11c9数值入口；H6由原03f5适配器读取已核84批的33个final块，接回原afa8完整4221坐标松弛。H8仅actual parent与received登记改变；H6只将既有模板的completed_natural_stage填为真实pure/原档，4436已完成材料块不重积。两个物理工仍各270分钟原合同。

H6新H0不等同旧哈希，原c357尺度支持和2e−5/2%不改；这一批派算不等于科学门通过。K32/K36保全仅复制原ZIP字节、分块存Actions，数值数组不提交。现存H2/H4固定、H4软pure不重复派发。详细输入、真实存档身份及不变项见[579记录](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch579_continue_verified_H060_H080_fields_and_preserve_free50_inputs_4f20805d.json)。

## 580 — 原样接回两个已经成功的邻点JSON

577的265/275两pure均完成Step7/10/11，失败仅Step12；正式ZIP分别242760/242178 B，含已存NPZ。因此独立receiver仅将原6d952入口的ZIP读取上限100000改为500000，逆改源码逐字等原9381 B；每个JSON仍小于100000 B，逐字复制并记录其SHA，非JSON只列名。两个exact CASE分别在两个Step6输入恢复集合新增；逆删两行还原原完整文件，其余恢复和native预载不变。

本批两job不执行原c8c6读回器、不重放contact、不积材料、不求新平衡；活能量缺失仍保留null。579已实际建立run48371563198，原三个任务独立继续。[完整源、归档和实际步骤](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch580_receive_the_completed_H080_neighbour_force_JSON_4f20805d.json)。

## 581 — free50历史输入的明确替代读取

576缺失的原639测量档，当前后继真正需要其W/H0和六控制行；旧x/d只在sample摘要中使用。新窄读取从真实K32档按五个原coordinate_map取W633及H0，要求原raw逐位匹配；旧A不冒称找回，实际重装的六行与独立K32限制行及历史F范数差预算比较，仍用原2e−10与normalized AW<1e−7。当前K32/K36、1875/1869算子与53步/i53/288块全部原核验保留。旧端点/五梯度只保有签名来源，不造数组、不重算旧平衡。误差预算为有限精度一致性估计，不作严格区间证明。

原03f8外层只增加已签读取上下文；新参数逆改entry后SHA与原8e79完全同。native预载旧14行不变，新第15行仅worker身份不同。根与两名代理完成静审，实际恢复与新场待Actions；原驻定2e−5、相邻2%、未来半径i≥54条件和当前i53保护不变。

579的K32/K36保全在Step6数值诊断恢复处遇未分类Git失败，Step7未执行。此类保全只依赖原transport/rate/recover，两个Step6集合仅追加这一exact CASE；原1936/455保全合同及官方ZIP不变，重派原job。18:25主API限流后统一退避，先完成缓存审阅与待交内容。完整接口及实际失败见[581记录](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch581_free50_verified_K32_controls_and_original_input_preservation_4f20805d.json)。

18:31:17 UTC统一单次探测已恢复API；同秒只请求一次R43原规则job，返回成功，实际两仓pull尚待独立读回。581随即按最新main发布，未把请求回执当成规则已刷新。

## 582 — H4已存短试步接续与固定返程实读

577实读H4软指仍为7个已接受点：r=.23648004337323303，膜/弯能.0008604474959562877/.03666244632804343 J，含接触/弹簧总势.04239370465060644 J；未达驻定。i7 α1的2218块完成后已拒绝，α=.19274792305502755的1824/2218块保留，下一只接余394块及后续原搜索。三层参数仅替真实父档/actual/restore及下游请求签，原476b/184a、frame和7步历史不动。

561 H4固定返105°已结束，正式ZIP16318370861（7510876 B/988bad11…）已登记。本批原69a1 reader只读实际归档，收到结果前不猜新增步数或失败原因。580两邻点JSON已逐字回收；saved/live接触力最大绝对差分别4.440892098500626e−16、2.6645352591003757e−15，live重复5数组与6个力和式均相同。旧能量/投影/尺度比较仍null，不把诊断算作收敛。[完整来源](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch582_H040_verified_short_trial_continuation_and_original_return_readback_4f20805d.json)。

R43实际公开/私有pull18:32:08.077455/18:32:12.694084 UTC，三README未变；下一19:12:08.077请求、19:32:08.077期限。581原档保全已全步成功，尚待回执核验；579 H8同步Step7退出，具体STOP待读；H6仍在原Step7运行。

## 583 — 历史正文保留与真实输入备份

34份历史根收据原文1242379 B已整读登记于固定dd403；根另核固定版和582当前版全部68项bytes/blob，34份当前位置16861 B逐字核签。第三页239→273；旧239行、source及entry_sources原样，helper只加34个确切名与两表常量，两者逆改均逐字还原。36件精确净减1212978 B。44份当前文档/缓存源码直接文件名扫描无命中，范围限定，不作完整动态依赖证明；当前actual、restore和数值参数不动。[逐件来源](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch583_historical_capacity_and_verified_original_free50_input_preservation_4f20805d.json)。

581输入保全已实核：run48374987218/job148557290958回执10924 B/c3f1fc2f…，K32/K36原ZIP分别39173434/47574910 B，重建SHA均逐位同原；10/12个容器仅在Actions。正式备份16321070794（86827718 B/082c8213…），到期2026-12-14T18:32:59Z。0新材料积分、0平衡、0二进制Git写入。本批主清单与REPORT不变，不重派运行中的物理工。

## 584 — 657新32阶成对功与原普通M28输入

657保留原48接受点和全部740件，旧i48材料游标明确退役、不改源标签；初始16/32直接复用563真实积分。新32阶搜索采用原完整652接触/弹簧矩阵、已登记650壳近似及原2bc移位Newton；原48个SHELL割线仅作明确的近似初值，新SHELL与652维TOTAL史分开。原13步、姿态和Armijo保持，Armijo及自适应步长的能差项都用真实成对功；Neumaier补偿仅为有限精度累加项，不称误差界。原be5a/c2a3质量半径阈值保持，初始R=1e−8。新源驻定后才读原G3/G5和共同表面比较，整体通过仍待实测。

H6另建普通M24→M28自然矩阵：根核6b565原构造片段SHA161dbe62…；84批原Cm→Cb累加函数与574逐字同，33块IO仅换独立目录。574曾经chart/install把保全F27的weights和15额外列覆盖到base，这是真正参与自然tangent的输入差异；不能归因_geom类名，也未据此声称新矩阵必匹配旧H0。新计算逐项登记实际基、相位、自然几何、度量、权重及历史/574全矩阵和33块比较。原579搜索、545的4436块及c357旧尺度门保持。

根整读两组入口/纯读/参数，完成源码锚、原算法和绑定核验；没有本地Python执行证据。native表15→16，仅复制574真依赖并替新657worker身份，其余输入逐字同。两任务真实执行待Actions。[源码、三签及边界](notes/batch584_positive32_paired_coupled_search_and_original_plain_M28_inputs_4f20805d.json)。

## 585 — 原搜索的phase输入和同点恢复

H8同步回程310的579真实STOP定位到原15850530439 phase ZIP取件；不据此虚构HTTP原因。547已保存原707117 B/9c001870…字节，本次核实际回执和单容器，新增外层在原消费路径恢复它。原12接受点、i12短试781/2218、inner request及旧a85/ba974入口不动；新pure核实际phase交付。

两个H8软指邻角只对550已登记父态加恢复兼容边界。保留原方向、斜率、两试点和1962/1567材料块；两次实际重读须逐位重复，完整力向量偏差以580已测差和整体浮点尺度核验，不能称逐分量几个ULP。实际能量、Q投影与原尺度差另存，原Armijo和2e−5/2%保持。根整读16件并核原参数逆改、来源、原search/direction锚，独立审阅未发现阻塞。共享native表与Step6不改；三项真实执行仍待Actions。[585来源及逐项核验](notes/batch585_original_pending_H080_searches_with_preserved_phase_and_measured_parent_replay_4f20805d.json)。

19:06官方页：582 H4固定pure全部成功，软指Step7失败且10/11/12成功，正读实件；579 H6 Step7在19:03:19取消且10/11/12跳过，原因和保存情况未明，不推断新场。573 H2于19:03:13仍Step7。上述状态不构成新收敛结论。

## 586 — H4固定真实57步与原1114块续算

582原pure成功：固定回程57接受点、58方向，rect8/4余力0.003268881741/0.003272059374，仍不满足2e−5。膜/弯/总势能为0.000443548696325/0.042198319564450/0.042673402481482 J；两指2.845150216/2.845138875 N，上/下端矩−0.026534461720/−0.020687310845 N m，幅比1.147537867。i57原TOTAL方向R=5.317593517e−5，α1试点1114/2218；rect/decision未出，当前faces为空、邻源输出空，不能据能量稳定判驻定。真Timeout和保存来源完整。

新参数只改received/archive/expected_parent_execution/previous_readback，根逆改精确还原旧plan并核当前真实签；原cbd2/69a1、270/4/0、i51起半径策略全部保持。另保存已审8514 B计时helper，尚不接入本job、无实际计时。[586完整来源](notes/batch586_H040_actual_57_steps_and_preserved_1114_tile_trial_4f20805d.json)。

R44于19:12:15向原job148556662684请求成功，真实pull仍待回执。H4软指582真实STOP在原15858871922取件，具体恢复另核，不用旧JSON冒充丢失数组。


## 587 — 原历史记录的可逆容量整理

54份已完成行政/发布记录改为固定提交定位，完整正文仍在 `113e2681ce64965140ebb32643e57209ee2e246b`。原273行注册不动，两恢复器保留逐文件字节数、SHA256与Git blob核对；两组净回收分别190311和872252 B。本次无材料积分、无新平衡、无验收状态变更。R45双仓实际pull及多次本地公开仓重基均核得README未变。原生推送在多次非快进重基及磁盘清理后遇执行环境离线，核对远端未收到本批后改用普通整件UTF8接口接续。详见[587核对记录](notes/batch587_historical_receipt_capacity_and_current_engineering_handoff_4f20805d.json)。


## 588 — 原输入恢复后接续三个保留场

登记七个作业：先保全五份H4原ZIP，再接H4固定57步/1114块、H4软7步/1824块、H8返310°12步/781块；另外纯读H6原自然矩阵，并从真实657×650 W提取两个已签旧子块。H4固定的87件原数组及真实coarse五梯度已在原父入口验过；H4软仍须实际复原12相位列并核原签。H8仅恢复缺失geometry原ZIP，旧16预载行、物理worker/plan/job不变。H6旧矩阵差异仍未关闭。所有物理门保持，取件/编译不等于收敛；实际run/job待回执。[588来源与边界](notes/batch588_restore_original_H040_H080_inputs_and_continue_retained_work_4f20805d.json)。

## 589 — 原输入可用性、实际 H2 新点与有界自然参考恢复（UTC 2026-12-09）

- 573 实际超时保全，新增第13接受点，r=2.085956022992736e−4仍未过2e−5；登记真实原档及既有纯读。588 W627/W639已核原raw，H6完整自然矩阵仍不等历史raw。
- 固定五份588原ZIP备份、补三份细指/权重/罚256来源保全；H8原627→639自然输入检查和H6四profile检查均有时限，不重算接受场。原门不变，详见[589](notes/batch589_original_input_availability_and_bounded_reference_recovery_4f20805d.json)。
- R47实际双仓pull完成、README无差；终端重置后部分重克隆并恢复原生公开仓pull。后续回读实际四任务输出并接原未决工作，不能以输入恢复或作业成功替代收敛。

## 590 — 实际589回读、H2第13步继续与报告同步

589 H2纯读确认13步及原432/2218块，r=.0002085956022992736仍未驻；590只改实际回执和父reader参数，原方向、已算块及270/4/0保持。H6四profile全在A raw处未命中，均未调用H0；H8实际627 A/H0不同旧raw，在639前停止。H4三原ZIP逐字保全通过，W物化库只登记原数组读取，不供应假A/H0。

REPORT同步H2/H4固定同步/H8固定同步的13/57/12步实场、力矩及原来源；均未改为驻定，原接受结果、25图和后会话段保持。16旧发布记录归档净减328567 B，恢复器仅增加表注册。R48双仓pull及22:07公开仓原生pull核README无差；终端离线后按第17条继续小文本发布。[590全部来源和签名](notes/batch590_actual_H020_continuation_reference_diagnostics_and_report_fields_4f20805d.json)。

## 592 — 真实W657独立续算入口与H6原作业重试

592直接绑定588保存的完整W657及原84件物理列，原48接受步、740件与16/32同点壳能量/梯度直接复用；自然H0明确null，现场七个姿态行独立登记。650 proposal及48条SHELL割线只作近似方向模型，原两点功、Armijo与2e−5/2%验收保持。旧i48 source8未决工作原样保留并退役；初始同点接触双读不做材料遍历。三个审阅者核对装配、首代恢复、逐点纯读；终端不可用，未宣称编译或数值通过。

H6现成579 worker允许用实际新自然矩阵搜索，旧尺度不支持时只保留认证未闭。原job148545011490在Step7被取消、上传跳过；完整574矩阵档16307489998仍未过期且三签匹配。23:07:56单job重试成功，新job148744670264已到Step6；不重积84批自然矩阵，不提前记新接受点。590 H2已实际进入Step7。R50双仓pull及README无差已核；591词法压缩在R49实际应用。全部身份、签名和验证边界见[592记录](notes/batch592_saved_H080_basis_physical_continuation_and_H060_single_job_retry_4f20805d.json)。

首个新方向的半径由实际652维近似模型的原限幅移位步与正曲率Cauchy步计算；这是搜索设置。原13个实际拒绝后才允许沿已存同一方向追加小步段，步长范数不超过原1e−8尺度；pending试点不算拒绝。原场、方向、试点和来源均可续，验收门不变。纯读独立核选择公式、原子记录及两段拒绝证据。

581 H8固定/自由50°已实际完成一轮执行：Step7失败、10/11成功、12发布失败；新物理ZIP16346018100（19175835 B/7c128195…）真实可用。592附带原ed4cd纯读，仅填实际run/job/source/archive；不重跑旧53步场。另有只读原生日志上下文任务，读取581发布失败和旧579取消的真实错误行，原因待实际证据，不据状态猜测。两项均不作材料积分或求平衡。


## 595 — 实际58步、两邻点归档与故障原因

592纯读581实际档确认H8自由50°从53步增至58步，r8=3.309563700124462e−5仍未驻；i58 α1已2067/2218，当前场2218+51矩形全。595原770647ac入口只改四个接续来源字段，保存原K32输入、半径、方向和材料。REPORT仅同步此未收敛场。

585的265°/275°均真实Timeout，10–12成功；595按实际run/job/source/ZIP绑定原a807纯读。592新W657执行7失败、10/11成功、12失败，13.6MB档已保全，实际STOP待读。原生日志确认581发布失败为200MB上限，H6旧579取消因runner关停；H6现重试继续。两仓真实pull已由594新run完成，三README无差。[全部来源](notes/batch595_actual_completed_fields_and_original_pending_work_4f20805d.json)。

## 596 — 按实际清点保留发布记录并继续检查重复正文

595原生容量清点run48441089872/job148792802207，只找到15个完整行政发布回执，合计329835 B；447个较小记录不动。596以原提交b48529ab…的精确字节、Git blob和SHA-256登记15指针，恢复器绑定完整目录表签名。连同7789 B登记表、3427 B说明，尚未计共享文件改动时净减309355 B，未达到2 MB容量目标。规则清点的regular-file小计不作全目录预算；以完整Git树差额为准。[来源与保存算术](notes/PUBLICATION_CAPACITY_595_4f20805d.md)。

596唯一激活作业只读检查历史material_fields中逐字相同的完整JSON，目标8 MB重复正文、最多4000别名、报告小于95000 B。每组必须保留完整canonical正文，后续另核精确别名恢复及实际净容量；本轮不替换材料正文、不作积分或平衡求解。已登记的原物理接续和纯读输入保持，待实际腾出空间即启动。

R52两仓真实pull于00:38:45.371272/00:38:50.945621完成，三README无差；实际1548 B/c38b3379…在run48435283307/extension-2-rules-refresh。H6重试job148744670264已于23:52:04再次取消，上传跳过；这是对595当前状态的更新，没有新实场。已准备只读第二次取消的原日志，不按时长猜测故障原因。588三个物理作业00:35:47、590 H2约00:35仍在Step7；原七项及两邻点门保持。

## 597 — 精确重复正文保存、整体容量清点与原故障读取

596原生run48443275186/job148800335354实际核109组/131别名，仅677038 B，未达8 MB毛额。597保留109份完整canonical（562173 B），用42209 B精确表和9578 B独立恢复器登记131个小定位件（30942 B）；扣共享改动前净减594309 B。所有旧consumer路径保持，原文恢复在原路径，数值JSON不解析、不重序列化。源3eb3eeaa…至固定62c99e3e…的树差额核240原路径均未变。新恢复器仅静态审阅，实际恢复尚未宣称通过。

仅再启动一次全B metadata大小分布/自有旧batch说明与历史run输出候选清点，完整报告小于95 KB，列出总体候选量、实际列出量和预算裁减量；后续优先整件归档旧行政说明，未按旧run号推断科学输出无消费者。同时激活已备H8新592 STOP及H6第二取消原日志读取，查实际原因，不重跑失败物理起点。七项和两邻点原门不变，595物理接续及邻点纯读绑定继续保留。[本轮来源、签名和实际容量](notes/batch597_exact_duplicate_preservation_and_capacity_inventory_4f20805d.json)。

## 598 — 足量历史原文保存后恢复原计算

597全目录清点的regular+symlink大小精确等于Git预算199087626 B；旧batch说明仅140647 B，故不再零星归档。按实际清点保留85份历史完整readback/spectrum/curve输出原文（固定c277aa62…，5516630 B），以55942 B定位件、43891 B表和13600 B独立恢复器回收5403197 B，尚未扣本轮其他新增。数组/状态块索引/自然帧/接触权重/路径对象均不选。恢复在原路径、消费前逐字还原；实际发布器只计Git树并定点暂存，不回填恢复正文。没有更改科学值或现行门槛。

H8真实592 STOP为输入容器大小检查，未进入新初态。598仅修原整件读取：大NPZ从已有完整几何ZIP在grid/cache或内存核原签，输出只小来源说明，不分块或编码；84数组全验，原48步/740件/16与32源直接复用。pure相应核外部原大成员，原core/paired算法未变。H6第二次日志仍只证runner shutdown；598观察器直接运行原afa8 worker/be5827计划，原profile先重入观察器，30s运行状态和240s栈跟踪用于下一次实际诊断，不猜测原因、不更改数值函数。

本轮激活这两项以及595已备free50真实58步/i58 2067块接续、585两邻点原a807 pure，共五作业；所有新结果等实际回读。R53双仓真实pull于01:19:10.300948/01:21:24.083351完成，三README无差；固定8246e64c…的1548 B/6e969893…已完整回读。01:20:30接口403后退避，01:35:22恢复，原生终端仍不可用，完整可提交内容保留。[完整来源、五作业和签名](notes/batch598_historical_complete_outputs_and_original_physical_restarts_4f20805d.json)。

## 599 — 三份实际588归档的独立纯读

588三个长计算已结束：H4软270°、H4固定返105°、H8固定返310°正式ZIP为16354588448/3141174 B、16353619486/8517220 B、16355183208/5102928 B，三签及实际job/source已完整登记。软指和返310°实际STOP为Timeout；固定虽Step12失败，10/11已成功且完整档可读。599只填原三个reader模板的实际执行/归档字段，独立运行，保留原producer、旧实场和门槛，不重跑物理起点，也不预记新增接受步或收敛。

588软指四个原计时JSON确认4072个新增材料块：原block构造14537.067 s，占测得材料块14969.287 s的约97.11%；kernel与reduce为426.739 s，原原子写5.419 s。仅定位实际耗时，尚未改变几何/材料算法或声称缓存加速。598已main eef1a7c8…、run48449894208，五项原任务继续；发布实际工程树194460007 B。R53双仓pull与README无差沿用真实回执。[实际来源及完整参数](notes/batch599_read_three_actual_588_archives_without_repeating_physics_4f20805d.json)。

## 600 — H080软指275°真实第二步及剩余配对功

598原a807纯读确认585归档完整：275°新Q坐标两步，rQ=7.570860677958984、原尺度数值上估22.768885785238613仍未驻。新接受步α=.5，真实配对功−.004337380337722701 Nmm；当前总势.17941866319878433 J，每指9.523187394/9.523215818 N，上矩−.112028993202 N·m。下一i2原α1/.5试对已3827/4436，609块未完；600只替原8bdf计划continued实际archive/job/plan/readback，所有数值设置与旧回放政策不变。源、面与峰核对未闭，不以该读数改604整圈载荷。

原父态重放qualified：新旧能量同.17942300057912175 J，原尺度差上估5.21113114e−13；这只验证原父态兼容，不替代物理驻定。当前新状态、方向、原工作及future reader完整三签已登记。R54双仓真实pull01:52:16.793912/01:52:23.419092，三README无差；原生01:46仍不可用。[完整来源与接续参数](notes/batch600_neighbour_progress_4f20805d.json)。

## 601 — 四个实际新场、原未完工作和有限原值复用

599三pure全步成功：H4固定返105°57→63步，r8=.001231780418104、r4=.001239843335131；H4软270°7→9步，r=.035987594473021；H8固定同步返310°12→13步，r=.000067773007516。各旧接受前缀原样，当前原试步分别1261/2218、1460/2218、1172/2218。598另核265°两步，rQ=.0818361506843、原尺度上估.193506977661，i2双试505/4436。全部仍未过2e−5，独立源/面/空间未闭；REPORT只同步实场，不变604峰。275°已600独立run48453119715继续，不重复派。

601四job保留原场、方向及材料块；H4固定/H8返310°的原数值入口不变，265°只替continued。H4软新外层仅缓存同几何对象、q原字节和阶的原样条函数返回，最多两径向组，不缓存壳场或材料结果；原运算/求和顺序、4/270/0与原门保持。已有被动计时每128块及退出记录实际命中/miss耗时和内存，收益仍待本轮实际执行。

三接续借小preload分支在原Step5/6回放完整保存输入；H4三压力源、固定的fine-pad/38权重/罚256原ZIP及H8原geometry均核完整字节，恢复到原consumer。Step6先核本地备份，不触发下载；H8原5216函数只换CASE/JOB/REQUEST三绑定，大恢复器和workflow不改。root完整源码/参数及逆改核对，447独立窄审，无本地Python执行声明。R54双仓实际pull与README无差继续有效。[全部实场、源码三签和输入边界](notes/batch601_verified_fields_and_continuations_4f20805d.json)。

## 602 — 真实停档、取消日志与保存的邻点场

600的275°、601的265°均在已接受state2的live核对处停止；其旧场、方向和未完配对积分块仍同签，不能从联合失败条件推断具体力分量或数值大小。602以真实run/job/source/正式ZIP绑定原a807纯读，接收完整保存工作。H6第三个job148823174008被取消且无上传，原b3f57e日志读回器读取这一次的实际观察上下文；两个恢复器仅增加该不消费数值数组的exact CASE。H8返310°实际缺15909118458，原geometry已交付；其13步/1172块不重跑。

R55双仓实际pull与三README无差已核；公开本地02:45:48也pull成功。原生私有浅克隆缺提交、共享盘不足和审批拒绝均如实保留，不绕过限制；环境再断开未被当作停止工作的理由。当前H4两作业、H2、free50和657继续。未修改REPORT数值或原2e−5/2%门。[602来源、脚本、参数和归档](notes/batch602_observed_cancellations_and_two_saved_neighbour_fields_4f20805d.json)。

## 603 — H2实际预算保存与H6关闭步骤日志

590 H2原job148718044349已结束数值步骤，原TimeoutError保留工作；10/11/12成功，正式ZIP16361701783/3917664 B/SHA6fbfca1b…实际存在。603只绑定原dc424 pure的真实执行和归档字段，来源run.json92366 B/SHA796b3040…；新的接受步、当前场和游标须待pure实读，不先推断。

602 H6日志读取输出1046 B/SHA9232ff3c…，实际没有读取日志：Step7取消、全部步骤completed，但job顶层仍in_progress。新独立日志入口6ddb490f…仅允许原completed状态，或全部步骤关闭且Step7 cancelled、Complete job success；原身份/日志长度/脱敏/上下文选择保持，逆改恢复原6967字节代码。它不执行物理worker，不增加任何科学门。R56在03:12:18/03:12:25完成两仓真实pull，三README无差。原七工况和两邻点仍待原门，REPORT数值不改。[实际来源与完整签名](notes/batch603_actual_H020_archive_and_closed_H060_step_logs_4f20805d.json)。

## 604 — 两个真实state2重放接续及本次运行器证据

602两邻点原pure均完整成功：265°actual30392 B/0c0b6623…、275°32735 B/2b2e74ea…，均仍原state2。原方向和配对功分别505/4436、3827/4436，与598原材料页逐字同。604两计划continued直接复制真实restore，其他物理字段与旧计划不变。新969f09 worker在精确登记当前场做两次原contact/pose读取、0新材料，逐项记录真实force/energy差；仅原8eps分量尺度，无历史经验放大量。通过后仍用原方向、原Armijo斜率和原试点，其他状态原exact分支保持。新42c8 pure独立核两代重放、原数组、部分材料推进及接受证据；root/447完整审阅，原生Python编译和有限合成恢复分支检查均不当作物理计算或收敛。

603真实H6日志证实02:36:17 runner shutdown；此前已进入afa8.search配对block，CPU工作持续，最后max_rss15386268 KiB只是高水位。10–12仍跳过，没有新的真实归档；不猜OOM。返310°原512与M24精确artifact列表为空；原1024档15923148036仍可取至08:12:36。604第三job用既有原字节保全脚本复制这个283892 B完整档；只在两个行政skip中加入exact CASE，数值恢复正文逆改完全同。R56规则和原验收保持。[完整签名、来源与审查](notes/batch604_second_parent_replays_and_actual_runtime_evidence_4f20805d.json)。

## 605 — 已保存H2短组与H6原子材料分段

603 H2原pure实际全成功：13步及原x/d不变，r=.0002085956022992736；i13 α1/.5的2218块均完成并拒绝，原下一短组α1.45876831255991e−6/7.29384156279955e−7已952/2218，剩1266。actual82510 B/bbdc13c3…、材料页95608 B/074b9976…整件核实。605数值计划仅替received与parent_reader_request，真实外层041a9bd3…复用原q/阶样条返回，原0aed方向、actual_tile对象、归约、270/4/0及科学读取均保留；真实wrapper/job与numeric owner分别记录，性能观察不作验收门。

H6新30d7ca7f…外层在原fsync+replace成功后计新增配对材料块，至多128块或20分钟软预算后的首个完整块退出；原270数值CLI、4436调度和已存游标不变。临时forms_at原无实例覆盖时删除、原有时还原，并在块提交后GC。新科学frame实参显式使用完整be5827原计划，实际执行身份仍为新stage。原atomic合成两轮0→128→129及pure核对通过，没有重算H6材料或宣称改善RSS。原2e−5/2%和七项两邻点保持。

604原1024保全job148880140935成功，原283892 B/75bc18cc…逐字同；新正式ZIP16364336040/269629 B/69502af2…，回执2191 B/6fd8c89b…完整核回。512/M24原输入仍缺，未借此声称返310°恢复。R57双仓真实pull03:52:52.231010/03:52:55.786803 UTC、三README无差。[全部实际来源、文件三签和复现参数](notes/batch605_saved_material_continuations_and_resource_stages_4f20805d.json)。

## 606 — 返310°真实控制和后续方向输入保全

按原三份参数查明可取输入：15953569350含3591坐标的实际七控制行；15987570927含后续12方向，159875之前的36列和该12列采用自然参考；16001217240含最后3方向，其自然Schur为零，原代码明确使用G5/2048 source_map与Gram。三档361914/799267/174389 B的正式元数据逐项匹配原run/source/name/SHA，分别12月10日21:41、12月11日12:20和18:01 UTC到期。606由原3d259 whole-ZIP preserver单job保全三者，两个行政恢复器只加exact CASE，逆改回604正文完全同；不先声称数值成员已提取，不改REPORT或原门。605两物理已实际run48468428865，H6/H2 job148886321790/148886321857在04:02处于Step6。[完整来源与签名](notes/batch606_original_return310_twelve_and_three_direction_inputs_4f20805d.json)。

## 607 — 修复真实H2启动路径并补装缺失的自然参考输入

605 H2实际run48468428865/job148886321857已保存STOP1790 B/80e1f284…：工作流先把repo相对TASK解析成绝对目录，再在该目录启动；外层重复Path(TASK).resolve()而停于真实job校验，尚未进入原delegate或材料积分。607仅改为从GITHUB_WORKSPACE解析，CASE和master唯一任务全核保持；五件wrapper/reader/参数/job/未来模板逆替签后与605逐字同，原8921 B/b2716f2b…数值请求仍从13步/952块继续。原生环境离线，本次只记整件静审和逆差核对，未声称修补已运行。

606三档保全已实际成功：run48469979027/job148891530692，新ZIP16364623039/1275955 B/SHA6a9a558c…，完整回执4145 B/40e914d1…，三份原ZIP均逐字重建。返310°当前13步及1172/2218材料块继续保留；最后3列仍读原G5/2048 Gram，不能当成自然参考列。

607另以原0987 M24和2010压力参考程序补装原档缺失的576与36自然输入，不重新求解或积分任何已接受变形场。M20/12相位H/W和几何原字节直接读取；新实际矩阵逐块及全raw与旧记录一致才标cache_ready，当前还没有该实档。32列原检查点可续，40分钟资源段、64行NPZ均只改保存粒度；未解析的local=None明确记null并拒绝使用。root和447整源审阅、428实际接口复审；物理2e−5/2%与七项两邻点集合不变，REPORT数值不变。

R58两仓真实pull04:33:49.127930/04:33:53.142454 UTC，根/课题/私有README均与R57同；规则fixed2d61ee14…回执1548 B/885ebfe2…完整核回。[全部来源与三签](notes/batch607_H020_actual_path_stop_and_missing_natural_reference_inputs_4f20805d.json)。

## 608 — 原控制行的实际子矩阵与原生恢复

从606实档逐层核原七控制行、retained/new索引；A0[7,2979] raw a355886c…和A3555 raw08a56a0b…与原M24签同，末36列非零数0，补12/3零列后的A3603/A3606与两原实场控制器逐raw同。完整来源和实际二进制字节签写入[原控制行实核](notes/H080_return310_measured_seven_control_rows_and_original_restrictions_4f20805d.json)，没有新积分或平衡。更早M24档15880402839的精确来源列表也为空，607自然缓存任务继续，不冒称已恢复。

04:40原生恢复；607三源AST/compile通过。公开部分克隆04:44:44.422512 UTC实际pull --rebase至35df92e8…，根/课题README不变；私有侧R58实际pull继续有效。交接压至10KB内，旧细节保留在原notes与提交，不改变REPORT或原七项两邻点。此次master未改，不重复派作业。[608来源与复现](notes/batch608_literal_control_rows_and_resumed_native_publication_4f20805d.json)。

## 609 — 原材料阶段实档与天然输入别名修复

605 H6原run48468428865/job148886321790在原20分钟阶段边界保存10/4436材料块；小stage报告3372 B/fbe72410…与producer1389 B/69414595…全量核回，官方档16365834060为465267837 B/6c1d8d9f…。没有新4221接受场。1215.2978秒包含重新构造模型和搜索准备，未测逐块时间，不能除10估算。609仅把真实执行/档四元信息填入原7565 B/867a0cf6…纯读模板四个空字段，独立读二进制后才能作为后续接点。

607 natural-cache实际停于restore original reference inputs：本地archive别名在native context安装前已取得，绕回失效15761737653。原报告5052 B/46efc832…、manifest2449 B/34799034…和空checkpoint76 B/144b56a8…均核；尚未执行自然矩阵。609仅把同一from import移入原context，逆还原与607源逐字同；原数学、参数、输入表、40分钟和64行保存不变。master只含这次输入修复与H6原pure，不重复其他正在运行的物理工况。原七项两邻点、2e−5/2%和已接受REPORT数字不变。

公开部分克隆05:06:14.089320 UTC实际pull --rebase到19e17d18…，根/课题README与前次相同。[609完整来源、原档及参数签](notes/batch609_actual_H060_stage_and_original_reference_access_binding_4f20805d.json)。

## 610 — 保存原材料顺序续算入口与空的后续输入

保存H6原阶段外层、free50与657原uniform外层、返310°实际3599入口和对应原pure/空模板，共20份代码及接口记录。H6先完成原paired_with_stage源码锚检查，再在原配对函数外复用同q/导数阶的原样条返回值；actual_tile、原遍历/求和、原子保存、128块/20分钟/270分钟均不变。609原pure已完整核465267837 B实档、parent91a3ca…、direction1b86619…、α1/.5与10/4436；0新4221接受场。610的独立23957 B/a4a1dd9e…物理计划只把实际restore.continued原样填入已审模板，job保持270 CLI；空的通用模板继续保留。可选时间记录单列模型重建、进入搜索、材料提交和命中；合成10→11接口试验与真实原Stage/restore核对通过，但不算实际H6积分或提速证据。

free50保留ordinary ΔΠ，657保留原uniform paired scalar顺序，当前598原作业继续运行；后继archive仍空。返310°六件只把天然provider引用更新为实际609签，真实A、+12自然列、最后3个G5/2048列的所有权保持，缓存实档未核前没有物理job。610 master只请求这个H6继承作业，原609天然cache与其他已运行工况各自继续；不改变原科学门或REPORT数字。

609已原生推送86d25704…并完整远端核10件。磁盘不足中断自身rebase后，经orig-head和10件旧/新payload逐核恢复；仅将原稀疏工作树索引由31093112压为1441872 B，05:14:17.453420 UTC真实pull/rebase、05:14:24.952698 push成功，两README同。R59 run48435283307/attempt9/job148918102797实际两仓pull05:14:42.764760/05:14:47.054507，三README仍同，1548 B/fa143257…全回核。随后终端离线，按根第17条只保存完整小UTF8。[610来源与未绑边界](notes/batch610_original_saved_material_continuations_and_unbound_inputs_4f20805d.json)。

609实际读回固定c404bfd99981c43871fe598228081b158fb12c14：actual33306 B/3234423e…、restore1331 B/6c7cfcfe…、材料页1237 B/d17e82fc…、run2371 B/12290ba5…均核。当前物理TOTAL仍702724df…，新坐标x=abe4f143…不与旧坐标raw混比；r=.07721800997229379，原尺度supported=false，未称驻定。原stage的10块实核是继续原积分的来源，不能关闭余力/原尺度/空间门。


## Batch 611 — 原控制行交付与旧 H6 实际环境纯读

基线610已主线 `73f76f525c20b59afef76df3ecede2b950264beb`。原七工况/两邻点的接受值与REPORT不变。[完整来源与三签](notes/batch611_original_control_rows_and_old_runtime_readback_4f20805d.json)。

609 run48478027632/cache job148918431187 已实际失败：固定b8609df5…的8480 B/15939260…记录cache_ready=false、matrices={}；76 B/144b56a8…索引无checkpoint。原几何/相位/M20交付成功后，fresh parent A0 raw b0d5608c…与存档a355886c…不同，尚未调用自然frame/HVP；finally的sys.path首项断言掩盖初始错误。意图标记new_natural_reference_actions=true不是完成计数。

611 provider31458 B/c108b4ea…交付606保全的原ZIP、230316 B/91ed3d49…NPZ及2512 B/6ae26cc3…行回执，逐件核三签与原索引。原M24 natural_frame只加实差观察并在原2e−10 retained检查后使用literal A3555；全部576 HVP、两probe、gelsy和H/W保持。finally恢复进入前完整sys.path。plan5673 B/f4b25eac…、job435 B/9680ad42…和未绑3599模板1863 B/b8b17c06…均全签读，428独审。没有新的编译/矩阵成功声明，native仍unavailable。

同批H6 runtime reader16291 B/b6cfbe76…整读固定7765d9c8…的239299 B原ritz_result，核原run/summary，再输出实际runtime及9+14冻结源身份；当前侧绑定574 actual owner的20359 B/d445e133…生产参数。当前H6实际runtime及两侧误差界无证仍null，未以609 H8环境替代。两个行政恢复入口仅增加本CASE，99989 B的较大入口仍小于100000 B。纯读不求平衡、不遍历材料。

610 H6 job148928650081、607 H2 job148903013558、604两邻点148880140903/148880140915在06:06 UTC均Step7；继续原材料游标。R60双仓真实pull为05:55:28.609199/05:57:42.741400，三README同；完整1548 B/c841182e…回执根已核。R61预定06:35:28请求、06:55:28前真pull。611请求只含天然cache重试和旧H6纯读；新接受平衡场0。


## Batch 612 — 仅重试尚未执行的旧 H6 环境纯读

611 run48485303681的纯读job148942636565在Step4安装依赖失败；5/6/7均skipped，固定43bb4cd0…的run.json **1069 B/a76f7d090f462c01f6f35b317f729d4c85596eacf0a96785b33c3e051131dd0c**，outputs={}。06:12:31 UTC单job rerun请求得到403：同一run仍在运行。天然cache job148942636613已经通过安装且在恢复阶段，保留它；612将相同runtime job单独提交，代码、输入计划与各固定来源逐字不变，不重发cache或任何物理工况。[完整记录](notes/batch612_retry_the_unexecuted_old_H060_runtime_reader_4f20805d.json)。这次尚无runtime结果，也无新积分/平衡场。


## Batch 613 — 原 F51 的 23 块归档核验；旧环境读取的路径修复

610 run48481085822/job148928650081全成功，实际ZIP **16371828235 / 465270666 B / 7b10130a7854c06693937b1adb2a9838689a7637cffb895a28a9350dbbeb48b6**。根在固定e440bdc2…整核run72818 B/30fe0411…、stage3427 B/c14b758d…、timing8560 B/a5070096…和producer1451 B/a3a40c0c…。i0原parent91a3ca…/direction1b8661…保持，10→23/4436，新增13材料提交，无新接受场；work69546 B/fc97697e…须由本批原pure完整核。准备至search实测978.775269s、group225.887383s，后续相邻提交17.3466–17.4088s；缓存124761hits/39miss/0bypass、峰14304B。该计时不是纯材料CPU时间，也不是无缓存因果速度比。

613纯读参数1527 B/954be79a…只给原976 B模板填实际CASE/执行/归档/solver四键，f51beb原reader不变；绑定实际source73f76f52…、原plan a4a1dd9e…/job f0fb02ae…，官方归档状态/bytes/digest亦独核。未完整二进制核前不推进物理续算。[原阶段与计时](notes/H060_F51_actual_610_committed_work_and_observed_time_before_its_binary_readback_4f20805d.json)。

612 runtime job148943964276实际已执行，但Git repo路径带stdout尾换行导致containment检查失败。固定49274d09…的run1776 B/72399ad7…及STOP1000 B/ec902a28…整核；材料0，semantic_readback_complete=false。613源码16299 B/f71bbe3c…只在构造Path前加.strip()共8 B，逆回原全文；plan4549 B/da113f40…和job440 B/145cbece…只签传播，428独审。没有修改原来源或实际runtime判断。611天然cache148942636613继续，不重复派发。[全签与改动](notes/batch613_actual_F51_stage_readback_and_runtime_path_fix_4f20805d.json)。


## Batch 614 — free50 实档、H6 资源后继与固定对象获取

[完整来源](notes/batch614_original_free50_readback_and_bounded_transport_4f20805d.json)。598 free50 job148823174038已结束，Step7 failure、10–12成功；官方ZIP **16372483845/21442545 B/6e503762dabdb8f75225bb734f516270cc379f89a67f00984e757e76883e037e**，source eef1a7c8…。根整核origin7661 B/6cf1c2b2…和STOP6204 B/317c9736…；停止发生于原independent_scalar材料求值的时限检查。继承消息的1857不作为当前维数，58步后的实际新场/步数/剩余材料待原ed4cd纯读。参数2146 B/48851ab9…仅填原future的execution/archive，job435 B/98878208…；不重发物理或重算旧接受前缀。

独立60min资源入口5046 B/14b42aac…、纯读1167 B/55ac4a31…与空模板22850 B/ff48d81a…、570 B/0fccf735…全签核，428/447/root独审。POLICY仅soft20→60min，原max128、数值270min、积分/求和/方向/Armijo和完整commit后退出均同；Stage/检查/回执用同一真实POLICY。首次前驱严格锁610原entry/plan/job/ZIP/20policy及原pure回执，仅比较视图映entry/resource_stage。613原pure148946979271未完，模板未绑，本批无H6新物理。按610的12个间隔均值17.37246s外推128块约3203.76s，仅资源估算，非实际推进量。

613 runtime STOP1355 B/f5d860bd…只证实cat-file -e固定3b8bcf…对象60s超时，材料0；不推定具体网络原因。新16559 B/359a5ba6…去掉可能隐式下载的probe，显式原filtered fetch固定提交，最多4次、间隔5/15/30s，原每次180s及最终对象/完整文件三签不变；逆回f71bbe全文、plan/job只签传播，428独审。实际runtime和旧新矩阵误差界仍未知。

06:22:19限流后统一退避至06:32:34最小probe成功，未换认证；native06:29:40仍不可用。R61真实公开/私有pull **06:36:06.283955/06:36:13.000662 UTC**，1548 B/5b60cfc3…回执根核、三README同；R62计划07:16:06请求、07:36:06前真pull。本批只派free50原pure与旧runtime纯读，原验收及REPORT接受值不变。


## Batch 615 — 实核23块后接续；原归档容量整理

614主线374ddd80…后，[615完整来源](notes/batch615_verified_F51_continuation_and_fixed_Git_capacity_4f20805d.json)记录本批两项：H6原检查点续算、598同步657原pure；原接受值/REPORT不变。

613 H6原pure完整成功，ACTUAL35187 B/05df23c1…、RESTORE1440 B/844398d5…、材料1237 B/657a8b94…及timing8560 B/a5070096…全签核；真实ZIP16371828235/465270666 B/7b10130a…。原场/方向同，10→23/4436、0新接受，work69546 B/fc97697e…。615计划24013 B/10f9b102…只将实际restore.continued填入614已审60min模板，job540 B/5f5b3ab8…。原max128、270min、求和次序/方向/Armijo/原门同。新增窗口只减少重复准备开销，尚无实际速度比或新平衡场。

598657的Step7 failure、10–12success；实际ZIP16374860089/113818650 B/a63a97e1…核实。参数1731 B/a09b37ad…只填原模板的execution/archive/steps/reader_case，job444 B/2b2c078a…；实际新步数待原5e4f读回。614free50原pure已success，等待完整语义与原前缀核验。

614旧M28 runtime纯读成功：23331 B/b39458d6…、run1801 B/9afaca9d…。实际旧Python3.12.16/NumPy2.3.5/SciPy1.17.0、线程1，574当前runtime及旧新矩阵误差界仍null；未恢复旧行/旧矩阵，不能由同源推出误差界，材料0/新平衡0。

611天然cache的M24 A/W/H0全部与原raw一致，75检查点保存于ZIP16374290535/31929303 B/1b0b0bde…；fresh retained相对差最大7.0701e−25、原新增控制列逐字同。36pressure块common_native=true但四raw不等原，在原身份check退出，cache_ready=false；M24直接复用，原返310的13步/1172块继续保留，不派其物理。9580 B/b3e013e4…、4430 B/85cac667…、11445 B/ceca76da…已整核。

目录逼近200MB，四个原tar共2898788 B保留于固定374ddd历史；辅助4881 B/3d7b83ff…显式取固定commit、核原path/mode/size/Gitblob，整字节BytesIO交原恢复器。原消费者10023 B/aa2a671d…只改import/打开入口，逆改全等原9965 B/20c1942b…；CSV逐成员SHA、seen、路径/类型及原子恢复全部保持，净释放2893849 B（不含本批其他文件）。不写回tar、不重压缩或取大正文到备用工具。447/cloud/root静审；根另根据613实际探针超时改成首次显式fetch，逆改已核。新运行负责实际恢复验证。

R61两仓真pull06:36:06/06:36:13 UTC、三README同；R62计划07:16:06、真pull截止07:36:06。native仍不可用；未新增科学门。


## Batch 616 — free50原63步与170块实际接续

615已推67a88207…，目录196886374 B；H6/657实际run48492795085、jobs148967635380/148967635312。[616完整来源](notes/batch616_free50_actual_63_steps_and_pending_trial_4f20805d.json)。

614 free50原pure job148957492815所有步骤成功，根整核fixed f5e4d181…的59941 B/fa92585f…；官方pureZIP16375126539/47018 B/528ce937…同。原58步前缀完全保持，598新增5步，共63；当前x d6186e88…、d374708ff…，r8/4=.000109444777502/.000109444777386，均高于2e−5，且比旧3.30956e−5高，不能称收敛改善。当前Um/Ub/总势.008306690684685/.092989856746787/.101635837859198 J，每指13.06284251/13.06306147 N，上矩+.406941929679 N·m；仍缺独立源/中面。pure无新积分/平衡。

原i58未完uniform已2067→2218；当前i63方向不变，α1的ordinary ΔΠ=+5.24664756085e−11 Nmm原拒。短步α=.3750357735075112、trial fc1ba2…的uniform170/2218是真正active row3，2048块未完；另两旧partial不续。当前接受场state1959050 B/c41fae76…、方向48905 B/3fa7fbad…、partial32080 B/0af175b4…均来自原归档，详签见原pure。

本批四参数3508 B/321320a2…、1830 B/63e3c801…、557 B/619e13d1…、2428 B/b4222613…已447/428/root整核。numeric相对e301仅四实际恢复键，execution相对446ba4模板仅case/request，future仅真实request/job/execution_plan；未来execution/archive为空。调用610已审b05d2e93/373b95e1原值缓存源码，不换770647数值owner、普通势能差、270min/4环和科学门；既有63场/方向/170块复用。REPORT只更新这一未驻场表行及来源，保护原60820 B/4754 B和25图引用。

## Batch 617 — 两H4正式归档的原读回

[617来源与参数](notes/batch617_two_completed_H040_archives_and_original_readers_4f20805d.json)。601 run48455453980/source a7244fe5…的两项已正式结束，Step7 failure、10–12success。固定/同步返105 job148842339440的ZIP16376315664/9605849 B/48cacb6c3153485552b3290132a8c0bb86ef91d1d81debd830f803efda13acd9；软指/自由270 job148842339449的ZIP16375387015/3419838 B/bf4cfd74101f382add4b36a7686159da0097a533968cf6241b79ec20dac15d69。根核官方身份、source/大小/digest及固定38f290…的STOP6169 B/62a04830…、6410 B/b04c45c3…；均在原independent scalar材料调用的原时间guard退出。

本批两原reader主体不变；fixed参数2629 B/d98333d5…仅填7c30模板的source/run/job/archive四键，job461 B/a6df9f4c…；soft参数3506 B/3e5a2776…仅填ba9e模板execution/archive两键，job484 B/8a2b0610…。原63/9接受前缀与1261/1460旧未完游标作为比较起点，新的实际步数/场/游标在读回前均未知；不因270分钟、继承STOP或输出路径推定驻定。只读原归档，不派新物理。

R62真实公开/私有pull07:16:40.981204/07:16:45.124257 UTC，全成功，三README同；79518116…的1548 B/b833d23b…根整核。R63计划07:56:40请求、08:16:40前双仓真pull。616 free50实际run48493695837/job148970687225已进入原恢复步骤；615H6/657继续。

## Batch 618 — 固定间距 free50 的原输入登记与同步 657 读回诊断

[618 逐件来源](notes/batch618_free50_registered_inputs_and_657_readback_diagnostic_4f20805d.json)。616 run48493695837/job148970687225/source025a8102…的 STOP（6496 B/aeff7a73…）指向原几何15857421710的恢复，未产生新接受场或材料块。预载选择器按入口脚本匹配；原16行含770647…却无b05d…的值复用入口。第17行沿用原登记、补原delegate路径来源，脚本仅改请求SHA；逆改与旧文件相同。重用616原job及全部数值参数，614原核63步/170块不变。

615 run48492795085/job148967635312在原纯读Step7失败，未取得实际场/游标，不能把归档发布成功当成读完。只派既有b3f57e2e…上下文读取，参数493 B/0113c6f7…绑定真实run/job/source/case。两个既有行政清单仅加本精确CASE，第二项另缩短模块说明，逆改逐字核同。615 H6已过原恢复步骤；617两H4纯读已返回，另批核场。

## Batch 619 — 两项 H040 读回和原试点续算

[实场、方向、签名与申请](notes/batch619_H040_measured_fields_and_continuations_4f20805d.json)。617 run48495121243/source229d5496…，jobs148975445100/148975445141的7、10–12均成功；固定6c9c5df9…全核，原601 ZIP及接受前缀一致。固定同步返105°从63到70步，rect8/4余力.00141070155/.00141355280；每指2.84524953/2.84520368 N，上/下/合矩−.0265357524/−.0206873802/−.0472231326 N·m。i70 α1保留1505/2218。软指自由270°从9到10步，α.181189506592，余力.0151361329126；每指2.20089152/2.19951028 N。i10只接cabd8a49…/9dcb2180…的395/2218。均未驻，不从能差或拒步推定跳变。REPORT仅更新两未驻场及相应来源；前60820 B、末4754 B、25图引用核同。

原92ff…固定入口数值不动。软指对同一psi及原模式/函数复用原三角表；仍先装07d样条上下文，未匹配退回原计算，不改材料顺序/决策；原读回后另看可选计时，未宣称提速。两入口预载登记追加及SHA逆改核同。另30份历史读回1300606 B由固定39cd8ae5…按原路径/整签复原，含本次固定点所需的510两件；含说明及原消费者入口净省1238327 B。

618 run48498651100/job148987225424核615日志633034 B/4f9797cd…，末1200行无错误命中。只读诊断改为核同整日志后取原Step7时段07:25:01–09 UTC的异常标记；不重运行物理或推测新场。618 free50 job148987225363的预载prepare已过。

## Batch 620 — H080 固定同步回程310°，从已存总余力检查压力方向尺度

[输入与核对](notes/batch620_H080_return310_pressure36_saved_field_observation_4f20805d.json)。原场599的48779 B/ec03a596…、内请求dccc49a4…、原接触63fde1f4…均整核。物理ZIP16355183208保留13步、壳梯度3606和总投影3599；原r∞=6.77730075e−5未驻。当前短试点1172/2218，partial50740 B/66fd7f3a…；不在本批推进试步。611原M24已通过三原签，直接用ZIP16374290535的75件，原576列不重积。611没有存下不符原签的36块，故本批只补该天然参考输入并在比较前留存数值件。

原接触同一点读两次，以保存的壳梯度形成当前总梯度，直接比较3548、12和3列以及原能量和指力。历史36的lift求解、矩阵乘积及局部特征向量误差缺实测；条件上估不作旧尺度证书，不改原驻点判据。校验实际运行与数值另记。619 run48499619982的两H4物理和一项原日志核对已排入。

## Batch 621 — H040 固定回程的已存梯度检验

[原档、实际步与检查设计](notes/batch621_H040_total_history_model_audit_4f20805d.json)。617已核的原601 ZIP16376315664有70个接受步和71个方向，实收完整历史页54461 B/b085ed28…、42045 B/aec7c7f8…。i69接受的普通势能差−2.6147972676e−12 Nmm，余力.00141070155，远超原2e−5。只用原方向里的总梯度作历史留出检验，不把壳体割线当总梯度差。619原物理继续；621不发新试点。8175b425…复指数表helper本批未接任何物理入口。

619的657诊断7115 B/2d1b9666…核原完整日志，实际615失败于原读回第898行复合判据，不能据此定位到某个数组或标量。620 run48500080169/job148991988513正在原输入恢复。R63单job148991866267双仓实际pull07:57:30.681151/07:57:34.188999 UTC；固定6f8c17be…/1548 B/390ee97d…根核，三README无变。R64约08:37:30请求，实拉截止08:57:30。

## Batch 622 — 同步90°原657总功及决策读回

[原异常、登记与算术核对](notes/batch622_sync657_original_decisions_and_independent_reductions_4f20805d.json)。619 run48499619982/job148990442718核全日志，615的5e4f7d2c… reader第898行是合并检查，尚未定位到子项。622独立reader 80936 B/6e085064…，相对原件十段逆改逐字相同；1742 B/2d55fe09…参数只改entry及reader_case，作业447 B/62045296…。仍是原598物理ZIP16374860089/113818650 B/a63a97e1…，没有重算材料或改物理决定。

分开核owner、原矩阵、原向量与独立重做的归约。原记录的配对功、接受、长度、半径及反馈按原存标量严格重放，独立计算符号与分支还必须同。若不同，止于具体核对项。本批尚无新接受点数或驻定结论。621历史预测检查 run48501322953/job148996151936另行读回。

## Batch 623 — 相邻实步的总梯度与正定块近似

[实际结果、输入和公式](notes/batch623_H040_held_out_total_gradients_and_positive_block_models_4f20805d.json)。621 run48501322953/job148996151936全成功；原601物理档的70个真实步和71份总梯度，输出39216 B/62c7a795…整核。8组共112个留后预测的真实余力逐项与原接受历史对上。12步、截断1e−6的梯度变化相对误差中位4.14965e−6、最大3.55834e−5，14次均优于零变化预测。末点历史反推预测r∞=7.03932e−5，组合系数绝对和199.523；24步同截断的反推方向斜率反为正。都不是新物理响应。

本批只从同档考察正定近似的历史预测及外推敏感性，无材料积分。619既有方向、1505块及原门保持。618 free50已过装载并进入物理步骤。622 run48501675991/job148997301220为独立读回，未提前接收。

## Batch 624 — 返310°实点、80°原分段和返105°离线读回

[来源和运行登记](notes/batch624_return310_physical_trial_and_H060_F51_archive_4f20805d.json)。620 run48500080169/job148991988513成功。回放同一13步场，两指力差各小于2.45×10⁻¹¹ N；原基础投影6.77730075×10⁻⁵，当前重放6.77730080×10⁻⁵；完整已知基础向量最大差1.447×10⁻¹¹。旧36列当时1.97911146×10⁻⁵，当前四块raw均不同，原36投影不能重放。624只对原短步消费既有1172块并向前算，之后新压力方向只作求解用途。原2×10⁻⁵与2%门不变。

615 run48492795085/job148967635380成功，分段23→151/4436，128块上限，无新接受。ZIP16382495691待全档核验。623 run48502768133/job149001015098成功，12种正定近似的每个末点候选都被其余11种预测降能；40步、补空间系数16的自估余力5.496×10⁻⁵，另11种最大6.946×10⁻⁵；不是物理试算。619两H4已进数值步骤。622读回步骤成功，未据此登记657的新步数。

## Batch 625 — 软指同步90°实际52步与固定历史输入

[657真实读回](notes/batch625_H080_sync657_52_steps_4f20805d.json)。622实际收598原档：旧740件同，48→52四个α1，32项归约核验均通过，不推断615当时失败项。r32=.02402166069631575，总势.190705039143856 J，幅比.11075793；未驻。625接第52个方向的原2218块及22/95个正权矩形，原数值CASE和420dc…求解不变。624 e8661485…/run48506522938在算。

[历史正文索引](notes/historical_readback_capacity_bbfb86ff_4f20805d.json)：56件原1729528 B核100644、长度及双哈希。改固定bbfb86ff…精确整件定位，在619原恢复之后按同一算法复原，入口增195 B，净减1633994 B。R64两仓已拉，根规则无变。

## Batch 626 — 软指自由端两个邻点的归档回读

[两个实档和状态指针](notes/batch626_H080_two_neighbour_state_pointers_and_archive_checks_4f20805d.json)。604 run48466584917，265°/275° job148880140903/148880140915均在原guard以TimeoutError退出；10–12成功。ZIP16382677280/232781908 B/929c3c57…，16383805749/232231716 B/007b3117…。两份current.json指向index=3，尚非完整实场回读。626调原42c8d85d…核验，270°原峰与两侧门保持。625 c0b1dac6…/run48507250296/job149016253060接657的原52步场。

## Batch 627 — 已存模型的步长尺度

[627原记录和方法](notes/batch627_H080_sync657_shift_and_future_H040_block_directions_4f20805d.json)。622实读的i48–52五组，方向范数只占R的.98823%–.98830%，λ约3.436×10⁸，λ‖δ‖²/(−gᵀδ)=.99999840–.99999876。仅靠加大R不能解释原步为何这么短。627只读原档，核W、矩阵和沿射线放大候选的尺度；不改625物理步。另附H4未来方向及独立读回源码，待619正式归档和全档实核，不绑定当前作业。626 da73035a…/run48507721446两个纯读已启动。

## Batch 628 — 固定指距自由端80°的原序配对积分

[原始数值和来源](notes/batch628_H060_verified_parent_and_H080_matrix_observations_4f20805d.json)。624 run48506522938/job149013789629已核615原档。0.6 mm、4221方向，原始工作文件69543 B/483342bb…，151/4436。628只推进原两个试点的第151–158块（从0计）。627 11b5aa00…/48508920872/149021907139，657的五个原矩阵首轮Cholesky均失败，峰对角在新增第649列（从0计），移位约3.44×10⁸，均未触及半径。i52同向放大101.185倍的预计降能3.396×10⁻¹⁰ N·mm，没有实测功或接受。

## Batch 629 — 软指自由端270°邻点的实场和原方向

[原始数值和来源](notes/batch629_H080_neighbour_saved_trials_4f20805d.json)。626 run48507721446完整接收604实际ZIP。局卸265°，626核三步；rQ=0.05071005752425632，原尺度上估0.07104858430822511；每指9.554104/9.554106 N，顶矩0.1207942905 N·m，幅比0.3379690540；i3 1/0.5为1937/4436，余2499。两次既有父场重放均通过。加载275°，626核三步；rQ=5.3054941633646475，原尺度上估9.541547726366979；每指9.535200/9.535207 N，顶矩-0.1118744204 N·m，幅比0.3132559545；i3 1/0.5为538/4436，余3898。两次既有父场重放均通过。下一步沿原两试点继续。628 be91673e…/run48510694681/job149027960649接H6第151–158块。

## Batch 630 — H060 的实际谐波与姿态行误差

[原始数值和来源](notes/batch630_H060_discrete_jets_and_independent_fold_reader_4f20805d.json)。[详细推导](notes/H060_nested_harmonic_derivative_and_cap_row_envelopes_4f20805d.md)。原168个纬圈，21–28阶与0–20阶的局部一二阶导数矩阵比不超过5.746（数值）；两种求法最大绝对差约8×10⁻¹⁵。六姿态行归一化总误差上估.000203713→.0000466368。624实际F51新增24列全部超2e−5，最小绝对值.000763537。仅收紧输入项，旧4113列的余力上界仍空。另核629两邻点第三步的 |k·d−F|，最大分量265°为6.07011×10⁻⁵ N，275°为.0351619 N，皆超原门。629 run48511871437，265°/275°分别job149032001607/149032001555。

## Batch 631 — 原上极六行与自然矩阵共同子块

[原始数值和来源](notes/batch631_H060_common_normalization_observation_4f20805d.json)。[方法](notes/H060_two_thickness_matrix_inputs_and_polar_moment_method_4f20805d.md)。只读历史0.8 mm M20实档16265353627和574重建0.6 mm M28实档16307489998；原0.6 mm历史M28仍未取回。低阶矩只用于原上极正权估计，不作新增验收门。另接收607 run48473397361/job148903013558物理ZIP16386897924，Step7 failure，10–12成功。原13步和952/2218块后的实际进展待原c8964ade…全核。

## Batch 632 — 657 的三次实测割线与历史进度复原

[原始数值和来源](notes/batch632_H080_local_curvature_and_closed_progress_registry_4f20805d.json)。622 的 i49–51 实际全步 sᵀy 均为正；与 627 方向资料合看，七个单位曲率最大/最小=1.0011641。8.9202e−7 只是假定满足条件的半径示例（652 维坐标），不是新步或接触力。R65 双仓拉取、631 两 job 身份已登记。

## Batch 633 — H060 八块原序合并及 265° 的同点差

[原始数值和来源](notes/batch633_first_eight_H060_and_unqualified_265_replay_4f20805d.json)。628 run48510694681/149027960649 首 8 块实测 58.0833 s，151→159/4436；尚未作物理接受。629 run48511871437/149032001607 的 265° 同点手指自由度梯度未逐位复现，首指力差约 3.55e−15 N，未开始新材料积分。逐项复核两档。

## Batch 634 — 五个软指场的开力、簧能和独立残差核对

[原始数值和来源](notes/batch634_five_finger_balance_checks_and_paired_bounds_4f20805d.json)。[逐点量](results/source_receipts/H150_five_soft_finger_fields_force_and_energy_crosscheck_4f20805d.json)：H2、H4、657、265°、275°这五个历史试算场，仅手指分量已分别为2e−5的2.66、77.53、114.96、3.04、1758.10倍。四项势能闭合到2.78e−17 J；0.8 mm三试算场指簧能占比50.89%–52.24%，不计作壳弯曲。265°首指差2个接触力末位，抵消后差524288个余力末位，两项原精确比较均失败。

## Batch 635 — 265°保留原三步与两次整对观测

[原始数值和来源](notes/batch635_retain_265_original_trial_and_both_finger_records_4f20805d.json)。原626实档、1937块及i3方向不动。629接触与手指总梯度的原始逐位比较均保留失败。仅对这一个锚点另判整对(d,gd,t)是否精确属于原来或629现场所测，随意混搭或第三种均停。恢复不算试点接受。

## Batch 636 — H020 软指自由295°接受第14步

[原始数值和来源](notes/batch636_H020_fourteen_steps_and_1540_tile_short_group_4f20805d.json)。631 run48516460140/job149047780319 全核607。i13两短点功差−5.49141e−11/−4.49209e−11 Nmm，均可降能；选第一点。每指.301002714 N，上矩−.00786360455 N·m。i14大组功差+.0554383/+.0140290 Nmm拒，短组1540/2218。

## Batch 637 — 0.6 mm 原 M20 恢复、六行核与极片矩

[原始数值和来源](notes/batch637_H060_low_original_matrix_and_discrete_moment_check_4f20805d.json)。631实档的A、H0逐位命中原M20。六行核广义刚度比.42198219–.7499999998；极片正权矩的六行差估计5.96638e−6。原M28未找回。仅诊断615原总力，不积分。

## Batch 638 — H060 原八块实核至159；续三个互斥区间

[原始数值和来源](notes/batch638_verified_159_H060_first_three_material_lanes_4f20805d.json)。633 run48517873136 两档全核。H6首八块有序合并69584 B/feb98bb7…，未新增接受场。265°原三步和工作保留，629恢复通过数0。R66双pull10:07:13/17 UTC，三README不变。 同一活ψ最多四张原三角表；计时待实际读回。

## Batch 639 — H060原M20低阶力实测；H020原参考场恢复中断

[原始数值和来源](notes/batch639_H060_original_low_projection_and_H020_restore_4f20805d.json)。637完整成功，低阶对偶量7.07608e−7，原2961列共同上估2.27102e−5。M24限制、M28全阵raw均不符。21–24/25–28阶物理力二范数3.82021e−5/5.29692e−5；不能直接当旧W投影。当前真实新增24列最大.0772180未过。636在取15927187326中断，原14步1540块仍为已核末场，先读回整档。

## Batch 640 — H020原1931空间的三份真实档案保全

[原始数值和来源](notes/batch640_H020_K36_source_archive_recovery_4f20805d.json)。636在K36原1859档15927187326获取处中断。后继三个1931实档先按官方身份保全：15931550500、15941265722、15955431059，均不替代旧参考。639 run48527755544仅读636。

## Batch 641 — H020原位添加的四个膜峰窗口及4096实档

[原始数值和来源](notes/batch641_H020_saved_1931_control_chain_4f20805d.json)。1859进度的根源与原15699112427逐项同；1931原512的pressure_summary.frame与progress.model_contract同、回链到同一原1859终点。A/W/H0与四个窗口按原签登记，未恢复1859矩阵。640 run48528058559保全早三档。

## Batch 642 — H020原始自然态输入逐级比对与R67

[原始数值和来源](notes/batch642_H020_original_reference_and_dual_pull_4f20805d.json)。R67双仓实际pull于10:47:53/59 UTC完成，主规则及课题规则逐一比对未变。H2在旧归档15927187326不可取后，只请求K12起的原自然态矩阵，不解1859平衡场。按K12、16、phase16、bulk20、20、bulk24、24、28、32、36逐项核登记；签名不合即停，未取得结果。

## Batch 643 — H060原配对材料后三区间与H020短步差值

[原始数值和来源](notes/batch643_H060_lanes_and_H020_paired_work_4f20805d.json)。638原三区间现场步骤见登记；后三区间仅请求[2298,4436)，沿用相同原场、两试点及工作规则。H2在i12/13两短候选的配对功差为6.50343e−13/9.99326e−12 Nmm；普通相减与配对差的两点绝对值和占间隔2.149%/.305%，两次排序同，非独立误差界或2%网格门。i14两短点尚无整组决策。642 run48530552693/job149096628953 仅准备H2自然态原始输入。

## Batch 644 — H020原材料坐标与保全档读取；历史发布回执

[原始数值和来源](notes/batch644_original_H020_material_input_checks_and_historical_records_4f20805d.json)。H2原1859场不重算。依原控参和四窗，用逐级同签K36原阵和旧512边块恢复1931；原1024/2048场及4096实际力仍按原入口验。脚本待归档绑定，尚无新接受。638三项进入计算，643 run48530758942后三区间已派。35份旧行政记录固定在6da6aa19…，含双入口及索引净省548029 B。R68两仓实pull，规则未变。

## Batch 645 — H020六个原档实核；636整档读回未过

[原始数值和来源](notes/batch645_H020_six_original_archives_and_failed_restore_read_4f20805d.json)。640和641实档16400130107/16399442589，原六档长度与SHA均回写相等。639核636整ZIP及两处借读，原物理入口凭据缺失，完整读回失败。未产生可替换631的新场。

## Batch 646 — 原肩部位置与两阶导数的角组核对

[原始数值和来源](notes/batch646_sampled_two_derivative_angular_groups_4f20805d.json)。沿用原方位和径向点，单独比较原逐64角程序、当前单角组三角表和整排准备后仍逐64角相乘的版本。仅几何，不改在算工况。

## Batch 647 — H020 K12三矩阵逐位差与控制行定位

[原始数值和来源](notes/batch647_H020_K12_actual_input_difference_and_literal_control_tests_4f20805d.json)。642 run48530552693/job149096628953 的首差在K12：A、W、H0均不等，58.4044 s；K16以后没有判值。冻结源同，几何y0及权重与615原记录同。不能因不等断言物理量不同，也不能据此恢复旧坐标。646 run48533269772 几何对照单列。

## Batch 648 — H060去程110°至125°的同角两手读数

[原始数值和来源](notes/hand120_4f20805d.md)。固定指距、下端自由。120°腰指7.36537 N、端指10.54775 N（10 mm）。110°至120°的有号外功，10°/5°梯形差1.417%，仅为同组已算点的局部积分比较。

## Batch 649 — H020独立极片约束空间与自然刚度量尺

[原始数值和来源](notes/batch649_measure_separate_H020_K12_through_K36_natural_chart_4f20805d.json)。由642已见的K12三矩阵逐位差出发，另量同一组极片整体约束的可动子空间。分开登记K12至K36各级实际矩阵和原签；不代填原坐标。

## Batch 650 — H020软指自由295°两原试点续余678块

[原始数值和来源](notes/batch650_resume_the_same_H020_two_material_points_at_1540_4f20805d.json)。631签607的14/01，两点位置、补偿功和材料梯度载自原档；只接1540/2218余段。649另测自然空间，不将它放进原14步。

## Batch 651 — 原肩区角向乘积对照的顺序修正

[原始数值和来源](notes/batch651_original_angular_subexpression_order_and_controls_4f20805d.json)。646 run48533269772/job149105980659 在变换前置检查退出，完成0组；已离线复现长替换含短替换导致次项拒绝。

## Batch 652 — H060固定自由80°两环方向、两手与三个积分源

[原始数值和来源](notes/H6_80.md)。近腰两环幅比1.08946、半角−61.5489°，距目标18.4511°。七项相邻积分差最大.004805%以下，新增方向未驻。R69双仓实拉[48435283307/19](results/runs/48435283307/extension-19-rules-refresh/output/rules.json)，根规矩未变。

## Batch 653 — H060三源同点总力与留存84列

[原始数值和来源](notes/batch653_H060_same_point_three_total_forces_and_retained_columns_4f20805d.json)。主源4203维切片1d4cbf17…，全4227维702724df…与615实测同。另两源有梯度、原余力及接触标量，无历史接触向量签名。

## Batch 654 — 同会话既有中间回执的可达性核对

[原始数值和来源](notes/batch654_existing_intermediate_direct_name_check_4f20805d.json)。仅查原650树的79件候选、同路径Git摘要和直接文件名引用；不调整原件或原数。

## Batch 655 — H060固定自由80°首段双点实算与原档核对

[原始数值和来源](notes/batch655_first_H060_713_material_blocks_and_original_archive_request_4f20805d.json)。638 run48527356609/job149085615761 六段[159,872)均正常结束，713次block、23个存储组。仅其计时，未核新点。

## Batch 656 — 已完成中间回执与原文恢复

[原始数值和来源](notes/batch656_reversible_intermediate_receipt_capacity_4f20805d.json)。654真实清单及独核未挂载工作流，32件直接引用只在历史计划、接收脚本和位置表。当前路径给原文固定链接，三签均与650树同；工程入口先恢复原字节。无新求解。
