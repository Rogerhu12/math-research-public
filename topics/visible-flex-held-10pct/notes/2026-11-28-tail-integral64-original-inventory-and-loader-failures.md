# 实际 DN integral64 准备：原清单路径失败与嵌套加载器恢复缺陷

范围仅为来源与资源钩子。这里没有新的 BVP、完整 Jacobian、native 尾或科学验收；旧四号 provider、原 `8011d60a…` 完整 QR 源及其已有记录保持原字节。

## 已实际返回的清单失败

source-only 会话 28182 真返回 1，异常为 `FileNotFoundError`。当时真实 material 模块上的 integral64 安装、零积分调用检查与恢复已经完成；随后汇集完整源码 SHA 时，原 `prefix_actual_dn_full_jacobian_qr_driver.py` 的 `source_files()` 指向不存在的 `design/metric_audit_observer_v2.py`。

实际 `prefix_mapped_chord_metric_driver.py` 导入的路径是 `scripts/resume_m3/metric_audit_observer_v2.py`，其 SHA 为 `47993e3856ebc7727b2a8e3bebfd0e9ee50f76a7261fbd3f687247c295bc8520`。新外层只对原清单中这一项作有明确来源的映射，不创建假文件，不修改 observer、原数学源或旧四号执行标签。映射同时覆盖实际 `old.main()` 的起始及最终来源记录，和其后整个 `old.check_execution()` 调用；每个作用域退出后恢复原回调。

原失败回执留在 scratch：`held10-tail-preparation/integral64-DN-source-hook-28182-failure.json`，SHA `9bd2a02eac4f27d2558c11881bd215892a848e0b4d5308a5a89a354b291388e6`。修正后的直接 source-only 会话 56084 真返回 0，耗时 8.173894769999606 秒，峰 RSS 66080 KiB；报告 `integral64-DN-source-hook-check-20261128-b.json` 的 SHA 为 `c41bb96f1c7d8298ff53f12485fa98866d1de27859bb4b50b803790f4167e4ae`。这次只核实际安装与恢复、零积分调用、原清单的唯一替换，没有运行真实内层求解器的嵌套加载链。

## 随后只读发现的 v1 恢复缺陷

`prefix_actual_dn_integral_qr_driver.py` 的冻结 SHA 为 `7e84a38d11556cea59b891d60b20969444f7553ae05c0c248b1dfefa0149e5fa`。它退出时错误要求 `portable.module` 仍等于本层 `select_module`。实际 `8011 → b231 → 898f` 的 lifetime 包装器，以及后继 metric 包装器，会合法地在该私有模块之上再加包装；它们恢复自己的外层加载器和 c56，却不退掉该私有 `portable.module` 字段。于是 v1 的正常内层返回也会被这条过强的身份判断拒绝。

这是完整实际源码链的只读缺陷定位，不是一个发生过的 BVP 失败；56084 的直接钩子检查没有覆盖它。v1 原字节仍保留，不能把那次有限 source-only 阳性扩成真实内层运行成功。

## 独立 v2 的责任

`prefix_actual_dn_integral_qr_driver_v2.py` 等整个委托内层及其全部 `finally` 返回后，再恢复本进程私有 portable 模块捕获的原始 `module` 函数，明确退休整条嵌套链。它保留正在内层调用时禁止退休的检查、实际外层加载器所有权检查、唯一真实 eef 安装、完整回调清单恢复和全部原 QR 终态门。c56 由原内层先恢复，eef 由本外层后恢复。

后续 [v2 准备记录](2026-11-28-tail-integral64-memory-dn-v2-preparation.md) 记录其真实源码 SHA 和新增结构检查；它没有用这些工程检查替代真实 λ=1/full-H/八轮 outer 的任何门。
