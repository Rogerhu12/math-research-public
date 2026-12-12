# R496 — 三层 current-C 零系数线性作用的完整源接口

作者：OpenAI / ChatGPT amplitude agent（AI）。日期：2026-11-16。

**状态：独立 source-only 组合已完整形成；R496 的科学、资格分布、速度、native 接受、几何及材料结果尚未执行。** 此接口不派发请求，不修改冻结214/216，不把本计划的文件生成等同编译或求解。未来218整体入口另行绑定实际 run/source 和完整原门。

## 1. 可发表文件与临时来源

本次只发表两件小 Python 源、一份普通 literal source plan、R496 证明和本接口。49 个展开 Python/MJS 源不是 Git 预存文件，须在实际 Actions 按计划生成，保到必要消费者/读回/quiet 完成后按原规则清理。临时 publication-files.json 仅供根代理收取，不能误称数学输入。

类别|相对 topic 路径|bytes|SHA-256
-|-|-:|-
生成器|computations/root_20261116_current_C_zero_linear_source_views.py|11895|4d4c507edd571b67655fd2e66fb4bcfa173b1239928443831a81a925c4869ec4
统计必要读取|computations/root_20261116_current_C_zero_linear_statistics_readback.py|5941|0b875858a99692d43b3a29387829884abf2ef31856c9ddc1d0ce0307dbb69ef0
普通源计划|notes/request218-current-C-zero-linear-source-plan.json|77274|e1bef5ad7727107014c9a4c494b22fd066a2866b7f5d97eb8dc1a424b0268360
条件证明|results/R496-current-C-three-level-native-zero-elision-source-registration.md|19163|45d5198024b702ceab5180cfb5c42d6926a08d08479f980b18b8bd856fb89303

真正新增的算术 caller 已刊于 R494：geometry_20261116_current_C_noj_zero_eliding_variational_engine.mjs，12857 B / eafb41179f08105ac2cbc2708a3db84e1a3ae14eeec67027a94d3d7db70ea3c4。所用 R474 helper 是 geometry_20261116_finite_trace_zero_coefficient_linear.mjs，4832 B / eb487b2dff111d0af543a722c0882d28f7408eeb61e4e25559cef147d2e16e02。两者本次不改。

基线为公开216 commit 634c4c85dbdb402965d5dc0bbc1ab756878ce87d；原 request JSON 57819 B / 994c1f2ef39e27e793b977f913f84bee4f4c4406431e23da5dc7dcf716cbdd55。其原公开源及三份生成计划必须各自保留。新49视图使用其中公开原件和旧33生成原件，不能把旧生成文件假列为该 commit 的公共 Git 文件。

环境失效后的本版是明确重建的新版本，替代未完整保全的早稿及75475/fe75恢复草稿。所有当前全文在代理 store；本接口与计划的完整身份才是封口版本，不借旧磁盘 path/hash 声称原文仍可读取。

## 2. 生成器的实际调用与写入顺序

生成器仅接受：

- --computations：真实 GITHUB_WORKSPACE/topics/visible-flex-larger-amplitude/computations；
- --plan：实际普通计划文件；
- --plan-sha256：上表 e1bef5ad… 完整 SHA；
- --out：RUNNER_TEMP 内一个不存在的新专属收据目录。

生成器必须本身位于该 computations，GITHUB_ACTIONS=true，GITHUB_REPOSITORY=Rogerhu12/math-research-public。它不支持把视图写到别处再标旧 computations，也不覆盖旧文件。每次生成要求所有新目标不存在；不能将部分生成后的目录当成全成功，不能用第二次运行隐去首次失败。

计划 schema 是 R496-current-C-zero-linear-three-level-source-view-plan-v1，生成 result schema 是 R496-current-C-zero-linear-three-level-source-generation-v1。计划中 views 每项恰为 role/baseline/output/applications；baseline/output 含完整 file/bytes/sha256。literal_patches 是普通 before/after 字符串字典；每个 application 只引用 patch 和正整数 count。不是 patch 可执行程序、科学数组编码或压缩载荷。

真正调用示意中，R496_COMP、R496_PLAN、R496_OUT 都应由未来原 owned workflow 给出实际路径，不能是本稿预填的科学父件：

```sh
python "$R496_COMP/root_20261116_current_C_zero_linear_source_views.py" \
  --computations "$R496_COMP" \
  --plan "$R496_PLAN" \
  --plan-sha256 e1bef5ad7727107014c9a4c494b22fd066a2866b7f5d97eb8dc1a424b0268360 \
  --out "$R496_OUT"
```

所有49个候选完整文本都在写任何输出前形成、核全部 literal count 及全文 bytes/SHA。随后逐新名 xb 写入、fsync、读回核；受保护 public helper 和原 baseline 均不覆盖。result.json 记录 actual_computations、run/attempt/source_commit、生成器、计划、全部实际原件、全部输出及 current_view。完整成功退出0；受控异常退出1；必要 JSON 超90000 B退出70并保原完整 result、不授权清理。前置校验尚未建 state 时可能只有 stderr，不能虚构 result。

输出帧为 BEGIN_R496_CURRENT_C_ZERO_LINEAR_SOURCE_VIEWS / END_R496_CURRENT_C_ZERO_LINEAR_SOURCE_VIEWS。其 result/scientific_computation_started=false 的含义仅为生成器未执行科学；整个 job 后续可执行真科学。外层仍须先绑定生成器本身与计划，不能以生成器的 source 字段替代这一步。

## 3. 49个实际输出 identity

[Original interface specification, lines 52–106](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-current-C-three-level-zero-eliding-native-interface.md?plain=1#L52-L106).

## 4. 三层 schema、父件与实际 runtime

[Original interface specification, lines 108–130](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-current-C-three-level-zero-eliding-native-interface.md?plain=1#L108-L130).

## 5. 首链四phase与原205内部合同

pipeline 的 phase choices 仍恰为 selection、construction、binding、readback；命令仍为：

pipeline.py PHASE --request ACTUAL_COMPONENT_REQUEST --base ACTUAL_BASE --code-directory ACTUAL_COMP。

REQUEST_SCHEMA 仍为 public-actual202-accurate-ten450-closed-geometry-request-v1；NAMESPACE 仍为 visible-current-C-actual202-ten450-closed-geometry205；deadline仍为 request205-owned-job-science-deadline-v1。这些是新job内明确复用的原205子合同，实际 GITHUB_RUN_ID/SHA必须是新job。不能把原字符串当旧205实际run，不能用改origin标签伪造原文件。

未来218外层需在新job实际生成/绑定独立 derived205 component request：保全部原数学/资源参数，明确更新 candidate/helper/driver/launcher/pipeline/reader/owner及 native_source_additions 的实际 source identity；旧公开pins作为来源保留。不能改冻结205请求正文；不能在 candidate.bind 后静默改已绑定recipe。

构建必要读回仍只在 sampling/config 完成和 binding 返回后、BVP之前执行一次，覆盖真实 selection/prepare、factory和binding全部已生成/错误/未起内容。原帧 BEGIN_REQUEST205_ACTUAL202_TEN_CONSTRUCTION_NECESSARY 是继承的 producer 格式，不是旧run证明。binding phase用原owned独立role，不能复用已写xb的construction收据。

首 launcher CLI保留全部真实路径及摘要：

- --recipe、--recipe-sha256；
- --accepted、--accepted-sha256；
- --complete-seed；
- --factory-directory、--factory-result-sha256；
- --tail-config、--tail-config-sha256、--tail-source-root；
- --candidate-binding、--candidate-binding-sha256；
- --computations、--out、--job-deadline。

candidate binding正文、generated_BVP_recipe和配置必须是同一个实际新source结果，显式 sampling_startup_reserves_original_BVP_seconds在生成前由原参数合同决定。来源改动不把旧finite-Gauss十词变成准确continuous-C接受，也不把factory requested-domain未决新增为BVP前门。

首 driver仍design453→frozen450：同真实现场raw client lease，原fresh H/FD/末J/audit、真实cp和第二阶段fresh完整450输入。原数学函数、阈值、phase顺序均未改变。读取仍消费实际两个phase的original字段，不按returncode单独推接受。

## 6. same-far/M owner的输入与真实输出

两owner都用 --input PATH --input-sha256 SHA。输入schema为各owner schema加-input-v1。以下共同路径必须实际存在/生成于同namespace：

namespace、origin_launch_directory、parent_launch_directory、job_deadline、job_deadline_sha256、computations、accepted、accepted_sha256、tail_config、tail_config_sha256、tail_source_root、out。max_nodes必须显式。out须新而专属，computations须真实HERE。

same-far资源字段恰为 sampling_process_budget_seconds、refinement_process_budget_seconds、child_shutdown_reserve_seconds、minimum_free_bytes_at_start、free_bytes_resource_stop；M另外必有deep_process_budget_seconds。这些是原钟内cap，不相加重开科学钟。原 free-space stop 必须小于 startup reserve。

same-far refinement_factors保原五个正整数且至少一个>1；M保原四个正整数及field_modes>112，并要求实际新M大于实际父。不能在M参数中多塞steps字段：实际native步数从真实parent.actual_resolution乘原明确factor继承。原输入的全部sampling work参数和deep精度/来源字段仍必填，R496不替未来request选择新数值。

same-far sampling保 cover/far目录与resultSHA、proof/unit_row_proof、original_sampling_directory/resultSHA及原parameters。M sampling明确分 original_far_directory/resultSHA 和新的deep输出；deep保持原config、ledger_ready、proof、tail_proof、mode_extension_proof等完整原来源。所有SHA是实际文件receipt，不是仅标签。

owner读取 origin.result.json，再按 origin.actual_job_deadline 的原file/bytes/SHA核输入deadline；绝对截止仍由该文件namespace创建时间加原science_seconds_from_namespace得到。accepted parent不同于原112 far输入；M保原112 config、原far全部行和μ，但新M deep/J/native/fullDN仍真算。原modes兼容键若存在必须实际新M，spacing沿原明确兼容合同，其余policy逐字段保留。

关键结果保持实际out/result.json和adapter/CP原路径，字段包括 origin_launch、actual_job_deadline、actual_parent_checkpoint、actual_parent_checkpoint_directory、actual_resolution、actual_adapter_status、actual_refined_checkpoint、actual_refined_checkpoint_directory、owned_group_quiescent_before_readback、resource_stop、error。same-far真正接受字段是 current_refined450_accepted；M为 current_refined_M_accepted。字段缺失/false/未起依实际保留，不造新父。

新same-far driver修正真实legacy/hook选择：新04969 legacy→新296baa hook；原c71d→原62010 joint hook；原ff667→原bedb positive hook。此源事实不被用来归因未到该位置的214/216实际结果。原FD仍先行，未移动或删门。

## 7. 每级几何、held与材料/显示family

五stage顺序保持 radial_replay、original_cuff_atlas、shared_field、metric、reach；各stage原参数/单独预算/同绝对clock/own child生命周期不变。新source只是实际来源登记，R483 coast数学正文未改。完整reach/held独立于metric接受，不增科学前门。

首post source/schema见表和计划，input schema在其schema后加-input-v1，CLI --input/--input-sha256。新首入口helper为 geometry_20261116_request218_actual202_zero_linear_coast_closed_postsolve.py；它绑定实际新首owner/launcher/driver/policy/readers，保原子合同生成/必要清理状态。其独立外层schema为 request218-actual202-zero-linear-coast-closed-postsolve-v1，完成marker为 request218-zero-linear-coast-closed-postsolve-readback-complete-v1；原science/pipeline内部205名称有上节明确责任。

后两层post输入schema分别为：

- R496-current-C-zero-linear-same-far-resolution450-coast-block-geometry-v1-input-v1；
- R496-current-C-zero-linear-incremental-M-coast-block-geometry-v1-input-v1。

实际upstream_kind分别是 R496-zero-linear-same-far-resolution450 和 R496-zero-linear-incremental-M。post需first_shared_directory/resultSHA、upstream_launch_directory、job_deadline/SHA、geometry_directory、continuous_e_directory/resultSHA、computations、proof_directory、source_topic、out及namespace；必须来自真实新CP和实际首shared，不能从摘要恢复已删raw。

construction恰为cut_correction_width/cap_height/fixed_cap，后者完整markers名单。后级必须逐IEEE词复用首次actual construction，不能按新radial重选H。resources给全部五stage预算、free reserve、node heap和shutdown reserve；metric/reach/c_queries所有原键仍明确填写，c_queries仍11项。新方程/接受门未加入这些参数。

post的原C四metadata与两source-panel/index数据必须保到最后metric/provider结束。原原始far账本还须满足same/union后继的实际消费责任，不能以几何使用了四小JSON为由删去其他后继所需数据。

用途|首112 family|same-far112 family|新union M family
-|-|-|-
R496 evidence FAMILIES|original112|resolution112|incrementalM
R496 display FAMILIES|current112|resolution112|incrementalM
common material current family|R416-original-resolution|R441-current-resolution|R496-zero-linear-incremental-M

new material source同时登记 original-R437 和 actual202-R496 的实际首记录，后者严格绑定本新policy文件/SHA/schema。当前M使用真实新cut/saved/shared modules，不冒旧类身份。A与B分别按真实firstprocedure、shared、CP、target、十词、deadline和fullconstruction绑定。B不存在明确材料测量未付，不挡原native或独立held。

evidence CLI是measure/compare --input --input-sha256；readback --directory --result-sha256 --out。其schema为R496-fixed-target-zero-linear-incremental-M-coast-Bernstein-metric-evidence-v1，measure/compare各原schema后缀不变。common material的准确API evaluate_active_cell/encode_active_cell及完整逆/六jet原文不改。

display CLI --input --input-sha256；schema为R496-current-accurate-zero-linear-incremental-M-multitime-display-v1，input后缀-input。每个压缩/未压缩显示文件仍严格<5MB，真实未访/中断保留，多个t是显示样本。physical-angle-image不冒固定首q顶点对应。入口ORIGINS已同时核新首launcher schema/SHA及原205deadline；不能只改其中一个。

各reader/held保持原CLI。same/M held分别run --input --input-sha256及readback --directory --computations --out。frames是明确当前R496前缀；若某个 inherited event或inner mathematical schema仍含R452/R456/R464/R487，是源内格式/事件来源，不代表实际旧run。外层必须按完整实际schema/source/run消费，不只按帧字符串。

## 8. 统计流与原必要读回的确切范围

[Original interface specification, lines 207–217](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-16-current-C-three-level-zero-eliding-native-interface.md?plain=1#L207-L217).

## 9. 原门、生命周期与当前资源风险

新局部helper只在实际A与被用T有限时省零项；不合格原完整循环，保原root/RHS/J和所有native/fullDN门。原FD、全残差、当前H、finalJ/audit须仍实际支付；全338解析J不是新增前门。coast/accurate C域责任与native数字接受仍分清。

原18900秒science与2700秒规则/读回/关闭合同保持，所有上限由同原deadline裁剪。新generator/worker/logger/reader会有资源开销，未承诺速度；source准备不能重启BVP钟。原PID/PGID/session/startticks、quiet、未知组保raw和条件cleanup不变。

actual212的唯一读回负责人已报告：depth2采样完整，但首BVP启动自由空间11761553408 B低于原34359738368 B；far-accepted-panels约95028212980 B。R496没有解决这项存储问题，不降低32 GiB门，不把exit124冒timeout或数学拒，也不先删R456/R462后继还读的完整账本。未来218应引用R478正式结论及其实际scope；若另接独立已证明的账本生命周期修正，应给新真实来源，不静默混入本49视图。

raw cleanup只能在原科学停止、必要范围已读且owned子树静止后由原outer规则决定。source generator不删科学raw，统计helper不授权清理；新post的未完成也不能被completed flag掩盖。原源/输入/参数/预算/门与未来额外资源层须各自明示。

## 10. 未来218入口的待交接范围

本五件可先独立登记。未来218须另给完整request/workflow/owned runner/necessary composition，不得仅拿本计划名派发：

1. 保全部冻结216公开pin和旧三套生成合同；按原真实顺序生成旧33，再生成新49。
2. 分开public、historical generated、current generated集合，按文件实际并集计数，不把旧生成33或新49写成公共Git文件。
3. 在同一实际computations更新原205子合同的明确source fields和new native additions；数学、参数、reserve及原clock不静默更改。
4. 首新450后接真same-far，再真union M；每层自己fresh全门、五geometry/held、evidence/display消费真实新family。任一级未起/失败不填未来父。
5. 原七必要读回与新增source/statistics/层级必要读回维持90KB/70/quiet合同；当前raw何时可退须沿最后真实消费者，不由本静态证明放行。
6. 所有执行和科学算术仅公开Actions。本文形成过程只读取源文本、普通JSON及字节身份，没有本地科学、import、AST、compile、fixture或benchmark。

完整替换正文已经在77274B普通计划；不再把49展开源复制入Git。此接口不预填218 run、不声称改善运行速度或已达到题目的全域/全t/闭面完成标准。
