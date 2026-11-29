# 完整时间、Hessian 与时间精化的独立来源版本

本条修复两个实际可重现的来源绑定阻断，并将受影响的五个入口闭合到同一明确版本。**它没有执行任何场证书或时间精化，没有构造 core、求积、BVP、完整 J 或 native 尾。** 原五个文件、原检查记录和原科学门保持原样。完整 SHA 与真实 source-only 回执见[小记录](2026-11-29-analytic-complete-time-source-v2-preparation.json)。

## 两个真实阻断

原 `qr_fixed_prefix_time_bounds.py`（`3da50e79…`）要求完整前缀 C² reader 的旧 SHA `b1cab1a0…`，而同路径已发布文件为 `44d8eec5…`。这次只读核将 reader 内唯一的 pair-gate SHA 从当前 `9fb2d61f…` 逆回旧 `c4e72043…`，所得完整字节 SHA 恰为 `b1cab1a0…`；reader 的数学正文没有随该来源更新改变。原时间入口漏掉了这一依赖的后继绑定。

原 `qr_fixed_actual_linear_time_certificate.py`（`96102b02…`）仍要求 Hessian producer 的旧 SHA `3eec20c0…`，而同路径实际为 `ce42c947…`。其 `Inputs.checked` 在任何真实证书输入读取之前就会拒绝。修复最终 collector 一处不足以修复上游前缀时间入口，因此本条显式连接整条依赖。

实际 source-only 检查对两份现存文件分别调用原始来源门，两次都得到预期的 `ValueError`。这是 **2026-11-29 04:24:56–04:25:01 UTC 的源码绑定拒绝**，不是伪造接受场后的数值失败，也不改写旧执行历史。

## 五个独立入口

| 新入口 | 唯一业务变化 |
|---|---|
| [qr_fixed_prefix_time_bounds_v2.py](../scripts/resume_20261128/tail/qr_fixed_prefix_time_bounds_v2.py) | 将完整前缀 reader 明确绑定到当前 `44d8eec5…`。 |
| [qr_fixed_complete_time_bounds_v2.py](../scripts/resume_20261128/tail/qr_fixed_complete_time_bounds_v2.py) | 导入并逐 SHA 绑定上行新前缀时间入口。 |
| [qr_fixed_complete_spatial_hessian_v2.py](../scripts/resume_20261128/tail/qr_fixed_complete_spatial_hessian_v2.py) | 导入并逐 SHA 绑定上行新完整时间入口。 |
| [qr_fixed_actual_linear_time_certificate_v2.py](../scripts/resume_20261128/analytic/qr_fixed_actual_linear_time_certificate_v2.py) | 两个 producer 的文件名和 SHA 指向上述新完整时间、Hessian 来源。 |
| [qr_fixed_actual_linear_time_refinement_v2.py](../scripts/resume_20261128/analytic/qr_fixed_actual_linear_time_refinement_v2.py) | 将数值时间诊断所要求的真实时间 producer 路径指向新版本。 |

五份文件分别增加明确的前驱来源说明，除此之外共 **10 处**受控字符串替换。每份都已经将全部替换及新说明逆转，恢复与原文件逐字节相同的内容，并核原完整 SHA。原数学表达式、区间公式、域覆盖、接受条件和错误分支未改。

数学报告 schema 保持原值，因为它们的数据结构与证明语义相同；每份报告的实际 `source` 路径与 SHA、依赖 `source_hashes`、producer 文件名检查均采用这次真正执行的版本。新入口不会把旧 producer 的报告重贴成新来源。原入口仍可审读，未被覆盖或静默放行。

## 当前 Hessian 是否满足完整 consumer 合同

这次逐段读取了当前 `ce42c947…` Hessian producer、完整时间 producer、前缀 reader 及最终 collector。新 Hessian 仅换到新时间 provider；下列消费责任保持原正文。

| 合同 | 当前 producer 的支付位置与含义 |
|---|---|
| 实际 own 固定问题 | 原 `accepted_pair` 对同一 own return 作身份验收；`actual_source`、`fixed_problem`、原源树、完整参数及最终 physical-H 身份一致。此同源调用不冒一次收敛差。 |
| 真完整时间输入 | `complete_time_contract` 要求实际 completed 状态、全部 11 个 component、空 pending、全域覆盖及 source 复核；缺少任何条件即拒绝。 |
| 同一个 atlas 和完整尾 | prefix、cut、bundle、complete definition、公共 node index、全部原尾证书与 canonical marker 逐项对齐；原完整谱及完整有限 height mean 保留。 |
| 完整坐标 Hessian | prefix 的完整物理坐标二阶 jet、全部 finite-tail span、deep collar、inner annulus 与 Cartesian 双盘均进入；没有以法曲率或采样值代替完整向量 Hessian。 |
| 全域和归一 | 每段严格相邻、完整终点与 span/stage 数核对；输出 `H2_exact`、`gamma_exact`、`B2_exact`，并核 `B2 <= gamma * H2`。 |
| 完成时来源复核 | 时间与前缀回执、完整源场、tail packet、native manifest 及实际数学源码再次按字节核验后，才写 completed 状态。 |

最终 collector 仍要求同一真实 field 的时间、Hessian、全 metric 和全 geometry 四项完成结果。它仍使用原严格 metric 门、原 reach/diameter 门、原完整正支撑几何推论和保守 `gamma * H2`；不因本条来源修复减少任何数值责任。

## 真积分定义与有限查询的边界

前缀 reader 明确把保存的 Hermite、Fourier、chart、lift 权重、投影与 cut 系数当作字面有限定义，并从实际完整支持系数的真 R53 oracle 获取核心角界。其元数据要求 `true_period = 2*pi/3`、零相位专化、完整同支持系数和同窗口参数；`source_initial` 始终是字面已存投影。独立给出的有限 GL position、tangent 与 curvature 并没有被宣称互为该有限点函数的导数。

[R98](../results/R98-linear-time-refinement-complete-c2-and-relative-metric.md) 和 [R99](../results/R99-linear-time-complete-embedding-curvature-and-reach.md) 的时间误差与几何传递继续作用于这个声明的真积分场。完整时间 collector 的 `finite_GL_position_derivatives_substituted=False` 与 `true_integral_field_is_definition=True` 保持，数值时间诊断仍分别报告有限查询；本条不会把它升级为一个有限 GL 误差证书、机器精度时间收敛或空间 Cauchy 结论。

另一个独立执行事实需要保留：前缀时间入口的原 `make_target` 仍会调用 `model.load_model` 和 `obj.initial(parameters)`，然后构造原 `FrozenTarget`。因此未来真正执行前缀时间界时，不能仅凭旧模块说明中“不作角积分”的措辞，宣称绝不触发原 initial 的 core 构造与查询。它不改变所验证的目标 g；本条保持该原执行正文，不把尚未消除的额外初始化算作已经优化。此次 source-only 检查没有调用该函数。

## 实际检查与未执行范围

实际子进程返回 **0**。五份新源内存编译、五个 CLI `--help` 全部返回 0；16 项当前实际来源 SHA 核对通过，新 prefix/time/Hessian 模块对象链和 numerical-refinement producer 路径一致。五份完整逆向字节及 AST 检查通过，完整 11-component 名称顺序一致。两处旧 pin 的真实拒绝保留在回执中。

检查本体耗时 **4.740839885 秒**，self 峰 **64028 KiB**、help 子进程峰 **63456 KiB**；外层实际 child 执行共 **5.008096849 秒**、峰 **64156 KiB**。没有读取任何 completed field certificate，没有构造正向替身或调用数学模型。这一返回只说明当前源码和来源接线成立。

后继仍需真实 λ=1 DN、同 g 的 own 场及其完整 prefix/cut、全尾、全 metric、全 geometry、全时间和完整坐标 Hessian。只有这些实际输入齐备，才可运行新 collector 并分别完成真正的数值时间精化。当前没有新完整曲面或 README 完成宣称。
