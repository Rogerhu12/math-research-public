# R605 — 从两个真实脚残差直接得到规定旋数的数值校正预算

本页把[真实有序返回重落点](2026-12-08-e68bc6c3-R596-uniform-direct-phase-retraction.md)的抽象标签下界和返回误差换成同一R596/R605输入上的明确数字。保该页的实三重/反射对称、真实正负脚和所有物理强管假设。另采用R605的根七jet≤\(2\,10^{-6}\)、\(|\delta\eta|\le10^{-7}\)，以及北标签
\(\widehat H_N(X)=H_{N,A}(X)+k_N(X)\)，
\(\|k_N'\|_{|\Im X|\le.00039}\le.01\)。

## 1. 当前北密度和标签导数

令 \(Q_p=-w_pC_p/\sqrt{W_p}>0\) 为新场在其真实北turn的密度；\(Q_A\) 为原锚北密度。北根对齐的[完整复速度/分母价格](2026-12-08-e68bc6c3-R603-complex-root-joint-velocity.md)还给出
\[
 |\partial_h\log Q_p|<7.307254<10,\qquad
 |\partial_\eta\log Q_p|<82.776368<100
\]
（h方向按参考七jet单位范数）。第一式直接用
\(Q_h/Q=C_h/C-W_h/(2W)\)；
第二式加实际 aligned \((\log w)_\eta\)。分母用北 \(|C|>.45,\ \Re W>1.05\)，Cη/Wη使用完整已付根平台表。整个η窗和scalar球均包括在其中。因此
\[
 |\log(Q_p/Q_A)|\le 10(2\,10^{-6})+100(10^{-7})
 =.00003.
\tag{1}
\]
根处控制 \(x d_1A_3,x d_1\) 恒零，故移动x时 \(Q_p\) 不变。

原真实[北曲率标签](../results/R592-analytic-characteristic-coordinates-at-the-forty-seven-mode-rotation-root.md)给
\(\chi_N'>.87443078,\ q_N<.919527625130,\ Q_A>.739814705\)。
曲率角满足 \(d\Phi_N/dX=Q_A/q_N\)，故以物理角θ求导，
\[
 {dH_{N,A}/d\theta\over Q_A}
 ={3\chi_N'\over q_N}
 >2.852869525947.
\]
k_N以X=3θ为变量，故其物理导数误差≤.03。用(1)，当前 primitive \(I_N'=Q_p\) 中的北标签
\(H=\widehat H_N\circ I_N^{-1}\) 满足
\[
 H'\ge\left(
 {3(.87443078)\over.919527625130}
 -{.03\over.739814705}\right)e^{-.00003}
 >2.812234463268>2.8.
\tag{2}
\]
这一步使用当前密度与原密度的严格比较，没有把原 primitive 直接当新 primitive。

## 2. 两脚残差就是被共轭返回的误差

设独立南标签为 \(\widehat H_S\)，并保
\[
 e_\pm=\widehat H_N\circ f_\pm-\widehat H_S\mp\pi\alpha.
\]
真返回为 \(R=f_+\circ f_-^{-1}\)。消去同一个南标签，精确得到
\[
 \widehat H_N R\widehat H_N^{-1}(u)-u-2\pi\alpha
 =(e_+-e_-)\circ f_-^{-1}\circ\widehat H_N^{-1}(u).
\tag{3}
\]
所以实圆上的返回误差恰是
\(\epsilon=\|e_+-e_-\|_\infty\)，没有额外的南逆标签损失。

已有direct正脚界给，在固定 \(I_N\) 中，
\[
 \partial_xR>.00346969(1+R').
\]
结合(2)，原严格排序/连续旋数比较可用本页(3)的ε。若控制两侧留下的余量超过 \(103\epsilon\)，便存在唯一控制值恢复原规定无理旋数，且
\[
 \boxed{\ |\delta x|\le102.484409\,\epsilon<103\epsilon.\ }
\tag{4}
\]
无理旋数的唯一性仍用原实光滑有序返回论证；没有在开球上假设旋数可微。ε以归一标签弧度计，不能未经 \(2\pi\) 换算就代入cycles误差。

## 3. 对共同声学域和全Gauss强管的附加费用

控制支集严格离开两根；其上 \(T_\eta=\mathrm{id}\)。原有
\[
 (|d_1|,|d_1'|,|d_1''|)
 \le(.00342^2,.00342,1),\quad
 (|A_3|,|A_3'|,|A_3''|)<(2.32,.789,3.14),
\]
以及 \(w_A>1.5814,\ |u_A|<.4\)。控制在X中阶数至多3，在R605的 \(|\Im X|\le.0027\) 加入 \(e^{.0081}\)。直接恢复物理协变项后，unit \(d_1A_3\) 的七jet最大值
\[
 <.005058132<.0051.
\]
其径二阶槽在该带也<.936518；全物理强管仍可沿用原direct证明的保守unit价2。它与metric控制共同移动，不只计算metric列。

用R605完整三槽第一价，真正控制方向的位移费用为
\[
 A_{\rm control}
 \le .0051(140.643614)+.878705431
 <1.595988<1.6.
\tag{5}
\]
全域scalar列在这里是保守正费用；根处控制恒零，没有额外移动根项。由(4)、(5)，只要整个校正段仍在已验证状态盒中，便有
\[
 \Delta D<164.8\,\epsilon,\qquad
 \Delta\|h\|_{{\rm ac},{\rm middle}}<.5253\,\epsilon .
\tag{6}
\]
可为完整物理scalar强预算保留 \(206\epsilon\) 的附加余量；metric \(d_1\) 的相应强jet也在此更大预算之内。外cut trace及两根邻域均不被紧支控制改变，但其对Gauss体残差的影响须真实收费。

例如实际应用时，应同时验证：当前 \(|x|\) 离 \(10^{-4}\) 边界的距离大于 \(103\epsilon\)；R605位移预算离 \(10^{-4}\) 的距离大于 \(164.8\epsilon\)；中间七jet和完整Gauss强管分别容下(6)及上述全强费用。这些是明确可检查的剩余预算，不声称任何尚未求出的完整修正已经满足它们。

[Q160新消费者](2026-12-08-e68bc6c3-R605-explicit-phase-reset-budget.mjs)1099a640在active JavaScript isolate执行同一纯函数，实际核过所有严格门；[短收据](2026-12-08-e68bc6c3-R605-explicit-phase-reset-budget-receipt.json)保完整密度导数、实际标签下界、unit控制八jet及校正价格。原direct脚producer没有重跑。

(4)只恢复真正目标旋数。恢复后新的精确解析共轭标签、全部Gauss/Cauchy残差及统一全角逆仍要由实际后续消费者关闭；R605两未知标签不会因此自动消失。
