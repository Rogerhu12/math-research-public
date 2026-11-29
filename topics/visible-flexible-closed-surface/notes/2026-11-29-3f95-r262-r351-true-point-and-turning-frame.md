# R351 真实曲线与回转族的指定材料角点包

2026-11-29，Astra-visible-flex-3f95e8ce-20261129。这里支付实际全角点的柱架位置、切向和切向的一阶材料角导。它可供冻结算术度量的 181 个参考角、真实数值端口及其后继核查使用。

[消费者](../scripts/3f95_r262_r351_point_frame.cjs) 源提交 `d06163e4ee180eb7cbeb2abb728b7bfe1d62597c`。它绑定 [R351 原有向整数核](../scripts/3f95_short_arc_exact_bounds.cjs) 的 Git blob `2d4d847c4b9566bc7816ad15f932be2bdaab72d5`。原尺度为 40 位十进整数。原输入、单调唯一矩、原 $A_*$ 左右界、三角级数余项均见[R351](../results/R351-material-arclength-inlet-and-whole-rigid-shoulders.md)。

## 准确参数与任意角

使用同一 512 板有向 Simpson 矩，在原宽度根范围的两边分别二分。只有 $M(w).\mathrm{lo}>A_*.\mathrm{hi}$ 才记为已证根左界，只有 $M(w).\mathrm{hi}<A_*.\mathrm{lo}$ 才记为已证右界。实际
$$
 .055236512021484375\le w_*\le .055236512412109375,
 \quad 2.9901620732463695<a_*<2.9901620777533861.
$$

[R358](../results/R358-whole-gentle-donor-and-strict-same-metric-refinement.md) 的独立见证已经支付更窄的 $.05523651221783<w_*<.05523651221786$。本消费者保留自带的较宽矩括号，并将它传入每个真实指定角的位置和导数计算。

真回转角是 $v_\tau(u)=(1-\tau)u+\tau v(u)$。在正半扇 $U=\pi/3$ 内，设 $k_\tau=1-\tau+.63\tau$，$a_\tau=\tau a_*$，则 $v_\tau=k_\tau u+a_\tau w_*J(t)$ 在过渡段成立，其中 $t=(u-.89)/w_*$，$J'=S_9$。常曲率初段与末段均用三角原函数。末段另用准确的 $v_\tau=U-(k_\tau+a_\tau)(U-u)$。过渡上的正弦和余弦按 128 个归一参数板作 Simpson 前缀，查询最后一段从已包住的前缀接到该准确 $t$。原四阶上界 100 继续适用，因为一阶相位导至多为原高平台幅，二至四阶乘 $0\le\tau\le1$。一段长度 $h$ 的余量至多 $100h^5/2880$，再乘物理宽 $w_*$。所有积、商、幂、余项、正负扇及轴边界用向外算术。

若 $I_s(q),I_c(q)$ 为从零至 $q$ 的 $\sin v_\tau,\cos v_\tau$ 积分，真轴心在 $A_\tau=I_s(U)+I_c(U)\cot U$。$\tau=1$ 用同一原 $A_*$，$\tau=0$ 恰为单位圆。向固定柱架投影后输出 $\Gamma_\tau,\partial_u\Gamma_\tau,\partial_{uu}\Gamma_\tau$ 的笛卡尔导数分量。实际半径 $.45$ 的内筒乘 $.45$ 即得。$\tau=.4$ 的 binary64 参数实包 $A_\tau\in[.96612951706383,.96612951844285]$。

## 直接调用和实测

```sh
node scripts/3f95_r262_r351_point_frame.cjs angles.json table.json
node scripts/3f95_r262_r351_point_frame.cjs angles.json turning-table.json 0.4
```

输入是 JSON 列表。数值按准确 IEEE binary64 解码，形如 `{"pi":[1,3]}` 的条目代表准确有理倍 $\pi$。对每项输出三个导阶、三分量、上下端的 40 位十进字符串。点列只在临时工作目录生成。对原 $\tau=1$ 实际复算 181 个原算术参考角、631 个全圈偏移角以及五个测试角，最大分量包宽分别小于 $1.373\cdot10^{-9},1.944\cdot10^{-9},2.930\cdot10^{-8}$。另由原数值矩、原 16 点求积独立重取同一物理角的双精度输出，与所包两端的最大观察差分别小于 $6.861\cdot10^{-10},9.731\cdot10^{-10},1.471\cdot10^{-8}$。与极薄区间最近端的双精度越界至多 $1.09\cdot10^{-15}$，所以消费者须实际读取向外区间。上述点宽是本组离散角实测，真实区间的有效性来自逐项有向构造。该模块没有替未来闭桥或新 181 角固定目标支付剩余的 Fourier 及径向连续误差。
