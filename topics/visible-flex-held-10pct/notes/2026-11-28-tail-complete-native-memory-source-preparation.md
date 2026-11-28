# 完整 native 内存来源的独立实际准备

2026-11-28，本会话为后继真正的完整 DN 准备了新的资源来源；没有启动尾 worker、native 数值内核、BVP、全 Jacobian 或审计。实际 source preparation 的 owned session `1502` 返回 `0`。伴随 JSON 只保源、配置、真实执行标量和原回执哈希；完整 input/native 树在 scratch。

## 这次改动的准确范围

`native_complete_memory.py` 的独立 schema 为
`original-native-full-shooting-typed-coo-response-lifetime-v1`。

它先从真实 `held10-design-work/chord-source` 建一份新的完整 input tree，再交给原封未动的 `prepare_native_request_write_budget.py`。原 staged-write installer 仍执行原 native 安装、全部源绑定和写入预算准备。其 `native-manifest.json` 生成后没有再修改；新增 `native-complete-memory.json` 是独立外侧来源记录。

原 input 的 74 个文件全部登记，新 input 有 76 个文件。增加的两个模块是 worker 生命周期策略，以及 design 已实际运行的有界 point cache。除明确的 worker 和缓存改动外，其余原 input 的完整字节逐项一致；native stage-core 的改动仍恰为原 installer 的 native hook。所有 chord、Newton、线搜索、fresh-final-J、完整高度 Jacobian 和审计表达式保留。

## typed COO 与响应后的 last

Python 端明确选择已冻结的 `sparse_shooting_linear_typed_coo.py`。原完整 COO 顺序、完整变量/列/边界、COO→CSC、SuperLU、两次 long-double 修正和原 backward-error 门不变。实际 helper 的原源 SHA、执行派生源 SHA 和完整线性数学块 SHA 都在 outer sidecar；每次真实 helper 返回的 `linear_storage` 及原诊断也必须与此身份一致。此前已付的完整小线性问题对照没有重跑，见 `2026-11-28-tail-complete-typed-coo-actual-small-check.md`。

Node 端仍先完成原 `dn.solve`、完整高度 Jacobian、审计、checkpoint 和原 `console.log(JSON.stringify(response))`。只有序列化调用返回后，新的策略才把跨请求 `last` 改成下一请求实际读取的完整 `states` 与 `jets.height`，并放掉本次完整 `sol` 引用。全部原科学响应字段、完整 states 和 native 二进制返回保留。失败或未完成的响应不会冒记成成功清理。原 warm initializer 本来也采用同一 states/height 形状。

策略不把完整 `sol` 捕获在闭包内，也不在原响应后增加可能再发第二个失败响应的逐请求磁盘写入。实际计数只存在固定大小标量对象中，正常 stop 后写入原 worker trace 的独立 terminal。它不是 RSS 峰值证明，真实生产请求的 terminal 仍未执行。

## 有界 point cache 的真实来源

直接采用 design 的 `bounded_tail_point_cache.mjs`，SHA
`7cc1a5109bd654d8b69b3dfec9120097d9d76ff12bae38f99aebbfdbce626946`。
被替换的 recalibration 源仍从原
`4a109f26b0e6c9741dfff678c0fe42da4935bfda9c605e55688e97848aef0dd6`
通过相同 import 和唯一 Map 替换得到，结果准确等于已实际执行的
`3f356b4bafe257c3bab45e9c73825e4872a3d1b579b11e7c9dbcec9b456b44cb`。

没有重写 cache，也没有重跑原 port。缓存 miss 的原数值正文逐字保留；64 MiB 是 packed 数据的界，不是整个进程的内存界。DN 的环境清空可选 `VISIBLE_FLEX_POINT_CACHE_REPORT`，其实际缓存标量改由已有 worker trace 的 terminal 登记，不另添退出文件。

## 实际准备回执与范围

本次真实准备参数为 `M=40, spacing=3, quadrature=512, steps=16, workers=4`，原严格 quadrature 门由原 installer 核验。开始时实际 free disk 为 `1260621824` B，完整双源复制及准备预留为 `34673410` B。原 staged-write verifier 与新的完整 source verifier 均实际通过；另四个已安装 Node 源的 `node --check` 和三个 Python 源的内存 compile 均通过。

真实完整回执：

- `held10-tail-preparation/native-complete-memory-M40-20261128-a/native-complete-memory.json`，SHA `35ff081d06a98c736e9f0fac35d67f442a786580643994bc8645bb809e151458`；
- 同目录 `native-manifest.json`，SHA `fdd27d0d6e894eb0dcdda79115729af6730b3b59df9aa845cab118db75b8a4c7`；
- 同目录 `native-write-budget-preparation.json`，SHA `c1c6fbd722f7433f594734b3c741f1535c6cbc3cdd68e9a8efaeffc1a7c252c8`。

没有真实 λ=1 输入，也没有用小线性问题或 source preparation 冒充 M40 full-H/J/audit 成功。未来第一个真实请求仍须通过原完整科学门和独立资源回执。

## 后继入口的显式接口

`verify_prepared_native(native_manifest)` 只核真实独立 input/native/source 身份。
`execution_environment(native_manifest, trace_file)` 明确选择实际 typed helper、memory sidecar 和原 staged native manifest。
`verify_complete_execution(run_directory, native_manifest, trace_file)` 只读核原全部 native request 回执、完整 worker 终态及真实 helper 的全维元数据；不替代科学接受。

`verify_parent_packet_sources(source_sha256, native_manifest)` 仅允许原完整八项来源全部相同，或恰好由这次可逆 worker/cache 改动连接到旧 native 来源。它不跳过任何 parent 参数、完整 state、高度、J、审计或 fixed-g 门，也不把资源侧记录加入物理 `fixed_problem`。这次尚未拿真实旧 parent packet 执行此后继兼容分支。旧 coordinator/reader/own 源保持原样；其后的明确来源接线另记，不能从本准备记录推断它们已消费新 profile。
