# R150：零点 degree2 图的外围三次中心 $\mathscr K$ 不为零

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。


## 1. 原范围及新的标量

本篇只在已刊/同序原 degree2 剩余图上继续。零点 $w$ 恰邻 $A,B$，四活动权为 $(a,-a,c,d)$、$c+d=1$，两非零极化值相等。所有原位置、五列独立、rank 和完整梯度条件不变。

引用：

- [邻点边非零](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-zero-sum-neighbor-edge-nonzero.md)；
- [物理三阶接触及 $c\ne d$](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-triple-contact-polar.md)；
- [非邻点边非零](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-nonneighbor-edge-nonzero.md)；
- [完整四均值原呈示](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-four-mean-and-zero-node-presentation.md)；
- [边均值变量 $\mathscr L$ 的整零面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-edge-mean-L-nonzero.md)。

以已付 $G_{AB}$ 归一化活动边，保同一符号

$$
\alpha=a^2,\quad \pi=cd,\quad \delta=d-c,\quad
n=\delta^2=1-4\pi,\quad h=4\alpha-1,\quad Z=G_{CD}/G_{AB},
$$

$$
X=\frac{G_{AC}+G_{BC}-G_{AD}-G_{BD}}{2G_{AB}},
$$

$$
T=\frac{a(G_{AC}-G_{BC}-G_{AD}+G_{BD})}{G_{AB}},
\quad
M=\frac{c(G_{AC}+G_{BC})+d(G_{AD}+G_{BD})}{2G_{AB}},
$$

$$
\mathscr L=X-T-\delta Z,\qquad
\boxed{\mathscr K=M-3\alpha-2\pi Z.}
\tag{1}
$$

$\mathscr K$ 是外围三次式中的标量中心，不是原六维双线性矩阵 $K$。

原单位为 $a,c,d,Z,\delta,\mathscr L$。本篇证明 $\mathscr K=0$ 的完整条件理想为单位理想，故 $\mathscr K$ 在剩余原商中亦为单位。没有预先删除 $T=0$ 或 $h=0$，也不选择 $\delta=2a$ 或 $\delta=-2a$ 的一个分量。

## 2. 只用原四 mean 的条件恢复

原四 mean 与以下四式精确等价：

$$
I=\pi T\mathscr L-\alpha J,\qquad
J=5\alpha+1+4\pi Z-3M,
$$

$$
B=4\pi\mathscr L+\delta(2\alpha+1-2M+2\pi Z),
$$

$$
C=\alpha(8\alpha+1-4M)-\pi\delta Z(\delta Z+2T),
$$

$$
Q=-M^2+2\alpha M+\frac{3\alpha}{4}
+\pi\left[\mathscr L^2-(T+\delta Z)^2+\frac{T^2}{4\alpha}\right].
\tag{2}
$$

准确原乘子为

$$
I=\frac a2(E_A-E_B),\quad Q=\frac{E_A+E_B}{2},
$$

$$
C=\frac{\pi}{2}(E_C/d+E_D/c)-I,\quad
B=\frac{\pi}{2\alpha}(E_C/d-E_D/c)-\frac{\delta I}{\alpha}.
\tag{3}
$$

现在在 $\mathscr K=0$ 图，$M=3\alpha+2\pi Z$。由 $B=0$，

$$
4\pi\mathscr L=\delta(h+2\pi Z),\qquad
J=-h-2\pi Z=-\frac{4\pi\mathscr L}{\delta}.
$$

于是 $I=0$ 给

$$
I=\pi\mathscr L\left(T+\frac{4\alpha}{\delta}\right),\qquad
T=-\frac{4\alpha}{\delta}.
\tag{4}
$$

这是到此处才用已证 $\mathscr L$ 单位；$T$ 的原整零面没有提前丢失。

代入 $C$ 得

$$
C=-\alpha h-\pi nZ^2.
\tag{5}
$$

由于 $\alpha,\pi,n,Z$ 都是原单位，$C=0$ 后 $h$ 为单位。一个显示逆像是

$$
h\left(-\frac{\alpha}{\pi nZ^2}\right)
=1+\frac{C}{\pi nZ^2}.
\tag{6}
$$

故本篇不需把未付 $h$ 当裸权单位。

记 $z=\pi Z$。在上述 $B,I,\mathscr K$ 关系商中，原 $Q$ 满足完整组合

$$
16\pi Q-
\frac{4\pi(3n+16\pi)}{n}\,C
=n h(h+4z).
\tag{7}
$$

这是将 (2) 普通展开，使用 $M=3\alpha+2z$、
$\mathscr L=\delta(h+2z)/(4\pi)$、
$T=-4\alpha/\delta$ 后直接得到。具体地，未先取 $C$ 商时，完整展开为
$
16\pi Q=
nh(h+4z)-4\pi\alpha h\left(3+\frac{16\pi}{n}\right)
-4(16\pi+3n)z^2.
$
将 $C=-\alpha h-nz^2/\pi$ 代回即得 (7) 的普通乘子；这里没有把只在 $C=0$
后的相等误作原多项式身份。
式 (6) 支付 $h$，所以

$$
h+4\pi Z=0.
\tag{8}
$$

再把 (8) 代入 (5)：

$$
C=-\frac h{16\pi}(nh+16\alpha\pi)
=-\frac h{16\pi}(h+4\pi).
$$

这里用的仅是 $n=1-4\pi$、$h=4\alpha-1$。因此完整恢复为

$$
\pi=-\frac h4,\quad Z=1,\quad n=4\alpha,\quad
T=-\delta,\quad
\mathscr L=-\frac{\delta}{2},\quad
M=\alpha+\frac12.
\tag{9}
$$

式 (9) 全部在原条件商中成立。没有使用 $a,\delta$ 的某一相对符号，没有反演 $4\alpha-\delta^2$，也没有取 radical。

## 3. 两个真三次偏导的直接单位组合

前篇已从完整普通矩逐项给出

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
\tag{10}
$$

这两个 $\mathcal C_i$ 是原节点势对活动点 $C,D$ 的独立普通三次矩偏导，分别来自
$\Lambda[(pX_A+rX_B+ZX_D)^3]$ 和
$\Lambda[(qX_A+tX_B+ZX_C)^3]$。
零点不邻 $C,D$，因此没有遗漏 $g^3$ 项。

将 (9) 代入 (10)，保留同一个 $\delta$，直接得到

$$
\boxed{
\mathcal C_C=
\frac{\delta^3(\delta+1)(\delta^2+2\delta-6)}{64},
\qquad
\mathcal C_D=
\frac{\delta^3(\delta-1)(\delta^2-2\delta-6)}{64}.
}
\tag{11}
$$

例如 $w_C=\delta(\delta-2)/4$、$w_D=\delta(\delta+2)/4$；展开 (10) 的三个项便给式 (11)。全式只含 $\alpha=\delta^2/4$，所以不曾选择 $\delta=\pm2a$ 的一个根。

原权 $c=(1-\delta)/2$、$d=(1+\delta)/2$ 均为单位，故 $\delta,\delta-1,\delta+1$ 都已付。于是两个真实原式的普通组合为

$$
\frac{64\mathcal C_C}{\delta^3(\delta+1)}
-\frac{64\mathcal C_D}{\delta^3(\delta-1)}
=4\delta.
\tag{12}
$$

右端是旧单位。再除 $4\delta$ 就得到 $1$。将 (3)–(10) 中的代入差商逐一添回，便是原局部化环中

$$
(1)=(E_A,E_B,E_C,E_D,\mathcal C_C,\mathcal C_D,\mathscr K).
\tag{13}
$$

这里沿用原 $N(w)$ 行差及同一已付参数图定义。所有分母或是已知活动/边/接触单位，或是式 (6) 明确由原 $C$ 支付的条件逆；没有未知首项、因子选择或单点验证。

## 4. 结论和剩余范围

因此 $\mathscr K$ 在剩余 degree2 原商中为单位。结合此前结果，现在两个真实外围三次式 (10) 的边均值变量 $\mathscr L$ 和标量中心 $\mathscr K$ 均不为零。

这并不排除所有 degree2 点。四个活动节点的完整十二偏导、全部物理极式与三阶接触、十一 $H$ 梯度、最高恒等式及原 rank 条件仍须同时满足；本篇没有把它们删成两个外围三次式。其余未知变量、交叉边和头零情形仍按原图保留。

本篇是纯普通代数证明，无数学程序执行、无旧计算重放、无冻结尾续算。
