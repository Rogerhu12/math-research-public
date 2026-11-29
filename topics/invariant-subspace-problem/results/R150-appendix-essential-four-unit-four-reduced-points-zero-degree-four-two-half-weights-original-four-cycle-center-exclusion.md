# R150：四邻非零矩两半权图的原四循环中心排除

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。

**状态：已证明，完整四 mean 与八个同点 $H/C$ 的普通单位证书；无数学程序执行。** 在真实四邻、$m\ne0$、权为 $(a,-a,1/2,1/2)$ 的 unit $1+1+1+1$ 原图中，沿用全 mean 坐标 $x=G_{AB}$、$\eta$，则 $\eta+ax$ 是原商单位。此结论排除一个实际四循环中心，保全部方案厚度；一般两半权图仍保留。

本文不调用旧“四个总点且无孤立零点”的 triangle-free 结论。当前总点数为五，孤立零点邻接四个活动点，其 $mU_i^2$ 项必须完整保留。

## 1. 原全 mean 模型及本篇精确中心

沿用[两半权全四 mean 正规形与半权对边单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-two-half-weights-four-mean-normal-form-and-half-pair-edge-unit.md)。设

$$
g=1-2a,\qquad h=1+2a,\qquad \Delta=gh,
$$

$$
x=G_{AB},\quad y=G_{CD},\quad
p=G_{AC},\ q=G_{AD},\ r=G_{BC},\ s=G_{BD}.
$$

当前 $a,g,h,\Delta,x,m,U_i$ 都有该原范围内的既刊单位来源。全四 mean 的普通双向运输给

$$
Z^2-\eta^2=\frac{\Delta x^2}{4},\qquad
y=-\frac{\Delta\eta}{4a},
\tag{1}
$$

$$
\begin{aligned}
p&=\frac h2(\eta+Z)+\frac{h^2x}{4},&
q&=\frac h2(\eta-Z)+\frac{h^2x}{4},\\
r&=-\frac g2(\eta+Z)+\frac{g^2x}{4},&
s&=-\frac g2(\eta-Z)+\frac{g^2x}{4}.
\end{aligned}
\tag{2}
$$

本篇施加的是完整精确中心

$$
\eta+ax=0.
\tag{3}
$$

因为 $4a^2+\Delta=1$，(1) 在此面给

$$
Z^2=x^2/4.
\tag{4}
$$

两个因子 $Z-x/2$、$Z+x/2$ 的差为旧单位 $x$。故 (4) 是准确的互素 CRT 分解，不需要只取约化点，也不删除任何参数厚度。两个分量由交换同权节点 $C,D$ 互换，以下完整处理 $Z=x/2$。

将 (3) 与 $Z=x/2$ 代入 (1)–(2)，六条实际原边为

$$
G_{AB}=x,\quad G_{CD}=\frac{\Delta x}{4},\quad
G_{AC}=\frac{hx}{2},\quad G_{BD}=\frac{gx}{2},\quad
G_{AD}=G_{BC}=0.
\tag{5}
$$

这不是任意选出的抽象图；它由全部原四 mean 和精确中心普通恢复。

## 2. 同一原 $P,N$ 的四个节点值

保持原定义

$$
\tau X=aX_A-aX_B+\frac{X_C+X_D}{2},\quad
D=G\operatorname{diag}(a,-a,\tfrac12,\tfrac12),
$$

$$
d=D{\bf1},\quad F=\frac12\tau d,
$$

$$
P_a(X)=\frac12\tau X^3-\frac32(\tau X)(\tau X^2)+(\tau X)^3,
$$

$$
N_a(X)=\frac12\tau((d-F)X^2)-(\tau X)\tau(dX)
       +F(\tau X)^2+\frac14\tau(XDX).
\tag{6}
$$

在 (5) 中，直接原加权求和给

$$
d_A=\frac{gx}{4},\quad d_B=\frac{hx}{4},\quad
d_C=\frac{h^2x}{8},\quad d_D=\frac{g^2x}{8},\qquad
F=\frac{1-4a^2}{16}x=\frac{\Delta x}{16}.
\tag{7}
$$

令 $P_i=P_a(G_i)$、$N_i=N_a(G_i)$。完整原式 (6) 逐行代入 (5)，得到

$$
\begin{array}{c|c|c|c}
i&P_i&N_i&P_i/(2N_i)\\ \hline
A&-\dfrac{a\Delta x^3}{8}&-\dfrac{a\Delta h x^3}{32}&2/h\\[2mm]
B&\dfrac{a\Delta x^3}{8}&\dfrac{a\Delta g x^3}{32}&2/g\\[2mm]
C&\dfrac{a\Delta h^3x^3}{64}&\dfrac{a h\Delta^2x^3}{128}&h/g\\[2mm]
D&-\dfrac{a\Delta g^3x^3}{64}&-\dfrac{a g\Delta^2x^3}{128}&g/h
\end{array}
\tag{8}
$$

所有分母仅为非零有理常数。各 $N_i$ 的表中像由当前 $a,g,h,\Delta,x$ 直接为单位，因此下节除以 $N_i$ 不引入新未知头。

也可用真正中心坐标检查该表。令
$p_X=(X_A-X_B)/2$、$q_X=(X_C-X_D)/2$、
$J_X=(X_A+X_B)/2-\tau X$，
则 $P_a=a p_X(3J_X^2+\Delta p_X^2-3q_X^2)$。
四行的 $(J_X,p_X,q_X)/x$ 分别为

$$
(h/4,-1/2,h/4),\quad
(g/4,1/2,-g/4),\quad
(\Delta/8,h/4,-\Delta/8),\quad
(\Delta/8,-g/4,\Delta/8).
$$

这些是同一组原行的中心坐标。表 (8) 的全部误差仍由前篇四 mean 的普通标签与 (3)、$Z-x/2$ 的普通差商返回，不将该条件表移到未取商环。

## 3. 原同点值的一个显示单位组合

原八个节点值必须完整写作

$$
C_i=P_i+U_i^3,\qquad H_i=N_i+mU_i^2.
\tag{9}
$$

特别 $H_i$ 中的第二项仍在。定义

$$
Z_i=U_iH_i-mC_i=U_iN_i-mP_i.
\tag{10}
$$

因 $m$ 与表 (8) 中的 $N_i$ 为单位，

$$
\frac{U_i}{2m}-\frac{P_i}{2N_i}
=\frac{Z_i}{2mN_i}.
\tag{11}
$$

但从 (8) 直接算得

$$
\begin{aligned}
\sum_i a_i\frac{P_i}{2N_i}
&=a\left(\frac2h-\frac2g\right)
  +\frac12\left(\frac hg+\frac gh\right)\\
&=\frac{-8a^2+1+4a^2}{\Delta}=1.
\end{aligned}
\tag{12}
$$

另一方面原定义 $\sum_i a_iU_i=m$ 的左边除 $2m$ 等于 $1/2$。将 (11) 加权求和，给出精确普通单位证书

$$
1=-\sum_i\frac{a_iZ_i}{mN_i}
 =\sum_i\frac{a_iC_i}{N_i}
  -\sum_i\frac{a_iU_iH_i}{mN_i}.
\tag{13}
$$

这里的原单位分母逐项均已说明；乘回所有分母即可得普通原多项式身份。表 (8) 的替换误差按 §2 另加入原四 mean、(3)、$Z-x/2$ 的乘子，因此 (13) 确实是完整该分量原理想中的 $1$。

另一 CRT 分量只交换 $C,D$，其权相同，式 (12) 与 (13) 不变。因而两个分量均完整排除。利用 (4) 的互素 CRT，整个 (3) 面为空，含全部非约化厚度。

## 4. 准确结果

在当前四邻、非零矩、两半权的完整原图中，

$$
(I_{\rm phys},\,\eta+ax)=(1),
$$

故 $\eta+ax$ 为原商单位；等价地，$1+\eta/(ax)$ 为单位。此付款来自全四 mean 与真实同点八原值，不靠活动图的抽象 triangle-free 分类。

本篇没有支付其它未知 cross 边，没有改变任何已刊源或实际回执，也没有执行任何数学程序。一般 $\eta+ax\ne0$ 的余图继续保全部原 $P/H$ 多项式、其它节点、物理位置、原列尺度和秩条件。
