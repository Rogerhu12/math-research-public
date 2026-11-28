# 完整前缀 Jacobian 的 actual-DN 独立资源来源准备

日期：2026-11-28。范围是新的四个小源码及其执行来源合同；本条没有新的 λ=1、尾请求、八轮耦合返回或数学验收结论。

## 当前真实状态和回退保存

实际主设计仍以 λ=.128/M24 为已知最高接受场。设计 session 1310 已于 20:27:35.449486 UTC 真正返回 child −9 / tool 247，墙钟 31.156 秒；只到 initial_domain_pass，尚未进入新的 pre-J、partials、CSR 或 QR。该记录不是数学失败，也不是本资源栈已解决内存的证据。完整命令清单 SHA 是 bda6fd2fc3cb9b815cc7793dcc9cccff808b03c8fddb23d36e1e25383c796edf。

本地四源创建及补丁曾返回，四源 py_compile 曾返回 0，但该编译发生在最后的元数据/说明补丁之前。最后计算 coordinator SHA 并更新 reader CHORD_SHA 的执行 cell g3:1074 没有观察到返回；因此不宣称它写入成功。随后 executor 明确不可用。

本批依据根 README §8，以 GitHub 小文本 blob 保存完整源码。三个 coordinator/reader/frontier 源由已发布 a5f3c00fd21042cf4845fd1f3265db906b1b3f95 的明确冻结基源码及显式替换恢复；driver 依据同一提交内实际完整存储源码重建为本批准备文本。身份以随附 JSON 的本批 SHA256 为准，不宣称与最后未回读的本地文件逐字相同。新 reader 在本批文本中准确绑定本批 coordinator SHA；这不是对未返回本地写入的推断。

本批当前文本尚未在 executor 做最终 compile/help 或正向求解。没有传科学数组或二进制，没有创建 tree/commit/ref，没有覆盖任何旧冻结来源。

## 最小独立来源

四个文件位于 scripts/resume_20261128/tail：

- prefix_actual_dn_full_jacobian_qr_driver.py：真正选择完整 partial/direct CSR/adopted QR 的独立 prefix 执行器，并核其实际每个 factor、solve、partial 生命周期及来源。
- continue_original_actual_dn_full_jacobian_qr.py：保原 native4/chord3/最多八轮 outer 的协调器，选上面的独立 prefix 资源入口。
- full_jacobian_qr_actual_coupled_prefix.py：保 accepted_coupled / load_coupled_prefix API，仅接受这个新来源真实返回。
- run_lambda_one_actual_dn_full_jacobian_qr.py：只从真实 terminal design summary 解析 λ=1 的 result.run，不猜 attempt 号。

内层 schema 是 original-lambda-one-native4-chord3-outer8-prefix-full-jacobian-qr-v1，source kind 是 actual_lambda_one_full_jacobian_qr_chord_final_physical_height。完整 prefix 执行 schema 是 original-actual-dn-complete-prefix-partials-csr-qr-execution-v1。旧 mapped/anonymous/streamed 来源均不重贴标签。

## 真正选择的资源分支

选择 design/prefix_complete_jacobian_qr_driver.py，原 prefix_block_qr_driver_v3.py，以及 design/prefix_mapped_chord_metric_driver.py。后者仍保原 metric observer、accepted-Newton checkpoint、V5 全模型/全参数列。

完整 node/midpoint partial tensor 写为可写 C-order backing；原全部径向批、逐项赋值、形状、dtype、strides、全部状态及参数列保留。完整 CSR 直接组装到自身 backing，并将同一个 CSR 交给完整 QR；不存在第二份完整 CSR 的复制。当前明确选择原 QR constructor 完成后的 factor mapping；未选择另一个只准备过的 incremental mapper。

原 RHS/J 径向块固定为 8，CSR 请求块为 16。实际 CSR 源对小维数可沿它原有的完整区间策略；每次真实返回的实际块、原全矩阵和边界行另由原 assembly receipt 记录，不能把请求值冒称所有模式的实际块。

最小 prefix disk reserve 明确为 512 MiB，外部 RAM margin 为 512 MiB。真实 pre-J 源每次重新读取可用资源并重算该 mesh 的完整 partial/CSR/factor/solve、原 checkpoint、raw/physical 输出和有限日志预算。逻辑 mapped bytes 不是已观测 RSS 的信用，也不是 cgroup 下降的证明。

该预算只支付明确的 prefix 相位及剩余 prefix 写入。它不保证共享盘未来不被外部占用，不支付无限历史，也不声称 512 MiB 已覆盖 native 全部试探/八轮历史。所有层均将这个限制写入 metadata 和 reader gate。

## 完整来源核验

执行器生成独立 immutable start 和 final execution record，绑定实际应用 argv、原 portable argv、完整选中 source hashes，以及每个真实 resource sidecar。reader 保原完整 run/raw/physical/H/mean/packet/native manifest/gates 的核验，并额外核新来源。

具体核验包含：

- 每个 full partial pair 的全 n×n×m 与 n×k×m 形状、C-order strides、float64 dtype、全部 m 径向列、实际 allocation/free-space receipt、完整返回及两数组真实失引用。
- 每个 complete CSR 的原全部端点行、原 middle parameter update、全 interval coverage、同 CSR identity、未删零/未漏列、最终 sidecar 与原 direct-CSR journal 逐项相同。
- 每个 factor 的真实前置资源 gate、原 partial 及 backing 已释放、同 CSR adoption、原完整 QR 返回，以及两个完整 store 在每次原 solve 后实际做 page advice 的 receipt。
- 原 block-QR 与新 storage trace 的 factor/solve 数目一致；所有实际 source group 重验 SHA；最终摘要继续自己的 immutable start。
- 原 metric observer 新增 model/RHS/J/FFT 调用数必须为 0，没有第二次 audit，也没有将旧已接受 audit 重跑作为新证据。

这些是执行来源检查，不是新增数值容差。数学接受仍由原方程、domain、残差、RMS、physical BC、metric、native full J/height J/audit、最终 physical-H 绑定等原门决定。某初猜若原本不需 factor，原零-factor 路径仍由原有限门决定，不制造伪 factor。

## 保留的数学范围

native4、chordMaxCorrections=3、原最多八轮 outer、完整真实 H、全部原未知和边界行不缩减。最终 physical-H 与 raw-H 仍分别绑定，原 angular mean 节点和 GL6 定义保留。没有将近似 JVP、cached prefix factor 或未返回 J 当成 native full J。设计中的 δ/support 仍为原完整设计未知，因此本条不是固定 g 精化。

本条也没有复制几何栈，没有添加 own-fixed model 对新 kind 的分支。只有真正新来源返回后，才由明确的新 provider 分支承接；不能把新 kind 填入旧 anchor schema。

## 后继 native 逐请求写入预算

本批尚未实现该 gate。已从原 wire/parallel 结构得到成功返回的字节责任：设 I 是准备好的完整 parent input 字节数，C 是完整公共 header 字节数，S 是实际 stage 数，W=min(4,S)，j 为 with-Jacobian 的 0/1 值。则

$$
C=140+8\bigl(\mathrm{halves}+n_q(2M+1)\bigr),
$$

$$
O=88+S\bigl(72+8(2M+2)(1+j\,2M)\bigr).
$$

parent 与所有原并发 child 的完整 input/output 都计入，单次成功请求新增二进制总写入量是

$$
2I+(W-1)C+2O+88(W-1).
$$

原 prepare_recovered_native.py 的 plan 使用 retain_shards=False：原 wrapper 在成功 parent merge 后清理临时 child shards。本预算保留原 retention policy，支付合并前全部原二进制同时存在的峰值及总写入，不宣称 child shards 永久留存。这里没有把完整 child input/output 或 parent merge 省掉。已有历史文件已经减少当前 statfs 的真实 free，不应再次作为未来写入重复记账。独立后继还须支付原错误记录、stdout/stderr、JSON/manifest、初始 template/gzip metadata 的有限上界，并在真正写入前用当前 free 比较。它应保原 kernel、child 划分、字节 wire、累加顺序和所有数学门，使用独立 adapter/manifest；不得修改本批或旧源来伪装已执行。

## 可执行接续条件

executor 可用后先对本批实际 SHA 做 compile/help，并完成精确 source-contract 检查；这不是另设审查批准门。真正 design summary 必须按原门到 λ=1；此前不启动尾求解，也不重生旧低 λ 1152 段结论。当前早于 pre-J 的 RHS/collocation 峰仍由主设计路线继续定位，本准备不宣称已消除该峰。
