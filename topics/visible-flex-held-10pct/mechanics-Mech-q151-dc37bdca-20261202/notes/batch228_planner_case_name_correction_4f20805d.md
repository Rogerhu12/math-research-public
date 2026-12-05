# 第228批入口更正

会话 `Mech-q151-4f20805d-20261202`。原第228批提交 `e97fb08dfdf07bb8270d528da8138f9e9b501297` 已公开报告及159个正式握持控制点。Actions run `47583914554` 的 plan job `145874415120` 在 `2026-12-05T23:43:13.5093505Z` 报 `ValueError: Invalid case directory name`，数值矩阵被跳过；八项计算均未开始，因此没有本次的新物理结果。

原工作流 `.github/workflows/mechanics-q151-extension-4f20805d.yml`（Git blob `afff7586c0c5c7e1a470a31cadd7a0fe8a4a6903`）要求名称匹配 `[a-zA-Z0-9][a-zA-Z0-9_-]{0,79}`。两个接续作业原名称分别81和82字符，超过80字符上限；全部脚本文件名及argv类型已通过原式检查。现只将这两个显示/输出目录名称缩短，并同步其单作业参数文件；八个脚本、argv、已签来源、材料和验收阈值逐项相同。

| 原名称 | 更正名称 |
|---|---|
| `contact-H060-soft-sync-actual-75-accepted-through-next-G5-control-to-first-return` | `contact-H060-soft-sync-from-75-to-first-return` |
| `contact-H080-fixed-free-actual-55-accepted-through-next-G5-control-to-first-return` | `contact-H080-fixed-free-from-55-to-first-return` |

原完整规划日志13074字节，SHA-256 `1b421093d728574bc8cfe629dc870aa59cb5789a6d6b04abae30f1a49e921449`；按run/job下载可重现。前批来源仍见[完整来源回执](../results/source_receipts/public_batch_228_sources_4f20805d.json)及[八任务复现入口](reproduction_batch228_4f20805d.md)。本更正不将提交成功视作数值计算完成；实际新run在执行后登记。
