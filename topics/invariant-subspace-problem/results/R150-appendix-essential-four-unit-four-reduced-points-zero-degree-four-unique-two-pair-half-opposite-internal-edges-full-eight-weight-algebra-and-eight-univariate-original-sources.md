# R150：唯一 2+2 半权反向块内权边的完整八元权代数、同点四节点与八个一元原来源

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。  
性质：完整纯证明；本篇没有执行数学程序，也不预报下述八式的联合 gcd。

## 1. 原图及新目标

沿用 [反向块内权边的完整 weighted trace 与二次曲线](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-opposite-internal-edges-original-weighted-trace-and-quadratic-curve.md)。本篇只处理

$$
a+b=c+d_{\rm wt}=\frac12,\qquad
A=ab,\quad B=cd_{\rm wt},\quad
h=b-a,\quad k=d_{\rm wt}-c,
$$

$$
\alpha=Ax=g,\qquad \beta=By=-g,\qquad g\in R^\times.
\tag{1}
$$

即 $T=\alpha+\beta=0$。它与已独立关闭的 $U=\alpha-\beta=0$ 图不同；也不重复更早的 $T=S=0$ 平衡图。

此前完整原 mean 与 weighted 节点 trace 已付清

$$
r,\ d,\ h,\ k,\ z,\ X,\ Y,\ r-32,\ r+16,\ U_r=r^3+2048
\tag{2}
$$

及原 $g,m$、四个非零 $U_i$、活动权的单位。其中

$$
d^2=\frac{r^5}{U_r},\quad
X=\frac{r+32-d}{2},\quad Y=\frac{r+32+d}{2},
\quad H=\frac dr,\quad z=\frac S{16g}.
\tag{3}
$$

$d$ 在本篇仅是 $Y-X$，不是第四个活动权 $d_{\rm wt}$。所有新的同点节点值继续使用原 $P,N$，不以几何上任择的函数代替。

本篇把整个 (3)，包括两个 $d$ 根与两个块的全部权根，写成真自由八元环境；再给出八个仅依赖 $r$ 的必要原式。其普通来源覆盖四节点、同一个零点的三个矩与完整 $N_w$。没有反演任何新节点差、cross 边、未知范数或待算一元多项式。

## 2. 四次 W 与完整首一三角环境

置

$$
W_4=r^4+16r^3+32r^2+2048r+32768.
$$

由 (3) 普通展开，

$$
XY=\frac{(r+32)^2-d^2}{4}=\frac{16W_4}{U_r}.
\tag{4}
$$

因而 $W_4$ 是原单位。注意正确的权差平方是

$$
h^2=\frac14-\frac4X,\qquad
k^2=\frac14-\frac4Y.
\tag{5}
$$

系数 $4$ 必须保留。由 (4)–(5) 得

$$
h^2k^2
=\frac{(X-16)(Y-16)}{16XY}
=\frac{2r^2}{W_4}.
\tag{6}
$$

于是可取

$$
z=\frac{dW_4}{2r^3}\,hk.
\tag{7}
$$

它同时满足 $hkz=d/r$ 与 $z^2=XYr/32$。这不是独立挑选 $z$ 的一个平方根，而是保留此前 $hkz=H$ 的原相关关系。

令

$$
R_0=\mathbb Q[r,(rU_rW_4)^{-1}].
$$

在 $R_0$ 上设

$$
q_d=d^2-\frac{r^5}{U_r},\qquad
q_h=h^2-\frac14+\frac{4Y}{XY},\qquad
q_k=k^2-\frac14+\frac{4X}{XY}.
\tag{8}
$$

其中 $1/(XY)=U_r/(16W_4)$，所以三个式子的全部系数确在已声明的环中。依次以 $q_k,q_h,q_d$ 首一短除，得到真正自由八元代数

$$
\mathscr A=R_0[d,h,k]/(q_d,q_h,q_k),\qquad
\mathcal B=\{1,d,h,dh,k,dk,hk,dhk\}.
\tag{9}
$$

所有 $d,h,k$ 都有显式旧单位逆：

$$
d^{-1}=\frac{U_r}{r^5}d,\qquad
h^{-1}=\frac{W_4}{2r^2}\,h k^2,\qquad
k^{-1}=\frac{W_4}{2r^2}\,k h^2.
\tag{10}
$$

因此没有使用任一未知元素的范数作为新分母。即使之后 $r$ 落在带重数的常数域，首一三角短除与 (10) 仍成立。

$q_h,q_k$ 清分母后只是原 $a+b=c+d_{\rm wt}=1/2$ 与 $ab=A,cd_{\rm wt}=B$ 的定义。$q_d$ 的原来源由前稿完整普通身份给出：

$$
U_r d^2-r^5=-2048(rH-d)(rH+d).
\tag{11}
$$

其中 $rH-d$ 是原 weighted 节点 trace 及四 mean 的普通组合。反向替换 $H=d/r$ 也只用该原式及已付 $r$。所以 (8) 不是向原图无来源地添加三条条件。

## 3. 四个真实节点，全部 cross 边仍保留

在 $\mathscr A$ 内恢复

$$
a=\frac14-\frac h2,\quad b=\frac14+\frac h2,\quad
c=\frac14-\frac k2,\quad d_{\rm wt}=\frac14+\frac k2.
\tag{12}
$$

它们的积分别为 $1/X,1/Y$，且四权都是单位。令 $\widehat G=G/g$；其零对角、两内边和四 cross 边为

$$
\widehat G_{AB}=X,\quad \widehat G_{CD}=-Y,
$$

$$
\widehat G_{A_\varepsilon B_\epsilon}
=4H+\varepsilon hX-\epsilon kY+\varepsilon\epsilon z,
\qquad \varepsilon,\epsilon\in\{+1,-1\}.
\tag{13}
$$

这里 $A_+=A,A_-=B,B_+=C,B_-=D$。不反演 (13) 的任何 cross 边。

记 $\tau Z=\sum_i a_iZ_i$、$\widehat D=\widehat G\,\mathrm{diag}(a_i)$、
$\widehat{\boldsymbol d}=\widehat D\mathbf1$、
$f=\tfrac12\tau\widehat{\boldsymbol d}$。全部原型是

$$
\widehat P(Z)=\frac12\tau Z^3-\frac32\tau Z\,\tau Z^2+(\tau Z)^3,
$$

$$
\widehat N(Z)=\frac12\tau[(\widehat{\boldsymbol d}-f)Z^2]
-\tau Z\,\tau(\widehat{\boldsymbol d}Z)+f(\tau Z)^2
+\frac14\tau(Z\widehat D Z).
\tag{14}
$$

对四条真实 row 逐一取

$$
p_i=\widehat P(\widehat G_{i\bullet})=P_i/g^3,\qquad
n_i=\widehat N(\widehat G_{i\bullet})=N_i/g^3,\qquad
T_N=\tau n_i.
\tag{15}
$$

完整 mean 已由前稿的原恢复与 (8) 施入；直接逐行计算可同样返回四个

$$
\widehat E_i
=\sum_j a_j\widehat G_{ij}^2
-2(\widehat D\widehat{\boldsymbol d})_i
-2\widehat d_i^2+4f\widehat d_i=0.
\tag{16}
$$

本篇后续任何节点都按 (13)–(15) 定义，不把普通 singleton row 平方替换到一个 dual 节点；当前四节点都是原约化 singleton。

前稿还有

$$
T_N=\frac{3H(r-32)(r+16)^2}{128}\in\mathscr A^\times.
\tag{17}
$$

它来自 $\tau N_i+2m^3=\tau H_i-mE_w$，不是额外单位假设。

## 4. 四条同尺度节点条件及四个一元来源

置

$$
S_i=2n_i^3-T_Np_i^2.
\tag{18}
$$

为写出完整原标签，设 $M=m/g,u_i=U_i/g$，并以撇号表示原量按其次数除 $g$。于是

$$
C'_i=p_i+u_i^3,\quad H'_i=n_i+Mu_i^2,\quad
E'_w=\tau u_i^2-2M^2.
$$

逐式立方差给出未取商的普通恒等式

$$
\begin{aligned}
S_i={}&2H'_i(n_i^2-Mu_i^2n_i+M^2u_i^4)\\
&-(\tau H'_j-ME'_w)u_i^6
-T_NC'_i(p_i-u_i^3).
\end{aligned}
\tag{19}
$$

因此四个 $S_i$ 均有原节点与零点 mean 的完整来源。

令 $\iota_h$ 反 $h$、同时按 (7) 反 $z$；它准确交换 $A,B$。$\iota_k$ 同理交换 $C,D$。第三个作用

$$
\jmath:(d,h,k)\longmapsto(-d,k,h)
\tag{20}
$$

交换两块，并把整个 $\widehat G$ 变为负的节点置换。由于 (14) 在 $\widehat G$ 的同尺度变化下均为三次，
$\jmath(p_A)=-p_C,\jmath(n_A)=-n_C,\jmath(T_N)=-T_N$。

所以存在唯一 $C_e,C_o,O_e,O_o\in R_0$ 使

$$
\begin{aligned}
S_A&=C_e+dC_o+h(O_e+dO_o),\\
S_B&=C_e+dC_o-h(O_e+dO_o),\\
S_C&=-C_e+dC_o-k(O_e-dO_o),\\
S_D&=-C_e+dC_o+k(O_e-dO_o).
\end{aligned}
\tag{21}
$$

其正向普通组合明确为

$$
C_e=\frac{S_A+S_B-S_C-S_D}{4},\qquad
C_o=\frac{S_A+S_B+S_C+S_D}{4d},
$$

$$
O_e=\frac{(S_A-S_B)/h-(S_C-S_D)/k}{4},\qquad
O_o=\frac{(S_A-S_B)/h+(S_C-S_D)/k}{4d}.
\tag{22}
$$

所有逆均已在 (10) 显式给出。由 (21)–(22)，四个一元量与全部四条 $S_i$ 在 $\mathscr A$ 中生成相同理想，包含全部重数；绝不是只保一个 $d$ 嵌入或一个节点。

## 5. 同一个 v=P/(2N)：正乘保留三个零点矩

四个 $p_i,n_i$ 在原图均为单位：它们分别是 $-u_i^3$ 与 $-Mu_i^2$ 的像。定义纯正乘式

$$
L=\prod_i(2n_i),\qquad
D_i=\prod_{j\ne i}(2n_j),\qquad
V_i=p_iD_i.
\tag{23}
$$

没有在定义 (23) 时反演任何 $n_i$。准确恒等式是

$$
2n_iV_i=Lp_i,\qquad
2MV_i-Lu_i=2D_i(MC'_i-u_iH'_i).
\tag{24}
$$

故在原单位图中同一个 $\upsilon_i=V_i/L$ 等于 $u_i/(2M)$。

定义

$$
M_j=\tau V_i^j-\frac{L^j}{2},\qquad j=1,2,3.
\tag{25}
$$

由 (20) 及两块内交换，$L,M_1,M_2,M_3$ 都在 $R_0$ 中。这里三个矩用完全相同的四个 $V_i/L$；不能各自换根。

为显示未取商来源，记 $\epsilon_i=2MV_i-Lu_i$。则

$$
\begin{aligned}
(2M)^jM_j={}&
\sum_i a_i\epsilon_i
\sum_{\ell=0}^{j-1}(2MV_i)^{j-1-\ell}(Lu_i)^\ell\\
&+L^j\left(\tau u_i^j-2^{j-1}M^j\right).
\end{aligned}
\tag{26}
$$

$j=1$ 最后一项是原定义 $\tau u=M$；$j=2$ 是 $E'_w$；$j=3$ 是

$$
\tau u^3-4M^3=2P'_w+3ME'_w.
\tag{27}
$$

联 (24)，三条都有完整 $C_i,H_i,E_w,P_w$ 及原 $m=\tau U$ 标签，不是仅由 $P_i/N_i$ 的数值相等得到。

## 6. 完整 N_w 的第八个一元来源

取完整 (14)，定义

$$
Z=\widehat N(V_A,V_B,V_C,V_D).
$$

它在两个块内交换下不变，在 (20) 下取负。因此

$$
Z_0=Z/d\in R_0.
\tag{28}
$$

$d^{-1}$ 已由 (10) 给出，所取是完整 $N$，没有只取某个头或某个节点极化片段。

令 $\mathcal B_N$ 是 $\widehat N$ 的对称双线性型，即
$\mathcal B_N(X,X)=\widehat N(X)$。利用 (24)，有准确普通身份

$$
(2M)^2dZ_0
=L^2N'_w+\mathcal B_N(\epsilon,2MV+Lu).
\tag{29}
$$

这里 $N'_w=N(U)/g^3$ 是全部原 $H$ 对真正孤立零点取值所得必要式。全 (29) 只正乘；$M,d$ 的单位仅用于理想等价与最后的局部化。

于是本篇固定八个一元原来源为

$$
\boxed{\quad C_e,\ C_o,\ O_e,\ O_o,\ M_1,\ M_2,\ M_3,\ Z_0.\quad}
\tag{30}
$$

## 7. 真支撑、全部厚度与反向原模型

令

$$
P_{\rm all}=\prod_i p_i.
$$

它与 $L$ 一样属于 $R_0$。原图中 $L,P_{\rm all}$ 都是单位。可事前固定纯一元原单位支撑

$$
W_{\rm old}
=\operatorname{num}\!\left(
r\,U_r\,W_4\,(r-32)(r+16)\,L\,P_{\rm all}
\right),
\tag{31}
$$

或取这些实际分子的乘积；两种规范只差已付分母与非零有理常数。实现必须固定其中一种，不能临时把未知多项式添入支撑。

所有 (30) 的实际分母只支撑于 $rU_rW_4$。原因是 (8)–(15)、(18)、(22)–(23)、(25)、(28) 的每一次除法都已明确列出；没有把 $L^{-1}$ 放进八式的定义。特别，原节点同值、异块值碰撞以及任意 cross 边零面均保留。

在 $\mathscr A[W_{\rm old}^{-1}]$ 中，(30) 与完整四个 $S_i$、同一点的三矩及 $N(\upsilon)=0$ 理想等价。更具体地，添整个首一三次尺度环境

$$
M^3=-T_N/2
\tag{32}
$$

并取 $u_i=2MV_i/L$，则 (18) 给 $H'_i=C'_i=0$；(25) 给原 $m=\tau U,E_w,P_w$；(28) 给 $N_w=0$。所有 $u_i,M$ 都是单位。这段是所选 Gram/节点/零点条件的反向恢复，不声称一个抽象 Gram 点必对应完整原 physical 五次曲线，也不把一个 $H$ 取值等同于全部十一系数。

## 8. 可固定的唯一一元首试，尚未执行

本篇允许以下明确的新完整目标，而无需泛域 pilot：

1. 在 (9) 中先形成全部四真 row、四 mean、全部 $p_i,n_i$ 以及 (30) 八式。
2. 对每一次首一乘法保 (8) 的普通商。固定八元基的 64 个乘积有完整普通余式，所有后续乘法以其双线性组合构成有限普通回返 DAG。
3. 取八式的实际分子 $F_i(r)$ 和分母 $D_i(r)$，先返 $D_i\mathcal F_i=F_i$，并返 (21)–(29) 的全部来源。
4. 此后才按 (30) 的固定顺序，在 $\mathbb Q[r]$ 做完整 extended gcd。若 $g=1$，目标为 $1$；若 $\deg g>0$，唯一正目标为 $W_{\rm old}^{\deg g}$。每一步除法和八个普通乘子均须乘回。
5. 若 $g=0$ 或正目标不可整除，保留完整未付 gcd 及其原重数，不变顺序、算法或目标。若目标返回，最后正乘各实际 $D_i$，经普通 DAG 与 (19)、(26)、(29)、(11) 回全部原来源。

这是全一元普通证书，不存在被泛 $\mathbb Q(r)$ 遗漏的有限 $r$ 零面；(31) 中原已付单位之外的每个 $r$ 根和全部厚度都由同一证书保留。它也无需挑选 $d,h,k$ 根或对不同共轭分别猜测结论。若有未付根，整个对应八元权代数仍保留。

本篇尚未运行上述目标；没有宣称八式已互素或整个 $T=0$ 图已关闭。
