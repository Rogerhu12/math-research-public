# W / b0 / Bv0：从原二、三矩得到 mu 参数的首一 xi 三次

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。

本文是纯代数推论，没有新的数学程序执行。它使用[整 Bv0 的原值身份与 J 单位](R150-appendix-unit211-W-b0-Bv-zero-J-unit-and-f-zero-full-NV-monic-mu-two.md)及[整 Bv0 的显式 mu、谱移位单位](R150-appendix-unit211-W-b0-Bv-zero-explicit-mu-and-singleton-shift-units.md)。不重生已经返回的三条 C14/C17/C20，也不计算它们的投影或因式。

## 1. 结论与范围

在当前 1009 整 W / b0 原图，附加 $B_v=0$。原 $q_2,E_2,H$ 已付的单位允许把
$u,\kappa,\ell$ 明确写成 $(\mu,\xi)$ 的有理函数。剩余的原 W 权恒等式变为
$$
q_\xi=\xi^3+a_2(\mu)\xi^2+a_1(\mu)\xi+a_0(\mu)=0,             \tag{1}
$$
其中所有 $a_i$ 的分母只含
$$
\mu,\qquad \mathfrak b=2\mu^2+7\mu+7 .
$$
两者都是当前 Bv0 原值商中的已证单位。式 (1) 没有反演新的 $\xi$ 头，不选择根，不丢重数。

具体地，令
$$
\mathfrak y=2\mu+3,\quad
\mathfrak n=\mu^3-9\mu-14,\quad
C_\kappa=\mathfrak n-\xi\mathfrak b,\quad c_J=2-\xi .
$$
准确恢复为
$$
\kappa=\frac{C_\kappa}{2\mu^3},\qquad
u=\frac{C_\kappa\mathfrak y}{\mu^2c_J\mathfrak b},\qquad
\ell=\kappa(\xi+2).                                         \tag{2}
$$
首一式的一个不展开分子是
$$
\begin{aligned}
W_3={}&2\mathfrak y(\mathfrak n-\xi\mathfrak b)
       [(\xi+2)\mathfrak b-\mu\mathfrak y]\\
 &-\mu^2(\xi+1)(4-\xi^2)\mathfrak b^2
 -2\mu^3\mathfrak b\mathfrak y(\xi^2-\xi-1),\\
q_\xi={}&\frac{W_3}{\mu^2\mathfrak b^2}.
\end{aligned}                                               \tag{3}
$$
只有第二行的第一项含 $\xi^3$，其系数恰为
$\mu^2\mathfrak b^2$。因此 (3) 严格首一。分子的 $\mu$ 次数不超过 6、$\xi$ 次数为 3、总次数不超过 9；这只是显示式的纸面界，没有生成系数表或新 profile。

在固定允许的 $\mu$ 几何纤维中，权与谱坐标子系统属于这个三维环境的局部化及商，故该子系统的纤维代数长度至多 3。一般 Bv0 中尚未消去的 $f$ 等几何变量不计入这一界；附加 f0 后，第 6 节恢复的纯 $\rho$ 不变坐标才由该子系统决定。$\rho$ 与尺度恢复也未计入。全局对依赖 $\xi$ 的单位局部化后，本文**不声称**仍是参数环上的有限自由秩三，也不据此断言全权有限或原图为空。

## 2. 只使用已经支付的单位

沿用
$$
e=u-1,\quad s=2u-1,\quad
B_w=s-\xi,\quad C_w=u\xi-s,\quad
N_w=(2-\xi)B_w+C_w,
$$
$$
k=\frac{2B_w}{C_w},\quad Q=ek,\quad V_b=uk+2,\quad
\ell=\frac{uN_w}{B_w},\quad m=u-\ell,\quad
\delta=1-Q,\quad M=\delta\ell^2-m^2.
                                                               \tag{4}
$$
原逆式给
$$
\xi=\frac{(2u-1)(k+2)}{V_b},\qquad
B_w=\frac{Q(2u-1)}{V_b},\qquad
C_w=\frac{2e(2u-1)}{V_b},
$$
以及
$$
\kappa=\frac{\ell}{\xi+2}=\frac{uQ\ell}{A_*},\qquad
c_J=\frac J{uQ}.
$$
$c_J$ 仅在当前整 Bv0 原图由前置原值证明支付。

令
$$
a_\kappa=2\kappa-1,\quad
A=\frac{\mu^2+4\mu+5}{2},\quad
T=\kappa\mu,\quad \sigma=\frac{\kappa\xi}{2m}\mu .
$$
当前两个原组合为
$$
F_3=a_\kappa\mu^3+2\xi\mu^2+(7\xi+9)\mu+7(\xi+2),             \tag{5}
$$
$$
R_H=c_J\mathfrak b-\frac{2\kappa}{u}\mu\mathfrak y .          \tag{6}
$$
其完整原来源为
$$
Q_B=-\frac{q_2}{uQM}-\frac{8m^2}{M}E_2,\quad
F_3=\frac{2H}{\ell\kappa},\quad
(\xi+2)R_H=c_JF_3-\mu Q_B.                                  \tag{7}
$$
[显式单位定理](R150-appendix-unit211-W-b0-Bv-zero-explicit-mu-and-singleton-shift-units.md)在同一个原理想中返回了
$$
\mu,\quad \mathfrak y,\quad \mathfrak b,\quad R_v
\quad\hbox{均为单位}.
$$
因此在完整原 $q_2,E_2,H$ 商中作这些局部化不会删除任何 primary 分量或幂零信息。本文没有把 $\mu+2$、$2\mu+7$、$2\kappa-1$ 或任何新多项式付成单位。

## 3. 从 F3、RH 双向消去 kappa 与 u

式 (5) 可以直接重写为
$$
F_3=2\mu^3\kappa-C_\kappa .
$$
由 $2\mu^3$ 已付，第一条恢复是 (2) 中的 $\kappa$ 式。然后由 (6)
$$
uR_H=c_J\mathfrak b\,u-2\kappa\mu\mathfrak y
$$
得到
$$
u=\frac{2\kappa\mu\mathfrak y}{c_J\mathfrak b}.
$$
代入第一条即得 (2) 的 $u$ 式。这里按顺序作两个系数为单位的仿射消元，不需对两个不明分母求解或选根。

反方向将 (2) 代回，$F_3=R_H=0$ 恒等成立。
式 (7) 又因 $\mu,\xi+2$ 为单位而给
$$
(E_2,Q_B,F_3)=(E_2,F_3,R_H).                                \tag{8}
$$
加上 $q_2$ 和 $H$ 的旧单位对角运输，这就是原 $q_2,E_2,H$ 子系统的双向理想接口。特别地，本文没有从几个必要标量相容反推原值充分性。

$C_\kappa$ 也没有成为一个未经证明的新逆：在旧图它等于
$2\mu^3\kappa$，其单位性已有来源。新的表达式中 $C_\kappa=0$ 不属于该旧单位图，而非被此消元临时遗漏。

## 4. 原 W 权恒等式为何给首一 xi 三次

令
$$
L=\ell/u.
$$
式 (4) 的权恒等式严格等价于
$$
\begin{aligned}
E_W
&=(L-2+\xi)(2u-1-\xi)-(u\xi-2u+1)\\
&=u(2L+\xi-2)-(\xi+1)L-\xi^2+\xi+1=0.                       \tag{9}
\end{aligned}
$$
由于 $u,B_w$ 已付，它与原
$\ell B_w-uN_w=0$ 只差单位 $u$。

在 (2) 的图中
$$
L=\frac{(4-\xi^2)\mathfrak b}{2\mu\mathfrak y},\qquad
2L+\xi-2=
\frac{c_J[(\xi+2)\mathfrak b-\mu\mathfrak y]}
     {\mu\mathfrak y}.
$$
将此代入 (9)，不作任何新除法，得到完整显示身份
$$
2\mu^3\mathfrak b\mathfrak y\,E_W=W_3.                       \tag{10}
$$
于是
$$
q_\xi=\frac{2\mu\mathfrak y}{\mathfrak b}\,E_W
$$
在该恢复图内成立；系数仍为旧单位。所有清分母都来自前节已付的
$\mu,\mathfrak b,\mathfrak y,c_J$。

式 (3) 的 $\xi^3$ 系数为 $\mu^2\mathfrak b^2$，故无需任何权分支选择就得到 (1)。$q_\xi$ 的全部根和原重数都保留。

反方向由 (1)、(2) 及 (10) 恢复 (9)，再用
$k=2B_w/C_w,\ Q=(u-1)k$ 恢复原 W 权式。尤其
$$
\frac{A_*}{uQ}
=4-\frac{\ell}{u}+\frac{2(u-1)}Q
=4-L+\frac{C_w}{B_w}
=\xi+2,
$$
故原 $\kappa=uQ\ell/A_*$ 也随之恢复。它不是额外要求，也没有偷偷套用另一 $\mu$ 极点图中的 $\kappa=(4-\xi^2)/6$。

## 5. 完整剩余 E2 的保留

本次只消去了 $F_3,R_H$ 及原权身份，没有消去真实 $E_2$。在 Bv0 上
$$
E_2=\left[\frac{\kappa^2}{\ell}
 \left(1+\frac{M\xi^2}{4m^2}\right)-\frac12\right]\mu^2
 -2\mu-\frac52 .
$$
其一个完整分母清除式为
$$
E_*=\kappa^2\mu^2(4m^2+M\xi^2)
       -4m^2\ell A=4m^2\ell E_2.                            \tag{11}
$$
乘子 $4m^2\ell$ 是旧单位。代入 (2)、(4) 后，(11) 仍是同一 $(\mu,\xi)$ 上的原必要方程；任何后继源必须保留它。

更精确地，令
$$
R_0=\mathbf F_{1009}[\mu,(\mu\mathfrak b\mathfrak y)^{-1}],
\qquad
C_0=R_0[\xi]/(q_\xi).
$$
$C_0$ 确为 $R_0$ 自由三元环境，基为 $1,\xi,\xi^2$。将旧权单位通过 (2)、(4) 拉回，清除已经明列的分母后，记其所需乘积为 $S_{\rm old}(\mu,\xi)$。
旧 $q_2,E_2,H$ 的权及谱坐标商精确对应于
$$
C_0[S_{\rm old}^{-1}]/(E_*)                                \tag{12}
$$
一般 Bv0 尚须另加未消去的几何变量与真正均值条件；f0 时则按第 6 节同点恢复，再加其余原方程或已付几何开条件。$S_{\rm old}$ 只编码已有单位；没有加入新的值约束或裸权头。

(12) 中的局部化可能不在 $R_0$ 上保持有限模，故本文不把它称为全局自由三元模型。固定 $\mu$ 后，$C_0$ 是长度三的 Artin 环；其局部化及商长度不增。这正是第 1 节所述固定纤维界。

## 6. f0 的完整 NV 可在同一图中保留为更短原式

本节附加 $f=0$。沿用已刊同点恢复
$$
\begin{gathered}
\lambda=(\mu+3)/2,\quad
S=\frac{(1-u)T_0-P_{02}\lambda}{Q},\quad
w=\lambda-1-\kappa\mu,\\
R_v=\frac{T^2+2mT\sigma-M\sigma^2}{\ell^2},\quad
G_v=\frac{-uT-(u^2-\ell^2Q)\sigma}{\ell},\quad
N_V=2(-R_vS+wG_v).
\end{gathered}
$$
前置原单位定理给完整未取商身份
$$
u c_J R_v+\mathfrak y
 =\frac{u}{2\ell}Q_B-\frac{u c_J}{\ell}E_2.
$$
故新的短式
$$
\widehat N=\mathfrak y S+u c_JwG_v                         \tag{13}
$$
满足完整普通原组合
$$
\widehat N=
 \frac{u c_J}{2}N_V+
 \frac{uS}{2\ell}Q_B-\frac{u c_JS}{\ell}E_2.                 \tag{14}
$$
这里 $u c_J/2$ 是当前图旧单位。因此在已有 $q_2,E_2,H$ 上，加
$\widehat N$ 与加完整原 $N_V$ 精确等价。这没有把 norm 零条件代替同一
$\sigma$ 的原 NV，也没有除 $w,S,G_v$。

若使用 (6)，模既有原值还可写成
$$
\frac{\widehat N}{\mathfrak y}
 =S-\frac{\kappa\mu^2}{m(\xi+2)\mathfrak b}\,
       w[2mu+(u^2-\ell^2Q)\xi].
$$
这只是 (14) 的同点压缩形式；任何实际原标签运输仍应使用 (14) 或其完整复合。

随后可把真正 $E_1,E_{B,\mathrm{even}},E_{B,\mathrm{odd}}$
及 (11)、(13) 同时拉入 (12)。它们是此前三权标量计算没有使用的新原均值条件。
本篇没有计算它们的系数、秩、gcd、伴随或任何投影，也没有预记这些条件能否给单位。

## 7. 执行与范围记录

本篇仅包含显示代数推导和旧原身份的复合；没有运行新的数学代码。
(3)、(10)、(11)、(14) 是后继可独立返回的原输入定义，不是已经执行的有限域证书。

整个构造保持 $c_J$ 的 Bv0 条件范围；$\mu,\mathfrak b,\mathfrak y$ 的单位也仅据当前原值理想。未付的参数零集、原重数、$\xi$ 的全部三次根与实际旧分母的零面边界均明确保留。当前没有全 W 为空、全 f0 为空、权曲线无根或特征零一般提升的结论。
