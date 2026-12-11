# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：290a92569843271f0806eb596865bc6978514de1。

## 近期已证明

- **R2119-two-actual-kummer-detections-share-an-eisenstein-newform**（已证明）：[完整证明](results/R2119-two-actual-kummer-detections-share-an-eisenstein-newform.md)。完整二标记 Jacobian 满足 J(Q₂)[m]=F_pD。细三级覆盖的分量群 p 部至多阶 p，主极化及局部 Tate 对偶迫 D 落在每个 Hecke 二分的一侧。因此两组已排挠的非零实际 D 检测共享基本新形式。变量复三次域唯一二进位且 p 不除类数时，整原点与同域 CM 除子现已落在同一标准秩一商。

- **R2119-no-eisenstein-constituent-at-the-single-nonsplit-normalizer-level**（已证明）：[完整证明](results/R2119-no-eisenstein-constituent-at-the-single-nonsplit-normalizer-level.md)。对 p≥7，X_ns⁺(p) 的全部特征零组成均无模 p 的 1⊕χ_p Eisenstein 系统。主系列的正规化子反射迫 χ(−1)=1，连同尖点型的温和好化及常核下降，使假设的有理 p 挠与零 Selmer 群矛盾。因此整个二旧 Tate 模的相应局部化为零。

- **R2119-local-restrictions-on-a-torsion-ternary-block-in-the-second-aligned-family**（已证明）：[完整证明](results/R2119-local-restrictions-on-a-torsion-ternary-block-in-the-second-aligned-family.md)。B2 且 v₃u=0 时，对所有充分大 p，真实三次块挠点强制 J 整、3∥p+1、v_pJ>0、v_pJ≡(p+1)/3 mod3 及 u/8≡5或7 mod12。特别是 9∣p+1 或 3∣v_pJ 的整个高度范围均已证明每块无限阶。

- **R2119-an-absolute-exponent-bound-for-the-original-binary-unit**（已证明）：[完整证明](results/R2119-an-absolute-exponent-bound-for-the-original-binary-unit.md)。实际复三次二挠域只有一个二进位且 J 整时，原模单位 t 是 ε^m，指数 m 有绝对有效界，且 h(J)=|m|R_F+O(1)。因此指定原点标准除子的 p-Kummer 值对所有充分大 p 非零，不需类数假设。还得到 h_F h(J)≪√|D_F|log²(2|D_F|)。

- **R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field**（已证明）：[完整证明](results/R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field.md)。对任意复三次域且仅一二进位，用最小环类导子的 CM 二同源轨道构造原始 D 配对等于基本单位的 ±12 e w_c h_F 次幂，e 与 p 互素，无须环类迹次数与 p 互素

- **R2119-matched-pole-mass-for-zero-ternary-kummer-classes**（已证明）：[完整证明](results/R2119-matched-pole-mass-for-zero-ternary-kummer-classes.md)。原始四条三挠直线的全部 Eisenstein Kummer 比为零时，除 6H/p+O(1) 的极点质量外，三挠射影域不分歧且极点阶为 3p 倍，Frobenius 满足 q≡χ₋₃(q)=χK(q) mod p

- **R2119-ternary-cross-ratios-detect-every-integral-original-point**（已证明）：[完整证明](results/R2119-ternary-cross-ratios-detect-every-integral-original-point.md)。原始四条三挠直线的尖点交比在所有充分大异常素数的整 j 情形给出非零 Eisenstein Kummer 检测，满 S₄ 时强制 3p² 基本局部型商出现不来自任何 CM 标记点的标准三维非挠分量

- **R2119-a-uniform-four-cycle-prime-and-discriminant-bound-for-the-second-aligned-family**（已证明）：[完整证明](results/R2119-a-uniform-four-cycle-prime-and-discriminant-bound-for-the-second-aligned-family.md)。B2 实际纯三次域具有处处不分歧且在 2、3 分裂的非平凡二次扩张，并由两个 Hecke L-函数的 Euler 因子比较证明 p²≪√|D_U| log⁷(2p|D_U|) 的统一有效下界

## 当前缺口和工作文件

尚须在共同商上控制饱和系数及原点、CM 点的局部对数。变化 p-类群、其他二进分裂型与不同辅助水平仍须处理，不能由两两相交推出任意多见证共同支撑。

继续研究共同商上同一实际点的整性和局部约束，同时用全高度非挠的 B2 细块推进原曲线排除。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
