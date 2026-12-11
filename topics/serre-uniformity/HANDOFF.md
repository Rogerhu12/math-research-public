# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：913016dfff21d954c5d9654557a981702ac1c06a。

## 近期已证明

- [**R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height**](results/R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md) 已证明。预选辅助素数及2非Wieferich层的实际二维剩余扩张在 p 野惯性上非零，分裂域统一为 Q(ζ_p,η^(1/p))，η 为明确 ω² 权圆分单位。其各阶实际连通有限平坦模型由该阶泛纤维唯一决定。

- [**R2119-the-actual-rational-torsion-correction-realizing-the-unramified-b2-heisenberg-layer**](results/R2119-the-actual-rational-torsion-correction-realizing-the-unramified-b2-heisenberg-layer.md) 已证明。指定实际三分点 Q 的唯一非歧修正为 Q+sP，其中 s=overline((9Z)^−1)。其真实三除域即实现所需非歧 Heisenberg 层，深处原三除域已完全分裂，浅处原惯性恰为三阶。两支修正之和精确等于原块 −T(S₀)^3/9 的剩余值。

- [**R2119-which-integral-cm-divisors-detect-the-binary-cuspidal-class**](results/R2119-which-integral-cm-divisors-detect-the-binary-cuspidal-class.md) 已证明。对任意三次原域，全部整数标准 CM 除子的二标记单位值均受同一个普通类数因子控制。非零 D 检测存在当且仅当域为复三次、唯一二进位且p不除类数。两二进位时全部 a₂=1 新商上的 CM 标准像还在有理数系数下消失。

- [**R2119-an-unramified-heisenberg-extension-forced-by-an-actual-divided-b2-trace**](results/R2119-an-unramified-heisenberg-extension-forced-by-an-actual-divided-b2-trace.md) 已证明。整 B2、v₃(u)=0、3∥p+1 时，至少一个实际 primitive 三下降类给 F=M∛(2ξ) 上处处非歧三次扩张，且完全分裂 F/M 的全部歧素。该特定 genus character 提升出 M 上 Heisenberg 阶27非歧层，并强制实际纯三次 U=Q∛(2ξ) 的3类群非零。

- [**R2119-exact-local-isogeny-selmer-conditions-and-the-moving-ray-class-group**](results/R2119-exact-local-isogeny-selmer-conditions-and-the-moving-ray-class-group.md) 已证明。实际 fundamental cuspidal p 同源的局部常值核条件恰为 conductor≤e_v，双核恰为 U_e。全局两侧 Selmer 精确等于射线类群字符与同一 p 单位映射的核，p 不分歧时普通 S 类群项完全保留。无惯性不变量的实际 Galois 类型在 p 处局部 p 次幂。

- [**R2119-the-complete-local-cubic-character-of-the-actual-b2-cartan-field**](results/R2119-the-complete-local-cubic-character-of-the-actual-b2-cartan-field.md) 已证明。B2且3∥p+1时，在每个 q∤6p 的正三次缺陷素数处，实际 κ_p 的完整局部类为 (d p*)^s，含此前未定的单位部分。两条实际扭曲的局部类恰为 p* 与 d/p*，同点下降又迫互补支的指定三次剩余条件，覆盖全部此类 q。

- [**R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point**](results/R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point.md) 已证明。对每个充分大 p，可在看原 E 之前选 r∼(logp)^(2+ε) 及一个唯一基本 rp² 商。所有实际整原点在该同一商上都有非 CM 来源的真实 St_r 非挠分量，r-line 域 Kf 秩至少一。证明统一控制 growing r 的两对数常数、exact cuspidal p 类、旧部和全部有限型。

- [**R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level**](results/R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level.md) 已证明。任意 r≠±1 modp 且 v_p(r^(p−1)−1)=1 时，精确 rp² 的基本尖点型 Eisenstein p 进系统恰有一个，a_r=1、w_{p²}=1，其已选基本片整 Hecke 像为 Z_p。任意四元数理想类数均可处理，伴随权由 Hasse 不变量与另一尖点常数排除。

## 当前缺口和工作文件

剩余模统一未确定固定端点下的扩张标量或高阶泛纤维。仍须算实际单位在全局高阶下降像中的位置，并对全部变化域建立统一排除。

继续求同一实际单位的明确二阶同源障碍和 CM 迹的 p 整除条件，同时追踪 B2 两支修正。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
