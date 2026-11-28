# R87：完整存储续算的数组生存期入口准备

这两份新入口在执行环境不可用期间准备，仅保存小文本源码；**尚未编译、执行完整 RHS/J 或启动 BVP**。相邻 [准备记录](2026-11-28-design-r87-complete-J-lifetime-prepared.json) 给出精确 blob/SHA、原输入与待执行边界。

## 对应的实际问题

上一完整存储入口 `1310` 在首次 Jacobian 前真实返回 −9，只有初域通过；新完整偏导张量/CSR/QR 路径没有进入。其内存限制文件不可读，故原因未知。原 RHS 本来已按 8 个径向节点分批，后继继续保留该分组。

材料核心的原 `_support_fields` 在三角数组形成后不再读取 `angle`，在完整 `phi_p` 形成后不再读取 `si`。独立 adapter 只在这两处删除已死局部引用，保留每个原表达式、全部参数、Gauss 求积、反解迭代、返回字段与缓存行为。解析代理对当前真实 32 参数和 13 个原 Gauss 角点完成了 **43 项逐字/逐值相等核对**，没有求 Jacobian 或 BVP。该小核不冒充后继全场运行。

## 新接线

`prefix_complete_jacobian_lifetime_driver.py` 委托已冻结完整存储入口，在实际 factory 模块加载后、新 core 构造前装上述 adapter。它对原来就会执行的完整 RHS/BC 调用记录开始与返回，并在返回的 finally 中调用已核的 `collect_and_trim`。所有活数组和物理缓存保留；不增加模型调用。新增相位日志固定为两个 1 MiB 分段，归入已有 48 MiB 日志预算。原 RHS/Jacobian 分组均为 8。

`launch_complete_jacobian_when_available_v2.py` 只修正原 launcher 的真实清理字段 `remaining_live_members`，并在真实 join 后为确有完整装配回执的自有 CSR 保留候选。该候选仍是 `safe_for_reuse=false`；正式复用必须另核当前三数组 SHA、全量状态/源/网格，以及 prune 后有效长度和一次性语义。当前 `1310` 没有此类候选。其他 partial/factor 存储仍按原 join 后所有权合同清理。

原 $97ec\ldots$ 完整未接受的 1185×97、32 参数输入、$\lambda=.256/M32$、全部物理参数、RMS $2\times10^{-7}$、物理 BC $2\times10^{-9}$、metric $10^{-6}$、全部域/模态/节点门继续保持。最高实际接受锚仍为 $\lambda=.128/M24$。本条不登记新的数学结论或接受结果。
