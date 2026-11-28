# R150：W/b0 一般 mu 极点的完整头分支、kappa=1/2 排除及二参数原图

日期：2026-11-29（Asia/Taipei）。  
会话：Astra-ISP-8542378f-20261127。

**已证明。** 在当前正确 W、完整 $b_0=0$ 原物理图的任意 1009 位置，假设 $v(\mu)<0$。则原 $\kappa=uQ\ell/A_*$ 的剩余不可能等于 $1/2$。全部其余极点都唯一进入下述 $(z,m)$ 两参数完整原头图：
$$
\kappa=\frac{4-z^2}{6},\quad \ell=\kappa(z+2),\quad
\delta=\frac{m^2}{2\kappa^3},\quad Q=1-\delta,\quad u=\ell+m.
\tag{1}
$$
其中 $z\pm2,z\pm1,m$ 以及下述原已付权单位均不为零，**z 和 P02 不反演**。完整原必要式是同一点的
$$
\kappa A_*-uQ\ell=0,\qquad W_{\rm wt}=0,\qquad [\mu^5]N_5=0.
\tag{2}
$$
最后一个头保留完整 P02 因子。这是全极点覆盖与一整支排除，尚未证明余图为空或一般 $\mu$ 已整。

## 1. 原整单位与取头的合法性

使用 [整个 Astar 正阶排除](R150-appendix-unit211-W-b0-entire-Astar-positive-exclusion-and-1009-integral-unit.md)、
[整个 Phi 正阶排除及 T0 单位](R150-appendix-unit211-W-b0-entire-Phi-positive-exclusion-and-1009-integral-unit.md)
及其已列前置结果，当前
$$
e,k,u,Q,\delta,Vbar,\ell,M,m,k+2,Q-2,\Phi,k+4,T_0,A_*,\kappa
\tag{3}
$$
均为1009整单位。仍用 $u=e+1,Q=ek,Vbar=uk+2,m=u-\ell,M=\delta\ell^2-m^2$。

原 b0 准确给 $T=\kappa\mu$。q2、R6 和完整 N5 都是在 $\mu$ 上的多项式，所有纯权分母都由 (3) 支付，次数分别至多2、6、5。完整 N5 的必要方向来自
[原纯值六、四、五次及其原理想身份](R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md)，不要求物理 f 整或 f=0，也不倒 D。

因此在 $v(\mu)<0$ 时，分别以 $\mu^{-2},\mu^{-6},\mu^{-5}$ 乘原零式后可以合法取剩余。以下省略纯权剩余的横线；所有式都在同一个剩余域中，不能另挑不同头的根。

令
$$
d=[\mu^2]D=\frac\ell2-\kappa^2,\qquad
K_3=[\mu^3]K=\frac{\ell^2}{2}-\frac{3\ell\kappa}{2}+2\kappa^3.
\tag{4}
$$
原 $C_*=4uQ\delta\ell^2-MA_*$ 给
$$
[\mu^2]q_2=A_*\bigl(8\delta\kappa d-M\bigr).
\tag{5}
$$
故 $M=8\delta\kappa d$。M、delta、kappa 均单位，所以
$$
d\ne0.
\tag{6}
$$
这个结论先于后面任何 d 的使用。

## 2. 完整 R6 头的两个分支

写
$$
C_3=2\kappa^3-\frac34\kappa^2-\frac32\ell\kappa
       +\frac14\ell^2+\frac12\ell .
$$
直接展开给两个多项式身份
$$
K_3^2+4d^3=\ell^2C_3,
$$
$$
d^2-2\kappa C_3
=\frac{1-2\kappa}{4}
  \bigl(\ell^2-4\ell\kappa+6\kappa^3\bigr).
\tag{7}
$$
记 $q_h=8\delta\kappa d-M$、$R_h=MK_3^2-4m^2d^3$。使用 $m^2=\delta\ell^2-M$，(7) 得完整原组合
$$
\boxed{
R_h+\ell^2C_3q_h
=-\delta\ell^2d(1-2\kappa)
  \bigl(\ell^2-4\ell\kappa+6\kappa^3\bigr).
}
\tag{8}
$$
所有前置因子非零。因原 q/R 头均零，恰只剩
$$
\kappa=\frac12
\quad\hbox{或}\quad
\ell^2-4\ell\kappa+6\kappa^3=0.
\tag{9}
$$
没有倒这个分支多项式或把其任何重数当成已付单位。

## 3. 整个 kappa=1/2 分支由原权恒等式排除

设 $\kappa=1/2$。由 (5)
$$
M=\delta(2\ell-1),\qquad m^2=\delta(\ell-1)^2.
\tag{10}
$$
m、delta 为单位，故 $\ell-1\ne0$。定义同一剩余域中的
$$
\rho=\frac{m}{1-\ell},\quad
\xi=\ell-1,\quad s_\rho=1-\rho,\quad t_\rho=1+\rho.
$$
则
$$
\rho^2=\delta,\quad Q=s_\rho t_\rho,\quad
u=\ell+\rho(1-\ell)=1+s_\rho\xi,\quad e=s_\rho\xi.
\tag{11}
$$
rho、xi、s_rho、t_rho 均非零：依次来自 delta、m、e、Q 的单位性。这不是选择一个额外谱根；rho 已由同一点 m、ell 定义。

原 W 权恒等式为
$$
W_{\rm wt}
=\ell Q(uQ+2e)-u\big((Q+2e)^2-2Qe^2\big)=0.
\tag{12}
$$
它准确等于
$e^2\{\ell kVbar-u((k+2)^2-2ek)\}$，即原 ell 定义的普通分子。

把 (11) 代入 (12) 与 $\kappa A_*=uQ\ell$，直接展开得
$$
W_{\rm wt}=-s_\rho^3\xi\,B_W,
\qquad
A_*-2uQ\ell=s_\rho B_A,
\tag{13}
$$
其中
$$
B_W=t_\rho+(Q+2)\xi+(4-2Q)\xi^2,
$$
$$
B_A=t_\rho+(1-3\rho-2\rho^2)\xi
                      -2s_\rho\rho\,\xi^2.
$$
因此两式均为零。准确相减为
$$
B_A-B_W=-t_\rho\xi(\rho+2+2\xi).
$$
付清前置单位后得
$$
\xi=-\frac{\rho+2}{2},\qquad \ell=-\frac\rho2.
\tag{14}
$$
再代回 B_W，完整低次恒等式为
$$
2B_W=\rho(\rho+1)^2(\rho+3).
\tag{15}
$$
rho 和 rho+1 均非零，故 rho=-3。由 (11)、(14) 得
$$
\ell=\frac32,\quad u=3,\quad Q=-8,\quad
k=\frac Q{u-1}=-4.
$$
但全原 $\Phi=-2e^2(k+4)/Vbar$ 在此为零，与 (3) 的 Phi 单位矛盾。因此 **整个** $\kappa=1/2$ 极点分支关闭，含它与另一分支的交集，不需要新的执行或分离根 norm。

## 4. 余分支的无遗漏有理参数化

现在 (9) 的第二式必成立，且 kappa 非零。令
$$
z=\frac{\ell}{\kappa}-2.
$$
将第二式除以 kappa 平方，得到
$$
z^2=4-6\kappa.
$$
于是 (1) 中前两式准确成立，并且
$$
d=\frac{\kappa(z+1)(z+2)}6,\qquad
K_3=\kappa d.
\tag{16}
$$
由 $m^2=\delta\ell^2-M$、$M=8\delta\kappa d$ 和分支方程，
$$
m^2=2\delta\kappa^3,
$$
从而 (1) 的 delta 公式成立。此后 Q、u、e、k、Vbar、M、J、Astar、T0、Phi、P02 全按原同一点权定义恢复。

kappa 单位使 $z\pm2$ 非零，(6) 使 $z+1$ 非零；又
$$
2\kappa-1=(1-z^2)/3
$$
及 §3 使 $z-1$ 非零。这些只在当前余极点图中支付；不外推到未取极点的整个 W。z=0 仍允许。

因此没有剩余极点在参数化之外；也没有预先取平方根、删 P02 零层或把若干不同权点拼接成一个解。

## 5. 完整 N5 五次头的准确来源及保留的 P02 因子

本节使用所有完整原定义的最高系数，不只某个独立 norm。写
$$
bc=M/(4\delta),\quad
P_{c,1}=P_{02}(Q\kappa-T_0/2),
$$
$$
t_1=-\frac{P_{c,1}}{bcQ\Phi},\qquad
V_1=-\frac{P_{02}}{2Q}-\frac{P_{c,1}}{Q\Phi},
\qquad y_1=-\frac{uV_1}{M}.
$$
由完整 N5 原系数直接有
$$
\begin{aligned}
Z_3&=2(\kappa-\ell)\kappa V_1+2bc\,t_1\kappa^2,\\
z_{21}&=-P_{02}/Q-4my_1,\\
z_{12}&=2(\ell-2\kappa)y_1+m\kappa t_1/\delta,\\
H&=[\mu^5]N_5=2md(Z_3+dz_{21})+MK_3z_{12}.
\end{aligned}
\tag{17}
$$
所有分母均为已付权。N5 低次项在乘 $\mu^{-5}$ 后正阶，所以任何假设原极点必须 H=0；不要求其未证明的 f 整性。

令
$$
S=Q(2\kappa+1)+4e.
$$
由 $\Phi-T_0=Q+4e$ 得
$$
V_1=-\frac{P_{02}S}{2Q\Phi}.
\tag{18}
$$
将 $M=8\delta\kappa d$、$m^2=2\delta\kappa^3$、$K_3=\kappa d$ 代入 (17)，逐项先得
$$
H=2d\left\{
\kappa(3\kappa-\ell)(u+2m)V_1+
\frac{m(3\kappa^2-\ell/2)P_{02}}Q
\right\}.
$$
再用 (16)、(18)，得到完整同尺度身份
$$
\boxed{
H=\frac{dP_{02}\kappa(1-z)}{Q\Phi}
 \left\{m\Phi(z+2)-\kappa(u+2m)
                   [Q(2\kappa+1)+4e]\right\}.
}
\tag{19}
$$
这里只因已付的 m、delta、M、Q、Phi 等单位化简；**从未反演 P02**。特别 H=0 的整 P02=0 分支必须继续保留，不能只留下花括号。

## 6. 同一点新原参数图及后续目标

在 $\mathbb Z_{(1009)}[z,m]$ 的已付权支持上，用 (1) 定义全部权。全部假设原极点映到
$$
A_{\rm wt}=\kappa A_*-uQ\ell=0,\quad
W_{\rm wt}=0,\quad H=0.
\tag{20}
$$
这些是一个同点必要图，不宣称它恢复全部原物理解。其必要性逐项由 §1–5 给出。

作为定义的精确交叉恒等式，在这个参数环中（尚不施 Awt=0）有
$$
M=8\delta\kappa d,\quad K_3=\kappa d,\quad
[\mu^6]R_6=0,\quad [\mu^2]q_2=-8\delta d A_{\rm wt}.
\tag{21}
$$
因此 (20) 没有静默漏掉原 q/R 最高条件。

清原实际分母后，只剥纯 z 的已付单位因子，Awt、Wwt、H 分子对 m 的容量分别至多3、5、6，Awt 的三次头由 $z-2$ 及已付纯 z 因子组成。新的计算目标是固定 Awt/Wwt 的3+5原投影，并在每个完整剩余域上对三个原 m 多项式作联合 gcd 和已付支持检查。完整 H 和 P02 因子始终保留；不另选 m 根，不把两个分离 norm 零当同根，不由模因子推出 QQ 因子或 scheme 长度。

本文只完成显示身份、全覆盖与 §3 的一整支排除。新输入仍在准备，未预记投影非零、剩余域次数、单位返回或整个 mu 极点图为空。普通 Hilbert ISP 与其他原分支继续按既有范围推进。
