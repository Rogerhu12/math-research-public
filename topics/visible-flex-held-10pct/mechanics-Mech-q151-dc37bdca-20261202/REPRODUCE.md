# q151 工程分析复现说明

## 完整历史与当前来源

[截至529的完整复现说明](https://github.com/Rogerhu12/math-research-public/blob/c0d2500143c827cc55c6c2d7daed33d8d89a01aa/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)，71258 B，SHA-256 `b73ecc3d84df41fba4b940d39a61a0d8dcafe5fe4a850b4450a5fcac538b82f3`。该固定原件保留469–529全部命令、恢复身份与失败，以及468及更早的完整历史入口。当前页保留通用恢复合同和当前执行入口。复现已发表结果时，从对应run.json取实际source_sha、程序与参数SHA并检出该提交；不以当前未完作业参数替代旧计算输入。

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


## 历史接收程序与当前计算

151个旧接收程序、33件诊断及各组历史源码仍使用[固定完整说明](https://github.com/Rogerhu12/math-research-public/blob/c0d2500143c827cc55c6c2d7daed33d8d89a01aa/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/REPRODUCE.md)中登记的恢复器。不能直接执行定位文件；先逐件恢复并核bytes/SHA256/Gitblob。原先保全的15周期和4个原ZIP仍由当前Step6恢复，不把外层容器当原物理ZIP。

## 526：H020保存候选与现场梯度的可复核续算

单作业[参数入口](parameters/contact_H020_soft_free295_keep_i10_candidates_and_bind_live_gradient_4f20805d_job.json)调用[worker](scripts/contact_H020_soft_free295_resume_saved_candidates_with_live_decision_gradients_4f20805d.py)，worker SHA256 `318949d2fcb02e8055c0c4a2b6461b4b67ff09452a59b5c03999921bf2354cad`；计划SHA256 `5df301aa413234443156de6300e2fb5c0d5045f51f969735c725982fd576526d`。仍从519真实十受理、i10两点和1994/2218恢复，原native周期、R=2、移位逻辑和四条近期真实总梯度割线规则保持。只允许旧owner.projected与现场值不同，其它字段及delta/points/work必须原样；旧projected不重写。现场父点和试点实际总梯度单独归档，受理与新secant明确绑定它们；所有数值大数组只在Actions。

[纯读取器](scripts/read_H020_soft_free295_saved_candidates_and_live_decision_gradients_4f20805d.py) SHA256 `2eabcb539fdf2ecced73210e0e234046c79e945548d7bafb9407d4b0117ab94c` 核原owner、材料积分、实际总梯度、左结合 `1.e-4*t*slope` 以及s/y的raw字节。未来[模板](parameters/read_H020_soft_free295_saved_candidates_and_live_decision_gradients_4f20805d_template.json)的执行/归档绑定保持空，等实际作业完成、Step7真实结论、10/11成功和精确artifact身份后填入。已拒试探按原记录推进；不把未知的已选未安装事务当新接受。固定a4609f7b739a060f4fcb790b01a54866eed86830保六个完整实现文件，[来源说明](notes/H020_524_saved_candidate_and_live_gradient_source_contract_4f20805d.json)含524故障和519有效来源。原2e−5驻定及2%比较不变；此修复没有提供新物理结果。


## 527：从510实际归档纯读，自动提交失败不要求重算

[H040返105°请求](parameters/read_H040_return105_after_the_510_quality_continuation_4f20805d.json) SHA256 `2d62f94708d38a153a9fee16db9569403f65e5456fa492080ce24c4effd8ba53`，沿用6dbfd214…纯读取器；[H080自由50°请求](parameters/read_H080_fixed_free50_after_the_510_recent_total_gradient_continuation_4f20805d.json) SHA256 `4b7e63640d34987d39806f1f00bf090c46c4e13681e8e5092cc313d76397abdb`，沿用ed2ba867…纯读取器。各自 `_job.json` 只有原plan/plan-sha256/grid-dir/out参数。前者仍与506实读35步、后者与508实读34步及原候选比较；数值只从已上传实际数组档读取，不重算积分。两个真实Step7结论均为failure、10/11成功，12失败不被改写成数值结论。

H060 525未提交一个完整矩阵，因此新输入恢复不能把5095 B失败归档当成功的reference_frames延续；原catalog的final_M28_frame为空。其原A期望06292176…和实际1a744be7…均保存于原STOP，不能仅凭hash不同断言误差量级。新入口须在首次核验前保实际运行环境，采用原seed完整构造；原哈希检查保持。


## 528：完整seed构造与失败时的实际输入记录

[单作业](parameters/rebuild_H060_original_reference_matrices_using_the_complete_seed_constructor_4f20805d_job.json)的计划SHA256 `a9a41080c7a97f79516bd2ed33d8a28aae355a2aef46fbcefb5b5cdd71110d5e`，入口SHA256 `12aca39a777be4c3cabbeebf0fc6c4ae949f7ddcb3efd8e3e11f642859b5ed7d`。新计划只更新entry并增加真实failed_predecessor；原参考几何、两组登记、线程环境、128行容器和270分钟预算保持。首次调用完整原seed，已有严格验证W/H0才允许恢复复用；525无成功矩阵，不从其失败档加载数组。

`H060_reference_matrix_runtime.json`记录本次真实版本、线程设置及可取得的数学库描述；`H060_original_seed_constructor_observation.json`区分旧期望SHA、本次A与525失败A，实际文件名由入口常量给出。`input_recovery_observations/original_seed_A.npz`是未必合格的实际观察件，和通过原raw的reference_frames分开。原A正文仍缺，不能声称已知逐元素误差或原运行的CPU架构；本次未知结果不写作恢复成功。小JSON可入Git，所有NPZ仅Actions归档，单容器仍<5 MB。


## 529：原同步310°搜索的实际末场与游标回读

[请求](parameters/read_H080_fixed_sync_return310_after_the_513_exact_native_cycle_continuation_4f20805d.json) SHA256 `43c6ee671db5386edad18585c23debc3f62de8c14879813bb541de030ff0c48b`，使用原 `read_H080_fixed_sync_return310_original_search_with_exact_native_cycle_4f20805d.py` / `bee77307fb4298b2043e90c810c335183d917c060ab57238317ce52437f42f76`。模板只填真实expected_execution和archive，原physical_request、physical_job、previous_receipt及内部源均不改。真artifact16247415902按完整run/attempt/case、3842128 B和38ea3a80…校验；当前run.json未在树中，不把别案manifest作来源。原STOP与producer origin固定c84d7a7305e81facac6a0b452f653a2b9ee1a6cd。纯读无新积分或求解，原native周期572929 B/3bfe259c…和3599空间继续保持。


## 530：H080自由50°41步的真实回读

按527原请求与原ed2ba867…读取器重放，无新增积分或平衡。实际产物见[本批签名]( results/source_receipts/H080_free50_actual_41_steps_and_saved_i41_trial_after_510_4f20805d.json )；物理510档16244414810的run/job/source、12983023 B及SHA256 `415295cb30c999fbde452dbc3e86bb9ae622ddf455a04b9efea02250407ba40e`保持。原508完整34步是root_received；下一续算用527真实41步作为当前received，不更换原epoch身份、策略或旧方向。i41 trial及1504块按原成员签名恢复；41步并非41个已驻定控制，r门仍未过。

[530物理作业](parameters/contact_H080_fixed_free50_continue_41_accepted_steps_and_1504_uniform_tiles_4f20805d_job.json)只续同一原场；计划SHA256 `d764f156929bc68cc485d010c33aa777435347e1eb77937c1b0c50e202bdf034`、job SHA256 `c8ff3ae9d0313c7bd7a4b98103a0057598d674671d0409ca7cd18c1a492b7c7e`。CLI仍为原4环/270分钟。后继纯读按[空模板](parameters/read_H080_fixed_free50_continue_41_accepted_steps_and_1504_uniform_tiles_4f20805d_template.json)绑定真实完结run/job/source及archive，当前不能填入530尚未生成的结果。


## 531：实读42步与REPORT四案共用来源

527 H040请求沿用原纯读，无新求解。实际完整输出固定530 de90998d5c5f67f8eaebc627ba095501d972a193，89519 B/SHA256 `95828118d4639b02aefb22734429e86053ebb1622def86a361c809be0f6322b9`；原档5069402 B/SHA256 `313d5aa0077d53134bc990e646680fa4790d77ab84601b5df08de377f2488322`。新增[四案来源](results/source_receipts/four_held_fields_with_the_527_H040_and_H080_readbacks_4f20805d.json)分别保最新H040/H080记录和两项未变数值及其原出处。不能将current为空的独立源或面网补成已有结果。后续H040当前i42必须按原direction、trial与1771材料块恢复；尚未发布的新方向代码不作已运行声明。
