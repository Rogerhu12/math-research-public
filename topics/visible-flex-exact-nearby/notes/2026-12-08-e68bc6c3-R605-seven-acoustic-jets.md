# R605 — 真脚仅用七个 scalar jet，完整径向 Hessian 仍由 Gauss 单付

[R605共同域与全联合Hessian](../results/R605-a-common-nonlinear-domain-and-full-joint-hessian-for-both-true-feet.md)的速度状态、方向和位移预算中，可将八 jet 范数替换为删去 \(H_{ss}h\) 后的七 jet 范数
\[
 \|h\|_{\rm ac}=\max\bigl(
 |h|,\ |h_t/w_A|,\ |h_\theta/w_A|,
 |H_{s\theta}h|,\ |H_{\theta\theta}h|,
 |h_t/w_A^2|,\ |h_\theta/w_A^2|\bigr).
\tag{1}
\]
原 scalar 仍为径向 \(C^2\) 且角向解析；这里只消除真实速度不使用的一个范数费用。该声明不改变 R599/R600 的完整八 jet 条件，也不取消强恢复、Cauchy 或全时嵌入的径二阶条件。

## 精确依赖和完整 mixed

真实速度为
\[
 c_\sigma={-M+\sigma\sqrt{-KW}\over C},\quad
 W=2v-(p^2+a^2)/w^2,\quad
 C=(v_{\theta\theta}+up)/w^2-1,\quad
 M=(v_{t\theta}-ua)/w^2 .
\]
它的 scalar 依赖恰为 \(v,p,a,v_{\theta\theta},v_{t\theta}\)，不含 \(v_{tt}\)。中间区 T=id；[完整三槽源](r508_physical_material_integral/r603_middle_joint_velocity.py)中的状态盒、C/M/W的一二阶商式只用了上述五个原始分量及其七个有权界。所有 η/ξ mixed 也不引入 \(v_{tt}\)。

根区的固定参考坐标给
\[
 v(T)=v_A(T)+h,\quad p(T)=v_{A,t}(T)+h_t/J,\quad
 a(T)=v_{A,\theta}(T)+h_\theta,
\]
\[
 v_{\theta\theta}(T)=v_{A,\theta\theta}(T)+h_{\theta\theta},\quad
 v_{t\theta}(T)=v_{A,t\theta}(T)+h_{t\theta}/J .
\]
因此即使两次对η微分，自由 h 仍只通过这五个量进入。已知基场的三阶径导、\(J_\eta,J_{\eta\eta}\) 均已付；没有未知 \(h_{tt}\) 或未知纯径三阶。[根区完整有向AD](2026-12-08-e68bc6c3-R603-aligned-scalar-root-prices.mjs)逐项实现的正是这些表达式。复带扩展只改变已知基场和分母价格，也不增加自由 scalar 依赖。

故原中间 \(.001\)、根 \(2\,10^{-6}\) 的速度状态条件及全部一二阶方向表均可采用 (1)。R605改用固定基北物理Z，以速度差的积分而非新场的 \(H\) 传输来证明共同域，因而其实际流延伸、Gi响应和两个标签交叉估计也未再使用自由 \(H_{ss}h\)。基流里已有的原基 \(H\) 仍完整保留。

## 七 jet 的根肩转换

在[完整逐分量矩阵](2026-12-08-e68bc6c3-R605-state-dependent-root-jets.md)中，删去第3行 \(H_{ss}\) 后，\(J_t\) 不出现在任何剩余行。保持该页
\[
 j=64657E,\quad d=.4j+.008276E,\quad q=e^{.8276E},
 \qquad 0\le E=|\delta\eta|\le10^{-7},
\]
物理→参考和参考→物理的七 jet 统一因子分别为
\[
 C_{\rm pr}=q^2(1+j+d),\qquad
 C_{\rm rp}=q^2{1+d\over1-j}.
\tag{2}
\]
对原平台取 j=0；对整个肩部窗，式 (2) 随 E 单调递增，Q160给
\[
 C_{\rm pr}<1.009052148,\qquad
 C_{\rm rp}<1.009111057<1.01 .
\]
无需把 E 收到 \(10^{-12}\) 才得到接近一的声学转换。这个改进来自精确分量依赖，不来自省略径向正则要求。

例如在整个 E≤10⁻⁷ 窗，若物理七 jet 各≤\(1.982\,10^{-6}\)，则参考七 jet 各小于 \(2\,10^{-6}\)。同一实际场的物理 \(H_{ss}\) 仍须独立达到 Gauss 强球要求；这里不对它作任何自动推断。逐片代入R605时，应使用真实七个分量的最大值，或者继续保留更细的逐分量矩阵，不以 \(H_{ss}\) 的窄峰扩大实际脚点位移费用。

[新Q160消费者](2026-12-08-e68bc6c3-R605-seven-acoustic-jets.mjs)aa0e6ff0在 active JavaScript isolate 实际执行；[收据](2026-12-08-e68bc6c3-R605-seven-acoustic-jets-receipt.json)记录代数与原速度程序blob、六个实际η尺度及精确Q160结果。只消费既有速度代数与刚付的坐标矩阵，没有重跑原物理观察、原场或八波。
