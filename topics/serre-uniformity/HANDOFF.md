# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：e77f373928cbe64ce0d4c8aefe26f124d4ab4e1e。

## 近期已证明

- [**R2119-a-quadratic-lower-bound-up-to-logarithms-on-the-split-part-of-the-odd-cubic-unit-line**](results/R2119-a-quadratic-lower-bound-up-to-logarithms-on-the-split-part-of-the-odd-cubic-unit-line.md) 已证明。在整数 c 的原纯三次单位线上，单独取 c²+c+1 中指数非三倍的非三素数，乘积至少为 p²/log³p 量级。证明由显式循环三次单位和格的旋转给出，对 p+1 的三进深度无限制。

- [**R2119-simultaneous-full-cm-order-at-all-three-fibers-with-an-absolute-loss-for-arbitrary-original-twists**](results/R2119-simultaneous-full-cm-order-at-all-three-fibers-with-an-absolute-loss-for-arbitrary-original-twists.md) 已证明。若原 Mordell 点在有理群可被 p^t 整除，则在 A、A−1728B、B 三纤维同时除去总质量 O(H/p^f+log p) 后，同一除点的六倍在约化上生成完整 CM p^t 挠群，q≡χ_{−3}(q) 模 p^t，且在 A 与 B 上实际 Cartan 符号也相同。f 为一或二，常数绝对。

- [**R2119-a-dihedral-vanishing-theorem-for-the-full-selmer-lifting-obstruction**](results/R2119-a-dihedral-vanishing-theorem-for-the-full-selmer-lifting-obstruction.md) 已证明。非循环第二层起，完整 Selmer 提升障碍的交替配对在整块有限乘法标记空间上恒零，含野分歧全部高度。每个未提升类须由标记外的乘法 Selmer 商对偶承载；又给出标记内提升障碍和相隔两层的秩与相对 Sha 下界。

- [**R2119-an-alternating-opposite-matrix-and-a-stronger-lower-bound-at-the-isolated-nonreal-cubic-contact**](results/R2119-an-alternating-opposite-matrix-and-a-stronger-lower-bound-at-the-isolated-nonreal-cubic-contact.md) 已证明。固定六次域上的三次互反把反向剩余矩阵修正为交错型，实际支撑指数向量在核内。反向支撑中整除 c²+c+1 且 p 非局部立方的素数不能恰有一个。每个分裂反向素数在 p 为局部立方时必须表示为 x²+27p²y²。

- [**R2119-small-division-points-and-the-total-pole-mass-with-trivial-poincare-pairing**](results/R2119-small-division-points-and-the-total-pole-mass-with-trivial-poincare-pairing.md) 已证明。用 Poincaré 线丛比较两个小除点，在排除高重根后合计同一理想上所有亏秩方向的极质量，去掉分裂二挠极点的熵项。对固定几何数据及大饱和范数，承载固定高度比例的分裂真极几乎全在近乎整个饱和理想上有恒等 Frobenius。

- [**R2119-all-elementary-divisors-of-the-actual-undivided-translation-image**](results/R2119-all-elementary-divisors-of-the-actual-undivided-translation-image.md) 已证明。对原始未饱和整球标记，完整计算联合平移像的全部初等因子与任意 p^a 深度的精确次数。关键是可除 p^i 后仍缺失的乘法投影恰等于半径 M−2i 与前一球饱和商之差。

- [**R2119-the-exact-joint-translation-lattice-of-the-whole-ball-over-all-original-torsion**](results/R2119-the-exact-joint-translation-lattice-of-the-whole-ball-over-all-original-torsion.md) 已证明。在原曲线全部挠点与所有基本混合线性塔的合成域上，整球饱和标记的除点平移格精确为 T 的 B 份和另一稳定格 T′ 的 D−B 份。所有加法导数仍独立。任意有限批好辅助层可同时取，无须好扭或最大异常素数。

- [**R2119-nilpotent-and-semisimple-costs-for-an-external-mordell-weil-summand**](results/R2119-nilpotent-and-semisimple-costs-for-an-external-mordell-weil-summand.md) 已证明。非循环末层按每个兄弟型计，外部新秩的幂零部分必为 (p+1)(p−1)p^(m−2) 的倍数，半单部分必为 (p−1)p^(2m−4) 的倍数。相对 Sha 商不足且低于半单门槛时，全部新秩在纯横向平面均非平凡。

## 当前缺口和工作文件

需将这批分裂素数的立方剩余限制与原点高度作统一比较。仅有此下界仍容许一个很大的分裂素数。

继续分离直接和反向支撑在 2、3、p 的 Artin 值，检验能否强迫更多相异触点。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
