# R87：完整 CSR 记录回调的形式参数修复

[88776 的真实终态](2026-11-28-design-r87-complete-J-lifetime-callback-actual-terminal.md) 已定位为 producer row 的 `kind` 与外层 event 的形式参数同名。独立入口 `prefix_complete_jacobian_event_driver.py`（SHA `b231215d60dacc791ea0be3b340569ca45ce7f903897c860efa1b5621e272c5a`）只在实际冻结预算 main 的内存函数中，把该形式参数及其唯一局部读取改为 `event_name`。逆替换必须逐字恢复原函数源码；原 `3fa5…` 文件不改，原 CURRENT_REGISTRY 命名空间、所有权、整行 payload（包括 `kind`）及所有方程/门均保持。

实际轻量核直接取 88776 已返回的完整 CSR row，从修复后的真实 main AST 提取原 `event` 和 `assembly_return` 两个函数，调用同一生产回调。JSON 写出成功，去掉原 event 标签/时间后，全部 producer 字段和值与原 row 逐字值相等；内层 `assembly_records` 也保持同一完整 row。实际编译、`--help` 及该 callback 均通过。没有任何新的 RHS、偏导、Jacobian、QR 或 BVP，也没有重跑先前 17 节点或 43 项核验。

[实际小回执](2026-11-28-design-r87-full-CSR-callback-metadata-fix-actual.json) 绑定原大系统 receipt、源与执行函数的 SHA、真实 callback 输出与帮助返回。原 scratch check report SHA 为 `9490d09dcc3e1bec64694b56e15c4bc4b3a4e91f55b31bd5be2c8ff76d6d7289`。下一实际 BVP 仍须从相同完整未接受状态支付原全部科学门。
