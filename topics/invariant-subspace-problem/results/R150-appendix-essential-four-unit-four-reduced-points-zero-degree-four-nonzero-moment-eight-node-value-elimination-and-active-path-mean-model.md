# R150：四邻非零矩的八节点值普通消元与活动路径的精确均值模型

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。

**状态：已证明的原理想双向呈示与活动路径必要结构；纯证明，无数学程序执行。** 本文先在整个零点四邻、$m\ne0$ 图中，用四个同点 $H_i$ 与四个原三次值唯一恢复四个邻值，再把零节点全部三个幂矩和 $H(w)$ 运输到同一个纯活动 Gram 基。随后证明：活动图若为路径 $A-B-C-D$，完整四 mean 精确迫出两侧总权各为 $1/2$、中边等于两端边之和。结论保持非约化厚度、全部原节点值和物理最高式；不宣称活动路径或整个四邻图已排空。

## 1. 原模型及本篇范围

采用[原五点 Gram 与全部梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)。四个实际活动列 $u_i$ 与实际孤立零列 $w$ 独立，并分别位于五个不同的原物理点。四个活动权 $a_i$ 均为单位，且 $\sum_i a_i=1$。定义

$$
G_{ij}=K(u_i,u_j),\quad U_i=K(u_i,w),\quad
\tau X=\sum_i a_iX_i,\quad
\mathsf D=G\operatorname{diag}(a_i),
$$

$$
d=\mathsf D1,\quad F=\tfrac12\tau d,\quad m=\tau U,\quad
e_i=\sum_j a_jG_{ij}^2.
\tag{1}
$$

本篇始终处于 $m,U_1,U_2,U_3,U_4$ 全为单位的四邻图。原四 mean 为

$$
E_i=e_i-2(\mathsf Dd)_i-2d_i^2+4Fd_i.
\tag{2}
$$

完整原六 mean 在本图给出 (2) 与 $E_w=\tau U^2-2m^2$。以下 $N_B$ 与 $P$ 都是原完整多项式：

$$
N_B(X)=\tfrac12\tau((d-F)X^2)-\tau X\,\tau(dX)
       +F(\tau X)^2+\tfrac14\tau(X\mathsf DX),
$$

$$
P(X)=\tfrac12\tau X^3-\tfrac32(\tau X)(\tau X^2)+(\tau X)^3.
\tag{3}
$$

记实际第 $i$ 行为 $G_i$，并设

$$
P_i=P(G_i),\qquad N_i=N_B(G_i).
$$

真正的活动节点原值为

$$
\mathcal C_i=P_i+U_i^3,\qquad
\mathcal H_i=N_i+mU_i^2.
\tag{4}
$$

特别地，(4) 的 $mU_i^2$ 项来自完整十一 $H$ 系数在实际节点的评价，并未丢掉。原零节点最高值为

$$
\mathcal C_w=m^3-\tfrac32m\,\tau U^2+\tfrac12\tau U^3,
\tag{5}
$$

而原零节点 $B_w=3N_B(U)$。本篇只进行这些已给定原多项式的普通代数运输，不引入任意参数方向的偏导。

## 2. 四个 $P_i,N_i$ 都由同一点原值支付为单位

由 (4) 有普通恒等式

$$
-\frac{P_i}{U_i^3}=1-\frac{\mathcal C_i}{U_i^3},\qquad
-\frac{N_i}{mU_i^2}=1-\frac{\mathcal H_i}{mU_i^2}.
\tag{6}
$$

所以在施加原八值的商内，$P_i,N_i$ 全为单位。这里没有把未知 Gram 多项式预先视为权单位：逆是由 (6) 在相应原商中支付的。将环局部化于这些已付像，不改变该原商。

定义

$$
Z_i=U_iN_i-mP_i,\qquad
F_i=N_i^3+m^3P_i^2.
\tag{7}
$$

完整原正反身份是

$$
Z_i=U_i\mathcal H_i-m\mathcal C_i,
$$

$$
F_i=N_i^2\mathcal H_i
       -m(U_iN_i+mP_i)Z_i,
\tag{8}
$$

以及

$$
\mathcal H_i=
\frac{F_i+m(U_iN_i+mP_i)Z_i}{N_i^2},
\qquad
\mathcal C_i=\frac{U_i\mathcal H_i-Z_i}{m}.
\tag{9}
$$

因此在已付单位局部化环中，

$$
(\mathcal H_1,\ldots,\mathcal H_4,\mathcal C_1,\ldots,\mathcal C_4)
=(Z_1,\ldots,Z_4,F_1,\ldots,F_4).
\tag{10}
$$

这是完整理想等式，保留全部重数，而非只由几何根推出的必要性。

## 3. 同一个三次尺度及四邻值的唯一恢复

以第一个活动点为固定参考，设

$$
T_i=P_1^2N_i^3-P_i^2N_1^3\quad (i=2,3,4),\qquad
q_m=m^3+\frac{N_1^3}{P_1^2}.
\tag{11}
$$

直接有

$$
T_i=P_1^2F_i-P_i^2F_1,\qquad
F_i=\frac{T_i+P_i^2F_1}{P_1^2},\qquad
F_1=P_1^2q_m.
\tag{12}
$$

再令

$$
R_i=\frac{P_i}{N_i}.
$$

则 $Z_i=N_i(U_i-mR_i)$。结合 (8)–(12)，八个原节点值精确等价于

$$
U_i=mR_i\ (1\le i\le4),\qquad
q_m=0,\qquad T_2=T_3=T_4=0.
\tag{13}
$$

原归一邻值 $v_i=U_i/(2m)$ 因而唯一为

$$
v_i=\frac{P_i}{2N_i}.
\tag{14}
$$

这没有选择任何一个 $U_i$ 根，也没有在不同节点间选择不相容的立方根。所有节点共享 (11) 中同一个 $m$。

若暂只考虑以活动权及 Gram 条目为系数、并已局部化于 $P_iN_i$ 的抽象节点值代数，则 $q_m$ 首一三次且常数项为单位。其导数 $3m^2$ 也是单位，所以这个尺度环境是真正自由秩三的 étale 代数。继续取 (11) 的三交叉式及其它原条件的商仍是完整原取商。此陈述只关于节点值代数，不是整个实际物理参数空间的有限性结论；原列、物理位置与尺度条件仍须保留。

## 4. 零节点三个幂矩与 $H(w)$ 的完整同点运输

定义

$$
B_j=\tau(R^j)-2^{j-1}\quad (j=1,2,3),\qquad
B_H=N_B(R).
\tag{15}
$$

对每个 $j$，普通差平方或差立方恒等式给

$$
U_i^j-m^jR_i^j
=(U_i-mR_i)\sum_{s=0}^{j-1}U_i^{j-1-s}(mR_i)^s.
\tag{16}
$$

故模四个 $Z_i$，

$$
m-\tau U=-m B_1,\qquad
E_w=m^2B_2,\qquad
2\mathcal C_w=m^3(B_3-3B_2).
\tag{17}
$$

例如 $2\mathcal C_w=\tau U^3-3m\tau U^2+2m^3$，所以 (17) 没有删掉 $E_w$ 误差。用 (16) 即可把每个模等式写成普通 $Z_i$ 的实际倍数。

令 $N_B(X,Y)$ 为 (3) 的对称极化，满足 $N_B(X,X)=N_B(X)$。同点普通恒等式为

$$
N_B(U)-m^2N_B(R)
=N_B(U-mR,U+mR).
\tag{18}
$$

右端是四个 $U_i-mR_i=Z_i/N_i$ 的线性组合。因此 $B_w=3N_B(U)$ 在 (13) 后精确等价于 $B_H=0$。

综上，抽象节点条件连同原四 mean、$m=\tau U$、$E_w,\mathcal C_w,B_w$，精确呈示为：

$$
E_i=0,\quad B_1=B_2=B_3=B_H=0,\quad
T_2=T_3=T_4=0,\quad q_m=0,\quad U_i=mR_i.
\tag{19}
$$

所有分母只来自已经由原式支付的 $m,N_i,P_1$。尤其 (19) 中的七个纯活动条件 $B_1,B_2,B_3,B_H,T_2,T_3,T_4$ 全部属于同一原图，没有把几个独立范数零误作同根条件。

## 5. 活动路径的原四 mean：不分开图的精确压缩

现在只在活动边图为路径 $A-B-C-D$ 的整面上工作。令

$$
(a,b,c,d)=(a_A,a_B,a_C,a_D),\qquad
G_{AB}=x,\quad G_{BC}=y,\quad G_{CD}=z,
$$

其余三条活动边为零。与零点相连的全部四个 $U_i$ 仍为单位。

端点的 $\mathcal C_A,\mathcal C_D$ 分别为

$$
b(b-\tfrac12)(b-1)x^3+U_A^3,\qquad
c(c-\tfrac12)(c-1)z^3+U_D^3.
\tag{20}
$$

所以 $x,z,b-\tfrac12,c-\tfrac12,b-1,c-1$ 均由原式付为单位。若 $y=0$，该图包含于已闭的两不交边整面；引用[活动星形与两不交边整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-nonzero-moment-active-star-and-matching-exclusion.md)，在完整原路径商中 $y$ 亦为单位。此处对 $y$ 的付款依据完整已闭理想，不把几何上“通常非零”当作单位。

为避免与原矩阵 $\mathsf D$ 混淆，另记

$$
B=1-2b,\quad C=1-2c,\quad
h=1-2(a+b),\quad
L=C-B+h=1-2(a+c).
\tag{21}
$$

$B,C$ 已由 (20) 支付；$h,L$ 此时都没有反演。实际原恢复为

$$
d_A=bx,\quad d_B=ax+cy,\quad
d_C=by+dz,\quad d_D=cz,\quad
F=abx+bcy+cdz.
$$

把四个完整 mean 直接展开，定义

$$
L_A=\frac{E_A}{bx}=hx-2cy+4F,\qquad
L_D=\frac{E_D}{cz}=-hz-2by+4F,
$$

$$
M_1=\frac{E_B-d_BL_A}{cy}
   =B(y-x)-(C+h)z,
$$

$$
M_2=\frac{E_C-d_CL_D}{by}
   =C(y-z)-(B-h)x.
\tag{22}
$$

这些定义保留原 $-2d_i^2+4Fd_i$ 项，分别是原四 mean 的普通已付倍数组合。使用 $a=(B-h)/2$、$d=(C+h)/2$，进一步有完整身份

$$
L_A=BLx-(1-C)M_1,\qquad
L_D=-CLz-(1-B)M_2,
$$

$$
M_1=B(y-x-z)-Lz,\qquad
M_2=C(y-x-z)+Lx.
\tag{23}
$$

于是

$$
L=\frac{L_A+(1-C)M_1}{Bx},\qquad
y-x-z=\frac{M_1+Lz}{B}.
\tag{24}
$$

反向由 (22)–(23) 也将四个 $E_i$ 写成 $(L,y-x-z)$ 的普通倍数。因此

$$
(E_A,E_B,E_C,E_D)=(L,y-x-z)
\tag{25}
$$

于当前已付局部化环中精确成立。特别地，整个路径图都被原 mean 迫入

$$
a+c=b+d=\tfrac12,\qquad y=x+z.
\tag{26}
$$

这里不存在先只在 $hL\ne0$ 推导再遗漏交叉零面的步骤；(24) 从未除 $h$ 或 $L$，故 (25) 保留全部厚度。

## 6. 路径商中的全部八个真实节点值

在 (26) 下，

$$
a=\tfrac12-c,\quad d=\tfrac12-b,\quad
F=\frac{bx+cz}{2},
$$

$$
(d_A,d_B,d_C,d_D)
=(bx,\ x/2+cz,\ bx+z/2,\ cz).
\tag{27}
$$

为简洁起见设

$$
\alpha=1-b,\qquad \beta=1-c,
$$

$$
\ell_A=\alpha x+cz,\quad
\ell_B=(1+b)x+\beta z,\quad
\ell_C=\alpha x+(1+c)z,\quad
\ell_D=bx+\beta z.
\tag{28}
$$

把 (27) 逐项代入原 (3)，得到下列完整原值；表中没有丢掉任何 $F$、$\tau(X\mathsf DX)$ 或节点项。

| 节点 | $P_i$ | $N_i$ |
|---|---|---|
| $A$ | $bd\,\alpha x^3$ | $bd\,x^2\ell_A/2$ |
| $B$ | $ac\,z^2(3x/2+\beta z)$ | $ac\,z^2\ell_B/2$ |
| $C$ | $bd\,x^2(\alpha x+3z/2)$ | $bd\,x^2\ell_C/2$ |
| $D$ | $ac\,\beta z^3$ | $ac\,z^2\ell_D/2$ |

例如对节点 $B$，该行只有 $A,C$ 两个非零坐标，分别为 $x,x+z$。因此

$$
\tau G_B=x/2+cz,\quad
\tau G_B^2=x^2/2+2cxz+cz^2,
$$

$$
\tau G_B^3=x^3/2+3cx^2z+3cxz^2+cz^3.
$$

原 $P$ 的 $x^3,x^2z$ 项完整相消，留下表中 $P_B$。又因 $A,C$ 不邻接，$\tau(G_B\mathsf DG_B)=0$；直接原 (3) 给出表中 $N_B$。其余三行由相同展开或原标签对称得到。

(6) 进一步真实支付 $\ell_A,\ell_B,\ell_C,\ell_D$ 及 $3x/2+\beta z,\alpha x+3z/2$ 为单位。于是四个归一邻值由原八值唯一为

$$
v_A=\frac{\alpha x}{\ell_A},\qquad
v_B=\frac{3x/2+\beta z}{\ell_B},\qquad
v_C=\frac{\alpha x+3z/2}{\ell_C},\qquad
v_D=\frac{\beta z}{\ell_D}.
\tag{29}
$$

仍须把 (29) 代入三个幂矩和 $B_H$，并保留同一个 $q_m$ 与三交叉 $T_i$。本篇不把只满足 (29) 的任意值称为原解。

## 7. 路径的完整原二次型为两个非退化二元块

对任意原坐标向量 $X$ 定义

$$
Y=2aX_A+2cX_C,\quad Z=2bX_B+2dX_D,\quad
p=X_A-X_C,\quad q=X_B-X_D.
\tag{30}
$$

由 (26)，这是真正可逆线性变换：

$$
X_A=Y+2cp,\quad X_C=Y-2ap,\qquad
X_B=Z+2dq,\quad X_D=Z-2bq.
$$

原 (3) 直接展开为

$$
N_B(X)
=ac\,[F-z(c-a)]p^2-\frac{acz}{2}Yp
 +bd\,[F+x(d-b)]q^2+\frac{bdx}{2}Zq.
\tag{31}
$$

一个自含的展开方式如下。写 $s=(Y+Z)/2=\tau X$、$R=Y-Z$。由 (27)

$$
d=2F1+(-cz,\ dx,\ az,\ -bx).
$$

并且

$$
\sum_{i<j}a_ia_jG_{ij}X_iX_j
=FYZ-acz\,pZ+bdx\,Yq.
$$

将这两式、$\tau X^2=s^2+R^2/4+2acp^2+2bdq^2$ 代入 (3)，所有 $s^2,R^2$ 项相消，恰得 (31)。因此在基 $(Y,p,Z,q)$ 下两个对称块的非对角系数分别为 $-acz/4$ 与 $bdx/4$，其总行列式为

$$
\det N_B=\frac{a^2b^2c^2d^2x^2z^2}{256},
\tag{32}
$$

为已付单位。故路径活动二次型恰为秩四；在五个独立的实际极坐标中，完整原二次型 $N=N_B+mR_w^2$ 恰为秩五。此为原节点均值模型的实际秩结论，不是关于某个近似最高项的秩。

## 8. 不可删除的物理条件与后继入口

本文 (13)、(19)、(25)、(29) 都是同一原式的普通运输。完整物理图仍保留：

- 原四活动点、零点的五列独立、五个位置互异及所有实际列尺度；
- 全十一 $H$ 系数和全十六最高系数，而不只是其五点取值；
- 原实际极式 $q_i(s,t)=K(u_i,v_{\rm hom}(s,t))$、$R_w(s,t)=K(w,v_{\rm hom}(s,t))$，以及全部
  $N_B(q)+mR_w^2=0$、$P(q)+R_w^3=0$；
- (19) 的全部同点条件与表中实际单位像。

路径的边 $y=x+z$ 已是单位，故 $x+z=0$ 不会被暗中保留为不相干的 matching 解；反之，$b=c$、$b+c=1/2$、$h=0$ 以及任何其它未支付的系数零面均完整保留。没有倒任一新的判别式、结果式或范数。

本篇没有执行消元、因式分解、数值抽样、有限域计算或任何冻结尾。其新增结论是四邻原八值的精确共同尺度呈示、活动路径原四 mean 的完整理想压缩，以及该路径上真实 $N_B$ 的秩四分块；整个路径是否存在原物理解仍由其余原条件决定。

