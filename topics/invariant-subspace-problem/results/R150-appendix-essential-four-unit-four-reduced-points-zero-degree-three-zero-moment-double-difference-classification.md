# R150：四约化单位点的零点三邻、$m=0$ 原矩分类及二重差厚度

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。


## 1. 原分支、结论与未删条件

本篇只处理 essential-four 的四个约化单位活动点与一个孤立零单点。沿用
[原三角覆盖](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)、
[原二次式与有理五次曲线](R150-appendix-essential-four-unit-four-reduced-points-original-quadric-and-rational-quintic.md)
的同一原物理模型。四个活动向量 $u_i$、零向量 $w$ 是五个不同物理曲线点的实际代表，五列线性独立；所有向量对原 $K$ 自极化为零。活动权 $a_i$ 均为单位，$\sum_i a_i=1$。不改原 $y,H,V$，不以任意 Gram 矩阵代替物理曲线。

记

$$
G_{ij}=K(u_i,u_j),\qquad U_i=K(u_i,w),\qquad
\tau X=\sum_i a_iX_i,\qquad
\mathsf D=G\operatorname{diag}(a_i),
$$

$$
d=\mathsf D1,\quad F=\frac12\tau d,\quad
m=\tau U,\quad p_j=\tau(U^j).
\tag{1}
$$

本篇的附加图是：$w$ 恰邻三个活动点 $A,B,C$，唯一非邻点为 $D$，并且 $m=0$。因此 $U_A,U_B,U_C,a,b,c,a_D$ 为单位，$U_D=0$；不对活动边作新的非零假设。

结论分为三层。

1. 在约化点上，三个非零值必全相等，邻权和为零，非邻权为 $1$：

$$
U_A=U_B=U_C=g\ne0,\qquad a+b+c=0,\qquad a_D=1.
\tag{2}
$$

2. 完整原矩理想保留一个平方零差变量，而非直接令三个值相等。令

$$
S=a+b+c,\quad g=U_C,\quad x=U_A-U_C,\quad
y=U_B-U_C,\quad L=ax+by.
$$

在上述旧单位局部化环内，有精确理想等式

$$
(m,E_w,\mathcal C_w)=(p_1,p_2,p_3)=(S,L,x^2).
\tag{3}
$$

故其真实呈示为

$$
a_D=1,\quad U_A=g+x,\quad
U_B=g-\frac abx,\quad U_C=g,\quad U_D=0,\quad x^2=0.
\tag{4}
$$

3. 原十一 $H$ 梯度在 $w$ 的点值给出的完整式为

$$
N_B(U)=
g^2\left(\frac{3F}{2}-d_D\right)
+\frac{agx}{2}
\left[3(d_A-d_B)-(G_{AD}-G_{BD})\right]
\pmod{(S,L,x^2)}.
\tag{5}
$$

因此约化点上 $d_D=3F/2$。完整方案上只可先推出
$(d_D-3F/2)^2=0$，并须保留式 (5) 的一次修正。

这些结论不排除整个 degree3 分支。不删除其余四活动节点的十二个普通偏导、完整六 mean、十一 $H$ 梯度、十六最高式、物理位置条件和原秩条件。特别不把式 (4) 的二元环境当作整个物理方案长度二。

## 2. 三个零节点偏导的普遍原身份

以下身份不要求零点的度数为三，也不先要求 $m=0$。设 $X_i$ 为四个活动矩变量，原活动矩泛函满足

$$
\Lambda(X_i)=a_i,\quad
\Lambda(X_i^2)=a_i(a_i-\tfrac12),\quad
\Lambda(X_i^3)=a_i(a_i-\tfrac12)(a_i-1),
\tag{6}
$$

不同 $i$ 的矩相乘。记

$$
E=\sum_{i<j}G_{ij}X_iX_j,\qquad W=\sum_iU_iX_i.
$$

零节点的三个独立普通矩为 $(A_w,B_w,C_w)=(0,0,1)$。从原节点三次势
$\Lambda[(E+X_wW)^3]$ 对三个普通矩求导，得到

$$
\mathcal A_w=3\Lambda(WE^2),\quad
\mathcal B_w=3\Lambda(W^2E),\quad
\mathcal C_w=\Lambda(W^3).
\tag{7}
$$

这是先在独立普通矩中求偏导，再代原权；不是沿已受约束的权参数求偏导。原 cumulant 坐标到普通矩的三角变换对角为 $(1,-2,4)$，故这些普通偏导均来自原全部梯度。

令

$$
e_i=\sum_j a_jG_{ij}^2,\qquad
E_i=e_i-2(\mathsf Dd)_i-2d_i^2+4Fd_i,
$$

$$
Q_2=F^2-\frac12\tau(d^2)+\frac18\operatorname{tr}(\mathsf D^2).
\tag{8}
$$

直接原矩展开给

$$
\boxed{
\begin{aligned}
\mathcal A_w&=3mQ_2-\frac34\sum_i a_iU_iE_i,\\
\mathcal B_w&=3N_B(U),\\
\mathcal C_w&=m^3-\frac32mp_2+\frac12p_3,
\end{aligned}}
\tag{9}
$$

其中同一个原二次式为

$$
N_B(X)=\frac12\tau((d-F)X^2)
-\tau X\,\tau(dX)+F(\tau X)^2
+\frac14\tau(X\mathsf DX).
\tag{10}
$$

现给出 (9) 的普通推导，以固定其来源和尺度。矩递推

$$
\Lambda(X_if)=\Lambda\!\left[
\left(a_i-\frac12X_i\partial_i\right)f\right]
\tag{11}
$$

只用到 $X_i$ 次数不超过三的原矩；本处每次使用前 $f$ 对 $X_i$ 的次数至多二。原自极化 $G_{ii}=0$ 保证这一次数条件。

令 $L_i=\sum_jG_{ij}X_j$。由 (6) 得

$$
\Lambda(E^2)=Q_2,\quad
\Lambda(L_iE)=Fd_i-\frac12(\mathsf Dd)_i,\quad
\Lambda(L_i^2)=d_i^2-\frac12e_i.
$$

再用 (11)，

$$
\Lambda(X_iL_iE)
=a_i\left[Fd_i-\frac12(\mathsf Dd)_i
-\frac12d_i^2+\frac14e_i\right]
=\frac{a_iE_i}{4}.
$$

所以

$$
\Lambda(WE^2)
=mQ_2-\frac12\sum_iU_i\Lambda(X_i\partial_iE^2)
=mQ_2-\frac14\sum_i a_iU_iE_i.
$$

对 $i\ne j$，两次 (11) 给

$$
\Lambda(X_iX_jW^2)
=a_ia_j\left[
m^2-\frac{p_2}{2}-m(U_i+U_j)
+\frac{U_i^2+U_j^2+U_iU_j}{2}\right].
$$

乘 $G_{ij}$ 并求和正是 (10)。最后 $\Lambda(W^3)$ 的对角、双重和三异指标项合并即得 (9) 的第三式。以上均为原普通多项式身份。

完整六 mean 的五独立物理列给 $E_i=E_w=0$，其中

$$
E_w=p_2-2m^2,\qquad \tau E=8Q_2.
\tag{12}
$$

原十一 $H$ 梯度给
$N_B(q(z))+mR(z)^2=0$；在 $z=w$，由于 $R(w)=K(w,w)=0$，正好给 $N_B(U)=0$。因此本篇保留完整原 mean 与 $H$ 时，零节点的 $\mathcal A_w,\mathcal B_w$ 已有显示原来源。零节点的 $\mathcal C_w$ 则精确提供第三幂矩。

## 3. 不删厚度的三幂矩理想

在 $U_D=0$ 图，

$$
p_j=aU_A^j+bU_B^j+cU_C^j.
$$

由 $m=p_1$、(9)、(12)，使用常数 $2$ 即有

$$
(m,E_w,\mathcal C_w)=(p_1,p_2,p_3).
\tag{13}
$$

记三个实际非零值的初等对称式为 $\varepsilon_1,\varepsilon_2,\varepsilon_3$。把恒等式
$t^3-\varepsilon_1t^2+\varepsilon_2t-\varepsilon_3=0$
分别代三个值，再乘其原权求和，得到完整原组合

$$
p_3-\varepsilon_1p_2+\varepsilon_2p_1
=\varepsilon_3S.
\tag{14}
$$

$\varepsilon_3=U_AU_BU_C$ 是恰三邻图上的原单位，故 $S$ 属于原三幂矩理想。这里没有反演任何差值或 Vandermonde。

令

$$
L=p_1-gS=ax+by,\qquad
T_2=p_2-2gp_1+g^2S=ax^2+by^2.
$$

有普通身份

$$
bT_2-(by-ax)L-aSx^2=-acx^2.
\tag{15}
$$

$a,c$ 是原活动单位，故 $x^2$ 属于原理想。这证明
$(S,L,x^2)\subseteq(p_1,p_2,p_3)$。

反向直接写

$$
p_j=g^jS+a[(g+x)^j-g^j]+b[(g+y)^j-g^j],
\quad j=1,2,3.
\tag{16}
$$

以首一式 $y=(L-ax)/b$ 代入，每个余式均属于 $(S,L,x^2)$；例如

$$
ax^2+by^2
=\frac{(L-2ax)L+a(S-c)x^2}{b}.
$$

三次项也有显示普通来源：

$$
ax^3+by^3
=\frac{(L^2-3axL+3a^2x^2)L+a(b^2-a^2)x\,x^2}{b^2},
$$

$$
p_3=g^3S+3g^2L+3g(ax^2+by^2)+(ax^3+by^3).
$$

所有分母只为已付 $b$。由此得到 (3) 的完整双向理想等式。

特别，基环取 $c=-a-b$、$a_D=1$ 后，三幂矩商本身就是 $x^2=0$ 的二元呈示。由于 $g$ 是原单位，$g+x$ 与 $g-(a/b)x$ 在该商的逆由有限两项几何级数给出；因此没有遗漏原三个非零邻值的局部化条件。原 Gram、位置、rank 及其他梯度条件可作为进一步商加入，不改变上述双向来源。

在任意约化域点 $x=0$，即得 (2)。这也解释通常的按相同非零值分组/Vandermonde 点集论证，但 (14)–(16) 同时保留了差平方厚度。

## 4. 原 $N(w)$ 在二重差图上的准确式

在 $S=L=0$ 后，设

$$
h=(1,1,1,0),\qquad v=(1,-a/b,0,0),\qquad U=gh+xv.
$$

此时 $\tau h=\tau v=0$，$a_D=1$。$\mathsf D$ 对权配对
$\langle X,Y\rangle=\tau(XY)$ 自伴。直接由 (1) 有

$$
\tau(hd)=2F-d_D,\quad
\tau(h\mathsf Dh)=2F-2d_D,
$$

$$
\tau(vd)=a(d_A-d_B),\qquad
\tau(v\mathsf Dh)
=a[(d_A-d_B)-(G_{AD}-G_{BD})].
\tag{17}
$$

因为 $\mathsf Dh=d-(G_{iD})_i$，最后一式也逐行成立，不需要矩阵可逆性或半单性。

代入同一个原 $N_B$，保留 $x^2$ 项，可得

$$
\begin{aligned}
N_B(gh+xv)
={}&g^2\left(\frac{3F}{2}-d_D\right)\\
&+\frac{agx}{2}
[3(d_A-d_B)-(G_{AD}-G_{BD})]
+x^2N_B(v).
\end{aligned}
\tag{18}
$$

式 (18) 在 $S=L=0$ 后是普通二次式展开；再用已证 $x^2$ 原来源给出 (5)。在整个原商中，$g$ 可逆，因此

$$
d_D-\frac{3F}{2}
=\frac{ax}{2g}
[3(d_A-d_B)-(G_{AD}-G_{BD})].
\tag{19}
$$

其平方为零。只在约化点上才直接成为 $d_D=3F/2$。

## 5. 本次推进的范围

本篇新增的是恰三邻、$m=0$ 条件图的原矩精确分类、差平方厚度，以及原 $H$ 点值的线性修正。同时给出三个零节点普通偏导的普遍原身份 (9)。

没有假定 $m=0$ 覆盖所有 degree3 点；没有排除 (4) 的剩余图；没有使用有限层结论宣称 R150 或 ISP 完成。四个活动节点的十二偏导、所有未取点的 $H$/最高系数和原物理位置仍须同时满足。全零边、重数、无穷远位置以及原非半单可能性均按原模型保留。

本篇为纯代数证明；没有运行数学程序、重复任何已完成目标或续接冻结计算。
