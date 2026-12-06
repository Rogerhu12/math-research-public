# q151 力学计算记录

第1至227批的运行、实际恢复、失败位置和更正记录已整份保存。按原提交浏览时，历史记录中的相对链接仍从原工程根目录打开。[原位置浏览](https://github.com/Rogerhu12/math-research-public/blob/2263f74c1bd13ad645905155b733be204de394b2/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md) · [完整逐字归档](notes/RUN_LOG_through_227_4f20805d.md)

| 截止批次 | 原提交 | 原文字节 | SHA-256 |
|---:|---|---:|---|
| 227 | `2263f74c1bd13ad645905155b733be204de394b2` | 99,552 | `ef9b5d391f4382b21fc3601dd31f71f6cdef9adc253a26df9299ebd491fac23c` |

## 最近的实测和接续

| 批次 | 已实测的范围 | 记录 |
|---:|---|---|
| 225 | H150/.6 mm固定指距、下极自由从自然形到65°。加入三个真控制点后，16种手持工况共有151个受理点。 | [去程原场及当批命令](notes/reproduction_batch225_4f20805d.md) |
| 226 | H150/.2 mm软指自由去295°在2048角点重新驻定。30°近满瓣井鞍得到新增972个方向的虚功。该批登记了625控原数组的保存任务。 | [独立源、折点与原数组](notes/reproduction_batch226_4f20805d.md) |
| 227 | 同一.6 mm真实去45°场分别松腰和松极。.8 mm固定同步返310°获得本场3584维谱。D150/.6 mm五个固定半幅和H150/.8 mm两个增密半幅已有两源读数。 | [释放及离散检验](notes/held_release_stability_and_material_space_checks_4f20805d.md) · [当批来源](results/source_receipts/public_batch_227_sources_4f20805d.json) |

各工况截止角、数值空间和待验收量按真实回件更新。[主报告](REPORT.md) · [当前缺口](notes/global_4f20805d/GAPS.md) · [复现入口](REPRODUCE.md)

### 228 — 原载荷与原材料块

已签原档中49个新载荷点由纯读任务核前驱，正式表仍151点；全部通过才变200。H6零方位半幅原328/556块完成，接续只修不一致自然态行。R43两仓实际pull22:54:36/39 UTC，README未变。[本批命令、真实停止点和完整历史归档](notes/reproduction_batch228_4f20805d.md)。

同批正式收新增八点并合159点载荷表；625原场及610套同x G5已保，十零端向量、两细方位原圈及H6另100场纯读。两真实握持从75°/55°继续，H6/30只改原K57身份。R44实际pull23:24:58/23:25:03 UTC。

### 228a — 任务名称入口修复

第228批run47583914554在规划阶段拒绝81/82字符的两个目录名称；八项数值计算均未启动。只缩短名称，八个原脚本和argv逐项保持，重新发起原请求。[错误、原日志哈希和更正映射](notes/batch228_planner_case_name_correction_4f20805d.md)。

### 230 — 软指真实跨直角与原场接续

第220批另八实控已按23原文件复现：.2 mm同步至55°、.8 mm下极自由至100°；正式聚合仍159，待正在运行的49旧实控读者后并集。60°两实场原弦消元曲率低于稠密分辨，未判完整空间稳定。五任务续两个真去程、.4 mm实际8192游标、30°原M11坐标和D150天然参考。[来源、范围与命令](notes/reproduction_batch230_4f20805d.md)。更正后的第229次run47584571911规划成功，八项已创建。

### 231 — 原梯度归属与整条定幅材料空间

49旧握持实控读者在原JSON数字类型签名处停止；改按已核原ZIP的原写法复核归属，原梯度/场/前驱门槛不变。H150/.2 mm、30°读取25原场，复用已接受i12，其余24控在本壳3045系数/3037自由方向内松弛并逐量比较；均未提前增加受理点。R45/R46两仓真实pull与未变README已核。[原错误、复用范围和命令](notes/reproduction_batch231_4f20805d.md)。

### 232 — 两个真实手持末场、首折点邻厚和原工件

H4固定／自由实到70°（三新增点已按9原件重放），原75°候选续算；H8软同步由已签未发表原ZIP读真实末场后续算。30°K81/M9首局部折点与45°M11正1%厚侧按18原件收录；H8独立50°K36按4原件受理，手力/矩与两面已过，中面绝峰仍差2.51782%。五任务为两条真手持、两个30°邻厚及90°两完成原档的顺序纯读。正式载荷聚合仍159。[实际数值、来源与命令](notes/reproduction_batch232_4f20805d.md)。

### 233 — 219个真实手持控制与六个半幅材料空间

49个原加载控制已读回并与旧159点、后继8点及H4三点按前驱合为219；完整细空间往返仍0/16。最大已测每指开口力21.39242 N、最大合矩.518134 N·m均为全程峰值下界。H1五角及H6零角半幅从3009加至3045系数，G5相邻与双源72/72均过，原场零修正复用。三个原接收器按39份原短件重放逐字一致；另接H2固定／自由65°后的真候选和H2软自由原ZIP末场；两个非数值任务画实际覆盖并检查公共Git对象传输。R47真实pull及不变README已核。[实际原件、准确命令与范围](notes/reproduction_batch233_4f20805d.md)。

### 234 — 224实控、90°薄侧与同源井鞍继续

H2固定／自由五个实际控制已按11原件核，224表按真实末场合并；完整细空间往返仍0/16。90°M11薄1%出现正／负／正的三实截面，18项跨源过；M13尚无井鞍，已驻中场及井侧两点与第三G3的226/328原块复用。四任务续H8固定同步原档、M13井和鞍，并重发已完成H1/H8细方位小档。219图已实出，R48真实双pull已核。[原件、命令与范围](notes/reproduction_batch234_4f20805d.md)。

### 235 — 四条真实握持继续、松极完整谱与同场梯度

H6真实45°松极留腰已完成4131维谱，原分类中性或未分辨，幅比1.00001843、每指残力约.00013 N；松腰的已受理正谱结果直接复用。五体625原控中的620数值场现均保存同x G5，原G3仍25，无新积分。两接收器按15原短件逐字复放。四#223真实握持从各自签名ZIP实际末点续算，不按旧传入点数猜新终点；全细空间往返仍0/16。[实际范围、原件与命令](notes/reproduction_batch235_4f20805d.md)。

### 236 — 原材料方向、实际相位档与H6百场来源

H6其余四角100原控按9整原件逐字复放，97个不同x/G5；92内部点中88承前、4个原签起点，四独立末场与共有零场另列。无新增平衡或积分。四个独立任务处理60°原物理行重放、H8细角原停止/H6松极全谱、三体实际2.5°方位档及精确原Git对象运输；235四握持已在run47595560239启动。R49真实两仓pull已核。[原范围与命令](notes/reproduction_batch236_4f20805d.md)。

### 237 — 六条细方位闭圈、90°两侧与两项真实握持续算

六体5°/2.5°共控与细步去返已分表，近零相对例外与D150实际回差保留；90°M11薄/厚1%两侧已实测，临界厚度误差过、幅值误差另列。H6真45°松极4131谱原分辨仍中性或未分辨。五接收器按53次完整原件输入逐字复放。两job接H8真70°细步及270°原8192源游标；仅前者启用三个保留原接受门的搜索模块。R50实际双pull及不变README已核。[原件、结论范围及准确命令](notes/reproduction_batch237_4f20805d.md)。

### 238 — 原M11虚功、真实握持与共有零场接续

60°原井鞍新增780方向虚功已按16原件逐字复放；旧两场在新空间未驻定，M11差能留空，改从同一原中场追踪。两Q0任务接H6真实4131末场与H2原295°独立4096积分，缺失附加日志不再挡住已签终场。H6共有零场真实迭代2及数值逆完整保存，启用原样本缓存续算。另取五条原细方位PNG，附精确重复候选审计；首项真正双仓pull接替旧rules第50次。正式握持仍224点、0/16完整细圈。[准确来源、状态与全部argv](notes/reproduction_batch238_4f20805d.md)。

### 240 — 0.1 mm整条定幅路径、45°原薄侧与15张原细步图

两条作业处理本壳0°/30°原25控制在3045系数空间的松弛，原自然A及已接受半幅直接复用。45°M11薄侧只读已签原档，不从步骤成功推断驻点。五体15张原PNG已按原CSV及逐图裸数据散列核对；没有新绘图或平衡。R51/R52真实双仓pull均完成，根README未变。预取实际2661个缺失Git短对象、9.5526秒，原4462正文验证完成；不外推性能。[原来源、范围与稳定命令](notes/reproduction_batch240_4f20805d.md)。

### 241 — 独立80°手持热点、原750定幅点与必要窗口

H6固定自由独立80°的4197允许方向场在G5/G3×4096已驻；4185→4197开口/矩差.0283%/.5610%，中面2.0489%另列，独立8192、读峰及谱仍待，不加224真实前缀。两接收器按15完整原件逐字复放。10任务先接该实际终场，再核半转与60°原几何，并核H1/H2共25个峰或端点；原完整曲线和已过物量直接用。[原范围与命令](notes/reproduction_batch241_4f20805d.md)。

### 第242–256批的实际运行

| 批次 | 已取得的结果与接续 |
|---|---|
| 242–247 | 60°固定弦M9测得局部折点，原井与鞍有同支能差。H150定幅端与自由方位峰取各自原场，两种手持释放保留母场。[242](notes/reproduction_batch242_4f20805d.md) · [243](notes/reproduction_batch243_4f20805d.md) · [244](notes/reproduction_batch244_4f20805d.md) · [245](notes/reproduction_batch245_4f20805d.md) · [246](notes/reproduction_batch246_4f20805d.md) · [247](notes/reproduction_batch247_4f20805d.md) |
| 248–252 | 90° M13在.00218 mm取得井、鞍及净垒，M11→M13差7.603%。实测手持表合至234点，并接续原圈与目标角窗。[248](notes/batch248_measured_M13_barrier_thinner_wall_and_actual_hand_archives_4f20805d.md) · [249](notes/batch249_original_grip_stops_H060_zero82_and_thirty_degree_walls_4f20805d.md) · [250](notes/batch250_actual_fold_centers_M15_endpoint_work_and_retained_upper_source_4f20805d.md) · [251](notes/batch251_measured_grip_archives_local_strain_directions_and_figures_4f20805d.md) · [252](notes/batch252_four_actual_235_held_parents_and_unchanged_first_returns_4f20805d.md) |
| 253–255 | 签名工件补齐五条手持路径的22点，5°主表至256点。.8 mm软同步实收45°及90°的四次释放，.8 mm软自由270°积分及面网已过，中面峰空间差3.868%。H150/.1、.2、.8 mm的三个自由方位矩峰已核相邻材料空间。[253](notes/batch253_selected_material_fields_and_original_grip_outputs_4f20805d.md) · [254](notes/batch254_six_local_membrane_directions_and_accepted_phase5_4f20805d.md) · [255](notes/batch255_actual_archives_and_two_remaining_field_corrections_4f20805d.md) |
| 256 | .8 mm软同步70°至90°八个2.5°点与5°实场同角比较，.2 mm软自由295°的同场4096余力2.05890×10⁻⁵超门。H150/.4 mm去160°峰通过两轴九量，四个自由方位峰共36/36。60° M11实井幅8.49188 mm，鞍侧第二截面G3已存108/328。[256](notes/batch256_measured_hand_windows_and_original_branch_recovery_4f20805d.md) |

第256批提交 `619a39a7a85f8d5353211b3bf17d5f34f06b9ed8`，Actions 运行 [47628505251](https://github.com/Rogerhu12/math-research-public/actions/runs/47628505251)。两份原档读取与一份鞍侧续算各有独立的稳定作业参数。R60两次真实拉取分别于08:11:53.377129和08:11:56.844030 UTC完成。[第256批来源表](results/source_receipts/public_batch_256_sources_4f20805d.json) · [双仓实际时刻](results/source_receipts/rules_refresh_round60_artifact_4f20805d.json)

### 第257–261批：原路径与必要材料差

| 批次 | 实际工作与已接收范围 |
|---|---|
| 257–258 | 接续.2 mm软指自由295°的原4096场；读取两条原握持档；.1 mm30°两个谷邻点插入3009中间层，去30°低井继续自己的4035坐标。只读原档与数值续算分别记录。[258来源](results/source_receipts/public_batch_258_sources_4f20805d.json) |
| 259 | .8 mm软指同步完成145/145点首返，385点主库存中只有这一条完整精化首返；.6 mm固定自由接至80°后，从原85°未完场继续。D150返20°峰通过两源和材料空间九项核对，五个实际自由方位峰累计各45/45。60°M9厚1%反力谷底实测为正，M11仍待。[259来源](results/source_receipts/public_batch_259_sources_4f20805d.json) |
| 260 | .1 mm0°/45°的13个新增定幅实场，两源主量78/78、旧至新材料空间35/78；0°最后两点与45°零端均通过六主量。六项作业读取H8软自由原整档、绘制已收H8同步145点、接原H6/80的8192块、补H8/50两窗口、诊断H1/45真实第80步、求H1/0十个3009中间层。[260来源](results/source_receipts/public_batch_260_sources_4f20805d.json) |
| 261 | .1 mm30°的第11、13控制实际校正26、24步，3009至3045六主量12/12；近零S的4.44×10⁻¹⁵ mm绝差单列。H6/80连续与独立场的同控桥接只分列各自源与方向，不新增混合误差门。H1/60原数值步骤已结束，发布步骤失败，改只读原ZIP。[261来源](results/source_receipts/public_batch_261_sources_4f20805d.json) |

第260批已推送提交 `61f96f63686914464fbe6ba0177334e9c2bed934`，实际运行 [47634156030](https://github.com/Rogerhu12/math-research-public/actions/runs/47634156030)。第261批两点正式接收器由11份完整原件、247155字节独立回放，与48721字节正式JSON逐字一致。原2%门和驻点门不变；未完成的角段、材料比较及井鞍仍保留实际状态。[稳定启动参数和回放命令](REPRODUCE.md)


### 第262–270批：真实完整握持圈与逐量材料核对

| 批次 | 已推提交 | 实际Actions运行 | 来源与计算范围 |
|---:|---|---|---|
| 262 | `1db73c17bc2b78b441fd975585283c2a70fb0de8` | 未新增数值作业 | [本批来源](results/source_receipts/public_batch_262_sources_4f20805d.json) · [说明](notes/batch262_actual_complete_held_cycle_figure_4f20805d.md) |
| 263 | `767b009a8606767e206e6f43d052a18762ad4a1c` | [47636993792](https://github.com/Rogerhu12/math-research-public/actions/runs/47636993792) | [本批来源](results/source_receipts/public_batch_263_sources_4f20805d.json) · [说明](notes/batch263_actual_saved_hand_paths_and_45_degree_upper_flank_4f20805d.md) |
| 264 | `706ec2d8d022daa48318eee110c58008cb04d1f0` | [47638598702](https://github.com/Rogerhu12/math-research-public/actions/runs/47638598702) | [本批来源](results/source_receipts/public_batch_264_sources_4f20805d.json) · [说明](notes/batch264_two_actual_soft_grip_cycles_and_H060_fixed30_controls_4f20805d.md) |
| 265 | `5fcdab47ba1ad5f4f531f59317a45a0123989978` | [47639361083](https://github.com/Rogerhu12/math-research-public/actions/runs/47639361083) | [本批来源](results/source_receipts/public_batch_265_sources_4f20805d.json) · [说明](notes/batch265_actual_small_wall_fields_and_saved_fold_archives_4f20805d.md) |
| 266 | `16509b364ca97ad3262cab9875e2bd76852d5133` | [47639919658](https://github.com/Rogerhu12/math-research-public/actions/runs/47639919658) | [本批来源](results/source_receipts/public_batch_266_sources_4f20805d.json) · [说明](notes/batch266_measured_522_hand_controls_and_three_original_continuations_4f20805d.md) |
| 267 | `d28a28a0fb0905c4ce1177004703d7bd742618c8` | 未新增数值作业 | [本批来源](results/source_receipts/public_batch_267_sources_4f20805d.json) · [说明](notes/batch267_actual_H060_valley_and_both_soft_grip_cycle_figure_4f20805d.md) |
| 268 | `4472084f429e94ec09963f132da18626b1efafa7` | [47641268183](https://github.com/Rogerhu12/math-research-public/actions/runs/47641268183) | [本批来源](results/source_receipts/public_batch_268_sources_4f20805d.json) · [说明](notes/batch268_actual_60_degree_critical_thickness_and_two_minimal_continuations_4f20805d.md) |
| 269 | `446141b7d4e48e8c0490759f169bfd91c89cc766` | [47642926247](https://github.com/Rogerhu12/math-research-public/actions/runs/47642926247) | [本批来源](results/source_receipts/public_batch_269_sources_4f20805d.json) · [说明](notes/batch269_actual_525_hand_controls_and_original_peak_searches_4f20805d.md) |
| 270 | `de93b23f7f6e682a9d90e107b46b5ca49d917120` | [47644373007](https://github.com/Rogerhu12/math-research-public/actions/runs/47644373007) | [本批来源](results/source_receipts/public_batch_270_sources_4f20805d.json) · [说明](notes/batch270_ten_zero_angle_controls_and_three_actual_grip_archives_4f20805d.md) |

0.8 mm软指的两种下极条件各已有145个实际控制，两条完整首返分别保留自己的材料场、分矩和三面峰。16种握法的较细实际库存已按前驱由509、522增至525；新增的0.2 mm固定／软指自由转动三点在第271批正式表中合至528。原16条F15完整首圈与0.2 mm四条第二圈继续复用，不把新的16条最高阶整圈作为验收条件。[528个实控](results/source_receipts/sixteen_grip_load_bounds_with_actual_528_controls_4f20805d.json)

0.1 mm、0°的十个实控完成3009中间层：独立源六主量60/60、3009→3045六主量60/60通过2%；2985→3009的17/60保持原标。0.1 mm、90°零端和0.6 mm、30°第11控制的三能三面峰也已逐量接收。60°固定原弦M9→M11临界厚度差0.98859%通过，而折点幅值及部分响应仍未通过。[十点三层](results/source_receipts/H010_fixed_zero_ten_measured_material_controls_at_three_displacement_levels_4f20805d.json) · [60°折点](results/source_receipts/a60_M11_measured_affine_fold_and_a30_M11_two_saddle_sections_4f20805d.json)

第271批新增正式读数：30°K81/M11临界厚度0.004209207349 mm，M9→M11差3.69249%仍超2%；90°M13、厚0.0021146 mm已得到本厚实井，鞍侧G5保存537/556块，尚无第二厚度的净垒。D150/.6 mm四个实际满幅，独立源六主量24/24、位移空间22/24通过；仅30°与60°中面峰差5.28495%和2.68251%。[折点和第二厚度原件](results/source_receipts/a30_M11_measured_fold_and_a90_M13_second_thickness_minimum_and_saddle_source_4f20805d.json) · [D150四个满幅](results/source_receipts/D150_four_measured_full_amplitude_material_fields_at_30_45_60_90_degrees_4f20805d.json)

第271批启动项及各原输入以[本批来源表](results/source_receipts/public_batch_271_sources_4f20805d.json)为准；脚本提交和作业启动本身不计新增平衡或收敛结果。每个续算恢复自己的原前驱与完成的积分块。


### 第271–276批：实际端点、井鞍与局部握持峰

| 批次 | 已推提交 | 实际运行 | 本批计算范围 |
|---:|---|---|---|
| 271 | `5d0a46424376f3ad32a89e14a79b618a554ccdb7` | [47645186287](https://github.com/Rogerhu12/math-research-public/actions/runs/47645186287) | 两条.2 mm原握持前驱、.4 mm返105°窗口与两个纯读 |
| 272 | `95e346191c18c78c14e63389117584c3a8040fa0` | [47645286909](https://github.com/Rogerhu12/math-research-public/actions/runs/47645286909) | 30°M13临界厚度、90°第二厚度鞍、.1 mm零角第8控、D150两个满幅中间层 |
| 273 | `7b585555ff8131bebbbbb4e108908d596849a37f` | [47645925731](https://github.com/Rogerhu12/math-research-public/actions/runs/47645925731) | .4 mm软指自由270°保存场续算及60°M9薄侧纯读；接收539实控 |
| 274 | `1a687f576b2cd92b7d747ed0930294979ddc75f4` | [47647018622](https://github.com/Rogerhu12/math-research-public/actions/runs/47647018622) | 两段软指峰值窗口、.1/.2 mm的30°实际内峰和.2 mm的60°端点纯读 |
| 275 | `ee5fb8ce035df8828e28c8995085a4cb79cca7d6` | [47648650616](https://github.com/Rogerhu12/math-research-public/actions/runs/47648650616) | 两个原档纯读和.2 mm、60°满幅从真实第80步继续；[逐文件来源](results/source_receipts/public_batch_275_sources_4f20805d.json) |

60°固定原弦、厚.001908991194 mm的M11同厚井鞍净垒5.626901394×10⁻¹⁰ J，相邻M9差.270905%，已通过2%。60°M9临界厚度的±1%侧亦均实读；薄侧相连低翼、谷、高翼为正／负／正反力。第275批再接收H150/.1 mm、30°满幅真实第53步和H150/.2 mm、60°零幅第6步，两场三能三峰的双源及相邻空间各6/6通过；前一场矩与相位反力空间仍各差4.59186%。[60°净垒](results/source_receipts/a60_M11_connected_affine_well_saddle_and_measured_barrier_4f20805d.json) · [两个端点数表](notes/held_and_free_shell_measurement_tables_4f20805d.md#两处新接收的定幅端点)

第276批接收.6 mm、30°满幅的第三材料层：原3009坐标第31步保留，3045坐标仅实际校正1次，主六量源及两种积分下的相邻空间各6/6通过。旧中面2.81317%差保留，新相邻差为.00871154%。30°M11真实井鞍也已从#268原档接收；原结束错误是写外层状态时的KeyError，不否定先保存的实际accepted_root。净垒3.077807656×10⁻¹⁰ J，相邻M9差30.4091%，仍需其本量材料核对。H150/.8 mm固定同步返310°的3596允许方向场已接收，指力及三个矩相邻差均<.11%，中／外／内峰仍差3.75527%／19.82055%／15.38944%。[第276批来源](results/source_receipts/public_batch_276_sources_4f20805d.json)

第275批四握持纯读的数值步骤成功，发布因原目录容量界限而中止，输出完整存于官方工件15987159080（25086字节，SHA-256 `7314187df2a286b20d3ceef3723c6153434423b6cfd117b25cdbfe6b1c6537a5`）。释放已归档副本后，第276批只重发原纯读请求，不重新运行四条物理路径。另两项仅读取.1 mm低幅4035坐标原保存场，以及在.8 mm返310°实际共同面峰补一个半径减半的三方向窗口。


### 第276–278批：恢复修复、原端点与两个空间差闭合

第276批公开提交`16af5ea4c3f9c78c086da55f15ec5052901f2c2d`、运行[47650607735](https://github.com/Rogerhu12/math-research-public/actions/runs/47650607735)的三个新任务都在原件恢复第6步失败，第7步全部未执行。第277批`b00120e13fe324aba402a95dfc2c3ed66dd84124`（[47651391913](https://github.com/Rogerhu12/math-research-public/actions/runs/47651391913)）仅修复已签名规则重跑记录的精确路径并重发原三项。四握持纯读于2026-12-06 12:53:05 UTC完成，第12步于12:53:22成功；该次实际恢复验证通过。[修复边界记录](results/source_receipts/recovery_scope_for_registered_rule_rerun_transport_files_4f20805d.json) · [277逐文件来源](results/source_receipts/public_batch_277_sources_4f20805d.json)

第278批接收三个实际结果组：.2 mm、45°零幅的六主量双源/相邻空间均6/6通过，满幅仍是已存第80步；D150/.6 mm、30°和60°的3009→已受3045三能三峰各12/12通过，两个中面差仅.00663113%与.00303445%，旧2985→3009差保留；.1 mm、0°第8瓣幅点实际3045第7步的双源六量6/6通过，而原2985→3045仅2/6，膜能与三层峰仍超2%。[本批逐文件来源及5个作业](results/source_receipts/public_batch_278_sources_4f20805d.json)

本批只读取.4 mm固定同步返105°原档及.2 mm、45°原两行源/满幅第80步；在.8 mm软指自由270°原3017场的已存候选积分游标继续；对30°原M11井鞍测M13新增972个材料方向；另只求.1 mm零角第8控的3009中间场。第69次实际双仓库pull分别于12:39:03.694127和12:39:06.698061 UTC完成，两个根README均未变，见[原检查](results/source_receipts/rules_refresh_round69_original_4f20805d.json)和[官方工件](results/source_receipts/rules_refresh_round69_artifact_4f20805d.json)。


### 第278–279批：568个真实握持控制与四个原源接续

第278批已推`603c9f3ff4bf1eac5f236bd6e88425f391f771ba`，实际运行[47651965168](https://github.com/Rogerhu12/math-research-public/actions/runs/47651965168)。其中.2 mm、45°原档纯读第7步于12:59:39 UTC成功，第12步于12:59:48成功，输出绑定原G3第80步及自己的两条源银行；.8 mm软指270°继续、30°M13同井鞍新增功和零角第8控中间层分别沿原参数运行。

第277批四原档已正式接收29个新增握持平衡，累计539→568：H4软指自由到105°，H2/H4/H6固定同步到80°/95°/110°。其余旧行逐一按原x签保留。四条原停因均为Timeout；H2另留历史prior_launch错误，不替换本次停因。H6固定同步已过的实际指力峰为每指9.22758204 N（75°），已测合矩绝对峰.215508869 N·m（60°）。16种工况的60°分矩读数均齐。[四档29个新增控制](results/source_receipts/four_measured_253a_held_branches_and_29_additional_loads_4f20805d.json) · [568个控制及实际覆盖](results/source_receipts/sixteen_grip_load_bounds_with_actual_568_controls_4f20805d.json)

第279批仅接续四个已明确的原源问题：读取H4/H8正瓣幅原档中的驻点及未完源游标；H6固定同步从真实110°和已有115°候选走至125°；H2/45满幅从真实第80步继续，原半幅和零幅保持；H1低井从4035坐标第120步继续。最后一场G3余力3.329095735×10⁻⁴，仍未驻；原3次物理HVP后的余比约.88446，因此只把每步上限调至24，保留原完整源、方向判定和能量线搜。[279全部来源与argv](results/source_receipts/public_batch_279_sources_4f20805d.json)


### 第279–280批：实际正瓣幅与局部手持峰

第279批已推`537e4f98df5ed37526d00bce1a2a1ba19112581b`，运行[47653014133](https://github.com/Rogerhu12/math-research-public/actions/runs/47653014133)。双厚正瓣幅原档纯读于13:13:20 UTC成功，发布于13:13:29成功。H4/.4 mm的30°满幅与第3控分别实际34、19步，H8/.8 mm的30°、45°满幅分别19、41步。四场主六量的双源核对24/24通过，相邻空间22/24；H4/30°第3控中面差8.1947646%、H8/30°满幅中面差5.1249194%仍超2%。[四实际场](results/source_receipts/H040_H080_four_measured_fixed_amplitude_fields_and_their_spatial_comparisons_4f20805d.json)

H4固定同步返105°的632→638方向实场，每侧开力2.84567056 N，上下及合矩−.0265484224、−.0207082072、−.0472566297 N·m。力和三个矩空间差均<1.17%，中面差.4261%；外/内峰仍差33.81075%/25.98649%，罚能15.9214%，总势.05705%。该独立局部场不增加568条路径控制。[原两窗场](results/contact_H040_fixed_sync_return105_two_pad_windows_measured_638_forces_and_peaks_4f20805d.json)

第280批仅增加H8固定自由50°实际中面峰3个窄方向、H4固定同步返105°两个实际表面峰各3个方向，以及上述两个定幅场的3009中间空间。第277批H8返310°任务在新单窗构造时误用了旧窗口的恢复守卫；尚未开始新3方向的材料功。本批只在新窗口内恢复真正的物理构造器，原36/12方向恢复守卫及3596数值保留，再执行同一个3599目标。

R70实际pull于2026-12-06 13:09:25.628692 UTC（公）、13:09:29.664094 UTC（私）完成，两根README均未变。回收提交`29d5b2d8e4b16cd6d1d6091175ab327fa6d3ed46`仅归档52个已完源块索引，原件可由不可变Git及5个有效官方档案恢复，净释放1064753字节；两个不满块索引和缺原档的一案保留。13:20:45终端重试仍不可用，已有计算继续运行。[R70原检查](results/source_receipts/rules_refresh_round70_original_4f20805d.json) · [R70工件](results/source_receipts/rules_refresh_round70_artifact_4f20805d.json) · [280来源](results/source_receipts/public_batch_280_sources_4f20805d.json)


### 第281批：原场继续与0.2 mm、60°满幅实测

- #275实档 `15990380801`（215111099 B，SHA-256 `def81a438d46a64b28f3fbeeaeef4d144487bf6dedbd53a09707e11145bba773`）给出H020、60°满幅从第80步继续一次后的第81步场：G3/G5驻定残差分别为1.91774144e-5、1.91773069e-5，主量双源6/6，相邻空间主量5/6。最大中面应变差7.24254068%仍未达到2%；S反力/力矩的3.3407904%辅助差保留。原半幅与零端复用。本批只补这个满幅控制的3009中间离散场。
- #278同场新增方向计算已完成：K81/M13在原M11井、鞍两个场的G3/G5共四组新增972方向虚功全部来自实际计算，七个原有见证分量与能量核对通过。正式记录保留四个6600维数组的原档哈希；这些不是新M13平衡根，不新增能垒结论。M13自然参考与折叠厚度继续用#272原作业。
- H040、H080继续各自原保存场，保留全部两种积分源与各厚度自然参考，已接受控制不重算。首个未完成控制分别是H040/45°第20步、H080/60°第5步；每个Newton校正的Krylov最多3次改为最多24次，原曲率截断、相对残差、Armijo与驻定门槛不变。若首个控制仍未完成，不把后续控制写成已完成。
- H020软指自由端返295°继续原4096积分与原试探步。原#257清单登记了532 B试探日志；该轮尚未成功读取正文，后续实际归档核对确认此文件未进入ZIP，见第282批。新增脚本按原单元顺序累积完整能量、1935维梯度、面积与六层极值，并每32块保存可续的部分和。原瞬态几何缓存不是持久归档，不将其当作可恢复的数据。
- 16案握持对照表更新为实际568个细化控制及现有局部核对。原整圈、松手与通过项沿用；本批未增加全16案最高阶整圈或全部幅值点细化的门槛。


### 第282批：零方位i8中间层及原入口修复

- H010、0°、i8（C=5.9849481372992654 mm）实际3009中间场第7步完成。G3/G5主量6/6；2985→3009主量2/6，3009→3045主量6/6。后者中／外／内绝峰相邻差约.00231982%／.00042354%／.00000060545%，S近零的辅助相对差94.977%与绝差2.6862e-16 mm一并保留。膜能从原2985场1.6462945267809143e-6 J变为3009的0.0000011747406251029967 J，3045为0.0000011747406226956954 J；同一3045零端膜能0.0000014565718677098486 J。上述i8与零端的差是膜能差，不能当作总能垒。原档15989739331，215167593 B，SHA-256 d4822c901733e19879860a015edd72c955a9f5c12c9c5ba83ae8fc6f8274e160。
- H020/60单i0中间入口的动态函数原名`owner`与原函数局部源记录同名。读取原manifest时就会触发UnboundLocalError，位置先于数值档下载与本级自然参考、材料源计算。修正版只将模块绑定名改为`producer`，参数、源、求解门槛和物理模型不变；原281同批另外三项继续运行。保留原提交身份，单独登记这一入口修复。

- H010、45°的原i0/i4两个场各从实际第80步继续一次到第81步。双源主量12/12；相邻空间主量9/12，满幅中面差7.80009%，i4膜能及中面差27.6056%／28.58359%。本批只补这两个原控制的3009中间层；已接受i12沿用。
- #268的H060软指同步85→87.5→90°半步与#241的H020/90两控制原计算已成功结束。两者只在小结果写回的200 MB目录门前退出，官方数值档分别为15990193983（4474440 B，86b79a05e1d5784d8254a3665d3f3dd295ca123aed60ba769e131c02c7284985）及15990815918（217227502 B，b267c42d9356f3e89e545c45bf073cd223c1234408681f4f629d7155f4062768）。本批两个纯读任务只接收已计算数据。
- #281 H2/60入口的真实211 B失败记录为UnboundLocalError（原13:46:06 UTC），本批按上条修复再派。H2返295°原13:46:54 UTC在读取已登记的诊断JSONL时遇到KeyError；官方#257 ZIP及首次Git发布均无该正文，故不推测旧步是否已拒。仅对这个指定ZIP、SHA与指定诊断文件记录member_present_in_zip=false，原两个候选按完整G5再评估；物理场、梯度、源签与门槛全部保留。
- #280 H4返105°在恢复原6个压力方向的虚功时，严格owner比较未通过。本批从已签638方向归档的parent.material_windows直接重建原函数，保留逐项owner、矩阵和数组SHA比较；新增两处表面极值的六方向不变，未重算旧已接受的虚功或自然矩阵。若身份仍不等，另存expected/observed诊断后停止该支，不放宽判断。
- 60° M9减薄1%的三个实截面与厚侧已在原正式表中，本批改正两处文档的过期“待核”句，不增加M11邻厚或新的全局验证门。目录回收沿原已验证范围，仅替换16个已有完整官方数值档的源块索引，净减少747725 B，提交07f0f9c39178f7c26331d95647662af533ac9800。


### 第283批：0.6 mm固定指距自由端的原4131场读回

#259（run47632287468/job146027390582）的求解步骤在13:52:13 UTC以failure结束，数组归档13:52:19成功，小结果写回13:52:27失败。官方数值档15990738524，134660299 B，SHA-256 1119760174425d46fb5f2d9ebce1e002b989a4baa23b097b925db6fa60f94d36。本批单任务复用原高阶档接收器，核原17个控制、80°端点及其后保存的4131维完整梯度和前驱；只输出新增实节点、候选及原停止原因，不猜失败是物理失稳或已到首返。原已受理结果不重算。


### 第284批：0.6 mm握持角步与0.2 mm定幅场

- H060软指同步从同一85°实母场分别一步到90°和经87.5°再到90°。细90°每指5.96282413665 N，较粗步相差3.303e-8 N；幅比.340327558389，相差3.377e-9。48×512面网的中／外／内绝峰为.04089202403%／.68526044841%／.66879393911%；三面最大相对差8.494e-8。近零上／下／合矩的绝差约1.562e-7／2.224e-7／3.786e-7 N·m，均保原相对检查，不改记通过。两半步不是新的5°主圈节点。
- H020、30°、C=7.481185171624082 mm（i4）的3045场实际校正22步。G5总能.0015570972888556134 J，膜能2.063731492629381e-5 J，弯能.0015364599739293196 J。双源主量6/6，相邻空间4/6；膜能7.65109%、中面绝峰20.51288%仍超2%，外／内绝峰1.22903%／.57446%。本批只计算i4的3009中间层，原24行源库与本厚自然矩阵复用，第22步终场只作末级比较。
- #280 H080返310°在旧12个局部方向的恢复环节遇到owner不等。原3596归档的两个块目录、原四窗、旧36方向和全部数组签仍保留；本批按四个原签窗口定义恢复旧12个方向，并记录现场重建值的逐键差异，完整owner仍须逐字段相等。新增3个半径减半的极值方向继续使用已经修正的物理构造器；本批不重算已受3596场。
- R72完成真实双pull：公共库14:08:02.647958 UTC，私库14:09:20.429812 UTC，两根README保持原blob。实际原件与官方归档的签名均纳本批来源表。

- 第283批纯读已实际接收#259的85°与90°平衡，使细化主路径库存568→570；原17点逐签复用。85°每指8.38531 N、上极矩.0710793 N·m；90°每指8.38328873455 N、幅比.966442656674、上极及合矩4.956863906e-10 N·m。90°膜能.00589315711945708 J、弯能.15211344564650547 J、含接触的总势.15817203324742068 J。实际95°候选尚未接受；原停止为TimeoutError，不作失稳结论。两层完整首圈仍为原两条0.8 mm软指路径，不增设16条细全圈门。
- H060固定指距自由端只从#259已保存的真实95°候选继续到i24=120°：保留原19个接受点、同x完整G5梯度、两个previous_material_H索引、本厚自然参考以及原驻点和线搜门。原0–90°不重算。H020/90原数值作业已成功，但第282批纯读在同批四个长计算后排队；本批将相同的纯读放在首项，只读取既有档案，首次实际读回为准，不增加平衡或材料积分。
- 终端于14:21 UTC再次返回环境不可用；按已读根规则第8条继续小文件Git入口和Actions计算。第284批全部32个文件均限于本工程目录，逐文件签名、原运行及四项稳定入口见本批来源表。
