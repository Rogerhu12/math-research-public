# 原跨模割线的完整参考几何复用入口

**可信度：源码准备，真实 compile/help 通过；没有执行新的预测、物理参考检查或 BVP。** 当前主求解继续使用同一原问题，本文不把它的中间 Newton 状态认作新的接受锚。

## 1. 具体缺口

原 `resume_20261126/material_design_cross_mode_secant_predictor.py` 在左源低模、右源高模时，先重建左源完整 lift，再执行固定左源的有限参考六 jet 检查，最后直接在新共同计算网格评价原保存的 cubic 与完整 lift。原参考检查同时处理 16 个径向样本。

已实际完成的 `.128/M24 → M32/N1024` 右侧 lift 位于：

`held10-design-work/R87-strict-mapped-continuation-small-reference-batches-20261128/attempt-000-two-source-mode-secant/right/lift.json`

其 SHA 为 `1ecf8969df25740b0e861b0c35762c0bb6945c0faaedafb4ebd3a10eb4ce0868`，真实 source run 为 `683d916f31de1406defc42fd7630efdc127aaf093e529ed7ab8b2030c1ec7d9c`。该参考检查已覆盖 101 个径向样本、3104 个角样本，七项 position/psi/psi_psi/s/s_psi/s_s/rho 均通过原 `1e-7` 门；只包含原有限参考 jet 范围，不含新 mean 积分或连续 Cartesian 误差证书。

原 `both_source_lifted_secant_v3.py` 不能直接用于下一右源已为 M32 的相同目标模数：它要求目标模数严格高于右源，而且其 nodal 复用分支要求旧共同网格逐字相同。保存的 `lifted-source-nodes.npz` 只有 x/y/p/pscale，没有新的完整 cubic。对自适应网格插值这些旧 nodal 值，不能冒称原完整 lift 的精确重评。

## 2. 独立窄入口

新源：`scripts/resume_20261128/analytic/cross_mode_secant_reuse_complete_reference.py`。

SHA：`22d27a58236eb60d20d3c52e80d619c62337becf6026028b9369825ff4ab40c6`。

原 cross predictor 的 `predict` 与 `evaluate_lifted_left` 函数体保持原样；新入口只替换它在本进程内调用的参考检查函数。原源码文件不改。

- 显式给 `--validated-left-lift <lift.json>`：核真实 left/right 的 `accepted_original`、原 source run/raw/physical、原及目标模数/角数、source mean、实际 delta 和全部参数尺度、目标 port 字节、原五个源码 SHA、原检查函数与已执行 block2 函数 SHA，以及真实保存 lift/grid 的完整哈希。旧目标 port 与新目标 port 可是不同路径，但两份实际字节必须具有同一 SHA。
- 在原调用点再次核真实 old/new 模型、完整参数、source 节点、目标 pscale、完整 inlet 差、source phase、字面径向 chart、物理 meridian 端点和原样本数。只复用该固定左源已经支付的同一有限参考门。传入不匹配 receipt 时直接报错，不静默 fallback。
- 不给此参数：执行原全部参考样本和六 jet 表达式，仅把同时径向批数由 16 改为 2。这是新来源需要的完整参考检查路径，不冒称 block16 与 block2 逐位相等。
- 两种路径随后都执行原 `evaluate_lifted_left`：在新的实际共同网格，用原保存 PPoly 直接评价全部状态，再加原完整 lift；新右源直接评价它的原保存 cubic。旧 lift 的 y 不参与新网格的构造，也不拟合新 cubic。
- 生成对象始终只是未接受初猜。原源合同、完整未知、全部参数、原 extrapolation 和目标 BVP/domain/RMS/BC/metric 门不变。新 `complete-reference-execution.json` 及 predictor 元数据区分复用与实际重算，保全部实际源码身份。

CLI 与原 cross 入口相同，另有可选 `--validated-left-lift`。必须等真正新的 accepted right run 出现后才调用；当前没有为此造一个接受锚或启动下一个目标 BVP。

## 3. 本次实际检查

工具 `a6f442` 真退出 0：源码 `py_compile` 通过，`--help` 返回 0；只读既有 receipt 身份，没有物理求值、完整 J 或求解器调用。完整小回执为同名 `.json`，SHA `d613608a0dd4f11b4cabd9481c2c16bb8523027c09a855a691b45ffd8be7942b`。源与回执足以复核入口准备范围；本条不是新的数学或数值接受结果。
