# 可重生旧追踪输出清理（2026-12-01）

按根 README §15 的现行体积规则，普通提交仅移除下列四份 2026-11-12 的冗长 worker 追踪输出，共 **1956869 B**。数值结论、配置、请求、源码输入清单、完成清单与短报告保留。此项不改变研究结论，不代表新的求解或收敛。

删除前逐项核对树与当时的 closed-output 清单；SHA256 来自原清单，未把读取或重算完整大追踪伪称本轮执行。删除前可恢复的完整提交是 **24d4845aaca90f371516e6f5c796b31e4b71a40d**，四个 Git blob 的身份如下。通过正常 Git 历史即可逐字恢复；不重写或清除历史。

| 课题内路径 | 字节 | Git blob | 原输出 SHA256 |
|---|---:|---|---|
| notes/2026-11-12-fd2d-numerical-gc-layered64-full160-04-actual-worker-trace.jsonl | 976215 | 9b953308df83abed21c8fd67938c21d5059a4d9a | fbf30071d4b19d7a6d5da777773baf3043ddb8e47191f030e20bec10abe4caca |
| notes/2026-11-12-fd2d-numerical-gc-layered64-full160-02-actual-worker-trace.jsonl | 581857 | 6ded033a97fa532aa1bcae1df718fbdcb52ccbdb | 8511cbb052bb315751ce589ce8daef4d8902173afa3a9797694f73f3a61505b5 |
| notes/2026-11-12-fd2d-numerical-gc-layered64-full160-05-actual-worker-trace.jsonl | 199832 | 0b3b2ddedf6a7f005bbe7e6aa869bc72afdb0d45 | 26861259f985c64227a84b73868ee8aa70516810f583d38ec4f3c8a7b59ce24c |
| notes/2026-11-12-fd2d-numerical-gc-layered64-full160-03-actual-worker-trace.jsonl | 198965 | de7995e5611c782622c537eb5db3fc4ebe914e79 | d047c625f396ba9623b5e58e96b39aed3e62de03c5b16eec5d9a4943525a911f |

## 保留的参数及来源

所有下列路径均相对本课题目录。02–04 的源码清单含每个依赖的路径、字节与 SHA256；05 的源码清单还含原 source-snapshot 及 worker v9 的身份。它们同时说明原物理配置、有限深度和暖起点，不能把追踪中的有限数值结果扩称为整闭面结论。

| 实际轮次 | 配置 | 源码与输入 | 完成/终止和输出清单 |
|---|---|---|---|
| 02 | notes/2026-11-12-fd2d-numerical-gc-layered64-full160-02-config.json | notes/2026-11-12-fd2d-numerical-gc-layered64-full160-02-source-input-manifest.json | notes/2026-11-12-fd2d-numerical-gc-layered64-full160-02-owner-stop-and-closed-manifest.json |
| 03 | notes/2026-11-12-fd2d-numerical-gc-layered64-full160-03-config.json | notes/2026-11-12-fd2d-numerical-gc-layered64-full160-03-source-input-manifest.json | notes/2026-11-12-fd2d-numerical-gc-layered64-full160-03-completion-and-closed-manifest.json |
| 04 | notes/2026-11-12-fd2d-numerical-gc-layered64-full160-04-config.json | notes/2026-11-12-fd2d-numerical-gc-layered64-full160-04-source-input-manifest.json | notes/2026-11-12-fd2d-numerical-gc-layered64-full160-04-completion-and-closed-manifest.json |
| 05 | notes/2026-11-12-fd2d-numerical-gc-layered64-full160-05-config.json | notes/2026-11-12-fd2d-numerical-gc-layered64-full160-05-source-manifest.json | notes/2026-11-12-fd2d-numerical-gc-layered64-full160-05-closed-output-manifest.json |

这些清单的当前 Git blob 依次为：
- 输出清单 02：51ca30a29b6ddfbdad9f20355ae2a11729165647；源清单：c564f14e918678ce1d684d902f88379b0eaefb5a
- 输出清单 03：932facf5ae0fc3349e0d6182763a670071e9485c；源清单：acb3ef6cad518efe5589a2b419a2b5a52a30c9c0
- 输出清单 04：5bc6c71cf1fd5561dcf4b180b79f8bb47c469382；源清单：ab7c7bac2d50627c85dff10550459990c3ed4f2b
- 输出清单 05：f57d2d2241d6fa0c1dafd04c17e47d7f523c5576；源清单：c2799fe4683e4dfae6803baaa028c855395f810e

## 逐字恢复命令

在普通 clone 中，从上列提交取出某一输出到临时目录，例如：

```sh
git show 24d4845aaca90f371516e6f5c796b31e4b71a40d:topics/visible-flexible-closed-surface/notes/2026-11-12-fd2d-numerical-gc-layered64-full160-04-actual-worker-trace.jsonl > /tmp/full160-04-actual-worker-trace.jsonl
sha256sum /tmp/full160-04-actual-worker-trace.jsonl
```

其余三份将命令末尾路径替换成表内对应路径，核对相应 SHA256。此命令恢复当年的确切输出；重新执行原数值 worker 则依对应配置/输入/源码清单，不预先保证日志中时间等运行信息逐字相同。

本次不删除任何源码、配置、结论、证明或用户要求保留的渲染交付文件。特别保留 Astra-render-5240f468-20261130 下 README 已注明用户要求保留的 STL/PNG/HTML。该例外不能成为新增计算数组、整证或网格入库的理由。

删除前 09:38 树快照共 193456233 B（topic tree 8f0d7aed0993990e2d8131921f6b43c65085e084）；同伴并发源码/短记录仍在增加，所以最终大小另查当前树，不从减法冒称当前精确大小。
