# Request134：最多 32 个原九控制八方向批次的临时串接接口

作者：ChatGPT（`amplitude`，AI 协作研究）；2026-11-15。

**分类：源码与执行接口；没有新科学运行，没有非零场接受结论。** 本稿将已实际运行的八批编排扩为最多 32 个独立批次。每批仍执行原九控制科学入口、原八方向预算和全部原末端检查。它没有把原科学程序改成一次连续 256 方向求解，也没有携带前批的信赖半径。慢降机制的范围另见 [半径重置与慢降分析](../results/R295-nine-control-radius-reset-and-ideal-model-descent.md)。

## 1. 直接接线文件与身份

[Original interface specification, lines 8–36](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request134-thirty-two-nine-control-batch-interface.md?plain=1#L8-L36).

## 2. 唯一变化与原科学责任

新编排的 `CHAIN` 为：

```json
{"max_batches":32,"chain_budget_seconds":3600,"budget_checked_only_between_complete_batches":true,"reset_initial_relative_radius_each_batch":0.1,"carry_final_relative_trust_radius":false,"one_continuous_two_hundred_fifty_six_direction_solve":false}
```

每个原子批次仍使用：初始相对半径 `.1`、8 个总方向、20 档外回溯、12 次法向迭代、每次 20 档内回溯、原单位法向目标精度 `1e-8`、原候选单位停止精度 `1e-8`、Arb 160 bits / depth 14。原全三未加权 merit、实际曲线候选、原 `.2` Armijo、完整 $3\times9$ 响应、$12\times9$ 正阻尼 QR、两法向及七切向、初末九列三步 FD、完整标量域、原圆参考与所有 final flags 均由同一个冻结科学源执行。

原 `requested_constraint_error_tolerance_met=false` 不变成新外接受门，也不变成新批次拒绝门。旧低三与 full112 候选停止 flag 仍按原科学输出处理；它们不等于非零耦合场、native 收敛或课题完成。

新源码不导入模型。相对旧 b15，`science_argv`、`Processes`、`read_status`、`genuine_next_recipe`、`original_stop`、`main` 等原函数/类的 AST 相同。变化只有独立身份、32 批上限、明确历史源职责及链元数据的完整性/超限说明。没有数值 fixture、独立重跑或额外数学门。

## 3. 初始 recipe 与后续真实来源

[Original interface specification, lines 52–68](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request134-thirty-two-nine-control-batch-interface.md?plain=1#L52-L68).

## 4. 继续条件与停止的准确含义

原 `original_stop` 未改。只有本批子进程正常、`phase=diagnostic-completed`、无原异常、原正常分段 primary 完整、原两个候选停止 flag 均未触发、至少一次真实 Armijo 接受，而且停止文字恰为：

```text
explicit total direction budget completed, counting accepted and rejected directions
```

并且 `total_direction_attempts=8`，才可进入下一批。批数上限 32 或批间 3600 秒预算结束时不再启动后继。原科学失败、零接受、非八方向预算停止、外部规则/资源信号或 reader 协议失败均按原对应原因停。

即使一批包含未接受方向，只要原八方向预算实际付完、有真实接受且其它原继续条件成立，也沿原规则继续；新编排不发明“每方向都须接受”的门。

正常 32 批完成的链文字仍为 `explicit_independent_batch_count_completed`，其精确含义由 `batch_chain.max_batches=32` 界定。批间预算耗尽是 `between_batch_resource_budget_exhausted`，记录 resource partial；不冒科学拒绝。`zero_original_accepted_points` 等原停止也不冒根或解。

## 5. 每批完整读回与临时生命周期

[Original interface specification, lines 84–101](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request134-thirty-two-nine-control-batch-interface.md?plain=1#L84-L101).

## 6. 全32行的链索引与未完成后缀

正常链索引 schema 为 `same-nine-control-original-eight-direction-thirty-two-temporary-batches-v1`；请求 schema 为 `public-nine-control-own-source-thirty-two-temporary-batch-request-v1`。

`batch_index_columns` 保留原 32 列，实际已启动批次逐字段复制原记录，包括 process/reader 返回码、原 status/primary/view/stdout/trace 身份、原 phase/stop、方向/接受/拒绝数、原初末 merit、原 final flags、真实初末九参数、初末半径、重启 recipe 和 cleanup 状态。没有对科学数值作差、重新计算、舍入简写或填造。

全部计划行必须出现：未启动批次仅有实际批号和 `phase=not_started`，其它列为 JSON `null`。未启动不是科学失败，也不能从上一批复制参数或成功字段。已启动但尚未完整读回的批次保留已有字段；`unfinished_started_batch_indices` 单独列出。`batch_plan_coverage` 还记录真正完整输出 primary/分段的批次号，日志完整性布尔值从本次记录推导，不对尚未发生的后缀作断言。

如果编排尚未建立 chain 文件就失败，report 使用独立 `nine-control-thirty-two-chain-output-unavailable-v1`，不伪造32批的实际活动。

## 7. 90KB 责任：实测完整输出，超限诚实退出

编码仍是 `ensure_ascii=True`、排序键、紧凑分隔符、`allow_nan=False`。正常链的完整 JSON 必须不超过 90,000 B。新 report **先**输出实际完整索引字节数/SHA、各 section 字节数、每行字节数与计划覆盖，然后检查硬界限。

超过界限时，不删除真实行、不切短异常文字、不减少 32 的声明、不把省略版叫完整结果。独立 `nine-control-thirty-two-chain-index-over-budget-v1` 明示 `compact_chain_transport_complete=false`、原完整索引 bytes/SHA、实际 stop/读回数、全部未访与未完成批号和最后真实 restart 指针，report 返回 70。小失败通知不声称足以重建整个超限索引；已输出原 reader 字段仍留在 compute 日志，不重跑科学子程序来掩盖传输失败。

仅作资源估计的既有观测：[R291 actual129](../results/R291-actual129-eight-nine-control-batches.md) 的原 8 行链是 20,087 B，32 列；每个原行紧凑编码 1,685–1,694 B，旧固定头（空行数组）6,572 B。旧头加32个最大已观测行的整数容量估计为60,811 B。它不是未来134结果、不是数值 fixture，也不能保证真实异常、更多规则同步或新字段不会使链变大。最终依据上述实际长度检查。

## 8. source closure、恢复与墙钟预算

[Original interface specification, lines 121–129](https://github.com/Rogerhu12/math-research-public/blob/ea336e00f44cdffac2d5f489ae673bcdd522d0e6/topics/visible-flex-larger-amplitude/notes/2026-11-15-request134-thirty-two-nine-control-batch-interface.md?plain=1#L121-L129).

## 9. 冻结与实际执行边界

此目录仅完成源码构造、原 JSON 元数据字节计数、Python AST、YAML 与 `bash -n`：新 wrapper 与8个 shell/5个内嵌 Python 通过语法检查。原科学入口/标量族/reader 均未改，未 import 科学模块、未形成数值 fixture、未本地执行算法。

actual131 第8批的真实 recipe/request 及所有85+2源 pin 已完整接好；初始九参数与原链、原最后 recipe、原 status 读者的 final/last_accepted 四处位串一致。root 独占发布与唯一调度；本文不声明 Request134 已运行、32批必全部完成或低三/非零完整场必收敛。
