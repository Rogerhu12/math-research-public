# 同点完整 CSR 接入原 incremental QR 的独立来源适配

日期：2026-11-29。范围：源码与实际模块安装／恢复核验；尚未在本条执行 retained CSR 的实际首 Jacobian 消费。

## 1. 当前真实状态及必要改动

原 $\lambda=0.512$、$M=48$ 的完整计算在第三个 QR 构造阶段以原 child $-9$ 结束，owner 已真实 join 且 remaining 为零。第三份完整 CSR 已完成原装配和原一次零元压缩；第三个 factor 没有完整返回，其未完成临时文件已由原 cleanup 处理。本条只消费以后仍须验证的完整 CSR 候选，不能复用未完成的 factor。

原候选是：

- `M48-lambda512-incremental-full-J-20261129-a/original-prefix/retained-complete-CSR-candidate.json`，SHA `16605a70216d5d4d24f9a3ff475f6480e7b6692bb0b6a6470df6a9a1667c689d`。
- 同目录第三个完整节点检查点，SHA `445dc0a1319fc609374c50c6bfd39b36dc15160795a79b758143e4a48623a883`。它包含全部 $1717$ 节点、$145$ 状态分量、$48$ 参数和原完整参数尺度。
- 已实际逐字段 C 字节核同的完整 C-order 初猜，SHA `c7c3c8a341a17b5efaa9608ce9c29e9cacc7cb53e47d83db88b21c77caea411e`。其原存储回执 SHA `096cfc836035ccb22718a915783913e9c80770ef24faa68ed2680c7bb4b03260` 保持原件；独立补充身份回执 SHA `a001d094db89444b43d9028159195b9d1821fa7e064984239ef2c87d36f2c155` 加入原候选、实际 utility 和真实已返工具来源。

这些是未接受的完整科学状态。原候选的 `safe_for_reuse=false` 不改写；前述工程终态与过去 27 次 Frenet 域拒绝均不能当成数学无解或改变 $\lambda$ 的依据。

原完整读取器 `retained_postprune_csr_restart.py` 已实现同点、来源、原预算及完整 CSR 校验，但其 adoption 入口针对旧 postconstructor/tmpfs 包装。原 relocation 后继又要求真实迁移记录。这次普通 ext4 原地借用没有迁移，而且实际类是 `complete_incremental_active_page_factor.ActivePageIncrementalBlockQR`，故新增独立来源文件 `incremental_postprune_csr_restart.py`。旧来源均不修改。

## 2. 原完整读取与首 Jacobian 门保持

新 `Replay` 直接继承原 `ee65a76e…` 读取器以下七个方法，实际 source-only 核实其方法对象相同：

`_validate_layout`、`_validate_sources`、`_validate_identity`、`_validate_arguments`、`_verify_current_state`、`_load_verified_matrix`、`first_jac`。

因此保留原候选全部科学输入、实际 old command/source inventory、完整节点及 $h=\Delta x$、参数和尺度、原 full pre-J 节点保存及实际资源允许门。新委托命令仍须是原 `ef4906f…` integral 入口和逐项核同的原科学参数，只有原已证明逐值相同的 literal restart 与新输出目录改变。

第一次原 `sys_jac` 的替换位置仍在原完整节点及预算门之后。到该实际边界，原读取器才只读映射旧 backing、重核有效 `data/indices/indptr` 全部三个 SHA、全部 data 的有限性与零元不存在、索引／行指针完整合法性及 backing 身份，并比对同一点的全部 $x,Y,p,p_{scale},h$。这次源码检查没有执行其中任何大数组操作。

只有该首调用可以返回验证后的完整旧矩阵；此后每一次 `sys_jac` 原样委托原完整新装配。新的 Newton 调用从完整原状态启动，重新使用原 RHS、BC、域检查及接受流程；不声称恢复旧迭代计数、旧 chord 内部状态或旧 factor。

## 3. 唯一新增 adoption 接点

`7633d686…` 的真实 `_ACTIVE_INIT` 通过同一个 `disk_policy` 模块的 `adopt_store_for_before_qr` 属性选取 store。新适配器临时替换这个实际属性；不替换模块对象，不克隆或修改 constructor code object，也不修改原 record/page 回调、完整 solve、残差或 refinement。

仅当矩阵带有原读取器已建立的 retained-store 标记时，dispatch 要求：

- 调用者就是原 `_ACTIVE_INIT.__code__`，owner 是实际 active incremental 类。
- matrix/store/Replay 三方弱引用身份完全一致，只有一次已消费的首同点矩阵，维数仍为原 $n,m,k$。
- 全部三个数组只读、真实完整 hash 核验已完成。
- 历史原零元压缩次数为 $1$，本进程执行次数为 $0$，原 verified-identity `eliminate_zeros` 尚未调用。
- 输出 factor 路径属于本次新 outdir，原 disk spare、页分块约束和真实 `before_factorization` 回调保留。

历史的一次 prune 与本次零次执行分别记录。原构造器调用原 `eliminate_zeros` 位置时，只能在已完成全 data 零元检查之后执行一次经验证的恒等操作，并在原 `before_recursive_QR` 边界恢复 instance 方法。这样满足实际 active 页边界所需的 `original_zero_compactions=1` 和 readonly 合同，同时没有把本次零次操作伪记为新压缩。

不带 retained 标记的矩阵原样委托原完整 fresh adopter。旧 backing、owner、layout、candidate 和科学状态均不改动、不复制、不删除。旧 CSR 不抵扣新 outdir 的磁盘预算，也不给逻辑 mapped RAM 信用；选定 `8593fa9c…` 资源预算、原完整 initial edges、finite 扫描、全部 factor、solve 和 refinement 仍实际执行。

## 4. 与实际外层的安装及恢复顺序

公开 API 为：

```python
replay = Replay(candidate_path, storage_identity_path,
                [python, "-u", original_integral_entry, *science_args], outdir)
event_record, restore_event = replay.install_budget_event(actual_b231_module)

# 由原 15a 外层先选择真实 incremental assembly 和两个原预算对象。
restore_resources = original.install_resource_choices(resource_record)
restore_adoption = replay.install_adoption(actual_7633_module)
```

最终依次恢复 adoption、原资源选择、event。新代码对当前属性的唯一 owner 身份作严格检查；不把逻辑“restored”字段代替真实函数／模块身份。

设计方独立薄 outer 负责真实 terminal、first-start、command/candidate 等来源的补充入口核验，并保留 `15a42bd4…` 原 builder/provider code object；本条不冒称该 outer 已运行，更不冒称当前 BVP 已恢复。

## 5. 本条实际已执行核验

实际工具 `8812ab` 返回 exit $0$，wall time $1.953520037$ 秒。完整外部回执：

`analytic-incremental-retained-CSR-source-check-20261129-a/report.json`，SHA `93f8de4ac6c044b898f782c17a633d6a4c7c1a61a0dbf231330e72846421b576`，10598 字节。

实际完成：

- 新源内存 compile、真实 `--help`、真实 `--describe`。
- 导入真实原 `15a` 对象，安装其三个资源选择，再安装新 adoption；核原 active constructor、完整记录和 solve code object。
- 安装原 `b231` 之后的首 J event callback，仅推导完整 main 文本并 compile，核精确替换仍位于原门之后。
- event、adoption、原三资源对象全部真实逆序恢复；核函数对象、模块对象和私有 callback namespace 均复原。

这次检查没有读取 candidate、节点场或 CSR，没有创建矩阵，没有调用任何 core、模型、RHS、J、QR、BVP 或 audit。adoption 的 retained/fresh 调用计数均为 $0$；首 J 未尝试、未消费。没有重复旧矩阵测试。上述完整科学读门仍是未来真实首 J 必须支付的责任。

