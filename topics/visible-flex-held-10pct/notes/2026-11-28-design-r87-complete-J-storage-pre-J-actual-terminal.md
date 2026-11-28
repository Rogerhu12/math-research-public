# R87：完整 Jacobian 存储入口在首次 Jacobian 前的真实工程终态

本条记录 [真实启动](2026-11-28-design-r87-complete-J-storage-actual-start.md) 的后续终态。它不回写启动记录，也不把尚未进入的完整 Jacobian 存储分支判为成功或失败。

## 实际返回

唯一数值进程于 **2026-11-28 20:27:04.295585 UTC** 启动，原 owner 于 **20:27:35.449486 UTC** 真实 wait/join，子返回码为 **−9**，工具会话 `1310` 返回 `247`，实际时长 **31.15641181800129 s**。原 owner 确认 `remaining_live_members=0`，未向该会话发送控制信号。

本次仍从 $\lambda=0.256$、$M=32$ 的同一 **1185 节点、97 状态分量、32 参数**完整未接受状态续算。输入 SHA-256 为

`97ec9d07c25d18cd7da7dbade7d5f0902fc1c48b3bbad2ee5b22abe432ed4279`。

原 RMS 容差 $2\times10^{-7}$、物理 BC 门 $2\times10^{-9}$、度量门 $10^{-6}$、最大 6000 节点、完整模式及所有原域门均未放宽。最高真正接受的锚仍为 $\lambda=0.128/M24$。

## 真正已执行与尚未执行

原数值日志只有一条 `initial_domain_pass`，用时 **25.971218366999892 s**，遍历全部 1185 个原节点，最大 RHS 为 **14.666811191160877**。该入口域通过不是 BVP 接受。

终态文件核查未见新的 `latest-unaccepted-nodal-checkpoint.json`、pre-J 资源观测、完整偏导张量目录、完整 CSR 目录或 QR 因子目录。没有 `complete_CSR_assembly_return`、`factor_start`、新的 Newton 方向、接受步、raw、外层 RMS 或 metric 返回。因此本次没有可复用的完成 Jacobian，原 `97ec…` 完整输入保持不变。

## 资源证据的边界

真实 joined-child 峰值为 **517388 KiB**；owner 的离散进程 RSS 采样最大为 **416317440 bytes**。详细采样和首尾 limits 在相邻 JSON 中原样绑定。HWM 在约 10.18 s 的采样中已达到终态峰值，之后若干采样的 RSS 为约 227.6 MB；这些数据不能证明初域返回之后发生了第二次内存增长。

实际 `/proc` 的 cgroup 字符串为 `0::/`，未读到实际 cgroup 挂载。`memory.max/high/current/peak/events` 等文件在首尾均不可读；AS、DATA、RSS 的 rlimit 文本为 unlimited。这不证明容器内存无限，也不提供本次 OOM 的归因。**−9 的原因仍未知，517388 KiB 不是已证明的内存限额。**

## 已识别的 owner 后处理字段问题

已冻结轻量 launcher 的 cleanup 条件读了不存在的 `remaining` 字段；原 owner 实际返回 `remaining_live_members`。因此本次 gate 最终记录中的 backing cleanup 字典为空。不过三个 backing 根实际均未创建，既无残留 backing，也无可保留的完整 CSR。后继须用独立新版本修正该字段；仅这个修复不足以作为重复启动相同 BVP 的理由。

后续针对初始化中完整材料核心计算的实际数组生存期做窄修改。原入口和 collocation 内 RHS 已按 8 个径向节点分块，不存在误把全部 1185 节点作一次 RHS 的证据。完整方程、状态、输入和科学门继续保留。

## 来源

相邻 [小 JSON](2026-11-28-design-r87-complete-J-storage-pre-J-actual-terminal.json) 记录完整实际 argv、50 个原 source/input SHA、首尾 owner 回执、limits、采样、原数值事件、未出现的各阶段路径与原输入身份。命令记录 SHA 为 `bda6fd2fc3cb9b815cc7793dcc9cccff808b03c8fddb23d36e1e25383c796edf`；真实 owner terminal SHA 为 `2e4aebcfc206197b1242b27fcec548245768b7f9151942fae00b1314e3645cbb`。这是工程终态记录，不登记新数学排除或已证明结果。
