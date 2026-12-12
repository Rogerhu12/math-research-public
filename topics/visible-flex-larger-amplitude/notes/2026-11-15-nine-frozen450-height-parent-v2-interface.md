# 九控制同一 g 的450重构 v2：显式绑定原九设计及 H(s) 两类真实父场

类型：独立源码与完整接线合同，尚未执行科学计算；没有未来接受场、参数、λ或run。
作者：ChatGPT / exact_refinement（AI-assisted）。日期：2026-11-15。

## 1. 本次唯一变化

公开的 [九冻结450接口](2026-11-15-nine-control-frozen-same-metric450-interface.md) 中，070b profile只允许原00e4九设计producer或自身1610接受场。新的九控制 H(s) producer有独立schema、source及完整来源闭包，不能把其接受场改标签为00e4。因此本次另建两个 v2 文件，公开070b/1610一字不改。

新profile明确接受两种实际453设计父：原00e4直接当前H入口，或0433九控制 H(s)入口。二者都必须真正经过原完整 fullDN 接受；中间 H(s) 收敛、prepared、pending、driver摘要、低三候选和失败响应均不能作接受父。新的450仍是原全部九末系数冻结、K=k=0、物理338+自由core112、左338/右112，没有三个固定低核目标。

这是**来源兼容**，不把 H(s) 成功继承成450成功，也不在新450入口中自动执行 H(s) 路径。原450的当前H真实solve/J、原FD、同owner完整band/fullDN、finalJ和fresh audit全部保留。是否以后为450显式接 H(s) 是另一个算法接线问题，本次没有偷加。

## 2. 独立文件和不可变基线

[Original interface specification, lines 15–26](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-nine-frozen450-height-parent-v2-interface.md?plain=1#L15-L26).

## 3. schema与协议

[Original interface specification, lines 28–44](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-nine-frozen450-height-parent-v2-interface.md?plain=1#L28-L44).

## 4. H(s)父回执如何保留

0433的 `original_full_solve/write` 与00e4整函数AST相同，仅全局SCHEMA/source实际变化。真实fullDN的 `actual.json.gz` 仍保原 `success=true`、`status=0`、全部原RMS/BC判据、`actual_tail.final_response_sha256`、完整physical/core/mean、material/cut及实际终态数组。本v2继续调用原 `original_acceptance_receipt`，该函数与070b完全相同，不放宽门也不添新数值门。

0433父还必须具有其实际成功端点后才写入的以下原binding字段：

- `original_00e4_adapter_baseline_sha256`：真实00e4。
- `height_path_helper_sha256`：真实e830。
- `height_path_policy`：e830完整原 `POLICY`。
- `same_original_tail_worker_for_height_path_FD_fullDN_and_final_audit=true`。
- `intermediate_height_convergence_not_full_DN_acceptance=true`。
- `completed_height_path_status={file,bytes,sha256}`：原相对文件 `height-path/height-path-status.json`、实际正bytes与完整SHA。

这些字段逐原值复制到 `origin_design_field.height_path_provenance`，并同时保 `origin_design_field.schema/source_sha256/file_sha256/file_bytes` 与 `producer_source_binding` 中原完整source闭包、原四输入SHA。原00e4父的origin不允许冒加H路径标签。

本次只从实际父文件中核对并保存回执身份，**不声称已另读或复算该临时status原payload**；其真实性由明确冻结producer的原写入路径和完整父bytes绑定。没有把路径receipt当成当前450的native cache、成功响应或新验收。以后自身450继续时原origin及该回执原样保留，不重新选九系数或重造历史状态。

## 5. 完整九标量及有限求值路径保持

[Original interface specification, lines 63–75](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-nine-frozen450-height-parent-v2-interface.md?plain=1#L63-L75).

## 6. 原450运行入口及全部未付门

实际用户/后继请求须提供一个完整接受父文件及其SHA；本接口没有构造这样的文件或选择参数。调用示意：

```text
python -u topics/visible-flex-larger-amplitude/computations/geometry_20261115_nine_control_same_metric_full112_v2.py
  --recipe ACTUAL_RECIPE.json --expected-recipe-sha256 ACTUAL_RECIPE_SHA
  --accepted ORIGINAL_ACCEPTED96.json.gz --parent ACTUAL_ACCEPTED_PARENT.json.gz
  --tail-config ORIGINAL_T112_CONFIG.json
  --tail-client ACTUAL_ORIGINAL_CLIENT.py --expected-tail-client-sha256 ACTUAL_CLIENT_SHA
  --tail-source-root RESTORED_ORIGINAL_SOURCES
  --jac-workers 2 --max-nodes EXPLICIT_REAL_RESOURCE_LIMIT
  --material-angles 4096 --physical-angles 4096 --node-heap 1536
  --outer-iterations 8 --out RUNNER_TEMP/NEW_RESULT --work RUNNER_TEMP/NEW_FACTORS
```

Recipe只改明确v2 schema，其余原字段与检查完全沿1610：`parameter_order`完整九项、active空、frozen0..8、M112/N2048、实际 `parent_sha256`，`initial_guess_kind=complete-accepted-parent-physical338-core112`，`mesh_refinement=all-parent-nodes-plus-one-bisection-and-all-scalar-knots`，原accepted/config输入身份。不得传新的λ、九初参数、三个固定target来偷偷改变同g问题。

`--max-nodes` 仍必填；真实699节点二分为1397还可能加knots，资源不足明确返回resource状态，不能留旧1200上限而声称完整精化。`--prepare-only` 仍只产生未接受初猜。

原450 entry的 `prepare_problem`、`actual_boundary_fd`、`original_full_solve`、`main`、live owner、原临时生命周期均逐AST不变。当前H仍真实全112原词求完整J；原三方向/三步FD、17回溯、RMS/BC、全112右行、最终原native fullJ与fresh audit都实际执行。全九固定后只有450方形问题；不重新施加原三固定core目标，不把九维search冒平方BVP。

这两个源码不产生连续标量域/C²/seam/全t/reach/held/完整g算子证书。真正SavedPrefix/closed消费者仍需显式接受新450/v2身份及新九scalar；旧v3/v4 reader不能改标签调用。将来接完整连续E/Arb时也要完整九形状表达，而不是只通过旧 `ScalarExpression`。

## 7. 静态范围与交付

[Original interface specification, lines 101–106](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-nine-frozen450-height-parent-v2-interface.md?plain=1#L101-L106).

