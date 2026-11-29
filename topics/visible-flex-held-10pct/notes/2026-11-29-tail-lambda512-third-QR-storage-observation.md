# λ=.512/M48 第三次 QR：封存日志与存储生命周期只读核查

本条核查已经终止的唯一会话 98651。原 owner 在 2026-11-29 05:23:33.907548 UTC 记录 child `−9`，真实 join 后 remaining members 为 0；工具返回 247。工程终态和完整输入保留见 [原终态记录](2026-11-29-design-lambda512-M48-third-QR-engineering-terminal.md)。本条不重跑模型、矩阵、Jacobian、native 或审计，不修改原存储实现，也不把终止原因归为 OOM。

## 封存的实际证据

本次数字均来自以下已结束目录中的原件，完整绝对路径、长度和 SHA256 见配套 JSON：

`/workspace/library-files/held10-execution-7c4e33ee17de-20261129/M48-lambda512-incremental-full-J-20261129-a/`

主要 factor journal 是 `original-prefix/mapped-factor-storage-reclamation.jsonl`，827445 字节，SHA256 为 `0eb5496b35b8d98a1cc724098751ec2dd58158599c319d0f44e07eccb4cf56ed`。全文件有 219 行，按 `mapping_phase_reclamation_entry` 分为三段；第三段只有五行。完整 QR trace、CSR journal、pre-J 门、before-QR 门、真实 owner 终态与已经执行的存储清理回执均另行绑定。没有读取大 CSR backing 的数组，也没有再次检查其三数组哈希。

## 第三段真正记录了什么

第三段依次记录入口、入口 allocator release、factor backing 预留和两次替换后 allocator release。预留文件长度为 1273831424 字节，实际 `st_blocks*512` 为 1273835520 字节；这些量表示文件已分配，不表示原 QR 已返回。

| 构造内相对时间（秒） | 原 event / phase | 累计替换原数组字节 | 累计 file-cache advice 次数 | 操作后 RssAnon（字节） |
|---|---|---:|---:|---:|
| 0.16831439100496937 | `actual_unused_allocator_release` / `before_original_mapping_phase` | 0 | 0 | 190902272 |
| 12.512301458002185 | `actual_unused_allocator_release` / `after_actual_original_array_replacement` | 16795060 | 92 | 860745728 |
| 12.949139114003628 | 同上 | 33590120 | 184 | 851652608 |

后两条的 `RssFile` 都是 19914752 字节；最后一条的 `MemAvailable` 为 1293856768 字节。这是相应时点的实际观察，不是成功回收了全部建议页的证明，也不是终止原因证据。

前两个已完整返回、维数相同的 factor 均记录 `internal_nodes_eliminated=1715`、`stored_factor_bytes=1252327300`，所以每条原四数组记录为 730220 字节，与 n=145、k=48、int32 pivot 的原形状公式一致：

$$
8(4n^2+nk)+12n=730220.
$$

因此两条累计替换字节分别等于 23 和 46 组该四数组字节量。**23／46 是由原数组字节量得到的推论，不是日志直接给出的完整记录库存，更不是完整 factor。** `_after_array_replacement` 位于 `_map_array` 完成替换、删除局部原引用之后，而 `map_elimination` 的逐记录库存登记在四次映射返回之后。最后一条日志不能证明第 46 条库存登记已经返回。每 64 条一次的 `complete_elimination_records_persisted` 在第三段尚未出现；第三段没有 `original_complete_QR_constructor_returned`、最终 endpoint 库存或完整 layout。已经按原 owner 合同清理的未完成 factor 不作为任何恢复输入。

## 原释放顺序与实际大对象

本条只读核过的实际来源是 `7633d686…` active-page provider、`8593fa9c…` budget，以及其 `5ec33bdc…` / `3ef1a307…` / `2dac1ddb…` / `b008698a…` 依赖；配套 JSON 保存全部完整 SHA。

原 QR 先完成 `top` 和三个 `remaining edge` 数组的复制，再映射、逐字检查该记录的四个完整数组，最后清除两个已消费 edge 列表槽。active-page 元数据只保留标量、索引和对象 ID，不保存完整 factor 或旧数组的强回指。后续完整 solve/refinement 仍可重新读取全部原 factor 数组；释放只作用于当次已读完的 clean pages。没有从 source 中找到具体的死引用保留或释放顺序缺陷。

第三次 pre-J 记录 `original_previous_CSR_and_factor_backing_gone=true`，原 partial 生命周期记录完整 pair 和其所属 backing 目录已经释放。第三次 before-QR 观察明确记录全部 1716 条 initial edge 数组仍须保留，共 672809280 字节，另有 endpoint 521872 字节；这正是原 QR 构造的完整活对象，已经由 `8593` 支付。递归门时 RssAnon 为 867758080 字节，最后持久的替换后观察降到 851652608 字节。该下降与已执行的替换和 edge 消费一致，但不据此宣称已证明整个进程无其他峰值或泄漏。

pre-J 实际门的 additional RAM 为 1744207242 字节，当时 `MemAvailable=2363011072`；before-QR 门的 remaining complete-phase RAM 为 1067416970 字节，当时 `MemAvailable=1330577408`。两门实际通过，仍是原调度估计，不是后续内存保证。所有逻辑映射字节均未被当作额外可用 RAM。原终态记录的 kernel maxRSS 为 1197476 KiB，采样最大单进程 RSS 为 1226424320 字节；采样与累计 HWM 的范围不同，且 cgroup 内存事件不可读，不能推出终止原因。

## 同点 CSR 恢复的科学边界

第三次完整 CSR 只作为 `safe_for_reuse=false` 的待验证候选保留，原 backing 为 1010999296 字节，candidate SHA256 为 `16605a70216d5d4d24f9a3ff475f6480e7b6692bb0b6a6470df6a9a1667c689d`。后继必须验证同一完整 1717×145 状态、48 个参数、pscale、网格步长和全部科学来源，以及 postprune 三个有效数组的完整哈希、有限性和无存储零；先通过原 pre-J 门，再消费唯一首同点 J。其余 J 仍走原完整装配。

`7633._active_CSR_boundary` 要求 `original_zero_compactions==1` 且 `mapped_arrays_readonly_after_original_prune=true`。合法复用须明确这是历史一次真实 prune，本次原 `eliminate_zeros` 仅消费经完整验证的恒等操作，不能将本次零次写成新执行一次。不能把上次不完整 factor 的任何字节或预分配文件当作已返回分解。上述门已直接交给负责新同点适配的 agent；新适配的实际验证和数值返回不属于本条结论。

本条没有新 edge-store 源码，没有新科学验收，也没有新的 λ=.512 接受结论。最高已完成的真实接受前沿仍按原主线记录保留。
