# 完整 CSR 的实际普通盘迁移与旧临时副本退休

本条只登记执行存储和已观测的进程生命周期。最高完整接受点仍为 $\lambda=.128$；当前 $\lambda=.256$、$M=40$ 的 1537 节点状态仍未接受，没有新增数学验收结论。

## 已执行的顺序

1. 唯一轻量候补 41928 通过绑定 nonce 的原终止请求实际取消；工具 `d6e5d2` 返回 4，回执明确从未启动数值 child 或 observer。没有以命名空间扫描代替真实 join。
2. 62012 在原 owned observer 下执行完整文件复制，工具 `608e6d` 真返回 0。原 owner 于 `2026-11-29T01:53:58.955452+00:00` 真 join 0，剩余成员为 0。复制耗时 12.192791560 秒，owner 耗时 12.843709942 秒，实际 kernel 峰值为 28784 KiB。
3. 源文件完整 630231040 字节均保留，包括原 padding 和未使用容量。独立新文件先真实预分配，再复制、fsync、完整重读核 SHA；两文件均为 `2598148ac38daa598a2257016d0b0a35786117ee91b65a8df30ef224bb42a873`。有效 postprune 的 data、indices、indptr 三项 SHA 也实际通过。原 candidate、layout 和 owner 没有改写或重贴来源。
4. 新普通盘 reader 的真实 metadata prepare（92950，`9e905c`）返回 0。它核完整小状态、来源和布局合同，没有重新求物理 Jacobian，也没有创建新数值根。
5. 69695 在上述真实 join、完整复制、metadata prepare 及原文件 inode/device/size/mtime 身份均成立后，于 `2026-11-29T02:01:52.851494+00:00` 只删除原 `/tmp` 中那一个临时 `all-arrays.bin`。工具 `14138f` 返回 0。所有原小证据、完整节点状态和新普通盘副本均保留；没有递归删除目录。

## 来源与范围

新的执行位置是本会话独占、已有 owner 的普通 ext4 路径 `/workspace/library-files/held10-execution-7c4e33ee17de-20261129`。这只是临时执行存储，不是 Library 文件身份、Git/Release 科学数组发布或接受场。复制 helper 不做矩阵算术；退休 helper 不打开矩阵数据。

下一真实 first-J 仍须在原完整节点与资源门后，按同一完整状态重新核新位置有效三数组、零元素/排序/shape 和历史 postprune 身份。文件复制通过本身不把原 `safe_for_reuse=false` 候选改成已验证数值输入。随后所有原 QR、残差、RMS、BC、metric 与域门保持。

[实际小记录及全部引用](2026-11-29-design-r87-M40-complete-CSR-ext4-relocation-observed.json) 保留两原 helper SHA、真实命令、复制/退休/metadata 回执、源和目标 inode 身份、完整文件 SHA 及有效三数组 SHA。普通盘和 RAM 的观测值不被当成未来保证；没有用逻辑文件大小或旧 mincore 快照抵扣 RAM。
