# 原固定度量完整 Jacobian 资源模式与实际来源接线

**本条是已实际检查的执行入口准备，不是新的固定度量场或课题完成结果。** 当前最高完整接受设计仍为 λ=.128；新严格 λ=.256/M32 的原度量门已拒绝。下面的固定 g 链必须从真正通过完整原门的 λ=1 最终物理场开始，不能用准备包或 design raw 代替。

## 1. 明确的第三资源选择

`qr_fixed_support_actual_step.py`、实际 child owner 及 first-anchor resolver 新增显式 `--resource-mode complete-jacobian`。原 `factor-only`、`prefactor` 及各自默认值保持。新资源源为 `qr_fixed_support_actual_complete_jacobian_resources.py`，预算源为 `fixed_support_complete_jacobian_memory_budget.py`。

新资源函数从原完整 prefactor `solve` 声明 14 处执行存储替换，逐项反替换准确恢复原函数文本。原 RHS、BC、完整 Jacobian、全部状态/参数/端点行、Newton 刷新、线搜索、自适应网格、原矩阵残差诊断、`solve_bvp` 参数和科学接受门保留。原两种资源源没有被改写。

新模式按原批次 8 填写完整 C-order node/midpoint 偏导张量，再直接生成原完整 CSR。原 `sys_jac` 返回后，先核全部 partial 数组弱引用及 backing 已释放，再进入 QR；原 CSR 经过完整字节校验，由同一个对象交给原全 QR，不分配第二份 CSR。原构造完成后映射全部 factor；每次原 solve 和完整矩阵 residual 诊断结束后均重新释放两个 store 的干净映射页。回调将完整生产者行放入 `assembly=row`，保留其 `kind` 字段。

每个原 outer 的完整执行合同、偏导统计和全部实际 CSR 装配行单独保存。读取器核实际 source、outer 顺序、完整区间/端点/参数列与释放统计。原 Newton 可以在第一次 Jacobian 前就因满足原残差门返回；此合法零-J 路径保留，且回执必须真的记录零次 Jacobian 和零 partial，不能仅由资源模式名称声称矩阵已经生成。

## 2. 构造之前的两处已证明死引用释放

在实际固定模型的原 geometry loader 加载原 material factory 后、原 `make_factory` 和新 core 构造前，安装已经独立证明及真值核过的 `material_support_dead_array_release.py`。它只在原最后读取之后删除局部 `angle` 和 `si`，没有改原三角函数、反解、完整导数、Gauss 求值或返回字段。

新 hook 只包裹当前实际原 loader，并记录实际 material/factory/loader SHA。成功完整物理输出后、最终自读 gate 前恢复；异常或 prepare-only 退出也在 `finally` 恢复并保存真实状态。没有把已构造对象之后的安装冒称节省了构造峰值。

## 3. 资源与子进程所有权

每个预算阶段在完整 partial/CSR/QR 估计之外保留原 fixed Flow 的 512 MiB 余量；外部 RAM 仍为 512 MiB，前缀磁盘预留至少 512 MiB，并随当前完整网格重算。所有四个真实资源 phase 均已命中对应预算。只允许实际匿名 RSS 的原有信用，映射逻辑长度不当可用 RAM。这些是调度估计，既不是后继峰值证明，也不保证共享磁盘未来不变。

等待观察覆盖有限 latest 文件，旧 full stores 在新 J 前必须真正释放。partial/factor owner 绑定实际 step；CSR owner 对应实际 disk policy 的源身份。本地 owner 等整个自有会话终止后才清理这些唯一 owned backing，保留科学 raw/physical/checkpoint。继承 CI 模式仍由原外层 owner 负责整个会话，没有另造逃逸会话。

## 4. Native 写盘责任另付

新 `complete-jacobian` 模式要求已经真实准备的 staged-write native manifest；旧两个模式维持明确 legacy 分支。新模式先只读核新 manifest 和原 kernel/完整 scope/全部来源，并绑定五个 native 资源源码。旧完整物理包的八个科学源码仍逐项按真实 SHA 比较；这些文件不含本次仅改 I/O 的 adapter，因此不能由“同 profile”代替实际一致性。

原完整物理结果先持久保存，再读取该次实际 native-run 目录的完整请求回执。其 ref 作为本次执行来源保存在 run，**不进入冻结 g 的 fixed_problem**。读取器从真实 runtime 的 traceFile 导出同一目录，重核所有实际 request 来源、长度与终态。没有用 512 MiB 前缀预留冒称覆盖未知次数的 native 历史。

## 5. 实际检查与范围

当前 13 个源真实 compile 通过；step/owner/anchor 三个 `--help` 及资源 `--describe` 均返回 0，实际约 1.625 秒、子进程最大 RSS 64728 KiB。14 处 storage 替换可逆还原原完整 solve。七个几何/C²/时间/Hessian 消费者只前向刷新依赖 SHA，去掉这些 SHA 字面量后 AST 与既有源一致；旧数学证明、43 项真字段检查均未重跑，历史 note 的旧 SHA 不回写。

构造前生命周期探针首次因准备脚本未加入真实原 bootstrap notes 路径而在 import 阶段失败；这次真实失败记录保留，未创建 core 或数值场。只给准备脚本补上实际原路径后，真实原 factory/material 载入、构造前安装和恢复均成功，四 phase 的预算调度也真实返回，约 0.593 秒、63080 KiB。没有为此修改科学源，也没有构造模型对象、组 J、做 QR、native 或 BVP。

另一次独立只读审查核了实际 producer 字段、零-J 分支、同 CSR/全 factor 生命周期、owner、恢复与 native 来源，未发现具体阻断。其结论仅支持这套入口与来源合同；当前没有 own 固定场、完整 native request 正向或 λ=1 接受的新增声明。全部实际源 SHA、命令与小回执引用见相邻 JSON。
