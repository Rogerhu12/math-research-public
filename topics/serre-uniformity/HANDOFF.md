# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：728e19ab1116fabf9790898e1c39da2c1d88ee8d。

## 近期已证明

- [**R2119-common-principal-support-on-a-class-number-one-component-and-two-fixed-partners**](results/R2119-common-principal-support-on-a-class-number-one-component-and-two-fixed-partners.md) 已证明。同一类数一 CM 分量上，每个奇素幂主系惯性标号至少有 ≫√p/log p 个共同单零系统。p≡3 mod4 所有来源可统一配固定高斯点，p≡5 mod8 全部配 8000 点，各得至少 p^{1/2−o(1)} 个共同系统。

- [**R2119-the-gaussian-period-meets-every-nongaussian-residual-block-of-a-rational-source**](results/R2119-the-gaussian-period-meets-every-nongaussian-residual-block-of-a-rational-source.md) 已证明。p≡3 mod4 且约化非 1728 时，原有理点的每个奇类群可见模二二面体标号均与固定高斯 CM 点共享至少 2^{v₂(p+1)−2} 个几何单零系统。用高斯单位配对后再专化，在两个有理阶上同时产生所需列。p≡7 mod8 时几乎所有相关角色还可加倍。

- [**R2119-component-pairings-force-common-support-at-every-inertia-label**](results/R2119-component-pairings-force-common-support-at-every-inertia-label.md) 已证明。两组原有理除子的超奇异列施加次数理想一次和三次后，模 s 加权配对秩 r 迫使每个允许 s 幂惯性阶的每个标号上都有至少 r 个共同的特征零系统。由 Grothendieck 配对与正交商消挠，包含全部二部及 s=3。

- [**R2119-the-full-principal-row-of-an-old-steinberg-times-a-cuspidal-type**](results/R2119-the-full-principal-row-of-an-old-steinberg-times-a-cuspidal-type.md) 已证明。原八面体权一乘积在 p 处由旧 Steinberg 与深度零尖点型投到主系时，所有非零频率且和非零的系数都是平移范数圆和。若角色阶大于 p−1，则有同一 p 上素位使它们全为单位，模 p 化为一个纯幂。包括所有本原中心角色的延拓。

- [**R2119-exact-pure-power-hecke-modules-on-all-supersingular-lifts**](results/R2119-exact-pure-power-hecke-modules-on-all-supersingular-lifts.md) 已证明。模 p² 提升的纯单坐标次数 ≤d 函数恰为特殊纤维函数直和权 d(p−1) 的尖点空间，1≤d<p，作用为 lT_l。用扩充 Serre 导子的 d 阶算子实现，两个部分同谱不交，每个新系统在纯方向只出现在唯一的本征线上。

- [**R2119-regular-angular-tests-and-the-derivative-cost-of-two-centre-height-collisions**](results/R2119-regular-angular-tests-and-the-derivative-cost-of-two-centre-height-collisions.md) 已证明。p≡1 mod4 时全部有理超奇异点的实际坏靶仿射秩缺 k，迫使每个本原惯性标号至少 k/2 个导数消失，所有正规奇标号合计至少 (p−1)k/8 个。全谱仅本原标号加主系补迹即仿射独立。

- [**R2119-drinfeld-angular-traces-and-the-derivative-cost-of-compact-height-collisions**](results/R2119-drinfeld-angular-traces-and-the-derivative-cost-of-compact-height-collisions.md) 已证明。p≡3 mod4 时 Drinfeld 部分迹等于按除环剩余角加权的自同源和。非特殊有理分量相对高斯靶的秩缺 k，强迫每个本原惯性标号至少 k/2 个导数消失，共至少 (p+1)k/8 个。任意碰撞使每个本原标号和至少半数奇标号有三阶以上中心零。

- [**R2119-one-cm-trace-with-large-common-support-for-every-rational-source**](results/R2119-one-cm-trace-with-large-common-support-for-every-rational-source.md) 已证明。每个充分大 p 可先固定一个奇类数惰性域，使其 CM 迹与任意原有理点共同支撑至少 h(−4p)/6 个环面单零系统（p≡1 mod4）；p≡3 mod4 除约化 1728 外共同支撑至少 (4/27)h(−4p)·2^{v₂(p+1)−2} 个二幂型单零系统。两者在每个共同因子上张同一系数域直线。

## 当前缺口和工作文件

两组剩余类已有与 p 无关的单个 CM 伙伴。p≡1 mod8 可取随 p 变化的奇类数域，但仍需把共同支撑转成对非 CM 点的限制。

研究固定 CM 支撑在辅助素数的 Kummer 约化及其相对整格。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
