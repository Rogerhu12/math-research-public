# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ed301cf49d256e06ba5640cded4e01e478083816。

## 近期已证明

- [**R2119-fixed-cm-reduction-test-for-all-poles-and-rational-cm-contacts**](results/R2119-fixed-cm-reduction-test-for-all-poles-and-rational-cm-contacts.md) 已证明。固定 CM 秩一商的共同约化检验不需要未知 Mordell–Weil 格指数。所有极点或与有理 CM 点碰撞的好素数须共享足够多 Hecke 因子，两种情形的必要秩分别至少 p^(1/8−1/(16√e)−o(1))、p^(3/8−o(1))，后者要求 p 顶点不同。

- [**R2119-one-common-field-for-all-one-mod-four-coefficients-at-the-quadratic-transition**](results/R2119-one-common-field-for-all-one-mod-four-coefficients-at-the-quadratic-transition.md) 已证明。对 r≡1 mod 4，W(g)≪(rV)^(1/4+ε) 对一切固定 K_r 的符号成立。非立方 VT≤P^(2+b) 时每个该类 r≥TP^c 且共享唯一商域。

- [**R2119-dihedral-positive-series-for-all-signs-over-a-three-mod-four-field**](results/R2119-dihedral-positive-series-for-all-signs-over-a-three-mod-four-field.md) 已证明。任意 j、r≡3 mod 4、K 为该实际商域时，任意固定 K 的符号 g 的负层积满足 W(g)²≪rV D_K^(−1/4)(rV)^ε。取射影旋转满二部角与两个有理因子。

- [**R2119-three-distinct-moving-fields-at-a-quadratic-transition**](results/R2119-three-distinct-moving-fields-at-a-quadratic-transition.md) 已证明。非立方任意分母，VT<P^(2+b) 时至少三个不同的实际商域各有 P^a 的层，类数均大于一。以最大组作负号筛种子，尾项二矩强迫第三组。

- [**R2119-legendre-polynomial-and-residue-matrices-for-split-traces**](results/R2119-legendre-polynomial-and-residue-matrices-for-split-traces.md) 已证明。全部普通 CM 消失等价于有限组 Legendre 多项式系数矩阵的迹消失，最高权可化为超奇异参数差与商映射计数的显式线性式。

- [**R2119-one-gaussian-test-and-the-odd-triple-width-radical**](results/R2119-one-gaussian-test-and-the-odd-triple-width-radical.md) 已证明。奇阶极点令二挠符号独立，单个 Gaussian 素数检验给 dT^(1−2η)≫P^(4−ε)，任意非立方 VT·O₃^δ 严格超二次。

- [**R2119-strict-quadratic-growth-of-the-binary-discriminant-times-the-ternary-radical**](results/R2119-strict-quadratic-growth-of-the-binary-discriminant-times-the-ternary-radical.md) 已证明。对任意非立方 j，一切实际异常素数完整层数之积 P 均满足 d₂T≍VOT≫P^(2+b)，b 绝对正。整 j 时即 VT，无商域数目、深度占比或类数限制。用两个三循环素数补齐二挠符号。

- [**R2119-a-positive-proportion-at-one-moving-field-at-the-octahedral-transition**](results/R2119-a-positive-proportion-at-one-moving-field-at-the-octahedral-transition.md) 已证明。非立方任意分母，VT≥P^(2+b) 或必有类数大于一的实际商域承载 P^a。整 j 或奇极点根基≤P^a 时可指定为二挠号域与高斯域的合成中唯一可能的非高斯虚二次域。

## 当前缺口和工作文件

在指定 Frobenius 集内有指数相对密度上界，仍需迫使实际极点或 CM 接触包含不能通过检验的素数。

研究如何把普通小素数、Hecke 轨道与 CM 接触检验联结，并继续处理三模四旋转域。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
