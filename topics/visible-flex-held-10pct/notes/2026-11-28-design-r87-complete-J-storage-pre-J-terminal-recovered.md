# R87：首次 Jacobian 前终态的断线后小回执恢复

这是根据本会话**已经返回的实际工具回执**重写的小记录，没有重新执行数值求解。原 38,086 bytes JSON 已真实写入并取得 SHA-256 `597e4d9da49d5b7ace41f1d1331d9cdcb5b55248a310e4569d13c2bec3a10251`，但其正文在执行环境不可用后无法逐字取回；相邻 [recovered JSON](2026-11-28-design-r87-complete-J-storage-pre-J-terminal-recovered.json) 是独立转录，绝不冒称原 JSON 字节。原 Markdown 的全部 UTF-8 文本已精确恢复，SHA 与断线前回执一致：`c941cefcaeff3c859b59f8166787a0346c4f50b1b00f0ed543be03b88df67f88`。

## 真正的终态

会话 `1310` 的唯一数值子进程于 **20:27:04.295585 UTC** 启动，**20:27:35.449486 UTC** 由原 owner 真实 wait/join；实际子返回码 **−9**，工具返回 `247`，时长 **31.15641181800129 s**。原 owner 实录 `remaining_live_members=0`，没有发送控制信号。当前没有据此会话继续运行的 BVP。

输入仍是 $\lambda=.256/M32$ 的完整 **1185×97** 状态与 **32** 参数，SHA `97ec9d07c25d18cd7da7dbade7d5f0902fc1c48b3bbad2ee5b22abe432ed4279`。原 RMS $2\times10^{-7}$、物理 BC $2\times10^{-9}$、metric $10^{-6}$ 和全模式/原域门均未变。该场本来就是未接受初猜，最高真正接受锚仍为 $\lambda=.128/M24$。

本次只有 `initial_domain_pass` 真返回，用时 **25.971218366999892 s**，全部 1185 原节点的最大 RHS 为 **14.666811191160877**。没有新的 pre-J checkpoint、完整偏导张量目录、CSR 完成返回、QR factor start、Newton 方向、raw、外层 RMS 或 metric。三个 owned backing 根实际均不存在。**完整 Jacobian 存储分支尚未进入，本次不能判断它成功或失败，也没有完成 CSR 可复用。**

## 资源与清理事实

joined-child 峰值为 **517388 KiB**；原采样最大 RSS 字段为 **416317440 bytes**。约 10.18 s 的 HWM 已到终态峰值，随后几次 RSS 约 **227.6 MB**；不能据此声称初域结束后又观察到内存增长。

首尾实际 cgroup 文本为 `0::/`，没有可读的 cgroup memory 数值/事件，AS、DATA、RSS rlimit 为 unlimited。不可读不证明容器无限；**−9 的原因未知，峰值不能当作已证明的 512 MiB 限额或 OOM 证据。**

已冻 launcher 误查 `remaining`，而原 owner 的真实字段是 `remaining_live_members`，所以最终 cleanup 字典为空。本次没有任何 backing 根，故未留下此类存储。后继独立入口应修该字段；仅该修复不足以支持同布局重试。

原完整 RHS 与首次 collocation RHS 本来已按 8 个径向节点分批。下一准备分支针对材料核心中两个已死大数组的生存期，并记录原 RHS/BC 调用前后资源、归还已释放的 allocator 页；不会删除任何状态或改变方程。相关准备源码在执行环境不可用期间没有编译或运行，本回执不预告其成功。
