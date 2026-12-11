# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：a88b5efd6f4e585823f2e5ecd0b03fcbb1143d25。

## 近期已证明

- **R2119-ternary-cross-ratios-detect-every-integral-original-point**（已证明）：[完整证明](results/R2119-ternary-cross-ratios-detect-every-integral-original-point.md)。原始四条三挠直线的尖点交比在所有充分大异常素数的整 j 情形给出非零 Eisenstein Kummer 检测，满 S₄ 时强制 3p² 基本局部型商出现不来自任何 CM 标记点的标准三维非挠分量

- **R2119-a-uniform-four-cycle-prime-and-discriminant-bound-for-the-second-aligned-family**（已证明）：[完整证明](results/R2119-a-uniform-four-cycle-prime-and-discriminant-bound-for-the-second-aligned-family.md)。B2 实际纯三次域具有处处不分歧且在 2、3 分裂的非平凡二次扩张，并由两个 Hecke L-函数的 Euler 因子比较证明 p²≪√|D_U| log⁷(2p|D_U|) 的统一有效下界

- **R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds**（已证明）：[完整证明](results/R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md)。基本 Eisenstein 商在 2 处的分裂环面一致化使常值核类在全部二进位处分裂，将秩界改进为单位项加两倍局部化 p-类群秩，并推出所有此类商的有理秩为零

- **R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient**（已证明）：[完整证明](results/R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md)。实际 S₃ 二挠域的非零 Legendre p-Kummer 类强制水平 2p² 的 2-new 基本局部型 Eisenstein 特征零商出现非零标准 Mordell–Weil 分量，并补齐整旧商、挠控制和局部型连接

- **R2119-an-ordinary-class-group-rank-bound-for-every-fundamental-eisenstein-constituent**（已证明）：[完整证明](results/R2119-an-ordinary-class-group-rank-bound-for-every-fundamental-eisenstein-constituent.md)。对每个基本非裂型且剩余半单化为 1⊕χ_p 的精确 level 2p² 新形式，无须 Wieferich 排除或 Hecke 系统唯一性，证明实际 S₃ 标准 Mordell–Weil 重数由三次预解域的单位秩及两个普通 p 类群秩控制。复三次域在 2 仅一素且 p 不除其判别式和类数时，重数至多一。

- **R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family**（已证明）：[完整证明](results/R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family.md)。B2 的真正 p 线按 3 的全幂分块后，每块的原始三下降类均非零。所有非整 J，以及 H>6p log((p+1)/3^v₃(p+1))+O(p) 的整 J，都使每块无限阶。3∥p+1 时，其中至少一条指定有理 Mordell 曲线具有由原轨道构成的无限阶点，覆盖 p≡11 mod12 的相应部分。

- **R2119-a-nontorsion-actual-sextic-trace-and-its-simultaneous-binary-and-ternary-covers**（已证明）：[完整证明](results/R2119-a-nontorsion-actual-sextic-trace-and-its-simultaneous-binary-and-ternary-covers.md)。在 B2 且 p≡5 mod12 时，真正 p 线半轨道在固定 j=0 曲线上给出无限阶点，下降为同一个指定 Mordell 曲线 y²=x³+p³J⁴ 的有理无限阶点。其二下降、三下降同时满足文内精确方程，并把 B2 二进深度进一步收紧为 v₂J≥15、u/24≡±1 mod256。

- **R2119-a-generic-supersingular-local-point-with-both-legendre-parameters-pth-powers**（已证明）：[完整证明](results/R2119-a-generic-supersingular-local-point-with-both-legendre-parameters-pth-powers.md)。精确有限域计算在 p=937、j≡882 处给出超奇且非 0、1728 的完整六点轨道，同时满足有限对数为零。由 Teichmüller 提升构造真正的 Q_p 局部点，其两个 Legendre 参数均为未分歧二次域中的 p 次幂，局部 p 像仍在非分裂正规化子。

## 当前缺口和工作文件

所得新分量仍可能有标准重数一或二，变化四次域的类群和指定尖点处的对数横截性尚未给出绝对界

继续处理零三挠 Kummer 类的非整 j 极点质量，并寻找约束实际变化类群的输入

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
