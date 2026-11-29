# λ=.512/M48 的真实 Frenet 域回溯与原 Newton 刷新观察

**可信度：已完成原执行事件的只读观察，以及原源码规则核对；不是新的模型计算、BVP 接受证明或无解结论。** 本条固定的是原 phase 日志截至 2026-11-29 05:14:48.718868 UTC 的完整记录前缀。它不包含其后的执行，也不将仍会追加的原日志称为不可变原件。

## 1. 观察边界与实际输入

本次生产来源为 `M48-lambda512-incremental-full-J-20261129-a/original-prefix`，原配置 λ=.512、M48、angular1536、tol=2e−7、bc_tol=1e−7、physical_bc_tol=2e−9、max_nodes6000；读取的三个完整 checkpoint 都有 1717 个节点、145 个状态分量和 48 个参数。先前真正接受的 continuation 锚仍为 λ=.256/M48。本条不改变该状态角色。

根协调者从已读取的原文件精确截存前 101140 字节，验证 SHA 与完整换行边界。外部不可变观察原件为：

- `ROOT/analytic-lambda512-domain-backtracking-observations-20261129-a/completed-phase-prefix.jsonl`：101140 B，SHA256 `611b997799adfa0665a2f7ee3c443c98db2b4c2c734a558bf2ce3e4c5c937746`。
- 同目录 `observation.json`：2129 B，SHA256 `f761a7b24c560c327427527508b2d8e2bdfb84f48f4d63f24ea549686870b77b`。该回执记录截存时刻 05:19:44.913035 UTC、原文件路径、完整记录边界和未调用模型/RHS 的范围。

这里 `ROOT=/workspace/library-files/held10-execution-7c4e33ee17de-20261129`。前缀含 120 条完整原记录，最后一条是 BC ordinal5 的正常返回；不是整个未来 trace。相邻小 JSON 保留原生产 command 的来源引用、源码 SHA 和三个已读 checkpoint 的标量身份。没有将场、矩阵或全部参数向量写入仓库。

## 2. 已完成事件说明了什么

此前原 `initial_domain_pass` 在完整 1717 节点输入上真实返回。上述 phase 前缀随后累计记录了 54 个完整 RHS 返回，其中 27 个记录携带真实 `FloatingPointError`，27 个正常返回。全部 27 个异常消息都是 `Adaptive Frenet domain failure`。它们自然分为前 16 次和后 11 次，与下面两个阻尼步的回溯深度相符。

原便携入口只在拒绝累计计数为 1、2、3 或 2 的幂时打印 `domain_rejection`。因此原 `events.jsonl` 中的 6 条稀疏消息不能读成“只拒绝了 6 次”。本条的 27 来自完整 phase 前缀中的实际异常返回，既不补造未打印试探，也不重算它们。

| 原 Newton 局部轮次 | 使用的完整 factor 次数 | 已接受 α | 完整 checkpoint SHA256 |
|---|---:|---:|---|
| 0 | 1 | 1 | `0fdb57c3c0f6cb794215a0ca3a6d05b86c7ea1167aa939e0edf74c89923fdc76` |
| 1 | 1 | 2^-16 | `08b1d470e73f9af79810835c0418a5bf2ab6648ebb502d813a40d639a84d75e1` |
| 2 | 2 | 2^-11 | `445dc0a1319fc609374c50c6bfd39b36dc15160795a79b758143e4a48623a883` |

三个文件分别为原 out 中的 `unaccepted-nodal-after-newton-call0001-step0000.npz`、`unaccepted-nodal-after-newton-call0001-step0001.npz`、`unaccepted-nodal-after-newton-call0001-step0002.npz`。这些 SHA 是原完整 checkpoint 回执的身份；本次未读取数值数组重新验算。第二、第三个 checkpoint 与相应 `unaccepted-nodal-before-jac-0002.npz`、`unaccepted-nodal-before-jac-0003.npz` 的已记录 SHA 相同。原 checkpoint 明确标注 `accepted_bvp=false`、RMS/metric/physical BC 尚未支付；只接受一个 Newton 试探步不等于接受整个 BVP。

## 3. 负数对应的准确原约束

原 `950f-prefix-adaptive-chart-bvp-v2.py` 的 `Flow.frame` 使用当前试探曲线的角导数，计算

$$
d=P_\psi,\qquad \ell=\lVert d\rVert,\qquad T=d/\ell,
$$

$$
n_v=P_{\psi\psi}-\langle P_{\psi\psi},T\rangle T,\qquad
\kappa=\frac{\lVert n_v\rVert}{\ell^2},\qquad
\alpha_{\mathrm F}=-\frac{a'}{a\kappa},
$$

并在取平方根前要求

$$
\mathrm{margin}=1-\alpha_{\mathrm F}^{\,2}>0,\qquad
\ell>0,\qquad \lVert n_v\rVert>0.
$$

异常消息打印的是 `float(min(margin.real))`。本次已记录负值说明该平方根余量本身已足以拒绝试探；并不由这条消息额外推出另外两项的独立数值。第一组首值为 −0.48197167033430954，第二组最后已记录值为 −8.799586727696465e−06。

这个量不是材料支持半径 ρ、角图可逆性 ρ 或最终 relative metric 误差。它是**首先报错的 RHS 分块**内的最小余量，原调用在该处中断，不能称全试探场的全局最小值。本次 phase 记录显示既有 1717 节点调用，也有 1716 中点/离中点调用；没有记录坏点的 s、ψ 或最小值索引，故本条不作位置归因。

便携入口的 `install_rms_domain_guard` 还在每个原 collocation tuple 后，调用同一 RHS 检查原 RMS 的两个离中点样本。这不更改 collocation 残差或 merit；域无效的试探继续由原 Newton 拒绝。因此接受的试探不仅通过网格节点处的原域检查。

## 4. 刷新完整 Jacobian 的确切规则

原 `f6curve_domain_newton.solve_newton` 每个方向尝试

$$
\alpha=2^{-b},\qquad b=0,\ldots,20.
$$

遇到 `FloatingPointError` 就拒绝并继续下一 α，不截断平方根、不修改几何量。通过域后，用同一完整 factor 对试探残差回代，要求原 affine-invariant merit

$$
\mathrm{cost}_{\rm new}<(1-0.4\alpha)\,\mathrm{cost},
$$

其中 cost 是回代步的平方范数。原 accepted tuple 赋值之后直接执行 `refresh=alpha!=1.`。故第一步 α=1 后复用 factor1；第二步 α=2^-16 后重新计算完整 J2；第三步 α=2^-11 后进入完整 J3，完全由原规则产生。它不是资源包装额外触发的刷新。

`accepted_newton_nodal_checkpoint` 对实际原 Newton code object 作精确来源核对，只在原 accepted tuple 后加完整状态写出。已读三个回执均保留 `original_bytecode_identity_checked=true`、原算术语句顺序保留、额外 RHS/J 次数 0。执行代码还含已登记的先释放旧 factor 的存储语句，不改变上述接受或刷新规则。

原单次 Newton 调用最多循环 24 轮，最多取得 8 个 fresh factor；后者只在需要 refresh 时检查。21 个 α 全部失败、或该局部预算到达，只会返回当前状态给原 SciPy 外层，不自动构成整个 BVP 失败。SciPy 随后仍计算原 RMS/BC，按原残差规则对 `tol < rms < 100*tol` 的格插入一个节点、对 `rms >= 100*tol` 的格插入两个节点。真正的 status、raw 保存和后续 audit 必须等待原调用完成；局部小 α、`no_step` 或初始写出的 `solver_success=false` 都不能代替最终状态。

## 5. 原策略在真实终态后的最小分流

本条只说明已有规则，不启动或预制新的候选。

- 真正完成并通过全部原门：接受 λ=.512，按原逐 stage 协议继续。
- owner 已真实 join、无残余，最终 raw/status/error 可识别为非工程性的 solver/域/BC 不收敛：原 continuation 的步长二分分支可从真正 accepted λ=.256 返回，下一目标为 .384；失败候选不升级为 accepted 锚。若届时有更近的真实 accepted 锚，则使用那一实际锚。
- solver、RMS、physical BC 均通过，完整 raw/physical 已保存，仅 metric 超过 1e−6：原分支保持同 λ，完整升模；该场只作为初猜。
- −9、ENOSPC、未知进程中断、缺少终态或明确工程错误：不据此二分 λ，也不将其写为数学失败。原 stage-control 的工程退出分支先于数学 continuation 分支。

上述分流来自原 lifted-secant controller 和其明确工程包装；当前执行是独立逐 stage，未冒称正在运行旧 controller。此观察没有产生当前 λ=.512 的全门接受、无解、全域定位或失败终态结论。原唯一生产进程及所有冻结科学源均未修改。

## 6. 源码依据

相邻 JSON 逐项给出完整路径、SHA256 和读取范围。主要依据是原 `Flow.frame`、便携入口 `traced_fun`/`install_rms_domain_guard`、原 `solve_newton`、完整 accepted-step checkpoint、原 SciPy `solve_bvp` 外层以及原 lifted-secant 的 accepted/metric-only/二分分支。它们的来源核对和事件读取没有调用任何模型、RHS、Jacobian、domain 或新的 audit。

