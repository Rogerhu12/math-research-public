# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：e35536f0c396219ebbee924cd72cef398f447629。

## 近期已证明

- [**R2119-the-mixed-angular-test-on-every-supersingular-lift-modulo-p-squared**](results/R2119-the-mixed-angular-test-on-every-supersingular-lift-modulo-p-squared.md) 已证明。在未分歧二次环上、特殊纤维 q 次 Frobenius 为 [−p] 时，两条共轭曲线的加权自配对之和除以 2pβ 后只取决于模 p² 同构类。逐项确定了 Witt 变形中各次 Frobenius，允许特殊自同构。

- [**R2119-two-digits-of-the-short-equation-suffice-for-the-mixed-angular-test**](results/R2119-two-digits-of-the-short-equation-suffice-for-the-mixed-angular-test.md) 已证明。在有理好超奇异短模型上，任意 f_m 整指数乘积的加权自配对模 p² 已由模型模 p² 确定。变形的内部项由双重 Kronecker 关系消去，边界项由 Coleman 范数、首层 Miller 轨道与 Cartier 系数恒等式消去。

- [**R2119-three-lifting-digits-suffice-for-the-mixed-angular-test**](results/R2119-three-lifting-digits-suffice-for-the-mixed-angular-test.md) 已证明。两个输入允许取不同的归一化乘积。短模型模 p³ 相同时，在相同严格 Lubin–Tate 坐标下首层加权 Hilbert 和模 p² 不变。模 p 分母只有一项负次，模型变化的最后两项由 Cartier 与短式的二次项消失共同消去。

- [**R2119-two-divided-derivatives-for-the-first-full-precision-angular-test**](results/R2119-two-divided-derivatives-for-the-first-full-precision-angular-test.md) 已证明。在好超奇异局部模型上，真实加权 Hilbert 互反式的模 p² 值等于一个有限常数项。混合层项和两个除幂导数均已显式化；给出所需截断与精度。它的模 p 消失是自动的。

- [**R2119-the-two-fixed-cardano-directions-and-their-individual-conductor-bounds**](results/R2119-the-two-fixed-cardano-directions-and-their-individual-conductor-bounds.md) 已证明。二挠符号为 −3、J 非立方且写成 1728(1−u²) 时，两个固定方向 u±1 的三次支撑各自满足 D_K T± ≫ P_K^{4−ε}（K≠Q(√−3)）。同域时除二与三同时分歧的方向外，每一方向去 6p 后均至少 p/(log²p log log p)，允许任意真极点。

- [**R2119-near-linear-mixed-conductor-and-the-entire-rational-height-in-the-wild-switch**](results/R2119-near-linear-mixed-conductor-and-the-entire-rational-height-in-the-wild-switch.md) 已证明。在三处非立方、二处非三倍赋值、二号未分歧分支，即使真实 Cartan 判别式任大，只要三次号与 δε_K 的去 6p 联合支撑 C≤p^{1−δ}，全有理高度满足 h(J)≪p^{4/3+ε}C^{2/3}。C≤p^{3/4−δ} 时必整，密度一素数上整个前窗必整。

- [**R2119-the-wild-ternary-hurwitz-moment-with-every-small-local-p-angle**](results/R2119-the-wild-ternary-hurwitz-moment-with-every-small-local-p-angle.md) 已证明。在 Q(√−3) 的三处野环类角色被六杀、去 6p 导子 C≤p^{1−δ} 时，二处根据真实单位角取 Steinberg 或符号。每个阶 p−1 或 (p−1)/2 的主系均有 ≫p^{−ε}(p/C)^{2/3} 个非零系统。p 单位角可以平凡或二次，靠二处固定剩余嵌入排除反向轴。

- [**R2119-height-and-quadratic-discriminants-in-the-wild-binary-switch**](results/R2119-height-and-quadratic-discriminants-in-the-wild-binary-switch.md) 已证明。三处非立方、二处非三倍赋值、二挠符号 δ 在二未歧时，若三次号与 δε_K 的去 6p 联合支撑 C≤p^{1/2−η}，则 h(J)≪_ε p^{7/4+ε}√C。全部大异常深度积同阶有界，p 必为唯一最大且深度一。Cartan 判别式与二号判别式都至少 p^{16/3+c}。

## 当前缺口和工作文件

这给出了几何同源轨上的函数。它的共同零点与真实曲线的关系还需借助整条同源轨或额外的局部限制。

从自配对恢复 Manin 边，推导其无平滑 Hecke 关系及 CM 迹。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本次断线期间的五项结论已逐项远程快进提交，现已恢复部分克隆并同步。
