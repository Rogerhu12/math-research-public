# M48 端口被原角向分辨率检查拒绝

真实 TTY 1746 于 2026-11-29 03:20:26.563222 UTC 完成：工具与 owner 均返回 1，原 session 剩余成员为 0，没有发出终止信号。完整运行 78.949522317 秒，已回收子进程最大 RSS 为 216164 KiB。

准备该次配置时仅把模式数改为 48，漏掉了原控制器的倍增规则。原 worker 明确要求 $N>4M\,\mathrm{spacing}$；实际 $512\le4\cdot48\cdot3=576$，因此在 ready 之前抛出 `invalid momentum engine options`。没有端口返回，没有新前缀 BVP 或完整配点 Jacobian，也没有数学失败或已证 OOM。

后继使用独立目录，按原 `while quadrature <= 4*modes*spacing: quadrature *= 2` 规则选择 1024。所有物理参数、RK 步数、原模式及原检查保持不变。原失败配置、执行记录与 stderr 均保留。最高完整接受点仍为 λ=.128。

对应 JSON 仅保存实际终态标量与原件引用、SHA；没有嵌入数值数组。
