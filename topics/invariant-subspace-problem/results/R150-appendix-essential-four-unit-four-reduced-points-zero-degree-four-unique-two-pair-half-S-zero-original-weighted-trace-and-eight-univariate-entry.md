# R150：唯一 2+2 半权的 S 等于零整面、完整 weighted trace 与保全部权差零面的八原一元入口

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。  
性质：完整纯证明；没有数学程序执行。

## 1. 新范围和不借用的单位

继续原四约化活动点、孤立零点四邻且 $m\ne0$ 的唯一 2+2 半权图。记

$$
a+b=c+d_{\rm wt}=\frac12,\quad A=ab,\ B=cd_{\rm wt},
\quad h=b-a,\ k=d_{\rm wt}-c.
$$

原块内权边为 $\alpha=Ax,\beta=By$。已完成的 $U=\alpha-\beta=0$ 原图排除付清 $U$；本篇取真实尺度

$$
g=U/2,\quad t=(\alpha+\beta)/U,\qquad
\alpha=g(t+1),\quad\beta=g(t-1).
\tag{1}
$$

本篇新增且仅处理完整 $S=0$ 面，其中 $S$ 是 cross 块在两中心坐标乘积上的真实系数。它不是已关闭的 $T=\alpha+\beta=0$ 图，也不重新处理 $T=S=0$ 平衡交集。

原 $A,B,A-B,\alpha,\beta,K$ 都为单位。在本面

$$
K=64g^2t^2,
$$

所以 $t$ 是单位；$t-1,t+1$ 分别来自 $\beta,\alpha$。以下记

$$
L=t^2-1,\quad X=1/A,\quad Y=1/B,\quad
r=X+Y-32,\quad d=Y-X.
\tag{2}
$$

$L,d$ 均为旧单位。$h,k,F$ 在本面尚未付款，全部零面始终保留。本篇不从已关闭的 T0 图移用其 $h,k,r$ 或 $F$ 单位。

## 2. 全部四 mean 的准确恢复

由完整 [mean 行列式单位及四次余式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-full-mean-determinant-unit-and-quartic-remainder.md)，在一般 $U$ 单位图取 $z=S/(16g)$、$\eta=4ABz^2$、$H=hkz$，其剩余原 mean 为

$$
\frac{J_{\rm mean}}{512ABg^4}
=8(t^2-\eta)^2+r(t^2-1)(t^2+\eta)
-32t(t^2-1)H.
\tag{3}
$$

(3) 只是完整原 $J_{\rm mean}$ 的准确缩放，不是新增任选的约束。现在 $S=\eta=H=0$，除已付 $t^2$ 后得到

$$
J_0=Lr+8t^2=0,\qquad r_0=-\frac{8t^2}{L}.
\tag{4}
$$

采用真实块坐标 $e=(b,-a),f_B=(d_{\rm wt},-c)$，令 cross 块为
$P+Qe+Rf_B$。除原尺度 $g$ 后，其恢复为

$$
Q/g=-4hX,\qquad R/g=4kY,
$$

$$
P/g=\frac r2-\frac d2+\frac{4t(t+2)}{t+1}.
\tag{5}
$$

在 (4) 上，置 $p=P/g$，则

$$
p_0=\frac{4t(t^2-2)}L-\frac d2,\qquad
p-p_0=\frac{J_0}{2L}
\tag{6}
$$

在前两条原恢复已施入的商内准确成立。回未取商时再加原 $P$ 恢复误差。没有反演 $h,k$。

令 $\widehat G=G/g$。其两内边和全部 cross 边为

$$
\widehat G_{AB}=(t+1)X,\quad
\widehat G_{CD}=(t-1)Y,
$$

$$
\widehat G_{A_\varepsilon B_\epsilon}
=p+\frac d2-\varepsilon hX+\epsilon kY.
\tag{7}
$$

在 (6) 上常数项为 $4t(t^2-2)/L$。所有 cross 边零面都保留。

## 3. 原型、中心矩与未取 mean 商的误差

记 $\tau Z=\sum_i a_iZ_i$、
$\widehat D=\widehat G\operatorname{diag}(a_i)$、
$\widehat{\boldsymbol d}=\widehat D1$、
$f=\tau\widehat{\boldsymbol d}/2$。完整原型始终为

$$
\widehat P(Z)=\tau Z^3/2-3\tau Z\,\tau Z^2/2+(\tau Z)^3,
$$

$$
\widehat N(Z)=\tau[(\widehat{\boldsymbol d}-f)Z^2]/2
-\tau Z\,\tau(\widehat{\boldsymbol d}Z)+f(\tau Z)^2
+\tau(Z\widehat DZ)/4.
\tag{8}
$$

四个真节点是 $p_i=\widehat P(\widehat G_{i\bullet})$、
$n_i=\widehat N(\widehat G_{i\bullet})$。原 mean 为

$$
\widehat E_i=\sum_j a_j\widehat G_{ij}^2
-2(\widehat D\widehat{\boldsymbol d})_i-2\widehat d_i^2+4f\widehat d_i.
$$

置 $\epsilon=\widehat{\boldsymbol d}-2f1$。全部行直接给

$$
f=2t+p/4,\qquad
\epsilon_A=4+2thX e,\qquad
\epsilon_B=-4+2tkY f_B.
\tag{9}
$$

这里 $\sigma_A=2(a,b)$、$\sigma_B=2(c,d_{\rm wt})$，
$\tau=(\sigma_A+\sigma_B)/2$，且
$\sigma_Ae^2=A,\sigma_Ae^3=Ah$，第二块同理。由正确权身份

$$
h^2X=(r-d)/8,\qquad k^2Y=(r+d)/8
$$

得到未施 (4)、(6) 的完整中心矩

$$
V=\tau\epsilon^2=16+t^2r/2,
$$

$$
W=\tau\epsilon^3=-6t^2d+\frac{t^3(r^2+d^2)}8.
\tag{10}
$$

以下 universal 未取商身份必须保留。记
$C_{\rm edge}=\sum_{i<j}a_i a_j\widehat G_{ij}^3$，
$J_c=\tau(\epsilon\widehat D\epsilon)$、
$J_\triangle=\operatorname{tr}\widehat D^3/6$，则

$$
\begin{aligned}
\tau(p_i-2n_i)={}&
C_{\rm edge}-16f^3-24fV-4W-3J_c-3J_\triangle\\
&+\tau[(f-\tfrac52\widehat{\boldsymbol d})\widehat E].
\end{aligned}
\tag{11}
$$

以及

$$
\tau n_i=3fV+W+\frac32J_\triangle
+\frac12\tau[(\widehat{\boldsymbol d}-f)\widehat E].
\tag{12}
$$

这些式子由完整 (8) 展开，不把依赖 mean 的等式标成自由原恒等式。

## 4. 全部三角和 edge cube

为保完整算子来源，第一块内部作用是

$$
\widehat D_{AA}(x_0+x_1e)
=(t+1)\{(4x_0+2hx_1)+(2hXx_0-4x_1)e\},
$$

第二块把 $t+1,h,X,e$ 换为 $t-1,k,Y,f_B$。cross 部分是 (5) 中的完整 $P,Q,R$，没有删去第四点贡献。

对 (9) 完整二次配对给

$$
J_c=64t-8p+(8t-2t^3)r-2t^2d.
\tag{13}
$$

具体，两个内部块贡献
$64t+(4t-2t^3)r-2t^2d$，cross 块贡献 $-8p+4tr$。

四个实际活动三角的加总则为

$$
J_\triangle=tp^2+4d+\frac p2(-r+td).
\tag{14}
$$

例如，固定第二块节点后，第一块两条 cross 边乘积的 weighted 和为

$$
\frac12(p^2+BR^2+hQp-AQ^2);
$$

交换两块后乘内边 $t-1$，合并恰为 (14)。所以所有三角边即使为零仍完整包含。

两内部 edge cube 之和为

$$
(t+1)^3X^2+(t-1)^3Y^2
=\frac{t(t^2+3)}2[(r+32)^2+d^2]
-(3t^2+1)(r+32)d.
$$

四 cross 的立方真实 weighted 和为

$$
p^3/4+3pr+rd,
$$

因为 $AQ^2+BR^2=4r$、
$AhQ^3+BkR^3=4rd$。于是完整

$$
\begin{aligned}
C_{\rm edge}={}&\frac{p^3}4+3pr+rd\\
&+\frac{t(t^2+3)}2[(r+32)^2+d^2]
-(3t^2+1)(r+32)d.
\end{aligned}
\tag{15}
$$

(10)、(13)–(15) 都在原恢复 (5) 内的普通参数恒等式中成立，还未施 $J_0=0$。

## 5. 新完整 weighted trace 是线性 d 条件

现在按 (4)、(6) 代入 $r=r_0,p=p_0$。记 $a_2=t^2-2$；这里 $a_2$ 不是原权，也暂未当单位。得到

$$
f=\frac{t(3t^2-4)}L-\frac d8,\qquad
V=-\frac{4a_2^2}L,
$$

$$
J_c=J_\triangle=2a_2\left(\frac{8t^3}L-d\right).
\tag{16}
$$

将 (10)、(15)、(16) 放入 (11)，所有 $d^2,d^3$ 项精确抵消，完整结果为

$$
\boxed{\quad
\tau(p_i-2n_i)=8\left(\frac{4t^5}L-d\right)
\quad}
\tag{17}
$$

在四原 mean 商中。为使这一相消可直接复核，消掉 $p^3$ 后、再施 $J_c=J_\triangle$ 的未整理式为

$$
\begin{aligned}
\Psi={}&\frac{3t}{2}(r^2+d^2)
+8t(t^2+12)r+384t(t^2+2)\\
&+d(-3t^2r-72t^2-56)\\
&+p[-3(t^2-2)r-48(t^2+2)-3td]-12tp^2.
\end{aligned}
\tag{18}
$$

在 $r_0,p_0$ 处，$d$ 系数恰为 $-8$，常数恰为 $32t^5/L$。没有利用 $h$ 或 $k$ 的逆。

**原标签。** 令 $C'_i=p_i+u_i^3,H'_i=n_i+Mu_i^2$，
$M=m/g,u_i=U_i/g$，原 $M=\tau u$。准确的节点/零点关系是

$$
\tau(p_i-2n_i)=\tau C'_i-2\tau H'_i-2P'_w-ME'_w.
\tag{19}
$$

联 (11)，新条件

$$
D_0=d-\frac{4t^5}L=0
\tag{20}
$$

是上述全部真节点、$E_w,P_w$ 与四 mean 的普通组合。

所有代换误差也可明列，不用根理想。令 $\Psi_{\rm raw}$ 表示 (11) 第一行，用 (9)–(15) 定义的实际多项式；则

$$
\Psi_{\rm raw}(r,p)-\Psi_{\rm raw}(r_0,p_0)
=(r-r_0)Q_r+(p-p_0)Q_p,
\tag{21}
$$

其中 $Q_r,Q_p$ 按依次替换的有限幂差定义。它们仅含已付 $L,t+1$ 的分母。(4)、(6) 分别给
$r-r_0=J_0/L$ 与 $p-p_0=J_0/(2L)$；更早的 $P,Q,R$ 恢复差各是原 mean 组合。再保 (11) 的显示 $\widehat E$ 项，(19)–(21) 就是未取商普通运输，不只是零点上的数值验证。

## 6. 全部剩余权只有 t 与两块完整平方根

施 (20) 后，完整参数变成

$$
d=\frac{4t^5}L,\qquad r=-\frac{8t^2}L,
$$

$$
X=-\frac{2C_X}L,\quad
Y=\frac{2C_Y}L,\qquad
C_X=t^5-6t^2+8,\quad C_Y=t^5+6t^2-8.
\tag{22}
$$

$C_X,C_Y$ 都由原 $X,Y,L$ 付款。全部 cross 边仍是

$$
\widehat G_{A_\varepsilon B_\epsilon}
=\frac{4t(t^2-2)}L-\varepsilon hX+\epsilon kY.
\tag{23}
$$

没有反演其中任何一项。两权差满足

$$
h^2=\frac14+\frac{2L}{C_X},\qquad
k^2=\frac14-\frac{2L}{C_Y}.
\tag{24}
$$

这是

$$
\mathscr B=
\mathbb Q[t,(tLC_XC_Y)^{-1}][h,k]/(q_h,q_k)
\tag{25}
$$

上的真正自由四元环境，基为 $1,h,k,hk$。两个二次首一式互不依赖对方变量；全部根、重根和幂零都保留。特别，(24) 可以为零，不能因为它们在一个泛点非零就付 $h,k$。

完整 $\tau n_i$ 还给新的原单位。由 (12)、(16)、(20)，

$$
f=-\frac{t(t^2-2)(t^2-4)}{2L},\quad
V=-\frac{4(t^2-2)^2}L,
$$

$$
W=\frac{2t^7(t^2-2)^2(t^2+4)}{L^2},\quad
J_\triangle=-\frac{8t^3(t^2-2)^2}L.
$$

所以

$$
\boxed{\quad
T_N=\tau n_i=
\frac{2t(t^2-2)^2Q_4(t^2)}{L^2},\quad
Q_4(x)=x^4+4x^3-3x^2-12x+24.
\quad}
\tag{26}
$$

回原时 (12) 保完整 mean 误差，(21) 再作 $d-d_0$ 的有限差商。由于
$T_N+2M^3=\tau H'-ME'_w$ 且 $M$ 是原单位，(26) 付清
$t^2-2$ 与 $Q_4(t^2)$，含全部平方厚度。

它**没有**支付 $t^2-4$ 或 $F$。也不支付 $h,k$：实际上

$$
h^2k^2=\frac{t^4(4-t^6)}{4L^2XY},
\tag{27}
$$

其中 $4-t^6$ 的整个零面仍保。

## 7. 全部原节点与零点的正乘八标量

在整个 (25) 直接用 (7)、(8) 形成四真 $p_i,n_i$，并定义
$S_i=2n_i^3-T_Np_i^2$。它们的原标签仍是

$$
S_i=2H'_i(n_i^2-Mu_i^2n_i+M^2u_i^4)
-(\tau H'-ME'_w)u_i^6-T_NC'_i(p_i-u_i^3).
\tag{28}
$$

前四个固定一元来源取

$$
F_{A,0}=(S_A+S_B)/2,\qquad
F_{A,1}=h(S_A-S_B)/2,
$$

$$
F_{B,0}=(S_C+S_D)/2,\qquad
F_{B,1}=k(S_C-S_D)/2.
\tag{29}
$$

所有四式都属于纯 $\mathbb Q[t]$ 的已付分母局部化：反 $h$ 只交换 $A,B$，反 $k$ 只交换 $C,D$；首一短除保全部常数项。这一提取只正乘 $h,k$，绝不除它们。

必须准确区分：四个 (29) 是四条 $S_i$ 的完整**必要原组合**；在 $h=0$ 或 $k=0$ 的幂零环境里，它们不必与四条 $S_i$ 生成同一理想。本篇不作这一错误等价。若 (29) 与后四式共同返回单位，它仍然是整个原图的合法排除；否则所有未排幂零分量保留。

后四式采用同一个真比例并仅正乘：

$$
L_N=\prod_i2n_i,\quad D_i=\prod_{j\ne i}2n_j,\quad V_i=p_iD_i,
$$

$$
F_{M,j}=\tau V_i^j-L_N^j/2\quad(j=1,2,3),\qquad
F_N=\widehat N(V).
\tag{30}
$$

$L_N$、四个 (30) 与 $\prod_i p_i$ 均是纯 $t$ 量。$F_N$ 不除任何额外头；它是整个原 $N$。

其普通来源为

$$
2n_iV_i=L_Np_i,\qquad
2MV_i-L_Nu_i=2D_i(MC'_i-u_iH'_i),
$$

$$
\begin{aligned}
(2M)^jF_{M,j}={}&
\sum_i a_i(2MV_i-L_Nu_i)
\sum_{\ell=0}^{j-1}(2MV_i)^{j-1-\ell}(L_Nu_i)^\ell\\
&+L_N^j(\tau u^j-2^{j-1}M^j),
\end{aligned}
$$

$$
(2M)^2F_N=L_N^2N'_w+
\mathcal B_N(2MV-L_Nu,2MV+L_Nu).
\tag{31}
$$

$j=1$ 的尾是原 $m=\tau U$ 定义，$j=2$ 是 $E_w$，$j=3$ 是 $2P_w+3mE_w$。$N_w$ 是完整原 $H$ 在真实零点的取值；所有矩与 $N$ 使用同一四个 $V_i/L_N$，不各选一个根。

## 8. 固定新入口与当前准确边界

(29)、(30) 按

$$
F_{A,0},F_{A,1},F_{B,0},F_{B,1},
F_{M,1},F_{M,2},F_{M,3},F_N
$$

给完整新八个一元必要原来源。可以先在真 free4 中形成全部来源及实际普通短除商，再在 $\mathbb Q[t]$ 做一次固定顺序联合 Bézout；只准使用实际旧单位支撑
$t,L,C_X,C_Y,T_N,L_N,\prod_i p_i$ 的分子。

所有实际分母只支撑在 $LC_XC_Y$；不倒 $h,k,4-t^6,F$、cross 边或未知范数。源码与完整首次输入另行冻结，由 root 登记后唯一执行；本篇不执行、不预报 gcd 或图空。

现在完成的是整个 $S=0$ 图的真 trace 线性恢复、全部原分母付款与保两块平方根/零头/厚度的八式入口。一般 $S\ne0$ 仍开放，未把前述新入口等同于完整 ISP 的解决。
