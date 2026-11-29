# 普通盘 M40 恢复在首 Jacobian 前的实际工程终态

唯一原数值 owner 72886 于 `2026-11-29T02:05:28.195385+00:00` 真 join，内部 child 返回 `-9`、工具 `a9ca57` 返回 247，剩余 owned 成员为 0，owner 没有发送终止信号。原因仍未知；本条不将其归为 OOM 或数学失败。最高完整接受点仍为 $\lambda=.128$。

## 已付与未到的边界

这次从完整 1537 节点、$M=40$、$\lambda=.256$ 状态恢复。原 `initial_domain_pass` 实际返回，`max_rhs=14.668825252089963`，原入口累计约 91.216419 秒。首完整 RHS 调用跨全部1537节点，约65.864秒后返回；最后真实事件为第二次完整 RHS 开始，尚未有新 pre-J 检查点。

没有创建 full-partial、完整 CSR 或 factor 存储目录，尚未到迁移 reader 的首同点矩阵重新核验，更未到 QR 或 Newton 步。因此不能把本次终止叫作新 reader、普通盘存储或 QR 的失败。完整 ext4 矩阵、原 f953/9cfe 状态与全部原证据保留；没有重复生成已经付过的矩阵。

kernel 观测的整个 child 峰值为 208676 KiB，最大采样 RSS 为 213704704 字节。首 RHS 前的 MemAvailable 为2,438,582,272字节，第二次开始时为1,127,436,288字节；那时自身 RSS 为123,195,392字节。这个共享可用量下降是实际观察，不足以证明终止原因。实际 cgroup memory 文件不可读，不能凭主机 MemAvailable、限额不可读或 `-9` 推断 OOM；已读 rlimits 的 CPU/AS/data/RSS 为 unlimited 也不代表不存在其他限制。

原 owner 源没有按执行时长或 RAM 阈值自动杀进程的分支；本次实际 cleanup `signals=[]`。源与起动记录保持原字节，当前没有另启同布局数值重试。

## 独立保留的元数据阳性

原 initial 真返回后，已安装的零求值 observer 取得了实际 core 的 binary GL12 字面规则、完整参数及来源绑定。该捕获不重建 core，不新增积分/场/RHS/J 调用，也不意味着 BVP 接受。完整科学数值仍仅由 scratch 引用保存，公开小记录不嵌科学数组。

[实际终态、完整引用及原 phase 标量](2026-11-29-design-r87-M40-relocated-ext4-before-J-terminal.json) 与此前 actual-start 历史分开保存。
