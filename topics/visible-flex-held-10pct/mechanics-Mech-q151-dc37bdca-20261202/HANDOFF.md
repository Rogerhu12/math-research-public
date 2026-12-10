# q151 工程接续 — Mech-q151-4f20805d-20261202

## 当前基线与入口

原七工况和两邻点尚未全过原门，Q0–5不能结题。655已主线 `48e94abf7e3082138bf9a88ae72fddb53f6adafc`；入口：[REPORT](REPORT.md)、[GAPS](notes/global_4f20805d/GAPS.md)、[复现](REPRODUCE.md)、[RUN_LOG](RUN_LOG.md)。完整旧细节沿原notes。


## 原验收与已接受范围

E1300 MPa、ν.38、PA12、几何非线性/材料线弹性Koiter及原几何不变。投影余力≤2e−5；原位移空间、材料源、读面网、角步、接触与罚参数按相邻2%，近零列绝对差。REPORT §9原专项门继续。接受步、能量下降、材料块完成或作业success不代表驻定。

Q1–5沿用750路径点、原选定邻级、hc、方位往返、高幅井/鞍和精度限定。45°/90°临界辅助C差、60°弯曲分量空间差、近自然中面差保留。没有新加整圈细化、疲劳、45°高幅垒、M19或初始0–2.5°门。

H4固定/自由75°、H8软/自由270°原源/面/空间已过，不重开。657已过源/外内、free50已过外内保留；270°两个未驻邻点不替换604整圈峰。腕支撑是实际约束；严格只轴转且无预压允许自然A脱离。每指法向力与端部T上/(2R)分列，线弹场不当疲劳寿命或塑性残余证据。

## 七工况和两邻点：最后实场

| 工况 | 最新实际接收 | 尚未通过的原门 |
|---|---|---|
| H020软/自由295° | 631核14步，r=.000243073588487；i14短组1540/2218，余678，650接原两点 | 驻定、源、原中面空间11.99% |
| H040固定/同步返105° | 617核70步、原63前缀同；r8=.00141070154667，r4=.00141355280205；i70 α1为1505/2218 | 驻定、独立源/面、原外/内空间44.0873%/45.9637% |
| H040软/自由270° | 617核十步、原九前缀同；r=.0151361329126；i10 α1为395/2218 | 驻定、源/面、原外/内空间17.75%/17.48% |
| H060固定/自由80° | 4197原三源已驻；4221新增24方向r=.0772180099723；545同点4436/4436；633核至159；655查[159,872)；无新4221接受场 | 4221驻定与原尺度、4197→4221共同中面；[旧中面2.0489539%](notes/H6_80.md) |
| H080固定/自由50° | 614核63步，r8=.000109444777502；i63 α1拒，α.375035773508为170/2218 | 驻定、独立源、中面；已过外/内保留 |
| H080固定/同步返310° | 599核13步，r=6.77730075155e−5；i13短步α=.313178352321为1172/2218 | 驻定、独立源、原三面门 |
| H080软/同步90°，657 | 622核原48→52步；r32=.0240216606963，i52 α1为2218/2218+22/95 | 新场驻定、原654→657共同中面；旧源/外内不重开 |
| H080软/自由265° | 626核三步；rQ=0.05071005752，原尺度上估0.07104858431；i3 1937/4436 | 驻定、源/面、270°峰两侧原核对 |
| H080软/自由275° | 626核三步；rQ=5.305494163，原尺度上估9.541547726；i3 538/4436 | 同265° |


原尺度上估不是旧W实测余力；supported=true也不等于驻定。[601实场来源](notes/batch601_verified_fields_and_continuations_4f20805d.json)。不从57/7/12旧起点重跑接受前缀。

## 续算边界

**H2。** 631实核607 run48473397361/job148903013558，原13步同。i13选择功更低的短点，i14两大点拒。636 run48520667084 在取原参考15927187326处停止，639读回未过，只接631原14步、1540块。640/641保全实核六档[原始数值和来源](notes/batch645_H020_six_original_archives_and_failed_restore_read_4f20805d.json)；642原A/W/H0首差K12，644未接；647查控制行，649量独立可动空间。[原始数值和来源](notes/batch649_measure_separate_H020_K12_through_K36_natural_chart_4f20805d.json)[原始数值和来源](notes/batch647_H020_K12_actual_input_difference_and_literal_control_tests_4f20805d.json)[原始数值和来源](notes/batch636_H020_fourteen_steps_and_1540_tile_short_group_4f20805d.json)

650两原试点[原始数值和来源](notes/batch650_resume_the_same_H020_two_material_points_at_1540_4f20805d.json)。

**H6。** 613见[实场接续](notes/batch615_verified_F51_continuation_and_fixed_Git_capacity_4f20805d.json)。
615 run48492795085/job148967635380阶段成功，原23→151块，0新接受，ZIP16382495691/465279189 B/5ed53b45…，整档由624核。实际配对1827.11s，准备1329.51s。[原签](notes/batch615_verified_F51_continuation_and_fixed_Git_capacity_4f20805d.json)。

574的84批/33块H0直接复用，raw0067751b…≠历史2f452338…。108真列直接测，4113旧bulk原尺度缺实际δA/H0误差界。614纯读旧M28 runtime成功：23331 B/b39458d6…，实际Python3.12.16/NumPy2.3.5/SciPy1.17.0、线程1；当前574 runtime仍null，实际旧行/旧矩阵仍未恢复。原9源同不能替代矩阵误差界，不把新Q余力改名旧尺度。630六姿态行新上估.0000466368，631实核0.6原M20的A/H0，637极片矩六行5.96638e−6，637实读2961列低阶上估2.27102e−5；旧W与1152高阶列仍未恢复。[原始数值和来源](notes/batch639_H060_original_low_projection_and_H020_restore_4f20805d.json)[原始数值和来源](notes/batch637_H060_low_original_matrix_and_discrete_moment_check_4f20805d.json)；[原始数值和来源](notes/batch631_H060_common_normalization_observation_4f20805d.json)登记两实档诊断。[原始数值和来源](notes/batch630_H060_discrete_jets_and_independent_fold_reader_4f20805d.json)。628物理不改，后读回使用562ad49c…与292850d2…模板。

653三源84列[原始数值和来源](notes/batch653_H060_same_point_three_total_forces_and_retained_columns_4f20805d.json)。

**两H4。** 617 run48495121243已核601两原档；619只接原未完试点，固定用92ff，软指复用原三角函数表。623正定块只做模型比较。[617](notes/batch617_two_completed_H040_archives_and_original_readers_4f20805d.json)。

**两邻点。** 626 run48507721446已实核局卸265°、加载275°；[原始数值和来源](notes/batch629_H080_neighbour_saved_trials_4f20805d.json)。629 run48511871437的265°同点两项手指梯度精确比较失败、未动原材料，275°仍算。635 run48520144653/job149060545316按完整两指已测整对从原626档的1937块恢复，原exact=false留存。[原始数值和来源](notes/batch635_retain_265_original_trial_and_both_finger_records_4f20805d.json)[原始数值和来源](notes/batch633_first_eight_H060_and_unqualified_265_replay_4f20805d.json)

**free50。** 614核598原档，63步，α1普通ΔE=+5.24665e−11 Nmm被拒；仅续α.375035773508的170/2218，不改paired。[616](notes/batch616_free50_actual_63_steps_and_pending_trial_4f20805d.json)。

**657。** [657真实读回](notes/batch625_H080_sync657_52_steps_4f20805d.json)。622 run48501675991/job148997301220读回598原ZIP，旧740件同。新52步场x07273e87…/d2ba2d344…，r32=.0240216606963，原i52 α1剩73矩形。625原420dc+有限样条值缓存，未来纯读也用622复核；W48为原CASE名，不是步数。未驻，原654→657中面门开放。

**返310°。** 620 run48500080169/job148991988513已核，28479 B/4440d095…同点观测，ZIP16382730828/34140488 B/a0912e34…。M24原始A/W/H0与75输入件复用，原已知3563列可实测；36pressure四块raw均不同，不支持旧尺度。624先用原13步、原x/d、未完1172块算完原短步，后续新W仅为优化，旧36留空。不得重算M24。末3列保持原G5/2048 Gram。[原检查](notes/batch620_H080_return310_pressure36_saved_field_observation_4f20805d.json)。


633两job核628和265°，629恢复合格数0。634五软指实测余量均未过；H6直读模板未绑。[原始数值和来源](notes/batch634_five_finger_balance_checks_and_paired_bounds_4f20805d.json)


648同角腰/端力换算及负功[原始数值和来源](notes/hand120_4f20805d.md)。

655首段工单[原始数值和来源](notes/batch655_first_H060_713_material_blocks_and_original_archive_request_4f20805d.json)。

## 下一步

1. 633核628实档，638及643合请H6 [159,4436)六段，逐档待核[原始数值和来源](notes/batch643_H060_lanes_and_H020_paired_work_4f20805d.json)，624续返310。625从622实档续657。619两H4、618自由50°正式归档后按原reader逐件核实际步数/余力/游标。
2. 返310待实测，不重算M24。H6旧尺度继续以实证为限，不用哈希不等断言物理不一致，也不以同配方推定一致。
3. 428负责H4/H6，447负责free50/657，root负责绑定、邻点和主线，cloud_recovery负责每小时两仓真pull与规则。未绑源码不是运行。

## 规则与容量

656按654直名审查恢复原文[原始数值和来源](notes/batch656_reversible_intermediate_receipt_capacity_4f20805d.json)。

R69 48435283307/19，11:45:04/11 UTC双pull规则不变。R70截止12:45:04。

[628实签](notes/batch628_H060_verified_parent_and_H080_matrix_observations_4f20805d.json)。615将四个本会话tar从当前树移至固定374ddd历史读取，总2898788 B，源码接线后净省2893849 B。每档固定path/size/Gitblob，显式fetch一次后整字节BytesIO；原CSV逐成员SHA256、路径/类型、seen及原子恢复逐字保留，不生成或暂存新tar。消费者仅一import/一入口替换；源代码及其逆改根已核，615 H6原恢复步骤已过。619另将30个历史读回整件固定在39cd8ae5…，Step6在消费前按原签名全复原。

625将56件完整历史读回固定bbfb86ff…，沿619原算法在Step6消费前恢复，净减1633994 B。[历史正文索引](notes/historical_readback_capacity_bbfb86ff_4f20805d.json)。

备用只传每件<100000 B完整UTF8，禁大数组/编码/片段；仅本工程写入，不改课题README/QUEUE/研究会话。非快进接最新main，不强推。大数组留原Actions及脚本/哈希，不交PDF。HANDOFF<10000 B。
