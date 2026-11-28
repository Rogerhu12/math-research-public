# M40 完整升模前的自动端口启动实际失败

## 原输入保持，失败发生在端口准备

本次来源是原严格 $\lambda=.256,M=32$ 的真正收敛场，原 RMS 为 $1.9939392853265362\times10^{-7}$，但 metric 为 $1.285293759938772\times10^{-6}>10^{-6}$。完整 raw `cadad1a16…`、physical `b1c79a370…` 与全部 1347 个节点保留，它始终只是尚未接受的初猜来源。最高真正接受的 $\lambda$ 仍为 $.128$。

独立 `lift_converged_metric_seed.py` 先核来源/严格径向与物理边界门，要求真实完整 physical 文件，再委托原完整升模 main；计划仅把原有限六 jet 检查批次 16 改为 2、在首 core 前装已经逐项验证的两处死数组释放。原 $h(s)(I_{new}-\operatorname{embed}I_{old})$ 完整补偿、全部节点/状态/物理参数和原有限六 jet 样本及阈值均保留。这个程序输出的角色仍是 `accepted_bvp=False` 的初猜。

但这一次没有走到 core、完整升模检查、初猜输出或 prefix Jacobian。未显式给 `--port` 时，原 `prepare_lifted_mode_restart.py` 自动把 source run 的 `--source-topic`（`multistage-source`）传给原端口 exporter。其 worker 在给出 ready/linear port 之前先结束，Python 得到 `Weighted stage-tail initialization failed`，上层得到 `CalledProcessError`。

## 真正进程终态

TTY `20126` 于 `22:15:28.490569 UTC` 实际启动；原 owner 于 `22:18:05.465700 UTC` 真正 join，数值 leader 返回 1，剩余后代数为 0，信号列表为空。实际 joined children 峰 RSS 为 5,754,412 KiB，最大采样单进程 RSS 为 5,888,008,192 字节，超过准备时 900 MiB 的工作集预估。后来尝试发送 Control-C 时工具已经返回这份已结束结果，所以不能把终态称为人工终止。Node 本身的确切退出码没有被此旧 client 保存，也没有可读的 cgroup OOM 计数证据；这里不归因为 OOM。

`linear-port.json`、`initial.npz` 均没有输出。原 source/raw/physical 没有更改，没有新的数学失败或 accepted 结果。

## 已读到的实际来源差异及续接

两树的原 stage-port worker SHA 同为 `41a3fc113a8565dc2382966ed0dd299532a0510bee279552fb191aca3cb99f45`，subdivision 源也相同。实际 `shared-source` 的 stage-core 已有同一个固定 DN 内按 $\mu$ 缓存 engine 的 Map；stage-split 另有 Set，避免对同一已共享 engine 重复替换。`multistage-source` 对应源则逐段分配完整 engine。shared client 的差异是 stderr/退出记录。完整逐文件 SHA 与真实命令/日志引用见相邻 JSON。

原 material continuation controller 的 `enlarged_port` 明确使用 `work/shared-source`。后继因此显式从这个已存在、已用过的完整 source 导出同一份 M40 物理配置的 port，真实返回后再通过 `--port` 交给完整 lift，避免自动选到未共享的旧执行树；原科学参数、升模公式、有限六 jet 门和后续完整 BVP 验收保持。此处仅登记这一次真实失败及其来源定位，不声称后继已经成功。
