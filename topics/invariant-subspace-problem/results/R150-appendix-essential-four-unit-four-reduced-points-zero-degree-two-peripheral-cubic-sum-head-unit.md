# R150：零点 degree2 的外围三次总头 $\delta T+6a^2$ 为单位

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。


## 1. 准确原范围

本篇沿用四约化单位活动点、孤立零单点的原 degree2 剩余图。权为 $(a,-a,c,d)$，$c+d=1$；零点只邻 $A,B$，两非零极化值相等。以已付邻边 $G_{AB}$ 归一化，记

$$
\alpha=a^2,\quad \pi=cd,\quad \delta=d-c,\quad
\delta^2+4\pi=1,\quad h=4\alpha-1,\quad Z=G_{CD}/G_{AB},
$$

以及完整四 mean 呈示中的 $M,T,\mathscr L$ 和

$$
\mathscr K=M-3\alpha-2\pi Z,\qquad
S_6=\delta T+6\alpha.
\tag{1}
$$

引用
[完整四 mean](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-four-mean-and-zero-node-presentation.md)、
[物理三阶接触及 $\delta$ 单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-triple-contact-polar.md)、
[边均值变量 $\mathscr L$ 单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-edge-mean-L-nonzero.md)。

本篇只用已付 $a,c,d,\delta,\mathscr L$；不需要先把 $T,\mathscr K$ 或 $h$ 当单位。新结论为

$$
\boxed{S_6\ \text{为原商中的单位}.}
\tag{2}
$$

这不是旧零叶或平移 $L=0$ 的重命名。$S_6$ 是两个真实外围三次式中实际线性参数 $w_C,w_D$ 的和。

## 2. 两条原 mean 的准确组合

原 mean 生成元为

$$
I=\pi T\mathscr L-\alpha J,\qquad
J=5\alpha+1+4\pi Z-3M,
$$

$$
B=4\pi\mathscr L+\delta(2\alpha+1-2M+2\pi Z).
$$

它们的普通来源为

$$
I=\frac a2(E_A-E_B),\qquad
B=\frac{\pi}{2\alpha}(E_C/d-E_D/c)-\frac{\delta I}{\alpha}.
\tag{3}
$$

用定义 (1) 普通整理，得到未取商恒等式

$$
I_*:=I+\frac{\alpha}{\delta}B
=\alpha\mathscr K+\pi\mathscr L
\left(T+\frac{4\alpha}{\delta}\right).
\tag{4}
$$

令

$$
T_*=-\frac{6\alpha}{\delta},\qquad
\mathscr K_*=\frac{2\pi\mathscr L}{\delta}.
$$

则

$$
T-T_*=\frac{S_6}{\delta},\qquad
\mathscr K-\mathscr K_*=
\frac{I_*}{\alpha}
-\frac{\pi\mathscr L}{\alpha\delta}S_6.
\tag{5}
$$

所有分母是已付原权/接触单位，不涉及 $S_6$ 自身。

## 3. 完整两个外围三次式在该条件面上的值

[原 $\mathscr L=0$ 排除稿](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-edge-mean-L-nonzero.md)
已从普通矩完整展开

$$
w_C=3\alpha+dT,\qquad w_D=3\alpha-cT,
$$

$$
\begin{aligned}
\mathcal C_C={}&
\frac32w_C[(\mathscr K+d\mathscr L)^2-\pi Z^2]
-\frac h{8\alpha}w_C^3-\frac{\pi\delta}{2}Z^3,\\
\mathcal C_D={}&
\frac32w_D[(\mathscr K-c\mathscr L)^2-\pi Z^2]
-\frac h{8\alpha}w_D^3+\frac{\pi\delta}{2}Z^3.
\end{aligned}
\tag{6}
$$

这两个式子是真原节点三次势对 $C,D$ 的独立普通三次矩偏导，零点在这两节点的边本来为零。没有以代理权条件代替它们。

设 $\mathcal S(\mathscr K,T)=\mathcal C_C+\mathcal C_D$。在 $(\mathscr K_*,T_*)$，

$$
w_C^*=-\frac{3\alpha}{\delta},\qquad
w_D^*=\frac{3\alpha}{\delta}.
$$

所以式 (6) 中的三次 $w$ 项、$Z^2$ 项与 $Z^3$ 项全部按原符号相消。其余部分为

$$
\begin{aligned}
\mathcal S(\mathscr K_*,T_*)
&=\frac32w_C^*\mathscr L
(2\mathscr K_*+\delta\mathscr L)\\
&=-\frac{9\alpha\mathscr L^2}{2\delta^2}.
\end{aligned}
\tag{7}
$$

最后用了
$2\mathscr K_*+\delta\mathscr L
=\mathscr L(4\pi+\delta^2)/\delta
=\mathscr L/\delta$。
右端是已付原单位。

## 4. 显示普通差商和最终单位证书

为不把条件面取值冒作原普通恒等式，保留两个实际差商：

$$
\begin{aligned}
Q_K={}&\frac32[
(w_C+w_D)(\mathscr K+\mathscr K_*)
+2\mathscr L(dw_C-cw_D)],\\
Q_T={}&\frac32[
d(\mathscr K_*+d\mathscr L)^2
-c(\mathscr K_*-c\mathscr L)^2-\pi\delta Z^2]\\
&-\frac h{8\alpha}\{
d[w_C^2+w_Cw_C^*+(w_C^*)^2]
-c[w_D^2+w_Dw_D^*+(w_D^*)^2]\}.
\end{aligned}
\tag{8}
$$

这里 $Q_K$ 是先将 $\mathscr K$ 换为 $\mathscr K_*$ 的普通差商，$Q_T$ 是随后将 $T$ 换为 $T_*$ 的普通差商。直接乘回得到

$$
\mathcal S(\mathscr K,T)-\mathcal S(\mathscr K_*,T_*)
=(\mathscr K-\mathscr K_*)Q_K+(T-T_*)Q_T.
\tag{9}
$$

代入 (5) 与 (7)，得到完整原普通来源

$$
\boxed{
-\frac{9\alpha\mathscr L^2}{2\delta^2}
=
\mathcal C_C+\mathcal C_D
-\frac{Q_K}{\alpha}I_*
+\left(\frac{\pi\mathscr LQ_K}{\alpha\delta}
-\frac{Q_T}{\delta}\right)S_6.
}
\tag{10}
$$

将右端乘 $-2\delta^2/(9\alpha\mathscr L^2)$，并用 (3)–(4)，就是真原活动 mean、两个真实三次偏导及 $S_6$ 的单位证书。没有把普通差商分母 $\mathscr K-\mathscr K_*$ 或 $T-T_*$ 当作逆元；(8) 已经显示它们是多项式。

因此包含全部幂零厚度的 $S_6=0$ 条件图为零，$S_6$ 在原商中为单位。

## 5. 一个同源的直接推论

同一未取商原 mean 组合还给

$$
h+2\pi Z+\frac{2I}{\alpha}+\frac{3B}{\delta}
=\frac{2\pi\mathscr L}{\alpha\delta}S_6.
\tag{11}
$$

所以 $h+2\pi Z$ 也为单位。这不是仅凭权多项式外观增加支持，而是由 (10) 与 (11) 的原来源支付。

本篇没有宣称整个 degree2 图排空；所有未用的活动偏导、原物理三阶接触、十一 $H$ 梯度、十六最高系数和 rank 条件继续保留。也不将新总头付款外推到其他支撑分拆或任意自由 Gram 模型。

本篇纯证明，无数学程序执行、无旧目标重放、无冻结尾续算。
