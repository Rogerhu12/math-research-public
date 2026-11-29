# R87 M40：断线后撤销既有一次 RHS 恢复候补

## 实际状态

唯一工具会话 `37609` 在恢复时仍无法取得终态：`write_stdin` 返回 transport disconnected，并报告恢复等待 45 秒超时。没有得到该工具或其内部进程的退出码，不能登记为 join，也不能用新 PID 命名空间的进程列表替代。

普通盘上的最后持久门记录实际为 **2026-11-29 02:29:58.509599 UTC**，第 11 次观察。可用 RAM 为 1,289,146,368 B，低于原门 2,229,690,292 B；普通盘余量 18,661,900,288 B，高于原门 1,637,998,592 B。该记录明确 `allowed=false`、`numerical_child_started=false`、`actual_observer_invoked=false`。本次实际检查未见原 observer 目录、数值输出根或已通过启动门文件。

## 真实控制动作与证据边界

已按照原冻结 launcher 和 owner 的控制协议，写入绑定该唯一 observer 路径和 nonce 的 `terminate_owned_command` 请求，并 fsync。原 launcher 在循环起点及 exec 前检查它；原 owner 在 Popen 前再次检查它。这是对该待启动任务的明确撤销请求，未伪造旧工具终态或请求已被消费的回执。旧请求、原 command、来源和最后门的逐字快照全部保留。本次没有新起数值 owner。

原 command SHA 为 `1d54d014af9cc5e352a8c806ea6d369b1deb1132fe16360abf827ea9fe590175`，原 launcher SHA 为 `e977b84942046edc54929a90158b91252581577161bc9b8e76ac7ff9f4d20ec7`。新请求 SHA 为 `6b69134f55f3b47e710658e490b3bfc9e0b457bc5629afac7bcdd1cb08738658`。

## 原数值状态保留

完整迁移 CSR 的普通盘文件仍为 630,231,040 B，实际设备 65056、inode 524300；迁移回执 `20ea365e…` 和原旧 bin 退休回执 `95dcbab2…` 的小文件 SHA 不变。本次没有重新读取或计算这份完整矩阵。原 112 绑定中有 14 个 `/tmp` 输入引用当前不可读，其余可读绑定逐字一致；缺项须从已保存原件恢复，不重新求解或重建旧科学回执。

最高全门接受仍为 $\lambda=.128$。当前 $\lambda=.256$、$M=40$、1537 点仍未接受。本记录没有新的 RHS、Jacobian、QR、BVP、物理审计或数学失败结论。相邻 JSON 给出实际 command、原快照、控制请求、迁移和恢复观察的完整路径及哈希。
