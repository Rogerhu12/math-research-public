# unit211 精确二重 ruling：固定 K 的第二原湮灭泛函、相位下降与三阶接触位置式

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；没有数学程序执行。** 本篇把刚得到的原 normal 极式消失与真实三阶接触，直接送回固定 $K$ 的四个活动列。原相位因此由位置唯一恢复，不再是独立待选的二次根；新三阶接触给一个显示的普通位置多项式。全文仍保全部原 $P/N$、活动 mean、尺度与几何开放条件，不宣称二重层为空。

关键是同时保留实际四列的两个湮灭泛函。只保五列的一个中心 $n$ 不足以得到本篇的第二条位置限制。

## 1. 原来源与实际四列的完整中心线

沿用：

- [同一原根三次与完整 P/N 五次模型](R150-appendix-unit211-one-four-double-contact-same-root-cubic-and-complete-PN-quintic-model.md)，原 blob 3da43c8664ddb71b8362c3e689d868a55fec0ae6；
- [原 normal 极式消失与真实三阶接触](R150-appendix-unit211-one-four-double-contact-original-normal-polar-vanishing-and-third-order-unit-section-contact.md)，原 blob b70bc071de2edb69b94e408d423223bdc54e8c37；
- [真实单位点投影与整二次 Hankel 核](R150-appendix-unit211-one-four-true-unit-point-projection-quartic-Hankel-contact-separation.md)，原 blob ed6ce1aa16a0e0aa446d2cce4951ddfeb7ad07ac。

记
$$
f_4=a_A^2a_Ba_C,\qquad f_5=f_4a_Z.
\tag{1}
$$
这里 $A$ 为真实双活动点，$B,C$ 为两个简单活动点，$Z$ 为零活动点，所有原位置差与活动尺度保留。固定核仍是本题原 $K$。

在任一实际参数图，四个原截面的张成空间是
$$
W_q=\operatorname{span}
\{k_A,\ k'_A+\beta_A k_A,\ k_B,\ k_C\},
\tag{2}
$$
各列前的真实非零尺度省略于 span 记号；它们都是原单位。第二列的 value 加项完整保留，(2) 没有将它当成另一个简单点。

由原 kernel 的系数配对，
$$
\ell_{K^{-1}\operatorname{coef}(f)}(k_T)=f(T)
\tag{3}
$$
并对同一真实 germ 微分。故一个普通五次 $f$ 湮灭 (2)，准确等价于
$f(A)=f'_A(A)=f(B)=f(C)=0$。原位置差为单位，普通 confluent 除法于是给
$$
\operatorname{Ann}(W_q)
=\{K^{-1}\operatorname{coef}(f_4L):\deg L=1\}.
\tag{4}
$$
(4) 是整模等式，包含非约化基环：在互素线性因子之间作实际短除即可证明，不依赖只看几何支集。

## 2. 适配 marked R 的第二个原泛函

在精确二重层，把同一 marked 单位点原像 $R$ 送到 $[1:0]$，令 $a_R=Y$。这只是对固定 $K$、截面和坐标同时作同一可逆运输。

$R$ 不与任何活动点重合。实际 $q(R)$ 是单位向量的非零倍，而 $q(A),q(B),q(C)$ 在各自原自配对坐标为零，故相应位置差在原图为单位。又原 $\mathcal U$ 在 $Z$ 有二重零、在 $R$ 为简单零，所以 $R\ne Z$ 也由真实导数单位支付。因此在当前图 $Y(A),Y(B),Y(C),Y(Z)$ 都为单位，仍包括这些点在旧坐标中为无穷远的情况。

定义
$$
n=K^{-1}\operatorname{coef}(f_4a_Z),\qquad
\nu=K^{-1}\operatorname{coef}(Yf_4).
\tag{5}
$$
若 $Z=[Z_0:Z_1]$，则
$$
n=Z_1K^{-1}\operatorname{coef}(Xf_4)-Z_0\nu.
$$
因为 $Z_1=Y(Z)$ 是单位，(4) 精确成为
$$
\boxed{W_q=\ker\ell_n\cap\ker\ell_\nu.}
\tag{6}
$$
这里及以后常把 $\ell_\nu(T)$ 简写为 $\nu(T)$。

真实第五截面为原零列的单位倍
$\mathcal U=\gamma_Zk_Z$。由 (3)，
$$
n(\mathcal U)=0,\qquad
\boxed{s_\nu:=\nu(\mathcal U)=\gamma_ZY(Z)f_4(Z)\text{ 为单位}.}
\tag{7}
$$
这个单位来源只涉及原位置差和真实零列尺度，不涉及任何新 resultant 或 norm。

## 3. 同一个余二次与实际原列

保前篇的精确同点形式
$$
q=(XF,YF,XY^2H,Y^3H),\qquad
\mathcal U=YV,\qquad V=\tau F+HL.
\tag{8}
$$
$F,H,L,V$ 的次数分别为 $4,2,2,4$。$H$ 是同一整个余二次，允许二重；其原来源为
$$
C_n=\upsilon\,YH,\qquad \upsilon\text{ 为单位}.
\tag{9}
$$
所以
$$
n(YH X^2)=n(YHXY)=n(YHY^2)=0.
\tag{10}
$$
若用规范 $C_n/Y$ 代替 $H$，只乘已付单位，后面的零式均按其显示齐次程度变化。

写 $R$ 处真实系数
$$
H(1,y)=h_2+h_1y+h_0y^2,\qquad
V(1,y)=v_0+v_1y+O(y^2),
$$
$$
L(1,y)=l_2+l_1y+l_0y^2.
\tag{11}
$$
$h_2$、$l_2$ 为原单位，且 $v_0=(\mathcal U/Y)(R)$ 由原简单零导数支付为单位。此前已付
$$
Q_\zeta=\zeta^2+\zeta+1=0,\qquad
h_2l_2=(\zeta-1)\tau F_0,\qquad v_0=\zeta\tau F_0.
\tag{12}
$$

定义实际配对
$$
d_\nu=\nu(X^2YH),\quad e_\nu=\nu(X^3H),\quad
t_\nu=\nu(XV),
$$
$$
d_n=n(X^3H),\qquad t_n=n(XV).
\tag{13}
$$
为保全部 ordinary 来源，再记
$$
G_0=\nu(Y^3H),\qquad G_1=\nu(XY^2H),
$$
$$
E_s=s_\nu-l_2d_\nu,\qquad
E_t=t_\nu-l_2e_\nu-l_1d_\nu.
$$
直接从 (8) 得到未取商恒等式
$$
\boxed{
E_s=\tau\nu(YF)+l_1G_1+l_0G_0,\qquad
E_t=\tau\nu(XF)+l_0G_1.
}
\tag{14}
$$
右端全是实际四列的湮灭条件，故都精确为零。于是
$$
s_\nu=l_2d_\nu.
$$
由 (7) 与旧 $l_2$ 单位，现在才支付
$$
\boxed{d_\nu\text{ 为单位},\qquad d_\nu^{-1}=l_2/s_\nu.}
\tag{15}
$$
未知 $e_\nu,t_\nu$ 没有被取逆。

## 4. 整个相位由实际位置恢复

置
$$
\mathsf a=h_2s_\nu,\qquad
\mathsf b=v_0d_\nu.
\tag{16}
$$
两者都是原图中已说明的单位。由 (12)、(14)，
$$
\boxed{\mathsf a=(\zeta+2)\mathsf b.}
\tag{17}
$$
完整误差也可直接显示。令
$E_{\rm ph}=h_2l_2-(\zeta-1)\tau F_0$，则
$$
\boxed{
E_\eta:=\mathsf a-(\zeta+2)\mathsf b
=h_2E_s-(\zeta+1)d_\nu E_{\rm ph}
-d_\nu\tau F_0Q_\zeta.
}
\tag{18}
$$
这里 $v_0=\tau F_0+h_2l_2$ 是 (8) 的字面最高系数，不是另加假设。

定义纯位置式
$$
\boxed{
\mathfrak Q_R=\mathsf a^2-3\mathsf a\mathsf b+3\mathsf b^2.
}
\tag{19}
$$
有准确普通返回
$$
\mathfrak Q_R=
E_\eta[\mathsf a+(\zeta-1)\mathsf b]+\mathsf b^2Q_\zeta.
\tag{20}
$$
所以 $\mathfrak Q_R=0$ 是同一原图的必要条件。

更准确地，整相位变量可唯一消为
$$
\boxed{
\zeta_0=\frac{\mathsf a-2\mathsf b}{\mathsf b},
\qquad
\zeta-\zeta_0=-E_\eta/\mathsf b,\qquad
Q_{\zeta_0}=\mathfrak Q_R/\mathsf b^2.
}
\tag{21}
$$
这是在已付单位环上的双向普通代入，不是选取一个共轭根。位置数据可能在不同分量给出不同相位，全部由 (21) 保留；非约化厚度也不丢。

例如
$$
(2\mathsf a-3\mathsf b)^2=4\mathfrak Q_R-3\mathsf b^2
$$
仍直接给原相位导数的单位。$\mathfrak Q_R=0$ 本身尚未被证明排空。

## 5. 另一个原中心的普通相容

由 (8)、(10)，
$$
t_n-l_2d_n
=\tau n(XF)+l_1n(X^2YH)+l_0n(XY^2H)=0.
$$
因此必须保同点位置式
$$
\boxed{\mathfrak K_R=d_\nu t_n-s_\nu d_n=0.}
\tag{22}
$$
其未取商返回为
$$
\mathfrak K_R
=d_\nu(t_n-l_2d_n)-d_nE_s.
\tag{23}
$$
本式记录两个原中心的兼容，避免只满足 $\nu$ 而更换了固定 $n$。它不以新 scalar 取代 (10)、$G_0=G_1=0$ 或全部实际列来源。

## 6. 新三阶接触给一条明确的第二位置式

前篇已由完整最高梯度普通支付 $p_{11}=0$，并给实际 jet
$$
\mathcal U-\zeta\tau YF\in(Y^3).
\tag{24}
$$
令
$$
j=v_1h_2-v_0h_1,\qquad
E_c=v_0h_2l_1-jl_2.
\tag{25}
$$
从 (8) 的前两系数直接得到
$$
\boxed{
E_c=\tau(v_1F_0-v_0F_1)
=\tau F_0^2[y^2]\frac{\mathcal U(1,y)}{F(1,y)}.
}
\tag{26}
$$
因此 (24) 精确给 $E_c=0$。

保原 jet 的尺度，若
$$
J_4=[y^4]\frac{P(q(1,y))+\mathcal U(1,y)^3}{F(1,y)^3},
$$
前篇完整原式是
$$
\boxed{
3(\zeta\tau)^2E_c
=\tau F_0^2J_4-\tau p_{11}h_2F_0.
}
\tag{27}
$$
$J_4$ 是有限个原最高梯度系数的普通组合，只用 $F_0$ 单位的有限 inverse jet；没有外部 mean。

现在定义完全显示的纯位置多项式
$$
\boxed{
\mathfrak J_R=
v_0h_2d_\nu t_\nu
-v_0h_2e_\nu s_\nu
-jd_\nu s_\nu.
}
\tag{28}
$$
它的全误差恒等式为
$$
\boxed{
\mathfrak J_R=
d_\nu^2E_c+v_0h_2d_\nu E_t
-(v_0h_2e_\nu+jd_\nu)E_s.
}
\tag{29}
$$
(14)、(27)、(29) 逐项把它送回实际四列、全部原最高梯度和前篇 $p_{11}$ 原返回。因此
$$
\boxed{\mathfrak J_R=0}
\tag{30}
$$
是新的真实位置限制；它没有仅凭自由 Gram 或参数梯度建立。

## 7. 实际 quartic pencil 由位置全部恢复，保原尺度

定义二次
$$
J_R(X,Y)=\frac{v_0}{h_2}X^2+
\frac{j}{h_2^2}XY,\qquad
\eta=\frac{\mathsf a}{\mathsf b},
$$
以及纯位置给出的四次
$$
\boxed{
G=Y^2H,\qquad
F_{\rm can}=V-\eta HJ_R.
}
\tag{31}
$$
$\eta=\zeta+2$ 来自 (21)。由 (14)、(25)，完整恢复误差为
$$
\boxed{
L-\eta J_R-l_0Y^2
=-\frac{E_s}{d_\nu}X^2+
\left[\frac{E_c}{v_0h_2}
-\frac{jE_s}{v_0h_2d_\nu}\right]XY.
}
\tag{32}
$$
故在原图中
$$
\boxed{\tau F=F_{\rm can}-l_0G.}
\tag{33}
$$
$l_0$ 只作同一 quartic pencil 的普通补基变换；不改变原四截面空间。因此
$$
\boxed{
W_q=\operatorname{span}
\{XF_{\rm can},YF_{\rm can},XG,YG\}.
}
\tag{34}
$$
这是实际四列空间的恢复，不是另造四条自由截面。反向使用 (32) 和 $\tau$ 的原单位，即可回全部真实值与 germ；物理权重及具体列尺度仍须经原可逆基变换保留。

首项没有丢失：
$$
F_{\rm can}(R)=(1-\eta)v_0.
$$
由 (19)，
$(\eta-1)(\eta-2)=-1$，故 $1-\eta$ 是单位。又
$F_{\rm can}\equiv V\pmod H$；原 $V=\tau F$ 在整个余二次代数中本来是单位。因此 $F_{\rm can},G$ 的无基点条件仍完整，包括 $H$ 的双根。

## 8. 反向位置兼容的显示检查

(31) 不仅给形式恢复。它在原两个中心下满足
$$
\nu(YF_{\rm can})
=-\eta\frac{j}{h_2^2}G_1,
$$
$$
\boxed{
\nu(XF_{\rm can})
=\frac{\mathfrak J_R}{v_0h_2d_\nu}.
}
\tag{35}
$$
同样
$$
n(YF_{\rm can})
=n(\mathcal U)
-\eta\left[
\frac{v_0}{h_2}n(X^2YH)+
\frac{j}{h_2^2}n(XY^2H)
\right],
$$
$$
\boxed{
n(XF_{\rm can})
=\frac{\mathfrak K_R}{d_\nu}
-\eta\frac{j}{h_2^2}n(X^2YH).
}
\tag{36}
$$
$XG,YG$ 的四个配对正是 (10)、$G_0,G_1$。

因此在保原 $H$ 核、$G_0,G_1$ 及 (22)、(30) 后，(31) 的四列确实落入同一个实际 $W_q$。原无基点条件保证其四列秩四；与 (6) 的完整秩四核比较，得到同一子模。可在原四阶子式的单位开覆盖用 Cramer 返回；没有只按 reduced 支集等同两个模。

这个反向检查只恢复几何四列空间及相位。它没有把位置式本身当作原权重、完整 $P/N$ 或 mean 的充分条件。

## 9. 固定 K、无穷远与全部厚度

所有 (13)、(16)、(19)、(22)、(28) 的量均由固定 $K$、原位置 $A,B,C,Z,R$ 和真实截面 $\mathcal U$ 给出。若将 $\mathcal U$ 乘原单位 $\gamma$，$\mathfrak Q_R,\mathfrak J_R$ 分别乘 $\gamma^2$，$\mathfrak K_R$ 乘 $\gamma$；所以这些零条件不偷偷固定一个未付物理尺度。用规范 $C_n/Y$ 代替 $H$ 也只使前两式乘一个单位平方、后式乘一个单位。

适配 $R=\infty$ 是对同一个齐次参数图的运输。$R$ 在原参数为有限或无穷远都被包含；其它点在旧参数为无穷远时，也因其与 $R$ 的已付差而进入本适配图。所有列、固定 $K$ 与真实 germ 同时变换，不能只移动位置而沿用旧数值系数。

$H$ 的两根从未分开，判别式也未取逆。相位由 (21) 在整环中唯一恢复；这不是对两个分量选根，更不是把非平坦厚度删去。

本篇应与同一个
$$
C_n(R)=h(Z,R)=0,\qquad C_n'(R),h_R'(Z,R)\text{ 为单位}
$$
以及完整 $P/N$ 低系数、活动节点/confluent mean、真实物理尺度共同使用。特别地，不能在外部 $R$ 加上 $E(q(R))=0$。

目前新增的是明确普通位置条件与实际 quartic pencil 的全恢复；这些条件是否足以排空剩余 e2 原图尚未证明。本篇没有启动新执行，也没有重启任一冻结目标。
