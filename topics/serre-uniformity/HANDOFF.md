# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：8a66e0a0332f52552dd726547200619d048821ab。

## 近期已证明

- [**R2119-the-least-degree-of-a-cm-contact-in-a-deep-dyadic-marked-disc**](results/R2119-the-least-degree-of-a-cm-contact-in-a-deep-dyadic-marked-disc.md) 已证明。二进深三倍数且有效稳定子平凡的盘中，模四接触的最低 CM 次数由一个二元格与二进同余刻画，几乎所有标记需 p^(1/2+o(1)) 次，定次数不足

- [**R2119-vanishing-of-all-the-ramified-coefficients-of-a-first-lift-zagier-representative**](results/R2119-vanishing-of-all-the-ramified-coefficients-of-a-first-lift-zagier-representative.md) 已证明。惰性一阶核可取二阶多项式代表，使全部 p 倍判别式的 CM 迹模 p² 也为零，对应 Zagier 形式模 p 在全部超奇异点消失

- [**R2119-two-determinant-tests-remove-the-common-ramification-of-two-actual-signs**](results/R2119-two-determinant-tests-remove-the-common-ramification-of-two-actual-signs.md) 已证明。任意两个不同实际域，两层积较小者 U 满足 U⁴≪(r₁r₂D₁₂)^(1+ε)，只付符号乘积导子，双 3 mod 4 还可取最小公倍数。亦适用于扩大选择后的最小负积。双 1 mod 4 异域已由 R1927 排除。

- [**R2119-an-eight-root-e-conductor-gap-for-any-two-large-actual-fields**](results/R2119-an-eight-root-e-conductor-gap-for-any-two-large-actual-fields.md) 已证明。任意立方类及分母，两实际域较小层积 U 迫 V≫U^(8√e−ε)。秩 r≥2 改乘 2−2^(2−r)，且所有偶字符有最小负权导子界，秩可增长。

- [**R2119-strictly-superquadratic-growth-of-the-two-octahedral-radicals-at-every-noncube**](results/R2119-strictly-superquadratic-growth-of-the-two-octahedral-radicals-at-every-noncube.md) 已证明。非立方 J 无条件 VT≫P^(2+c)，任意分母、实际域和全部最大层，彻底去掉 3 mod 6 极点代价。混合符号素数质量为零，偶导子逐个大于 1.13 而平均至多 0.96。

- [**R2119-a-growing-cartan-angle-excludes-positive-reciprocal-mass-of-split-trace-zero-primes**](results/R2119-a-growing-cartan-angle-excludes-positive-reciprocal-mass-of-split-trace-zero-primes.md) 已证明。在判别式与层数均为多项式的任意正幂区间，增长的实际 Cartan 层迫使分裂真迹零素数倒数和趋零，含固定素数深层。近二次时短素数几乎只能全正或全负。

- [**R2119-the-burgess-vinogradov-bound-with-negligible-negative-prime-mass**](results/R2119-the-burgess-vinogradov-bound-with-negligible-negative-prime-mass.md) 已证明。短负素数在每个固定正幂内区间倒数质量趋零时，任意二次特征仍有 4√e 倍的导子指数下界，容许所有次幂以下小素数不受控

- [**R2119-an-explicit-crystalline-correction-on-the-dual-gross-lattice**](results/R2119-an-explicit-crystalline-correction-on-the-dual-gross-lattice.md) 已证明。对偶 Gross 格的 Hecke 校正由权 p+3 插值形式的一次导数明确给出，得到不含抽象投影的分歧迹检验

## 当前缺口和工作文件

已知低度 CM 接触的精确障碍，需从高次数轨道中保留单个标记的信息，或改用半轨除子

考察 p≡7 mod 8 时非分裂标记给出的两半线集及在 J₀(p) 上的局部 Kummer 类

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离。当前须处理单塔的局部互反、变动导子与高度比较。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地执行环境中断，暂以远程方式逐条提交，恢复后接回部分克隆。
