# 真 own 固定度量场的完整升频输入与原 owner 命令

## 已完成范围

新增独立入口 `scripts/resume_20261128/tail/prepare_frequency_fixed_actual_command.py`。它补齐真实 own 固定度量父场之后的**频率输入交接**，不修改已冻结的 same-M 入口、原固定问题模型、原接受门、原端口导出器或原 native 安装器。

本条只有来源和命令准备能力的实际检查。当前没有真正的 λ=1/full-DN/own fixed 父场，因此没有调用 `prepare` 或 `finalize`，没有生成一份声称来自实际父场的生产命令，没有启动端口、安装器、核心、lift、Jacobian、BVP、native、audit 或候补进程。设计主线 M40 的真实 metric-only 拒绝不能进入这个入口。

源的最终 SHA256 为 `5832a9bb493c4030d03205eaa7c10fd5bc83615149cf62e8c0ec7c62ac03ffd6`。

## 实际缺口与既有原式

原 `qr_fixed_support_actual_model.validate_refinement_definition` 已允许频率增加、角分辨率不下降、径向容差严格收紧，并要求保持完整 `fixed_problem` 和源 `mean_nodes`。原 `prepare` 也已经保留全部源节点、完整保存的物理 PPoly、全部参数及参数尺度，使用原精确初始 lift 修正；原 native 的 `geometricWarmRemesh` 能将实际完整父 checkpoint 嵌入新模式和全部段。这里不重写这些数学实现。

实际仍须为新频率取得：

1. 与新数值 baseline SHA 对应的完整线性端口；
2. 与新 `M/spacing/quadrature/steps` 完全一致的完整 native scope；
3. 保持实际父 final physical-H packet 的原 owner/step 命令。

直接复用旧 M 端口或旧 native manifest 不满足这组合同。现有 same-M 入口刻意只负责同一模式数，因此本条新增独立两阶段入口。

另一次逐源检查确认：现有 `tail_metric_complete_supplement_v2.py` 和 `closed_map_complete_metric.py` 没有锁旧前缀 raw-H kind、M24 或 mean1168。它们锁的是本题 R58 真实背景、实际完整 packet/bundle/谱/mean、每个真实 span 及共同半径定义。现有 own 几何入口已经提供兼容的完整身份字段，故本条**不复制另一套 metric 证书栈**，也没有重算旧 R90。

## 第一阶段：只从真实接受的 own 父场准备输入

`prepare` 先执行当前模型的真实 `accepted_input`，只接受 `accepted_original_support_qr_anchor_fixed_metric_actual_return`。首 DN 锚应先经已有 same-M 入口得到真正 own fixed 返回，不能把锚或设计场改标签送入本入口。

该阶段逐项核对：

- 当前工作目录确实属于已声明的独占普通 ext4 owner，绑定实际 owner SHA、设备与文件系统；不使用 tmpfs RAM 信用。
- 父 run/raw/physical/final physical-H binding、完整 packet、port、baseline、runtime、native manifest/独立 memory sidecar 和完整祖先链仍为原引用字节。
- 父 port 的完整模式、真实参数、cut 和 `config_sha256` 与原固定问题一致；runtime 剥除原三个执行字段后恰为 baseline。
- 父完整 native source/preparation 与数值 scope 通过已有只读核验，原 compiled executable 沿真实 manifest 引用，不声称重新编译。
- 目标模式严格增加且仍在原 native ABI 的 M≤64 范围；角分辨率至少为父场及 32M；角求积为不小于父值、严格大于 12M 的 2 的幂。
- 径向容差严格收紧，BC/physical-BC 门不放松，节点上限至少容纳全部父节点。
- 本入口只改 baseline 的 `modes` 和 `quadrature`，**RK steps 保持父值**。原模型虽允许另行合法 RK 精化，本条没有将这种额外数值变化混入完整 lower-mode 逐位端口比较。
- `mean_nodes` 始终来自真实父场，不能按新 M 重新套默认均值角点数。

随后仅写新 baseline、runtime 和 `input-plan.json`。runtime 只增加原 `traceFile`、`initialCheckpoint`、`chordMaxCorrections=3`，其中 checkpoint 为真实父场的最终 physical-H packet。源 port 如在 work 外，只作完整普通文件逐字复制并保留原引用，不修改父记录。

生成的两条命令分别委托：

- 已冻结的 `design/export_bounded_point_cache_port.py`，使用父 native sidecar 所绑定的完整原 chord source，生成全模式真实端口；私有 point cache 的改动仍是已执行、已绑定的准确字节。
- 已冻结的 `tail/prepare_native_complete_memory.py`，按目标完整 M/N/steps 和父 workers 建立独立完整 memory/staged-write scope，使用真实已编译 executable。

本入口不调用这两条命令。真正执行端口时仍须由实际进程 owner 管理，安装器和以后数值过程各自遵守原资源门。32 MiB 只用于小元数据及精确输入复制，不冒完整端口、前缀、native 历史文件或并发 RAM 预算。

## 第二阶段：真实返回后才生成数值 owner 命令

`finalize --input-plan ...` 重新核真实父场、完整来源和精确目录，不仅相信 plan 中的成功标签。它要求端口导出实际返回：

- 冻结 exporter 的实际返回码为 0；
- 原六项完整比较全部为 true：参数、cut、公共模式、公共线性 slopes、新模式总数、新 slopes 总数；
- 所有目标 slopes 有限，完整 `3,6,…,3M` 模式保留，公共 lower-mode 数据与原端口 binary64 逐位同；
- 原 source 全 inventory 与新的完整 clone inventory 准确对应，只有已声明的 recalibration 缓存字节和唯一 helper 增加；
- 原 exporter、client、完整八个 worker source、实际 command/config、实际 worker 退出及缓存记录均按原字节重核；
- 所有原线性 worker 完整退出且 nonlinear calls 为零；packed cache 限制只解释为已登记 backing 逻辑字节，不当实际 RSS 保证。

新 native scope 再经过已有 `verify_prepared_native` 和 `verify_parent_packet_sources`，要求目标完整 scope、父 workers、实际 compiled executable 和原 chord source 与 plan 一致。不会用新端口来代替 full-H，也不会把 source preparation 当作 native 数学接受。

只有上述真实返回齐备，才写 `owner-command.json`，直接调用原 `run_qr_fixed_support_actual_once.py` 和原 `qr_fixed_support_actual_step.py`：

- 明确 `--resource-mode complete-jacobian` 与独立 memory sidecar；
- 原 final physical-H checkpoint、全部未知、全部模式、均值、完整 native/J/height-J/audit/8 outer 门保留；
- 原模型负责完整节点/PPoly/参数与精确 lift；本 helper 不拟合新的 nodal cubic；
- 只准备 argv，不启动 owner、数值 child 或候补，不预宣称精化接受。

## 同一完整 g 的范围

本入口保持原 fixed-problem、物理背景、均值和所有不允许变化的参数。柱长、固定帽的参数、held 区和完整时间区间仍须由**同一个独立完整几何合同**贯穿 own1/own2、mesh、activity、C²、metric 和 time 证书。本入口没有生成、替换或认证该几何合同，不把仅有前缀/尾数值定义冒成已经付完的 11 图全曲面。

这也是频率输入的合法准备，并非频率收敛本身。真实新场必须返回原数值门，再分别完成原连续证书、同 g 的空间比较和时间精化。没有精确解存在性或 README 完成结论。

## 实际执行记录

候选源 `07968738…` 实际完成一次内存 compile 与四个子调用（top help、prepare help、finalize help、describe），四个返回码均为 0：

- 墙钟 0.8605561590011348 秒；
- `RUSAGE_CHILDREN.ru_maxrss=14592` KiB；
- 原回执 `fcf7482582b92b6ebe57e375ebe41450537b34e3af02de9ef791e46878019a89` 保留，不覆盖。

随后只明确缩小 cap/cylinder/time 的声明范围，并在 finalize 增补实际目录、完整分辨率和 trace 路径的重复消费核验。最终上述 `5832a9bb…` 字节实际完成一次内存 compile 和 describe：

- 真子返回码 0，stderr 为空；
- 墙钟 0.5540697560063563 秒；
- `RUSAGE_CHILDREN.ru_maxrss=13568` KiB；
- 最终回执 `aa6f2ff4f1ea894a150c30983b441e200530f21321bcfacaca8edfc2863ea0ca`。

这是来源与 CLI 的检查，不是实际父场正向执行，也没有重复之前的矩阵、native 或材料核夹具。

六份小回执都在：

`/workspace/library-files/held10-execution-7c4e33ee17de-20261129/dn-work-20261129-a/frequency-own-command-source-check-20261129-a/`

其中 `execution.json` 保存候选检查，`command-1.json` 至 `command-4.json` 保存各次真实子调用，`final-execution.json` 保存最终字节检查。完整科学原件没有修改或删除。

