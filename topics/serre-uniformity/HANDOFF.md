# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：acb26e773940d4133b4c44266188d753d0caad79。

## 近期已证明

- [**R2119-strictly-superquadratic-growth-of-the-two-octahedral-radicals-at-every-noncube**](results/R2119-strictly-superquadratic-growth-of-the-two-octahedral-radicals-at-every-noncube.md) 已证明。非立方 J 无条件 VT≫P^(2+c)，任意分母、实际域和全部最大层，彻底去掉 3 mod 6 极点代价。混合符号素数质量为零，偶导子逐个大于 1.13 而平均至多 0.96。

- [**R2119-a-growing-cartan-angle-excludes-positive-reciprocal-mass-of-split-trace-zero-primes**](results/R2119-a-growing-cartan-angle-excludes-positive-reciprocal-mass-of-split-trace-zero-primes.md) 已证明。在判别式与层数均为多项式的任意正幂区间，增长的实际 Cartan 层迫使分裂真迹零素数倒数和趋零，含固定素数深层。近二次时短素数几乎只能全正或全负。

- [**R2119-the-burgess-vinogradov-bound-with-negligible-negative-prime-mass**](results/R2119-the-burgess-vinogradov-bound-with-negligible-negative-prime-mass.md) 已证明。短负素数在每个固定正幂内区间倒数质量趋零时，任意二次特征仍有 4√e 倍的导子指数下界，容许所有次幂以下小素数不受控

- [**R2119-an-explicit-crystalline-correction-on-the-dual-gross-lattice**](results/R2119-an-explicit-crystalline-correction-on-the-dual-gross-lattice.md) 已证明。对偶 Gross 格的 Hecke 校正由权 p+3 插值形式的一次导数明确给出，得到不含抽象投影的分歧迹检验

- [**R2119-a-fifth-power-for-the-ternary-radical-by-optimizing-the-compact-cubic-kernel**](results/R2119-a-fifth-power-for-the-ternary-radical-by-optimizing-the-compact-cubic-kernel.md) 已证明。非立方近二次时 T≥P^(1/5+ε)。把三循环测度中单位质量右移得到紧核平均≤3(1−exp(−2/3))/2，卷积差只付原函数超调部分

- [**R2119-a-biquadratic-norm-test-for-true-traces-at-eisenstein-inert-primes**](results/R2119-a-biquadratic-norm-test-for-true-traces-at-eisenstein-inert-primes.md) 已证明。任一实际域 K≠M 的系数 r 给 M 惰性且 K 分裂的真实迹检验。最小负层积四次方≪(rD_K)^(1+ε)，近二次迫 rD_K≥T^(12/7+a)

- [**R2119-from-the-inert-first-lift-kernel-to-both-ternary-theta-vanishings**](results/R2119-from-the-inert-first-lift-kernel-to-both-ternary-theta-vanishings.md) 已证明。惰性一阶核强制 Gross 格与对偶格上的二次调和 theta 同时模 p 消失，后一个由无损 Fricke 迹降到 p/2+3 后作 Shimura 谱排除

- [**R2119-successive-negative-weights-force-rank-at-least-five-at-the-quadratic-transition**](results/R2119-successive-negative-weights-force-rank-at-least-five-at-the-quadratic-transition.md) 已证明。用 ker χ_M 的逐次最小负权基与对偶子空间的导子和，证明非立方近二次时正权实际二次域至少有五个线性无关

## 当前缺口和工作文件

近二次分支已经彻底排除。VT 仍可随曲线无界增长，须处理单素数高度与分歧不受限的情形，未达 Serre 一致性。

抽出适用于立方的双域导子间距，并寻找控制单个大系数与无界 J 的办法

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
