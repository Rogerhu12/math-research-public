# unit211：整 marked 三次零面的真实零行生成元、两零值厚面排除与 A 处原 Wronskian 单位

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行次数为 0。** 本篇继续同一固定 K、general-trace、exact-e2、HB、整 $\Phi_R\equiv0$ 原图。前篇已由真实零点自极、原零点第二矩和最高一 jet 给出 $U_B=2m$ 的普通返回。本篇用三个原矩与同一点的完整最高二 jet，排除真实零行在 C 和 A 的两个零值厚面。

新增结论是：以 $Y=u_Z/U_B$ 表示同一实际零行，则其三个 value $y=Y_A,1=Y_B,v=Y_C$ 全部非零且两两分离，A 块的真实一次系数 $\eta$ 也是普通单位。因此 $1,Y,Y^2,Y^3$ 为实际活动代数的可逆四基；$\eta$ 是固定 K 的一个显示 Wronskian，含原 A germ 的全部尺度。

本篇没有将其它图的邻值单位迁入。特别，C 零值的排除保留原平方零厚度，不以 reduced 点集判断代替普通返回。完整原图仍需保所有 P/N、活动及 confluent mean 和固定 K 位置条件，尚未宣布排空或有限。

## 1. 原来源、同一实际零点及单位

使用：

- [真实零点固定位置、第二矩与 B 值二倍 mean](R150-appendix-unit211-marked-cubic-entire-zero-true-Z-self-polar-second-moment-and-B-value-twice-mean.md)，完整 blob **4ea378b02b8e66b43c14c2886008b45602d3b34a**；特别是 (5)–(6)、(9)–(11)、(14)–(21) 的全部原尺度和一 jet 误差。
- [真实 pencil 剪切、倒数系数及权重头](R150-appendix-unit211-marked-cubic-entire-zero-real-pencil-shear-reciprocal-coefficients-and-weight-head-units.md)，完整 blob **08eb76e9fa76eca36be2ddeeff47796ede055e06**；其中 $1-2b$ 的实际普通付款。
- [唯一原 N、J 除子与三 mean 位置行](R150-appendix-unit211-marked-cubic-entire-zero-unique-original-N-J-double-root-divisor-and-three-remaining-mean-position-rows.md)，完整 blob **6314110f8ffded624ca087f1fced6c1fbbd9ecdd**；保同一原图及实际 A germ。
- [一般 HB 两原一 jet 与 mean 的固定 K 配对](R150-appendix-unit211-single-B-residual-original-two-first-jets-and-mean-fixed-K-position-pair.md)，blob **a0acaaaa3fda4492a64e5d282d83830ed9047f46**，§2(8)–(10) 的真实列。
- [完整原 N/mean 与真实五列恢复](R150-appendix-unit211-general-R-complete-original-N-mean-six-Gram-inverse-and-thirteen-linear-compatibilities.md)，发表 blob **a5be88d5ad766175a70d02ef6157b602a98308e7**，§4(25)–(27) 的原零点第二矩。

$\mathcal I$ 始终是这一完整原理想，包括真实 P/N 全系数、全部活动及 confluent mean、零点 mean、原 K/列/尺度定义、HB 与整 $\Phi_R=0$。活动代数及迹为
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^2)\oplus\mathscr R\oplus\mathscr R,
\qquad
\tau=(a,d;b,c),\quad a+b+c=1.
\tag{1}
$$
全单位为 $\mathbf1=e_A+e_B+e_C$，$n_A=(\epsilon,0,0)$。$d,b,c,\rho,U_B,m$ 为原单位，$1-2b$ 已由同一原图支付。本文没有预付 $a,1-2c$、零行的 A/C value 或其一次系数。

沿前篇记
$$
X=Q(Z),\quad \sigma_Z=\gamma_Z\omega_B,\quad
r=U_B/\sigma_Z,\quad
Y=u_Z/U_B=X/r.
$$
因此 $r$ 是旧单位，并有字面
$$
Y_B=1,\qquad
Y=y\,e_A+\eta n_A+e_B+v e_C.
\tag{2}
$$
$y,\eta,v$ 均为这个真实零行的坐标，不是新自由 Gram 参数。

前篇支付了当前实际平移帧中的 Z 及 $H(Z)$，且完整一 jet 为
$$
\boxed{
Q'(Z)=\frac{2r}{Z}Y+\alpha_Z\mathbf1-\Theta_Ze_B+\varepsilon_Z.
}
\tag{3}
$$
$\Theta_Z=\gamma H(Z)/Z$ 为实际旧单位；$\alpha_Z$ 不反演；$\varepsilon_Z$ 的全部四坐标有前篇 (14)–(19) 的原标签。本篇使用这条真实方向，不用任取切向替代它。

## 2. 三个原矩及每条误差

原零点第二矩记 $E_Z^{\rm phys}$，原最高多项式仍为
$$
F_P(T)=P(Q(T))+\rho U(T)^3,\qquad
P(W)=\tfrac12\tau(W^3)-\tfrac32\tau(W)\tau(W^2)+\tau(W)^3.
$$
保
$$
u_0=U(Z),\qquad u_1=U'(Z).
$$
它们在实际固定 K 定义环中为零；在大呈示环中保相应原定义误差。

定义三个真正矩误差
$$
\epsilon_j=\tau(Y^j)-\tfrac12\quad(j=1,2,3).
$$
它们的原来源明确为
$$
\boxed{
\epsilon_1=-\frac{U_B-2m}{2U_B},
}
$$
$$
\boxed{
\epsilon_2=\frac{E_Z^{\rm phys}}{U_B^2}
+2\epsilon_1(\epsilon_1+1),
}
$$
$$
\boxed{
\epsilon_3=
2r^{-3}\bigl(F_P(Z)-\rho u_0^3\bigr)
+3\tau(Y)\epsilon_2-2\epsilon_1^2(\tau(Y)+1).
}
\tag{4}
$$
第二式用 $\tau Y=m/U_B$；第三式是 P 的完整恒等，不丢平方或立方误差。故三个 $\epsilon_j$ 全部属于原 $\mathcal I$。

对任意三次以下多项式 $p(t)=\sum_{j=0}^3p_jt^j$，记
$$
\mathcal E[p]=p_1\epsilon_1+p_2\epsilon_2+p_3\epsilon_3.
$$
则字面
$$
\boxed{
\tau(p(Y))=\frac{p(0)+p(1)}2+\mathcal E[p].
}
\tag{5}
$$
这里 p 的系数允许依赖同一基环中的 y、v；(5) 仍是普通有限线性身份。

## 3. 完整最高二 jet 的一个普通厚度引理

本节只整理本篇后面两次使用的同一个真实二 jet，尤其保留 $DP(X)Q''(Z)$。

令 E 为实际幂等元且 $Ee_B=0$，置
$$
Y_0=\mathbf1-E,\qquad q=\tau(E),\qquad e_q=q-\tfrac12.
$$
设在一个包含 $\mathcal I$ 的理想 $\mathcal J$ 上已有
$$
Y=Y_0+\delta W+E_Y,\qquad
e_q\in\mathcal J,\quad E_Y\in\mathcal J\mathscr A,\quad
\delta^2\in\mathcal J.
\tag{6}
$$
W 不须为单位，也不须有某个非零坐标。后面分别取 $E=e_C$ 与 $E=e_A$；第一种保真正非零的平方零 $\delta$，第二种可取 $\delta=0$。

### 3.1 幂等元上的原 P 微分

由原 P 的平移不变性与 $E^2=E$，有
$$
P(Y_0)=-q(q-\tfrac12)(q-1),
$$
$$
\boxed{
DP(Y_0)[h]=\frac32(1-2q)
\{\tau(Eh)-q\tau(h)\}.
}
\tag{7}
$$
该式也适用于包含整个双点因子的 $E=e_A$；没有把 $\tau(Eh)$ 错写成仅 value 权。

又因 $(Y_0)_B=1$、$\tau(Y_0)=1-q$，
$$
\boxed{
D^2P(Y_0)[e_B,e_B]=3b(1-2b)q.
}
\tag{8}
$$
$D^2P$ 始终为完整二阶微分，不除以2。特别在 $q=1/2$ 原商中，$DP(Y_0)=0$，而 (8) 为旧单位 $3b(1-2b)/2$。

### 3.2 二 jet 的完整 Taylor 误差

记
$$
e=\delta W+E_Y,\qquad
h_0=\frac{2r}{Z}Y_0-\Theta_Ze_B,\qquad
E_h=\frac{2r}{Z}E_Y+\varepsilon_Z,\qquad
e_h=\frac{2r\delta}{Z}W+E_h.
$$
由 (3)，$Q'(Z)=h_0+\alpha_Z\mathbf1+e_h$。P 沿全单位平移不变，故所有含 $\mathbf1$ 的 P 微分项字面为零。

真实最高二 jet 是
$$
\boxed{
F_P''(Z)=DP(X)[Q''(Z)]
+D^2P(X)[Q'(Z),Q'(Z)]
+\rho\{6u_0u_1^2+3u_0^2U''(Z)\}.
}
\tag{9}
$$
其左端为原十六最高系数的普通组合。末项在实际定义环为零；在大环中仍保全部原 U 定义误差。

定义旧单位
$$
\Gamma_Z=\frac32\,r\,b(1-2b)\Theta_Z^2
\tag{10}
$$
及未取逆的实际标量
$$
\begin{aligned}
L_Z={}&r^2D^2P(Y_0)[W,Q''(Z)]\\
&+\frac{4r^2}{Z}D^2P(Y_0)[h_0,W]
+rD^3P[W,h_0,h_0].
\end{aligned}
\tag{11}
$$
全部 $Q''(Z)$ 都是同一固定 K 曲线的真二导数，不是自由曲率。

为显示完整返回，置
$$
\begin{aligned}
\mathcal D_Z={}&
r^2DP(Y_0)[Q''(Z)]
+r^2D^2P(Y_0)[E_Y,Q''(Z)]
+\frac{r^2}{2}D^3P[e,e,Q''(Z)]\\
&+r\left\{\frac{24r^2}{Z^2}P(Y_0)
-\frac{8r\Theta_Z}{Z}DP(Y_0)[e_B]
+3b(1-2b)\Theta_Z^2e_q\right\}\\
&+2rD^2P(Y_0)[h_0,E_h]
+rD^2P(Y_0)[e_h,e_h]\\
&+rD^3P[E_Y,h_0,h_0]
+2rD^3P[e,h_0,e_h]+rD^3P[e,e_h,e_h]\\
&+\rho\{6u_0u_1^2+3u_0^2U''(Z)\}.
\end{aligned}
\tag{12}
$$
普通 Taylor 展开给字面
$$
\boxed{F_P''(Z)=\Gamma_Z+\delta L_Z+\mathcal D_Z.}
\tag{13}
$$
核 (13) 只需三次的有限 Taylor 式、$X=rY$ 和 Euler 身份
$D^2P(Y_0)[Y_0,h]=2DP(Y_0)[h]$。具体地，
$$
\begin{aligned}
D^2P(Y_0)[h_0,h_0]
={}&\frac{24r^2}{Z^2}P(Y_0)
-\frac{8r\Theta_Z}{Z}DP(Y_0)[e_B]\\
&+3b(1-2b)q\Theta_Z^2,
\end{aligned}
$$
这保留了 $2X/Z$ 方向的全部项，没有只在取商后删除它们。

由 (6)–(8)，(12) 的每个项都在 $\mathcal J$。含 e 或 $e_h$ 的二重以上项按
$e=\delta W+E_Y$、$e_h=(2r/Z)\delta W+E_h$
有限展开后，每个单项式含 $\delta^2$、$E_Y$ 或 $E_h$。含 $DP(Y_0)$、$P(Y_0)$ 的项由 (7) 带 $e_q$。这给完整 ordinary 标签，不借幂零底环上的 UFD 或逐点秩。

因此
$$
A_Z:=\frac{F_P''(Z)-\mathcal D_Z}{\Gamma_Z}
=1+\frac{\delta L_Z}{\Gamma_Z}\in\mathcal J.
$$
最后字面恒等
$$
\boxed{
1=\left(1-\frac{\delta L_Z}{\Gamma_Z}\right)A_Z
+\delta^2\left(\frac{L_Z}{\Gamma_Z}\right)^2
}
\tag{14}
$$
证明 $\mathcal J=(1)$。只反旧 $\Gamma_Z$，不反 LZ。这就是后面两个厚面排除的统一原二 jet 证书。

## 4. 先关闭 C 零值的整个厚面

令
$$
\mathcal J_C=\mathcal I+(v),\qquad u=\tfrac12-b.
$$
u 由旧 $1-2b$ 为单位。不要先反 y 或删除其零面。

按 (2) 的原 dual 乘法，定义
$$
\begin{aligned}
L_1&=ay+d\eta-u=\epsilon_1-cv,\\
L_2&=ay^2+2dy\eta-u=\epsilon_2-cv^2,\\
L_3&=ay^3+3dy^2\eta-u=\epsilon_3-cv^3.
\end{aligned}
\tag{15}
$$
三者全部在 $\mathcal J_C$。令
$$
A_y=2yL_1-L_2=ay^2-u(2y-1).
$$
有准确付款
$$
\boxed{1=y\,\frac{2u-ay}{u}+\frac{A_y}{u}.}
\tag{16}
$$
所以 y 在这个原 C 零面上先被普通支付，不借旧 U-atlas 的范围。

置 $\delta=y-1$。另一个显示组合是
$$
\boxed{
u\delta^2=2yL_2-y^2L_1-L_3.
}
\tag{17}
$$
于是 $\delta^2\in\mathcal J_C$，但此刻没有把 $\delta$ 设成零。

由 $a=u-(c-1/2)$，准确
$$
\boxed{
e_c:=c-\tfrac12=\frac{u\delta^2-A_y}{y^2}\in\mathcal J_C,
\qquad
d\eta+a\delta=L_1+e_c.
}
\tag{18}
$$
所有 y 分母由 (16) 支付。

因此令
$$
W=e_A-\frac ad n_A,\qquad
E_Y=\frac{L_1+e_c}{d}n_A+v e_C,
$$
得到字面
$$
\boxed{
Y=(\mathbf1-e_C)+\delta W+E_Y.
}
\tag{19}
$$
现在 $E=e_C$、$q=c$、$e_q=e_c$、$\delta^2$、$E_Y$ 全部满足 §3 的完整普通条件。将 (15)–(19) 代入 (12)–(14)，立刻给
$$
\boxed{(\mathcal I,v)=(1).}
\tag{20}
$$
其末回升是固定二次 (14)，没有按 $y=1$ 的 reduced 点集删去原 $\delta$ 厚度。故 v 在整个当前原商中为单位。

因为实际 $u_{Z,C}=U_Bv$，这同时支付 C 的真实零点配对；由原 $r_C=k_{RC}/k_{RB}$，也支付 $U(C)=r_Cu_{Z,C}$。没有预付未知 simple-C 值。

## 5. 再关闭 A 零值；此处无需旧 UA 结论

已经支付 v 后，令
$$
\mathcal J_A=\mathcal I+(y).
$$
由完整三矩
$$
\begin{aligned}
\epsilon_3-\epsilon_2
={}&a(y^3-y^2)+d\eta(3y^2-2y)+cv^2(v-1).
\end{aligned}
$$
于是
$$
\boxed{
t_v:=v-1=
\frac{\epsilon_3-\epsilon_2-a(y^3-y^2)-d\eta(3y^2-2y)}{cv^2}
\in\mathcal J_A.
}
\tag{21}
$$
只除旧 c 和刚由 (20) 支付的 v。

再有
$$
\boxed{
e_a:=a-\tfrac12=ay^2+2dy\eta+c(v^2-1)-\epsilon_2
\in\mathcal J_A,
}
$$
$$
\boxed{
d\eta=\epsilon_1-ay+e_a-c(v-1)\in\mathcal J_A.
}
\tag{22}
$$
因此
$$
Y=(\mathbf1-e_A)+E_Y,\qquad
E_Y=ye_A+\eta n_A+(v-1)e_C\in\mathcal J_A\mathscr A.
$$
对 §3 取 $E=e_A$、$q=a$、$\delta=0$、$W=0$。式 (7) 对整个双点幂等元成立，且真实 $D^2P(Y_0)[e_B,e_B]$ 仍为 $3b(1-2b)/2$。于是 (13) 直接给
$\Gamma_Z=F_P''(Z)-\mathcal D_Z\in\mathcal J_A$，从而
$$
\boxed{(\mathcal I,y)=(1).}
\tag{23}
$$
故实际 A 零点配对也在本图普通支付。这个论证不要求把其它值图中的 p/q 或 UA 单位迁入；同名旧 Gram 字母在本篇完全未反演。

## 6. 三个 value 的分离与真实 dual 一次头

现在 y、v 都有上述原逆。对 (5) 分别取
$$
p_C(t)=(t-y)^2(t-1),\qquad
p_B(t)=(t-y)^2(t-v),\qquad
p_\eta(t)=(t-y)(t-1)(t-v).
$$
在真实活动代数中，前两式在 A 的整个 dual 块精确为零，不是只在 A 的 value 为零。逐块评价给三个完整普通身份
$$
\boxed{
R_C:=2c(v-y)^2(v-1)+y^2=2\mathcal E[p_C],
}
$$
$$
\boxed{
R_B:=(2b-1)(1-y)^2(1-v)+y^2v=2\mathcal E[p_B],
}
$$
$$
\boxed{
R_\eta:=2d\eta(y-1)(y-v)+yv=2\mathcal E[p_\eta].
}
\tag{24}
$$
特别
$\mathcal E[p_C]=\epsilon_3-(1+2y)\epsilon_2+(2y+y^2)\epsilon_1$，
所有原矩误差均保留。

这些不只是非零点的判断。三个显示逆为
$$
1=(v-1)\left[-\frac{2c(v-y)^2}{y^2}\right]+\frac{R_C}{y^2},
$$
$$
1=(v-y)\left[-\frac{2c(v-y)(v-1)}{y^2}\right]+\frac{R_C}{y^2},
$$
$$
1=(1-y)\frac{(1-2b)(1-y)(1-v)}{y^2v}+\frac{R_B}{y^2v}.
\tag{25}
$$
故 $v-1,v-y,y-1$ 都是完整原商中的单位。最后
$$
\boxed{
1=\eta\left[-\frac{2d(y-1)(y-v)}{yv}\right]
+\frac{R_\eta}{yv}
}
\tag{26}
$$
支付真实 $\eta$。全程不选择某个根，不把 $a$ 或其它新权重头取逆。

## 7. 零行的真实四维生成元及完整三矩恢复

在实际坐标 $(A0,A1,B,C)$ 下，列 $(1,Y,Y^2,Y^3)$ 的矩阵为
$$
\mathsf V_Y=
\begin{pmatrix}
1&y&y^2&y^3\\
0&\eta&2y\eta&3y^2\eta\\
1&1&1&1\\
1&v&v^2&v^3
\end{pmatrix}.
$$
其字面行列式为
$$
\boxed{
\det\mathsf V_Y=\eta(1-y)^2(v-y)^2(v-1).
}
\tag{27}
$$
由 (20)、(23)、(25)–(26)，它是实际单位。其逆为该完整矩阵的 adjugate 除以 (27)，没有引入未知 norm 逆。

因此
$$
\boxed{
\mathscr A\simeq
\mathscr R[t]/\bigl((t-y)^2(t-1)(t-v)\bigr),\qquad t\longmapsto Y,
}
\tag{28}
$$
在这个已付原图中是实际代数同构。原 A 的双结构未拆成两个点；(27) 恰保其非零一次系数。

三个矩还给可供后继使用的完整迹恢复：
$$
c_*=-\frac{y^2}{2(v-y)^2(v-1)},\qquad
b_*=\frac12-\frac{y^2v}{2(1-y)^2(1-v)},
$$
$$
t_*=-\frac{yv}{2(y-1)(y-v)},\qquad a_*=1-b_*-c_*.
$$
准确差为
$$
\boxed{
c-c_*=\frac{R_C}{2(v-y)^2(v-1)},\quad
b-b_*=\frac{R_B}{2(1-y)^2(1-v)},\quad
d\eta-t_*=\frac{R_\eta}{2(y-1)(y-v)}.
}
\tag{29}
$$
这里的 $t_*$ 仅是已存在的乘积 $d\eta$ 的恢复值，不是自由参数。

这三式与原三矩的理想等价也有普通返回：$R_C,R_B,R_\eta$ 是 (24) 的三次系数矩阵作用于 $(\epsilon_1,\epsilon_2,\epsilon_3)$。其非恒定系数矩阵的行列式为一个符号单位乘
$(v-1)(1-y)(v-y)$。可直接用
$$
p_C-p_B=(v-1)(t-y)^2,\qquad
p_B-p_\eta=(1-y)(t-y)(t-v)
$$
核这一行列式，第三行的三次系数为1。因此 adjugate 只除 (25) 中已经支付的量，反向恢复全部三矩。其它原 P/N 与活动/confluent mean 仍须保留，不因 (28)–(29) 而省略。

## 8. 这些单位都是固定 K 的实际位置条件

回到同一实际 R 帧与物理列
$$
w_A=\kappa v(A)/k_{RA},\quad
w_{A1}=\kappa\theta_A(v/k_R)'_A,\quad
w_C=\kappa v(C)/k_{RC},\quad
w_Z=\gamma_Zv(Z).
$$
$k_{PQ}=v(P)^{\mathsf T}Kv(Q)$，$\theta_A$ 是原真实 germ 的旧单位。直接由 $Y=u_Z/U_B$ 得
$$
\boxed{
y=\frac{k_{RB}k_{ZA}}{k_{BZ}k_{RA}},\qquad
v=\frac{k_{RB}k_{ZC}}{k_{BZ}k_{RC}},
}
$$
$$
\boxed{
\eta=
\frac{\theta_A k_{RB}}{k_{BZ}k_{RA}^2}
\{k_{RA}\,\partial_A k(Z,A)-k_{ZA}\,\partial_A k(R,A)\}.
}
\tag{30}
$$
导数中第二项是实际 $k_R^{-1}$ 的 value/germ 项，不能删。

所有 (30) 分母原已支付。由 (20)、(23)、(25)–(26)，于是同一物理图上获得真实单位
$$
k_{ZA},\quad k_{ZC},\quad
k_{RB}k_{ZA}-k_{RA}k_{BZ},\quad
k_{RB}k_{ZC}-k_{RC}k_{BZ},
$$
$$
k_{RA}k_{ZC}-k_{RC}k_{ZA},\qquad
k_{RA}\partial_A k(Z,A)-k_{ZA}\partial_A k(R,A).
\tag{31}
$$
每个普通逆由 (25)–(26) 乘回 (30) 的显示旧单位而得。它们不来自自由 Gram 或一个任意的邻值 Vandermonde。

## 9. 完整厚度、无穷远与下一范围

C 零面先在 $\mathcal I+(v)$ 内保 $\delta^2$，然后使用 (12)–(14) 的固定二次回升；没有先把 $\delta$ 设成零。A 零面的普通返回则在 v 已付款后使用 (21)–(23)。因此它们都给实际原理想的单位，而非仅排几何点。

若暂时加入条件单位的字面逆，使用已列 $ui=1-e$、$e\in\mathcal I$ 的有限差幂
$$
1=(ui)^N+e\sum_{j=0}^{N-1}(ui)^j
$$
逐项回未局部化原环。所有 Taylor、adjugate 和多项式评价都有限；不调用任何数学程序。

原 R/A/B/C/Z 的无穷远图由实际 $K_M=S_M^{\mathsf T}KS_M$、Sym5 列及 (30) 的完整 germ 同时运输。当前 Z 的非零坐标只由前篇原自极付款，不假定原固定坐标的 Z 非零。本文没有将某个固定数值 K 的端面排除搬到一般位置。

新增结果是两个真实零值厚面的完整二 jet 排除，及其与三矩共同支付的真实四维零行生成元和固定 K 的 A-Wronskian。已成的 $U_B=2m$、旧两个权重头、一般值 atlas 和原二阶梯度呈示不重复登记。完整当前图仍开放；后续须把 (28) 的实际坐标接回同一 D/N、三个活动/confluent mean 和原 A²/K 位置，不可将其当成充分自由模型。
