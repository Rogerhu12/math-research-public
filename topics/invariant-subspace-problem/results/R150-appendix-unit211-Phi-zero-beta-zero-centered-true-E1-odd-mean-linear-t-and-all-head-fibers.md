# 正确 Phi / beta 零面：真 E1 与奇均值的完整中心化、一次 t 原式及全部头零曲线

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

本篇是纯原代数证明，没有执行数学源，也不重算既有投影或冻结目标。
[此前三均值头模型](R150-appendix-unit211-Phi-zero-beta-zero-true-three-mean-t-head-and-exact-three-original-model.md)及其四次头曲线推导已给一次 $t$ 系数与中心值；本篇明确复用这部分，不把仿射改名当成新输入。新增内容是下文全部二次系数、完整 $H_{\rm mix}$ 曲线、几何头零的双向原理想，以及该整曲线上的七原单变量接口。
在此前已付的 $u$ 与 $Q+2(u-1)^2$ 原商范围内，将真实坐标移到
$\zeta=y_0-\tfrac12$，可同时把两条完整均值写成
$$
E_1=a_Et^2+c_E\zeta t+A(\zeta),\qquad
E_{B,o}=k_ot^2+(o_*+o_1\zeta)t+B(\zeta).
$$
这里 $o_*$、$a_E$、$c_E$ 均由已有纯权单位支付，$A,B$ 的全部系数在正文显示。
于是两原均值的一个普通组合准确成为
$$
\boxed{\mathcal L=(1-\mathfrak h\zeta)t+p_2\zeta^2+p_1\zeta+p_0.}       \tag{1}
$$
在整个 $H_{\rm mix}=0$ 权曲线上，$\mathfrak h=0$，所以 $t$ 的真实一次头为 1。
这直接给同一点、单一几何变量的完整七原接口。
其余几何头 $1-\mathfrak h\zeta=0$ 也有普通双向理想身份，未被除去。

本篇不宣称 $H_{\rm mix}$、新的 $\Delta_{\mathcal L}$ 或任一新标量为单位；
不宣称原商自由或这些曲线为空。

## 1. 原范围与已付单位

沿[真奇均值首一二次与同点十二列](R150-appendix-unit211-Phi-zero-beta-zero-true-odd-mean-monic-lambda-two-and-exact-twelve-column-model.md)，记
$$
s=u-1,\quad \delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,\quad M=\delta\ell^2-m^2,
$$
$$
bc=M/(4\delta),\quad
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL,\quad
\theta=u-\ell Q,\quad K_q=Q+2u-4.
$$
原系数环及七原理想是
$$
A=\mathbb Q[u,Q,U^{-1}],\qquad
U=Q(Q-1)s(Q+4s)L(QM)(uQ-L)(3Q-2L)J,
$$
$$
F=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),\qquad I_7=(F).
                                                                    \tag{2}
$$
这里始终是正确 Phi、第二 NV 头、整个 $\beta=b_N=0$ 的原模型。

[整个 u 零排除](R150-appendix-unit211-Phi-zero-beta-zero-entire-u-zero-original-exclusion-and-u-unit.md)
及[整个奇均值 t 头曲线排除](R150-appendix-unit211-Phi-zero-beta-zero-entire-odd-mean-t-head-curve-original-exclusion-and-quadratic-head-unit.md)
已经分别给出
$$
(I_7,u)=(1),\qquad (I_7,Q+2s^2)=(1).
$$
因此可在
$$
A^+=A[u^{-1},(Q+2s^2)^{-1}]
                                                                    \tag{3}
$$
中表示同一个原商。这不是将裸权环中的未付因子自行反演。
下面的普通系数身份事实上已在 $A[u^{-1}]$ 中成立；只有注明使用 $k_o^{-1}$ 时才需要后一支付。
全篇没有反演物理 $D$、$\lambda$、$t$、$\zeta$ 或任何新几何头。

## 2. 完整仿射中心：f 与 x0 在 ζ=0 相等

原 beta 线已经有
$$
x_0+(2u-3)y_0=2s,\quad
W_1=2us-K_qy_0,\quad
f=s-\frac{T_0}{4u}-\frac{K_q}{2u}y_0,
$$
$$
y_{0,\lambda}=-\frac{4us}{J},\qquad
x=x_0+\frac{\theta}{4\delta}t,\qquad
y=y_0-\frac{u}{4\delta}t.
                                                                    \tag{4}
$$
这些是同点普通恢复，不用 E2、E3 或 NV 为零。
置
$$
\zeta=y_0-\frac12,\qquad
h=u-\frac12,\qquad v=2u-3,\qquad c=\frac{K_q}{2u}.
$$
由于 $T_0+K_q=-2u$，(4) 完整变为
$$
\boxed{
f=h-c\zeta,\quad
x=h-v\zeta+\frac{\theta}{4\delta}t,\quad
y=\frac12+\zeta-\frac{u}{4\delta}t.
}                                                                   \tag{5}
$$
而 $\zeta_\lambda=-4us/J$ 是已有单位，故 $\lambda\leftrightarrow\zeta$ 为双向仿射坐标。
特别地，$\zeta=0$ 是完整保留的几何面，不是被除去的分量。

写 $a=1-\ell$，并记
$$
E=f-V+bct,\quad V=\ell x+my,\quad W_1=T_0/2+2uf,\quad
d_1=f+E-au-bct .
$$
在 $t=0$ 的 (5) 中，
$$
E=s(\tfrac12-\ell)+(2s\ell-u-c)\zeta,\qquad
d_1=\ell+\frac u2-1+(2s\ell-u-2c)\zeta.
                                                                    \tag{6}
$$
这同时明确了下文所用的完整常数项及一次项。

## 3. 从真正 dual 均值给出 E1 全部六个系数

令 $\rho^2=\delta$、$p=1+\rho$、$q=1-\rho$，
$$
b=\ell/2+m\rho/(2\delta),\quad c_{\rm wt}=\ell/2-m\rho/(2\delta),
\quad X=x+\rho y,\quad Y=x-\rho y.
$$
为与 (5) 的标量 $c$ 区分，本节将共轭权写为 $c_{\rm wt}$；其积仍记 $bc$。
原行
$$
g_0=(0,0,p,q),\quad
g_1=(0,2E,r_B,r_C),\quad
r_B=X-ap-c_{\rm wt}t,\quad r_C=Y-aq-bt
$$
给 $d=(u,d_1,X,Y)$ 及 $F_2=2f$。
真正 dual 乘法的第一阶坐标是
$(d\,d)_1=2ud_1$，不能以普通逐坐标平方代替。
因此原第一均值为
$$
E_1=2\tau(g_0g_1)-2\tau(g_1d)-4ud_1+4fd_1 .
$$
记
$$
V_2=bp^2+c_{\rm wt}q^2=2u-\ell Q,\qquad
U_2=bX^2+c_{\rm wt}Y^2=\ell(x^2+\delta y^2)+2mxy.
$$
直接有
$$
\tau(g_0g_1)=W_1-aV_2-2bct,\qquad
\tau(g_1d)=2uE+U_2-aW_1-2bcxt.
$$
故完整普通身份是
$$
\boxed{
E_1=2(2-\ell)W_1-2(1-\ell)V_2-4bct
       +4bcxt-4uE-2U_2+4(f-u)d_1.
}                                                                   \tag{7}
$$
没有删掉其中的原 $d\,d$、$F_2$ 或常数项。

代入 (5)、(6)，恰得到
$$
\boxed{
E_1=a_Et^2+c_E\zeta t+A_0+A_1\zeta+A_2\zeta^2,
}                                                                   \tag{8}
$$
其中全部系数如下：
$$
a_E=-\frac{bc\,\ell Q}{2\delta},\qquad
c_E=-\frac{2bc\,T_0}{u},
$$
$$
A_0=-\frac{(2\ell-1)(Q-2us)}2,
$$
$$
A_1=
\frac{(s+3)Q^2-4su(s-1)Q+16s^2(s-1)(s+2)}{uQ},
$$
$$
A_2=\frac{2}{u^2}
 \left[u^2(\ell-1)J+2uK_q(u-s\ell)+K_q^2\right].
                                                                    \tag{9}
$$
这也说明单独 $t$ 项在这一中心为零，而不是略去未算的系数。
本篇不以 (9) 中的 $A_j$ 为单位。

给出直接的系数核算。置
$$
G=\begin{pmatrix}\ell&m\\m&\ell\delta\end{pmatrix},\qquad
(x_t,y_t)=\frac{(\theta,-u)}{4\delta}.
$$
原权身份准确给
$$
G\binom{\theta}{-u}=\binom M{-M},\qquad
G\binom{x_t}{y_t}=bc\binom1{-1}.                            \tag{10}
$$
于是从 (7) 的全部 $t$ 项可直接得到
$$
[t]E_1=4bc(y_0-f+s)
     =-\frac{2bcT_0}{u}\zeta,
\quad
[t^2]E_1=4bcx_t-2bc(x_t-y_t)=a_E.
$$
在 $t=0$，取
$$
x=h-v\zeta,\quad y=\tfrac12+\zeta,\quad
W_1=2us-\tfrac12K_q-K_q\zeta
$$
并用 (6)，就给 (9) 的三个系数。
例如
$$
A_0=3s^2-s-\frac Q2-\frac{4s^2(s^2-1)}Q
=-\frac{[Q-4s(s-1)][Q-2s(s+1)]}{2Q},
$$
与 (9) 完全相同；二次项也可直接写为
$$
A_2=-2\{\ell(v^2+\delta)-2mv\}
       +8c^2-4c(2s\ell-u),
$$
再用 $\ell(v^2+\delta)-2mv=-\ell J-2uv$ 得 (9)。

最后，将 (8) 运回原 $\lambda$ 坐标，得到既有一次系数的已付混合头后果
$$
\boxed{
[\lambda t]E_1=c_E\zeta_\lambda
=\frac{8bc\,sT_0}{J}\in(A^+)^\times .
}                                                                   \tag{11}
$$
其单位来自显示的原权因子，不是由单点检查推断。

## 4. 完整奇均值在同一中心的全部系数

原 B 行真均值的完整奇坐标已经是
$$
\begin{aligned}
E_{B,o}={}&2(1+\ell)x+2(1-\ell)y-4f+2(1-\ell)s\\
 &+t\left[-\ell-\frac{ms}{\delta}
                +\ell y+\frac{mx}{\delta}\right]
 -\frac{m}{2\delta}t^2+4(f-x)y .
\end{aligned}                                                        \tag{12}
$$
代入同一个 (5)，不施加任何均值为零，得到
$$
\boxed{
E_{B,o}=k_ot^2+(o_*+o_1\zeta)t+B_1\zeta+B_2\zeta^2,
}                                                                   \tag{13}
$$
$$
k_o=\frac{m(Q+2s^2)}{4\delta^2},\qquad
o_*=\frac{\ell s^2}{\delta},\qquad
o_1=\frac{J-4sm}{2\delta},
$$
$$
B_1=4s(1-\ell)+\frac Ju,\qquad
B_2=-\frac{2J}{u}.                                       \tag{14}
$$
因此这条原式的常数项准确为零。
其 $\zeta^2$ 头 $B_2$、$t$ 的中心常数头 $o_*$ 已付；
$t^2$ 头 $k_o$ 则由此前整个 $Q+2s^2=0$ 的实际排除支付。

为看清 (13) 的一次 $t$ 项，把 (12) 中的全部 $t$ 系数先写成
$$
\frac{(m+u)x_0-my_0-uf+s(\ell-m)+(1-\ell)\ell Q/2}{\delta}.
$$
代 $x_0=h-v\zeta,y_0=\tfrac12+\zeta,f=h-c\zeta$，
其常数为 $\ell s^2/\delta$，一次为 $(J-4sm)/(2\delta)$。
同样，$f-x_0=-J\zeta/(2u)$ 立即给 (14) 的 $B_1,B_2$。
这逐项涵盖了所有常数、一次、混合及平方项。

## 5. 新一次 t 原式：全部系数及双向原理想

置
$$
r_*=-\frac{k_o}{a_E}
=\frac{m(Q+2s^2)}{2bc\,\ell Q\delta},\qquad
A(\zeta)=A_0+A_1\zeta+A_2\zeta^2,\quad
B(\zeta)=B_1\zeta+B_2\zeta^2.
$$
定义
$$
\mathcal L=\frac{E_{B,o}+r_*E_1}{o_*},\qquad
p(\zeta)=\frac{B(\zeta)+r_*A(\zeta)}{o_*}
        =p_0+p_1\zeta+p_2\zeta^2.                         \tag{15}
$$
换言之，三个完整系数为
$$
p_0=\frac{\delta r_*A_0}{\ell s^2},\quad
p_1=\frac{\delta(B_1+r_*A_1)}{\ell s^2},\quad
p_2=\frac{\delta(B_2+r_*A_2)}{\ell s^2}.                    \tag{16}
$$
(9)、(14)、(16) 全部只用显示的旧权分母，没有定义一个未展开的原式余项。

两个 $t^2$ 项在 (15) 精确抵消。令
$$
H_{\rm mix}=2m(Q+2s^2)T_0+\ell Qu(4sm-J),\qquad
\mathfrak h=\frac{H_{\rm mix}}{2u\ell^2Qs^2}.
                                                                    \tag{17}
$$
则
$$
r_*c_E+o_1=-\frac{H_{\rm mix}}{2u\ell Q\delta},
\qquad
\boxed{\mathcal L=(1-\mathfrak h\zeta)t+p(\zeta).}          \tag{18}
$$
特别地，
$$
k_oE_1-a_EE_{B,o}=(-a_E)o_*\,\mathcal L,\qquad
(-a_E)o_*=\frac{bc\,\ell^2Qs^2}{2\delta^2}\in(A^+)^\times.
                                                                    \tag{19}
$$
所以消去 $t^2$ 后，$t$ 的中心常数头本身是已付单位。
(17) 的全部零曲线仍保留，不能将它误当成新的已付因子。

同时令
$$
q_E=E_1/a_E=t^2+\gamma\zeta t+d(\zeta),\qquad
\gamma=\frac{4\delta T_0}{u\ell Q},\quad d(\zeta)=A(\zeta)/a_E.
                                                                    \tag{20}
$$
普通双向身份
$$
E_1=a_Eq_E,\qquad
E_{B,o}=o_*\mathcal L-r_*a_Eq_E
$$
证明
$$
\boxed{(E_1,E_{B,o})=(q_E,\mathcal L)}                    \tag{21}
$$
在整个 $A^+[\zeta,t]$ 中成立。
这里没有使用几何头 $1-\mathfrak h\zeta$ 的逆。

## 6. 完整几何头零及一个新的普通四次范数

简记
$$
g=1-\mathfrak h\zeta,\qquad
\Delta_{\mathcal L}=p_2+\mathfrak h p_1+\mathfrak h^2p_0.
$$
下列都是普通多项式身份：
$$
\mathfrak h^2p
=\Delta_{\mathcal L}
 -g\{p_2(\mathfrak h\zeta+1)+\mathfrak h p_1\},
$$
$$
p=\zeta^2\Delta_{\mathcal L}
   +g\{p_0(1+\mathfrak h\zeta)+p_1\zeta\}.
                                                                    \tag{22}
$$
与 (18) 合并，得到完整双向理想
$$
\boxed{(\mathcal L,g)=(g,\Delta_{\mathcal L}).}              \tag{23}
$$
尤其，在这个几何头零商中
$\mathfrak h\zeta=1$，$\mathfrak h$ 和 $\zeta$ 的单位性是该原关系的结论，
不是进入该支前另加的逆。
整个 $\Delta_{\mathcal L}=0$ 仍保留；本篇没有计算或猜测它的因式和空性。

$q_E$ 为首一二次，故
$$
S=A^+[\zeta][t]/(q_E)
$$
是真正自由二元环境，基 $(1,t)$。
在这个环境中，$\mathcal L$ 及其 $t$ 倍的完整两列为
$$
\binom p g,\qquad
\binom{-dg}{p-\gamma\zeta g}.
$$
因此一个新的普通四次必要式是
$$
\mathcal N=p^2-\gamma\zeta pg+dg^2,
\qquad\deg_\zeta\mathcal N\le4,
$$
$$
\boxed{
\mathcal N=(p-\gamma\zeta g-gt)\mathcal L+g^2q_E.
}                                                                   \tag{24}
$$
(15)、(20) 将 (24) 直接运回完整 E1、EBo 两原乘子。
它保留 $g=0$、$p_2=0$ 及任一其他降头，未将一个未知头当成单位。
$\mathcal N$ 单独为零不被宣称等价于完整七原系统。

在 $g$ 开图，$\mathcal L$ 给 $t=-p/g$，
而 $g^2q_E(\zeta,-p/g)=\mathcal N$。
在 $g=0$，则完整保留 (23) 与原首一 $q_E$。
这描述的是同一个 $t$ 的原关系；不会把分别存在的根拼成同根。

## 7. Hmix 的完整权曲线：三次 Q、降头二次及旧单位拉回

(17) 的分母 $Q$ 已付。以 $s=u-1$ 写其完整普通分子：
$$
\begin{aligned}
\mathcal H(s,Q):=QH_{\rm mix}
={}&-(3s+1)Q^3
 +2s(3s^2-2s+1)Q^2\\
&-8s^2(s+1)(2s^2-1)Q
 -16s^3(s-1)(s^2+2s-1).
\end{aligned}                                                        \tag{25}
$$
可直接由
$$
\begin{aligned}
QH_{\rm mix}
={}&-2s(Q+2s-2)(Q+2s^2)(Q+4s)\\
&+(Q-2s^2+2s)(s+1)
  \{-Q^2+8s^2Q+8s^2(s-1)\}
\end{aligned}
$$
展开得到 (25)，不用任何执行。

为精确保留原已付曲线的范围，令
$$
B_M=-Q^2+(3s^2-4s+1)Q-4s(s-1)(s^2+1)=QM
$$
并置
$$
\begin{aligned}
\mathcal U={}&s(s+1)Q(Q-1)(Q+4s)
 [Q-2s(s-1)]B_M(Q+2s-2)\\
&\quad\cdot[Q+4s(s-1)](Q-4s^2)(Q+2s^2).
\end{aligned}                                                        \tag{26}
$$
原 $Uu(Q+2s^2)$ 的非零条件与 $\mathcal U\ne0$ 完全相同：
其中 $uQ-L=s(Q+2s-2)$，其余各项逐项显示在 (26)。
所以整个未付混合头曲线的准确系数环是
$$
R_H=\mathbb Q[s,Q,\mathcal U^{-1}]/(\mathcal H).             \tag{27}
$$
这一定义保留 $\mathcal H$ 的全部复分量和厚度；
没有假定它不可约、既约或能用一个有理参数覆盖。

在 $3s+1\ne0$ 的开图，(25) 是首一化的完整 Q 三次。
**$3s+1=0$ 不被删掉。**
在其整个闭纤维 $s=-1/3$，
$$
\mathcal H(-1/3,Q)=-\frac4{729}
 (243Q^2-84Q-224).                                      \tag{28}
$$
故这个降头纤维是完整二次域
$$
K_H=\mathbb Q[Q]/(243Q^2-84Q-224),
$$
随后按 (26) 的原条件取值。
其判别式是 $12^2\cdot1561$，而 $39^2<1561<40^2$，
所以没有将它拆成或选取一个复根。

事实上 (26) 的全部因子在这一整域中均非零：
除 $B_M$ 外它们是非零有理常数或非零一次 Q 多项式；
$B_M=-Q^2+\frac83Q-\frac{160}{81}$ 不与 (28) 的不可约二次成比例。
故这条降头纤维没有因原已付条件而被偷偷省略。
它仍需保留全部原值关系；本篇不据此宣称两个权点被排除。

(27) 是完整曲线模型，后面的开图与闭纤维只是其准确描述，
不是把全环写成直积，也不提前抛弃沿 $3s+1$ 的非约化信息。

## 8. 整 Hmix 零曲线上的七原单变量接口

在 (27) 中，$\mathfrak h=0$，因此
$$
\mathcal L=t+p(\zeta),\qquad t=-p(\zeta)                  \tag{29}
$$
由真实首一线性原式支付，完全不需要新的头逆。
对任一原式 $F_i$，普通首一除法给
$$
F_i(\zeta,t)=F_i(\zeta,-p(\zeta))
 +(t+p(\zeta))\,Q_i(\zeta,t).
                                                                    \tag{30}
$$
这些是同点原乘子，保持所有 $\lambda$、$t$ 和谱值通过 (5) 的唯一恢复。
结合 (21)，整个七原商在这一权曲线上精确同构于
$$
\boxed{
\frac{R_H[\zeta]}
{\bigl(
 p^2-\gamma\zeta p+d,\,
 E_2,\,
 N_1(\zeta,-p),\,
 E_3,\,
 NV,\,
 E_{B,e}(\zeta,-p)
\bigr)}.
}                                                                   \tag{31}
$$
E2、E3、完整 NV 本来就不含 $t$。
显示的六式次数上界依次为 $4,2,4,3,3,4$，
这是直接代入二次 $p$ 的上界，不预报实际降次。
若再用此前原身份 $N_1-2sE_1=a_N(\lambda)$，
第三式可等价换成同一点的至多二次 $a_N$；这只引用已有普通身份，
不重跑旧 E2/$a_N$ 的 C37 门。

(31) 只把新权曲线上的几何变成单变量。
没有假定任何剩余首项可逆，也没有宣称它对整个权环自由或有限。
所有未来单位目标仍须回到 (30)、(21)、(15) 的完整原乘子，
同时保留 (25) 的三次、(28) 的降头二次及全部未付零纤维。

## 9. 已成与尚未支付的边界

本篇已证明真 E1 的全部原系数、已付的 $\lambda t$ 混合头、
完整 EBo 的同中心六个系数、一次 $t$ 原组合 (18)，
以及全部几何头零的双向身份 (23)。
它还给出新的普通两原四次范数 (24) 和整 $H_{\rm mix}=0$ 的单变量七原呈示 (31)。

没有执行新范数、投影、因式分解、域 gcd 或任何单位目标；
$H_{\rm mix}$、$\Delta_{\mathcal L}$ 的空性和所有未付首项都保持开放。
旧 C37/H48/W71、冻结同 Q Euclid、已成四列与两条 lambda 五次均未重播。
