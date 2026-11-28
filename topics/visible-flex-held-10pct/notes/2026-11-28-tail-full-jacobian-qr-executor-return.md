# full-J actual-DN 四源在 executor 恢复后的真实落盘与编译

日期：2026-11-28。新观察时间为 21:10:26.728217 UTC。本条只记录源码身份、先前未返回操作的真实终态和实际语法核验；没有 BVP、native、全 H、outer 或新接受场。

## 未返回操作已经查明

原 cell g3:1074 最终实际返回 CreateProcess environment_offline；该命令没有成功启动。恢复后只读本地 reader，CHORD_SHA 仍是旧 mapped coordinator 的 5de346ed200632dc0631ca04b8a2eb2cab795624e00d11e7c1fb8a4ba3298381，不能把原未返回步骤当成曾写入成功。

在更新前，将四份未发布本地源码逐字备份到 scratch 的 held10-tail-preparation/full-J-local-before-cloud-20261128；其 manifest 记录每份完整 SHA 和字节数。没有将旧字节丢掉，也没有把旧未完成版本冒称本批云端文本。

## 四个当前文件

来源目录为 scripts/resume_20261128/tail：

| 文件 | 当前 SHA256 |
| --- | --- |
| prefix_actual_dn_full_jacobian_qr_driver.py | 44af6bb9ca2e306b819b8620b02f12a6a2bd89f3d94c533239c8d7037ebf4930 |
| continue_original_actual_dn_full_jacobian_qr.py | 5b991b520a0aa59761cf3d87b5a7729e9fa58ca2d7c2c351a9076f9d96fc373b |
| full_jacobian_qr_actual_coupled_prefix.py | cd03ca95235cdb45299e598e298ea9a068ef92c871918d85cc89d0d19d256a4e |
| run_lambda_one_actual_dn_full_jacobian_qr.py | 478f7d9d0a09c2882f886d5074c1ccd999fdde7dcdd3c0985c5675d1b35830a2 |

这四份已经按明确的新准备版本实际更新到本地，并逐一核到与先前小文本 blob 完全相同的 SHA。新 reader 的 CHORD_SHA 已实际等于当前 coordinator 的 SHA。

coordinator 和 frontier 与更新前本地版本只差 metadata 排版，Python AST 在忽略位置后完全相同。reader 唯一差异是纠正来源 pin。driver 是明确的新准备版本：除说明/排版外，补充 actual_process_memory_limits 来源、full partial layout/全部 interval 数及 QR 起止 source 的检查，并明确 CSR 请求块的字段和 native 历史预算范围。没有把这一版本说成旧 driver 的逐字恢复。

## 已执行核验与没有执行的内容

对当前本地四个实际文件各执行一次 Python compile(bytes, filename, 'exec')，4/4 成功；对四个旧备份也实际 compile，4/4 成功。记录在同目录 notes/2026-11-28-tail-full-jacobian-qr-executor-return.json，其 SHA256 是 8a431cd0159a765ccb975af083746d938debe810a9380c709ed2c0223e4a8282。

这次核验没有写 pyc 或临时编译文件，没有 import 求解栈，没有运行 help、BVP 或 native。它是当前四个具体 SHA 的真实语法证据，不能替代之后真实全门。

此前的 notes/2026-11-28-tail-full-jacobian-qr-actual-dn-source-preparation.md 与 .json 保留当时 executor 不可用、当前文本尚未最终编译的历史事实，原 SHA 分别仍是 1d692147926d643d65c70af131e8bd20a27aff77bfa1560c0705dae0d4c2613e 和 8cc7ddae676abaeb2ab287bd5cb1a57b151444bed5570ccad8507d08a021f103。本条是之后的新观察，不倒改旧记录。

native4/chord3/原最多八轮 outer、完整 H/J/mean/原有限门仍沿准备条目的范围；whole native 每请求写入预算仍是独立后继，不因为四源 compile 成功而被视为已接入。
