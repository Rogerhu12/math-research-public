# unit211 的 a=h=0 图：完整 NV 的两一次头不能同时为零

日期：2026-11-29（UTC）。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明；没有数学执行。** 本篇使用完整原 $P_B,N_B,E_B$ 已支付的 $r,J_B$，以及真实双点 mean $E_1$、简单 mean $E_C$ 和完整 $N(V)$。在当前 $a=h=0$、原 $t$ 单位图，证明 NV 一次头的两个因子组成单位理想。证明保留一个实际二重层，再用原 mean 的普通恒等式将它完整排除；没有只检查约化点。

结论是两个头不能同时为零，不是任一头分别为单位，也不是整个 $a=h=0$ 分支为空。

## 1. 原式、已付单位与所研究的交集

采用配套完整纯稿
[原 PB/NB/EB 的 J 单位及同点模型](R150-appendix-unit211-h-zero-a-zero-original-NB-PB-mean-joint-head-unit-and-two-quadratic-model.md)
和
[真实两均值的首一二次与 NV 一次式](R150-appendix-unit211-h-zero-a-zero-true-mean-monic-s-square-and-original-NV-linear-model.md)
的原坐标及普通来源。此处
$$
a=h=0,\qquad b+c=1,\qquad B=bc,\qquad d=c-b,
$$
$$
G=\begin{pmatrix}
0&0&p&q\\0&A_1&r&s\\p&r&0&t\\q&s&t&0
\end{pmatrix}.
$$
原 $b,c,t,\lambda,k,k-1,k-2\lambda$ 为单位；$d$ 由原 $P_0$ 支付。原 $P_B,N_B,E_B$ 已另外支付 $r,J_B$。所有这些均是原商中的单位，不另倒未知新范数。

写
$$
m=r+ct,\quad X=p-m,\quad
J_B=X^2+2btX+r^2+Bt^2,
$$
$$
\Theta=d(2rX-2crt-cdt^2),\qquad
U=\frac{(2X+t)\Theta}{J_B},\qquad
q_*=\frac{\Theta-2XU}{2cr}.
\tag{1}
$$
完整原恢复为
$$
A_1=U-2cs,\qquad q=q_*+\kappa s,\qquad
\kappa=\frac{p-t}{r}.
\tag{2}
$$
这些差式各有原 $P_B,N_B,E_B$ 的普通来源。

完整 NV 在线 (2) 上是 $V_1s+V_0$，其中
$$
V_1=2cH_1H_2,\qquad
H_1=k+2-2\lambda,\qquad H_2=k-1+\kappa w.
\tag{3}
$$
研究原理想加 $(H_1,H_2)$ 的整交集。因为 $r$ 已付，$H_2$ 也可以使用普通未除形式
$$
rH_2=r(k-1)+w(p-t).
$$
本篇不将这两个式子换为零点数值条件。

## 2. 原三矩给完整二次常数代数

原 $V=(1,w,0,k)$ 的前两矩误差记为
$$
M_1=w+ck-\lambda,\qquad M_2=2w+ck^2-2\lambda^2.
$$
原 $a=0$ 图还保留已由三矩支付的
$$
L=2(1-\lambda)k+4\lambda-3=0.
$$
令
$$
F=k^2-2k-1.
$$
在未取商的环内有
$$
F=-L+(k-2)H_1.
\tag{4}
$$
所以交集保留整个首一二次 $F$，不选择其中一个根。置
$$
\lambda_K=\frac{k+2}{2},\quad
c_K=\frac{4k+1}{2},\quad b_K=\frac{1-4k}{2},\quad
w_K=-4k-1.
$$
下面的普通身份明确运输各权值：
$$
\lambda-\lambda_K=-\frac{H_1}{2},
$$
$$
c-c_K=M_2-2M_1-(c-\tfrac12)F-(k+1)H_1+\frac{H_1^2}{2},
\tag{5}
$$
$$
w-w_K=M_1-\frac{H_1}{2}-k(c-c_K)-2F.
$$
又令
$$
\kappa_K=\frac{13-5k}{7}.
$$
因为
$$
k-1+\kappa_Kw_K=\frac{20}{7}F,
$$
有
$$
w(\kappa-\kappa_K)=H_2-\kappa_K(w-w_K)-\frac{20}{7}F.
\tag{6}
$$
$w$ 是已付原单位。至此，所有后续在
$$
F=0,\quad
\lambda=\frac{k+2}{2},\quad
b=\frac{1-4k}{2},\quad c=\frac{1+4k}{2},\quad
d=4k,\quad w=-4k-1,\quad
\kappa=\frac{13-5k}{7}
\tag{7}
$$
所作的计算，都有 (4)–(6) 的普通原差式来源。

计算可在 $\mathbb Q[k]/(F)$ 后再张量任意基环中进行；不要求这个系数环是域，也不假设原临界概形约化。凡下文写“模 $F$”的系数恒等式，差均由首一多项式 $F$ 作普通除法返回。

## 3. 真 NV 常数项支付 U=0

配套 NV 稿的完整线性式在 $H_1=0$ 后为
$$
\overline F_V=-(2k+1)U+(11k+3)r-(79k+32)(p-t)
\pmod F.
\tag{8}
$$
这里保留的是完整 NV，不只是其 $s$ 头：原来源为
$$
4N(V)=F_V-2fM_2+
M_1\{8f\lambda+4fM_1-4\tau(\mathbf dV)\},
$$
以及 (2) 两个普通差商。由 (7)
$$
(79k+32)\kappa_K=11k+3\pmod F.
$$
所以
$$
\overline F_V=-(2k+1)U.
\tag{9}
$$
同时有未取商恒等式
$$
(2k+1)(5-2k)=1-4F.
\tag{10}
$$
故 $U=0$ 在此整交集中有完整原来源。没有根据 $s$ 头为零就丢掉 (8) 的常数项。

## 4. 原 PB/NB 强迫一个精确二重层

用旧单位 $t$ 归一
$$
x=\frac rt,\qquad y=\frac Xt,\qquad z=y+\frac12,
\qquad \alpha=\kappa_K-1=\frac{6-5k}{7}.
$$
由 $X=(\kappa-1)r+bt$，
$$
y=\alpha x+b,\qquad x=\frac{y-b}{\alpha}.
\tag{11}
$$
$\alpha$ 是在整个二次代数上的单位，明确有
$$
\frac{6-5k}{7}\frac{4-5k}{7}=1+\frac{25}{49}F.
\tag{12}
$$
所以这一步没有选择或删除 $x$ 的根。

原 $P_B$ 的完整式为
$$
\mathcal P=2P_B=3rX^2-r^3-3Br t^2-Bdt^3.
$$
记
$$
\Pi=\frac{\mathcal P}{t^3}=3xy^2-x^3-3Bx-Bd.
\tag{13}
$$
以 (11) 代入，普通三次展开给
$$
\boxed{
\Pi=
q_1 z^2(z-2)+Cz^2,
\qquad
q_1=\frac{2(237-235k)}{343},\qquad
C=\frac{467k+234}{343}.
}
\tag{14}
$$
这里 (14) 是在 $F$ 商中的完整多项式恒等式，不是截断或最低项。一个可逐项核对的展开方法是先令
$$
Q_y=y^2-y-\frac34,
$$
得到
$$
\Pi=(q_1y+q_0)Q_y+2C(y+\tfrac12),
\qquad q_0=\frac{471+232k}{343},
$$
再使用 $q_0-q_1/2=C$。

同一代入还给完整恒等式
$$
\boxed{
\frac{\Theta}{t^2}
=d\{2x(y-c)-cd\}
=\frac{2d}{\alpha}\,z(z-2).
}
\tag{15}
$$
原 NB/EB/PB 的组合为
$$
\mathcal R_B
=4N_B+(2X+t)E_B-2b\mathcal P
=-J_BU+(2X+t)\Theta.
\tag{16}
$$
因此令 $R=z^2(z-2)$，由 (15)、(16) 有
$$
\boxed{
R=\frac{\alpha}{4dt^3}(\mathcal R_B+J_BU).
}
\tag{17}
$$
右边全部为已付单位分母上的真实原组合；再用 (9)，得到 $R=0$。

最后，常数 $C$ 在整个二次代数上是单位，明确地
$$
(467k+234)(1168-467k)=55223-218089F,
\qquad 55223=343\cdot161.
\tag{18}
$$
故
$$
C^{-1}=\frac{1168-467k}{161}\pmod F.
$$
(14)、(17) 给出了二重层的完整原来源：
$$
\boxed{
z^2=C^{-1}(\Pi-q_1R).
}
\tag{19}
$$
本篇到此只得到 $z^2=0$；没有把它错误地替换为 $z=0$。

## 5. 真两均值在二重层上的非零常数

现在只为识别这个二重层的约化值，暂代 $z=0$。由 (7)、(11)，直接有
$$
y=-\frac12,\quad
\frac rt=-(k+2),\quad
\frac pt=k-2,\quad
\frac mt=k-\frac32,\quad
\Theta=0,\quad U=0,\quad q_*=0.
\tag{20}
$$
因此
$$
A_1=-2cs,\qquad q=\kappa_Ks.
$$
这些值尚未被当作整个二重层的定义；后面用普通差商恢复厚度。

真双点 mean 与简单 mean 是
$$
E_1=2\tau(g_0g_1)-2\tau(\mathbf d g_1)-4ud_1+4fd_1,
$$
$$
E_C=\tau(g_C^2)-2\tau(\mathbf d g_C)-2d_C^2+4fd_C.
$$
使用配套首一稿中完整的各次系数，在 (20) 上逐项得到
$$
\boxed{
E_C|_{z=0}=2\alpha s^2-8bt^2,
}
\tag{21}
$$
$$
\boxed{
E_1|_{z=0}
=2c\{(1+4c)\kappa_K-1\}s^2+8B t^2.
}
\tag{22}
$$
两式的一次 $s$ 项均为零。更具体地，(21) 的一次系数括号为
$$
b\{-p-\kappa_K r-2t+2m\}=0,
$$
(22) 的一次系数括号为
$$
b\{4p-t-2\kappa_Kr-2m\}=0.
$$
它们均由 (20) 直接逐项相消，而非省略了 true dual 的交叉项。

二次头还满足
$$
\left(E_1+cE_C\right)|_{z=0}
=\frac{4c(2k-1)}7s^2,
$$
$$
2\alpha=\frac{k-4}{2c}\frac{4c(2k-1)}7.
$$
于是得到一个没有新头逆的普通组合：
$$
\boxed{
\left\{c(6-k)E_C-(k-4)E_1\right\}\big|_{z=0}
=-16B t^2.
}
\tag{23}
$$
右边已经是旧权与旧 $t$ 的单位。事实上 (23) 并不需要把 $2k-1$ 单独反演。

## 6. 普通差商恢复二重厚度，得到真正单位理想

令
$$
\mathcal H(z,s)=c(6-k)\overline E_C(z,s)-(k-4)\overline E_1(z,s),
$$
其中横线表示按 (2)、(7)、(9)、(11) 的同点恢复。所有恢复差均由原式和 $(H_1,H_2)$ 普通返回。

这里 $U=0$，所以 $q_*=\Theta/(2cr)$。原 $E_1,E_C$ 对 $q$ 都至多一次；因此
$$
r(z)\{\mathcal H(z,s)+16Bt^2\}
$$
是 $z,s$ 的普通多项式。由 (23)，该多项式的 $z$ 常数项为零。定义它的真实普通商
$$
Q(z,s)=
\frac{r(z)\{\mathcal H(z,s)+16Bt^2\}}{z}.
\tag{24}
$$
式 (24) 的除法是精确多项式除法；没有倒 $z$。于是
$$
\mathcal H=-16Bt^2+\frac{zQ}{r}.
$$
置
$$
T=-\frac{\mathcal H}{16Bt^2},\qquad
E=\frac{zQ}{16Bt^2r}.
$$
就有未丢厚度的恒等式
$$
\boxed{1=(1+E)T+E^2.}
\tag{25}
$$
其中 $T$ 是两条真实 mean 的普通组合，$E^2$ 由 (19) 的 $z^2$ 原来源支付。全部分母只来自 $b,c,d,r,t,J_B$、原 moment 单位和 (10)、(12)、(18) 已显示的常数单位；清除这些分母后，(25) 是一个真实旧单位的正幂等于原多项式组合。

因此在本篇原图中，
$$
\boxed{I_{\rm original}+(H_1,H_2)=(1).}
\tag{26}
$$
这个结论对全部 nilpotent 增厚成立。证明没有用约化支集覆盖代替原理想，也没有把 $z^2=0$ 简化成 $z=0$ 后直接宣布单位。

## 7. 已闭范围与仍开放的单头

(26) 给真实 NV 头的两个开图覆盖
$$
D(H_1)\cup D(H_2)
$$
覆盖当前原商。它不付 $H_1H_2$ 单位：$H_1=0,H_2\ne0$ 与 $H_2=0,H_1\ne0$ 两个整单头仍可能存在，必须各保 NV 的完整常数项及其它原条件。

同样，本篇没有排整个 $a=h=0$ 图，没有移入任意自由 Gram 的解，也没有改变真实原 $U_0$ 尺度。原 $N_0/P_1$、其余单点 $N/P$、双点 jet 与全部物理最高／二阶系数始终保留。本篇新增的是 (26) 的普通原单位证书，不是对任何旧冻结联合目标的计算补轮。
