# R150：唯一 2+2 半权单块等权整面、完整一参数四元原模型与八个正乘原来源

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。  
性质：完整纯证明；没有数学程序执行。

> **发表时序。** 本稿及其固定首次源码在 S0 返回前冻结。3866 已闭 S0 并支付 S/z/η；以下仍保原来允许 z=0 的扩大模型，源码及八原来源不据此修改，因而覆盖更大的输入。文中未付或尚待的时态均按该冻结时点理解。

## 1. 范围与已付单位

继续唯一 2+2 半权、四活动约化点与孤立零点四邻的原图。用[一般 weighted trace 模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-general-weighted-trace-and-reciprocal-quadratic-model.md)及[完整 N 节点迹付款](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-general-N-trace-and-center-moment-units.md)的记号：

$$
a+b=c+d_{\rm wt}=\frac12,\quad A=ab,\ B=cd_{\rm wt},\quad
h=b-a,\ k=d_{\rm wt}-c,
$$

$$
g=(\alpha-\beta)/2,\quad t=(\alpha+\beta)/(\alpha-\beta),\quad
x=t^2,\ L=x-1,\ D=x-\eta,\quad n=D-2.
$$

本篇新增且仅施

$$
h=0,\qquad a=b=\frac14,\qquad X=1/A=16.
\tag{1}
$$

这是单块等权面，不是旧的某个活动权等于 $1/2$ 的单点半权面；也不要求另一块等权。它不重做 U0、T0、S0 或已闭的两等对可约族。

原 $g,t,L,D,n,X,Y,d=Y-X$、$m$ 及所有非零邻值 $U_i$ 都已付。$z=S/(16g)$ 仍可为零，本篇不反演它，也不借 S0 尚待首次运算的结果。

## 2. 原 mean 与节点 trace 给准确一参数恢复

在 (1) 上，$r=X+Y-32=Y-16=d$、$H=hkz=0$。一般剩余原 mean 是

$$
J=8D^2+L(x+\eta)r=0.
\tag{2}
$$

因 $D,L,r$ 为旧单位，(2) 普通支付 $x+\eta$，并给

$$
r=-\frac{8D^2}{L(x+\eta)}.
\tag{3}
$$

一般完整 weighted 节点 trace 为

$$
\mathcal T=\frac{2D^2}{t}
\left(r+\frac{8(3x+\eta)}L\right)-8d.
$$

用 (3) 代入、保 $r$ 的线性差商后，准确成为

$$
\mathcal T=
\frac{32D^2}{L(x+\eta)}
\{t(x+3\eta)+2\}.
\tag{4}
$$

所有显示前因子都是原单位。因此新一参数恢复为

$$
\eta=-\frac{t^3+2}{3t},\qquad
D=\frac{2(2t^3+1)}{3t},\qquad
x+\eta=\frac{2(t^3-1)}{3t}.
\tag{5}
$$

(4) 的原标签是前稿显示的四 mean、四真 $C_i,H_i$ 及 $E_w,P_w$；没有把参数偏导添为必要条件。

记

$$
C_0=t^3-1,\quad C_1=2t^3+1,\quad
W_6=t^6+3t^4+7t^3-3t+1,\quad
C_2=2t^2+2t-1.
$$

则

$$
r=d=-\frac{16C_1^2}{3tLC_0},\qquad
Y=-\frac{16W_6}{3tLC_0},\qquad
B=-\frac{3tLC_0}{16W_6}.
\tag{6}
$$

旧 $D,x+\eta,Y,n$ 分别支付 $C_1,C_0,W_6,C_2$，其中

$$
n=\frac{2(t-1)C_2}{3t}.
\tag{7}
$$

原 $t,L$ 已单位。没有支付 $t^3+2$、$2t+1$ 或任何 cross 边。

## 3. 完整权根与真实四元环境

权差及 cross 中心系数满足

$$
k^2=\frac14-\frac4Y=\frac{r}{4Y}
=\frac{C_1^2}{4W_6},\qquad
z^2=4\eta Y.
\tag{8}
$$

所以 $k$ 由旧 $r,Y$ 单位支付；$z$ 没有付款。第二式保 $t^3+2=0$ 处的全部平方厚度。

在

$$
R_0=\mathbb Q[t,(tLC_0C_1W_6)^{-1}]
$$

上定义

$$
q_k=k^2-\frac{C_1^2}{4W_6},\qquad
q_z=z^2-4\eta Y.
\tag{9}
$$

这是完整真自由四元环境

$$
\mathscr B=R_0[k,z]/(q_k,q_z),\qquad
(1,k,z,kz).
\tag{10}
$$

两式互不依赖对方变量，所有四根、重根及幂零均保留。其它原物理单位的实际像另行局部化，不能以未知范数替代其付款。

反向恢复权为

$$
(a,b,c,d_{\rm wt})
=(1/4,1/4,1/4-k/2,1/4+k/2).
\tag{11}
$$

## 4. 完整 G 和四个真节点

定义

$$
\ell=\frac{C_0}{C_1},\qquad
p=\frac{(t-1)^2(2t+1)}{C_1},
$$

$$
\mathcal P=\frac{8(t^3+3t^2-1)}{3t(t+1)},\quad
\mathcal Q=-8p\,kz,\quad
\mathcal R=4\ell kY,\quad
\mathcal S=16z.
\tag{12}
$$

归一 Gram 的两内边是

$$
\widehat G_{AB}=16(t+1),\qquad
\widehat G_{CD}=(t-1)Y,
\tag{13}
$$

全部四 cross 边是

$$
\widehat G_{ij}
=\mathcal P+\mathcal Q(e_A)_i+
\mathcal R(e_B)_j+\mathcal S(e_A)_i(e_B)_j,
$$

$$
e_A=(1/4,-1/4),\qquad
e_B=(d_{\rm wt},-c).
\tag{14}
$$

取零对角、对称补全即为完整 $\widehat G=G/g$。没有把任何 cross 边强制为零或单位。

由一般原 mean 恢复及 (2)–(5)，四个真 mean 全部为零。反向上 (9)、(11)–(14) 给 (1)、原 mean 及 (4)，所以这是其同点原局部化模型，不是只在某个抽象 Gram 泛点成立。

令 $\widehat D=\widehat G\operatorname{diag}(a_i)$、
$\boldsymbol d=\widehat D1$、$f=\tau\boldsymbol d/2$。原多项式始终为

$$
\widehat P(Z)=\tau Z^3/2-3\tau Z\,\tau Z^2/2+(\tau Z)^3,
$$

$$
\widehat N(Z)=
\tau[(\boldsymbol d-f)Z^2]/2-\tau Z\,\tau(\boldsymbol dZ)
+f(\tau Z)^2+\tau(Z\widehat DZ)/4.
\tag{15}
$$

定义四个完整真值

$$
p_i=\widehat P(\widehat G_{i\bullet}),\qquad
n_i=\widehat N(\widehat G_{i\bullet}),\qquad
T_N=\tau n_i.
\tag{16}
$$

由原 $C'_i=p_i+u_i^3$、$H'_i=n_i+Mu_i^2$，
$M=m/g$、$u_i=U_i/g$ 及 $M=\tau u$，

$$
T_N+2M^3=\tau H'_i-ME'_w.
\tag{17}
$$

所以 $T_N,\prod_i p_i,\prod_i 2n_i$ 都是原单位的实际像。

在本面还有方便的低式：

$$
\rho=-\frac{x+\eta}{2}=-\frac{C_0}{3t},\qquad
f=\frac{n(2t+1)}L.
\tag{18}
$$

(18) 不支付 $F$；其零面是整个 $2t+1=0$。

## 5. 四个同 m 三次条件的必要正乘标量

令

$$
S_i=2n_i^3-T_Np_i^2.
$$

其普通来源为

$$
\begin{aligned}
S_i={}&
2H'_i(n_i^2-Mu_i^2n_i+M^2u_i^4)
-(\tau H'-ME'_w)u_i^6\\
&-T_NC'_i(p_i-u_i^3).
\end{aligned}
\tag{19}
$$

在 (10) 内取四个固定标量

$$
F_{A0}=(S_A+S_B)/2,\qquad
F_{A1}=kz(S_A-S_B)/2,
$$

$$
F_{B0}=(S_C+S_D)/2,\qquad
F_{B1}=k(S_C-S_D)/2.
\tag{20}
$$

这四式的非基坐标全部为零。其精确理由是：

- 交换 A、B 时，$z\mapsto-z$、$k$ 不变，$S_A,S_B$ 互换；
- 交换 C、D 时，$(k,z)\mapsto(-k,-z)$，$S_C,S_D$ 互换；
- 两个变换生成 (10) 的完整符号作用，不变元素恰属于 $R_0$。

第一奇式必须乘 $kz$，不能误用仅乘 $z$。所有乘法均为正乘，所以 $z=0$ 及其幂零完全保留。这里明确只称 (20) 是必要原条件：不以 $1/z$ 反向恢复全部 $S_i$，不宣称与四 $S_i$ 的理想相等。

## 6. 同一个零点的四个完整正乘条件

置

$$
L_N=\prod_i 2n_i,\qquad D_i=\prod_{j\ne i}2n_j,\qquad
V_i=p_iD_i.
\tag{21}
$$

不除任何节点值便有 $2n_iV_i=L_Np_i$。原完整误差为

$$
\varepsilon_i=2MV_i-L_Nu_i
=2D_i(MC'_i-u_iH'_i).
\tag{22}
$$

固定再取

$$
M_j=\tau V^j-L_N^j/2\quad(j=1,2,3),\qquad
N_0=\widehat N(V).
\tag{23}
$$

它们同样在 (10) 的基环中，且使用同一个实际 $V$，不是逐项选根。

每个矩的普通来源是

$$
\begin{aligned}
(2M)^jM_j={}&
\sum_i a_i\varepsilon_i
\sum_{\ell=0}^{j-1}(2MV_i)^{j-1-\ell}(L_Nu_i)^\ell\\
&+L_N^j[\tau u^j-2^{j-1}M^j].
\end{aligned}
\tag{24}
$$

最后括号在 $j=1$ 为原定义，在 $j=2$ 为 $E'_w$，在 $j=3$ 为 $2P'_w+3ME'_w$。

若 $B_N$ 表示 (15) 的对称双线性极化，二次式给

$$
(2M)^2N_0
=L_N^2\widehat N(u)
+B_N(\varepsilon,2MV+L_Nu).
\tag{25}
$$

所以四式 (23) 完整来自 $C'_i,H'_i,E'_w,P'_w,N'_w$ 和原定义。没有倒 $\varepsilon_i$、$z$、节点差或任何未知头。

## 7. 固定一元入口与全部 ordinary 回返

新固定八式顺序为

$$
F_{A0},F_{A1},F_{B0},F_{B1},M_1,M_2,M_3,N_0.
\tag{26}
$$

全部八式先在 (10) 形成，再清各自真实分母。分母的支持只来自已付 $t,L,C_0,C_1,W_6$；实际分母须逐一普通乘回，不能预设一个过大的未知分母。

可固定完整 $\mathbb Q[t]$ extended gcd 的唯一输入 (26)。若联合 gcd 为常数，完整八原分子返回 1。若非恒，唯一预定正目标为 $W_{\rm old}^{\deg g}$，其中 $W_{\rm old}$ 逐项由以下旧单位实际分子组成：

$$
t,\ L,\ C_0,\ C_1,\ W_6,\ C_2,\ T_N,\ L_N,\ \prod_i p_i.
\tag{27}
$$

若正目标未回，gcd 的全部根及其原重数完整保留；不临时追加其它目标、范数或后继因子域。若某个实际旧单位像恒零，完整 ordinary 定义本身排除整个命名图。

(10) 的每个基乘积可保两个首一商。全部算术运算合成有限普通 DAG，最后由 (19)、(22)–(25) 和 (2)–(4) 的 mean/trace 差商回到完整原节点及零点。大复合乘子不必展开成巨型输出，但每一条短除和正乘身份都必须普通回返。

本篇只给完整首次入口，未执行它，也没有预报 gcd、正目标或空性。

## 8. 第二块等权整面的准确覆盖

交换两块 $(A,B)\leftrightarrow(C,D)$ 时，原 $g=(\alpha-\beta)/2$ 改为 $-g$，并且

$$
t\mapsto-t,\qquad \rho\mapsto-\rho,\qquad
d\mapsto-d,\qquad z\mapsto-z,
$$

$$
\eta,D,L,r\ \text{不变},\qquad h\leftrightarrow k,\qquad H\mapsto-H.
\tag{28}
$$

所以整个 $k=0$ 面准确运输到本篇 $h=0$ 面。原 $U_i,m$ 不被重新选取，其归一值随 $g$ 同时改号，全部原节点和零点仍是同一点的齐次条件。若未来 (26) 的唯一首次完整排空 $h=0$，才可由 (28) 同时付清全图 $h,k$；本篇尚不宣布这一步已经完成。

其余所有唯一 2+2 图、一般 $h,k\ne0$ 图和完整物理系数条件都仍保留。没有数学程序执行。
