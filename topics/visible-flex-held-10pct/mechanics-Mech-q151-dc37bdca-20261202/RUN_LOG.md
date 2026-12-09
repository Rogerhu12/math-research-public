# q151 力学计算记录

会话：Mech-q151-4f20805d-20261202。迭代接受、作业退出和物理收敛分别记录。

## 固定完整历史

[截至468的完整记录](https://github.com/Rogerhu12/math-research-public/blob/7b4c914ee7d4d8145f65cffe3ff5a25b79ae8e11/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/RUN_LOG.md)，5653 B，SHA-256 `fc7ef9870ad29b8e67d408119154ff6615f6735f2986a446f467000533932556`。保留467–468及所有更早历史入口，模型、数值、原验收门和图不变。[报告](REPORT.md) · [缺口](notes/global_4f20805d/GAPS.md) · [复现](REPRODUCE.md)

## 469：恢复实测、规则拉取与只读引用核查

468 run48027660136/job147344422241隔离测试已完成，固定52c455ca72f6937afef49fd3c960965d826859a2的verified原件1962 B/77974b8b1173bf13858b3dc4dbd617c3a9a24db71992375992d658400156d199。33件169631 B原文逐字恢复、重复执行幂等、Git index不变；错误位置或原件均拒绝且不写入，窄发布保留定位文件。466因稀疏workflow缺失而在测试前失败的记录保留；本次只修同签名HEAD blob读取。零新增材料积分和平衡计算。

R151首次请求09:26:02 UTC遇API限流403，09:28:34退避重试获接受。实际attempt5/job147351579038公开/私库pull于09:35:36.404262／09:35:39.848842 UTC完成，根及课题README未变；下一公开pull须早于10:35:36 UTC。终端09:53仍不可用，继续用既有Actions和连接器。[原件与执行号](results/source_receipts/actual_468_isolated_restoration_and_R151_after_backoff_4f20805d.json)。

本批只派一个只读引用核查，以执行HEAD内Git原文检查172项明确候选、原151件固定原文及scripts/parameters/workflows入边；未解析动态引用一律保留。实际结果待生成，300000 B只是目标；不替换候选、不执行接收程序。小报告≤25000 B，完整生成覆盖数据仅留Actions归档。REPORT科学正文不变；旧运行说明与runtime原文均留固定提交，当前改小入口。

468 H4软自由270°job147344422116已退出，Step7与12失败、8–11成功，数组归档已留。实际原因与新增有效步待读取，不能作收敛判断或重算起点。H6 F51的147344422693、462四项、464同步返310于09:54仍运行；先核实际归档，再沿原游标接续。

## 470：保留扫描缺口，以原文恢复继续计算

469只读扫描实际run48034802327/job147368804245成功完成，原件18079 B/50bae673…固定44c57f73daca640171ab8424015b0c44286ddfdc。共读11080件、82925997 B源码及参数，151旧原文全覆盖；68解析缺口、530动态未知，eligible/selected=0、target_met=false。这个结果没有证明整个仓库没有引用，也没有产生新力学结果。

后续采用独立的历史源码归档合同：原文留固定335a81ca32ee3392a89aa031fe09e8c1ff8da110，新增位置表逐件记录长度、SHA-256和Git blob；现有工程Step6入口自动恢复新组全部原文，再继续原恢复和计算。手动重放也须先恢复。静态未知仍保留，不冒称已排除；现有151、33和43组不变。新增115份位置文件，原文565370 B、位置68724 B；含位置表、说明、恢复器及218 B入口后净减452131 B。具体签名见本批收执。

本批发布H4固定同步返105°严格binary64纯读、H4软自由270°真实468归档纯读，以及H8软同步90°原中面门所需的三个膜方向。另接462的H2软295、H8固定自由50和265°/275°四个真实归档，使用三个原纯读取器。因此共五个纯读和一个物理作业；纯读不作新平衡或材料积分，物理项只从已核654场增至657，原四源、材料、接触和2%门保持。未提前给出这些作业的收敛结论。

R152双pull在10:09:58.004224／10:10:01.772144 UTC实际完成，规则未变。10:19–10:27遇API限流，单点退避恢复，期间原作业持续；原生终端11:04复查仍不可用。R153于10:46:59 UTC仅重跑规则job，实际attempt7/job147397687707公开/私库pull在10:51:38.709817／10:51:44.023489 UTC完成，根规则未变；下一公开实际pull须早于11:51:38 UTC。

## 471：真实26步续算与两个输入恢复问题

470 strict纯读run48046382703/job147408609608已核H4固定／同步返105°原452档：26步、旧21前缀一致，i21已2218均匀块与30矩形全完并实受；i26原试点726/2218。正权8阶记录余力.04640142742，仍未驻。471只替实际later_archive，原物理worker和数值选项不变。

H4软270的468档在恢复旧artifact15700952625时子进程退出1，未形成新场；继续保467四步和i4已209块，不将失败档替作有效恢复。H8新657在原父场geometry/physics guard处停，尚无新空间场；471只把新窗口导入和类定义延后，保留原guard、模型与24步654母场。H2纯读在actual产生前失败，另用原读器外层捕捉短异常，物理462的新增进展仍未知。

上述来源、哈希和分别的数值含义见[实际收执](results/source_receipts/held_restart_progress_and_input_recovery_471_4f20805d.json)。API于11:21:34明确限流，11:26:10 R154请求仍403、未受理；退避期间完成全部小参数与文稿。终端11:28仍不可用，当前数值计算保持运行。R153双pull已实完，下一公开pull截止11:51:38 UTC；R154以真实pull回执为准。

11:31:45 UTC R154仅规则job请求已受理，实际双pull待回执；11:26的403未受理记录保留。普通过程CP469/470转固定全文定位，原文不丢，具体来源随CP471保留。

## 472：三项原场继续与输入保存

470实读462：free50已受24步、i24整步906/2218；275°五候选2112/4436；265°新组无actual_tiles游标，不能记零块。三场均未驻。本批以原物理worker继续，第四个短作业按到期顺序保存四个原H8 ZIP为artifact内uint8 NPZ；尚未执行，不先报已保全。[来源和完整签名](results/source_receipts/three_actual_held_continuations_and_native_input_preservation_472_4f20805d.json)。

R154 actual attempt8/job147423193397公开/私库pull在11:37:22.674922／11:38:51.210605 UTC完成，根与课题README未变，原件1548 B/277aace93c829784f2ebd477d946d38fd2ca76eb492c116256dc9b8d282dfb80。下一公开pull截止12:37:22。471 H2catch确认缺早期saved_g5成员；H4软270原cycle仍在固定Git，两项按原来源修复，已接受值不重算。

## 473：原始输入恢复与同步310°真实归档读回

H4软270的新入口只替父链中已经不可下载的原cycle读取：固定0e0bf9f…/Gitblob c6105ff1…/581730 B，再核原run314394…的成员SHA256。原184a物理核心、0e442参数和四步/i4已209块保持，正常导入后才换局部archive函数，其他归档照旧。H2只借读旧六步的一个梯度成员，当前ZIP成员名与所有当前场检查不变；旧keep策略确实会清理早期saved_g5。两项均不重算已接受值。

464同步310°已实际完成：Step7失败、数组与哈希步骤成功、发布失败；真实归档16164591814/2717218 B/240587e4…保全。该状态不揭示新场或停止原因，473仅绑定原1584模板的archive并纯读。[来源、脚本和参数](results/source_receipts/original_input_restoration_and_return310_archive_readback_473_4f20805d.json)。

已完成旧H4循环转固定Git定位，581730 B原文仍在历史；现Step6自动还原，Git index不变，既有Step12仅暂存当前run输出，旧循环不在pathspec。含新表、helper、134 B hook后净减575708 B；无新数值计算或额外验收门。此为恢复程序准备，尚未把其执行记作成功。

## 474：修正派发名称后继续原三项

473实际run48056403242/plan147442919971于12:07:28 UTC在读请求时失败：H2纯读case名81字符，超过既有80字符上限（ValueError: Invalid case directory name）。物理矩阵全跳过，未执行Step6或数值计算。仅将该name缩为`read-H020-free295-462-epoch-with-the-signed-six-step-ancestor-gradient`；三个script和args全部保持，H4及310作业不改，按474重新派发。已读取原小plan日志，原文SHA256 9faa38b0184dad7dbb6b8b62f5c57666486836c549d5d62586ae97afe1f71bd1；没有把该规划失败计为物理失败。

## 475：原输入已保全，保存后续来源适配代码

472纯保全run48054588628/job147436838441已实际4/4完成，12:02:36–12:02:38 UTC写入真实新归档16164742411，4628768 B/SHA256 f16adf213ad9f727f55c91bdd4385a0aaefb211fc5f97a039e444d5e823fc5bf。固定d8d4b63a…的小报告3973 B/48b063eb…与run3440 B/092cace8…逐件登记NPZ长度、SHA和archive_bytes.npy原始payload，均等于原ZIP，逐字读回全真。0积分、0平衡、0原ZIP成员读取；NPZ未入Git。旧下载入口尚不会自动改走新保存位置。

H4后继增加独立7361ad77…入口和两种真实来源的纯读，保留已发布c0f592…与原184a核心。仅构造器的生产来源两处改为真实outer/inner验证，原能量、接受、矩阵、历史、游标和导入时机保持；空template不能启动母场。当前474首续仍用首版代码，无新物理派发。本批不改extension_jobs；现workflow push仅监听该master路径，因此不重复启动原三项。

474实际run48056740499已通过plan，H4/H2/310各为147444161026／147444160985／147444161081，12:16在Step6。R155仅规则job于12:15:19受理，actual147447622926现Step6；双pull待实际回执，原public截止12:37:22保持。

## 476：两个真实七步场、原同步试点续算和规则快速拉取

474完整读到H2和H8同步310各7个接受步，旧6步前缀均保留。两场余力.000846008611／.000488335302仍未驻；H2当前成对试点1282/2218，310当前整步2041/2218。476先派310原worker仅改continued_archive继续余177块。H2物理恢复的显式祖档来源尚在准备，不从旧六步重算。265实际ValueError为Different material-candidate checkpoint identity，保留原有效场/五候选，尚不猜两identity为何不同。[实际数据和出处](results/source_receipts/two_actual_seven_step_held_fields_and_retained_work_476_4f20805d.json)。

四H8原ZIP材料器15433/348b5909…及真实绑定1545/038ccbcc…已保存；只允许四个准确旧身份，核真实新包及容器后逐字恢复旧ZIP，未自动接入所有父链，未运行数值。R155旧规则作业在12:22仍数值恢复Step6。实读5128/b815923d…规则脚本确认仅stdlib与Git，故两个Step6脚本只在CASE=rules-refresh时直接返回，分别增加140/154 B，非规则代码原样。476另发真正双库pull，旧R155继续；不把跳过数值归档称为恢复成功，原public实际pull截止12:37:22。

## 477：记录原265恢复身份与实际双pull

原472的265°恢复确在原unpack身份相等检查失败；其progress与470原件同字节，不能记新场。已读原25941 B物理入口、10201 B共享候选源及5173 B失败回执。现派单项诊断：保原472作业/470恢复、数值启动环境和原identity/payload检查，在原异常frame登记实存与运行时字段；若原unpack通过，payload核对后即停。没有删候选或豁免检查，也不把诊断设成新的收敛门。完整三签见[本批出处](results/source_receipts/original_265_restore_diagnostic_and_completed_rule_pulls_477_4f20805d.json)。

R155实际双pull为12:22:33.331606/12:22:39.254003 UTC；476快速规则作业为12:31:41.596160/12:31:46.452677 UTC，公开/私有根README和公开课题README均未变，固定回执85bc0ec2…。下一公开实际pull期限13:31:41，约13:10仅重跑新fast job147456785585。476同步310已Step7，H2七步物理入口另在准备，本批不重复派发这些计算。

## 478：H2从真实七步和1282块继续

入口12989 B/3de1de9d…先纯读重现474完整七步回执，再用同一实际462档和明确祖档恢复。37件既存状态、接受步、当前梯度、方向、候选、工作与decision共796117 B逐件沿用；i7两点已1282/2218，继续余936。只补借旧六步梯度，原b4b839…物理核心、diagonal方向、成对Armijo、两簧、余力和2%门不改。当前r=.000846008611仍未驻。[三签、字段与来源](results/source_receipts/H020_seven_step_physical_continuation_with_explicit_ancestry_478_4f20805d.json)。

未来pure实际区分outer作业与inner epoch；父档和新档是否含旧梯度分别按真实成员集判定，正确原件在当前档可直接读、缺席才借一次，坏原件仍拒绝，不强行要求永久缺席。未来模板actual archive空，不预填执行结果。477诊断实际run48063059384/job147465908447已过plan，等待真实身份回执。

## 479 — 原件恢复与实际停止原因

Mech-q151-4f20805d-20261202：477265实际仅g签名不同，原bank未丢；478H2在旧native15699112427下载退出，未得新场。两者实际来源及下一步界限见[479回执](results/source_receipts/exact_native_input_preload_and_actual_restore_findings_479_4f20805d.json)。H8两路径预置与单cycle历史恢复已写代码；数值worker/门槛不改。规则单job重跑因所属run仍运行被GitHub403拒绝，改发独立rules-refresh；继续原七项与265/275。

## 480 — 续用原265候选与H2七步

Mech-q151-4f20805d-20261202：265以原unpack核旧bank全payload，在独立epoch用当前真实g判断同五方向，原逐父下降/Armijo不改；原nativeZIP用已保全字节在准确路径预置。H2派生478入口仅加入固定Git原cycle加载，37原件/七步/1282块继续，原求解run除访问context逐字一致。[代码与参数](results/source_receipts/original_265_proposals_and_H020_native_cycle_continuations_480_4f20805d.json)。479真实双pull13:15:12.738933/13:15:16.671360 UTC，规则未变；继续七局部门，不以派发作收敛。

## 481：保存实际成对功选择与同步105续档读取代码

H2后继仅对新建组在原已积分有效候选中选最小实测成对总功，原姿态、约束、Armijo、gtol和2%门保持；旧组/当前1282块仍走原首个合格点规则。新增源、无实际archive的模板及限制见[481来源](results/source_receipts/future_measured_pair_selection_and_actual_return105_readback_sources_481_4f20805d.json)。当前480两个物理job继续运行，master不变。

H4同步105新纯读从实际待收471整ZIP内取同档binary64向量证据，原严格兼容算术和科学检查保持，基线沿用实际26步/726块。旧452 probe不冒充471；无新诊断或物理派发。超大小证据仅留artifact并给双哈希小摘要，不拆API大文本。规则run48067951205第二次实际双pull为13:55:02.781349/13:55:10.966048 UTC，三README签名不变。

## 482：接收H6 F51真实几何与未完材料工作

468实际run48027660136/job147344422693已结束，13:56:48生成ZIP16175186061，69864713 B/SHA256 44521afc…。真实stop为TimeoutError；24新增几何列和自然边界已保存，g5t8192新增方向材料工作NPZ2623 B/f737f0a9…，游标在数组中，当前不猜已完成块数。没有新F51平衡场/应变通过声明。现仅绑定原49323 B/130abd9c…纯读，核真实保存工作并输出可续记录；不重算旧4197场。[实际来源](results/source_receipts/H060_F51_actual_geometry_and_retained_material_work_482_4f20805d.json)。

## 483：H4同步105新方向半径与真实原cycle访问

仅交付未来代码/空模板，无master改动和新物理派发。新方向保存未移位矩阵的方向功，原方向/试点/材料积分和Armijo保持，接受后以实测势降与模型预测之比调半径；旧pending方向走原半径规则。记录实际norm/mode，2e-5和2%均不改，不保证残差更小。真实outer和原43df inner来源分开核，原科学读回保持。[完整来源及限制](results/source_receipts/H040_future_measured_quality_radius_and_original_cycle_access_483_4f20805d.json)。

原H4 native15726823904的run4455 B/cee7c767…及cycle570312 B/cdcb4534…固定faae9a4…可按三签读取，只有该注册和cycle成员被接管；原独立84数组anchor照常核。明确不称旧ZIP恢复/验证。根仅查大cycle元数据、未API读正文；未来delivery记真实访问计数。482 H6纯读真实run48076749001/job147513768924已Step6，游标仍待读取。

## 484：H6从实测1152块与24新增列继续

482纯读真实run48076749001/job147513768924成功；固定39ea6b14…12917 B/b147983e…完整核52保存成员，24几何/24自然边界列及g5t8192新增材料工作1152/4436。current=null、accepted_nodes=0，未有新平衡/应变值。今以原1b738e8e…worker只填真实continued，继续余3284块和原后续求解；其余参数完全相同，不重算已受旧源和已存新列。[本次真实来源](results/source_receipts/H060_F51_continue_actual_1152_source_tiles_and_24_columns_484_4f20805d.json)。2.0489539%原缺口仍开。

## 485：为实际续算回执保留容量

当前H8 soft/free原cycle573920 B在固定d9d68…与原run所在c23ee3…同为Gitblobfa5d903f…，原run3746 B/dbde884b…登记cycle SHA64a99acc…。改为1128 B小位置记录；新增签参数和沿479仅替常量的worktree恢复，原index不变，已有科学消费者照常核。四文件净回收566879 B，不API读取/传输大正文，不重算周期，不改历史或派新job。[位置与三签](results/source_receipts/original_H080_soft_free_cycle_history_location_485_4f20805d.json)。484 H6已实际run48079465091/job147523320063，仍待新场。

## 486：同步返310真实native单成员与后继来源

实际历史parent八层根为native15761737653，和原四件H8备份不同。固定Git的原run4455 B/1e8b97fe…、cycle572929 B/3bfe259c…及原参数/实际root已核。新增标准库入口只在原run作用域访问这一注册的cycle.json；其他frame/数组anchor与archive仍用原路径，退出恢复回调，明确old_zip_recovered=false。

后继outer7339 B/00f55599…直接调用原14979 B/11c966f9…的run，内参数仅允许真实continued_archive更新，CLI也保持原忽略返回值行为；pure9914 B/bee77307…分开核真实outer与原inner。六文件及空模板已交付，不改476正在运行的job，不运行空模板，不新增收敛声明。[完整来源](results/source_receipts/H080_return310_actual_native_cycle_and_future_source_wrapper_486_4f20805d.json)。H6原续算于14:39已Step7；规则第三次请求14:38获接受，新job147538797942尚待实际pull回执。

## 487：接收471的两份真实材料归档

H8软/同步657原job147424426620已结束，Step7在原guard报TimeoutError；数组、签名与小回执成功保存。ZIP16187875568为4339371 B/f51c5b10…；原报告14674 B/f6f6b839…记11受理步，当前投影余力48.59757仍未驻，独立源/面为空。这仅是待原pure核数组与游标的实录，不关闭原中面门。

H4同步返105原job147424426625已完成数组保存，ZIP16187236809为3752034 B/4a0bcd3d…；Step12失败，原run.json尚未上主线，不能伪造其清单或以退出状态推断新场。现将两个真实档绑定已存原纯读：H4用同档binary64证据和原26步前驱，H8用原657接收器。均零新增材料积分/平衡计算，下一物理续算待实收保存工作。[本次来源](results/source_receipts/two_actual_471_material_archives_and_original_readbacks_487_4f20805d.json)。

15:19读取API触发primary限流，15:26退避探测仍403，15:36恢复；两个公开网页备用读取未取得正文，未引用其为结果。规则第五次实际双pull于15:56:31.419319/15:56:36.921448 UTC完成，三README不变。原生终端16:02:38仍不可用，继续Actions与小文本。

## 488：为真实回读与随后续算留容量

原H8软/同步L2 cycle为576117 B/62d531a9…；固定487与原run的c23ee3…均为同Gitblob6443c2ef…。原run3746 B/4d68fb98…直接登记该长度/SHA。当前改为小位置索引，新增常量替换后的同一原件恢复器与Step6入口，Git index不变、原消费者照常校验；四文件净回收569442 B，没有读取/传输大正文或重算周期。[位置与原始三签](results/source_receipts/original_H080_soft_sync_cycle_history_location_488_4f20805d.json)。

487两原pure已实际run48106131059：657/job147618377875、H4同步105/job147618377959，source ce57801a…；结果待读取，本批不改master、不新增job。终端16:30:55再次不可用，继续已有执行。

## 489：实际30步与11步，原工作继续

487原pure已完整读回两场。H4sync105从26到30受理步，旧前缀保留；当前rect8余力0.001518850089062412，仍高于2e-5。i30整步试点已28/2218块，下一质量半径续算须先保留该原方向/试点。实际x、梯度、原decision、材料累加器与同档binary64核对均登记在[本批来源](results/source_receipts/actual_30_and_11_step_fields_with_three_original_readbacks_489_4f20805d.json)，不把能量微小下降当成驻点。

H8软/同步657的11步与200件原工作已核，i11整步1501/2218，余717。原1348 B/5313f3b1…恢复对象保原NPZ、历史、方向和游标；本批只给原8fe09066…入口增加该实际resume，c08862f3…物理参数不改。当前r48.597569247757285仍未驻；不以残差非单调猜原因，旧654已受源/面结果保留，新的中面相邻比较未完成。

472原free50与275、474原H4soft270均已实际收档，本批派原纯读，分别接回24步/906块、2112共享块、4步/209块之后的真实结果。只登记已观察到的archive/run/job/source；新场未预填。472两个Step12成功，main旧run清单随后被原发布器归档，不能把当前路径404说成物理输出未发布。

R6规则job147625143357于16:37:14.448562/16:37:18.418074 UTC真实双pull，三README未变。下一17:17重跑独立规则job，公开期限17:37:14.448。原七门与265/275继续，不新增整圈、疲劳或辅助门。

## 490：从H4实际30步继续，并保留原同步部分周期

H4sync105首quality epoch以487实读63454 B/440ae7d0…同时作为received/root_received；当前30步、rect8 r0.001518850089062412、i30原整步试点28/2218，原alpha/delta/材料工作均保留。原legacy26步参数931 B/6a5e022c…仍可读且不改。2350 B/bba8ad1c…请求只登记实际471归档与来源，595 B/1ac24db7…作业沿270分钟、tile-rings4、cache0；新方向才用已存483实测模型质量半径，旧pending仍原策略。原Armijo、secants、接触、来源、2e-5和2%门不变。后继pure2202 B/3394aa5a…仍留实际新run/job/source/archive为空。

489已实际run48111764454/source565ae606…；三个原pure与657续算均已生成，job依次free50=147638575949、275=147638575817、H4soft270=147638575861、657=147638575763，16:55 plan成功/worker启动。尚不预填新读回或收敛结果。16:55 H6 F51仍原Step7，起点14:24:11未变；16:59:22终端重试仍不可用，继续原Actions并保留签名工作。

本批目录容量另回收325185 B：原H080 fixed/sync L2周期文本331846 B/4ecd56c7…移至固定489的Git位置索引，原c23ee3…小run3459 B/018f7c6c…明确solver_step=failure，保留其部分周期身份，不能称完成整圈。第一Step6仅增同体固定Git恢复调用，三签/index核对和规则早返保持。原结果与原消费者不变；本批来源记录具体原件、恢复代码和真实执行来源。

## 491：三个实际场接回并从原试点继续

489三原pure均Step7/12成功。free50固定8c0ccae…实件26187 B/5701febe…，24→30受理步，根另逐项核24步旧历史完整前缀相等；r4.11246248688795e-5仍未驻。当前i30整步已308/2218，原2060/2168旧未完工作属于历史退役搜索，不能误作当前游标。继续原4158入口，仅continued_archive与epoch_continuation换为真实472归档及其实际producer参数/作业，原diagonal策略与所有门保持。

H4soft270实际37127 B/554db96d…与restore14945 B/0a400d36…：当前4步/r.01721657527494047未变。旧i4整步209→2218已完成但未进入接受场，试点r75.02764539不是物理跳变；原下一alpha.0016722188698836613已900/2218，余1318。派既存475真实外层，仅inner的continued_archive/receipt/restore三项接当前实件，旧方向/累加器保持。

275实际16494 B/a0f53242…已有新current0c2be765…/b3e770fb…，r.8504652139241174未驻，五候选组3840/4436余596；小restore591 B/9e4b1683…。terminal/reported_measurement/endpoint_matches仍null，不冒称最终响应；原读器已独立核current与共享工作。续用原2d160入口、b5e86计划，仅改job实际resume及名称。上述独立源/面验收尚未新闭门。[实际来源和继续参数](results/source_receipts/three_actual_held_fields_and_their_retained_material_trials_491_4f20805d.json)。

657原续算已run48111764454/job147638575763、Step7真实起点17:06:35；490 H4quality已run48113301417/job147643981677，17:03在Step6。其余480/476/484原计算保持；不以排程参考时间当完成。原七门加265/275范围不变。

## 492：同步返310原材料工作收档

476/310实际run48060405863/job147456785642的Step7在17:08:46失败结束，8–12成功，17:09:00已发布小件。原stop4675 B/ec7ae35b…实为TimeoutError：原scalar.evaluate已调用原M24 guard，不能据此猜新驻点/步数。真实ZIP16190804519/3131727/SHA0c270115…已登记，本批原9809 B/c7e9204c…pure仅绑定该实际档与联动job SHA，原476物理、七步前驱及三列方向检查不变；新场待实读，不把旧7步/2041块冒称当前。[原停止与出处](results/source_receipts/original_return310_readback_from_the_completed_476_material_archive_492_4f20805d.json)。

R7规则job147654305343于17:17:01.252626/17:17:08.725194 UTC实际双pull，公开/私有根README及课题README未变；固定52bf28d1…rules1548 B/924f3725…。私库main前后提交不同但根规则同字节，未读取或写入其研究正文。下一17:57仅重跑该独立规则job，公开期限18:17:01.252。491三续算已run48115693695，H4soft/free50/275作业147652551456/147652551410/147652551518；17:16均在Step6。490 H4quality实际Step7起点17:11:35，root下一窗口17:45。

17:20:04原单小源读遇primary403后停止重复API，17:32:13统一一次探测成功；既有Actions未中断。本地终端同刻仍不可用，下一约18:02重试。限流期间按已缓存源完成五处§11.2进度替换，REPORT99936 B/86fe7a8d…：H4返105与free50各30步、275当前3840块、657未驻11步、H4soft270拒后900块。旧654合格结果、Q1–5、604采样界、14前缀限定与原60820B前/4754B尾和25图保持；新进度直接引489/491实际出处，未将未驻场称闭门。

## 493：657提前停止后的原工作接收

489/657实际Step7为17:06:35→17:16:16失败，未达到原270分钟；Step10/11成功，Step12失败。真实ZIP16191174884/4343468/SHA9d41f81e…已保存。停止具体原因及新场仍未知，不能把这次失败写成原时限超时、跳变或新的受理步。此批原pure1662 B/44fec5df…参数与479 B/c75c8e68…job只接真实execution/archive；原e3229e5e/0469接收链、8fe09066物理/c088计划和487 restore5313f3b1…保持。先读实际STOP/NPZ/历史/材料游标，再决定继续方式；不启动新的物理或质量策略。

492/310原pure已run48119873144/job147667326041、Step7于17:46:22→17:46:24成功，17:46查询时Step12仍发布中。491三物理真实Step7起点分别free50 17:24:38、H4soft270 17:25:00、275 17:28:01，均仍执行；490质量epoch同样仍Step7。原七门加265/275未改。[实际档与接收参数](results/source_receipts/original_657_readback_after_the_actual_489_early_stop_493_4f20805d.json)。

## 494：返310实际8步与原缩步材料续算

492原pure实际24448 B/75513a02…固定dca51005…，archive_read_complete/restored均真，报告响应与接受场一致。7→8步，根逐项核原七步完整前缀相等；当前x50240f0d…，G5/4096残差5.166916127152329e-4未驻。膜/弯/总势为.009940288734353741/.09246683210020352/.10269960188116573 J，每指13.27080286514597/13.26567418829105 N，端上/下矩−.19892082512989293/−.20544567787987625 N·m。原i7整步2041块续完并受理；新i8整步完整计算但被拒，当前alpha.024035155112202316原试点672/2218，余1546。拒绝试点不作物理跳变。

本批仅派既存486原native外层00f55599…，inner计划只把continued_archive改为实际476档16190804519/3131727/0c270115…，原三列方向与所有数值选项保持。原15761737653 cycle通过固定Git准确原字节供给，不误用另一个fixed/sync档、不伪称恢复旧ZIP。后继纯读参数保真实前驱与physical source，新execution/archive仍空。REPORT只替原310进度行，99989 B，保护段与25图核对通过。新源/中外内面尚未出，七门与265/275不变。[实际来源](results/source_receipts/return310_eight_steps_and_672_trial_tiles_494_4f20805d.json)。

## 495：后续新方向代码与原H6部分周期位置

本批master为空，不启动物理或诊断作业，也不打断已运行491/490/494/480/484。free50六件源码/模板已整读验签：新f0bf2436…外层只在原旧方向不存在时，用原07b6历史读取器取得最近四个已受理步的真实order8总梯度差；不把原secant_y壳梯度差冒充总梯度。沿原正对角种子作正曲率inverse-BFGS提议，无可用对或非下降时整段退回原diagonal_method；原13试点、pose、Armijo、驻点与2%门保持，新模式保原短步半径保护。旧4158搜索及441退役材料档保留，当前i30/308块不退役。配套pure分别读两个真实搜索命名空间，孤立模型只标未被方向引用。428针对接口静审通过，未运行/编译/实测提速；下一绑定必须等491实际结果。

657五件79cf4ace…/1cab8c34…及配套计划已整读验签、447窄审无具体阻断。只未来新方向记录未移位二次模型功与真实范数，接受后沿483质量反馈更新下一半径；原i11方向/材料继续，原8fe/c088保持。实际493 pure/48122609983/147677108547已Step7 success，10/11success、12failure；正式纯档16196717077/53299/704b0ec2…已保存，仍未取得其实际场/STOP，不能猜489早停原因。下一仅搬运已完成的小pure结果，不重跑积分或原pure。

native表14647 B/ba1e2ba6…新增两row，仅各自复制原free50/657注册再换新worker；原四row及原ZIP/grid/path_sources不变。helper8360 B/4d2fca67…仅更新表SHA，两原hook import不改。

原H6 fixed/free L2 cycle483111 B/5eecc8a5…留在固定494，原小run3460 B/f4f8fdaa…明确solver_step=failure。四件位置/恢复链净回收476450 B；恢复器仅签名常量/事件替换，第一Step6只添两行，worktree原文三签与index原检查保留。没有把旧部分周期标成完成或收敛。[源码、原件和核对](results/source_receipts/future_measured_direction_policies_and_original_cycle_location_495_4f20805d.json)。

R8实际公开/私有pull分别17:56:59.396666/17:57:07.297217 UTC，三README未变；固定5d07483f…rules1548 B/f2639d4b…。下一18:36独立job147682661459，公开期限18:56:59.396。18:02:11终端仍不可用，18:32重试，Actions照常。

## 496：480两原实档与493已完成小结果

480实际H2/265 Step7分别18:03:07/18:03:10结束；H2 10/11成功、12失败，265 10–12成功。正式H2 ZIP16196462479/2171570/cf13cc1d…、265 ZIP16196884136/562741/b4d8f74f…已登记。此批沿原9879/886919…与17083/9acb0ede…pure分别核实际场/原epoch/材料工作；H2 original_manifest仍null，不制造run.json。H2具体STOP与新步数尚未读，不按failure猜超时。

265 fixed b5dc8696…原run8794/befc05b0…及STOP6195/5f7bcb36…已全文核。真实栈是原search→shells→StreamedShell.evaluate→time guard。原progress11325/29e3f1e7…报current e25802f7…/9a40e0ce…、r1.7523111633041848未驻；这里只记录原指针，仍须本次pure独立核NPZ、donor与当前epoch、决定和共享游标，不能以该指针完成门或改写峰值。

493原657 pure已7/10/11成功而12失败，正式53299 B纯档704b0ec2…保存。新6945 B/634ee8b3…小搬运只核真实493 job/脚本/计划/全ZIP，原actual与restore逐字复制；各原小页在纯档核签并入索引。若嵌入STOP不能还原同字节同SHA，只保原actual内STOP及其原签，不另造原件。没有重跑pure、积分或平衡；489早停原因和新场待读。[三项接收出处](results/source_receipts/two_original_480_readers_and_saved_493_small_outputs_496_4f20805d.json)。

495已推be51747c…，实际B199611042，首GraphQL服务错误后freshhead非强制重试成功。新方向代码仍未绑定物理，当前491/490/494/484原计算不中断；REPORT保持99989 B，原七门+265/275和全部已受结果保持。

## 497：265真实材料续算与657恢复止点

496/265原pure已整读：22579 B/1be065a7…、restore1207 B/38cafb97…，两页7508/1241cb8a…与5228/34122c58…逐签相等。旧五候选共享4436/4436完成，实际决定0及3受理，势179.981306950585→179.78606073210256→179.64159489382337 Nmm；不能把无决定的其余候选统称拒绝。当前e25802f7…/9a40e0ce…，r1.7523111633041848仍未驻，每指9.4238357132/9.42383579025 N，膜/弯.00406124501122/.08439249326397 J。新五候选组已3648/4436，余788、尚无决定；terminal/endpoint_matches仍null，原pure已独立核current数组与源，未完成峰值或源/面门。

本批原700c8a46…入口的2992 B/d7cfe67e…参数仅continued从null换为上述实际恢复，job556 B/0a28bf2b…保原CLI；原epoch、候选、材料游标、模型/验收不变。后继pure1019 B/e7a2aa89…留真实未来执行/归档为空。[实际场与续算来源](results/source_receipts/actual265_3648_tile_continuation_and_preserved657_stop_497_4f20805d.json)。

496搬运所得657原actual29650 B/9dc30f13…与restore1334 B/61f4519b…已完整核。其6173 B/e48a3bd0…STOP的具体消息是Different frozen principal middle-strain direction，原linear_membrane第215行复合检查；未保存失败子项，不猜向量翻号或机器原因。原200/200工作逐字同，advanced_cursors=0，11步/i11整步1501块都仍保全。geometry1051 B/c8f1c4e5…已有签名峰、site、主向、线性系数与原张量，后续仅在其真实来源保持时恢复既有三列，并留全部物理核对；本批未派657新物理或诊断。

H2原pure小proof8761 B/18bf334b…确认真实480 ZIP已核，随后继承检查缺一旧历史state b5fb191c…npz而停，尚未进入新场解析。原native单cycle确实交付，未伪称恢复旧ZIP。该最小历史来源适配由child继续，不能据此撤销旧7步或猜新数值。其它原物理18:13均Step7；494/310真实起点18:00:07。REPORT仍99989 B，全部原门和已受结果保持。

## 498：签名657几何恢复与H2限定历史读取

657新入口10890 B/290470a4…绑定496实际geometry1051 B/c8f1c4e5…与原200/200工作。原657三列的site/linear coefficients直接取已签对象；先逐项核原654父场、face、现场张量/主方向、原frame及自然/材料数组，再核原单位导数与material jets。四个重建metric系数按原native几何容差比较，构造仍用注册值；原复合错误没有记录失败子项，不预称原因是尾差或翻号。原11步/i11 alpha1的1501/2218材料工作保持。仅后续新方向复用495已审质量半径；新pure4501 B/2960043a…逐项读实际几何比较记录，未来archive/execution仍空。447独立静审无具体接口阻断，未编译或运行，不能写恢复成功。

H2新pure16054 B/5b641b09…保原480真实ZIP与producer，计划7603 B/7ddbcf45…明确原20项历史与copied-progress别名。只在原verify_inherited的同context/book/ZIP调用域内，为实际缺席项从已签六步祖档供给同字节原件；不改本档names，不借当前场/工作，也不放宽原数组、owner、前缀与科学核对。428按原读取顺序和别名返回核对无阻断。该作业仅接收数值，不重算；496仍只证缺旧state，尚无新的已读当前场。

native表16325 B/b0ed023b…第七row克隆原657并换新worker，旧六row完全相同；helper8360 B/754cdcc0…只联动REQUEST SHA。两原hook不变。此批只派657续算与H2 pure。[源码、实际前驱与核对](results/source_receipts/signed657_geometry_and_exact_H020_history_recovery_498_4f20805d.json)。497已推b586cc8a…，265实际run48132092610；原正在执行工况不重派。

R9实际公开/私库pull18:36:46.906095/18:36:54.899084 UTC，三README均原blob、规则diff空；fixed4d7a8339…rules1548 B/8d788806…。下轮19:16独立job147710872945，公期限19:36:46.906。18:35:48终端仍不可用，19:05:48再试；Actions继续。

## 499：原H6同步部分周期位置与265报告读数

498已实际推4f6e723e…，17件、B199886763 B，仅余113237 B，原H2pure与H6结果即将接收。只对既知H6 fixed/sync L2旧cycle作495同体位置恢复：327946 B/SHA64d4b2d1…/blobfac21256…正文保留固定498，当前939 B小位置文件。原c23ee3…小run3459 B/0c525261…完整核，solver_step=failure，保持部分周期身份。helper仅八常量/事件名替换，第一Step6原hook仅添167 B两行；反向恢复逐字等于原495版本，原三签及index检查保持。净回收321285 B；未取大正文、未扫其它候选、未派额外作业。[原件与恢复](results/source_receipts/one_original_H060_sync_cycle_location_and_actual265_report_499_4f20805d.json)。

REPORT仅将265进度改为497已核实的r1.75231116、每指约9.42384 N、3648/4436，并将q151-10指其真实receipt。0.2 mm首圈返零形差注明受约束几何历史、非塑性残余；既有线弹性模型和数据不变。正文99960 B/d361b26f…，60820 B前段、4754 B尾段及25图逐字/引用保护通过。

本批master为空。497实际run48132092610/job147710868435，18:43:18观察到Step6自18:36:36进行、Step7待启；不造起点。498实际run48133094082；H2child统一接其状态并分发657给428。各原科学门仍保留。

## 500：H2真实8步与原H6 F51后继读回

498 H2 pure实际run48133094082/job147714369196，Step7 18:52:58→18:53:01、Step12 18:53:02→18:53:28均成功。固定2b4cdbf2…actual91970 B/3155f803…与proof19357 B/10af9a53…根完整接收，原37322 B/c0e45a67…七步前缀逐项完全同，新增1步。当前x5585eea3…/dc5d9498d…，G5/4096余力.0011450479791428178，未驻；膜/弯/总势.00009288122687216914/.0036525990027893116/.0038375380837760028 J，每指.301113444673/.301113444676 N，上/合矩−.007866483698403 N·m。原i7整步和半步被拒，后继alpha.08908418128362565受理；i8原[1,.5]组1386/2218、余832，无决定。旧历史state和gradient各借1次，当前names不改；独立源/face尚未出。真实480停于paired_tile的原TimeoutError，非物理跳变。

H6原484/run48079465091/job147523320063于18:54:36结束Step7，10/11/12成功，job18:55:33结束。实际ZIP16201906611/69864907/SHA6a0a4e3a…；原manifest23351 B/1ebcc827…及STOP4162 B/d0576b01…固定0befaac7…已核，停止发生于inherited_source→register_material_work→原time guard。本批1805 B/52867230…计划与471 B/4c48a3d0…job只派原49323 B/130abd9c…接收器，previous_readback明确482实际12917 B/b147983e…。先独立核新增材料游标与原52件/24列，不以数组ZIP尺寸猜当前场、接受步或中面门。

REPORT仅更新H2实际8步及本receipt，所有原门保留。下一H2物理由child显式承接新reader的21项历史合同与原481策略，不能伪装旧读器；本批无新物理重派。[实际来源与H6接收参数](results/source_receipts/H020_eight_steps_and_original_H060_F51_readback_500_4f20805d.json)。

## 501：H2八步工作与H6原3200块继续

H2六件固定763e7b6…共50023 B，物理27758 B/c506a022…、计划5037 B/545b4862…、job616 B/eed9694f…，接498真实91970 B/3155f803…八步场。50件1069654 B原工作与i8 [1,.5]的1386/2218保持；原481 selector f73c3912…和数值路径不改，仅新组在原eligible候选中按真实paired work择低。新的输入层复用已实跑498历史helper：重建context/重开实际ZIP时只在原verify_inherited调用域借21项中实际缺席的历史。428核该接点及小proof来源接口，无具体阻断；未编译/运行新入口。后继pure11094 B/a9b5da56…将完整历史证据保为一份小逻辑proof，以basename/bytes/SHA和实际archive/entry/request绑定；完整STOP只留producer_stop，原数组/owner/当前场/原选择与科学门保持。未来模板1184 B/102c9f57…实际execution/archive仍空。

500 H6 pure/run48136695580/job147727145546于19:11:47→19:11:50成功，12于19:12:03成功。固定1630c832…actual13001 B/56f207d7…、restore728 B/40fbcd1c…、记录页25610 B/814c7665…与工作页7110 B/a23d2952…已根全文核。24几何列/24自然列及原geometry对象与482完全同，52件保全；原g5t8192工作1152→3200/4436，新增2048、余1236。current/initial_projected_source/共同中面比较仍null、接受更新0；全A/W/H0仍只是签名，未保存完整数组。新4229 B/1f3cd70a…计划仅continued改为这个实际484档，原1b738e8e…worker与270分钟CLI保持；546 B/67996698…job直接续算，新pure模板1410 B/ec4c248a…待真档。

仅指定原H6 soft/free L2 cycle作同体位置恢复：原575461 B/720328cb…/blobd388083…留固定500，原小run3746 B/d7d42622…实际solver_step=success，未套用其它cycle的failure或据此推断点数/收敛。946 B位置文件、930 B表、4635 B恢复器、4582 B hook净回收568786 B；helper仅常量/事件、hook仅164 B两行，原六调用与三签/index核对保持。未读大正文、未扫其它候选。 [两份实际工作及续算参数](results/source_receipts/H020_eight_step_continuation_and_H060_F51_3200_source_work_501_4f20805d.json)。

R10真实公/私pull19:17:22.490777/19:17:30.235785 UTC，三README未变，fixedaa5de5e3…rules1548 B/fc6fefb9…。下一19:56独立job147739209257，公期限20:17:22.490。19:07:04终端仍不可用，19:37:04再试；657于19:07:18仍Step7自18:52:04，不能据此宣布几何恢复或新数值。

## 502：265原候选恢复止点与完整旧工作读回

497真实run48132092610/job147710868435，Step7于18:47:20→18:52:53失败，10/11/12成功。原ZIP16202351270/562938 B/cd99ec29…；fixed e55db1e0…的manifest8685 B/72c6d90b…及STOP6173 B/96345c34…已根完整核。原shared.unpack报Different material-candidate checkpoint identity，未保存失败子字段，不推定仅梯度差，也不作物理跳变。

与480原manifest逐项比，15个共同输出（14个peak_field）bytes/SHA相同，含当前bank、两接受决定、原current数组与新组3648/4436累计材料工作。8个运行/恢复记录改变；旧fine_trials.jsonl诊断未列新manifest，原恢复库存只选.json/.npz，该诊断从未登记为copied工作，不能据此改写当前场或猜ZIP缺席。当前r1.7523111633041848与5候选余788块沿497已收原数，未新增平衡/源/面结果。本批仅派原9acb0ede…pure，plan1708 B/036a2f56…、job489 B/348a4440…绑定真实497来源及全ZIP，核原库存和当前/旧组，不重算材料。后继先定位实际identity字段，再保同坐标与积分owner续余块，不盲重派已知失败入口。 [原止点、清单差与读回绑定](results/source_receipts/H080_soft_free265_original_identity_stop_and_preserved_material_work_502_4f20805d.json)。

501已推f2393f92…，B199415312，run48142297821的H2/H6 jobs147747060878/147747060841于19:27:54启动。19:28:04统一观察490/491/494三run的五条物理仍在Step7，下一20:13窗口。V8 store重置后从实际501 checkpoint与固定Git恢复原小文件，未发生不明外部写入或数值丢失。REPORT和全部既有数值、门槛保持。

## 503：265原3648块与真实决策梯度分别恢复

502原pure真实run48143960122/job147752877392，Step7 19:50:27→19:50:31 success，12 success。fixed d092a477… actual23162 B/66f130be…、restore1215 B/f88abf52…及两group页7508 B/1241cb8a…、5228 B/34122c58…已根完整核。两页与496原SHA完全相同，14件工作无缺失/倒退，inventory8b1d77cf…。当前x e25802f7…/d9a40e0ce…、余力1.7523111633041848未驻；五候选3648/4436、余788，无终态或新独立源/面。原bank的g785996dd…确来自首组已接受candidate3及当前x/d，根按真实决定逐项核对。

新physical14444 B/f67dec31…和pure7785 B/48398793…分开提议来源与现场决策梯度。重建时先记十字段完整saved/live；除g外必须全同，原5个x/d逐raw相同，原规则、算子、W、schedule与旧payload均不改，才沿原owner解包并续积旧3648块。现场总g另存有源NPZ，原下降条件/Armijo用真实base梯度；后代仍用其实际受理父候选g，旧决定逐字段相同才保留。497未记录失败子字段，不能先称只有g差；任何其它差仍止并记录。原2e-5/2%门不动。

447核动态w.Epoch、Book.packed单gradient接口、旧/后代决定和原库存覆盖，无具体阻断；根全文核两源、真实502绑定和原受理g来源。未编译或运行新入口。计划1309 B/7c6aff61…、job554 B/e22bfcf0…绑定真实502 current/restore，futurepure1204 B/84024d90…仍留未来执行和归档为空。 [实际来源与续算](results/source_receipts/H080_free265_preserved_3648_tiles_and_live_decision_continuation_503_4f20805d.json)。

native表19074 B/45382326…追加第八worker，删除末行逐字恢复原7行；新行除worker外同原265。helper8360 B/3d928991…只替唯一REQUEST SHA，两hook不动。只派265实际续算，501H2/H6和490/491/494/498物理保持。501的H2/H6 Step7实起19:40:25/19:41:11，19:45:18均进行；65719:52:24仍原Step7。

R11实际公/私pull20:01:00.036300/20:01:06.559643 UTC，三README未变，fixed905c40bb…rules1548 B/0aa074f0…。下轮20:40原job147769651394，公期限21:01:00.036。19:37:23终端仍不可用，20:07:23再试。REPORT数值和全部已受结果保持。

## 504：H2未来新方向复用原完整耦合模型

本批仅准备未绑定代码，master为空，不重派501/H2或任何已在算工况。498实际八步场的i7受理alpha.08908418128362565，沿原方向终端导数6.9946e-16 Nmm而全余力.00114504798未驻；同向改步长不能据此保证降低余力。已核400原search持有1931维完整近似：当前接触/两指簧加自然H0壳块，再按原1e-12筛末4个真实总梯度s/y更新一次。b4b旧策略只取该矩阵对角构方向。原2bc104bf…已有完整对称化、Cholesky正移位及半径求解，不必另写L-BFGS或再积材料。

新worker15133 B/6c595dea…仅在尚无direction.npz时调用该原完整solve；真实数值异常或非下降回退原完整ab27 diagonal。半径2、旧方向/组/受理前缀、原最小实测功选择、paired膜/弯/接触/簧功、Armijo和2e-5/2%保持。矩阵只记真实hash/shape/源，向量NPZ在Actions档；不能称为当前精确非线性切线或已测加速。pure12419 B/c0140ce6…保旧choice分支，显式核新producer、真实1931向量、四总secant来源和原决策；两模板5883 B/607a94a2…及793 B/b7592355…的真实501后继、archive/execution仍空。

428发现并闭合未提交model的恢复冲突：现在每个NPZ以真实内容SHA命名，旧orphan和旧committed都不覆盖，原members逐字核不松；后来同i的另一真实方向可与旧orphan并存，但已提交model不能降格。legacy.module核文件后import_module同stem，两次context得到同缓存对象，因此临时inner.run补丁确实作用于克隆_run。根从已完整读取的89a8稿应用精确修订，五件完整bytes/SHA/blob均等真实7e380；未Python编译或运行。 [代码、实际依据及原工作约束](results/source_receipts/H020_future_full_shifted_directions_with_preserved_original_work_504_4f20805d.json)。

503已推6cc08ebd…、B199566015；265实际run48149666592/job147773148252，20:05:26只观察启动，后续状态未推定。20:12:54统一旧三run五物理均Step7；20:13:16起核心API限流，20:15的501查询及20:17:29、20:26:49单main探针均未获新状态，下一20:43统一单点重试。新代码已在无ref7e380保存，访问恢复后按fresh main推本批；不重复计算。R11公/私pull已20:01:00/06真实完成且规则不变，下轮20:40；20:07:29终端仍不可用，下次20:37:30。

本批同时整理REPORT原首圈载荷表为四厚度、四握法，复用原604 CSV14759 B/bafa24fb…；无新增物理读数。腰力取plus/minus各自峰的较大值，上极矩取绝对峰，端部两点各距轴10 mm时切力为|Tupper|/.02，16行与原CSV一致。14案仍是高阶前缀下界，两H8软指才有145点整圈；各峰角可不同，H8软同步上矩绝对峰在返110°。原局部细化量仍另列。开头压缩重复话，保留腕支撑/自由脱离、.6手力、线弹性及未闭精度、四hc和两能量；原60820 B前段、4754 B尾段与25PNG不变。REPORT99983 B/2583ef2f…，所有未闭数值仍未闭。

20:37:30再次plain pwd，原执行环境仍unavailable；未接触令牌。下一终端重试21:07:30。已知API限流下，20:40规则刷新计划并入20:43单点恢复窗口，实际pull仍以新rules.json为准，原公仓pull期限21:01:00.036不变。

## 505：原H6软指同步周期的定点容量恢复

504已实际推581b5805f9e9ee8a4b90df237e5facdf6999af7f，B199630828，12文件一次通过；REPORT99983 B/2583ef2f…的四厚度表只重排原604控制，H2新方向仍未绑定。20:43:00核心API恢复，501两工况20:43:18仍原Step7；503/265实起20:18:11，20:43:21与498/657均Step7，10–12均未完，无新终场量。

本批仅把H060软指/同步L2原cycle正文582618 B改为946 B固定Git位置，原件留504提交581b5805…、blob3256dfd0…、SHA8e4f39f1…。原run完整3746 B/780ee237…来自c23ee3a7…，solver/source_recovery均success；不据此补覆盖或收敛结论。930 B表签新pointer，4635 B恢复器沿501供体，只换七常量和事件名；根反向逐字复核一致。Step6加164 B两行，反删逐字回原4582/b63b3b50…；规则早return、已有七周期、原TAR、index及消费端保持。四件净释放575943 B，不通过小文本接口读取原大cycle。 [原件、四文件与最新状态](results/source_receipts/H060_soft_sync_original_cycle_location_and_preserved_running_work_505_4f20805d.json)。

R12 job147798986634 Step7 20:44:00–20:45:38 success，Step12 20:45:40–20:46:57 success。真实公/私pull20:44:03.940522/20:45:38.558856 UTC，三README同旧blob、差异空。实际记录是run48067951205下extension-12-rules-refresh/output/rules.json（1548 B/f8290522…），不可把上次extension-11当本次。下一21:25重跑该job，公期限21:44:03.940。终端20:37:30仍不可用，下次21:07:30。master继续空；原七局部门和265/275仍未闭。

## 506：读取原490实际终档，保留原105°材料工作

21:47实际查询：run48113301417/job147643981677/source7eaa1271…的Step7于21:41:48结束为failure，10–12均success，job21:42:25完成。真实ZIP16221970431，4348839 B/1cc74d96…；失败原因、接受步和余力尚待原pure，未按时间推断。原run.json在fixed b754ca80…为233924 B，超小文本限，只核Git元数据，不分片传输；原Actions读器本地处理。

本批只把已存3394aa5a…模板的source/run/job/archive填为这个真实执行，派未改6dbfd214…纯读，不重跑物理、不改原材料、binary64证据、Armijo、2e-5或2%。待实际输出再绑定后继；旧30步/.00151885009/28块只是上次已知边界。 [真实归档及原纯读绑定](results/source_receipts/H040_return105_actual_490_archive_and_pure_readback_binding_506_4f20805d.json)。

R13实际公/私pull21:39:09.726720/21:39:13.440032 UTC，三README未变；fixed eef21e73…的extension-13-rules-refresh/output/rules.json为1548 B/350f5da2…。下一22:15重跑job147836212294，公期限22:39:09.726。21:27:44新环境仍不可用；会话缓存已从固定Git恢复，未丢提交或科学数据。501于21:45:09两案仍原Step7；265/657于21:41:57仍原Step7。

## 507：三份原周期的固定Git恢复，给当前结果留容量

506已推a99e8afe…，8文件/2次尝试，B199838311；真实pure run48169623466/job147844385429/source同506，21:52:50 queued。本批master为空，不重复该纯读或原物理。三份原L2：H4软指同步cycle584622 B/3f64e826…、H4固定自由490181 B/9a483c0b…、H2固定同步323419 B/f58cf465…，固定506正文完整保留。原小run分别3746/9b7c1207…、3460/c9de8c0b…、3459/97059717…，solver分别success/failure/failure，source均success；保留原状态，不据此新增覆盖或收敛判断。

10件no-ref e703fb27…已逐整文本核bytes/SHA/Gitblob。三恢复器仅替原505的登记常量和事件名，反向逐字回4635/d2736ffe…；Step6只加6行498 B，反删逐字回4746/100f5894…，原八周期、rules早return、四TAR、index/消费端保持。三原大cycle只查Git元数据，不分片传输。准确净释放1378225 B。 [原run、位置及恢复身份](results/source_receipts/three_original_native_cycles_with_fixed_git_restoration_507_4f20805d.json)。REPORT、GAPS和原数值保持，原七门及265/275继续。

## 508：读取491三份真实终档，补接50°提交失败的保存结果

22:00:01实查run48115693695/source780ba1d5…三物理全结束。50° job147652551410 Step7于21:54:58 failure，10/11 success但12 failure，job21:55:11结束；原ZIP16221803590/10436118 B/5ab9d5aa…完整可用，提交失败原因未读，不猜测。H4软270° job147652551456 Step7于21:55:23 failure，10–12 success，ZIP16221598642/1714311 B/fb0a14ba…。275° job147652551518 Step7于21:58:24 failure，10–12 success，ZIP16220678589/675221 B/77f3ab37…。旧材料已保存，不能把三次failure当无进度、跳变或收敛。

本批只派原c0739b52…/de1b6480…/55e67135…三个纯读。50°和275°原模板只填真实执行/归档，275°沿已有original_manifest=null合同，由原完整ZIP成员核对并生成实际恢复记录。H4两件固定2294f191…，2528/df5d8236…与490/7122d1a0…；反设执行/归档null逐字回2049/a7c5…，原producer/plan/job不改。原日志未成功提交的50°也从其已签官方ZIP补接，不伪造run.json，不重跑物理。 [三实档与原纯读](results/source_receipts/three_preserved_491_physical_archives_and_original_pure_readers_508_4f20805d.json)。

507已推766db8d7…，16件/2次尝试，B198347911；原三周期净释放1378225 B，科学数不改。506的105°纯读22:00仍queued，run48169623466/job147844385429。native21:57:52 plain pwd仍unavailable，下22:27:50。R13两仓实际pull及规则保持，下22:15原job147836212294。原七门和265/275继续。

## 509：同步返310°原档读回与四项真实状态

494同步返310° run48123057356/job147678701950/source3db67fea…于22:30:45 UTC结束；Step7失败，10–12成功。真实归档16224597493、3427918 B、SHA256 335be240…已核，本批只填原bee77307纯读模板的实际execution/archive，等待新接受场，未把作业退出称作收敛。原8步/672块仅作历史起点。[原档、源和参数](results/source_receipts/original_return310_archive_and_actual_readback_registration_509_4f20805d.json)。

506/508四个原纯读均已成功且小结果实核：H4同步105已35步，r=.004918493780；H4软270已5步，r=.125332790727；H8自由50已34步，r=3.808605435e-5；H8软275当前r=.819346018556。均未通过2e-5驻定门，不用这些中间场更新已接受峰值。下一批按真实保存游标续算四项并更新报告。API22:21限流、22:35实际恢复；终端仍按间隔重试。R14双pull实际22:09:45.393287/22:09:51.919367，规则未变；22:50请求下一次原规则job。

## 510：四个真实中间场继续原材料搜索

506/508的完整原件已经逐字核到固定11cc50f4…，四个接受场仍未驻：H4固定同步返105为35步、正权8阶r=.004918493780，i35整步拒后α=.471079306863已有385/2218；H4软自由270为5步、G5/4096 r=.125332790727，i5整步拒后α=.002360701253已有797/2218；H8固定自由50为34步、正权8阶r=3.808605435e-5，i34 α1已有832/2218；H8软自由275新场08dbad8…、r=.819346018556，五候选768/4436。大残差试点不是物理跳变，材料积分完成不是平衡通过。[完整分能、分矩、恢复与参数签名](results/source_receipts/four_actual_held_fields_and_preserved_material_continuations_510_4f20805d.json)。

本批仅四个物理续算，同一run最大并行4。H4两案保持原9faae/7361入口、原方向与游标；275保持原2d160与b5e86参数，只换真实resume。free50首绑定已发布495的f0bf入口，当前i34方向/全部试点不改；以后仅缺省新方向用末四个真实正曲率总梯度对，失败仍回原完整对角方向。原姿态、Armijo、2e-5驻定和相邻2%门不改；没有额外积分验证或整圈重跑。未来四纯读均留实际执行及归档空值。

REPORT及GAPS同步实际状态；原正文60820 B、末节4754 B和25张图引用逐字保持，已接受604控峰及第1–5条数据不变。501在22:45:11仍双Step7，由child下一23:15共享查；265/657由428下一23:24查。509同步310纯读已实际触发run48179683203/source8d53ee1f…，本批不重复。509公开树实量198818629 B，下一容量只定点保留既有原cycle到固定历史，不删数值原文。

## 511：保存两原周期并为续算留出容量

仅定点处理H2软指同步和H4固定同步两个原L2 cycle，原正文561677/341208 B保留固定8d53ee1f…；原小run完整读取，solver均failure、source_recovery均success，原结论不变。七小文件含定位表、恢复器、指针和331 B入口增加，净释放889549 B。两helper只改原常量/事件，入口删除新4行逐字复原原5244 B；旧11恢复、TAR、规则提前返回和index检查保持。[固定原文与完整签名](results/source_receipts/two_more_native_cycles_preserved_at_fixed_git_locations_511_4f20805d.json)。

此批不改master、不派新数值作业，510原四物理run48180510588/source dda9c533…及509原纯读run48179683203继续。R15在22:50:05 UTC仅重跑旧规则job，22:50:23实际见新job147882137561已启动；双pull仍以实际rules.json为准，R14公期限23:09:45.393未提前解除。REPORT和GAPS科学正文不变。

## 512：后续新方向的实测反馈准备与310真实九步

H4软270已有完整壳割线＋当前接触模型；原机械半径更新在极短接受步后只减半。本批仅保存未来首次新建方向的未移位二次功和实测/预测下降反馈，复用原483 policy；旧方向没有新质量键时仍走原半径。完整原13次回溯/Armijo、shell secants、当前两指、材料和验收门不改；不增加材料积分，也未测得提速。四件源码/空模板与接口说明见[512回执](results/source_receipts/future_H040_soft270_model_quality_sources_and_actual_rule_refresh_512_4f20805d.json)。静态窄核与全文回读完成，未运行Python或新数值作业。master保持510。

R15实际公开/私库pull22:50:50.883977/22:52:51.564265 UTC，三README不变、差异空；下一23:30请求147882137561，公deadline23:50:50.883。native22:58:15仍不可用，下23:28:15。22:59:31真实510四物理皆在Step6、数值Step7尚pending，未把恢复状态称作新科学结果。

509原310纯读已实际生成完整36912 B/8ac58c01…，固定defddaa6…，archive/restored/native wrapper检查通过；494现9步、r=.000455838751312未驻。i8短步已受，i9 α1有1999/2218、余219；下一513从该原场接续。原native仍15761737653，不替换另一固定同步ZIP。

## 513：原同步310°九步与1999块继续

509原纯读run48179683203/job147879076161完整核出494九步；x1027830e…、G5/4096余力.000455838751312仍未驻。膜／弯／总势.009940298719／.092466822122／.102699601881 J，每指13.270804301／13.265676114 N，上／下／合矩−.198920833902／−.205445766659／−.404366600561 N·m均为迭代值。i8缩步已受；当前i9整步有1999/2218、余219，尚无决定。实际停止为原时间预算，已保存有效场与材料工作。[全精度源及下一参数](results/source_receipts/return310_nine_steps_and_1999_material_tiles_513_4f20805d.json)。

四新参数整读，原inner只改continued_archive；outer只改inner_request/received/expected_parent_execution，原381/current_receipt/native15761737653不改。513单独派原00f555 worker，270min/4rings/0MiB；不与510四物理争同一run的四并行位置。未来bee77307 pure模板空执行/归档。REPORT和GAPS仅更新310当前未驻行，原接受结果、图片及全部门保持。

## 514：原H4软270祖输入读取中断后保留现有场

510 H4软270 job147881974460于23:03:32 UTC失败，Step7实际23:02:31–23:03:13，10–12均成功。完整STOP6238 B/8dcbcba4…确认旧artifact15780487185在accepted-parent恢复子进程退出1，调用位于原K20→K24→M12输入链；STOP未给HTTP原因，不称过期或数值失稳。真实ZIP16228177124、1707388 B、SHA256 5bc8a28c…已保存。[原停止、归档及纯读绑定](results/source_receipts/actual_H040_soft270_510_input_stop_and_preserved_archive_514_4f20805d.json)。

本批只派原de1b pure，检查510保存的真实场和材料工作；已知有效508五步/i5已797块继续保留，不从旧母场重算。428同时定位该旧输入的准确已存来源，保原来源/几何检查。其它510三项已Step7：free50 23:02:16、H4sync105 23:04:51、275 23:05:10。513同步310已触发run48183125499/source4a7b9333…，不重复派发。报告当前数值不变。

## 515：限时保全三个实际H4输入归档

官方metadata逐项实核K24/M12/M16三份真正H4 ZIP仍expired=false，分别19710079／41465820／70929200 B，id15787883570／15804165732／15821174461；K24原到期为12-09 00:28:38 UTC，M12为03:04:49、M16为08:18:34。保全必须以实际完成回执为准，本批未先报成功。[真实原身份与新源](results/source_receipts/three_original_H040_inputs_registered_for_byte_preservation_515_4f20805d.json)。

原472程序限固定四H8且单包<5MB，不能套19.7MB K24；新增明确分块协议，复用已签下载及官方限流等待，每段payload≤4000000 B、每NPZ<5000000 B，分5／11／18块。Actions逐块np.load核元数据/原字节/偏移，再累计核原整包SHA；零ZIP内部成员读取、零积分/平衡。原ZIP/NPZ不入Git，连接器仅收完整小文本清单。515派K24单独短job与M12/M16另一短job并行，不延后最早到期的K24。

K20旧完整ZIP和terminal NPZ没有被重建或冒认恢复。428正限定原K24实际消费的祖先信息及其真实嵌入列，保K24后续原检查；513310、510另外三物理、514原pure持续，报告科学结果不变。


## 516：实际三原输入保全、K20消费处恢复与两案原读回

515实跑48184919976的两作业均通过执行、数组上传与小结果提交。K24原19710079 B拆5块，M12原41465820 B拆11块，M16原70929200 B拆18块；各块小于5 MB，整包字节数和SHA与原登记一致。新备份仅在Actions中，Git只收小UTF-8记录与脚本。514实读明确restorable=false，未返回当前场或restore描述；510在缺少K20输入时停止，不覆盖508的5步、i5 α=.00236070125312829及797/2218积分进度。

本批在原K24调用点恢复它实际消费的K20四项资料；K20完整ZIP、末态数组不冒称恢复。K24/M12/M16各原ZIP由515实际备份在原读取目标处恢复，再经过原archive/branch_archive检查。现有五步与试点不变，只在缺失的新方向使用512既有质量策略；原Armijo、2e-5和2%门保持。附两个原pure：498/657运行到23:22:18 UTC停止且上传/提交成功；510/275在23:11:42以候选检查点身份不一致停止，先读原结果而不推断新失稳。新实run尚未取得。

R16实际public/private pull完成于2026-12-08 23:37:32.475660/23:39:38.437915 UTC，README均未变。根在23:17限流后停API，23:35连接中断、23:36恢复；期间已运行作业不取消。详见[516签名与原作业]( results/source_receipts/preserved_H040_inputs_and_the_actual_514_657_275_sources_516_4f20805d.json )。


## 517：两份H020原周期继续保存在固定Git

516后目录为198722274 B，多案小结果仍在回库。原H020软/自由361297 B与固定/自由333535 B的cycle在固定07d4d2a4ddaffbe6d975bb86e743b5daaa3f4407与原小run的c23ee3a79b34353470cb7570c8b8494120f6877d提交是相同普通Git blob；SHA由完整原run记录读取。本批以946/939 B位置表代其当前长正文，并沿511同体helper在原Step6恢复原字节、原路径及不变index。原两run皆solver_step=failure，仍保留该身份；不新增周期计算。原13调用和四TAR流程不变，新四行加入两恢复调用。代码净释放681496 B，实际目录由发布后的tree计；详见[517原数与签名](results/source_receipts/two_original_H020_cycle_locations_retained_in_fixed_git_517_4f20805d.json)。


## 518：657真实24步与275原候选保全

516纯读两案均成功，小actual/restore已固定356c32f8c4281c4a862b1610a76006eebbdf8cac。657原498续算从11步到24步：r8=.04460676369385448、r4=1.949593452381906，均未过2e-5；Π=.19070503936813027 J。实际几何24/24项通过，355工作成员；197旧项逐字不变、1报告更新、1游标推进及1受理前缀扩展。i24整步原uniform1915/2218，余303，未决；STOP为保存未完试点的TimeoutError。新共同中面对照与面网仍为空，原654已接受结果保留。

275纯读对510真实ZIP验证的current、joint group、origin、frame、initial、terminal、source、face及5项outputs与508逐值相同，原5候选、768/4436材料块保全。错误仍在读取bank身份；现场差异字段未测，不预先称只有梯度不同。518先按原657入口/计划，仅换真实restore继续24步后的试点；275适配另按实际来源准备。详见[518来源](results/source_receipts/H080_sync657_24_steps_and_275_preserved_trials_518_4f20805d.json)。


## 519：275保留原材料工作、501两案实际归档读回

516已确认275的五候选与768/4436块原样保存。本批在原候选读取点逐项记录九键身份；有真实材料游标时，除g外八项、原提议负载及每个实际x/d必须相同，才沿原材料owner补余块。当前真实总梯度始终用于原根/子Armijo接受判断，未改能量、pose、约束、finite或验收门。未来无bank或bank尚无材料游标时仍走原严格搜索，不冒称继承768块。配套pure先沿原55e读场，附加来源失败保原场并撤销新restore成功声明。第九native selector只复用原275已保全ZIP位置；原八项和预置算法保持。

501两项已实际完成：H020于2026-12-09 00:10:41 UTC、H060于00:11:40结束Step7，均failure，Step10–12均success。实际ZIP分别16233780354/2496979 B、16231399446/69864888 B；尚未读STOP，不按时长猜Timeout。两个原pure只绑定真实归档，H060 previous保持500的56f207…，不退回482。新数值须等纯读；当前8步/1386块与24列/3200块不提前改写。

00:17:55 UTC读取接口返回primary403，已暂停新增API并退避，现有Actions继续。本批完整文本离线保留；R17实际public/private pull为00:17:10.106766/00:17:14.959930 UTC，三README未变。00:43:21接口恢复后，原H060 pure的471 B job已整读并沿原out/grid顺序绑定；当前五物理均仍Step7。详见[519源、归档和输入]( results/source_receipts/registered_275_trials_with_live_decisions_and_actual_501_read_bindings_519_4f20805d.json )。


## 520：265实际材料超时读回与旧工程检查点位置

503/265实际Step7于2026-12-09 00:48:23 UTC以TimeoutError结束，10–12均成功，真实ZIP16235850611/983939 B/2bdfc9e6…；原manifest13591/7cc4433b…及STOP6195/5f7bcb36…已整读。末段是shared shells调用StreamedShell.evaluate的guard，不从动态编译行文本或文件名推出当前块数/受理步数。本批只派原48398793…pure，原物理入口、请求和读回实现不改。H060/501的4162/d0576b…STOP也实际确认Timeout，位于F51 register_material_work guard；其新源进度等519原pure。[实际来源与绑定](results/source_receipts/actual_503_free265_saved_material_stop_and_original_reader_520_4f20805d.json)。

42份472–514间的本会话旧runtime检查点共300282 B已逐件核完整UTF-8原文、长度、SHA256及Gitblob，全文留在固定66fc37de9074d06872f1fcbb14426a014b9eadb2。原位置沿既有schema换23567 B小位置表；515–519及原已有位置表保持。只有过程记录位置更新，科学结果、数值脚本和25图引用不变。来源表计入后净释放255430 B，再扣本批其它小件；实际目录以发布回读计。[完整原位置](results/source_receipts/older_engineering_runtime_checkpoints_retained_in_fixed_git_520_4f20805d.json)。


## 521：H020十步及H060真实4192块

519两原pure已成功，实际小结果固定539f1bf52bd225e58f433bbd7176b8071e4fee68。H020的87940 B/34ab80e6…及19304 B/12d83ea5…证明读回来自真501档；八步、六步、四步前缀均保留，新增两步α=.5/1，当前共10步。r=.00018427031034971958未过2e-5，Π=.0038375380836280153 J，膜/弯=.00009288163213628853/.0036525990871740933 J；每指.30104407035/.30104407042 N、上矩−.00786467784156 N·m。i10原scaled_gradient方向及α[1,.5]两实点已1994/2218、余224，无决定。独立源与面网仍为空。本批先继续这一真实试点；仅未来缺失direction使用504已发布的原完整移位模型提议，受理仍靠实测功。

H060实际12980 B/af97b04f…与725 B/bf5540bf…恢复对象严格承接500。两份7110 B清单逐件比52项，51项原字节/哈希全同，唯一材料累加器由3200到4192/4436，新增992、余244，owner不变。24几何、24自然列和整个geometry对象相同；current/response仍null、F51接受步0。原2.0489539217%中面空间门未闭，继续原1b738…入口、注册来源及270分钟；不启用之前只为零进度准备的预算或构造改动。

R18实际公/私pull00:58:07.938438/00:58:15.330668 UTC，三README未变。终端01:01:41仍不可用；Actions接续保持。全部精确值和真实参数见[521收执](results/source_receipts/H020_ten_steps_H060_4192_source_tiles_521_4f20805d.json)。


## 522：265°实际六次接受与原五候选续算

520原pure run48200274405/job147950598796已成功，真实小结果固定acf5c9885ec57010539700075a04f57097f20db2。actual 24599 B/3c8b05a1…、restore 1204 B/13a7a43b…、四组记录及live身份10741 B/1e8828cb…均整文核验。原e258组由3648补到4436，真实candidate0/3受理；随后33c878组4436完成并受理candidate0/3，提议阶段累计6次、新增4次，逐点链连续。当前x be67c774…、d ae4dadb4…，r=.076912490316156未驻；膜/弯=.004052396668323557/.08373718308012894 J，总势=.1793633811192193 J；每指9.55141162954383/9.551410072564527 N，上/合矩+.12006637433604776 N·m，幅比.33606166762905193。

原组的十键owner实际只有g不同，其余九键、原提议负载及五实际点保持；原梯度来自上一组已接受candidate3，现场总梯度用于原根Armijo，已接受父梯度用于子Armijo。新的be67组原五点448/4436、余3988，没有决定，源/面均空、terminal=null。522仅把原f67入口的prior_receipt和continued换成真实520来源，原CLI、native选择和物理/验收均不变。七原门及265/275保持开放；精确来源、四次决定和原参数见[522记录](results/source_receipts/H080_free265_six_accepted_decisions_and_448_material_tiles_522_4f20805d.json)。


## 523：明确非零方位的逃逸垒表述

REPORT §11.3将“0.6 mm未分辨出正逃逸垒”的范围明确为四个非零方位，避免同段0°减幅至零升43.883 mJ被误读。0°自然A、其余四角的原能量数、近满瓣井鞍定义、所有收敛状态均不改变。局部手持表保留实际力、矩和余力；已完成多少试步或材料块等过程信息保存在对应既有来源记录与GAPS中。原第1–10节及11.7后段、25幅图的引用逐字保持。没有新数值运行、重算或验收门。

522物理续算已实际启动run48204461789/job147964769816/source0d55a5a33591d074ad843cb491db80a9ceadecaf；01:26读取时Step5成功、6进行，结果仍待实际归档。终端01:29:50 UTC重试仍不可用，Actions计算继续；下一次本地探测约02:00。


## 524：恢复H020真实父归档调用域

521 H020 Step7于01:31:16–19 UTC以KeyError `physical_job_name`失败，10–12成功。原run 2397 B/525a271f…与STOP2200 B/ff284f4c…均固定38bdb74e…并整读；归档8156 B无新物理场。根因是504 installed_direction提前复制b4b.run模块globals，随后c506安装的download_parent和verify_inherited未进入译体；不应把519新schema改造成旧400输入。

新物理入口15737 B/070de8f6…仅把编译后的run改为实际调用时用FunctionType和最新原模块globals，并保原defaults、kwdefaults、closure；另登记真实新pure名称。root按两个唯一替换块还原，与旧15133 B全文相等；新pure12420 B/d9941b4b…只改adapter import，其余字节相同。参数逐键仅entry不同，仍真519十步/i10方向、两点、1994/2218材料和21项历史合同；CLI、提议完整矩阵、降级策略、实测接受和原门均保持。两代理静态对照一致；本地Python环境不可用，未执行/编译，不预判运行成功。[源码、失败与输入]( notes/H020_521_live_restore_callback_scope_fix_4f20805d.json )。

H060本轮真实STOP3944 B/e3b8eb84…是原15782136398 archive恢复子进程返回1，不是材料超时；完整父输入恢复另行处理，F51数值不改。R19实际公/私main pull01:37:51.329893/01:37:54.373337 UTC成功，三README未变；下次02:17请求，公期限02:37:51.329893。524仅派修复后的H020物理续算，519/275及522/265继续各自已有作业。


## 525：按原自然几何恢复缺少的参考矩阵

新增input-only入口30290 B/44d7569c…、径向原登记18179 B/258a69c0…及角向7664 B/2869c765…、29985 B/f52da6ee…。原种子47067350701的实际A/W/H0和3径向、5角向原代码/登记均已定点核；root另整读原seed/freeze/manifest和5角向producer，并将末级33+33行raw与原M28 72515 B/d3835f8e…逐项比对。修正初版统一预载父H0的静态差异后，径向及M12/16/20现场装配原coarse矩阵，只有M24/M28按原代码用签父H0。新容器有独立身份，不冒作206056958 B原ZIP，也不生成旧端态。九级A/W/H0原始值共816371856 B；每个128行NPZ的值最多4217856 B。仅整矩阵全部写完且index原子提交后才可跨作业续用。代码尚未本地Python执行；本批派一个270分钟参考输入恢复，结果待真读。[完整来源与静态检查](notes/H060_original_reference_input_recovery_525_4f20805d.json)。

524 H020真实job147973868012 Step7自01:59:58至02:10:56 failure，10–12success，档16240957815/2547814/67dc0969…；原manifest61745 B/6fe89006…固定08c7d1b…有153输出。已越过上一恢复回调故障，71件和十受理前缀均核回；新STOP9213 B/2295dade…在i10 saved direction严格身份比较处。现场投影e8f09e…与原choice66213a…不同，不据此称浮点小差或新场；原1994/2218材料仍保真。继续定位明确双来源适配，不改旧owner来冒认积分。

R20实际public/private main pull02:16:57.292253/02:17:00.945719 UTC，三README未变、差异空，固定d2df0381…的1548 B/939cef3b…原件已整读。下一02:57请求job147989318307，公开期限03:16:57.292。native02:30:13仍不可用；原七门与265/275继续，REPORT科学正文和25 PNG引用不变。


## 526：保存候选来源与现场受理梯度分别核验

524故障实际是原direction.npz身份检查失败；保留原检查的其它字段和材料payload，新增显式现场梯度来源，不把旧owner的projected改成现场值。新入口32444 B/318949d2…保524已奏效的调用时globals修复；原Proposal、reference、selection_context、direction_context和_clone逐段相同。原计划只改entry并增加saved_candidate_policy与observed_failure，519十步/i10/1994来源不动。现场父点x/d/g及试点g各存不可变NPZ；pure验证原候选及积分、实际梯度、原左结合Armijo表达式和实际s/y。已完成拒步按原登记更新步长，不覆盖或重放旧决策；已选未安装事务若来源不全则保据停止。root与428完成独立静态核对，本地Python仍不可用，运行结果待实际回读。[精确来源](notes/H020_524_saved_candidate_and_live_gradient_source_contract_4f20805d.json)。

525 H060仅输入恢复已在bf172b52e3d434efd12fffbc417a9716a394431e触发run48216267964/job148004838879；03:03:54 UTC Step6进行中、Step7待定，尚未观察原矩阵重建结果。R21真实公/私pull于02:57:39.096077/02:57:42.195400 UTC完成，三README未变、差异为空；固定a0b87b84…的1548 B/e9c89889…已整读。下一03:37请求job148007578971，公开期限03:57:39.096。native03:00:49仍不可用，下03:30。原七项与265/275继续；REPORT 99702 B及原科学值不变。


## 527：回读510两个已保存物理档

03:40:04 UTC实际run48180510588显示：H080自由50° job147881974417 Step7 23:02:16→03:32:26 failure；H040返105° job147881974477 Step7 23:04:51→03:35:24 failure；两者10/11成功、12失败。官方真档分别16244414810/12983023/415295cb30c999fbde452dbc3e86bb9ae622ddf455a04b9efea02250407ba40e，16246146017/5069402/313d5aa0077d53134bc990e646680fa4790d77ab84601b5df08de377f2488322；source同dda9c533c66134377701a5b26f9508019682d2a1、attempt1，未过期。本批两项pure只绑定已核执行和真档；实际停止原因、受理步/游标、源/面/空间比较要待纯读，不先当超时或收敛。

525实际STOP761 B/60dda7fa…、catalog1718 B/1e51e525…、manifest2267 B/56d2de2f…在固定857a89c8e7dc64912cb9aa9170cc5557224dec15整读。K12_M8/A raw不等，stages为空，没有已恢复整阵；四几何SHA相同。排除了已读whitener对A原位规范化和D来源不同，尚无已证原因，不猜差量或平台来源。526新H2已在run48218520726/job148012457104/source5f58320d…自03:24:54进入Step7，原owner单查。

03:14:41出现真实API403，统一退避后03:30:21恢复；native03:19:51仍不可用。R22实际公/私main pull03:37:52.464390/03:37:59.689586 UTC成功，三README未变；1548 B/430dfdb3…原件固定e06ffdc3aa4642ab205036c6d603824225d77058。下一04:17请求job148025150087，公开期限04:37:52.464。原七门及265/275仍开放，REPORT值不变。


## 528：按原seed完整构造继续参考输入恢复

新38112 B/12aca39a…入口与旧30290 B/44d7569c…逐函数比较，原矩阵检查、checkpoint、径向/角向映射不改；原函数只改core_contract、frozen_model与run，新增failed_predecessor、original_seed_frame。首级原完整Namespace由固定seed原parameters提供；FreeShell先构造，再赋显式Q151Geometry，Contact48×1536/radius10，最后Experiment。临时实例whitener只观测同rows并转原bound方法，finally移除。实际runtime在任何矩阵恢复/检查前落盘；实际首A只作诊断NPZ、只放归档，任何不等不纳入reference_frames。新计划绑定525真实零阶段停止，continued仍null。root与428整文静态审过，未本地Python执行。[完整来源](notes/H060_reference_recovery_after_the_actual_525_seed_A_mismatch_4f20805d.json)。

527已推2d30222801cac2c797642efb889f9cebcf25db25、run48223076918；H080纯读job148027981528、H040纯读job148027981561，03:44:39 UTC起Step6，尚无新场结论。265在03:45:05仍Step7，下04:20单查；native03:50:54仍不可用，下04:20。R22实际pull及下一04:17计划保持。

为后续小结果留出目录容量，515–523九份旧运行快照（共82898 B）完整保留于固定5f58320d009c79f600b0ed958c5ccf9c7478a661；原path/bytes/SHA256/blob已逐字验证，当前小索引与总目录共10212 B，释放72686 B。科学数据、代码和来源回执不变。[固定版本索引](notes/older_engineering_runtime_checkpoints_retained_in_fixed_git_after_526_4f20805d.json)。


## 529：H080同步返310°真实超时归档回读

04:00:21 UTC核得run48183125499/job147891141385/source4a7b93339b07c9cc6f26afeb4b2a9ddab3154d13：Step7从23:24:31至03:55:02 failure，10/11/12成功。官方archive16247415902/3842128 B/SHA256 38ea3a8064da31396317b3035796a3ea73f32ca3a19364c8ac6e45f14884ca14，精确attempt1/case/source未过期。固定c84d7a7305e81facac6a0b452f653a2b9ee1a6cd的STOP6192 B/e2b37ff1…与outer origin4666 B/47c11e81…均整读；真实TimeoutError在原guard保存场后退出，非据运行时长推断。当前树没有run.json，未从其它旧manifest借身份；已保存origin和官方档足以绑定既有bee77307…纯读取器。本批只读，不重算原九步和1999块。

528已推98124310cd9a155c33c4a96b58ef4cbc65ff9dc9，原参考输入run48224529078/job148032832346于03:58:15仍Step6，四源成功、未到新seed核验。526 H2于03:55仍Step7，下04:30；527两纯读下04:05；R22与下一04:17规则刷新保持。科学报告数值尚无新增。
