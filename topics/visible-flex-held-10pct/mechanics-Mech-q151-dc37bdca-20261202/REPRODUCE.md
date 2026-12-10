# q151 工程计算复现

会话 Mech-q151-4f20805d-20261202。[截至567完整原文](https://github.com/Rogerhu12/math-research-public/blob/b2de4ee934ef1b396ce9af4a441f14d77777f278/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)（17641 B，SHA256 `b7f9b756a0656ccbf7c90938955e8108e66c19ecf83a672824efb05fc52c3d39`，Git blob `1d6751330b122e76ec2038242e5ccaf41499b674`）保留全部较早记录与固定来源入口。当前工程模型、已接受数值和原验收见[REPORT](REPORT.md)，剩余计算见[HANDOFF](HANDOFF.md)与[GAPS](notes/global_4f20805d/GAPS.md)。

## 565：只重派已中断的H060原合同

本批master唯一H060-free80-F51-move-the-545-field-in-all-4221-allowed-coordinates，直接复制561的完整job。worker afa8bfb6…、plan d445e133…、270分钟及所有CLI逐项相同。561原H6物理Step7已cancelled且0artifact；原job重派接口因该workflow仍在运行而拒绝，因此新run独立承接原545，不取消或重跑H4。新执行身份由真实GITHUB_RUN_ID/SHA记录，后续reader只绑定实际完成档。

未绑定的scripts/pair_H080_sync657_future_trials_on_the_original_uniform_and_positive_rectangles_4f20805d.py（20327 B/8c2c5240…）只是后续实现。原20f6 uniform、ddbf rectangles、5a766 row、9012 tensor与3867619双移动中心组件按完整SHA签定；纯函数不带CLI、job、source选择或接受分支。本批H6不调用它，563观察不调用它。未来source绑定须来自实际16/32结果；旧rect8割线只能明确作近似预条件信息或保留原档，不能冒称新规则真实端点差。

helper的原tile/span检查点同时提交E/g/极值与真正配对功，重入只重做未提交单位；每分量的六个带符号sum/error用于最终12项+接触+簧总功，展示float不回流。当前仅源码审阅，未执行Python；每个新使用者仍须记录真实operator、双端点、规则、source_epoch和实际脚本身份。[565来源](https://github.com/Rogerhu12/math-research-public/blob/e18d4feb4f91d48ec0f610c04135b811dcf71658/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch565_restart_interrupted_H060_and_preserve_unbound_paired_work_4f20805d.json)保存全部签名与取消/重派证据。

## 566：只读548实际归档

唯一job read-H080-free50-548-total-gradient-field-and-material-cursors；原reader ed2ba867…不改，plan为parameters/read_H080_fixed_free50_after_the_548_total_gradient_continuation_4f20805d.json（1960 B/8bce500d…），job465 B/12243407…。与原1516 B模板543592a9…相比，严格仅expected_execution和archive改为官方实际值。CLI沿原530 job保持--plan、--plan-sha256、--out、--grid-dir，恢复项与原548 physical plan2709 B/f21e65ad…不变。原STOP、原始接受历史和材料游标以此次实际JSON为准，不由workflow failure推断。

565同合同H6实际run48325872868/job148380780371已进入恢复；本批纯读不取消H6、561 H4、557两工况、550两邻点或563同点观察。各完整来源见[566记录](https://github.com/Rogerhu12/math-research-public/blob/e18d4feb4f91d48ec0f610c04135b811dcf71658/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch566_read_original_H080_free50_archive_4f20805d.json)。

## 567：原265°/275°新坐标归档的纯读

两个job为read-H080-soft-free265-after-the-550-physical-coordinate-continuation及对应free275，均调用原scripts/read_H080_neighbour_equilibrium_in_explicit_physical_coordinates_4f20805d.py（19888 B/0e1350b2…）。参数为parameters/read_H080_soft_free265_physical_coordinate_field_after_550_4f20805d.json（1315 B/5d608566…）及free275同名参数（1315 B/41fe43a2…）。完整CLI见同stem _job.json。与原756 B模板逐字段核，只有运行号、官方档、step和case被填写，原physical plan/job保持。

真实STOP、original_scale_support及current指针固定在8b7d91fd…的原550输出。这里只读原档，不重建自然H0、不做新材料积分或平衡；原2e−5和相邻2%不变。[567记录](https://github.com/Rogerhu12/math-research-public/blob/e18d4feb4f91d48ec0f610c04135b811dcf71658/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch567_read_actual_H080_two_neighbour_archives_4f20805d.json)给出每件完整bytes/SHA256/blob及真实输入。566 free50、563高阶源、565 H6和其余物理任务继续。

## 568：已完成观察及明确的读取修复范围

563实际源/参数为2e9bf0f4…/290f570a…，run48319388235/job148357542866；ZIP16296193798为8604326 B，SHA256 b4f77d5138f7e1bd072b2a9bcea148aaec71f29b105a2506bc2967235875aae6。当前16/32结果、原740身份、保存的H650尺度及可选读取错误均在[同点来源](results/source_receipts/H080_sync657_same_48_steps_positive16_32_568_4f20805d.json)列完整三签。保持原uniform/4/8及当前16/32，不再调用积分器重做已完成量。后续只读方向/试点的命名payload，并存实际W的数组哈希；新脚本/参数尚未派发，本批无新job。

第三页151→156，表48544 B/d11f8519…、恢复器15315 B/42ae00cf…；原151行、默认dd403及既有来源不改。五新notes完整原文固定b2de4ee9…，恢复器仅两表常量和五名明确白名单变化，逆补丁逐字等原14794 B/b241884a…。只恢复原文到工作树，不执行旧计算。原数、PNG、科学actual/restore均保持。完整文件和校验见[568记录](https://github.com/Rogerhu12/math-research-public/blob/e18d4feb4f91d48ec0f610c04135b811dcf71658/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch568_actual_positive_sources_and_preserved_historical_records_4f20805d.json)。

## 569：真实工作续接及两个纯数组观察器

两个物理job沿原scripts/contact_H080_soft_neighbour_equilibrium_in_explicit_physical_coordinates_4f20805d.py，参数分别contact_H080_soft_free265_continue_one_accepted_coordinate_step_and_1962_material_tiles_4f20805d.json（17011 B/a0c8e477…）和275对应1567文件（17027 B/4b9763ec…）。原270分钟、材料规则、坐标及尺度预算不变；只增加原restore给出的continued对象。未来pure模板尚不填未发生的run/archive。

H020纯读沿原17967 B/dc424cd9…reader，参数1624 B/2154c87b…、job486 B/e42ab7b5…；只绑定真实551档3147167 B/57366129…。不会重积原物理场。

657只读worker22749 B/79a3df06…、参数6698 B/ab63fb5b…、job610 B/bddf2847…。原563 run的16/32 shell/projected数组直接按ZIP及payload核；唯一named payload适配局限试步代数读取，原list材料校验保持。完整W先保存并核raw/文件哈希，随后原i43/i48实际Δx/Δd/ULP和全W、末三列投影尺度分开统计；abs-product比值不是舍入上界。native表12行保留前11行，仅新worker签名增加，helper仅对应REQUEST SHA变化。

H080自由50°模型观察器21769 B/70002cee…、plan3368 B/fbbe2870…、job489 B/1d525bf6…；从566原完整gzip获得19条来源，再核548正式ZIP、model/direction/trial payload和决定。原scale/R/unscaled_norm与本观察器重算delta范数分列；由同一inverse-BFGS模型推得的预测只是模型诊断，实际paired_work留null，不新增source或方向。本批全部完整签名、实际来源与CLI见[569记录](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch569_actual_held_fields_and_registered_readonly_diagnostics_4f20805d.json)。

两个既有恢复入口只给read-H080-free50-548-saved-model-scalars-and-ordinary-decisions增加一个精确CASE，反向去除逐字等原文件；新两件8175 B/e9b73398…、96129 B/92725bad…。该观察器的原source、前后readback、下载器都已在最新树按SHA整件核对，完整gzip与固定原提交同Git blob，所以该CASE无需数值档恢复；其余CASE保持。

## 570：原workflow任务名预检

两邻点job现为H080-soft-free265-continue-one-step-and-1962-material-tiles与275对应1567（各59字符）；job分别542 B/ec22364d…及542 B/d651fb7b…。原plan的a0c8e477…/4b9763ec…和全部CLI保持，future仅更新physical_job SHA（774 B/1a71dc7c…及774 B/edd10e15…），execution/archive仍null。master570含同五个任务，按原workflow的非空不重复名称、CASE/script正则与字符串argv逐项预检。原569计划失败没有可恢复的新数值产物；本批原工作继续，不改workflow或模型。详见[570记录](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch570_original_case_name_contract_and_unchanged_numerical_jobs_4f20805d.json)。

## 571：八份行政原文的精确恢复

第三页新增八项均只指向e18d4feb4f91d48ec0f610c04135b811dcf71658的完整原件，按大小、SHA256和Git blob恢复到原相对位置；不执行旧计算。原156行和既有来源逐对象同。当前actual/restore/新模型观察器原输入保持完整，570主清单未改。逐件旧新签名及逆补丁校验见[571记录](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch571_exact_historical_administrative_records_and_rules_R39_4f20805d.json)。

## 572：复制原模型JSON，不重算观察

唯一job receive-H080-free50-original-570-saved-model-JSON（49字符）直接调用scripts/receive_complete_JSON_outputs_of_registered_completed_jobs_4f20805d.py（9381 B/6d95206a…）。plan2252 B/a65f3fca…、job422 B/415d9d1e…只绑定原570实际job、archive和source，原模型worker21769 B/70002cee…及plan3368 B/fbbe2870…登记不变。原JSON复制到original_570_model_reader，附每件完整大小/哈希；required主件是H080_free50_actual_saved_recent_models_and_ordinary_decisions.json。两个既有恢复守卫仅再添这个精确只读CASE，反向去除逐字等8175/e9b73398…和96129/92725bad…，其它CASE不变。

第三页表56674 B/0a46b5bd…、helper17054 B/8826a998…，新增15个历史根级收据的完整dd403来源；原164行及单件来源不变。历史数值、unfinished/prefix标签与已接受结论均按原件保留。完整三签、当前运行和原门限见[572记录](https://github.com/Rogerhu12/math-research-public/blob/39705b0648ab17787ec0a16c040f4354faf7e513/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch572_receive_original_model_JSON_and_preserve_historical_contact_receipts_4f20805d.json)。

## 573 已存模型与原工作续算

`export_H080_free50_recorded_model_scalars_573_4f20805d.js`接受工程目录内原模型JSON路径及目标CSV路径，先核5fc21814…全文SHA；输入固定在run48342876840的original_570_model_reader，输出`results/H080_free50_saved_model_scalars_573_4f20805d.csv`（3922 B/ba2aa70e…）。只抽取原19行，无新积分。新H8真实外层`contact_H080_fixed_free50_restore_conditional_radius_growth_after_direction53_4f20805d.py`保留53接受步及未决i53，独立pure核原ed2记录和未来radius记录；H2原0aed入口续12步/1896块。完整请求和哈希见[573清单](https://github.com/Rogerhu12/math-research-public/blob/39705b0648ab17787ec0a16c040f4354faf7e513/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch573_actual_models_and_retained_H020_H080_continuations_4f20805d.json)。

## 574 有序自然切线与只读定位

H6 `accumulate_H060_M28_original_natural_tangent_in_ordered_stages_4f20805d.py`用固定20分钟软阶段，保存`natural_M28/ordered_checkpoint.json`所指未对称33行块；阶段时间含setup，只在完整两meridian批后退出，可能超过20分钟一个批和写盘时间。实际归档交独立pure核后，下一请求的continued仅引用真实前档，跳过已完成原批。完整84批的final_matrix再接回原物理框架；各数组仅Actions和哈希。

657 `read_H080_sync657_full_W_and_saved_arrays_with_preserved_geometry_4f20805d.py`先恢复登记原geometry ZIP，随后原已完成16/32数组观察。两邻点`diagnose_H080_neighbour_same_point_physical_replay_4f20805d.py`仅比较原saved/live/repeat力；其5件与20分钟CLI明确注册，无search。主清单四job均符合原80字符CASE规则。历史41正文经第三页220项完整恢复，定位不替代原JSON。源码/参数/实际来源见[574记录](https://github.com/Rogerhu12/math-research-public/blob/39705b0648ab17787ec0a16c040f4354faf7e513/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch574_ordered_natural_tangent_and_exact_same_point_diagnostics_4f20805d.json)。

## 575 完成H0后的接回

`deliver_the_completed_ordered_M28_reference_to_the_mobile_F51_frame_4f20805d.py`保留原afa8物理入口，仅接管原frame的target_M28_H0读取。模板中的completed_natural_stage必须由真实complete84/84 pure输出与正式ZIP填写；目前null且无job，不能把模板当执行结果。首交完整原stage INDEX及33块保存到原coordinates目录，后继由原restore继续携带，不依赖旧stage档永远在线；若来源或任何成员不符则失败。原H0比较、Γ1024和全部物理门继续由原函数判定。

## 576 原输入与只读合图

Free50仍用573原job；精确geometry输入现在与native一样分有token准备和无token安装，backup与目标原ZIP两层全签，原消费检查保持。657自带同原件物化的入口不变。

`plot_six_complete_Q3_lobe_amplitude_histories_4f20805d.py`从原6个完整CSV抄index/degree/leg/C_mm/C_over_C0；每组145行均核原双源驻定标记，原2.5°顺序和转向节点。画线只连接原值，不补点或重新归一化。PNG及小表待实际Actions回读后链接到原六组曲线note；原空间/角步限定仍在REPORT。完整源与哈希见[576](https://github.com/Rogerhu12/math-research-public/blob/39705b0648ab17787ec0a16c040f4354faf7e513/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch576_exact_original_capture_input_and_six_complete_phase_histories_4f20805d.json)。

## 577 已完成自然矩阵的纯读

自然矩阵job为read-H060-M28-complete-84-natural-batches-and-33-final-blocks；原reader121f0776…不变，plan1451 B/a2e0ea82…、job445 B/3638c3fd…只填574真实执行三元组、正式归档和实际Step7结论。输出actual_H060_original_ordered_natural_tangent_checkpoint.json与restore回执，完整84批才给final_raw。它读取66块并核原对称化，不重新积分原自然H0或545场。

两邻角的诊断NPZ保留17个力/状态数组，后续pure不得从缺失的能量标量补推等式。657未来源epoch将把旧i48原工作完整保留并明确标识，不覆盖旧接受史；新paired接受必须由真实新试点功产生。旧模板/未绑定实现均不算执行结果。

四行政原文经第三页224项精确恢复；本次helper只四个明确admin名称与两表常量变化。完整源码、参数、数组来源、容量逆改与执行边界见[577记录](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch577_completed_natural_matrix_readback_and_saved_diagnostic_vectors_4f20805d.json)。

六组实际绘图结果由run48357331095/job148494178246生成；sources登记原8输入、6CSV、PNG及matplotlib3.10.8。原6CSV和2.5°顺序已完整核对，图可从[当前附图页](notes/actual_phase_history_figures_4f20805d.md#完整往返曲线)打开。未重算任何方位平衡。

本批另派四个纯读：两邻角用21130 B/c8c6082b…直接读取574已存17数组；每个2978 B的plan绑定原567六个raw、原1 N/mm刚度断言、真实job/origin/STOP和完整238 KB归档。np.generic递归转成原生标量修JSON输出类型；保存原NPZ逐字副本，material/contact/frame调用均0。活能量、旧投影、W和原尺度oracle未存或未加载，全部留null，不能补成通过结果。

557两原pure入口保持：H8 sync ba9741b0…、H4 soft e8ab4657…；仅将真实run/job/source及七项ZIP填入原模板，不填模板不存在的manifest/solver字段。两参数2343 B/67ba6d06…与3028 B/2a6b373e…。H4 Step12失败不改变其10/11已成功的正式档。五job名称和argv已逐项按原workflow预检，max-parallel4允许第五项排队。

## 578 实际存档与原文恢复

[本批逐件三签](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch578_historical_record_capacity_and_actual_H060_H080_readbacks_4f20805d.json)登记15份历史汇总正文的完整固定Git来源；正常Step6先执行page3恢复器，数值脚本仍在原路径读取原bytes/SHA/blob。本次只追加确切名字，旧224项及原规则不变。没有从定位说明推导新的数值。

H8同步返310°的新实场来自557物理归档16313551091，经577原reader逐件读回；完整12步历史、i12方向和短试步781块保持。H6完成档16307489998经577原pure核84批及全部66块；新的搜索参考矩阵与历史H0分开登记。两邻点577已产出JSON，后续只交付既成文件；Step12失败不触发重新积分。

## 579 续算入口

[579登记](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch579_continue_verified_H060_H080_fields_and_preserve_free50_inputs_4f20805d.json)列出三份完整job的script与CLI、全部参数三签和实际父归档。H8以577的43714 B原读回为父；H6以577的15709 B完整自然矩阵核验为父，只读33个final块。每个原材料游标在自身field/operator签下恢复，不能把另一个点的积分游标拼入。正式运行结果仍按原readers另行回收；本次没有本地Python执行或新的数值结果。

## 581 free50原输入一致性

[581完整登记](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch581_free50_verified_K32_controls_and_original_input_preservation_4f20805d.json)明确区分历史原A/x/d的签名与实际读到的K32矩阵。原W633/H0从实际后继子阵逐位核验；六行误差按实际重装行与独立K32限制行、五级历史相对F范数预算组合。所有当前物理operator与53步检查仍由原数值入口执行。未来pure另核新输入来源小回执；原数组parser与半径记录核验保留。若实际一致性检查不通过，只保留错误和已有块，不能宣布新平衡。

## 582 两个H4原合同

[582登记](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch582_H040_verified_short_trial_continuation_and_original_return_readback_4f20805d.json)列出五个软指参数/读回模板和两个固定返程读回参数的完整三签。软指原job为H040-soft-free270-seven-steps-and-1824-short-trial-tiles-with-K20-ancestry，270分钟、tile-rings4、cache0；当前唯一未完field游标1824/2218，不重算7个已接受点。固定返程纯读绑定561真实run/job/source/ZIP，原69a1 reader和原cbd2生产者保持。新软指pure的执行和archive继续留空，待真实结束再绑定。

## 583 历史正文与已核原档

[583表](https://github.com/Rogerhu12/math-research-public/blob/113e2681ce64965140ebb32643e57209ee2e246b/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/batch583_historical_capacity_and_verified_original_free50_input_preservation_4f20805d.json)登记34个固定完整原件、当前定位说明及旧/新page3三签。page3按273条逐一在原位置恢复完整正文，数值消费者继续核原SHA；所有旧239项保持。free50 K32/K36的原字节已分别保存在正式Actions备份16321070794中，恢复必须核整个备份、每个容器和最终原ZIP的bytes/SHA，不能把小回执当作数组本身。

## 584 新源与自然参考的复现

[584登记](notes/batch584_positive32_paired_coupled_search_and_original_plain_M28_inputs_4f20805d.json)给出14个新增/修改文件和两个job的完整三签。657新文件均在positive32_paired_epoch，旧middle_membrane_657的740件在finally再核；新初态不重积563的16/32。成对功保留uniform−原矩形+正矩形的全部12个累加/补偿项和接触/弹簧，到最后fsum，普通E差单列诊断。纯读独立核真实输入、两处功用法、每步方向和半径、652TOTAL与650SHELL两史及未完游标；实际执行/归档仍为空模板，不能预填运行结果。

H6普通输入入口仅20分钟阶段，按原M24先、M28后的构造创建空grid；原84批与33块断点格式保留但写plain_M28_natural，574已完成矩阵不覆盖。pure完成前不得把模板或单个新哈希当作旧尺度已恢复。

## 585 原父态和原phase交付

[585来源及逐项核验](notes/batch585_original_pending_H080_searches_with_preserved_phase_and_measured_parent_replay_4f20805d.json)登记16件源文件及三个job三签。H8同步phase只从原547备份恢复707117 B原ZIP，整个备份、单容器与原payload各自核bytes/SHA，放回原registered-ritz路径；原M20 ZIP未恢复字段只指15831115267，phase记录单列。

265/275继续原1962/1567配对材料块而非重积已接受场；注册父态保存原delta/owner/gradient和部分work，实际新力另记。原恢复边界以外仍逐位核验；旧点能量差与原尺度投影须真实测得，模板不能预填。未来pure逐项重新打开受保护数组后才认可恢复记录；实际run/job/source/archive等待真实结果绑定。

## 586 H4固定原57步继续

[586完整来源](notes/batch586_H040_actual_57_steps_and_preserved_1114_tile_trial_4f20805d.json)列当前42563 B实际读回、60569 B真实生产者回执、原物理ZIP16318370861与三个新参数。待定i57 α1保留原1114块，不重做已接受57场。cbd2只在真实前态/历史/归档/半径epoch签全部符合时恢复；模板的未来run/job/source/archive仍null。

被动计时helper仅记录原2457坐标、4096角点标量遍历和原NPZ提交边界，每128块或退出留小JSON；本次只保存脚本，未绑定任何物理job。历史557真实新增2960块不能用不同场游标之差742替代；实际tile耗时仍未知。


### 587 历史发布记录恢复

54份历史行政/发布记录的完整原文位于固定提交 `113e2681ce64965140ebb32643e57209ee2e246b`。现有Step6分别由 `restore_registered_historical_batch_records_page3_4f20805d.py` 和 `restore_archived_run_manifests_4f20805d.py` 按注册表恢复并验三签，再进入数值消费者；原数值结果和已接受状态保持。清单、容量差及实际核对见[587记录](notes/batch587_historical_receipt_capacity_and_current_engineering_handoff_4f20805d.json)。


### 588 原输入与续算入口

`parameters/extension_jobs_4f20805d.json` 的588批包含七个完整作业参数。两项保全只复制各自登记的原ZIP，原3d259逐字验签；三项续算保留原已受场、试探方向和材料游标。H4的两个新pure模板只待实际执行身份填入，不能预填成功；H8返310沿用585原pure模板。H6回读不改原尺度，W提取器不求新平衡。文件签名、输入来源及已执行/静态验证边界见[588记录](notes/batch588_restore_original_H040_H080_inputs_and_continue_retained_work_4f20805d.json)。

### 589：原输入保全、H2纯读和有时限的自然矩阵检查

本轮清单是 `parameters/extension_jobs_4f20805d.json`，batch=589，四个任务。各自的脚本、参数、固定原来源、真实H2/588输入、字节数和SHA256均见[589来源记录](notes/batch589_original_input_availability_and_bounded_reference_recovery_4f20805d.json)。H2纯读使用原 `dc424cd9…` 入口及573实际run/job/ZIP；其run.json在固定2c157584提交可得，当前已由既有恢复器归档，不能把404写成没有生产回执。

H8检查先按原顺序建立627自然输入并核A/H0，再执行原12列扩展与2个自然作用检查。空allowed_frames只省W扩展，已提取的原W另行绑定。新NPZ记本轮身份，raw不符即不作物理续算输入；20分钟预算不算收敛条件。H6的四个请求profile各300秒，计入constructor及可能的H0计算；A命中而H0超时会保存实际诊断继续下一profile。仅两矩阵均命中才提前停；实际运行配置以child记录为准，不能从profile名字推断历史CPU。

H4备份登记只连接原消费者；H020 donor只贡献原38积分权重。三个压力ZIP物化器已原生往返核对，可供后续续算使用。本轮不更改正在运行的588握持作业，不导出大数组到仓库，继续按原2e−5和相邻2%验收。

### 590：接续已核13步及432块

batch590只启动H020软/自由295°的十三步续算job。参数8915 B/0d05a577…仅替换旧plan的received和parent_reader_request，仍用原0aed8add入口、1931允许坐标、270分钟、4环块、零kernel缓存；原i13方向和配对块恢复后接算。pure模板未来run/job/archive保持null，必须真实回读绑定。

H4实际589备份绑定及H8原W物化库同时登记，后者未绑定物理job。589 H6四profile未到H0，H8在627 raw差异停止；负结果及固定来源见[590](notes/batch590_actual_H020_continuation_reference_diagnostics_and_report_fields_4f20805d.json)。16旧发布merge由Step6原分支验三签还原，只增加一表及摘要；科学消费者和index不动。REPORT只同步当前场，不修改已接受数值或原门。

### 592：真实W657及完整物理列的续算

主清单的物理任务是H080软/同步90°的657维续算；另两项为581实际归档纯读及已完成作业故障上下文。入口 `contact_H080_sync657_with_its_saved_basis_and_captured_material_columns_4f20805d.py` 按新参数逐件核原84数组、完整W657、已完成16/32向量和740件历史工作；分别保存实际姿态行、原来源及新control同点接触双读。自然矩阵为null；原650 proposal不作自然矩阵。既有正权32材料源作primary、16相邻；新TOTAL历史空，旧48条SHELL割线只作为模型来源。原模型质量半径规则、两点功和接受门继续执行。

未来纯读模板的执行与归档字段均为null，只可用实际run/job/source/ZIP绑定；恢复清单涵盖740旧件、真实物理输入及新epoch工作。H6单job重试沿原579提交与参数，取已完成574的84批/33块自然矩阵；原尺度余力另行认证，不能把新Q余力当原W尺度。原579无实际上传档，故没有丢弃可接续的新工作。七件三签、原函数对比和实际规则回执见[592记录](notes/batch592_saved_H080_basis_physical_continuation_and_H060_single_job_retry_4f20805d.json)。

首个新方向的半径由实际652维近似模型的原限幅移位步与正曲率Cauchy步计算；这是搜索设置。原13个实际拒绝后才允许沿已存同一方向追加小步段，步长范数不超过原1e−8尺度；pending试点不算拒绝。原场、方向、试点和来源均可续，验收门不变。纯读独立核选择公式、原子记录及两段拒绝证据。

581 H8固定/自由50°已实际完成一轮执行：Step7失败、10/11成功、12发布失败；新物理ZIP16346018100（19175835 B/7c128195…）真实可用。592附带原ed4cd纯读，仅填实际run/job/source/archive；不重跑旧53步场。另有只读原生日志上下文任务，读取581发布失败和旧579取消的真实错误行，原因待实际证据，不据状态猜测。两项均不作材料积分或求平衡。


### 595：从真实结束归档接续

当前主清单仅启动行政容量清点；其余四项完整参数已登记，回收空间后原样加入后续主清单。这样先使实际候选报告可发布，不在仅约0.17MB余量时并发写入多个新结果。

两邻点的纯读参数分别绑定585的实际作业148583070764/148583070828及ZIP16350055534/16347633619；沿原a807读取器核当前物理场、原父态力重放、接受决定和未完配对功，不重新积分。H8自由50°接592完整读回的58步和i58 alpha1的2067块，只替换received、archive、expected_parent_execution及previous_outer_request；原770647ac、270分钟与4环块保持。新读回模板仅待真实执行身份，不能预填。

581/579的原生日志提取分别给出实际容量失败和runner关停；592新W657的STOP另从真实归档提取，不能用Step7状态猜测物理原因。595文件签名、回读来源和守门记录见[本轮登记](notes/batch595_actual_completed_fields_and_original_pending_work_4f20805d.json)。

### 历史逐字相同材料JSON的读取（597）

实际596 census（run48443275186/job148800335354，source3eb3eeaa65083b51e164a5c297f3da6588d32a3a）只发现109组131个别名。完整登记表为parameters/registered_exact_historical_material_body_aliases_4f20805d.json（42209 B，SHA-256 1509befc9d94c8b535a634639a37d50527712edf5001b800a56a418098842c62）。每组canonical正文保持完整；旧位置的小JSON仅为精确元数据定位件。

运行scripts/restore_exact_historical_material_body_aliases_4f20805d.py可先核全部canonical和全部目标，再将完全相同的原字节恢复到131旧路径；已为原正文时跳过，不改任何数值或原consumer路径。正常数值作业的restore_archived_run_manifests入口已先调用此函数；只读行政作业跳过。完整源9578 B/SHA-256 191f86abfb64ae9852177c2a95f5404bdc1bca4e0884f5eda353dc6756ef1dc3，固定提交与原三签见597记录。该归档不新增科学验收门，也不以程序成功代替原2e−5/2%核对。

### 598历史完整输出与原计算再入

85份旧完整输出按results/source_receipts/historical_complete_outputs_capacity_598_4f20805d.json登记（43891 B，SHA-256 04ba7f9b1a0311b9c69779649f3f3590cb15478f0b43c4b127252ed7402669ab）。scripts/restore_historical_complete_outputs_capacity_598_4f20805d.py从固定c277aa62ecc36fc73d1b1b85d98aabc388473181核原Git tree与原文三签，先全量预检/暂存，再原子恢复原路径；正常数值作业在旧optimizer与run-manifest读取器之前调用。--check仅检查本地登记及目标。此表包含科学读回和谱/曲线汇总，保存不改变其值、接受状态或原consumer路径；发布目录大小取Git tree，不取临时恢复后的checkout。

H8同步657的新参数仅改变captured_container_storage及对应入口：原84成员完整NPZ的SHA与shape/dtype/raw始终核验，超5MB成员仅从已保全的原几何ZIP在grid/cache或内存读取，小JSON登记其来源；不产生拆分或编码的大文件。原第一份geometry-delivery收据在恢复时保留。新pure从同一完整源档核外部成员，并区分实际输出小件，旧16/32积分不重做。

H6运行观察器直接调用原afa8bfb…数值worker与be5827d…计划。它先应用原b1cdb0…profile并在需要时exec回观察器本身，再启动30s CPU/RSS状态和240s Python栈日志；workflow run.json记录外层script，原producer记录实际内层数值delegate，不能把观察器成功当作驻定。五个真实请求及完整来源见598记录；future pure模板在实际archive产生前仍含空execution/archive。

## 601：从实际588/585未完成工作继续

[601来源](notes/batch601_verified_fields_and_continuations_4f20805d.json)逐件登记599三pure和598的265°pure原JSON、固定提交、物理producer/plan/job、接受场与未完成材料块。601的`parameters/extension_jobs_4f20805d.json`四job仅启动这些真实接续；275°已600单独继续。未来reader模板的run/job/archive保持null，须在真实归档出现后填入，不可把模板当回执。

原Stage5调用`recover_inputs.py`，在既有preload入口按exactCASE选择新注册表；Stage6完成历史文本恢复后，再把已签完整保存ZIP放回原consumer。新表为`parameters/retained_inputs_for_the_three_measured_588_continuations_4f20805d.json`，helper为`scripts/preload_the_retained_inputs_for_the_three_588_continuations_4f20805d.py`。两H4原helper采用prepare(work)/install(grid,work)，后者要求同一work已有完整匹配ZIP；H8复用原几何helper函数及原physical worker，只绑定新实际job/plan。大数组均为运行时原件，不从文本接口转移，也不提交到Git。

H4soft新外层保留原bbb7内核及四层原数值计划，只在原scalar材料遍历内复用同一对象、同一q字节和导数阶的原SharedJetQuintic返回。只留两径向组，不改变原Fourier/材料算序；`--kernel-cache-mib 0`仍表示原整材料块缓存关闭，与这个小系数缓存分列。实际缓存计数写入原material_timing遍历回执，独立pure输出`H040_observed_original_shoulder_spline_reuse.json`，只汇总同run/source的最后实际快照。这个计时输出不参与驻定或2%判定，不预设加速倍数。

### 602：实际取消日志与两份原停档

batch602三job沿原读回代码。H6使用scripts/read_actual_completed_job_failure_context_4f20805d.py（6967 B/SHA b3f57e2e…）和parameters/read_actual_H060_observed_worker_cancellation_context_4f20805d.json；原脚本从真实job读取完整日志，输出有界错误上下文与完整日志SHA，不重新执行数值worker。两个恢复入口只把这一exact CASE列入原行政读取分支，原数值分支逐字保留。

两个邻点使用原scripts/read_H080_neighbours_after_exact_parent_force_replay_recovery_4f20805d.py（SHA a807271f…）及parameters/read_H080_free265_after_the_second_state_live_replay_stop_4f20805d.json、read_H080_free275_after_the_second_state_live_replay_stop_4f20805d.json。实际档为16360172450/232015769 B与16358338853/231472507 B；完整三签见[602](notes/batch602_observed_cancellations_and_two_saved_neighbour_fields_4f20805d.json)。保持原physical_plan/job/entry，只绑定已完成的真实执行、archive、solver_step和reader_case；读回不积材料、不求新平衡，也不把state1的重放资格用于state2。

### 603：真实H2归档与关闭的H6步骤

H2使用原scripts/read_H020_soft_free295_total_secants_after_verified_native_restore_4f20805d.py和parameters/read_H020_free295_after_590_thirteen_steps_and_432_paired_material_tiles_4f20805d.json；只有原模板四个实际执行字段被填入，原producer/physical_request/physical_job/original_reader保持。正式档、原STOP与run.json完整签名见[603](notes/batch603_actual_H020_archive_and_closed_H060_step_logs_4f20805d.json)。

H6新scripts/read_actual_closed_job_or_cancelled_step_failure_context_4f20805d.py保留原6967字节读取器的原生日志处理。唯一状态扩展要求计划显式allow_closed_cancelled_step=true、实际每一步completed、Step7 cancelled及Complete job success；或仍接受原job completed。job身份保持精确run/job/source/case，输出记录实际job状态，不将其改为completed。仅在日志实际可读时才记read_complete=true；无日志也保留真实错误，不重跑数值计算。

### 604：只对已登记state2的原工作恢复

新入口scripts/contact_H080_neighbours_resume_the_registered_second_parent_and_its_paired_work_4f20805d.py及对应read_H080_neighbours_after_the_registered_second_parent_replay_4f20805d.py，分别完整签为969f09b1…与42c8d85d…。265/275源表把旧失败run、STOP、598接受/材料页及state2、direction2、work三签逐项绑定；新增计划的continued来自602实际restore。原CLI仍270分钟，所有模型、两指接触、积分源、控制、方向和Armijo设置保持。新实测仅已登记state2可适用，先保存原/新数组、能量、原尺度传播和重复检查，再按原舍入尺度决定是否兼容；qualified和supported都不能替代2e−5驻定或相邻2%。新pure还要求任何新增部分材料已具备真实父场及原方向资格；若在注册前停止，旧三件必须逐字同且没有新材料。

parameters/preserve_H080_return310_original_1024_source_before_expiry_4f20805d.json只选择实际仍存在的15923148036完整283892 B档。已有preserve_registered_original_archives_as_signed_byte_chunks_4f20805d.py核原ZIP整体三签，再在Actions内保存其完整原字节；该小档只有一个容器，不向Git写二进制。后续要以真实保全回执和新正式archive绑定恢复，不能预填成功，也不能称旧512/M24档因此已恢复。全部源和文件三签见[604](notes/batch604_second_parent_replays_and_actual_runtime_evidence_4f20805d.json)。

### 605：原工作续算和执行层保全

H2实际源为603的actual_H020_soft_free295_scaled_gradient_epoch_field_and_work.json及同目录H020_paired_paired_search_0005.json，完整固定提交/字节/哈希见[605](notes/batch605_saved_material_continuations_and_resource_stages_4f20805d.json)。新的contact_H020_original_total_secant_continue_13_steps_and_952_tiles_for_spline_cache_4f20805d.json保留原0aed数值入口，只有当前received及其parent_reader_request更新。contact_H020_continue_13_steps_and_952_tiles_with_original_spline_values_4f20805d.json登记真实执行外层与原数值委托；job仍270分钟、tile-rings4、kernel-cache-mib0。原SavedCandidate转换完成后，仅接入原sweep及paired_group调用，scalar actual_tile对象保持；缓存只返回原SharedJetQuintic的同q/dtype/shape/阶原值，默认回落到原函数。新的pure核真实wrapper的manifest/job/CLI，模型、方向、原接受链仍由原0aed/dc424整套读取验证。缓存计数或耗时可缺，不改变任何科学通过条件。

H6使用contact_H060_F51_continue_in_128_tile_or_20_minute_resource_stages_4f20805d.json。原数值来源be5827计划与afa8脚本都保留；新计划只改entry和resource_stage。stage.start在原输入交付函数返回后起算；仅在原双候选work.npz成功原子写之后统计新增块。最多128块，或20分钟软时限后的首个完整块保存当前场、方向、材料游标、实际内存和耗时后退出。StageComplete只表示可继续的资源边界，未完成候选不记拒绝，下一轮用真实pure的archive/plan/job/readback继续同owner。新pure在原完整科学读取后另核每组initial→done、真实方向和资源回执，不能将workflow success当驻定。原数值CLI270是上限，分段20分钟的目的与来源另行明记；合成0→128→129测试只验证恢复和写入边界。

返310°原1024源已保全：读取真实新档16364336040并先核269629 B/SHA69502af235ac38d6dac01e085670e789c0c4e3286a4c5af1b45e18b100cf6a0e，再按实际回执的单NPZ容器及uint8原字节重建283892 B/SHA75bc18cc62dab063118f72a84dfd825e405b223b2368d37b02a03bf8375446a5。此次没有读取原ZIP的数值成员，未补回512/M24档。二进制仍只留Actions；Git保存脚本、参数与哈希。

### 606：保存实际七控制行和12/3方向原件

parameters/preserve_H080_return310_original_twelve_and_three_direction_inputs_4f20805d.json一次登记三个实际原档：15987570927、16001217240、15953569350。使用原scripts/preserve_registered_original_archives_as_signed_byte_chunks_4f20805d.py，整体ZIP字节和SHA严格核验后保存；各档均小于4MB，因此每档一个uint8容器，不向Git写二进制。原member的独立读取和shape/raw校验仍须在真实新归档出现后进行。三个原字段来源为half_radius_from_signed_four_peak_windows、independent_material_rules_at_the_actual_3599_field及three_measured_strain_peaks_12_displacements原参数，完整三签见[606](notes/batch606_original_return310_twelve_and_three_direction_inputs_4f20805d.json)。这一步保全输入，不计算平衡、功或应变，也不能关闭原验收缺口。

### 607：启动路径修正与自然参考缓存

H2仍运行605的13步/952块数值请求。contact_H020_continue_original_material_work_with_spline_value_reuse_4f20805d.py只将TASK相对路径以GITHUB_WORKSPACE为根解析；整份实际master及CASE、入口、CLI签名校验保留。实停来自605 STOP，无新增材料输出；修补后的原运行结果须另读回。

assemble_missing_H080_M24_and_36_natural_reference_inputs_4f20805d.json及同名_job.json登记自然缓存任务。先用已保全原M20矩阵、12相位border和原geometry构造原basis，再调用原natural_frame和pressure.frame。原自然归约、特征分解、控制行及材料模型均不改；新矩阵的实际原始payload必须等于旧source_tables登记，不能把仅有相近数值称为原缓存。M24实测A的raw差单列；最终3599入口仍读606保全的真实七行A和12/3块。完整矩阵按64行分NPZ且仅留Actions；Git只提交完整小报告/每块与全矩阵哈希，单文件<5MB。

40分钟资源段中，natural_frame只复用已保存的原32列检查点。未来continued必须填写真实归档和报告字节/SHA；open_reference先核实际producer/run/request、逐块raw与全W3584/H3591，再交付同一冻结模型上下文中的bulk/geometry/parameters。当前continued及未来完整cache绑定为空，不派发缺少输入的物理续算。原已接受平衡和变形材料积分均不重做；缓存恢复不关闭任何科学门。[607完整来源](notes/batch607_H020_actual_path_stop_and_missing_natural_reference_inputs_4f20805d.json)。

### 608：逐字复核控制矩阵限制

按[实际来源记录](notes/H080_return310_measured_seven_control_rows_and_original_restrictions_4f20805d.json)核606新档和原15953569350 ZIP，再读field/control_rows/actual_seven_rows.npz。使用该NPZ实际retained_indices（按序0:2952、3528:3555）取A3591[:,retained_indices]，得到原7×2979 A0；A3591[:,:3555]是原M24七行，3555:3591为36个全零控制列。对C-contiguous float64原始字节取SHA256；分别与M24 frame owner.parent_A、frame.A及2048 rows.json核对。向A3591依序补12和3个float64零列，分别核原+12和+3 peak_field/progress.json的model_contract.A。该操作只读取控制系数，不计算壳的能量、材料积分或平衡；原H/W缓存仍须实物验证。

### 609：原H6阶段纯读与天然输入访问的同源修复

read_H060_F51_605_original_atomic_material_stage_4f20805d.json及同名_job.json直接绑定605实际run48468428865/job148886321790、source f97319b03d5b8acbabc80713cd8533e3b4386e4b和官方ZIP16365834060。原read_H060_F51_original_atomic_material_checkpoints_and_stage_continuation_4f20805d.py保持867a0cf6…不变；只填原空reader_case、expected_execution、archive、solver_step四字段。原pure核完整ZIP与stage/provenance后读取current、direction、work，复用原已接受场；不求平衡、不重积分。小stage记录的10/4436本身不能替代二进制核对或驻定。

天然输入脚本的新签1f099fd6…仅将from contact_source_path_inputs_4f20805d import archive,member移入with native.original_cycle_access(a.out)内部，以取得原恢复context安装的函数。原607执行只到输入读取，原checkpoint为空，因此本次没有重复任何已完成自然矩阵块。计划新签da713419…、job d8291889…，40分钟/64行与原数值体不变。随后只有实际输出cache_ready和W/H逐块、全raw全核通过，才可绑定返310°已保存3599方向续算；输入恢复不改变物理门。[完整609来源与逆差核对](notes/batch609_actual_H060_stage_and_original_reference_access_binding_4f20805d.json)。

### 610：保持原累计顺序的后续入口

H6的contact_H060_F51_continue_original_atomic_material_stages_with_spline_value_reuse_4f20805d.py先建立原30d7阶段函数，再在原paired group外安装07d059原值缓存。对受支持的同一几何与肩区标量输入，仅复用原rep(q,derivative)返回值；不换材料核或归约顺序。退出含StageComplete时恢复rep。本次独立计划contact_H060_F51_continue_the_605_origin_and_saved_paired_tiles_with_spline_value_reuse_4f20805d.json已从实际609原pure的restore.continued逐值复制，保留真实旧plan/job/readback/archive；首次旧entry比较视图只适用于原30d7，其余原校验不松。原阶段仍128新块或输入交付后20分钟首个完整原子块；270分钟数值预算同。另存的计时可缺，不是科学验收门；8992 B/de22b474…接口记录明确哪些调用和传输为合成。

free50的contact_H080_free50_continue_original_uniform_tiles_with_spline_value_reuse_4f20805d.py沿原radius factory所安装的实际累加器，继续ordinary potential difference；不改为paired公式。657的contact_H080_sync657_continue_original_uniform_work_with_spline_value_reuse_4f20805d.py只围住原uniform epoch，rectangle仍调用原路。它们的pure和空参数保留真实归档字段待填；598原作业的实际读回完成后，才把新cursor和原prefix传入后继。

返310°direct3599入口使用606保存的真实控制行和+12/+3原块；最后3列common_native_metric=false，仍取原G5/2048 Gram，不能按自然列处理。模板只改为609天然provider 1f099fd6…和constructor_request da713419…；archive/report_*仍为null。完整W/H实档通过原来源校验后才可填它们，继续原13步、1172/2218处的原试点。通用模板和后继pure的未来执行/ZIP仍空；独立物理计划只继承已核的前代。610 master仅含这个H6作业，没有预填新接受步或力学结果。[完整文件签、原接口与作用范围](notes/batch610_original_saved_material_continuations_and_unbound_inputs_4f20805d.json)。


## Batch 611：读取 literal 控制行后继续原参考算法

入口仍是 `parameters/extension_jobs_4f20805d.json`，batch611恰两项；原参数与来源全列于 [611记录](notes/batch611_original_control_rows_and_old_runtime_readback_4f20805d.json)。

`assemble_missing_H080_M24_and_36_natural_reference_inputs_4f20805d.py`（31458 B/c108b4ea…）绑定5673 B/f4b25eac…计划。通过原materializer1c4b8ac8…/0b3a0258…从实际606档取原15953569350 ZIP，只使用已核的七控制行；NPZ、rows.json、retained/new索引、A0/A3555与末36零列均须与原实物一致。原natural_frame的fresh retained-row差<2e−10及576列/32块/两probe不变；原A赋值改接literal A3555，新增观察JSON记录实际数值差。进入冻结context前保存完整sys.path，finally原样还原，不盖住scope内异常。原H/W签名未完成时不绑定3599参数；当前archive/report仍null。

`read_the_original_H060_M28_runtime_from_its_complete_fixed_Git_result_4f20805d.py`（16291 B/b6cfbe76…）绑定4549 B/4db803de…计划、440 B/1dc55c92…job。它在Actions内部读取固定7765d9c8…的完整239299 B原result及原run/summary，核bytes/SHA256/Gitblob后只输出小语义JSON。574对照参数由actual owner实际指向的44edd46e…/20359 B/d445e133…给出；当前runtime无记录则null，不以requirements配置冒充运行值。原9文件与14辅助源的固定源码身份和实际加载hash分别记录，未记录项保留null；不构造新参考、不积分材料。其精确CASE仅加入两个现有行政跳过列表，其余工况恢复逻辑逐字不变。

本地native不可用，本批仅完成完整文本/签名、可逆改动与独立静态复核；Python执行及天然矩阵结果须以本批实际Actions回执为准。R60完整规则回执为extension-10/rules.json，1548 B/c841182e…，真实公开/私有pull 05:55:28.609199/05:57:42.741400 UTC，三README不变。


## Batch 613：核实际 F51 checkpoint 与旧结果读取路径

本批两项均为纯读。[来源记录](notes/batch613_actual_F51_stage_readback_and_runtime_path_fix_4f20805d.json)。`read_H060_F51_original_atomic_material_and_spline_observations_after_610_4f20805d.json`（1527 B/954be79a…）从原7375edca…future模板仅填实际执行/归档/CASE/solver，调用未改f51beb纯读；完整验证ZIP16371828235（465270666 B/7b10130a…）中的原场、方向、23块NPZ、实际原stage与可选计时。没有重新遍历材料或求新场，观察计时缺失不新增科学门。

旧M28 runtime reader修正Git目录输出尾换行：源码仅`subprocess.check_output(..., text=True).strip()`进入Path后才resolve，原TASK包含检查仍在；参数依次为16299 B/f71bbe3c…、4549 B/da113f40…、440 B/145cbece…。原239299 B fixed Git结果、源清单和574实际owner参数均未改，当前runtime未知仍null。612实际STOP在输入读取前、材料0；修复仅文本/签名及独立静态核，实际成功仍须新Actions记录。


## Batch 614：原 free50 归档与 H6 资源模板

[参数与全签](notes/batch614_original_free50_readback_and_bounded_transport_4f20805d.json)。`read_H080_free50_after_598_58step_2067tile_continuation_4f20805d.json`（2146 B/48851ab9…）只给原fadbf84…future.reader_template的execution/archive绑定真实ZIP16372483845/21442545 B/6e503762…。ed4cd不改，读取实际场/旧58前缀/新接受记录和余块；STOP固定文案不推断维数。

`contact_H060_F51_continue_committed_paired_work_in_sixty_minute_stages_4f20805d.py`（5046 B/14b42aac…）仍调用原6bede缓存wrapper、30d7 Stage和afa8原物理。原base.POLICY scoped仅soft20→60，记录/检查同值；max128新块、270min数值限和原atomic退出点保持。首次610前驱须完整核原plan/job/ZIP/20policy和真实pure，再仅映比较entry/resource_stage；后续同entry严比。纯读55ac4a31…通过原f51beb/867a检查实际w.POLICY。future模板仍空，613二进制核后才填真实continued。

旧M28 reader359a5ba6…去掉可能隐式获取的cat-file存在性probe；首遇固定commit显式filtered浅fetch，4次上限、5/15/30s退避，原180s调用/对象身份/完整三签不变。不以失败推填runtime。本批native不可用，只完成全签、逆修改与静态独审；成功须由新Actions回执确认。


## Batch 615：实际原检查点与历史归档恢复

本批入口仍 `parameters/extension_jobs_4f20805d.json`，两项及全签见[615记录](notes/batch615_verified_F51_continuation_and_fixed_Git_capacity_4f20805d.json)。

H6参数 `contact_H060_F51_continue_the_610_origin_and_23_paired_tiles_in_sixty_minute_stages_4f20805d.json`（24013 B/10f9b102…）只把613原纯读的实际continued填入614的ff48d81a模板，仍锁定610生产plan/job/source/ZIP和23块work。调用14b42aac入口，soft60min、原max128新块/270min数值限/完整commit后退出；方向、原累加、接受规则及原2e−5/2%均同。未来纯读模板950 B/cec082b2…只填本物理plan/job，未来execution/archive/step仍空。

同步657参数 `read_H080_sync657_after_598_saved_basis_positive32_and_paired_work_4f20805d.json`（1731 B/a09b37ad…）只填真实598执行、ZIP16374860089/113818650 B/a63a97e1…、原Step7failure与10–12success、reader_case。原5e4f主体不动，读取既有W/48前缀及实际后续，不做新平衡。

四tar的原CSV清单保持。新增 `restore_owned_source_tar_archives_from_fixed_git_4f20805d.py`（4881 B/3d7b83ff…）仅处理四登记prefix；本地有原档则核size/blob，无原档则每进程/checkout首次通过已有git_transfer显式取固定374ddd，核commit、tree path/mode/blob及size后读完整原字节到BytesIO。消费者（10023 B/aa2a671d…）仅import和打开归档语句变化；原逐成员路径/类型/长度/SHA256、完整seen及原子写逐字保持。归档不写回工作树或暂存，未知prefix仍原tarfile行为。未作本地编译/数值测试；新Actions的既有恢复步骤验证实际使用。

611实际M24三矩阵raw已经原签一致，75检查点直接复用。36pressure四块原身份检查未过，完整缓存仍不可用，3599物理保持未绑。记录此失败，不将不一致哈希当作数值误差大小或物理不一致的证明。


## Batch 616：63步原场和当前唯一试点

[616参数与来源](notes/batch616_free50_actual_63_steps_and_pending_trial_4f20805d.json)。入口只派 `H080-free50-63steps-i63-170tiles-original-spline-value-reuse`。数值请求321320a2…沿原770647，仅received、archive、expected_parent_execution、previous_outer_request四键接到实际614 pure和598物理ZIP。外层63e3c801…调用610已审b05d2e93值复用，原future373b95e1读取真实执行身份与原数值owner，不混二者。

原63接受场和第63方向/α.3750357735075112试点不变；active_trial_material_rows=[3]对应170/2218，其他两项partial不是当前试步。原uniform scalar顺序、ordinary势能差、270min/4环与驻定门保持。无新源码；未来纯读参数的execution/archive尚未绑定。只在正式实际归档后填真值，原63步的r8=.000109444777502明确未驻，不能因读回success或accepted点数增加闭门。

## Batch 617：两项H4的原正式归档

入口只含两原pure，参数全签见[617记录](notes/batch617_two_completed_H040_archives_and_original_readers_4f20805d.json)。固定返105的d98333d5…计划由601原7c30b95c模板填真实source/run/job/ZIP；软指270的3e5a2776…计划由原ba9e1a0f模板填执行三元组/ZIP。对应原reader7724adae…、eee682e8…及各delegate保持。正式ZIP分别16376315664/9605849 B/48cacb6c…和16375387015/3419838 B/bf4cfd74…。

读取完整原场、历史前缀、方向与材料块；预算STOP只是原时间guard退出，不能替代二进制读回或驻定。原63/9之后的新增数据以本批实际读回为准，实际归档前不预填后继场或游标。规则回执R62为extension-12/rules.json、1548 B/b833d23b…，实际双pull和空README diff已核。

## Batch 618：预载原生输入

[输入、入口和旧签名](notes/batch618_free50_registered_inputs_and_657_readback_diagnostic_4f20805d.json)。free50仍为616原557 B/619e13d1…作业，按新源提交执行；旧提交重跑不会得到新登记。预载请求40113 B/abf9161c…、脚本13762 B/3a5bfddc…将原15722124435与几何15857421710按原位置恢复。未变更物理请求、Armijo或验收。第二项只读615中657已完成作业的有限失败上下文，检查 actual_completed_job_failure_context.json 的 read_complete 与身份后再判断原因；不产生新场。

## Batch 619：从原601两份归档续算

[619 原参数及逐件哈希](notes/batch619_H040_measured_fields_and_continuations_4f20805d.json)。按617固定6c9c5df9…的四主件复原；fixed仅替换received/archive/expected_parent_execution/previous_readback。soft inner只变三个continued键，此后四层每层只替换下层引用，原Git cycle、K20、M16、样条调用保留。新增a03e7a6d…调用1525a47f…在每个肩部角网内复用同一三角表，原物理入口7a133c4a…和纯读eee682e8…保留；未来只读9c0ff0d8…的实际execution/archive留空。两工况仍270分钟/4环，原2e−5与相邻2%门不变。

输入登记720b3330…新两行连接真实worker/plan/job，acef50e8…与f54688b4…分两阶段读取；保留618原17个H080选择项。Step6原598固定历史恢复之后、原消费前调用 scripts/restore_historical_readback_outputs_capacity_39cd8ae5_4f20805d.py；可先用 --check 只核本地状态。清单70feb3bd…的30件均核指针/原件、Git mode/blob、字节数、SHA256和UTF8，写前整体验证并原子还原。第三个作业仅核已有615故障；只有实际匹配原日志及Step7才取限定上下文。

## Batch 620：压力方向原尺度与同点接触

[登记与哈希](notes/batch620_H080_return310_pressure36_saved_field_observation_4f20805d.json)。仅 inspect-H080-return310-original-pressure36-scale，0fb9eb9b…调用a8e03eab…，请求6e026560…，job0b473d3f…。检查 H080_return310_saved_TOTAL_and_original_pressure36_scale_observations.json 的实际输入、材料遍历数与重复接触差。再看 original_pressure36_scale_diagnostics.json 的已存原投影和当前Gram求解；当前求解残差不替代历史lift残差。unsupported_pressure36/identity.json 分开记录新旧原始签名。保留原位移、试点及已积块，不在本入口重做壳场平衡或积分。40分钟为输入检查预算。

## Batch 621：真实方向历史留出检查

[脚本、注册与原读回](notes/batch621_H040_total_history_model_audit_4f20805d.json)。入口115dc62a…仅直接读原ZIP及三份整件小JSON；两个行政列表只加该精确CASE，另缩一处函数说明，逆改核同。方向文件按原数组及逐成员签核，取 G[i+1]−G[i] 为实测总梯度变化，S[i]=α[i]δ[i] 为真实步。i=56…69时，仅拟合i之前6、12、24或40步，用已知S[i]预测变化；报告误差除以实测变化的二范数，1代表与零变化预测同误差。截断1e−3与1e−6仅为模型诊断尺度。末点反向拟合描述已测张成空间，不是新试点、驻定证据或替换原模型的许可。未绑复指数缓存受限176 MiB，未测整场提速。

## Batch 622：原657算术回读

[检查项目和原签](notes/batch622_sync657_original_decisions_and_independent_reductions_4f20805d.json)。仅对与归档数组一致的独立点积、范数、二次型和投影复算，逐项记录与原数值之差及原 audit_initial_radius 同式误差预算。标量取652项，W投影每列657项，按绝对求和规模计算。复算还须同号且产生相同判别，归档原标量按原公式逐位复核原决定。预算不是功的物理误差界，不用它判驻定。先看实际输出中的 recomputed_reductions 与原验收项；失败查 H080_sync657_stored_reduction_readback_stop.json 及存在时的 H080_sync657_readback_offending_check.json。

## Batch 623：正定块近似的离线检验

[输入、原梯度签与公式](notes/batch623_H040_held_out_total_gradients_and_positive_block_models_4f20805d.json)。入口a2fa8ac0…调用c0787d8c…，原历史读回及数组全签不变。前6/12/24/40步各配1/4/16三个正种子，构造对称修正割线，投影至Q、B、g的联合空间解原欧氏球二次问题。报告实际割线拟合、反对称校正、原维数二次模型余力、留出误差及其他模型的交叉预测。数值自检只决定假设方向是否可用，未修改壳体驻定、材料或相邻差标准。两行政入口仅追加精确CASE，另压缩两条函数说明，逆改核同。

## Batch 624：原物理点跨压力坐标接续

[数值、整件签名及计划](notes/batch624_return310_physical_trial_and_H060_F51_archive_4f20805d.json)。先核620四原件、615两小件和623实收；返310°以e37c980b…登记三入口，0fb9eb9b…原观测器同源。复用原M24、当前13步物理场和588短试点的实际x/d；新旧累加器只有W和operator标签可异。原1172块的膜、弯、面积、未投影梯度和峰值均须保持。2218块齐后用原单点总势普通差及原斜率作Armijo；接收或拒绝均记录，再以零个继承割线进入新压力坐标。不得在新W上乘旧δ或用新压力列替代原36列。H6另以0d7f0398…调原55ac4a31…纯读核完整ZIP；游标、真实驻定及相邻级验收分别记录。

## Batch 625 — 软指同步90°实际52步与固定历史输入

[657真实读回](notes/batch625_H080_sync657_52_steps_4f20805d.json)。原598作业148823173966经622读回，实际52步。核归档清单936件、实际回读ef1198bc…和恢复4e4ad34b…；625计划1e636618…登记6f6c095a…执行层，旧610版本仅更换reader路径和SHA两行，后读回四行换签并核622.run c341d961…。均留原来源、原方向和原判据。新场没有16阶终源，不沿用旧场数值。

[历史正文索引](notes/historical_readback_capacity_bbfb86ff_4f20805d.json)：恢复器ab868839…核表3f38ee89…、固定原件和指针，Step6在消费前执行。

## Batch 626 — 软指自由端两个邻点的归档回读

[626输入](notes/batch626_H080_two_neighbour_state_pointers_and_archive_checks_4f20805d.json)。按604的两个原模板只填expected_execution、archive、solver_step三个实际字段。计划7c8f2105…/d1b15feb…，先核原始归档、此前两步的同点重放和所有新增决定，再读新场。两个stop均3659 B/c16922b5…；状态指针分别ffba45c5…、9e0eaf3c…，不能由指针推断源或应变。

## Batch 627 — 已存模型的步长尺度

[627原记录和方法](notes/batch627_H080_sync657_shift_and_future_H040_block_directions_4f20805d.json)。代数只读a370f622…用原598档及622实件，量纲按‖Wδ‖为壳场系数、末两位为手指行程mm，物理点仍须用实际变形场求出。另附H4返105°尚未绑定的40步块近似：原619真实前缀、已存方向、材料接续、原Armijo不变，只在全新方向记录处提议。独立回读核每个总梯度、实际步、半径与决策。仅静态检查，不是新的壳体数值实测。

## Batch 628 — 固定指距自由端80°的原序配对积分

[原始数值和来源](notes/batch628_H060_verified_parent_and_H080_matrix_observations_4f20805d.json)。先核5162be19…与317f1a10…两实件及原615 ZIP。用8bc0028c…按原当前场、方向、候选、材料顺序，在[151,159)逐块存膜弯能、梯度、三面极值、面积与补偿功输入，按原函数累加至新work。纯读需逐数组核对；总数4436，未齐不做接收。627实件96234785…仅重放原矩阵和投影，不更新原方向。

## Batch 629 — 软指自由端270°邻点的实场和原方向

[原始数值和来源](notes/batch629_H080_neighbour_saved_trials_4f20805d.json)。逐一核实626的actual、restore、接受历史、材料清单和原方向重放。接续脚本只给具名的未驻场做两次同点重放，壳梯度、行程合力、重复读数、原方向投点与功差斜率必须通过原核对，比较用原8ε求和项尺度，无经验宽放。保留原方向、材料累加、Armijo及原尺度余力门；原尺度上估不是旧W的逐列实测。

## Batch 630 — H060 的实际谐波与姿态行误差

[原始数值和来源](notes/batch630_H060_discrete_jets_and_independent_fold_reader_4f20805d.json)。在工程目录执行 node scripts/H060_nested_harmonic_derivative_and_cap_row_envelopes_4f20805d.mjs；对照 results/source_receipts/H060_nested_harmonic_derivative_and_cap_row_envelopes_4f20805d.json（末位允许不同）。原624的角度上限和六行系数、原球谐归一化及嵌套映射见输入表。628物理端不改；将独立读回改为原文提取固定来源的累加和原子写函数，避免纯读导入只在物理构造期加载的模型。按原完整3个数值函数、原5处配对变换和累加顺序重放，仍需实档逐数组核验。

## Batch 631 — 原上极六行与自然矩阵共同子块

[原始数值和来源](notes/batch631_H060_common_normalization_observation_4f20805d.json)。先核两整档和24+33个实际矩阵块，单独比较2952、2967两子块，在前六行核内另测2961维能量比及回代误差。极片16圈，用m0读数计算k=0…6各阶矩和数值敏感性，零次作后备。归档实收前不填任何估计值。H2按原607读回模板只填实际archive、expected_execution、solver_step，101795 B的原run.json仅取Git元数据，原两层读取器均支持original_manifest=null，核外层job和内层实际数值生产者。不由缓存命中次数推断提速。

## Batch 632 — 657 的三次实测割线与历史进度复原

[原始数值和来源](notes/batch632_H080_local_curvature_and_closed_progress_registry_4f20805d.json)。按所列 622 三页及 627 记录复算 −坡度×步长/实际 sᵀy，取三者最小。625 原档读回前禁止绑定；未来首个未存方向才可按实测六余弦、曲率及原接受史判别。历史进度按 c42c15de… 表在原入口前原子还原；26 件原字节、指针和入口见索引。

## Batch 633 — H060 八块原序合并及 265° 的同点差

[原始数值和来源](notes/batch633_first_eight_H060_and_unqualified_265_replay_4f20805d.json)。分别运行本批两项只读请求，按 562ad49c… 复算 8 块有序和、按 a8945f8c… 保留 265° 两项 exact 失败记录。不得将重复调用一致或力差很小当作已通过。

## Batch 634 — 五个软指场的开力、簧能和独立残差核对

[原始数值和来源](notes/batch634_five_finger_balance_checks_and_paired_bounds_4f20805d.json)。工程目录运行 node scripts/H150_five_soft_finger_fields_force_and_energy_crosscheck_4f20805d.mjs；python scripts/audit_H080_free265_the_two_recorded_finger_pairs_at_step_0003_4f20805d.py 核626与629两组指力。逐点用原位移、反力、有效参考面积和四项能量；缺失留空。开力/面积只是参考面峰压下估。H6直读两真实试点的脚本和模板未绑定。

## Batch 635 — 265°保留原三步与两次整对观测

[原始数值和来源](notes/batch635_retain_265_original_trial_and_both_finger_records_4f20805d.json)。执行本批唯一请求。先逐位核x2及旧试点，只复原候选几何，不重算旧力；随后用原x3复测两次。原方向、试点、斜率及功的检查不变。后读模板分列原qualified和恢复判别。

## Batch 636 — H020 软指自由295°接受第14步

[原始数值和来源](notes/batch636_H020_fourteen_steps_and_1540_tile_short_group_4f20805d.json)。原 c8964ade… 复核607全部原档及母场。新请求只改接收场及其读回来源，0d8500e6… 复用同网格原样条。原 α=6.53781810e−6、3.26890905e−6 与1540个已算块不动。

## Batch 637 — 0.6 mm 原 M20 恢复、六行核与极片矩

[原始数值和来源](notes/batch637_H060_low_original_matrix_and_discrete_moment_check_4f20805d.json)。以工程目录为根运行 node scripts/H060_discrete_upper_patch_signed_moment_envelopes_4f20805d.mjs。再执行本批独立低阶检查。[公式及界限](notes/H060_M20_actual_recovery_and_original_column_budgets_4f20805d.md)。

## Batch 638 — H060 原八块实核至159；续三个互斥区间

[原始数值和来源](notes/batch638_verified_159_H060_first_three_material_lanes_4f20805d.json)。读取633原完整回执；按实签使用同一对试点及4436行次序。首三项区间[159,872)、[872,1585)、[1585,2298)，每小段≤128块，第一段自交付、其余自本段计60分钟；240分钟停开新块，原物理270。只按实际完整成员验收，区间末累加值不可相加。 原1525a47f…仅于相同肩角ψ内复用三角函数值；几何或函数不符走原算法。计时section_ns包含block_ns；组退出清表。 以工程目录为根执行 node scripts/H060_verified_material_span_costs_before_table_reuse_4f20805d.mjs，615实测块23–64/65–150的均值23.1072/9.96036 s，分点按连续两段时间残差平方和选择；写入占.1360%。628另八块7.26041 s/块，位置与作业不同，不作加速比。

## Batch 639 — H060原M20低阶力实测；H020原参考场恢复中断

[原始数值和来源](notes/batch639_H060_original_low_projection_and_H020_restore_4f20805d.json)。从工程根执行 node scripts/H060_missing_harmonics_conditional_mixed_force_sensitivity_4f20805d.mjs，见[混合力灵敏度](notes/H060_missing_band_sensitivity_4f20805d.md)，条件迹上估不参与驻定。对636的失败ZIP16394037928按原缓存阅读器核实，原run清单按可空分支，求解失败记录保留。

## Batch 640 — H020原1931空间的三份真实档案保全

[原始数值和来源](notes/batch640_H020_K36_source_archive_recovery_4f20805d.json)。按本批三个原档、原脚本3d259dea…及官方散列保留Actions输入。Git只收小回执；每份恢复时先核ZIP全长及SHA256，再核整件。

## Batch 641 — H020原位添加的四个膜峰窗口及4096实档

[原始数值和来源](notes/batch641_H020_saved_1931_control_chain_4f20805d.json)。按原计划、来源与全档签保留15976309106、15989447311及16002903015；历史停止、已测梯度和试点分别保留。谱计算曾超时的源不可标为解算成功。

## Batch 642 — H020原始自然态输入逐级比对与R67

[原始数值和来源](notes/batch642_H020_original_reference_and_dual_pull_4f20805d.json)。按该job代入原cache、grid、out运行。K16 target_frame_identity 抄录自047f2980…的47191054342/ritz_summary.json，三签及来源在脚本SOURCE16；余项读取原进度及计划。只有逐级相符才写A/W/H0，64行分块保留在官方档，后用open_reference复核原登记和矩阵。

## Batch 643 — H060原配对材料后三区间与H020短步差值

[原始数值和来源](notes/batch643_H060_lanes_and_H020_paired_work_4f20805d.json)。从工程根执行 node scripts/H020_295_paired_work_candidate_order_and_curvatures_4f20805d.mjs，整页签名锁定。仅以旧实测功D、初斜率s和求解坐标步长t求射线诊断曲率2(D−st)/t²，t非位移mm。H6三区间逐项按本批plan、job运行，须读回官方ZIP、核实覆盖，再从159的work依序合并。

## Batch 644 — H020原材料坐标与保全档读取；历史发布回执

[原始数值和来源](notes/batch644_original_H020_material_input_checks_and_historical_records_4f20805d.json)。H2的原始归档逐项核官方ZIP、NPZ、payload及全长原签，回填五个原路径；2048仅核档。绑定须等640/641、642真输出。沿0aed同一数值申请及原组功。历史行政记录按[索引](notes/historical_publication_capacity_6da6aa19_4f20805d.json)执行--check，普通入口先还原后全核，原13个独立任务名单同。

## Batch 645 — H020六个原档实核；636整档读回未过

[原始数值和来源](notes/batch645_H020_six_original_archives_and_failed_restore_read_4f20805d.json)。按640、641的原计划与保全回执逐项对原ZIP的大小、SHA、uint8形状、偏移和重构结果；644实际安装另核官方容器和每个NPZ。以639实际报错为准，保留原拒绝；两处历史读不等于物理入口。

## Batch 646 — 原肩部位置与两阶导数的角组核对

[原始数值和来源](notes/batch646_sampled_two_derivative_angular_groups_4f20805d.json)。按job传原始四源。每角级抽十组，跨中心修正、肩部扭映边界、末单环；六分量原浮点哈希、逐项最大绝差、异位值个数和四次独立调用时间分别记录。耗时仅限测试调用。

## Batch 647 — H020 K12三矩阵逐位差与控制行定位

[原始数值和来源](notes/batch647_H020_K12_actual_input_difference_and_literal_control_tests_4f20805d.json)。以642原矩阵输入为准，按606保全原15953569350的7×3555实测行取前六行；两组列序已逐签。K12、16、相位16、20、24（后两级另取F15）只读6行，记录每组位差/逐行绝对与相对差。原2ad95f338…的reference_chart前段独立积六行，另用两组行空间薄QR计算‖Qx−Qy(QyᵀQx)‖₂比较最大主角正弦。CPU支持时另设Haswell和/或关闭AVX512F作运算顺序诊断；不复算变形场、旧刚度或用H8的W。

## Batch 648 — H060去程110°至125°的同角两手读数

[原始数值和来源](notes/hand120_4f20805d.md)。从工程根执行 node scripts/H060_convert_signed_upper_moments_to_two_finger_loads_4f20805d.mjs，核4b740ae3…原段；力臂换算与积分不增加平衡场或替代原门。

## Batch 649 — H020独立极片约束空间与自然刚度量尺

[原始数值和来源](notes/batch649_measure_separate_H020_K12_through_K36_natural_chart_4f20805d.json)。在原签六源和参考构形上，逐级将六行与直接逐点求和作对照；用直接行的正交补Q计算‖orth(W)−Q(Qᵀorth(W))‖₂，并测投影自然刚度谱。K12、K36还在Q上单独对角化取归一化因子，列出两套新坐标间范数转换的有限精度数。两套都不是历史W的误差界。大阵只存运行档；命令见参数。

## Batch 650 — H020软指自由295°两原试点续余678块

[原始数值和来源](notes/batch650_resume_the_same_H020_two_material_points_at_1540_4f20805d.json)。参数绑定原两点、原逐块累加和四个应变窗，复查13/01选择、14/00两拒及14/01补偿和。只测两试点膜功、弯功、接触、弹簧和总功不等式；记录重建相位列，未判原投影、驻定或新接受步。

## Batch 651 — 原肩区角向乘积对照的顺序修正

[原始数值和来源](notes/batch651_original_angular_subexpression_order_and_controls_4f20805d.json)。仅交换源表达式匹配次序，先验逆序还原与原几何函数同文；1024/2048/4096三组各10个样点，仍按原组64角。未将候选改动放入材料计算。

## Batch 652 — H060固定自由80°两环方向、两手与三个积分源

[原始数值和来源](notes/H6_80.md)。用三份实读JSON和原始SHA执行 node scripts/H060_midring_orientation_and_work_at_80_from_three_sources_4f20805d.mjs；同点跨档对照材料、接触和总力原签，增量余量不当新的余力。

## Batch 653 — H060三源同点总力与留存84列

[原始数值和来源](notes/batch653_H060_same_point_three_total_forces_and_retained_columns_4f20805d.json)。取545整档中的4197原ZIP，验三份实际材料力和实接触切片；同一点同控制器且候选更新后界归零或保留原锚，按原顺序另组两总力，投影至真实72压力+12相位列。非新积分，不把另组总力充作历史向量签名。

## Batch 654 — 同会话既有中间回执的可达性核对

[原始数值和来源](notes/batch654_existing_intermediate_direct_name_check_4f20805d.json)。行政清单仅加此只读CASE，去掉新增的一行后逐位同。按参数在本作业真实checkout复查文件名、字节、Git blob和原类别，不以无直接命中断定没有读者。

## Batch 655 — H060固定自由80°首段双点实算与原档核对

[原始数值和来源](notes/batch655_first_H060_713_material_blocks_and_original_archive_request_4f20805d.json)。绑定16401943601整档和638原读者；按原序、方向、物理点和继承游标逐项核对，不能以结束摘要代独立检查。

## Batch 656 — 已完成中间回执与原文恢复

[原始数值和来源](notes/batch656_reversible_intermediate_receipt_capacity_4f20805d.json)。在工程目录复现上述旧工况前先执行 python3 scripts/restore_historical_intermediate_receipts_from_fixed_git_4f20805d.py ，再同命令加 --check 核 pointers_before=0。原路径、字节、SHA256、Git blob逐件核同；共享数值入口也先恢复。
