# Actual-DN 显式接入 event / lifetime / 完整 QR 资源链

本条是源码接线和实际轻量来源核验，不是新的接受场。此前 `ed9a78215` 发布的四源、原准备说明与环境返回观察保留其历史含义。本条把同四个入口前向更新为明确选择新的资源链，未改写旧返回。

## 具体问题与选择

真实设计进程已经暴露原预算主函数的日志回调错误：完整 CSR producer 返回的字典包含 `kind`，而回调把位置事件名也命名为 `kind`。不能只更新源哈希却继续调用原 `3fa5cdd8…` 主函数。

现在 `prefix_actual_dn_full_jacobian_qr_driver.py` 直接调用

1. `design/prefix_complete_jacobian_event_driver.py`；
2. 它在原预算模块的同一 namespace 中派生仅改事件形参名的 `main`，再调用 `prefix_complete_jacobian_lifetime_driver.py`；
3. 后者调用原 `prefix_complete_jacobian_qr_driver.py`，继续原完整 partials、完整直接 CSR、同一 CSR 采用和构造后完整 QR 因子映射。

`kind` 原字段完整保留。原 `CURRENT_REGISTRY` 和 storage owner 没有搬到另一个伪 namespace。lifetime 只删除两个已最后读取的局部数组引用，并在原整次 RHS / BC 返回或抛出后调用既有的 unused allocator 回收；没有增加任何模型、Jacobian 或审核调用。

新的 prefix execution schema 是 `original-actual-dn-complete-prefix-partials-csr-qr-execution-v2`，明确 resource profile 是 `original-event-lifetime-full-partials-direct-CSR-postconstructor-QR-v2`。原外层 schema 与 `actual_lambda_one_full_jacobian_qr_chord_final_physical_height` kind 保持，且 reader 要求新的 profile、来源哈希和协调器准确 SHA；旧准备返回不能被贴成新执行。

## 新增回执责任

读取器要求实际 callback 回执中的两处字面源变换与原文件一致，逆变换准确恢复原源；要求 lifetime 回执中的真实 material module、原函数与执行函数 SHA、两处删除及其后无读引用均成立。

每个原 complete RHS / BC 的累计 begin / return 数必须和 lifetime 计数一致，完整 QR、partial pair、CSR、factor、solve 与原验收责任仍原样保留。终态要求钩子已恢复，且不得从 phase 记录推断 BVP 已接受。

phase archive 只保两个至多 1 MiB 的标量片段，每行至多 16 KiB。新门检查全部实际保留字节、事件、单调序号、终态和累计计数。如果至多一次轮换，完整标量历史仍在，独立重算其全 SHA；更多轮换时只校验真实保留后缀和 producer 来源绑定的累计摘要，明确不声称丢弃的旧标量记录仍在。该轮换不涉及科学数组或原求解输入输出。

## 实际完成的核验

2026-11-28 21:31:25 UTC 的真实轻量进程返回 0：

- 四源内存 `compile` 全部通过。
- driver、coordinator、frontier 三个 `--help` 均真实返回 0；合计观察墙钟约 1.177 秒，子进程最大 RSS 66,852 KiB。
- 新 source gate 读取正在设计主链中真实写出的不可变 callback receipt，SHA `9d642f3d15fb642f18155e5338502c2b659087ccf52ec21e1842d165a8904f6a`，准确核同两处派生源；前后原字节未变。
- 同时只读核了该进程已真实安装的一个 dead-array adapter 的源变换。lifetime 文件是当时观察，不被当成永久终态；观察原字节 SHA 与时刻保存在小 JSON。
- coordinator 全部辅助函数 AST 未变；其 `main` 去除四个明确新增 metadata key 后 AST 与前版准确相同。原 full-partial、CSR、QR 检查函数及原 inner/base/resource argv 函数 AST 未变。
- reader 从原 baseline/config 门到完整 raw、physical、全 H、全状态、height-Jacobian、audit/source 门的整块字节未变。

本次没有新 BVP、native 请求、full-H 或实际 outer 求解；没有核正在运行的设计进程终态，也没有真正 λ=1 场。不能把此准备说明记为完整 QR / 全尾 / 闭图接受。

## 后继入口与当前资源范围

仍使用 `tail/run_lambda_one_actual_dn_full_jacobian_qr.py run`，读取真正终态 design summary 的 `result.run`，只在原全部门证明 λ=1 后选择完整 M≤64 输入。实际保持 native4、chord3、至多 8 outer、完整 H / 全未知 / fresh-J / height-J / audit 和所有原有限门。

本条还没有选择新 native staged-write installer。当前 512 MiB prefix reserve 不被说成完整 native 历史的容量保证；独立逐请求 native 写盘预算源码另有准备范围，待其真实来源和回执接入再单独登记。本条不改变旧 kernel、native 方程、全部模式、二进制输入输出或原 native 接受门。

准确四源、所选全部入口 SHA、原来源回执、实际命令和以上核验结果见同名 JSON。旧四源字节另在本地 `held10-tail-preparation/full-J-before-event-lifetime-20261128` 留有小源码备份；不是科学数据备份或新的数值结论。
