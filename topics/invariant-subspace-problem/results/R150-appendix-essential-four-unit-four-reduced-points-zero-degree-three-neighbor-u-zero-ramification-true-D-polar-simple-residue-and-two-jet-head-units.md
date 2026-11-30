# R150：全 E8 的真实 D 极式——二重零、余单根与两个高阶头的普通付款

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 准确范围与新增结论

本篇只在原三邻 K4、u0、零点分歧的实际五列图工作。使用已刊：

- [二阶 jet、准确分歧及全 E8 位置模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-two-jet-cover-ramification-and-whole-E8-position-model.md)；
- [四阶两行及完整位置差付款](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-fourth-highest-jet-and-original-two-by-two-position-source.md)；
- [完整二十七物理系数与共同尺度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-twenty-seven-physical-coefficients-and-common-cubic-scale.md)；
- [D 点最高三个 P jet 与两个 H jet](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-true-D-highest-three-jets-and-H-two-linear-jets.md)，blob df10df743b08b711d622238cf963dc732bc32386。

新增内容是同一个真实 D 极式的完整普通因式及两个高阶系数付款。全文保留原两个核误差，不先把双根关系改成只值相等。结果不排除整个分歧图，也不反新 P 的二次方差头。

所有推导是纸面恒等式；数学程序、导入、试跑、分解与 FIRST 均0次。不重做3988，也不续3971。

## 2. 原核、同一个帧与原误差

写
$$
a=s+1,\quad b=-3s^2-3s-5,\quad
c=s^3-3s^2+22s,\quad e=s^3-5s^2,
$$
$$
Q(s,T)=aT^3+bT^2+cT+e.
$$
固定原 K 给字面
$$
k(s,T)=K(v(s),v(T))=-(T-s)^2Q(s,T).
\tag{1}
$$

记
$$
\Delta=\rho-s,\quad
V=Q(s,\rho),\quad U=Q_T(s,\rho),\quad
W=b+3a\rho,\quad H=a\Delta-W.
\tag{2}
$$
这里 H 只是本篇余一次因子的头，不是原十一 H 梯度，也不是内部 $\mathfrak h_*$。

前稿已经给 U、V 的完整普通来源：原 $U_D=0$ 与原零点的一阶分歧 jet，经旧尺度和 $\rho-s$ 单位回返。它们不是对任意参数新增的导数条件。

同一个真实位置帧是
$$
\bar v(t)=v_{\rm hom}(1-t,\rho-st),\qquad
\bar v_5=-v(s).
\tag{3}
$$
因此真实 D 极式为
$$
f_D(t)=K(\bar v_5,\bar v(t)).
$$
$\bar v_5$ 的负号来自次数五的齐次帧；不能在此另任取 D 的正负尺度。

## 3. 未取商的完整因式

普通平移恒等式为
$$
Q(s,\rho+X)=aX^3+WX^2+UX+V.
\tag{4}
$$
由(1)、(3)，先在可验证的有理函数形式写
$$
f_D(t)=\Delta^2(1-t)^3
 Q\left(s,\frac{\rho-st}{1-t}\right).
$$
将
$$
\frac{\rho-st}{1-t}-\rho=\frac{\Delta t}{1-t}
$$
代入(4)并清去字面幂，得到整个多项式环中的恒等式
$$
\boxed{
f_D(t)=
\Delta^4t^2(W+Ht)
+\Delta^3U\,t(1-t)^2
+\Delta^2V(1-t)^3.
}
\tag{5}
$$
式(5)在 t=1 也成立；证明没有反 t−1。原 affine 无穷远和全部支撑点仍保留。

尤其其两个实际高系数满足
$$
c_2:=[t^2]f_D=\Delta^4W-2\Delta^3U+3\Delta^2V,
$$
$$
c_3:=[t^3]f_D=\Delta^4H+\Delta^3U-\Delta^2V.
\tag{6}
$$
低项是
$$
[t^0]f_D=\Delta^2V,\qquad
[t^1]f_D=\Delta^3U-3\Delta^2V.
$$
所有项都回到同一 U、V；没有删掉原双重厚度。

## 4. 全 E8 上的 W、H 与 c2/c3 单位

前稿的完整八维 étale 常数代数是
$$
K_8=\mathbb Q[s]/(E_8(s)),
$$
并在其整个商中恢复同一个 $\rho$。已付的量有
$$
a,\quad \Delta,\quad W,\quad s,\quad s-2,\quad s+6.
\tag{7}
$$
这些量的来源各有明确范围：

- a 的普通逆来自 $E_8(-1)=13900$ 的差商；
- $\Delta$ 来自实际不同支撑点，并已在全 $K_8$ 以核/E8 差商补成；
- W 的普通逆来自判别式参数恒等式及整个 E8 的平方自由证书；
- s、s−2、s+6 由 $E_8(0)=9600$、$E_8(2)=13888$、$E_8(-6)=1673280$ 的字面差商付款。

本篇不重新执行这些已刊证书，也不选八个根之一。

由(4)在 $X=-\Delta$ 评价，
$$
Q(s,s)=-\Delta^2H-\Delta U+V.
$$
固定原式又给
$$
Q(s,s)=-s^2(s-2)(s+6).
$$
令 $Z=s^2(s-2)(s+6)$，得到完整普通身份
$$
\boxed{\Delta^2H=Z-\Delta U+V.}
\tag{8}
$$
于是
$$
\boxed{
1=\frac{\Delta^2}{Z}H+\frac{\Delta}{Z}U-\frac1ZV.
}
\tag{9}
$$
这是原商中的 H 单位付款，分母仅(7)旧单位。

由(6)直接有
$$
\boxed{
1=\frac{c_2}{\Delta^4W}
+\frac{2U}{\Delta W}-\frac{3V}{\Delta^2W},
}
\tag{10}
$$
又将(8)乘 $\Delta^2$ 后代入(6)，U、V 两项恰全部抵消，得到更强的未取商字面身份
$$
\boxed{c_3=\Delta^2Z,\qquad 1=\frac{c_3}{\Delta^2Z}.}
\tag{11}
$$
式(10)保完整 U、V 误差，式(11)则在整个原核坐标环中已无该误差。在完整原图中，$c_2,c_3$ 都是单位；没有因为一条系数在某个点非零就把它外推为全基底单位。

## 5. 整个余单根与实际三点分离

在原 U=V=0 商中，定义
$$
r_D=-W/H.
$$
由(7)、(9)，rD 为单位，并且
$$
r_D-1=-\frac{W+H}{H}=-\frac{a\Delta}{H}
$$
也是单位。余一次因子有字面单根，且与 t=0、1、无穷远分离。

式(5)成为
$$
\boxed{f_D(t)=\Delta^4H\,t^2(t-r_D).}
\tag{12}
$$
齐次化在全 $\mathbb P^1$ 上是
$$
f_D(S,T)=\Delta^4H\,S^2T^2(T-r_DS).
\tag{13}
$$
故真实 D 极式的完整零因子是
$$
2[w]+2[D]+[r_D].
$$
(13)保两个二次幂，并非只给 reduced 点集。

对于每个真实邻点 $t_i$，
$$
G_{iD}^{\rm phys}
=\gamma_i'\gamma_D'f_D(t_i).
\tag{14}
$$
原 K4、实际尺度、$t_i$、$\Delta$、H 均已付。因此(5)在 $t_i$ 评价给完整普通付款
$$
\begin{aligned}
\Delta^4H t_i^2(t_i-r_D)
={}&\frac{G_{iD}^{\rm phys}}{\gamma_i'\gamma_D'}\\
&-\Delta^3U t_i(1-t_i)^2-\Delta^2V(1-t_i)^3.
\end{aligned}
\tag{15}
$$
这支付全部三个 $t_i-r_D$。它使用三个实际边，不从某个候选根的抽象位置范数猜单位，也不只选一个邻点。

## 6. 对最高三 jet 接口的准确加强

前稿在未付 $c_3$ 时保留全部 c3 零面是正确的。本篇的(11)现在以新的普通来源关闭该面，不改前稿字节或旧数学执行。

令前稿
$$
H_D^{\rm var}=\mathcal JA_5^2-\mathcal L^2B_{10}
$$
为真实 P 的方差头。它与本篇 H 不同。前稿式(11)是
$$
\frac83\mathcal J^2\mathcal L^6[P]_{13}
=F_{13}^{\,0}
+2d\delta_{\rm sc}c_3\mathcal J\mathcal L^2H_D^{\rm var}.
$$
本篇只支付其中 $c_3$；$H_D^{\rm var}$ 的全部零面继续保留。尤其不能由 $c_3$ 已付就宣称三个一次尺度行中任一未知方差头为单位。

所有真实 K、三个位置根、共同 theta/尺度、其余 mean 与完整 P/H 系数仍保留。这里只新增(5)–(15)的原因式及单位来源，没有新的空性或秩结论。
