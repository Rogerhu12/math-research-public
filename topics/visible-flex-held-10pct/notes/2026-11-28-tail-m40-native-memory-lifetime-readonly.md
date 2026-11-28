# M40 原 native4／chord3／8outer 的完整对象生命周期检查

这是只读源码检查和整数维数推导。没有运行新的模型、尾部、BVP、Jacobian 或审计，没有更改既有科学源，也没有声称 λ=1 或 M40 完整尾已经返回。完整来源 SHA 见同名 JSON。

## 1. 正式入口已避免每段重复构造引擎

原 `resume_n4_tail/native_extended/prepare_recovered_native.py` 在安装前明确要求 `sparseGlobalSolve`、`engineCache` 和 `periodic-quadrature` 目录。其输入链为 shared → periodic → chord。实际已恢复的 `chord-source/scripts/950f-tail-stage-core.mjs` 在一个固定 DN 内以真实 `mu` 为键缓存引擎；`950f-tail-stage-split.mjs` 另用 `replaced` 集合，只替换每个引擎对象一次，并保对象身份供已有 cut/jet 闭包使用。

因此，在每物理 cell 的 `mu` 相同、当前八个物理 cell 的合同下，1152 个 shooting stage 共享至多八个 stage 引擎，而非各造一份。不得把刚才自动端口导出的未共享入口当作正式 native4 路径；继续显式使用已核 shared 源。

`frozen_flow_production.cpp` 的 main 按原顺序逐段读取；`run` 只在一个段的调用栈内创建 `Engine`。每个原并行 child 同时只有一个段的 Engine，完成后才读下一个段。完整 RK 状态和所有变分列都保留，但没有在四个 C++ child 中常驻 1152 个 Engine。`parallel_native_batch.py` 保原交错分段与最终全序恢复，Python 包装层仍会保全批输入和完成的 child 输出字节；这部分与段内 C++ 内存要分开计算。

## 2. 最大的可见多份保留在全节点稀疏线性助手

原 `nonlinear_tail/m3_sparse_shooting_deliverable/sparse_shooting_linear.py` 保持全部节点、状态和端点条件。设段数 $L=1152$，模式 $M=40$，每节点状态数 $K=80$，则总未知数为 $n=(L+1)K=92240$。

| 完整对象 | 精确规模或数值字节数 |
| --- | ---: |
| 所有段的 $K\times K$ Jacobian | 7,372,800 个元素；binary64 为 58,982,400 B |
| 原 COO 插入条目，删零之前 | $L(K^2+K)+3M=7,465,080$ |
| 三份有类型 COO 数组：float64 data、int32 row/col | 119,441,280 B |
| 同维数 int32 CSC 的数组上界，删零之前 | 89,949,924 B |
| tangent 模式的一份 $n\times M$ binary64 数组 | 29,516,800 B |
| 同一数组在 longdouble 每元素 16 B 的平台 | 59,033,600 B |
| 所有段 J 的 longdouble 副本，若每元素 16 B | 117,964,800 B |
| 原 native ABI 的完整 state/J/诊断输出 | 61,295,704 B |

这些是数组维数和字节公式，不是已测 RSS、SuperLU 填充量、cgroup 峰值或生产资源保证。未来真场仍须核实际完整段数和配置；本表没有假造新场。

当前助手的实际保留关系如下：

1. `json.load` 的 `x['Js']` 是完整 Python 嵌套数值列表；`np.asarray` 已另造完整浮点数组，但原列表一直挂在 `x` 上。
2. `row`、`col`、`data` 又各为 Python 列表，累计到全部 7,465,080 条。`coo_matrix(...).tocsc()` 返回后，这三个列表仍活到程序结束。
3. SuperLU、全 `Js`、上述列表和 JSON 列表相互重叠。之后还会创建 `JL`、`bl` 以及完整 tangent 多右端数组；全部原长双精度残差和两次改进仍然必要。
4. Node 的 `sparseGlobalSolve` 同时保完整原 J、待发送普通数组及 JSON 字符串。这里不是只有最后 CSC 的约 90 MB。

最小独立后继可保原矩阵、入口顺序和所有算术：先按原 $L(K^2+K)+3M$ 规模预分配有类型 COO 数组；逐段仍使用原 `(-ratio[j]*Js[j]).ravel()`、原重复行列顺序与全部边界项；保原 `coo_matrix(...).tocsc()`、`eliminate_zeros()`、SuperLU 参数、两次改进和完整 backward-error 门。`Js` 转换完成后只释放 `x['Js']` 的旧列表引用；CSC 完成后释放三份已消费的 COO 输入引用。这里没有删模式、丢参数、改边界或改变线性算法。实际原包对照若以后执行，应记录其真实范围，不能以本条源码推导冒充已经运行。

## 3. Node 上一响应的完整 J 没有后续消费者

`950f-tail-stage-port-v3.mjs` 在收敛时令 `last=sol`。`sol` 含 `linearizedFlowJacobians`，所以前一次完整 1152 段 J 会跨请求保留。逐个核完本文件，后继只读取 `last.states` 和 `last.jets.height[0]` 以形成新初猜；不会再次读取上一响应的段 J、audit 或 graph。

可在独立 worker 来源中，在原 full-J、height-J、audit 和完整原响应序列化均完成后，将跨请求状态限为原完整 `states` 和原 `jets.height`，并在其最后使用处释放当前完整 `sol` 引用。所有完整原 native 输入／输出和现有 checkpoint 仍保留；没有取消 fresh-final-J，也没有把旧 J 当新导数。这至少去掉一个逻辑上无需跨请求保留的完整 J 容器；实际 GC/RSS 是否立即下降不能由源码预言。

原 chord 内的 `cachedJ` 在真正的 chord corrections 中必须保留。仅在确定进入下一次 `fresh()`、旧 J 不会再被消费的边界，才可研究释放旧 `cachedJ/last`，避免新旧整包重叠；不能在 chord 仍用旧 J 时清掉它。此处还没有实施改动。

## 4. 审计角表可以复用，但没有发现无限累积

原 `createCompactTailDN.audit` 每段重新调用 `createMomentumPhysicalJetEvaluator(c.engine,{spacing})`。该工厂仅固定频率、cos/sin 表和真实 engine 引用；返回函数的所有场、root、RHS、SPD、逐角诊断都在每次调用内部新建，没有跨调用的状态缓存。故同一固定 DN 内按真实 engine 对象建 WeakMap，只复用工厂结果，能够把重复角表构造从每段一次降到每引擎一次，并仍原样计算全部采样和诊断。cut 的原 evaluator 已是同一用途。

这主要减少分配与三角函数重复工作：当前循环并没有把 1152 份 evaluator 收集进长期数组，不能把累计分配量写成真实常驻峰值。native 静态缓存另保留 `points.values`、每段 coefficient Buffer 和完整 template 的重复表示，但 `inspectStage` 也消费它们；要缩减时须由 template 精确按字节恢复原 inspect 接口，不能直接删字段。其优先级低于第 2 节的全局 Python 对象。

## 5. 外层范围与接入顺序

原 portable 只创建一个持久尾 worker；八个 outer 是顺序交替的完整前缀／实际尾过程，不会同时创建八个 worker。Python 客户端只缓存一个实际响应；Node 的 graph cache 是 WeakMap，未发现累计所有 outer 的强引用列表。现有完整前缀 partial/CSR/QR 资源层与逐请求 native 写盘门保持原合同，不能把其中任意一个称为整个尾求解的内存上界。

建议首先接第 2 节独立完整稀疏助手，再接第 3 节 worker 的最后使用引用清理，最后复用第 4 节只读角表。每项都应明确新的实际执行来源，保持原 native4、chord3、8outer、完整 H、全部 J 列、原域与归一残差、fresh-final-J、height-J 和 audit。既冻源码和旧阳性结论不改；本条本身不新增测试或审批门。
