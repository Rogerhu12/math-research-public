# 真 M40 线性端口的耐久恢复补充

这是一次已完成的原字节保存操作，没有重新导出端口，也没有调用 core、BVP、Jacobian、native 或任何审计。此前保存的 51 份原科学文件不含这次 M40 端口；本次补存六份已完成的原文件，共 **47,652 字节**，并保存独立增量 manifest、更新原私有恢复索引。

| 原文件角色 | 字节数 | SHA-256 |
| --- | ---: | --- |
| M40 `linear-port.json` | 4,876 | `cae40ae811e5b50276435f88436a1d0a58fb0c5c38638a281634ba86fd41597f` |
| 该 port 精确绑定的 `tail-settings.json` | 2,114 | `bfc7b918672051618d7b27d6bd69713f08a3af696994e3a09de4b97407e772cc` |
| 原 `execution.json` | 23,611 | `f7f754e249726d0060516a27282d6a5cd666f823b75a5db9fced46beed972e7e` |
| 原 owned export `command.json` | 16,200 | `a3a3f3bd60b0011fc559c58b5325be46347f214fc74d8425d029557b6ba3b6e5` |
| 原 worker close receipt | 325 | `c6e7da08e5efb1535f89e129691bb97853d5dd6c4556b5e033d0ea9794d434d0` |
| 原 point-cache storage receipt | 526 | `fa017493ab4fb0a4b4648e5b97307a6c3c40878f604b8c1e946d71e745ca3d50` |

port 与主要记录原目录为 `held10-design-work/R87-strict-M40-bounded-point-cache-port-20261128-a/`；command 是该目录旁的同名 `-command.json`。配置取原 execution 中的真实 `config.path`，即 `R87-strict-lambda256-M40-complete-lift-20261128/tail-settings.json`，没有按目录名猜配置。零字节 stderr 只在 manifest 记录其准确路径、长度与空文件 SHA，没有计入六份上传文件。

六份原件先流式复制到本任务自有副本，每份核完整 SHA 和长度；上传完成后再次核原件与副本仍相同。原科学文件没有写入，上传身份元数据只作用于自有副本。没有复制仓库、源码、凭据或活 M40 输出。代码恢复依赖按原 execution 的来源哈希保留，代码本身仍由 Git 提供。

真实返回为七项创建全部成功（六份原件和一个增量 manifest），以及原恢复索引的一项带版本保护替换成功。原索引 version 0 的全部 51 项逐字段映射保持原样；同一索引的 version 1 现含 **57 份原文件、30,461,543 字节**。原首批 manifest 仍保持原身份和字节。私有文件 IDs 与恢复链接只留在恢复索引中，不写入公共仓库。

增量 manifest 为 `held10-tail-preparation/library-M40-20261128/visible-flex-held-10pct-R87-M40-port-recovery-manifest-20261128.json`，SHA `77d66616502a05d05ff054933fa6714dc4b6e41f1357d5aaef49adbee801bdbd`。更新后的索引为 `held10-tail-preparation/library-index-current/visible-flex-held-10pct-R87-library-recovery-index-20261128.json`，SHA `1b29a416828a005c3a59fee5bb168832308d92d33727c3102f4107c5c2241993`；前版 SHA `df333db9ae9dcf06ca07de69e0a74b49f64f2912ed102b1e8cec2c40ce0fce01` 及其原 51 项保存于索引历史。

恢复时由该私有索引取对应准确版本，先核全字节 SHA/长度，再放回每项 `restore_relative_path`；不能通过重跑 exporter 来冒充原文件恢复。这份实际 M40 产物的来源角色仍为完整原线性 worker startup。没有非线性请求，没有新的已接受设计场，更不是 λ=1/full-H/八轮 outer 完成。
