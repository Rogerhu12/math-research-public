# R87：完整积分分块的后继入口与现有调用阶段观察

这组是明确的执行准备，不是新 BVP 或曲面接受结论。当前最高全门接受锚仍为 $\lambda=0.128$；真实 $\lambda=0.256$、$M=32$ 的完整场只作为原 metric 未过的初猜来源。

## 下一次原完整升模

`lift_converged_metric_seed_initial_phases.py` 委托已冻结的完整升模分块入口，只在原 `Base.initial` 作用域内观察现有 `angular`、`basis`、`project`、`values` 及材料核心构造、评价和参数导数调用的进入、返回或异常。它不额外评价任何场，不改变算术、缓存、数组、积分、全节点转移或有限六 jet 门。`project` 和 `values` 的原静态方法描述符保持；恢复时也还原原有或继承的属性关系。两处观察器插入逆向删除后严格恢复冻结入口的 main 源码。

实际轻量等待器 TTY `39379` 于 2026-11-28 23:11:52.792220 UTC 启动。它只覆盖 latest 小记录，要求每隔 5 秒的连续三次观察均有至少 3 GiB 可用 RAM 和 64 MiB 磁盘余量，再核全部命令与来源绑定，并执行原 owned observer。此前 RAM 工程门为 1536 MiB；这次明确提高共享资源余量，没有降低任何科学门，也不把前次未知 `-9` 归因为 OOM。真正 spawn 或终态由后续独立实际回执证明，prepared 命令不代表已经完成升模。

## 随后的完整 Jacobian / BVP 入口

`prefix_complete_jacobian_integral_driver.py` 是同一已核积分适配器接入实际完整 Jacobian 执行链的独立外层。它在原 portable loader 返回真正材料 factory 后、首个 core 构造前安装按行积分；原 lifetime 入口随后安装既有两个死数组引用释放。原 RHS 和 Jacobian 均继续每批 8 个径向点，四份完整偏导、直接完整 CSR、全部 QR 因子、资源门与所有原科学门继续走冻结执行链。

该入口只增加来源和安装的 sidecar，不修改原 run 数学协议。当前仅实际完成 compile 和 `--help`，两者均返回零；尚未从它启动 BVP。必须先取得真实完整 M40 转移文件，才能以其真实 SHA 绑定下一次计算。先前已付的 70 项积分字节一致核验不在此重复。

相邻 JSON 保存两个新源码、原委托及适配器的完整 SHA、实际小工具返回、排队命令和工程门。所有后续科学数组继续放在 scratch。
