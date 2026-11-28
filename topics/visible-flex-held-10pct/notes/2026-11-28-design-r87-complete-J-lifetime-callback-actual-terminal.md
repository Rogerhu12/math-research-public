# R87：完整偏导与 CSR 已实算，外层记录回调出现同名参数错误

本条续 [真实启动记录](2026-11-28-design-r87-complete-J-lifetime-actual-start.md)，保留其原历史。唯一 **TTY 88776** 于 **2026-11-28 21:11:11.897372 UTC**由原 owner 真实 join；实际时长 **150.92375805600022 s**，子进程与工具返回码均为 **0**，remaining live members 为 **0**。原 portable 捕获了工程异常，所以退出 0 **不表示求解成功**：真实 `run.json` 的 `solver_success=false`，错误为

```
TypeError("main.<locals>.event() got multiple values for argument 'kind'")
```

## 本次实际到达的阶段

原初域通过返回，随后同一 `97ec…` 完整未接受状态的新 pre-J checkpoint 已保存，SHA 与原输入完全相同。完整 Jacobian 资源门真实通过。

两组完整 node/midpoint 偏导均实际形成：**297 个原批次、2369 个径向列、237146376 bytes 完整偏导张量**；四个原数组均按实际引用寿命释放。没有删列、删节点或更改原 batch8。

完整 CSR 的内部装配与原字节摘要也实际完成：**114977×114977**，**25984802** 个完整存储项，backing **312283136 bytes**；74 块覆盖全部 **1184** 个区间，完整端点行及原中点参数列原地更新均保留。内部 assembly 用时 **9.8794549560007 s**，生成的完整原数组摘要为：

| 数组 | SHA-256 |
|---|---|
| data | `3e0258a5fa4151a30deae8bbcf0a202c21d467c3aeb37aca65978666ace4465c` |
| indices | `860832b2bdb1a1e105c54a95faa4595e661c6d53ede6d2d0433c02bcb082984a` |
| indptr | `daea67b0285bf1820d88c0641e4f43dde9186bb07bfcc452c009eb91b048ab85` |

这些是实际内部完成回执，不是一个已返回的 Newton 方向或已接受 BVP。

## 错误位置与已清理的存储

冻结预算入口 `3fa5…` 的外层 `assembly_return(row)` 先保存完整 row，随后调用 `event(path, 'complete_CSR_assembly_return', **row)`。生产方 row 自带描述字段 `kind`，与 event 的第二个形式参数 `kind` 重名，因此只在外层记录回调处抛出上述异常。

原 assembler 的 except 路径已删除这一 CSR backing；没有可供下次复用的完成矩阵。原 owner 真实 join 后，新 launcher 的实际 `remaining_live_members` 条件正常执行三类存储清理，未删除科学状态或检查点。QR 构造、线性方向、Newton 接受步、raw、外层 RMS 和 metric 均未返回。

## 范围与后继

真实进程最终峰值为 **444320 KiB**。本次实际经过完整偏导与 CSR 装配，没有发生 −9；不能把这个结果倒推为旧 −9 的 OOM 归因或任何容器限额。两处死数组释放、原全量分批及原门在本次大系统入口均已执行，但这仍不是整 BVP 接受。

后继只以独立新入口把局部 event 形式参数改名为 `event_name`，保留全部原 producer row 字段（包括 `kind`）、原算术、所有权与验收门，并用此次真实 row 轻量回放原 callback。不会重跑 17 节点 Jacobian 或 43 项核心核验。由于旧 CSR 已被异常路径删除，下次仍从同一未接受的完整 `97ec…` 状态续原方程；最高真接受锚仍为 $\lambda=.128/M24$。

相邻 [小 JSON](2026-11-28-design-r87-complete-J-lifetime-callback-actual-terminal.json) 绑定实际 run/traceback、完整内部 CSR 回执、原偏导及生命周期统计、真实 join/cleanup、来源与输入身份。没有将此工程异常登记为数学排除。
