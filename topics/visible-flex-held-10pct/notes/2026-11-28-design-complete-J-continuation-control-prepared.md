# 原完整 Jacobian 链的后继续入入口准备

新的 `design/run_design_complete_jacobian_control.py` 已完成源码与 CLI 检查。它用于本轮原 BVP 真正通过后继续到更高 $\lambda$，尚未运行预测器或后继 BVP，也未生成或认定任何新的 accepted 场。当前最高已接受设计仍为 $\lambda=.128$；本轮 TTY 66643 继续自身原计算，不受这个新文件影响。

## 保留的流程与窄接线

原 `run_design_stage_control_v4.py` 的 main 与源文件保持不变，包括原 accepted-source 门、全状态割线、升模、原物理/域/RMS/BC/metric 接受规则、真实工程退出判别和正式完成阶段停止协议。新入口显式选择本次已真实走通的 `b231215d…` 完整 partial/CSR/QR、lifetime 与 metadata 参数修复入口，以及原 metric/checkpoint driver；原批次仍为 8。

唯一预测器接线位于原控制器最终 `Popen` 边界，只匹配原 cross-mode predictor 的确切路径。它改由独立 `22d27a58…` complete-reference adapter 执行。两源同时升模的原 v3 worker、所有 portable BVP 命令和控制器数学决策不在该替换范围内。

显式 `--completed-cross-reference` 可以指向此前真正完成的 $\lambda=.128$、$M=24\to32$ 右源 lift receipt。新控制器先核同一左源路径和 run SHA，再核右源所要求的目标 $M$、角采样和 port 字节。仅这几个选择条件全部一致时，才把 receipt 交给 adapter 支付其完整严格来源核验。错误 receipt 不会静默变成通过。真正新的源或目标仍执行所有原 finite-reference 样本，仅采用已单独说明的 radial block 2。

旧节点 lift 没有被当作新的 cubic。无论参考门是否复用，新的全部节点仍由原 source saved PPoly 和原完整 lift 在新实际网格上重评，右源仍使用其真实 saved cubic；所有原未知、参数和节点保留。

## 实际检查及执行边界

实际 `py_compile` 与 `--help` 均返回 0，耗时约 0.153 s，子进程最大 RSS 为 25664 KiB。没有评价新的物理场，没有运行 predictor、Jacobian、QR 或 BVP。另一次只读审查确认两层 `Popen` 的调用链为原 formal wrapper、独立 cross 选择器、系统原调用，两个 `finally` 依次恢复，不递归调用自身。

源 SHA-256 为 `af4e19d642d63e5e7bea5cfe9e0cb9c030d90dd4b4d15a870dead2e349348dd3`。现有 receipt SHA-256 为 `1ecf8969df25740b0e861b0c35762c0bb6945c0faaedafb4ebd3a10eb4ce0868`。相邻 JSON 列出完整源和检查来源；实际后继命令只会在真实 accepted run 返回后绑定该 run、raw 和 physical 的实际哈希，不使用本次仍在求解的未接受状态冒作 accepted source。
