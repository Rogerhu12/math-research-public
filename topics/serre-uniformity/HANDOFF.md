# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：6f3d1943b510876363034caffa5db8e4cd34e08b。

## 近期已证明

- **R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field**（已证明）：[完整证明](results/R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field.md)。对任意复三次域且仅一二进位，用最小环类导子的 CM 二同源轨道构造原始 D 配对等于基本单位的 ±12 e w_c h_F 次幂，e 与 p 互素，无须环类迹次数与 p 互素

- **R2119-matched-pole-mass-for-zero-ternary-kummer-classes**（已证明）：[完整证明](results/R2119-matched-pole-mass-for-zero-ternary-kummer-classes.md)。原始四条三挠直线的全部 Eisenstein Kummer 比为零时，除 6H/p+O(1) 的极点质量外，三挠射影域不分歧且极点阶为 3p 倍，Frobenius 满足 q≡χ₋₃(q)=χK(q) mod p

- **R2119-ternary-cross-ratios-detect-every-integral-original-point**（已证明）：[完整证明](results/R2119-ternary-cross-ratios-detect-every-integral-original-point.md)。原始四条三挠直线的尖点交比在所有充分大异常素数的整 j 情形给出非零 Eisenstein Kummer 检测，满 S₄ 时强制 3p² 基本局部型商出现不来自任何 CM 标记点的标准三维非挠分量

- **R2119-a-uniform-four-cycle-prime-and-discriminant-bound-for-the-second-aligned-family**（已证明）：[完整证明](results/R2119-a-uniform-four-cycle-prime-and-discriminant-bound-for-the-second-aligned-family.md)。B2 实际纯三次域具有处处不分歧且在 2、3 分裂的非平凡二次扩张，并由两个 Hecke L-函数的 Euler 因子比较证明 p²≪√|D_U| log⁷(2p|D_U|) 的统一有效下界

- **R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds**（已证明）：[完整证明](results/R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md)。基本 Eisenstein 商在 2 处的分裂环面一致化使常值核类在全部二进位处分裂，将秩界改进为单位项加两倍局部化 p-类群秩，并推出所有此类商的有理秩为零

- **R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient**（已证明）：[完整证明](results/R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md)。实际 S₃ 二挠域的非零 Legendre p-Kummer 类强制水平 2p² 的 2-new 基本局部型 Eisenstein 特征零商出现非零标准 Mordell–Weil 分量，并补齐整旧商、挠控制和局部型连接

- **R2119-an-ordinary-class-group-rank-bound-for-every-fundamental-eisenstein-constituent**（已证明）：[完整证明](results/R2119-an-ordinary-class-group-rank-bound-for-every-fundamental-eisenstein-constituent.md)。对每个基本非裂型且剩余半单化为 1⊕χ_p 的精确 level 2p² 新形式，无须 Wieferich 排除或 Hecke 系统唯一性，证明实际 S₃ 标准 Mordell–Weil 重数由三次预解域的单位秩及两个普通 p 类群秩控制。复三次域在 2 仅一素且 p 不除其判别式和类数时，重数至多一。

- **R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family**（已证明）：[完整证明](results/R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family.md)。B2 的真正 p 线按 3 的全幂分块后，每块的原始三下降类均非零。所有非整 J，以及 H>6p log((p+1)/3^v₃(p+1))+O(p) 的整 J，都使每块无限阶。3∥p+1 时，其中至少一条指定有理 Mordell 曲线具有由原轨道构成的无限阶点，覆盖 p≡11 mod12 的相应部分。

## 当前缺口和工作文件

类群项为零时选得一个确有 CM 标准秩一的基本 Eisenstein 商，非整原点在该商非零；整原点仍有同商支撑问题，比较标量和全部极点深度尚无统一上界

继续联用变量 CM 单位与原始整点单位关系，同时处理 B2 扭迹条件和实际 p 类群

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、整点的同商支撑及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
