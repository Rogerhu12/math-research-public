# q151 工程复现入口

会话 Mech-q151-4f20805d-20261202。[截至556完整复现说明](https://github.com/Rogerhu12/math-research-public/blob/15c7cd2ee321c1383bce5f5c7c90407a43f678e2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)（26910 B，SHA256 `600d2e3ee1dcad06ef86656facb4eb7c40b30080c7050c00a0dd1b91f77ff3f0`，Git blob `85101693e1617f9d390e5af369321f902a8cceee`）；包含各历史运行的原命令、实际归档、来源与恢复办法。[报告](REPORT.md) · [当前运行](HANDOFF.md) · [原验收缺口](notes/global_4f20805d/GAPS.md)。

## 模型、参数与执行

H150/D150、PA12 E=1300 MPa、ν=.38及几何非线性、材料线弹性Koiter保持；原归一化驻定2e−5、相邻两级相对差2%保持。已接受结果直接引用。每个当前job的脚本与完整CLI参数见[extension_jobs_4f20805d.json](parameters/extension_jobs_4f20805d.json)，job内的参数文件另以SHA256绑定实际输入。按本仓库既有q151 Actions工作流，将{task}替换为本工程目录绝对路径，{cache}/{grid}/{out}替换为不同的工作目录，以该job的script和args执行；令牌只在原生CLI环境或已有Actions secret中使用。未来运行/归档标识为空时不代表已执行。

557已派三个计算job：H040软/自由270°七步与1082块续算、H080固定/同步返310°十一受理步与13块续算、H040固定/同步返105°保存方向标量读取。558当前两个读取job见文末。真正物理父档、读取器档和交付档的角色按各plan区分；续算不把纯读取器当作新的物理求解来源。大数组留在Actions，Git只存脚本、参数、小JSON/CSV/PNG和哈希；不提交PDF。

## 当前源的恢复顺序

既有Step5进行源码检查，322份历史源码沿用原恢复器。普通工况的第一Step6在原恢复流程中依次调用page2的163项历史依赖恢复与page3的151份历史源记录恢复，随后执行原语义页和原运行档恢复。它们均核原bytes/SHA/blob以及当前位置三签，只改工作树，Git索引保留位置版本。原14个确切CASE早退维持，并仅为本批R34原JSON交付加第15个CASE；当前物理程序和验收条件不由这些位置记录改变。

三个当前恢复器与注册表分别为scripts/restore_registered_historical_reception_sources_4f20805d.py及parameters/registered_historical_reception_source_locations_4f20805d.json、scripts/restore_registered_historical_reception_sources_page2_4f20805d.py及parameters/registered_historical_reception_source_locations_page2_4f20805d.json、scripts/restore_registered_historical_batch_records_page3_4f20805d.py及parameters/registered_historical_batch_record_locations_page3_4f20805d.json。各固定源与此前全部签名以[截至556完整说明](https://github.com/Rogerhu12/math-research-public/blob/15c7cd2ee321c1383bce5f5c7c90407a43f678e2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)及本次实际Step6源码为准。当前科学actual/restore与正在消费的物理源不改写为位置。数值输入进一步按各自原reader的完整签名核验。

两库规则任务实际部分克隆并pull main，每次比较根及课题README，有变才读差异。所有写入仍限本工程目录；不改课题README、QUEUE或研究会话。原生终端不可用时Actions继续，集成仅传整件小于100000 B的普通UTF8，不传大数组、分片或编码数据。遇限流统一退避，按真实main合并非重叠变更且不强推。

## 557：原场、保存方向标量和两项接触续算

[本批参数与来源](notes/batch557_actual_H040_fields_and_preserved_contact_continuations_4f20805d.json)登记555实际run/job/源提交、六份整件JSON及42→50、6→7前缀核验。REPORT的[q151-11]改指[当前四场小回执](results/source_receipts/held_fields_after_555_H040_readbacks_4f20805d.json)，原完整四场回执仍保留。H040固定只运行read_H040_return105_completed_total_direction_scale_records：实际ZIP16280053183先核67886 B/cfb5eb46…，内NPZ20837 B/4b5a70d0…及完整UTF8 122422 B/aa769679…在Actions核验，Git只交付小于20000 B的原标量语义摘要；不把大JSON分片传回，不重算旧reader、积分或平衡。

H040软按5份新参数链续原i7的1082块；内原父档和接收来源更新，transport.previous_reader仍为原a27f2c84，物理476b入口和原功/余力门不改。H080同步helper把四个允许替换的全局名与三条历史源替换分开定义；仅54 B代码修复、签名链同步，原11步/13块与当前数组检查不动。

容量第三页现18项。原前15项仍取dd403dbb…，新三项取15c7cd2e…；entry_sources限定登记名及40位提交，分组核原Git blob后只git restore --worktree，再核完整原bytes/SHA/blob。旧文完整保留，第一Step6调用顺序不变。下一批真实执行与R34实际pull回执须从官方输出填入，不能从已受理请求推定。

R34交付参数receive_R34_rules_JSON_from_the_original_completed_pull_4f20805d.json绑定实际run48067951205/job148292263998/attempt34与原ZIP16283546013。仍用原6d95206a完整JSON读取器，0新pull/积分/平衡；两Step6仅加入这一确切CASE，逆删该行即各原完整源码。官方日志先确认实际两库pull发生于12:22:40–12:22:48 UTC，精确completed_utc须取原rules.json；在此之前按较早12:22:40安排下一13:02:40请求、13:22:40期限。

## 558：两项已有数据的真实读取

当前master只运行measure_H060_archived_pose_rows_before_reading_the_embedded_field_geometry_4f20805d及read_H080_soft_sync90_657_after_the_541_recent_total_gradient_continuation_4f20805d两job；完整script/args均在parameters/extension_jobs_4f20805d.json。前者plan0cebe1ea…绑定556实际STOP、547/554两个真实原档与现545嵌套源；后者plan36094488…只绑定实际541执行和归档，不改变原pure主体。两者均0新平衡/材料积分，实际新数须从输出回读。

H6逐阶段保存：两归档矩阵→真实4197子场作用→freshM20→已存F51辅助行差→完整物理六积分；任何后续读取停止仍留下前面的真实量。M20→24原非零相对差和原行范数分母保留；只有完整M28 raw真正命中原登记才保存为“原矩阵”。原B/H六数组缺失时不计算其差值，原84项中实有78项逐raw核验。其余原source、几何、嵌入及已存TOTAL检查不动。

第三页18→34，新增16个results旧核对记录的确切basename，原18项与三项entry_sources不变，新增默认源dd403dbb…；helper只增这16名及results父目录检查，逆改登记两常量与作用域即恢复原5714 B/ef47a498…。原文与当前Git身份均核验；恢复仍只改工作树，不执行旧reader，不重算已接受结果。位置文件和表保留每件原bytes/SHA/blob。

## 559：完成观测的来源与输出位置

[559来源](notes/batch559_actual_model_scale_and_pose_evidence_with_output_capacity_4f20805d.json)列真实H4尺度7190 B/1b0b90da…及H6完整观测24026 B/e304dfc6…，两者均来自已完成原作业，未新增材料积分或平衡。H4策略改动只拟作用于尚未保存i≥51方向；实际新代码和运行尚不在本提交，不能把方案算成改善后的结果。

第三页34→74；新增40个闭合Q1–5读取/核对JSON，每个完整原文已按固定dd403dbb…逐件UTF8读并与当前Git身份核对。原34行和entry_sources不变，helper只在确切basename集合追加40名及替登记两常量，逆删恢复原7073 B/c2e22be8…。没有当前手持actual/restore改为位置，原门与master保持。恢复后的旧正文在工作树，索引仍短位置；不要重跑已接受计算来填这些历史文件。

## 560：657真实原档交付

master唯一job receive-H080-sync657-original-558-successful-reader-JSON。参数55c63bd1…绑定原run48306190196/job148311181508/source2d51e9d9…、ZIP185361 B/5ca4868f…及原10789733…读取器的完整plan/job。233fdd87…薄入口仅改6d95206a.run的ZIP/合计预算两个完整唯一边界；逆替换等于原函数，原collect、download、write_exact保持。两Step6只新增该CASE以跳过无关数值恢复；各旧完整源码三签在[560记录](notes/batch560_deliver_the_original_successful_657_reader_JSON_4f20805d.json)。输出original_558_reader内保留原文件名和正文，实际总JSON bytes由交付回执给出，预算上限不作为实际大小。

## 561：保存点的两个物理续算

master含H040-return105-50-steps-1036-tiles-and-future-model-quality-radii及H060-free80-F51-move-the-545-field-in-all-4221-allowed-coordinates。各自完整job/plan和源码三签列[561记录](notes/batch561_future_H040_radius_updates_and_full_H060_physical_motion_4f20805d.json)，原270分钟存档时限保持；时间到保存工作，不作为工程完成。

H040新policy b3aa5aef…直接引用原c2a3ee0e…完整64字符政策SHA；计划9a8c3b87…的received/archive/root/previous与原d1439abd…完全同。只在原函数的唯一接点恢复未来TOTAL半径更新，逆替换核原源码；旧i50仍受旧规则。新逐方向JSON在原HISTORY恢复范围内，未提交方向只有尚无trial/decision时可补policy，已作决策不能缺源。未来pure模板2080932e…尚无运行/档号，须实际获得后填。

H060计划d445e133…完整旧场与科学source项同原61cf9faa…；新坐标从原完整物理basis建立，实际A/Q/H0及原108列分开记身份。自然H0先按33个128行块保存并与旧登记比较；之后的行预算不挡自然矩阵计算。旧高列未逐值取回时，正权/极向谐波及冻结几何杠杆给保守有限精度估计，不把F27角向观测冒称旧M28权重。无法支持旧尺度时保留unsupported并继续真场，原验收不替为新Q尺度。344f7d9c…pure核每点六积分、真实恢复/配对功及原门，未来模板6117292f…运行字段留空。数组仅存Actions并登记哈希。

## 562：48步实场与局部积分精度

[657当前数值与来源](results/source_receipts/H080_sync657_48_steps_and_local_source_precision_562_4f20805d.json)直接派生自560交付的原558 reader JSON；物理源仍541/run48254214494/job148131885693/source2743bcc0…，不是交付或pure的新平衡。实际原ZIP16283086406/8562511 B/40522801…，pure10789733…/plan36094488…；24原JSON固定ba0b99d6…，交付回执9779 B/4e4dc75f…。当前48步和i48未决候选分别保持源身份；旧42步原前缀完全相同。普通势能相减的ULP诊断仅由原标量算术得到，没有重算配对功或认定新平衡。

局部16/32阶观测正准备，尚无新run/结果。需复用当前接受点的uniform2218与原矩形数组的原节点基线，只对原95正子域补高阶积分，使用独立rule/owner；不能复用末i48不同点的21/95。原源低阶不充分时不能把“低阶也驻定”增作新门。未来任何新源、数值坐标或配对功更改均须真实版本与原2e−5/2%条件相容；当前记录仍未收敛。

历史位置表74→114，本批40正文固定dd403dbb90088c9af8428efa49d846a727eeb37c，原表74项与三项来源覆盖不变。helper仅新增40确切results basename及表bytes/SHA两常量；逆改恢复原9916 B/2bfff7fb…。读取老正文时按表核当前位置、固定Git路径和恢复后bytes/SHA/blob，仍只改工作树。没有执行老计算；当前actual/restore未转换为位置。master保持561两原物理续算，源码/参数及本批逐件签名见[562记录](notes/batch562_actual_657_field_and_local_source_precision_4f20805d.json)。

## 563：只补当前657点的16/32正子域

master本批唯一job measure-H080-sync657-same48-field-positive16-32-and-saved-arrays；script为scripts/measure_H080_sync657_same_48_step_field_on_positive_16_and_32_rectangles_4f20805d.py（27127 B/2e9bf0f4…），plan为parameters/measure_H080_sync657_same_48_step_field_on_positive_16_and_32_rectangles_4f20805d.json（2837 B/290f570a…），完整CLI见同stem的_job.json。实际run/job与结果须从官方输出回读，提交不是数值成功。

收到原actual/restore后，恢复740件原工作并逐签保留；以原8fe内层与真实冻结几何构造完整fresh frame，但在原initial measure前返回观察。原均匀重积、旧4/8积分和求解入口均禁止，已有natural/material input必须存在。当前2218块和95矩形row0/witness复用；高阶在独立same_current_positive_16_32目录保存真实rule/owner、逐域cursor与16/32向量。若时间停止，STOP只报实际done/total和哈希。

两附属统计仅读已有数组，分别保存available、实际error或observations；任何缺失不填猜值。核心当前点、740成员、规则、frame、uniform/rectangle payload仍强验，不能因附属统计失败放宽。既有652坐标norm不是实际657系数或采样位移；映射重放只报告真实差，未做新接受步。原2e−5和2%不增加矩阵条件数或旧低阶驻定门。

preload表23423→24874 B，SHA a34c929d…，只有第11项新worker；原10项与native路径完整不变。helper仍8360 B，文件SHA为9689d54a…；仅将REQUEST中的表SHA换为a34c929d…。原Step5/Step6流程无新增旁路。两561物理工作继续；REPORT仍以已实际回收的48步为准。逐件bytes/SHA/blob及逆改核对见[563来源](notes/batch563_same_field_positive_rectangles_and_saved_array_observations_4f20805d.json)。

## 564：历史源记录114→151

本批37件旧Q1–5根级JSON均与固定dd403dbb…原文逐长度/SHA256/Git blob核同；位置表46337 B/80497dce…，恢复器14794 B/b241884a…。旧114行和三项entry_sources逐字保持，新增37个确切basename，反向去掉新名并恢复表两常量即原helper。仍只git restore --worktree，不执行旧读取器或重算已接受结果；索引保留位置。当前科学actual/restore及563正矩形脚本/参数保持，完整三签见[564来源](notes/batch564_registered_historical_results_and_current_observation_execution_4f20805d.json)。

563实际run48319388235/job148357542866，输入Step5成功、恢复Step6于14:04:57 UTC开始。actual16/32尚空；作业启动不能当作精度通过。

## 565：只重派已中断的H060原合同

本批master唯一H060-free80-F51-move-the-545-field-in-all-4221-allowed-coordinates，直接复制561的完整job。worker afa8bfb6…、plan d445e133…、270分钟及所有CLI逐项相同。561原H6物理Step7已cancelled且0artifact；原job重派接口因该workflow仍在运行而拒绝，因此新run独立承接原545，不取消或重跑H4。新执行身份由真实GITHUB_RUN_ID/SHA记录，后续reader只绑定实际完成档。

未绑定的scripts/pair_H080_sync657_future_trials_on_the_original_uniform_and_positive_rectangles_4f20805d.py（20327 B/8c2c5240…）只是后续实现。原20f6 uniform、ddbf rectangles、5a766 row、9012 tensor与3867619双移动中心组件按完整SHA签定；纯函数不带CLI、job、source选择或接受分支。本批H6不调用它，563观察不调用它。未来source绑定须来自实际16/32结果；旧rect8割线只能明确作近似预条件信息或保留原档，不能冒称新规则真实端点差。

helper的原tile/span检查点同时提交E/g/极值与真正配对功，重入只重做未提交单位；每分量的六个带符号sum/error用于最终12项+接触+簧总功，展示float不回流。当前仅源码审阅，未执行Python；每个新使用者仍须记录真实operator、双端点、规则、source_epoch和实际脚本身份。[565来源](notes/batch565_restart_interrupted_H060_and_preserve_unbound_paired_work_4f20805d.json)保存全部签名与取消/重派证据。

## 566：只读548实际归档

唯一job read-H080-free50-548-total-gradient-field-and-material-cursors；原reader ed2ba867…不改，plan为parameters/read_H080_fixed_free50_after_the_548_total_gradient_continuation_4f20805d.json（1960 B/8bce500d…），job465 B/12243407…。与原1516 B模板543592a9…相比，严格仅expected_execution和archive改为官方实际值。CLI沿原530 job保持--plan、--plan-sha256、--out、--grid-dir，恢复项与原548 physical plan2709 B/f21e65ad…不变。原STOP、原始接受历史和材料游标以此次实际JSON为准，不由workflow failure推断。

565同合同H6实际run48325872868/job148380780371已进入恢复；本批纯读不取消H6、561 H4、557两工况、550两邻点或563同点观察。各完整来源见[566记录](notes/batch566_read_original_H080_free50_archive_4f20805d.json)。

## 567：原265°/275°新坐标归档的纯读

两个job为read-H080-soft-free265-after-the-550-physical-coordinate-continuation及对应free275，均调用原scripts/read_H080_neighbour_equilibrium_in_explicit_physical_coordinates_4f20805d.py（19888 B/0e1350b2…）。参数为parameters/read_H080_soft_free265_physical_coordinate_field_after_550_4f20805d.json（1315 B/5d608566…）及free275同名参数（1315 B/41fe43a2…）。完整CLI见同stem _job.json。与原756 B模板逐字段核，只有运行号、官方档、step和case被填写，原physical plan/job保持。

真实STOP、original_scale_support及current指针固定在8b7d91fd…的原550输出。这里只读原档，不重建自然H0、不做新材料积分或平衡；原2e−5和相邻2%不变。[567记录](notes/batch567_read_actual_H080_two_neighbour_archives_4f20805d.json)给出每件完整bytes/SHA256/blob及真实输入。566 free50、563高阶源、565 H6和其余物理任务继续。
