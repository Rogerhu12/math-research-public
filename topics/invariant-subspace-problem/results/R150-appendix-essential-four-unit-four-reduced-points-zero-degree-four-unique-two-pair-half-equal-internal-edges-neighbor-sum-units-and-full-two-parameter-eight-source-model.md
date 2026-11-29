# R150：唯一 2+2 等块内权边的邻值和单位与完整两参数八原标量模型

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。  
性质：纯证明及下一次新原输入的定义；本文没有执行数学程序。

## 1. 适用原图

沿用以下三篇的原范围与规范：

- [完整四节点及两权差单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-equal-internal-edges-complete-nodes-and-weight-difference-units.md)；
- [同块邻值差普通单位证书](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-equal-internal-edges-same-block-neighbor-difference-units.md)；
- [完整 weighted trace 与混合系数单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-equal-internal-edges-weighted-trace-and-mixed-unit.md)。

这里只处理原四约化活动点、孤立零点四邻、$m\ne0$，且唯一半权划分为

$$
a+b=c+d=\frac12,\qquad
A=ab,\quad B=cd,\quad h=b-a,\quad k=d-c,\quad \Delta=A-B,
$$

$$
Ax=By=g.
\tag{1}
$$

所有活动权以及 $A,B,\Delta,g$ 均为旧原单位。在此分量，$S,h,k$ 已付为单位，且

$$
z=\frac{S}{16g},\quad
\eta=4ABz^2,\quad
\delta=1-\eta,\quad
v=4(1+\eta)+4hkz,\quad
\rho=\frac1A+\frac1B
\tag{2}
$$

满足 $\eta,\delta,z$ 为单位。$v$ 是归一化 cross 边的中心；下文用 $\upsilon_i$ 表示归一化零点邻值，二者不可混淆。跨块边 $v+z,v-z$ 均未预设为单位。

记真原节点

$$
P_i=\mathcal P(G_{i\bullet}),\quad
N_i=\mathcal N(G_{i\bullet}),\quad
C_i=P_i+U_i^3,\quad
H_i=N_i+mU_i^2,\quad m=\tau U.
\tag{3}
$$

$\mathcal P,\mathcal N$ 是原三次与二次型；$H_i$ 是完整原 $H$ 的真实节点评价。零点还保

$$
E_w=\tau(U^2)-2m^2,\qquad
P_w=\frac12\tau(U^3)-\frac32m\tau(U^2)+m^3,\qquad
N_w=\mathcal N(U).
\tag{4}
$$

$N_w=0$ 来自完整原 $H$ 在零点的取值。本文不会用有限多个节点评价代替其余原十一系数。

## 2. 新付款：同块邻值之和与两个真 N 奇斜率

真节点写成

$$
P_A/g^3=p_0+p_1,\quad P_B/g^3=p_0-p_1,\qquad
N_A/g^3=n_0+n_1,\quad N_B/g^3=n_0-n_1.
$$

已有完整表给出

$$
p_0=\frac{3\delta(1-2Av)}{4A^2},\qquad
n_1=-\frac{h}{2A^2}-\frac{h\eta v}{A}
+kz\left(\frac1A+2v\right).
\tag{5}
$$

置

$$
w=\frac{2Akz}{h},\qquad
E=1-2Av=\frac{4A^2p_0}{3\delta},\qquad
G=(1+2Av)w-(1+2A\eta v)=\frac{2A^2n_1}{h}.
\tag{6}
$$

由定义有 $Av=4A(1+\eta-2w)+w/2$。直接展开得到准确的普通证书

$$
\boxed{\quad
\delta=4h^2G+\big[2-4h^2(\eta-w)\big]E.
\quad}
\tag{7}
$$

例如令 $L=2w-(1+\eta)$，则 $G=L+E(\eta-w)$，而参数恒等式给
$\delta=4h^2L+2E$；合并即 (7)。没有倒置 $w$ 或任何新线性头。

令 $J=U_A+U_B$。真节点普通来源为

$$
2g^3p_0=C_A+C_B-J(U_A^2-U_AU_B+U_B^2),
$$

$$
2g^3n_1=H_A-H_B-m(U_A-U_B)J.
\tag{8}
$$

把 (8) 代入 (6)–(7)，并保既刊完整 mean 恢复的有限差商误差，便返回旧单位 $\delta$。因此 $U_A+U_B$ 在原商中为单位。交换两块同样付清 $U_C+U_D$。

结合此前已经付清的同块邻值之差，原 $H_i$ 又给

$$
2g^3n_1=-m(U_A-U_B)(U_A+U_B)\pmod{I_{\rm original}},
\tag{9}
$$

所以两块的真 $N$ 奇斜率均为单位。此付款仅在 (1) 分量成立；没有要求跨块邻值互异。

## 3. 用完整 weighted trace 消去一个参数

令

$$
T=(1-3\eta)\rho+8\eta v-8\delta^2.
$$

已有原普通恒等式为

$$
2g^3T=\tau C_i-2\tau H_i-2P_w-mE_w
\tag{10}
$$

模完整 mean 恢复；未取该恢复商时其普通误差仍保留。因此可准确设置

$$
v=\frac{8\delta^2-(1-3\eta)\rho}{8\eta},\qquad
H=\frac{v-4(1+\eta)}4,
$$

$$
\Pi=16\rho-256+\frac{64H^2}{\eta}.
\tag{11}
$$

这里只倒旧单位 $\eta$。原定义 $H=hkz$ 给 $\Pi=1/(AB)$，于是

$$
q(t)=t^2-\rho t+\Pi
\tag{12}
$$

的两个完整根为 $t=1/A$、$s=1/B$。它们没有被任选或拆成一个嵌入；原单位给

$$
ts=\Pi,\qquad (t-s)^2=\rho^2-4\Pi=\frac{\Delta^2}{A^2B^2},
$$

$$
(t-16)(s-16)=\Pi-16\rho+256=\frac{64H^2}{\eta}.
\tag{13}
$$

$H=hkz$ 是本分量旧单位。故 (12) 在旧单位局部化后是完整 étale 二次环境，所有根与两块标签都保留。

从原参数到 (11) 的误差也完全显式：$v_{\rm old}-v=T/(8\eta)$；$\Pi_{\rm old}-\Pi$ 是

$$
\frac4\eta(v_{\rm old}-v)
\big[v_{\rm old}+v-8(1+\eta)\big].
\tag{14}
$$

所有节点式、矩式只需按 (14) 作普通有限差商运输。没有把新的权曲线当成无来源的独立约束。

## 4. 四个完整原节点条件化成四条低次纯标量

置

$$
C=2\delta^2+(\eta-3)v,\qquad
T_N=\frac{\rho^2-2\Pi+C\rho}{4}.
\tag{15}
$$

这是准确的 $T_N=\tau(N_i/g^3)$：完整 weighted trace 已使
$\tau(P_i/g^3)=2T_N$。在原图 $T_N=-2m^3/g^3$，故它是**条件原商**中的单位。

在完整 $q(t)$ 商中，定义

$$
J_t=\frac{t-16}{4t},
$$

$$
N_0=2t^2+8(\delta^2-v)t+4v^2+\eta\Pi,
$$

$$
N_2=-t^2+(16-2\eta v+8H)t+32\eta v+16Hv,
$$

$$
P_0=3\delta t(t-2v),\qquad
P_1=-(1+3\eta)t+16(1+3\eta)+8(\eta+3)H.
\tag{16}
$$

真节点的两共轭值可写成

$$
p_\pm=p_0\pm h p_\ell,\qquad n_\pm=n_0\pm h n_\ell,
$$

$$
p_0=\frac{P_0}{4},\quad n_0=\frac{N_0}{8},\quad
p_\ell=\frac{t^2P_1}{2(t-16)},\quad
n_\ell=\frac{tN_2}{2(t-16)},\qquad h^2=J_t.
\tag{17}
$$

另一块把 $t,h$ 换成 $s,k$。这就是完整四节点表的改写；没有产生额外的矩条件。

四个真正同 $m^3$ 的原条件是

$$
S_i=2n_i^3-T_Np_i^2.
\tag{18}
$$

原普通来源可直接写为

$$
\begin{aligned}
g^9 S_i={}&2H_i(N_i^2-mU_i^2N_i+m^2U_i^4)\\
&-(\tau H-mE_w)U_i^6-(\tau N)C_i(P_i-U_i^3).
\end{aligned}
\tag{19}
$$

因此 (18) 不是把独立的平方、立方根相拼。

由 (17) 精确得到下列两个 $t$ 多项式：

$$
\begin{aligned}
E(t)={}&(t-16)N_0^3+12tN_0N_2^2\\
&-16T_N\big[(t-16)P_0^2+t^3P_1^2\big],
\end{aligned}
$$

$$
\begin{aligned}
O(t)={}&3(t-16)N_0^2N_2+4tN_2^3\\
&-16T_N(t-16)P_0tP_1.
\end{aligned}
\tag{20}
$$

准确尺度为

$$
E(t)=256(t-16)\frac{S_++S_-}{2},
$$

$$
O(t)=\frac{64(t-16)^2}{t}\frac{S_+-S_-}{2h}.
\tag{21}
$$

所有分母均旧付；没有倒 $p_\ell,n_\ell$。两个多项式的 $t$ 次数均至多七。

对同一个首一 $q(t)$ 普通短除：

$$
E(t)=Q_E(t)q(t)+E_0+E_1t,\qquad
O(t)=Q_O(t)q(t)+O_0+O_1t.
\tag{22}
$$

因为原式同时在 $t,s$ 两块成立，四个系数

$$
E_0,\ E_1,\ O_0,\ O_1
\tag{23}
$$

全有原来源。例如

$$
E_1=\frac{E(t)-E(s)}{t-s},\qquad
E_0=\frac{tE(s)-sE(t)}{t-s},
\tag{24}
$$

另一式相同。$t-s$ 是原 $\Delta$ 的旧单位像，(24) 明确保留两块；不能仅从一个根上 $E(t)=0$ 擅取全部系数。

四条 (23) 属于 $\mathbb Q[\eta^{\pm1},\rho]$。按 $\rho$ 总权计，$E_0,O_0$ 的 $\rho$ 次数至多七，$E_1,O_1$ 至多六。这只是事前上界，没有执行来生成或检查任何实际系数表。

## 5. 同一个邻值的三个原矩

由原节点与单位 $N_i$，准确定义

$$
\upsilon_i=\frac{P_i}{2N_i}=\frac{p_i}{2n_i}.
\tag{25}
$$

未取节点商的普通差为

$$
\upsilon_i-\frac{U_i}{2m}
=\frac{C_i-(U_i/m)H_i}{2N_i}.
\tag{26}
$$

因此三个真正同点原矩

$$
M_j=\tau(\upsilon^j)-\frac12,\qquad j=1,2,3
\tag{27}
$$

都有完整原来源。令右端 (26) 为 $D_i$，则

$$
M_1=\tau D_i,
$$

$$
M_2=\frac{E_w}{4m^2}
+\tau\!\left[D_i\left(\upsilon_i+\frac{U_i}{2m}\right)\right],
$$

$$
M_3=\frac{P_w}{4m^3}+\frac{3E_w}{8m^2}
+\tau\!\left[D_i\left(\upsilon_i^2+
\upsilon_i\frac{U_i}{2m}+\frac{U_i^2}{4m^2}\right)\right].
\tag{28}
$$

$m=\tau U$ 是原定义；(28) 没有再把一个未取商的定义误差漏掉。

为在整个二次商中写 (27)，设

$$
D_t=n_0^2-J_tn_\ell^2,
$$

$$
r_t=\frac{p_0n_0-J_tp_\ell n_\ell}{2D_t},\qquad
l_t=\frac{p_\ell n_0-p_0n_\ell}{2D_t}.
\tag{29}
$$

则两真值为 $\upsilon_\pm=r_t\pm h l_t$。定义

$$
F_1(t)=r_t-2J_tl_t,
$$

$$
F_2(t)=r_t^2+J_tl_t^2-4J_tr_tl_t,
$$

$$
F_3(t)=r_t^3+3J_tr_tl_t^2
-2J_t(3r_t^2l_t+J_tl_t^3).
\tag{30}
$$

这里 $F_j(t)=2\tau_A(\upsilon^j)$，因为块内归一权为 $2a,2b$，且其对 $\pm h$ 的均值为 $-2h^2$。准确地，

$$
M_j=\frac{F_j(t)+F_j(s)-1}{2}.
\tag{31}
$$

(31) 对两块交换不变，属于纯 $(\eta,\rho)$ 系数环的分式；不需要选择 $q$ 的一个根。

虽然在 $T_N$ 为单位后，$M_2,M_3$ 还可由四个 $S_i$ 与 weighted trace 推出，下一次完整输入仍可按 (28) 保留其实际原标签。本文不把这两个从属条件包装成另一个独立计算目标。

## 6. 完整原 N 的同点值

令

$$
x_0=F_1(t),\qquad y_0=F_1(s).
$$

因为两块原坐标为 $e=(b,-a),f=(d,-c)$，相同邻值向量的坐标是

$$
\upsilon_A=x_0+4h l_t\,e,\qquad
\upsilon_B=y_0+4k l_s\,f.
\tag{32}
$$

把 (32) 代入真完整 $\mathcal N/g$，得到没有 $h,k$ 根选择的对称式

$$
\begin{aligned}
16\,N_*={}&8(x_0-y_0)^2\\
&+64(J_t-H/t)x_0l_t-32J_ty_0l_t\\
&+64(J_s-H/s)y_0l_s-32J_sx_0l_s\\
&+16J_t\left(2+\frac{-28+4\eta-8H}{t}\right)l_t^2\\
&+16J_s\left(2+\frac{-28+4\eta-8H}{s}\right)l_s^2
+\frac{512H}{ts}\,l_tl_s.
\end{aligned}
\tag{33}
$$

这里 $N_*=\mathcal N(\upsilon)/g$，**不是**另一个节点范数或仅其最高项。由二次极化，

$$
N_*=\frac{N_w}{4gm^2}
+\frac1g\,
\mathcal N_{\rm pol}
\left(\upsilon+\frac{U}{2m},\
\upsilon-\frac{U}{2m}\right).
\tag{34}
$$

取 $\mathcal N_{\rm pol}(X,X)=\mathcal N(X)$ 的对称双线性约定。第二项沿 (26) 是全部真 $C_i,H_i$ 的普通组合。因此 (33)–(34) 真正加入了同一个零点的原 $N_w$，没有把四个 $H_i$ 当成全原 $H$。

## 7. 全部分母与原条件单位像

上述八个必要标量是

$$
E_0,E_1,O_0,O_1,M_1,M_2,M_3,N_*.
\tag{35}
$$

它们全部属于纯 $(\eta,\rho)$ 有理函数环。其必要定义在完整二次环境中进行；最后的对称性来自两块交换，而非把二次商当域。

记

$$
D_N=D_tD_s=\prod_{i=A,B,C,D}\frac{N_i}{g^3},
$$

$$
D_P=\prod_{i=A,B,C,D}\frac{P_i}{g^3}.
\tag{36}
$$

$D_N$ 的单位来源是四个**实际原节点** $N_i=-mU_i^2$；$D_P$ 同理由 $P_i=-U_i^3$ 付款。它们不是任意权多项式的未知范数。式 (29) 的两个分母可一起正乘 $D_N$ 清除；三个矩分别取必要正幂，(33) 至多需相应平方，末逐个实际分母普通乘回。

可用于本图的明确纯参数支撑包括

$$
\eta,\ \delta,\ \Pi,\ \rho^2-4\Pi,\ H,\ T_N,\ D_N,\ D_P.
\tag{37}
$$

每个都是上述原单位的准确像。任何实际有理表达式仍须记录其分子分母；不能因写了 (37) 就把未经核对的新分母一概当单位。$t,s,t-16,s-16$ 的整根分母由 (13) 的实际乘积付款，保其两个根。$v\pm z$、$\eta+1$、$1-3\eta$ 等未知头不在 (37) 内。

在给下一次源码时，必须把八个标量先按固定定义形成，并将实际分母及普通原标签完整保存；泛 $\mathbb Q(\eta)$ 回返的纯 $\eta$ 异常覆盖不能替代整个参数图。

## 8. 准确双向范围与几何限制

在单位支撑 (37) 上，(23) 与全部四个 $S_i$ 等价：完整 $q$ 的两个根、两块内 $\pm h,\pm k$ 值都由 (21)–(24) 保留。给定全部八式为零，令

$$
\kappa^3=-\frac{T_N}{2},\qquad m=g\kappa,\qquad
U_i=2m\upsilon_i.
\tag{38}
$$

这只是在旧单位上加入完整 étale 三次尺度环境，不能选其中一个嵌入。由 $S_i=0$，

$$
n_i-2T_N\upsilon_i^2=0,\qquad
p_i-4T_N\upsilon_i^3=0,
$$

因此真 $C_i,H_i$ 返回零；$M_1$ 付 $m=\tau U$，$M_2,M_3$ 付 $E_w,P_w$，$N_*$ 付 $N_w$。各方向均可按 (19)、(26)、(28)、(34) 用普通商运输。四 mean 则由先前 (1) 分量的准确恢复满足。

这说明 (35) 是所选原节点、零点与 mean 子系统的准确两参数模型。其余物理五次 polar、全部原十一 $H$ 系数与秩开集仍应继续施加；本文没有说所有抽象参数解都恢复为原物理点。反之，若将来在实际原支撑上普通证明 (35) 的单位理想，则足以排除这个原分量。

本文的新结论目前是 (7)–(9) 的两个邻值和单位，以及 (16)–(37) 的完整新低次原输入。没有预报其泛 gcd、异常因子、秩、空性或运行时间。
