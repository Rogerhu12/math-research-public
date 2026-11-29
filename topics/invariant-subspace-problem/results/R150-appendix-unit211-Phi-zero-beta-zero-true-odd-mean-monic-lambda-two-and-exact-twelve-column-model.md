# 正确 Phi 的整个 beta 零面：真奇均值首一 lambda 二次、同点十二列与新 NV/E3 接口

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

本篇是新的纯原代数结果，没有执行数学源。
此前已实际关闭整个 $u=0$，从而 $u$ 在同一 beta 零原商中为单位。
利用这一新支付，完整奇均值的原二次头准确为
$$
[\lambda^2]E_{B,o}=-32us^2/J .
$$
因此它本身提供一个全图首一 $\lambda^2$，无需反演任何新首项、$D$ 或某个个别均值的一次头。

由此，整个七原必要商有一个新的真实自由二元环境
$A[u^{-1}][t][\lambda]/(q_B)$。
六条剩余原式及其 $\lambda$ 倍给精确 $2\times12$ 原列呈示；
完整 E3 与 NV 均只需一次首一除法。
本篇不给新标量预报非零、次数等号、因子或空性。

## 1. 原范围与刚支付的 u

沿[整个 u 零排除](R150-appendix-unit211-Phi-zero-beta-zero-entire-u-zero-original-exclusion-and-u-unit.md)，
固定正确 Phi、第二 NV 头内整个 $\beta=b_N=0$ 的旧权环
$$
A=\mathbb Q[u,Q,U^{-1}],\quad
U=Q(Q-1)s(Q+4s)L(QM)(uQ-L)(3Q-2L)J,
$$
$$
s=u-1,\quad\delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,\quad
M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL,\quad
\theta=u-\ell Q .
$$
原七式仍是
$$
F=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}),\qquad I_7=(F).
                                                               \tag{1}
$$
新实际结果已给
$(E_2,E_1,N_1,E_{B,e},u)=(1)$，
故从现在起
$$
A[\lambda,t]/I_7
 \simeq A_u[\lambda,t]/I_7,\qquad A_u=A[u^{-1}].
                                                               \tag{2}
$$
这是同一原商的系数表示，没有删除新的物理分量。
本篇不宣称 $u$ 在未取原理想商的整个裸权环 $A$ 中早已可逆。

此前整个 $P_\Delta=0$ 的排除仍成立，
但下面的首一二次不需要再反演 $\Delta_t$。
它也不使用旧 C37、H48、W71 的系数或因式。

## 2. 原 beta 线在真实 x0,y0 上的简单表达

写
$$
K_q=Q+2u-4,\qquad v=2u-3.
$$
由原权关系直接有
$$
Qm=sK_q,\qquad \theta-uv=-K_q,\qquad v-\delta=K_q.          \tag{3}
$$
因此 $K_q$ 已由旧单位 $Q,m,s$ 支付。

在原同点恢复中
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\quad
E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},
$$
$$
T=T_0E/P_{02}-\ell,\quad
\sigma=\{\ell(\lambda-\tfrac32)-T\}/m,\quad
w=\lambda-1-T,
$$
$$
V=f-E+bct,\quad W_1=T_0/2+2uf,\quad
x=\frac{\theta V-mW_1}{M},\quad
y=\frac{\ell W_1-uV}{M}.
$$
于是
$$
x=x_0+\frac{\theta}{4\delta}t,\qquad
y=y_0-\frac{u}{4\delta}t,\qquad
ux_0+\theta y_0=W_1.                                      \tag{4}
$$
原 N1 的一次 $t$ 系数身份是
$$
b_N=4bc\{W_1-x_0-\delta y_0-2s^2\}.
$$
在当前 $\beta=b_N=0$ 上，
$x_0+\delta y_0=W_1-2s^2$。
将它与 (4) 结合，再用 (3)，得到整个旧权图中的普通身份
$$
\boxed{
x_0+vy_0=2s,\qquad
W_1=2us-K_qy_0,\qquad
y_0=(2us-W_1)/K_q.
}                                                         \tag{5}
$$
这里没有使用 $u^{-1}$；也没有用 E2、E3 或 NV 为零。

现在利用 (2)，(5) 给真正的双向仿射坐标
$$
f=s-\frac{T_0}{4u}-\frac{K_q}{2u}y_0,\qquad
x_0=2s-vy_0.                                              \tag{6}
$$
它与原 $f$ 对 $\lambda$ 的仿射式相结合，得到
$$
\frac{\partial f}{\partial\lambda}=\frac{2sK_q}{J},\qquad
\frac{\partial y_0}{\partial\lambda}=-\frac{4us}{J},\qquad
\frac{\partial x_0}{\partial\lambda}=\frac{4usv}{J}.
                                                               \tag{7}
$$
等价地，$\lambda$ 对 $y_0$ 的斜率为 $-J/(4us)$，是旧图中新付的单位。
所以 (6) 保留所有 $y_0=0$、$\lambda=0$ 及其他几何零面；
没有通过除它们来选择一个分支。

尤其，由 $K_q-2uv=J$，
$$
\boxed{\quad
\frac{\partial(f-x)}{\partial\lambda}=2s,\qquad
\frac{\partial y}{\partial\lambda}=-4us/J.
\quad}                                                    \tag{8}
$$
$x-x_0,y-y_0$ 的 $t$ 项不含 $\lambda$，所以 (8) 对完整 $x,y$ 成立。

## 3. 从真原均值逐项确定 lambda 二次头

令 $a=1-\ell$，$p=1+\rho$、$q=1-\rho$、$\rho^2=\delta$，
$X=x+\rho y$、$Y=x-\rho y$，
$b=\ell/2+m\rho/(2\delta)$、$c=\bar b$。
原 Gram 的 B 行是
$$
(p,r_B,0,t),\qquad r_B=X-ap-ct .
$$
由真正 dual 乘法直接得到
$$
E_B=ap^2+2pr_B+ct^2
 -2(apu+p d_1+r_Bu+ctY)-2X^2+4fX,
$$
其中 $d_1=2f-V-au$、$V=\ell x+my$。
它的奇坐标完整展开为
$$
\begin{aligned}
E_{B,o}={}&
2(1+\ell)x+2(1-\ell)y-4f+2(1-\ell)s\\
&+t\left[-\ell-\frac{ms}{\delta}
            +\ell y+\frac{mx}{\delta}\right]
-\frac{m}{2\delta}t^2+4(f-x)y .
\end{aligned}                                               \tag{9}
$$
这是完整原均值恒等式，不是只取最高次，也不施加均值为零。

由于 $f,x,y$ 对 $(\lambda,t)$ 仿射，(9) 的总次数至多二。
其余各项的 $\lambda$ 次数至多一；
唯一的 $\lambda^2$ 来自最后 $4(f-x)y$。
代入 (8) 得
$$
\boxed{
h_B:=[\lambda^2]E_{B,o}
=4(2s)(-4us/J)
=-\frac{32us^2}{J}\in A_u^\times.
}                                                         \tag{10}
$$
这个支付不借一个有理点检查，也不依赖计算返回。
在未反演 $u$ 的旧环中，(10) 仍是普通系数身份；
真正使用其逆只发生在整个 $u=0$ 原排除之后。

于是
$$
q_B=E_{B,o}/h_B=\lambda^2-a(t)\lambda-b(t),
\quad a,b\in A_u[t],
\quad \deg_ta\le1,\quad\deg_tb\le2.                        \tag{11}
$$
$q_B$ 的原标签只有第七原式 $E_{B,o}/h_B$。
所有分母都属于原 $Uu$，没有新的 head、$D$、$P_\Delta$ 或 $t$ 逆。

## 4. 原 E3、完整 NV 的同点一次首一除法

在当前第二头
$$
h_B^{\rm val}=\lambda-\tfrac12-\rho\sigma,\qquad
h_C^{\rm val}=\lambda-\tfrac12+\rho\sigma ,
$$
且 $\sigma,f,E,T,w$ 对 $\lambda$ 仿射、不含 $t$。
为避免与 (10) 的权系数混淆，这一段用 $h_B^{\rm val}$ 表示谱值。

原 E3 是完整中心三矩
$$
E_3=b(h_B^{\rm val}-1)^3+c(h_C^{\rm val}-1)^3
 -(4\lambda^3-6\lambda^2+3\lambda-1).
$$
令 $a_0=\lambda-\tfrac32$、$R=a_0^2-\delta\sigma^2$。
由同一个原 $N_4$ 的完整极化可写
$$
\boxed{
\frac{NV+2fE_2}{2}
=RE-f(R+4\lambda-3)-w(ua_0+\theta\sigma).
}                                                         \tag{12}
$$
等价地，最后一项是
$w[bp(1-h_C^{\rm val})+cq(1-h_B^{\rm val})]$。
(12) 保留全部 $F_2$ 项；它来自同一完整 NV，不是 norm 的替代条件。
原 $t$ 项通过 $V-bct=f-E$ 精确消失，未设置物理 $t=0$。


为把 (12) 的完整原来源写出，暂记 $h=h_B^{\rm val}$、$k=h_C^{\rm val}$，
$v_{\rm phys}=(1,w,h,k)$，并置
$$
S_1=bXh+cYk,\quad S_2=bXh^2+cYk^2,\quad H_1=bph+cqk.
$$
原 dual 乘法直接给
$$
\begin{aligned}
\tau(v_{\rm phys})&=\lambda,\qquad
\tau(v_{\rm phys}^2)=2\lambda^2+E_2,\\
\tau(dv_{\rm phys})&=2f-V+uw+S_1,\\
\tau(dv_{\rm phys}^2)&=2f-V+2uw+S_2,\\
\tau(v_{\rm phys}DKv_{\rm phys})
 &=2E+2wH_1+2S_1+2bct(hk-h-k).
\end{aligned}
$$
这里 $F_2=2f$，所以完整定义为
$$
NV=2\tau(dv_{\rm phys}^2)-2f\tau(v_{\rm phys}^2)
 -4\lambda\tau(dv_{\rm phys})+4f\lambda^2
 +\tau(v_{\rm phys}DKv_{\rm phys}).
$$
再用
$$
h+k=2\lambda-1,\quad hk=R+2\lambda-2,\quad
S_2+(1-2\lambda)S_1=-hkV,\quad
H_1=u(\lambda-\tfrac12)-\theta\sigma,
$$
可直接整理成
$$
\frac{NV+2fE_2}{2}
 =2f(1-2\lambda)+(1-R)(V-bct)+E
   -w(ua_0+\theta\sigma).
$$
最后代入 $V-bct=f-E$ 就是 (12)；这同时说明两个 $F_2$ 项都已保留。


因此 E3 与 NV 是不含 $t$、$\lambda$ 次数至多三的原式。
对其中任一
$$
F=f_3\lambda^3+f_2\lambda^2+f_1\lambda+f_0,\qquad f_j\in A_u,
$$
只需 (11) 的一次普通除法：
$$
F=Q_Fq_B+A_F(t)+B_F(t)\lambda ,
$$
$$
Q_F=f_3\lambda+f_2+f_3a,\qquad
A_F=f_0+f_2b+f_3ab,\qquad
B_F=f_1+f_2a+f_3(a^2+b).                                  \tag{13}
$$
全部乘回方向显示在 (13) 中，且
$$
\deg_tA_F\le3,\qquad \deg_tB_F\le2.
$$
这些只是上界；任何降次和零系数保持原样。
不反演 $f_3$ 或某个余式的首项。

其余原式 $E_2,E_1,N_1,E_{B,e}$ 对 $(\lambda,t)$ 总次数至多二。
E2 与均值由原定义直接可见；N1 是固定 $g_0$ 与仿射 $g_1$ 的完整极化，
每项最多含两个仿射几何因子，再减同点 $4\lambda wP_{02}$。
对它们也只除首一 (11)，得到
$$
F_i=Q_iq_B+A_i(t)+B_i(t)\lambda,\qquad
\deg_tA_i\le2,\quad\deg_tB_i\le1.                           \tag{14}
$$
原七式的全部同点值仍保留；这里没有将各自的根另行拼接。

## 5. 真自由二元环境与精确十二列

置
$$
R=A_u[t],\qquad S=R[\lambda]/(q_B).
$$
由于 $q_B$ 首一二次，$S$ 对 $R$ 自由秩二，基为 $(1,\lambda)$。
这不宣称原七式商自由，也不预设某个三元重写系统合流。

对六个指标
$$
i\in\{E_2,E_1,N_1,E_3,NV,E_{B,e}\}
$$
令 $r_i=A_i+B_i\lambda$ 为 (13)、(14) 的普通余式。
其完整七原标签是
$$
r_i=F_i-(Q_i/h_B)E_{B,o}.                                  \tag{15}
$$
再乘 $\lambda$，用同一个 (11)：
$$
\lambda r_i\equiv bB_i+(A_i+aB_i)\lambda\pmod{q_B},
$$
$$
bB_i+(A_i+aB_i)\lambda
=\lambda F_i-\frac{\lambda Q_i+B_i}{h_B}E_{B,o}.            \tag{16}
$$
这给全部十二列
$$
\mathcal M_B=
\left[
\binom{A_i}{B_i},\
\binom{bB_i}{A_i+aB_i}
:\ i=E_2,E_1,N_1,E_3,NV,E_{B,e}
\right].                                                  \tag{17}
$$

准确呈示为
$$
\boxed{
A[\lambda,t]/I_7
 \simeq \operatorname{coker}_{A_u[t]}(\mathcal M_B).
}                                                         \tag{18}
$$
证明：(2) 先付 $u$；(15) 与 $E_{B,o}=h_Bq_B$ 给原理想的双向替换，
所以原商就是 $S/(r_i)$。
任何 $S$ 中乘子唯一写成 $c+d\lambda$，故 $(r_i)$ 的完整 R-列模正是 (17)。
高次 $\lambda$ 倍已由真实乘法涵盖；没有遗漏额外 overlap 关系。

两个坐标中乘 $\lambda$ 的实际矩阵为
$$
L_B=\begin{pmatrix}0&b\\1&a\end{pmatrix},\qquad
L_B^2-aL_B-bI=0.
$$
因此 (17) 自动对真实 $\lambda$ 动作闭合。
$t$ 是系数变量，不需要附加一次几何头或新的自由性假设。

若记 $B=R[\lambda]/I_7$、$J_B=I_7\cap R$，
则含单位的代数结构给 $J_B=\operatorname{Ann}_R B$，并有
$$
J_B^2\subseteq I_2(\mathcal M_B)\subseteq J_B.
$$
右侧是各二阶伴随的原组合；左侧由两个原列表示与 Cauchy–Binet。
这些是包含关系，不是把 Fitting 与消去理想写成相等。
在固定复 $(u,Q,t)$ 点，十二列秩小于二恰等价于这些原式在同一个 $\lambda$ 上有共同根；
该等价仅针对七原必要系统。

## 6. 下一真正新 NV/E3 标量的完整普通来源

为明确后继不必重播旧三次或 H48，(13) 直接给三个新的普通恒等式类型。
对 E3、NV 的余式记
$$
r_3=A_3+B_3\lambda,\qquad r_V=A_V+B_V\lambda.
$$
同根交叉式
$$
C_{3V}=A_3B_V-A_VB_3
      =B_Vr_3-B_3r_V                                    \tag{19}
$$
先由粗次数得到 $t$ 次数至多五，但完整三次来源还使最高项精确抵消。
写
$$
E_3=\sum_{j=0}^3f_j\lambda^j,\qquad
NV=\sum_{j=0}^3g_j\lambda^j,\qquad
d_{ij}=f_i g_j-f_j g_i .
$$
四个幂次在基 $(1,\lambda)$ 中的代表分别是
$(1,0),(0,1),(b,a),(ab,a^2+b)$，因此普通身份为
$$
\boxed{
C_{3V}=d_{01}+ad_{02}+(a^2+b)d_{03}
       -bd_{12}-ab\,d_{13}+b^2d_{23}.
}                                                         \tag{20}
$$
所以真正统一上界是 $\deg_t C_{3V}\le4$，没有假设任一三次头非零。
原 NV 范数
$$
N_V=A_V^2+aA_VB_V-bB_V^2
$$
满足
$$
N_V=(A_V+aB_V-B_V\lambda)r_V+B_V^2q_B,                     \tag{21}
$$
$t$ 次数至多六。
把 (15) 和 $q_B=E_{B,o}/h_B$ 代入，(19)、(21) 都有完整
$(E_3,NV,E_{B,o})$ 原乘子，其他四个原标签为零。
这与旧 E2/E3/NV 的二矩范数、旧 C37 或同 Q Euclid 是不同的原输入。

对这两个预定类型，任何后继实际执行都必须：
先返回 (11) 的真均值头、(12) 的完整 NV、(13) 的普通商；
再合并全部七原实际乘子、转换到原分子、统一清分母，
只约除左端和全部真实乘子共同内容，并重新普通乘回。
未知头或规范标量非恒定时，整个零面保留。
单独 norm 和 cross 只是必要条件，不能冒充七原商的充分性。

本篇只证明上述结构、普通身份和次数上界；
没有执行 (19)、(21)，也没有预报它们非零或支付任何新的纯权因子。

## 7. 未付 t 二次头的完整小曲线

还可从 (9) 完整算出两个混合最高系数。
用 $x_t=\theta/(4\delta)$、$y_t=-u/(4\delta)$，有
$$
[t^2]E_{B,o}
=\frac{\theta(m+u)-\ell u\delta-2m\delta}{4\delta^2}
=\frac{m(V_2-2\delta)}{4\delta^2}
=\frac{m(Q+2s^2)}{4\delta^2},
$$
$$
[\lambda t]E_{B,o}
=\frac{2su(4sm-J)}{J\delta}.
$$
因此 (11) 中
$$
\boxed{
a_1=[t]a=\frac{4sm-J}{16s\delta},\qquad
b_2=[t^2]b=\frac{mJ(Q+2s^2)}{128us^2\delta^2}.
}                                                         \tag{22}
$$
除 $Q+2s^2$ 外，$b_2$ 的所有显示因子已付。
整个新二次曲线 $Q+2s^2=0$ 必须保留；本篇不将它当作旧 B0 结论。

该整曲线上 $\deg_ta,\deg_tb\le1$，故 (20) 的交叉式降为 $t$ 次数至多二。
原 NV 的范数也降为至多三，而不是凭一个数值点猜测。
事实上对任意三次 $F=\sum_{j=0}^3g_j\lambda^j$，由同一个二阶乘法矩阵直接得到
$$
\begin{aligned}
\operatorname{Norm}_{q_B}(F)={}&
g_0^2+ag_0g_1+(a^2+2b)g_0g_2+(a^3+3ab)g_0g_3\\
&-bg_1^2-abg_1g_2-b(a^2+2b)g_1g_3\\
&+b^2g_2^2+ab^2g_2g_3-b^3g_3^2 .
\end{aligned}                                               \tag{23}
$$
当 $a,b$ 对 $t$ 均至多一次时，右侧每项都至多三次。
(23) 是普通多项式恒等式，不需要选取 $q_B$ 的单根，也保双根。

这条新权曲线可直接用 $s$ 作完整参数：
$$
u=s+1,\quad Q=-2s^2,\quad
\ell=2-\frac1s,\quad
m=\frac{s^2-s+1}{s},\quad
\delta=1+2s^2,
$$
$$
J=-6s^2,\quad T_0=2s(s-2),\quad
P_{02}=-4s^2(2s-1),\quad
M=\frac{7s^3-6s^2+3s-2}{s}.
$$
全部旧 $Uu$ 的非零条件恰由以下乘积非零给出
$$
s(s+1)(s-2)(2s-1)(s^2-s+1)(2s^2+1)(7s^3-6s^2+3s-2).
$$
没有反演 $a_1$ 或新的交叉式、范数头。
于是后继可在整个这一原参数图上保同点全部 $\lambda,t$，
以新完整 E3/NV/EBo 的二次、三次 $t$ 必要式组织一次小输入；
它不续任何旧投影或冻结 Euclid。
本篇没有执行该整曲线目标，也没有支付其空性。


