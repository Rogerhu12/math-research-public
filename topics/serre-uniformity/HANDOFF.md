# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1bce3cb8038bcbd60338c6f29a9a044306c59aa9。

## 近期已证明

- [**R2119-an-explicit-absolute-bound-in-serre-uniformity-over-the-rationals**](results/R2119-an-explicit-absolute-bound-in-serre-uniformity-over-the-rationals.md) 已证明。给出绝对上界 C=10⁵T₀，其中 s=2^512000，k=2^(s^50)，T₀=2^(k³)。逐项控制截面、辅助分裂素及高度常数，使用已纳入的有效整数对数根基界。

- [**R2119-serre-uniformity-over-the-rationals-by-a-common-radical-estimate**](results/R2119-serre-uniformity-over-the-rationals-by-a-common-radical-estimate.md) 已证明。对所有无 CM 的有理椭圆曲线证明存在绝对异常素数上界。用同一非裂正规化子标记集合覆盖两类椭圆值，推出全高度 5/6，再接仓库中的整数根基证明，得到 11/12 的矛盾。

- [**R2119-integer-radical-inequalities-with-the-full-formal-proof-sources**](results/R2119-integer-radical-inequalities-with-the-full-formal-proof-sources.md) 已证明。已收齐并纳入整数 abc 经典版和有效版两套 Lean 证明的全部 585 个非 Mathlib 依赖源文件，明确指数 11/10 和对数阈值特化。

- [**R2119-an-exact-relative-two-part-index-of-the-marked-sixteen-isogeny-units**](results/R2119-an-exact-relative-two-part-index-of-the-marked-sixteen-isogeny-units.md) 已证明。X₀(16) 链的二单位在 t 和任意子群 A 均非平凡的投影上生成相对单位子格，准确二部指数等于 H 类群同一投影的二部阶。

- [**R2119-inert-bad-primes-and-binary-words-of-supersingular-paths**](results/R2119-inert-bad-primes-and-binary-words-of-supersingular-paths.md) 已证明。导子二顶点处，所有惰性且 3 或 5 模 8 的实际坏素 q 均满足 q≥2|A_a|+1，A_a 由严格类群的共同核给出。三、五两处均强制忠实性。

- [**R2119-two-local-ramification-tables-for-the-critical-ternary-rotation-field**](results/R2119-two-local-ramification-tables-for-the-critical-ternary-rotation-field.md) 已证明。临界且立方三旋转判别式多项式时，仅余两张分歧表。小指数时 r,s 均在 F 惰性且 两素数的指数和一，大指数时均为 7 模 12、在 F 分歧且等尺度。其余层积均为次幂量。

- [**R2119-level-rigidity-for-the-odd-ternary-identity-and-mixed-parity-exclusion**](results/R2119-level-rigidity-for-the-odd-ternary-identity-and-mixed-parity-exclusion.md) 已证明。奇三旋转恒等式强制 J 整且全部层积 P/(rs) 为次幂量，s≡1 mod4 时 P/r=r^{o(1)}，故混合奇偶在退化序列中三旋转判别式必超多项式。

- [**R2119-height-from-any-ramified-product-of-the-original-binary-ternary-and-outer-characters**](results/R2119-height-from-any-ramified-product-of-the-original-binary-ternary-and-outer-characters.md) 已证明。任意异常素集合积 n 上，二挠号、可用的三处实号和外号任意乘积若在所选素有分歧且剥后导子 D 在近二次范围，则 J 整且 h(J)≪ n^{1+ε} min(n,D)。

## 当前缺口和工作文件

显式素界并不等于 37，尚需把所有较小异常素的有理点高度也压入可计算范围。

核对每个 p>37 的近满消失截面及总零点余量，推得统一高度和判定 37 的有限算法。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。断线时双域下界、分歧迹及二进深盘定理已远程快进提交，恢复后已同步。
