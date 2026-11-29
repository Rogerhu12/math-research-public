# R150：W/b0 的整个 A1 零图排除 r0 零面

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**状态：完整纸面证明。** 在当前正确 W/b0 的特征1009剩余图附加原 $A_1=0$ 后，纯权量
$$
r_0=e+(1-\ell)Q,\qquad e=u-1
$$
为单位。本篇排除的是这个完整附加图中的整个 $r_0=0$ 分支，包括全部其它未知头零面；不由一个泛型除法删去该分支。结论不支付整个 W 上的 $r_0$ 单位，也不支付 $f,\mu,G_{36}$ 的单位。

## 1. 已付单位和原均值中心

使用[原 A1 中心六原图](R150-appendix-unit211-W-b0-A1-zero-centered-original-means-and-six-polynomial-affine-chart.md)以及[整个 A1 图的 xi 单位](R150-appendix-unit211-W-b0-A1-zero-centered-y-half-unit.md)。固定
$$
Q=ek,\quad \delta=1-Q,\quad \overline V=uk+2,\qquad
\ell=\frac{u((k+2)^2-2ek)}{k\overline V},
$$
$$
a=1-\ell,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,\quad
bc=M/(4\delta),\quad\theta=u-\ell Q,
$$
$$
\eta=f-u,\quad v=t-2,\quad \xi=y-\tfrac12 .
$$
当前旧单位包含 $u,e,k,\overline V,Q,\delta,m,M,bc,P_{02},A_*,\Phi,2u-1,t$；$\xi$ 由所引完整原证明在整个 A1 图上成为单位。所有整数除数在1009处可逆。

四个完整原关系是
$$
0=A_1/2=a_c+a\eta+(bc-\ell/4)v-m\xi,\qquad
a_c=u(1/2-\ell)+2bc,                                      \tag{1}
$$
$$
0=E_0=-\tfrac12(4\theta\xi+uv-4u\eta),                    \tag{2}
$$
$$
0=E_{B,e}=r_0-\frac Q2+\frac{2\ell-1}{8}v^2-mv\xi
-2\delta\xi^2+2e\eta+2\eta^2-\ell v\eta,                   \tag{3}
$$
$$
0=\delta E_{B,o}=r_0-a\delta v\xi-\frac m4v^2
+\eta\{m(v+2)-2a\delta\}.                                 \tag{4}
$$

只用 (2) 解 $\eta=v/4+\theta\xi/u$，式 (4) 等价于
$$
0=r_0(1+2\eta)-\frac{\mathcal H}{u}v\xi,\qquad
\mathcal H=a\delta u-m\theta.                             \tag{5}
$$
这是原方程的乘加恒等式；没有先行假设 $\mathcal H$ 为单位。

## 2. r0 零面上的全部权被准确恢复

现在在原局部化商环加上 $r_0=0$。由于 $Q$ 为旧单位，
$$
\ell=1+\frac eQ=\frac{k+1}{k}.
$$
与真正 W 权公式比较并清掉旧单位分母，得到
$$
0=u\{(k+2)^2-2ek\}-(k+1)(uk+2)
=(2u-1)\{(2-u)k+2\}.                                    \tag{6}
$$
旧单位 $2u-1$ 给 $(u-2)k=2$。记 $z=u-2$。这里 $z$ 在本分支上由 (6) 成为单位，明确逆为 $k/2$；不是删去 $z=0$。

于是整个分支满足
$$
k=\frac2z,\quad Q=\frac{2e}{z},\quad
\ell=m=\frac u2,\quad a=-\frac z2,\quad
\delta=\theta=-\frac uz,\quad
bc=\frac{ue}{8}.                                        \tag{7}
$$
特别
$$
\mathcal H=a\delta u-m\theta
=\frac{u^2e}{2z}
$$
是本分支上的旧单位乘积。由 (5)、已付 $\xi$ 单位和 $u$ 单位，
$$
v=0,\qquad t=2.                                         \tag{8}
$$
此处使用的是已经证明的整个 A1 图的 $\xi$ 单位，没有重开 $\xi=0$ 子图。

式 (2) 给 $\eta=-\xi/z$，而 (1) 的常数 $a_c=-ue/4$，所以
$$
\frac u2\xi=-\frac{ue}{4}-\frac z2\eta
=-\frac{ue}{4}+\frac\xi2.
$$
用旧单位 $e$ 后得到唯一原坐标
$$
\boxed{\xi=-\frac u2,\qquad \eta=\frac{u}{2z},\qquad
f=\frac{u(2u-3)}{2z}.}                                  \tag{9}
$$
全部式子保留 $\theta$ 或其它未知头的原可能零点；在本分支上它们若被恢复成单位，是由显示的旧单位身份给出。

## 3. 真均值给一个二次原权必要式

把 (7)–(9) 代入 (3)，得到
$$
\begin{aligned}
E_{B,e}
&=-\frac ez+\frac{u^3}{2z}+\frac{eu}{z}
  +\frac{u^2}{2z^2}\\
&=\frac{e^2}{2z^2}(u^2+2u-4).
\end{aligned}
$$
这里最后合并只用了 $uz+1=(u-1)^2=e^2$。因此
$$
P(u):=u^2+2u-4=0.                                       \tag{10}
$$
显示因子 $e^2/(2z^2)$ 已是单位；没有除未知二次式。

## 4. 原 N0、Pjet、b0 给不同的四次必要式

仍使用原定义
$$
T_0=2u-\ell Q-2u^2,\quad J=2u(1-u)+\ell Q,\quad
A_*=4uQ-J,
$$
$$
\Phi=T_0+4u-4+Q,\qquad
P_{02}=(2-3u)(2u-\ell Q)-Qu+2u^3.
$$
在 (7) 上逐项化简，令 $R(u)=2u^2-5u+4$，则
$$
T_0=-\frac{ue(2u-3)}z,\quad
J=-\frac{ue(2u-5)}z,\quad
J-Q=-e(2u-1),
$$
$$
A_*=\frac{ue(2u+3)}z,\quad
\Phi=-e(2u-3),\quad
P_{02}=\frac{ueR(u)}z,\quad
\kappa=\frac{uQ\ell}{A_*}=\frac{u}{2u+3}.                 \tag{11}
$$
所以 $R(u)$、$2u+3$ 都由既有 $P_{02},A_*$ 成为本分支上的单位。没有额外付费。

完整原 A1 图的 N0 身份是
$$
\lambda=\frac{(J-Q)f+(1-u)T_0}{P_{02}}.
$$
结合 (9)、(11)，
$$
\lambda=-\frac{2u-3}{2R(u)}.                              \tag{12}
$$
原第一 jet 在 $A_1=0$ 上给
$$
TP_{02}=-\ell P_{02}-bct\Phi.
$$
因 (8) 的 $t=2$，得
$$
T=-\frac u2+\frac{e(2u-3)z}{4R(u)}.                      \tag{13}
$$
最后原 $b_0=2mA_*[T-\kappa(2\lambda-3)]=0$，而 $2mA_*$ 是旧单位。由 (11)–(13)，
$$
T-\kappa(2\lambda-3)
=-\frac{B(u)}{4R(u)(2u+3)},                              \tag{14}
$$
其中
$$
B(u)=4u^4-20u^3+39u^2-39u+18.
$$
故完整原条件迫使
$$
B(u)=0.                                                 \tag{15}
$$
(14) 的分子可直接写成
$$
2uR(u)(2u+3)-e(2u-3)z(2u+3)
-4u(6u^2-13u+9),
$$
逐项展开正是 $B(u)$。这同时记录了符号和原分母的全部来源。

## 5. 显示整数 Bézout 终端排除整面

两条普通整数多项式身份为
$$
B=(4u^2-28u+111)P-(373u-462),                            \tag{16}
$$
$$
373^2P-(373u+1208)(373u-462)=1580.                       \tag{17}
$$
第二式的常数可直接核为
$1208\cdot462-4\cdot373^2=1580$；一次和二次系数分别完全相消。

由 (10)、(15)、(16)，$373u-462=0$；再用 (17)，得到
$$
1580=0.
$$
但 $1580\equiv571\pmod{1009}$，是非零常数。这是原局部化商环中的单位矛盾，含全部非约化可能性。无需除 $373$、选择一个 $u$ 根或排除某些复嵌入。

因此
$$
(I_{\mathrm{original},A_1=0},\,r_0)=(1),
$$
即 $r_0$ 在当前整个 A1 零图上为单位。其来源只有完整真均值、W 权关系、N0、Pjet、b0 及先行全图 $\xi$ 单位。

本文没有执行计算源。它不续跑已冻结的 f0 四十七阶投影，也不重跑旧 fu 或 mu 目标。当前 A1 图的其它未知系数零面、整个 W 的 f/μ/G36 问题和普通 ISP 继续保留。
