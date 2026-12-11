# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：a109bec993b14beab9313cfc34f4c234668f8615。

## 近期已证明

- [**R2119-many-actual-auxiliary-detections-or-exponentially-deep-poles-for-nonintegral-original-points**](results/R2119-many-actual-auxiliary-detections-or-exponentially-deep-poles-for-nonintegral-original-points.md) 已证明。非整双零支新增统一二择一。要么有 ≫√p/log p 个满像且非 Wieferich 的实际辅助检测，要么正比例极点质量有 n_q≥exp(c√p)。任一未检测层还给 r∤n_q 的质量 O(r²H/p) 与 r∤q²−1 的质量 O(r³H/p)。log H=o(√p) 时某增长区间内几乎每个辅助素数都检测。

- [**R2119-a-cyclotomic-norm-ideal-and-the-explicit-second-descent-of-actual-cuspidal-evaluations**](results/R2119-a-cyclotomic-norm-ideal-and-the-explicit-second-descent-of-actual-cuspidal-evaluations.md) 已证明。每个实际尖点检测在固定圆分根扩张上强制一个明确 ω 权范数理想类模 p 为零。它恰刻画坏处以外非歧的 M 提升，涵盖虚单位。若坏处原检测局部 p 可除，剩余 Selmer 障碍精确为同一范数解的有限 Hilbert 配对。

- [**R2119-rigidity-of-the-second-galois-layer-across-non-wieferich-auxiliary-levels**](results/R2119-rigidity-of-the-second-galois-layer-across-non-wieferich-auxiliary-levels.md) 已证明。实际各预选层统一剩余模后，模 p² 的下三角类恰为 Λ_p[r]/q_p(r)，其中非零标量仅依赖 p。有限平坦扩张的仿射 Baer 和与 FV=[p] 迫其 p 处局部值相同。给定该类、行列式及 r 处迹后，模 p² 表示在严格共轭下唯一。

- [**R2119-an-actual-ordinary-class-group-subspace-of-finite-sha-from-a-nonzero-cm-projection**](results/R2119-an-actual-ordinary-class-group-subspace-of-finite-sha-from-a-nonzero-cm-projection.md) 已证明。任一标准 CM 非挠投影迫该新形式的标准重数恰一并给出标准 Ш 有限，无需类数限制。2非Wieferich、p不歧、单二进位并有实际单位检测时，普通类群字符注入该有限 Ш；p除类数则所有整 CM 标准迹在实际格中 p 可除。

- [**R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height**](results/R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md) 已证明。预选辅助素数及2非Wieferich层的实际二维剩余扩张在 p 野惯性上非零，分裂域统一为 Q(ζ_p,η^(1/p))，η 为明确 ω² 权圆分单位。其各阶实际连通有限平坦模型由该阶泛纤维唯一决定。

- [**R2119-the-actual-rational-torsion-correction-realizing-the-unramified-b2-heisenberg-layer**](results/R2119-the-actual-rational-torsion-correction-realizing-the-unramified-b2-heisenberg-layer.md) 已证明。指定实际三分点 Q 的唯一非歧修正为 Q+sP，其中 s=overline((9Z)^−1)。其真实三除域即实现所需非歧 Heisenberg 层，深处原三除域已完全分裂，浅处原惯性恰为三阶。两支修正之和精确等于原块 −T(S₀)^3/9 的剩余值。

- [**R2119-which-integral-cm-divisors-detect-the-binary-cuspidal-class**](results/R2119-which-integral-cm-divisors-detect-the-binary-cuspidal-class.md) 已证明。对任意三次原域，全部整数标准 CM 除子的二标记单位值均受同一个普通类数因子控制。非零 D 检测存在当且仅当域为复三次、唯一二进位且p不除类数。两二进位时全部 a₂=1 新商上的 CM 标准像还在有理数系数下消失。

- [**R2119-an-unramified-heisenberg-extension-forced-by-an-actual-divided-b2-trace**](results/R2119-an-unramified-heisenberg-extension-forced-by-an-actual-divided-b2-trace.md) 已证明。整 B2、v₃(u)=0、3∥p+1 时，至少一个实际 primitive 三下降类给 F=M∛(2ξ) 上处处非歧三次扩张，且完全分裂 F/M 的全部歧素。该特定 genus character 提升出 M 上 Heisenberg 阶27非歧层，并强制实际纯三次 U=Q∛(2ξ) 的3类群非零。

## 当前缺口和工作文件

仍允许极深分母，并且检测到的真实新商仍可有正秩。须把极点总质量上界或多辅助层共同的高阶下降条件与两支之一相联。

继续在同一原曲线的交换同源方格上比较真实提升，寻求同时覆盖非整巨大高度和整点的全局排除。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
