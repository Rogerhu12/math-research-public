# 原完整 CSR 事件参数修复后的实际启动

这是新的实际启动记录，不是 BVP 接受或新的数学前沿。2026-11-28 21:22:06.732392 UTC，唯一 TTY `66643` 真正启动同 $\lambda=.256$、$M=32$ 的原完整求解；最高已接受设计仍为 $\lambda=.128$。

## 输入、改动与来源

继续使用完整未接受检查点 `97ec9d07c25d18cd7da7dbade7d5f0902fc1c48b3bbad2ee5b22abe432ed4279`，保留 1185 个节点、97 个状态分量、32 个参数及原尺度。此前已经完成的完整 lift 与两次 Newton 步没有重做。上一 TTY 88776 已真实 join，其完整 CSR 在记录回调的 `kind` 参数冲突后被原异常路径删除，故不存在可直接复用的该次 CSR。

本次新增入口仅把原预算函数中日志 helper 的形参 `kind` 及其唯一读取改为 `event_name`，保留原 producer 行全部字段（包括 `kind`）。原 3fa 文件、原模型与原所有公式、RHS/Jacobian 批次、边界、网格和接受门均未改。真实 metadata callback 核已完成，见 `2026-11-28-design-r87-full-CSR-callback-metadata-fix-actual.json`；该检查没有调用新的物理 RHS、Jacobian 或 QR。

新独立入口 SHA-256 为 `b231215d60dacc791ea0be3b340569ca45ce7f903897c860efa1b5621e272c5a`；实际命令记录 SHA-256 为 `80a0e745c4a84721482a4729fd2f345808c300ee719a47c97265259c15506794`。启动器实际核对全部 55 个源和输入绑定，完整命令及其来源列于相邻 JSON。

## 实际资源门与原数学门

启动前实测可用内存为 5,227,204,608 bytes，原要求为 1,867,210,752 bytes；实际磁盘余量为 1,661,562,880 bytes，要求为 879,505,408 bytes。两门实际通过才启动。后继每个真实完整 Jacobian 仍重新核实际资源、当前网格和动态输出预算；128 MiB 磁盘余量是已明示的工程策略，512 MiB 外部内存余量保留，逻辑 mapped bytes 不作可用 RSS 信用。

原 RMS 门为 $2\times10^{-7}$，物理 BC 门为 $2\times10^{-9}$，原度量门为 $10^{-6}$。全部未知、完整 partial/CSR/QR、完整残差和后继审计保持原样。本记录只确认真实启动；收敛、失败和终态清理将在独立记录中报告。

实际输出目录为 `/workspace/scratch/7c4e33ee17de/held10-design-work/R87-strict-lambda256-M32-event-complete-J-recovery-20261128`。观察者的 leader PID/SID/PGID 只属于该 owner 自己的命名空间，不用于其他会话的控制动作。启动后没有并行第二个设计 BVP。
