# q151 工程分析复现说明

## 完整历史与当前来源

[截至468的完整复现说明](https://github.com/Rogerhu12/math-research-public/blob/7b4c914ee7d4d8145f65cffe3ff5a25b79ae8e11/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)，47175 B，SHA-256 `c2808f5b9a169dba71c11dd94db3fc2aa2fbce9345430db4524686fb714a1b98`。该固定原件保留441–468的全部命令、恢复身份、失败及更早历史链接。本页保留通用复现合同、原接收脚本恢复方式和当前入口。复现已发表结果时，从对应run.json取实际source_sha、程序与参数SHA，检出该提交；不把当前未完作业参数代作旧计算输入。

[报告](REPORT.md) · [当前精度与剩余检查](notes/global_4f20805d/GAPS.md) · [运行记录](RUN_LOG.md) · [当前作业清单](parameters/extension_jobs_4f20805d.json)

## 检出和恢复

以下在独立目录执行。先读公开根README全部规则和授权段；进行中至少每小时pull main，逐次核根README，有变化则读差异并依新规矩执行。工程文件均在本目录；课题README、QUEUE和研究会话文件不改。复现固定来源时可另建detached检出，保留用于规则检查的main检出。

```sh
git clone --filter=blob:none --sparse https://github.com/Rogerhu12/math-research-public.git
cd math-research-public
git sparse-checkout set topics/visible-flex-held-10pct/scripts topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202
git pull --ff-only origin main
cat README.md
cd topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export Q151_CACHE=/tmp/q151-inputs Q151_OUT=/tmp/q151-mechanics-output
mkdir -p "$Q151_CACHE" "$Q151_OUT"
python scripts/recover_inputs.py --cache "$Q151_CACHE" --archived-basis
python scripts/restore_completed_optimizer_diagnostics_4f20805d.py
python scripts/restore_archived_run_manifests_4f20805d.py
```

恢复器对来源正文、已归档run清单及成员逐件核字节、SHA-256和Git blob。307–310与313的新小登记为 `results/source_receipts/archived_completed_launch_sources_307_to_310_and_313_4f20805d.json`，SHA-256 `b7e1e90ae204adfd009152bd7d8d813213f71daf2d891a8818337fcb5c1c3db1`。原正文固定在1256228ff0ef0bd5dffff5566b4d5afb287d76b3。八份较早的操作／运输目录以固定原件指针保留；同一恢复器在读取目录记录前，按嵌入的八份原件和指针大小、SHA-256、Git blob白名单恢复并重验，原目录正文及原记录校验不改。恢复步骤的输出列restored_bookkeeping_catalogs；未知内容或符号链接直接失败。禁止拿外层搬运ZIP替代登记的原物理ZIP，也不把不同试点的积分游标拼接。

## 必须保留的恢复身份与验收

H2参数的measured绑定440接收的438原JSON，paired_archive=null；400经该原JSON取得395物理ZIP，并先完成i4两短步192/2218的原搜索。paired_archive只可用于以后真正由400自身生成且带对应来源标记的档案。H4/H8的407参数measured同样固定绑定438，archive固定绑定395；以后同适配器接续只改continued_archive，不能把measured替换为另一回执而改变原来源标记。

407先恢复当前direction和trial，不重标32／13行历史；后续选向才由两端同规则实测projected_total构成割线。395恢复范围含accepted_material_field.npz、material_fields及held_material_search中的登记JSON/NPZ。最新物理ZIP若已有独立源或面网，先直接提取并核验这些成员；不可假定再次续跑会自动回拷全部顶层面网。

纯读先确认真实run/job/source、ZIP与成员SHA、最新受理x/d、历史前缀、方向、试点与游标。主残差门2×10⁻⁵；独立积分源、公共表面网及相邻空间各用原2%相对差，零分母列绝对差。只通过其中一项就只报告这一项。411的265°是局部卸载，270°已接受母场不重算。

## 已完成结果的使用

604个高阶受控点的16握法载荷图已在435生成并逐项核对；本批不重画。750条幅值数据、六规格只控方位往返、临界厚度及30°M15／90°M17同厚净垒，按REPORT中的原结果和来源使用。大数组不提交，保存生成程序与原档／成员哈希；不把有限精度的驻点、峰值或无分辨能垒写成证明。

### 6.1 自然 A 的初始释放与实际候选加密

原命令见[固定完整复现说明](https://github.com/Rogerhu12/math-research-public/blob/18f73cfe9148072916eadae6cfd4f37a2f58b614/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#61-自然-a-的初始释放与实际候选加密)，其历史索引保留K8候选和K24/K32实际候选加密。

### 6.2 自由自然 B 的候选与加密

原命令见[固定完整复现说明](https://github.com/Rogerhu12/math-research-public/blob/18f73cfe9148072916eadae6cfd4f37a2f58b614/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#62-自由自然-b-的候选与加密)。

### 10.5 跨运行器的实际积分坐标与续段身份

原身份核对及更早命令见[固定完整复现说明](https://github.com/Rogerhu12/math-research-public/blob/18f73cfe9148072916eadae6cfd4f37a2f58b614/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md#105-跨运行器的实际积分坐标与续段身份)。

### 已完成接收脚本的精确取回

151个旧receive_*.mjs以固定a6ec49e98c0d408bab791b1a4f1370a95ee2ca2a保留，现文件会给出恢复命令。要重放某旧接收程序，先在工程目录执行`python scripts/restore_completed_reception_programs_4f20805d.py --only scripts/原文件名.mjs`；省略--only可取回表中全部。恢复器逐件核当前内容只能为精确定位记录或精确原件，再从固定提交还原并核bytes/SHA256/Gitblob；不执行接收程序，也不改旧catalog恢复流程。位置表48719 B/dccf7e97…，恢复器5003 B/a26d577c…，151件实际恢复及幂等已通过。[审查和保留清单](notes/completed_reception_program_location_audit_459_4f20805d.json)


### 468：只按实际共同源比较触发F51

[H6 V2作业](parameters/contact_H060_fixed_free80_correct_F51_after_the_verified_461_common_G5_field_4f20805d_job.json)使用原38650 B/1b738e8e…脚本，内部调用原31339 B/642e676b…注册器。新参数绑定真实461 ZIP与466完成收执；旧完整8192场及G5/G3完成累加器来自原档。只因原共同G5中面差2.04895392167%而增24角方向，4197→4221；新方向的材料功真实计算，原驻点/Armijo/2%不改。退出0仅代表主源驻定与原输出齐全，独立源和共同中面仍分别验收。实际新平衡尚待本批回执。

H8同步90°的[实际24步和四源三面](results/source_receipts/H080_soft_sync90_24_steps_four_sources_and_middle_space_gate_4f20805d.json)已经核验。后续若作必要中面空间加密，必须绑定此处真实native报告路径与SHA；旧restore中的别名路径不存在，不能据别名猜读。原654空间外/内已过，中面仍差3.551274258%，不扩新门。

[隔离验证原作业](parameters/verify_unstationary_H040_scalar_restoration_in_an_isolated_repository_job_4f20805d.json)的workflow来源改为执行提交内同一路径Git blob，再验原SHA。验证器11588 B/d1b4e685…；恢复与窄暂存断言逐字保持，尚待实际verified输出。R150双pull实际完成，来源见[操作收执](results/source_receipts/actual_466_sparse_path_failure_467_read_and_R150_pulls_4f20805d.json)。

[H4软自由270°四步续算](parameters/H040_soft_free270_curvature_direction_continue_four_accepted_steps_and_209_trial_tiles_4f20805d_job.json)只替换456参数的continued_archive/receipt/restore；worker184a1ac6…、四环分块、270分钟守卫、原fine Gram与接触门保持。真实467 pure已验证4步和原2步前缀，i4 alpha1当前209/2218，不从旧1630块重来。恢复全60成员，原九个冻结件及所有既有已完材料块保持。r=.01721657527494047仍未驻，未来纯读模板的execution/archive继续为null，必须等本次真实归档。

### 469：实际恢复与只读覆盖

33件隔离验证已实际通过，见[操作收执](results/source_receipts/actual_468_isolated_restoration_and_R151_after_backoff_4f20805d.json)。[本批只读引用作业](parameters/audit_remaining_completed_receiver_source_references_4f20805d_job.json)读取执行HEAD原文；小报告≤25000 B，完整生成覆盖数据随Actions数组归档保留。尚未替换任何候选。

### 470：历史源码恢复后执行

新增历史接收脚本组的完整原文保留在固定335a81ca32ee3392a89aa031fe09e8c1ff8da110。当前小定位和独立表记录每件三签；它们不代表已证明没有动态调用。工程工作流现有Step6入口会先恢复新增组全部原文，再继续已有恢复步骤。任何原文或定位签名不符都会在计算前失败；接收脚本本身不会由恢复器执行。

手动重放历史程序前，从工程目录执行现有入口：

```bash
python scripts/restore_archived_run_manifests_4f20805d.py
```

如仅需恢复这一新增源码组，可执行 `python scripts/restore_additional_completed_reception_programs_4f20805d.py`。该动作只恢复工作区，保留Git index中的定位文件。直接在未恢复的新检出中运行历史Node程序，不属于此复现合同。其它仓库工作流也不能据此被宣称已自动恢复。

469扫描的68解析缺口与530动态未知保留在实际报告中；没有再以全库静态解析作为数值续算的额外验收门。本批五个纯读、一个物理作业及固定参数SHA保留在 `notes/batch470_root_runtime_incremental_checkpoint_4f20805d.json`，执行源提交见各run回执；数值结果仍按原驻定、材料源和相邻2%分别判断。
复现469的引用扫描时须检出其记录的源提交335a81ca32ee3392a89aa031fe09e8c1ff8da110；后续归档改变了HEAD树，旧候选清单不能冒充同一输入。

## 471：沿实际保存位置继续

`notes/batch471_root_runtime_incremental_checkpoint_4f20805d.json`列本批三个作业、精确参数签名和原执行来源。H4固定同步返105°使用原worker14586 B/43df6036…，仅将later_archive绑定原452真实ZIP；原i21完成块和26步历史均保留，新i26从726/2218继续。生产正权8阶余力与uniform-only读数分列，不将其当终场源收敛。

H8新入口仅将PeakWindows、Footprints及CompleteWindows延后至原冻结父场加载之后；旧470入口及原35833 B纯读取器仍保留，未来薄读器复用其原归档检查。新物理场未产生之前不填写其真实归档。H2异常捕捉调用原11463 B纯读取器和同一462计划，只输出短错误记录，不求新平衡。H4软270沿467的四步、209块恢复；468的restorable=false表示没有可替代的恢复件，不否定此前已核场。

所有新增参数和来源摘要均在本工程目录；单件文本<100000 B，大数组继续只留生成代码、签名及原Actions归档来源。历史源码仍先由Step6入口精确恢复。

## 472：续算与原始输入保留

三个物理job继续原worker：free50绑定真实462 archive及epoch request/job，接24步与i24的906/2218；265°／275°采用470的restore，SHA分别feb225b6…／4eb807f3…。不要把纯读归档代作物理归档，不把旧2060/2168块计作新试点。[完整签名](results/source_receipts/three_actual_held_continuations_and_native_input_preservation_472_4f20805d.json)。

原ZIP保全脚本按签名参数下载，逐字核定后写artifact中的uint8 NPZ，并重新读回。恢复以allow_pickle=False读取archive_bytes，按原bytes/SHA256核对后写回原ZIP；不提交这些二进制，不重算原循环。实际状态读取该run的preserved_four_H080_native_archive_bytes.json，不能用派发代作成功。

## 473：精确历史成员恢复

H4外入口使用--plan，真实内部仍调用签名184a核心和0e442的--request；两个marker分别记录外入口/内模型与Git成员的真实来源，不能把外job伪记成旧job。原cycle只按固定Git对象+581730 B恢复，再经原run的SHA256和原member检查。脚本只准读取cycle.json，不声称整个旧ZIP复原。

H2纯读显式使用当前462 ZIP与签名六步ancestor ZIP16134501075的一个被清理梯度；current.names保持原样，异常证据保留。310纯读仍用原9809 B/c7e920…读取器，模板仅填真实464 ZIP。[完整来源](results/source_receipts/original_input_restoration_and_return310_archive_readback_473_4f20805d.json)。

手动重放先执行既有restore_archived_run_manifests_4f20805d.py，它已含单cycle工作树恢复。单件原文留固定0e0bf9f3394e0d001f684325bc3c05c84f7b593b；位置表、Gitblob、原run定位见本批收执。不从API读取581730 B原文。

## 475：已保存原ZIP与后续H4来源合同

原H8四ZIP的新保存来源为run48054588628、artifact16164742411、source4d2ebe9245b690d531b6d9f82a469e8f1b17a875。小报告及run清单固定d8d4b63ab786609f15ff0edb86ec513fd4d19a50，路径为该run的extension-1-preserve-four-original-H080-native-ZIPs-before-expiry-without-numerical-work。以allow_pickle=False打开对应NPZ，按archive_bytes的uint8长度及SHA校验原ZIP；真实新归档身份与旧原件身份须分列，不能伪报旧API仍有效。

H4继续器`contact_H040_soft_free270_continue_the_verified_git_cycle_field_and_material_search_4f20805d.py`与`read_H040_soft_free270_field_after_either_verified_git_cycle_producer_4f20805d.py`只支持明确签名的首版c0f592和后继7361ad两入口。未来先填真实continued_archive/receipt/restore并生成签名inner request，再绑定outer template；pure template的真实执行与归档也必须等待实际结果。原三continued为空的2736 B/312d1472…请求只作模板，不运行。当前474仍读取原467四步，不能用未执行future替代实际状态。

## 476：最新七步与明确的原ZIP来源

310使用contact_H080_fixed_sync_return310_continue_seven_accepted_steps_and_2041_trial_tiles_with_registered_three_column_gram_4f20805d.json（3065/e9ff2b18…），原worker14979/11c966…、原--request与其它CLI不变。它直接从真实464 ZIP恢复，不存在另写的restore.json或continued_receipt字段。H2七步actual原件37322/c0e45a67…由当前ZIP及单件祖档读回；其当前梯度来自当前ZIP，下一物理入口须保留这项明确来源。

materialize_four_preserved_H080_original_native_archives_4f20805d.py按实际472绑定，仅在已定位调用边界使用。已有正确target只核旧ZIP并记existing；从新包恢复时核新包API身份、NPZ/两个NPY payload及旧ZIP完整SHA，记录真实新保存位置，旧下载器不改。没有安装全局替换器。

rules-refresh纯Git作业跳过两个数值归档main；其它case执行原代码。规则worker、授权token环境和workflow完全不改。每次仍以真实rules.json的双pull时间与README blob为准。

## 477：原265候选身份诊断

使用[诊断job](parameters/diagnose_H080_soft_free265_original_candidate_bank_identity_at_the_472_restore_4f20805d_job.json)和同名参数，入口11885 B/SHA256 0210442f12d9dbac7fc0db6deeae80e9e2c72710b6d8afadfe95bbb8d7071e56。原472完整argv由签名job重放，原470恢复只写诊断grid子目录；out仅保存H080_free265_actual_saved_and_runtime_candidate_identities.json。原npz payload检验保持，实际身份不同时保原ValueError；相等时完成原payload读取即停，不继续新试点。若当前bank不是原注册bank则先记现场并停，不能造替代bank。新诊断结果须按其实际run接收。

规则双pull以[本批真实回执登记](results/source_receipts/original_265_restore_diagnostic_and_completed_rule_pulls_477_4f20805d.json)为准；476已实际成功，后续仅重跑其rules-refresh单job，不重跑含物理任务的整次run。

## 478：带显式祖档的H2物理续算

[H2作业](parameters/contact_H020_soft_free295_continue_saved_epoch_with_explicit_signed_ancestor_4f20805d_job.json)使用12989 B/3de1de9d…入口、2131 B/b6f9e2f3…参数；仍4 rings、270分钟和原kernel-cache=0。父场为37322 B/c0e45a67…真实七步回执，先由原98fc7563…纯读完整重现，随后保留37件原成员和1282块工作。

[后继纯读模板](parameters/read_H020_soft_free295_continued_epoch_with_explicit_signed_ancestor_4f20805d_template.json)留真实archive/execution/manifest/solver_step空，待478实际输出再填。读取器9258 B/eafc6454…核真实outer origin/job与原epoch，沿用原read_bound_archive科学检查；父档和新档历史梯度的存在性各自判定。新旧来源记录分列，无虚构旧作业。

## 479：原始native输入的两阶段预置

`preload_preserved_H080_native_inputs_at_registered_paths_4f20805d.py`由原Step5的`recover_inputs.py`末尾调用prepare，下载真实472保全包；原Step6完整恢复清单后调用install，以本地已核包解出原ZIP。固定free50落于`original_frame/original_grid/prior_grid/retained_frame/native/15722124435.zip`，soft-sync657落于`original_frames/compliant_native/15734418475.zip`。两者路径、原参数/worker、字节签名见同名参数；原Step7及archive/member检查保持。尚未有本版选定物理job的实际执行证据。

原H8 fixed/free cycle现在为小位置记录，固定b81502b39c9ece75b98e83ac9f2bcbf0ad2bbd8d的564251 B原件由`restore_original_H080_fixed_free_native_cycle_location_4f20805d.py`按Gitblob、长度和原SHA256恢复到工作树，index不变，先于原TAR消费者。大原文不经API读入，也不重算循环。

477真实诊断仅g不同，不能把旧bank身份改写成新梯度。478真实stop只给native15699112427下载exit1，未给HTTP原因。规则run包含未结束的310物理job时不能单job rerun，使用本批独立rules-refresh请求，仍以真实双pull回执确认时间。

## 480：真实新优化器期次与原cycle成员

265 job为`contact_H080_soft_free265_use_the_five_registered_proposals_at_the_current_projected_gradient_4f20805d_job.json`：先以原旧identity和原unpack核5×3023向量及parents，再写`peak_field/signed_265_proposal_epoch`。旧bank逐字保留；当前g为2743bdde…，旧ece429fe…只作donor来源。二层方向按已接受父候选的真实g判断，保持原五点true-source积分和Armijo。原native的15723762624 ZIP从472保全包解回原路径，参数的original定位与真实frozen root.source分开表述。pure模板的实际archive/execution仍须绑定完成的物理结果。

H2 job为`contact_H020_soft_free295_saved_epoch_with_exact_native_cycle_and_ancestor_4f20805d_job.json`：真实新outer22356 B/80ce9e31…，延迟安装原finepad.archive的单cycle读取context。fixed faae9a4bc7dc1fb6b368711ca0eb79b81b1d8c3f处586577 B、SHA256 f818d163…原cycle和fixed c23ee3…原3466 B run共同核对，不构造旧ZIP。其它archive仍走原回调；478的原run仅包入此context，七步/37件/1282已算块保持，当前组选择策略不改。未来pure9879 B/8869199a…同时记录实际是否交付cycle与显式旧梯度来源，不把运输恢复说成新数值场。

479独立rules-refresh已完成：run48067951205/job147482927947；下次可仅重跑这个已结束的规则run中的job，最迟14:15:12 UTC完成下一轮pull。含未结束物理job的476 run不能单job rerun。

## 481：后继策略模板与实际471同档纯读

H2新增`contact_H020_soft_free295_new_groups_choose_minimum_measured_paired_work_4f20805d_template.json`：仅在收到新的完整真实父回执后填received、parent_reader、parent_reader_request和selector_origin；第一次selector_origin等于received，随后固定。已在origin中的旧points/work/decisions不改。新组完整成对积分后按原合格条件选最小实测功，精确相等用原较低index；selection_policy/result随原候选保存，pure核原材料功、条件和选取，不新设物理验收门。尚无新job。

H4读取`read_H040_fixed_sync_return105_continued_field_with_in_archive_binary64_evidence_4f20805d_template.json`预置真实471来源与原26步回执；实际archive、job_id须在471结束后绑定。原physical.run验证整ZIP后在同一ZIP核i21向量及日志presence，再由原Compatibility处理唯一目标算术差。没有额外probe run；大的完整audit转artifact-only NPZ，仓库小JSON给原UTF-8和NPZ各自长度/哈希。

所有完整签名在[481来源](results/source_receipts/future_measured_pair_selection_and_actual_return105_readback_sources_481_4f20805d.json)；上述为源码交付，未运行Python或声称新场收敛。独立规则run的最新job147508402541已完成双pull，下一次约14:35仅重跑该job，实际公开pull截止14:55:02 UTC。

## 482：H6 F51真实archive纯读

作业`read_H060_fixed_free80_F51_after_run48027660136_saved_material_work_4f20805d_job.json`绑定真实run48027660136/job147344422693/source7b4c914ee7d4d8145f65cffe3ff5a25b79ae8e11及ZIP16175186061/69864713 B/44521afc…。仍用原`read_H060_fixed_free80_F51_measured_field_search_and_common_G5_middle_4f20805d.py`（130abd9c…），previous_readback=null，因为这是首个F51实际档。读取器校验原几何、各NPZ成员/字段、原4197父场和真积分游标；无新积分/平衡。真实continued不为空后，下一物理参数的continued只能使用该读回的restore记录，不从几何阶段重做。此批尚未读取新NPZ游标，也不改变原2.0489539%缺口。

## 483：未来H4质量半径期次与原native单成员

`contact_H040_return105_continue_with_model_quality_for_new_directions_4f20805d_template.json`尚须实际received/root_received/archive/expected_parent_execution绑定，初次previous_quality_origin=null。后继保持相同root与期次并绑定真实原ORIGIN；没有运行空模板。原650维搜索先完成旧方向，再给新方向写quality_direction。预测势降为`-alpha*slope-.5*alpha**2*Bq`，比例<.25可缩半；>.75且原整步边界条件成立才倍增，原对角/短步保护与上下界保持。无额外壳积分。quality_trial实存调用时norm/mode及半径前后；无效预测不扩张。

`access_H040_fixed_sync105_original_native_cycle_from_fixed_git_4f20805d.py`只在真实compiled原run作用域内提供15726823904对应的run和cycle，均按固定commit/路径/Gitblob/bytes/SHA核。其它archive和captured anchor原样；退出恢复原回调，遗留别名也转回原函数。实际交付JSON明示old_zip_recovered=false，不虚构原ZIP。

纯读模板`read_H040_return105_actual_quality_epoch_and_original_material_sources_4f20805d_template.json`的真实producer_plan/job/previousreceipt/execution/archive仍空。读取时核真outer ORIGIN与恢复记录，原inner43df marker另核；保原source/face/Armijo/前缀检查，额外仅重放已存标量的quality规则。未保存的矩阵和runtime norm不说成已重算。当前compact前驱合同需要实际pending trial；遇到别的实际停止形态再按真实证据适配。完整参数及三签见[483来源](results/source_receipts/H040_future_measured_quality_radius_and_original_cycle_access_483_4f20805d.json)；本批没有Python运行或新收敛结果。

## 484：原F51物理代码的实际续档

`contact_H060_fixed_free80_F51_continue_24_saved_columns_and_1152_source_tiles_4f20805d_job.json`保原270分钟与worker1b738e8e…；同名参数只将continued填为482原pure的727 B/6a3ecbd0…实际restore对象，其余键与原3386 B/a61e9050…参数等值。原restore_work核前次真实producer与69.9 MB ZIP整体SHA后复制所有F51成员，stage逐项核已有列/累加器再继续，不能重建后冒称沿用。52件目录7110 B/85e741fc…及源读取记录25610 B/9cd1e4ae…在固定39ea6b14…；全矩阵本来未保存，不能把它们的哈希说成现存完整数组。下一次pure必须绑定本次实际archive，并将previous_readback设为482的12917 B/b147983e…完整结果，以逐项核工作覆盖和前缀。
