# R299 独立同轨迹原完整 merit 选择组件接口

作者：OpenAI ChatGPT（amplitude agent）；日期：2026-11-15。对应[完整选择定理R299](../results/R299-same-normal-trace-full-merit-selection.md)。只有独立源码与调用合同；没有请求、实际父配方、工作流或科学运行。已经执行完的135及其冻结三源不修改。

## 文件

[Original interface specification, lines 6–10](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-same-normal-trace-full-merit-selector-interface.md?plain=1#L6-L10).

## 最小可调用API

[Original interface specification, lines 12–28](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-same-normal-trace-full-merit-selector-interface.md?plain=1#L12-L28).

## 保留原工作轨迹

所有原工作语句、工作 `current/w`、法向J/QR、内回溯、域异常处理及停止字符串按原顺序执行。四个原已有merit读取位置增加独立记录：

1. 直接种子的原merit；
2. 已形成的工作行原merit；
3. 原内试探完整字段已写出、内Armijo判断之前的原merit；
4. 原工作返回字段全部形成后的原merit。

只保一个完整影子state快照；只有严格更小的有限原merit才替换它。影子从不进入原normal迭代，不提前停止，不调用额外模型或J。全部原工作调用正常返回后才决定返回对象。

若原工作返回merit与影子最小值平手，保原工作state对象。没有有限影子时也保原返回；种子域失败、未捕获原异常或中断不从缓存伪造正常候选。复制/日志资源失败如实传播，不冒称科学拒绝或原轨迹完成。

选择器允许候选来自内层拒绝点或直接种子，因为这些点已经过原实evaluate的实际域检查且完整三项merit已形成；但它没有完整最终域证书或外接受资格。唯一接受仍由原外层完整三残差 merit/slope/.2 Armijo真实决定。

## 返回值与原记录的准确指代

返回值仍是完整原state字典，包含实际九参数、原三残差、全112右端、传递数组及原评价其余字段。采用完整快照，不能仅保存参数然后重新evaluate，也不能把目标写成残差。

原normal_record所有 `iterations`、inner trials、原评价错误及normal模型错误继续保留。新增字段为：

- `same_trace_selection_samples_columns` 和完整 `same_trace_selection_samples`：按原读取次序记录全部参数、残差、原merit、有限性、法向坐标与替换位置；原直接merit重复读数允许作为不同记录保留。
- `original_working_trajectory_return`：原工作末点的完整返回标量、原stop、误差和是否达到目标。
- `same_trace_full3_selection`：新schema `nine-control-completed-normal-trace-original-full3-minimum-v1`，包含原工作样本/选中样本、两个merit、平手规则、是否换点、原调用完成责任、零新增模型/J调用及有限排序边界。

若确实换返回点，`returned_parameters/equations/constraint_error/normal_coordinates` 与位移、相对步长、切向泄漏、目标容差旗标全部按所选state用原公式读回。原 `stop_reason` 保留但显式仅指原工作轨迹；不能把“工作轨迹达到目标”写成所选点也达到目标。

所选原merit另作一次原函数标量读回，并记录与缓存merit是否同word；它不是新的接受门。外层仍再读原merit，差异/异常/拒绝都按真实原门报告。R299的有限排序事实不冒充精确残差认证。

alpha=0路径保持原直接返回原点、无评价/无normal校正；不虚构一个已完成的影子选择记录。正常原外试探alpha全为正的二进制回溯值。

## 独立producer与reader必须显式接合

[Original interface specification, lines 61–77](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-same-normal-trace-full-merit-selector-interface.md?plain=1#L61-L77).

## 批次与停止范围

携带真实final radius的机制与135相同，包含原最后完整拒绝方向的quarter结果。原wrapper的0 accepted、非八方向预算stop、原旗标stop、异常、资源partial与运输失败stop都不变。最多32批、3600秒仅批间检查等是否采用，由主控明确新request；本文没有改变或启动这些预算。

对于同一已完成的normal调用，新增model.evaluate/J数为0；若换点会增加一次原3项merit读回和小维度返回诊断算术。复制和记录不是零墙钟成本。整条后继轨迹可能不同，不能宣称全链调用数不变或保证更快。

## 当前验证范围

[Original interface specification, lines 85–88](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-same-normal-trace-full-merit-selector-interface.md?plain=1#L85-L88).

