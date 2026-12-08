# R605 — 随实际根控制变化的八 jet 双向转换

令 \(k(x,\theta)\) 是相对于实际 R596 基场的物理标量增量，\(h(t,\theta)=k(T_\eta(t),\theta)\) 是[固定参考 scalar](2026-12-08-e68bc6c3-R603-aligned-scalar-coordinate.md)。本页给把真实 Newton 物理数据接入 [R605](../results/R605-a-common-nonlinear-domain-and-full-joint-hessian-for-both-true-feet.md) 所需的逐分量界。两边范数都用基度量 \(g_A\)：分别在物理点 \(T_\eta(t)\) 和参考点 t 取值；变成 \(g_p\) 的度量比较仍独立保留。

记 \(E=|\delta\eta|\le10^{-7}\)，\(J=T_t\)，
\(w_0=w_A(t),w_T=w_A(T(t)),u_0=u_A(t),u_T=u_A(T(t))\)。
[两侧基 jet 收据](2026-12-08-e68bc6c3-R603-two-sided-base-jets-receipt.json)在整个 swept 根窗给
\[
 |u_A|<.4,\qquad |u_A'|<.004.
\]
结合[真实移动根](2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json)与[肩部](2026-12-08-e68bc6c3-R603-root-alignment-shoulders-receipt.json)，
\[
 |T-t|\le2.069E,\quad |J-1|\le j=64657E,\quad
 |J_t|\le j_1=3450000000E,
\]
\[
 |u_T-u_0|\le d_u=.008276E,\qquad
 \max(w_T/w_0,w_0/w_T)\le q=e^{.8276E}.
\]
根平台处 J=1、\(J_t=0\)，故取 j=j₁=0，其余界不变。所有 swept 点仍在已证根两侧 \(.00015\) 窗内。令 \(d=.4j+d_u,\ j_+=1+j,\ j_-=1-j>0\)。

按
\[
 (k,\ k_x/w_T,\ k_\theta/w_T,\
 H_{ss}k,\ H_{s\theta}k,\ H_{\theta\theta}k,\
 k_x/w_T^2,\ k_\theta/w_T^2)
\]
排列物理八 jet 的非负上界 \(e_0,\ldots,e_7\)。参考 h 的相同次序上界为
\[
 \begin{aligned}
 \bar e_0&\le e_0,&
 \bar e_1&\le qj_+e_1,&
 \bar e_2&\le qe_2,\\
 \bar e_3&\le q^2[j_+^2e_3+(j_1+j_+d)e_6],&
 \bar e_4&\le q^2[j_+e_4+d e_7],\\
 \bar e_5&\le q^2[e_5+d e_6],&
 \bar e_6&\le q^2j_+e_6,&
 \bar e_7&\le q^2e_7.
 \end{aligned}
\tag{1}
\]
反向给定参考上界 \(\bar e_i\)，物理 k 满足
\[
 \begin{aligned}
 e_0&\le\bar e_0,&
 e_1&\le qj_-^{-1}\bar e_1,&
 e_2&\le q\bar e_2,\\
 e_3&\le q^2[j_-^{-2}\bar e_3+
     (d j_-^{-2}+j_1j_-^{-3})\bar e_6],&
 e_4&\le q^2j_-^{-1}[\bar e_4+d\bar e_7],\\
 e_5&\le q^2[\bar e_5+d j_-^{-1}\bar e_6],&
 e_6&\le q^2j_-^{-1}\bar e_6,&
 e_7&\le q^2\bar e_7.
 \end{aligned}
\tag{2}
\]
尤其窄肩的 \(J_t\) 只乘径向一阶 jet \(e_6\)，不应乘全部二阶 jet 的最大值。

证明直接由
\[
 h_t=Jk_x,\quad h_{tt}=J^2k_{xx}+J_tk_x,\quad
 h_{t\theta}=Jk_{x\theta},\quad h_{\theta\theta}=k_{\theta\theta}
\]
及协变项得到。例如
\[
 H_{ss}h=(w_T/w_0)^2\{J^2H_{ss}k+
 [J_t+J(Ju_T-u_0)]\,k_x/w_T^2\}.
\]
两个混合系数分别是 \(Ju_T-u_0\) 与 \(Ju_0-u_T\)，模均≤d。反解链式法则得 (2)。这里没有未知径向三阶，物理角也没有改变；原角复带完全保留。

只为比较，若把输入八个分量都压成一个统一最大值，肩部的矩阵最大行和为：

| 实际 η 增量上界 | 物理→参考 | 参考→物理 |
|---|---:|---:|
| \(10^{-12}\) | <1.003451 | <1.003451 |
| \(10^{-11}\) | <1.034502 | <1.034502 |
| \(10^{-10}\) | <1.345016 | <1.345023 |
| \(10^{-9}\) | <4.450156 | <4.450825 |
| \(10^{-8}\) | <35.501553 | <35.568561 |
| \(10^{-7}\) | <346.015634 | <352.795215 |

平台的两向因子即使 E=10⁻⁷ 仍小于1.000000167。旧统一400倍界因而仍正确；对于实际小η或者很小的径向一阶jet，(1)、(2)严格保留更细信息。代入者仍须取得真实全场的八个分量，不能用弱能量自行填充。

[Q160源](2026-12-08-e68bc6c3-R605-state-dependent-root-jets.mjs)28845c28在 active JavaScript isolate 执行同一纯函数，固定原三收据和代数blob；[短收据](2026-12-08-e68bc6c3-R605-state-dependent-root-jets-receipt.json)保存六个实际控制尺度、两类区域和最大窗稀疏矩阵。没有重跑原根、场或八波producer。本页只转换实际已有jet，尚不声称未知完整修正进入非线性球。
