# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ea00b9184cf205f524a2ef5c0ba1178cb351859a。

## 近期已证明

- [**R2119-common-hecke-support-for-every-pair-of-rational-sources-at-every-large-prime**](results/R2119-common-hecke-support-for-every-pair-of-rational-sources-at-every-large-prime.md) 已证明。任意两个原有理点在每个充分大 p 共有至少 p^{1/40−ε} 个特征零系统，无剩余类、p−1 光滑性和约化分量条件。在按 log s 加权至少 39/40−ε 的惯性阶上每个标号均有该共同下界。对任意充分大 s|p−1 另有逐阶下界。

- [**R2119-strict-second-and-eighth-powers-for-the-entire-eisenstein-product**](results/R2119-strict-second-and-eighth-powers-for-the-entire-eisenstein-product.md) 已证明。对全部商域为 Q(√−3) 的实际正规化深度积 P，无共同 CM 比较假设。非立方 J 满足 AB≫P^{2+c}，立方 J 满足 B≫D_F≫P^{8+c}，绝对有效。A 是去六非三倍赋值根，B 是 J−1728 去六正奇赋值根，F 是三线旋转域。用短段十二次迹和长段四循环同时比较。

- [**R2119-common-principal-support-on-a-class-number-one-component-and-two-fixed-partners**](results/R2119-common-principal-support-on-a-class-number-one-component-and-two-fixed-partners.md) 已证明。同一类数一 CM 分量上，每个奇素幂主系惯性标号至少有 ≫√p/log p 个共同单零系统。p≡3 mod4 所有来源可统一配固定高斯点，p≡5 mod8 全部配 8000 点，各得至少 p^{1/2−o(1)} 个共同系统。

- [**R2119-the-gaussian-period-meets-every-nongaussian-residual-block-of-a-rational-source**](results/R2119-the-gaussian-period-meets-every-nongaussian-residual-block-of-a-rational-source.md) 已证明。p≡3 mod4 且约化非 1728 时，原有理点的每个奇类群可见模二二面体标号均与固定高斯 CM 点共享至少 2^{v₂(p+1)−2} 个几何单零系统。用高斯单位配对后再专化，在两个有理阶上同时产生所需列。p≡7 mod8 时几乎所有相关角色还可加倍。

- [**R2119-component-pairings-force-common-support-at-every-inertia-label**](results/R2119-component-pairings-force-common-support-at-every-inertia-label.md) 已证明。两组原有理除子的超奇异列施加次数理想一次和三次后，模 s 加权配对秩 r 迫使每个允许 s 幂惯性阶的每个标号上都有至少 r 个共同的特征零系统。由 Grothendieck 配对与正交商消挠，包含全部二部及 s=3。

- [**R2119-the-full-principal-row-of-an-old-steinberg-times-a-cuspidal-type**](results/R2119-the-full-principal-row-of-an-old-steinberg-times-a-cuspidal-type.md) 已证明。原八面体权一乘积在 p 处由旧 Steinberg 与深度零尖点型投到主系时，所有非零频率且和非零的系数都是平移范数圆和。若角色阶大于 p−1，则有同一 p 上素位使它们全为单位，模 p 化为一个纯幂。包括所有本原中心角色的延拓。

- [**R2119-exact-pure-power-hecke-modules-on-all-supersingular-lifts**](results/R2119-exact-pure-power-hecke-modules-on-all-supersingular-lifts.md) 已证明。模 p² 提升的纯单坐标次数 ≤d 函数恰为特殊纤维函数直和权 d(p−1) 的尖点空间，1≤d<p，作用为 lT_l。用扩充 Serre 导子的 d 阶算子实现，两个部分同谱不交，每个新系统在纯方向只出现在唯一的本征线上。

- [**R2119-regular-angular-tests-and-the-derivative-cost-of-two-centre-height-collisions**](results/R2119-regular-angular-tests-and-the-derivative-cost-of-two-centre-height-collisions.md) 已证明。p≡1 mod4 时全部有理超奇异点的实际坏靶仿射秩缺 k，迫使每个本原惯性标号至少 k/2 个导数消失，所有正规奇标号合计至少 (p−1)k/8 个。全谱仅本原标号加主系补迹即仿射独立。

## 当前缺口和工作文件

任意两原点均有大量共同特征系统，去掉了按分量选择 CM 伙伴的需要。但在所有小类数域分裂的 p 上未必有有理 CM 点；共同因子的整格性和实际约化仍待利用。

提高短范数倍数计数的有效范围，并推广到真正的 CM 迹列。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
