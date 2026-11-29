# R150：四邻非零矩的十二图、首一三次碰撞模型与真正 H 边系数覆盖

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。

**状态：完整纯证明；没有数学程序执行。** 本篇处理 essential-four、四个约化单位活动点、一个孤立零点的原 degree-four、$m\ne0$ 分支。三个原幂矩给十二个普通单位开图；每图中第四邻值满足一个首一三次式，全部碰撞、原权和半权均保留。四邻值判别式在该准确模型中是旧单位乘一个参数的平方，故不能删除碰撞厚度。真正 $H(w)$ 在同一图中是六条实际活动边的一个线性式，其六个系数生成单位理想，下面给出显示乘子。

没有排除整个 degree-four 分支，也不将三维必要环境当作完整物理商有限。旧 degree-four、$m=0$ 的插值与最高式已经单独登记，本篇不重做该图；degree-two 的执行目标与本篇无关。

## 1. 完整原输入及三个原矩

沿用[原五点 Gram 与全部梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)。四个活动物理向量 $u_i$、零矩物理向量 $w$ 来自原二元五次曲线的五个不同点，五列独立；其真实尺度没有合并。原权 $a_i$ 是单位，且 $\sum_i a_i=1$。记

$$
G_{ij}=K(u_i,u_j),\quad U_i=K(u_i,w),\quad
\tau X=\sum_i a_iX_i,
$$

$$
\mathsf D=G\operatorname{diag}(a_i),\quad
d=\mathsf D1,\quad F=\tfrac12\tau d,\quad m=\tau U.
\tag{1}
$$

本篇准确局部化于

$$
mU_1U_2U_3U_4\quad\text{为单位}.
\tag{2}
$$

没有反演活动边、半权差、邻值之差或 $U_i-2m$。设

$$
v_i=\frac{U_i}{2m},\qquad
\rho_j=\tau(v^j)-\frac12,\quad j=1,2,3.
\tag{3}
$$

$\rho_1=0$ 是 $m$ 的定义。普遍零节点普通身份给

$$
E_w=\tau U^2-2m^2,\qquad
\mathcal C_w=m^3-\frac32m\tau U^2+\frac12\tau U^3,
$$

$$
\rho_2=\frac{E_w}{4m^2},\qquad
\rho_3=\frac{2\mathcal C_w+3mE_w}{8m^3}.
\tag{4}
$$

反向 $E_w=4m^2\rho_2$、
$2\mathcal C_w=8m^3\rho_3-12m^3\rho_2$。因此
$I_{\rm mom}=(\rho_1,\rho_2,\rho_3)$ 是同一原矩理想的准确呈示。公式来源见[普遍零节点普通身份](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-moment-double-difference-classification.md)第 2 节；这里只使用其特化之前的身份，不使用其三邻或零矩结论。

对任意次数不超过三的形式多项式
$f(T)=f_0+f_1T+f_2T^2+f_3T^3$，有普通身份

$$
\boxed{\tau f(v)-\frac{f(0)+f(1)}2
=f_1\rho_1+f_2\rho_2+f_3\rho_3.}
\tag{5}
$$

形式变量 $T$ 不是物理曲线参数；$f_i$ 可以依赖原参数。这里没有对受约束参数取非原偏导。

## 2. 十二个开图是整个原矩商的普通覆盖

首先，权和为一给准确方差身份

$$
\sum_{i<j}a_i a_j(v_i-v_j)^2
=\tau v^2-(\tau v)^2.
$$

所以

$$
\boxed{
1=4\sum_{i<j}a_i a_j(v_i-v_j)^2
-4\rho_2+4\rho_1+4\rho_1^2.}
\tag{6}
$$

因此六个差 $v_i-v_j$ 在原矩商中生成单位理想。可以在六个明确开图分别取一对不同值 $r=v_i,s=v_j$；这不是预先删除全部碰撞。

在其中一图取
$Q(T)=(T-r)(T-s)$，令

$$
A_2=\rho_2-(r+s)\rho_1,\qquad
A_3=\rho_3-(r+s)\rho_2+rs\rho_1.
$$

将 (5) 分别用于 $Q,TQ$ 后相减，得到

$$
\boxed{
rs=2(A_3-A_2)
-2\sum_{\ell\ne i,j}a_\ell(v_\ell-1)(v_\ell-r)(v_\ell-s).}
\tag{7}
$$

$r,s$ 是 (2) 的旧单位。故在此原商中，剩余两项
$(v_\ell-1)(v_\ell-r)(v_\ell-s)$ 生成单位理想。对其中一个开图重标号，得到

$$
(v_1,v_2,v_3,v_4)=(r,s,t,z),\qquad
(a_1,a_2,a_3,a_4)=(a,b,c,d),
$$

$$
(r-s)(r-t)(s-t)(t-1)\quad\text{为单位}.
\tag{8}
$$

六对、每对两个选择，共十二个指定开图覆盖原矩商。其覆盖由 (6)、(7) 的普通单位身份支付，适用于任意非约化底环。没有把这些开图误说成互斥分量；$r-1,s-1,z-1$ 以及 $z-r,z-s,z-t$ 此时仍未支付。

特别，每个几何点至少有三个不同邻值。这个结论只从三原矩和四邻旧单位推出，不靠任意选取一般点。

## 3. 同一开图的准确首一三次呈示

置

$$
P_3(T)=(T-r)(T-s)(T-t)
=T^3-e_1T^2+e_2T-e_3,
$$

$$
\Psi=P_3(0)+P_3(1)
=1-(r+s+t)+(rs+rt+st)-2rst.
\tag{9}
$$

对 $i\in\{r,s,t\}$，令 $Q_i(T)=P_3(T)/(T-i)$、
$\Delta_i=Q_i(i)$。这些 $\Delta_i$ 已由 (8) 支付。定义

$$
\lambda_i=
\frac{[Q_i(0)+Q_i(1)]/2-dQ_i(z)}{\Delta_i}.
\tag{10}
$$

例如

$$
\lambda_r=
\frac{[1-s-t+2st]/2-d(z-s)(z-t)}
{(r-s)(r-t)}.
$$

这里不除 $P_3(z)$、$\Psi$ 或任一 $z-i$。准确原来源为

$$
\boxed{
\Delta_i(a_i-\lambda_i)
=\rho_2-(e_1-i)\rho_1
\quad(i=r,s,t),}
\tag{11}
$$

以及

$$
\boxed{
d\,q_z=\rho_3-e_1\rho_2+e_2\rho_1,\qquad
q_z=P_3(z)-\frac{\Psi}{2d}.}
\tag{12}
$$

(11) 只是 (5) 对 $Q_i$ 的应用；(12) 只是对 $P_3$ 的应用。由于 $d$ 是原单位，$q_z$ 是真正首一三次式。

反向也完整。二次 Lagrange 恒等式

$$
f(T)=\sum_{i=r,s,t}f(i)\frac{Q_i(T)}{\Delta_i}
\qquad(\deg f\le2)
$$

分别在 $0,1,z$ 处评价，给

$$
\lambda_r+\lambda_s+\lambda_t+d=1,\quad
\sum_i i\lambda_i+dz=\frac12,\quad
\sum_i i^2\lambda_i+dz^2=\frac12.
$$

因此

$$
\rho_j=\sum_{i=r,s,t}i^j(a_i-\lambda_i)
\quad(j=1,2),\qquad
\rho_3=dq_z+e_1\rho_2-e_2\rho_1.
\tag{13}
$$

在原权和为一的基环中，(11)–(13) 给普通局部化理想等式

$$
\boxed{
I_{\rm mom}
=(a-\lambda_r,b-\lambda_s,c-\lambda_t,q_z).}
\tag{14}
$$

前三个权差的和为零，所以这里没有多加一个独立方程。

先只把 $r,s,t,d,m$ 及 (2)、(8) 的基环单位作为系数，则 $q_z$ 给基为 $1,z,z^2$ 的自由三元环境。原四邻和活动权还要求 $z,\lambda_r,\lambda_s,\lambda_t$ 为单位；它们的完整像继续局部化，不能用其 norm 当成已付的新基参数。其余原 Gram、位置、梯度及 rank 条件是进一步的原商。故本篇不声称完整物理代数对这个基环自由、有限或长度三。

## 4. 判别式平方与完整碰撞面

四个邻值的普通判别式是

$$
\mathcal D_4=
\prod_{1\le i<j\le4}(v_i-v_j)^2
=\Delta_3^2 P_3(z)^2,
\qquad
\Delta_3=(r-s)(r-t)(s-t).
$$

源身份在未取商前就是

$$
\boxed{
\mathcal D_4-\frac{\Delta_3^2}{4d^2}\Psi^2
=\Delta_3^2q_z\left(P_3(z)+\frac{\Psi}{2d}\right).}
\tag{15}
$$

所以在 (14) 的原矩商中，

$$
(\mathcal D_4)=(\Psi^2).
\tag{16}
$$

系数 $\Delta_3^2/(4d^2)$ 是已付单位。若后续施加判别式零，准确关系是 $\Psi^2=0$，不是未经证明的 $\Psi=0$；本篇保留这一厚度。

另取明确的完整闭面 $\Psi=0$，则 (12) 成为
$(z-r)(z-s)(z-t)=0$。三个差两两相差 (8) 中的单位，因此这一进一步商有精确 CRT 分解

$$
R/(I_{\rm mom},\Psi)
\simeq\prod_{i=r,s,t}R/(I_{\rm mom},\Psi,z-i).
\tag{17}
$$

对应幂等元是 $Q_i(z)/\Delta_i$。这只是明确闭面的精确分解，不把 (16) 的平方厚度也替换成 (17)。

在例如 $z=r$ 分量上，$P_3(1)=-P_3(0)=rst$，所以

$$
(1-r)(1-s)(1-t)=rst
\tag{18}
$$

是普通身份，三个 $1-r,1-s,1-t$ 全部成为单位。合并的权 $S=a+d$ 也被原矩支付：

$$
\boxed{
Sr(r-s)(r-t)=\frac{(1-s)(1-t)}2.}
\tag{19}
$$

其来源是 (5) 对 $T(T-s)(T-t)$ 的应用。右侧及除 $S$ 外的左侧因子均为已付单位，故 $S$ 为单位。其它两个分量同理。

因此几何碰撞只能是一对相等；另外两个值与之不同且三值全部避开 $1$，相等对的合权非零。没有三重碰撞或两对碰撞。在四值全不同时，$z-r,z-s,z-t$ 才在该明确开图成为单位。任何原活动半权 $a_i=1/2$、合权 $S=1/2$ 或条件值 $r=1/2$ 都没有被取消。

## 5. 真正 H(w) 的六条边与普通误差

同一原二次式是

$$
N_B(X)=\frac12\tau((d-F)X^2)
-\tau X\,\tau(dX)+F(\tau X)^2+\frac14\tau(X\mathsf DX).
\tag{20}
$$

令

$$
c(u,v)=u^2+uv+v^2-u-v,\qquad
L_H=\sum_{i<j}a_i a_jG_{ij}c(v_i,v_j).
$$

将 $U=2mv$ 直接代入 (20)，不先施矩方程，得到完整身份

$$
\boxed{
\frac{N_B(U)}{2m^2}
=L_H-F\rho_2+
2\rho_1\bigl(F-\tau(dv)\bigr)+2F\rho_1^2.}
\tag{21}
$$

例如两项
$\tau(d(v^2-v))$ 与 $\tfrac12\tau(v\mathsf Dv)$
分别贡献 $v_i^2+v_j^2-v_i-v_j$ 和 $v_iv_j$。所有六个真实 $G_{ij}$ 都保留。

原十一 $H$ 系数在实际零点 $w$ 处给 $N_B(U)=0$；原自极式在那里为零。因此 (21) 是真实原 $H(w)$ 的普通运输，不是人为增加的 Gram 方程。结合 (14)，它精确给 $L_H=0$。

更强的是，这个线性式的六个系数在每个 (8) 图上生成单位理想。为给出显示证明，令

$$
l=\frac{c(r,s)-c(r,t)}{s-t}=r+s+t-1,
$$

$$
l_2=\frac{c(r,z)-c(s,z)}{r-s}=r+s+z-1.
$$

直接展开有

$$
\boxed{
(r-t)(s-t)=c(t,z)-c(r,s)
-(z+2t-1)l_2+(z+r+s-1)l.}
\tag{22}
$$

左端及两个差商分母都是 (8) 的旧单位，故

$$
\bigl(c(r,s),c(r,t),c(r,z),c(s,t),c(s,z),c(t,z)\bigr)=(1).
\tag{23}
$$

原 $a_i a_j$ 也是单位，所以同样支付 $L_H$ 的六个实际边系数。于是可以再用这六个明确系数开图覆盖，逐图从同一个 $L_H$ 普通解出一条活动边；不需要先付某个特定系数在整图是单位。

式 (22) 不要求 $\Psi$ 或 $z-i$ 非零，故包含所有碰撞面。它也不要求 $G_{ij}\ne0$。被解的边仍须满足自己的原物理配对、四 mean、其它节点值和完整最高式；不能把此线性消元当作任意自由 Gram 矩阵的替代。

## 6. 四原三次与同一 m³ 的完整标签

保留原活动 mean

$$
E_i=e_i-2(\mathsf Dd)_i-2d_i^2+4Fd_i,\qquad
e_i=\sum_j a_jG_{ij}^2.
\tag{24}
$$

定义完整原中心三次的行值

$$
F_i=P(G_{i,\bullet})
=d_i^3-\frac32d_ie_i+\frac12\sum_j a_jG_{ij}^3.
$$

四个真正原三次节点条件精确为

$$
\mathcal C_i=F_i+U_i^3=F_i+8m^3v_i^3.
\tag{25}
$$

因此每个 $F_i$ 在完整原商中是单位。选择图中第一个邻值 $r$ 只为固定书写，定义另外三个同点交叉式

$$
T_i=r^3F_i-v_i^3F_1\qquad(i=2,3,4).
$$

它们具有完整普通来源和反向：

$$
T_i=r^3\mathcal C_i-v_i^3\mathcal C_1,\qquad
\mathcal C_i=\frac{T_i+v_i^3\mathcal C_1}{r^3}.
\tag{26}
$$

所以四原三次精确替换为

$$
\mathcal C_1=F_1+8m^3r^3,\qquad T_2,T_3,T_4.
\tag{27}
$$

这里只除原邻值单位 $r$。若把 $m^3=-F_1/(8r^3)$ 写为恢复，仍须保同一个原 $m$、其单位及实际物理归一化；不挑三次根，也不删其它 (24)。

全部十五个原节点偏导同样保留。令
$\mathcal H_i=N_B(G_{i,\bullet})+mU_i^2$、
$Q_2=F^2-\tfrac12\tau d^2+\tfrac18\operatorname{tr}\mathsf D^2$，
及

$$
M_i=\sum_j a_j(Q_2-E_j/4)G_{ij}-\frac12E_wU_i.
$$

原普通矩展开给

$$
\mathcal B_i=3\mathcal H_i-3a_i\mathcal C_i,\qquad
\mathcal A_i=3M_i-6a_i\mathcal H_i+
(6a_i^2-3a_i(a_i-\tfrac12))\mathcal C_i.
\tag{28}
$$

与 $m=0$ 不同，$\mathcal H_i$ 中的 $mU_i^2$ 不能删。它来自
$\Lambda[(L_i+U_iX_w)^2(E+X_wW)]$ 的真实 $X_w^3$ 项。$M_i$ 的最后一项则来自
$\Lambda(X_w^3W^2)=m^2-\tau U^2/2=-E_w/2$。

零节点已有普通身份

$$
\mathcal A_w=3mQ_2-\frac34\sum_i a_iU_iE_i,\quad
\mathcal B_w=3N_B(U),\quad
\mathcal C_w=m^3-\frac32m\tau U^2+\frac12\tau U^3.
\tag{29}
$$

因此本模型没有省略任何原节点来源。式 (24)、(27)、(28) 只是可继续使用的精确接口，不预称其已联合相容或不相容。

## 7. 碰撞时物理两列不合并：完整最高式的准确余项

在 (17) 的 $z=r$ 分量上，$S=a+d$ 已由 (19) 支付。对任意活动四坐标定义

$$
Y=\frac{aX_1+dX_4}{S},\qquad \Delta=X_1-X_4,\qquad
\tau_3X=SY+bX_2+cX_3.
$$

由于 $\tau X=\tau_3X$，完整三次式准确为

$$
\boxed{
P(X)=P_{S,b,c}(Y,X_2,X_3)
+\frac{3ad}{2S}(Y-\tau_3X)\Delta^2
+\frac{ad(d-a)}{2S^2}\Delta^3.}
\tag{30}
$$

这里 $P_{S,b,c}=\tfrac12\tau_3(X-\tau_3X)^3$。式 (30) 是直接由第二、第三矩展开的普通身份；没有把原不同物理点 $u_1,u_4$ 合为一个节点。尤其 $d-a$ 或 $Y-\tau_3X$ 未被反演，零面完整保留。

令 $q_i(\zeta)=K(u_i,v_{\rm hom}(\zeta))$、
$R(\zeta)=K(w,v_{\rm hom}(\zeta))$。全部最高系数仍是

$$
P(q(\zeta))+R(\zeta)^3\equiv0.
\tag{31}
$$

将同一 $q_i$ 代入 (30) 给 (31) 的完整二元十五次运输，所有十六个系数保留。在原齐次参数图中写实际 $w=\gamma_w v_{\rm hom}(w)$，其中 $\gamma_w$ 为原单位，便有
$\gamma_w[q_1(w)-q_4(w)]=U_1-U_4=0$。这个差 polar 并不恒零：原两列不同、独立，$K$ 非退化且物理曲线张成六空间。不能因为邻值碰撞就删去 (30) 的 $\Delta^2,\Delta^3$ 项。

原 $R$ 在自身位置至少二重自零，所以 (31) 仍含真实六阶接触；无穷点用齐次式包含在内。完整第二梯度也仍保

$$
N_B(q(\zeta))+mR(\zeta)^2\equiv0,
\tag{32}
$$

不仅是 (21) 的一个点值。

## 8. 本次推进的准确范围

本篇给四邻、非零矩原分支的十二个普通开图、精确首一三次权恢复、判别式平方厚度与完整碰撞分量。再加入原 $H(w)$ 的显示六头单位理想、同一 $m^3$ 的四原三次标签和碰撞面完整最高式运输。

它覆盖全部四非零邻值及半权；没有要求活动六边全非零，没有删掉 $z-i$、$\Psi$ 或任何新未知头，没有用约化点分类替代方案等式。后续可在每个六头开图加入 (24)、(27)、其余 $\mathcal H_i$、完整 (31)、(32) 及真实五列条件，继续原物理分支。

没有执行数学程序、计算 gcd、取结果式、运行原式校验、补旧目标尾或对任何剩余图宣布空性。本分支及普通 Hilbert ISP 仍按原完成标准开放。

