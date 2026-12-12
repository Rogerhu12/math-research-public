# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：4472af20b610bc4d669e4d083c1c9aaa67830e98。

## 近期已证明

- [**R2119-near-linear-mixed-conductor-and-the-entire-rational-height-in-the-wild-switch**](results/R2119-near-linear-mixed-conductor-and-the-entire-rational-height-in-the-wild-switch.md) 已证明。在三处非立方、二处非三倍赋值、二号未分歧分支，即使真实 Cartan 判别式任大，只要三次号与 δε_K 的去 6p 联合支撑 C≤p^{1−δ}，全有理高度满足 h(J)≪p^{4/3+ε}C^{2/3}。C≤p^{3/4−δ} 时必整，密度一素数上整个前窗必整。

- [**R2119-the-wild-ternary-hurwitz-moment-with-every-small-local-p-angle**](results/R2119-the-wild-ternary-hurwitz-moment-with-every-small-local-p-angle.md) 已证明。在 Q(√−3) 的三处野环类角色被六杀、去 6p 导子 C≤p^{1−δ} 时，二处根据真实单位角取 Steinberg 或符号。每个阶 p−1 或 (p−1)/2 的主系均有 ≫p^{−ε}(p/C)^{2/3} 个非零系统。p 单位角可以平凡或二次，靠二处固定剩余嵌入排除反向轴。

- [**R2119-height-and-quadratic-discriminants-in-the-wild-binary-switch**](results/R2119-height-and-quadratic-discriminants-in-the-wild-binary-switch.md) 已证明。三处非立方、二处非三倍赋值、二挠符号 δ 在二未歧时，若三次号与 δε_K 的去 6p 联合支撑 C≤p^{1/2−η}，则 h(J)≪_ε p^{7/4+ε}√C。全部大异常深度积同阶有界，p 必为唯一最大且深度一。Cartan 判别式与二号判别式都至少 p^{16/3+c}。

- [**R2119-full-rank-on-inert-hecke-rows-for-each-actual-cubic-rankin-type**](results/R2119-full-rank-on-inert-hecke-rows-for-each-actual-cubic-rankin-type.md) 已证明。在裸三次与二号补位两种正根数情形，去小处支撑 C≤p^{1/2−δ} 时，每一个容许的 p 主系都至少有 ≫p^{1/4−ε}/√C 个非零四次中心值系统，即使合并 χ₋₃ 扭对。其惰性素特征值向量张成全部选定坐标。

- [**R2119-the-binary-sign-switch-for-the-wild-ternary-moment-over-varying-cartan-fields**](results/R2119-the-binary-sign-switch-for-the-wild-ternary-moment-over-varying-cartan-fields.md) 已证明。真实 J 在三处不为立方、二处赋值非三倍、二挠符号 δ 在二未歧时，令 x=δ 或 δε_K。若去 6p 后三次号与 x 的分歧并集支撑 C_x≤p^{1/2−η}，则 J 整，且只能 x=δε_K。允许任意大原 Cartan 判别式及 p 处的二次分歧。

- [**R2119-the-actual-ternary-integrality-and-height-test-through-square-root-support**](results/R2119-the-actual-ternary-integrality-and-height-test-through-square-root-support.md) 已证明。充分大异常 p 若 J 非有理立方而三处为局部立方，且三与 p 外所有非三倍赋值的素支撑积 C≤p^{1/2−δ}，则 J 整、h(J)≪_ε p^{2+ε}。允许 p 处好约化，不限实际 Cartan 域。全部大异常素数均为 2 mod3。

- [**R2119-square-root-range-for-the-actual-ternary-rankin-moment**](results/R2119-square-root-range-for-the-actual-ternary-rankin-moment.md) 已证明。任意非立方 J 在三处为局部立方时，真实三次分歧支撑 C≤p^{1/2−δ} 即保证每个阶大于六的主系有指定尖系的四次张量中心非零。允许 p 分裂或不分歧。保留径向双 Bessel 界、平移后的公共范数约束和真实零频消失。

- [**R2119-short-correspondences-for-a-bounded-artin-component-and-the-original-ternary-height**](results/R2119-short-correspondences-for-a-bounded-artin-component-and-the-original-ternary-height.md) 已证明。短整 Hecke 对应的高度界可用于任意有界阶的实际 Artin 商。在原三挠非平凡划分商上，若此前的 C≤p^{1/6−δ}、J 在三处局部立方且 p 处赋值非三倍，则 h(J)≪_ε p^{2+ε}。不限制 Cartan 域。

## 当前缺口和工作文件

三处野分支已从平方根推进到近线性实际支撑，但 C 可任大。还要处理二处不匹配或无辅助导子上界时的原像。

把原三挠与二挠的三次角色按真实共同域分开，并继续核算无外部小导子假设的局部全精度符号。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本次断线期间的五项结论已逐项远程快进提交，现已恢复部分克隆并同步。
