# R150：三邻非零矩的两相邻缺边图及全部活动 Gram 边的原式恢复

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（Asia/Taipei）。

**状态：已证明的原来源恢复。** 在 essential-four、四约化单位活动点与一个孤立零点的原三邻、$m\ne0$ 分支中，取两相邻活动缺边 $G_{AB}=G_{AC}=0$。原 $A$ 节点的 mean、$H$、最高式以及原 $H(w)$ 支付一个新的单位 $v_B+v_C-1$，并将全部其余四条活动 Gram 边恢复为三个原邻值及同一立方因子的有理式。所有分母都有原来源，四条恢复边也均为单位。

本篇不排除这一剩余图，不把恢复出的任意 Gram 矩阵视作物理支撑，也不删除其余原梯度或完整物理多项式。全篇为纯证明，没有数学程序执行。

## 1. 同一原分支、插值单位与可逆尺度

采用[三邻非零矩的原插值](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-interpolation-and-sixth-power-collision.md)、[碰撞闭面完整排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-equal-neighbor-face-is-empty.md)及[三对相对零边闭面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-opposite-zero-edge-faces-are-empty.md)的同一原模型。记

$$
g=2m,\qquad x=\frac{U_A}{g},\quad
y=\frac{U_B}{g},\quad z=\frac{U_C}{g},\quad U_D=0.
\tag{1}
$$

$g,a,b,c,d$、$x,y,z$、$1-x,1-y,1-z$ 及三个邻值差都是已经支付的原单位。$x,y,z$ 是原极化邻值，并非物理曲线的支撑参数。

三个权及第四权由原矩精确给出

$$
a=\frac{(1-y)(1-z)}{2x(x-y)(x-z)},\qquad
b=\frac{(1-x)(1-z)}{2y(y-x)(y-z)},
$$

$$
c=\frac{(1-x)(1-y)}{2z(z-x)(z-y)},\qquad
d=\frac12-\frac{(1-x)(1-y)(1-z)}{2xyz}.
\tag{2}
$$

因此 $a+b+c+d=1$，并且

$$
ax+by+cz=ax^2+by^2+cz^2=ax^3+by^3+cz^3=\frac12.
\tag{3}
$$

特别，$d-1/2$ 也是已付单位。

现取完整闭面

$$
G_{AB}=G_{AC}=0.
\tag{4}
$$

上一来源的二生成元单位理想直接给

$$
G_{CD},\quad G_{BD}\quad\text{在此商中可逆}.
\tag{5}
$$

这里不是依据某个约化点上猜测它们非零。$G_{AD}$、$G_{BC}$ 的单位来源将在下面从原方程给出。

为简化共同尺度，令 $\bar G=G/g$，并把原行和及原 $F$ 同除以 $g$。原 mean 是二次齐次式，节点 $H$/最高式是三次齐次式；由于 $g$ 是原单位，这只是可逆改写。以下第 2–5 节全部用归一变量，使

$$
U=(x,y,z,0),\qquad m=\frac12.
\tag{6}
$$

第 6 节明确恢复原 $g$ 尺度；不改变原 $K$、物理列或支撑位置。

## 2. 原 $A$ 节点给出的真单位和同一立方因子

置

$$
t=\bar G_{AD},\quad e=\bar G_{BC},\quad
f=\bar G_{BD},\quad h=\bar G_{CD},
$$

$$
s=d_D=a t+b f+c h,\qquad k=bc\,e,\qquad F=d s+k.
\tag{7}
$$

这里 $d_D$ 是归一原行和，$d$ 是第四权。在 (4) 上，$A$ 行只有 $D$ 一个活动邻点。

沿用原节点式

$$
\mathcal C_i=d_i^3-\frac32d_i
\sum_j a_jG_{ij}^2+\frac12\sum_j a_jG_{ij}^3+U_i^3.
$$

因此 $A$ 行准确为

$$
\mathcal C_A=\gamma(d)t^3+x^3=0,\qquad
\gamma(d)=d(d-\tfrac12)(d-1).
\tag{8}
$$

$x$ 已可逆，所以 (8) 支付 $t$ 与 $\gamma(d)$ 都是单位。特别，新的 $d-1$ 也可逆。定义同一个真实比值

$$
q=\frac{x}{t}=\frac{U_A}{G_{AD}}.
\tag{9}
$$

于是 $q$ 是单位，且

$$
\boxed{q^3=-\gamma(d).}
\tag{10}
$$

$q$ 不是额外任取的独立根分支；它由原两条边的实际比值确定。反向恢复时，(10) 保留全部可能立方因子。

原 mean 的 $A$ 行和原 $H$ 在 $A$ 点的值分别是

$$
E_A=d\,t[(1-2d)(t-2s)+4k]=0,
\tag{11}
$$

$$
N_B(t e_D)+\frac{x^2}{2}
=\beta(d)(F-s)t^2+\frac{x^2}{2}=0,
\qquad \beta(d)=d(d-\tfrac12).
\tag{12}
$$

这里 $e_D$ 为第四坐标向量。式 (12) 中的 $x^2/2$ 是真实 $mU_A^2$，没有省略零点三次来源。

用 (10)、$F=ds+k$ 和已付单位，(12) 等价于

$$
s=\frac1{2q}-\frac{k}{d-1}.
\tag{13}
$$

代入 (11)，再用 $t=x/q$，得到

$$
k=\frac{q^2}{d}(x-1).
\tag{14}
$$

因此 $e=k/(bc)$ 也是原单位，没有另加其非零条件。

## 3. 四条活动边的两个线性恢复式

定义只含原邻值与权的量

$$
K=-(d-\tfrac12)(d-1)(x-1),\qquad
S=(d-\tfrac12-a)x+1-d.
\tag{15}
$$

由 (10)、(13)、(14)，

$$
qt=x,\qquad bc\,qe=K,\qquad
b(qf)+c(qh)=S.
\tag{16}
$$

再置

$$
X=qf,\qquad Y=qh,\qquad
H_1(v)=v(v-1),\qquad
H_2(y,z)=y^2+yz+z^2-y-z.
\tag{17}
$$

现在使用同一原 $H(w)$，而非自由选取的一条线性式。由 (3)，对 $U=(x,y,z,0)$ 有 $\tau U=\tau U^2=1/2$。代原

$$
N_B(U)=\frac12\tau((d-F)U^2)-\tau U\,\tau(dU)
+F(\tau U)^2+\frac14\tau(U\mathsf DU)
$$

后，恰化为

$$
2N_B(U)=
\sum_{i<j}a_i a_j\bar G_{ij}
\bigl(U_i^2+U_j^2+U_iU_j-U_i-U_j\bigr)=0.
\tag{18}
$$

在 (4) 上乘以 $q$，完整保留四条边，得到

$$
a d\,x^2(x-1)+K H_2(y,z)
+d\,[\,bXH_1(y)+cYH_1(z)\,]=0.
\tag{19}
$$

令

$$
R=-a x^2(x-1)-\frac Kd H_2(y,z).
\tag{20}
$$

则两条原线性式是

$$
bX+cY=S,\qquad bXH_1(y)+cYH_1(z)=R.
\tag{21}
$$

尚不能直接除其行列式：除了已付的 $y-z$ 外，还出现 $y+z-1$。下一节从真实原式支付这一新单位。

## 4. $y+z=1$ 闭面的原单位矛盾

在完整闭面 $y+z=1$ 上，置 $p=yz$。$p,x,x-1$ 以及 $(x-y)(x-z)$ 仍均为旧单位。由 (2) 准确有

$$
d=1-\frac1{2x},\qquad
a=\frac{p}{2x(x^2-x+p)}.
\tag{22}
$$

这里 $x^2-x+p=(x-y)(x-z)$，并未新增一个未付分母。

此时

$$
H_1(y)=H_1(z)=H_2(y,z)=-p,
$$

$$
K=\frac{(x-1)^2}{4x^2},\qquad
S=\frac{x-1}{2}-a x+\frac1{2x}.
\tag{23}
$$

由 (21) 的第一式，原 (19) 的左边变为

$$
a d\,x^2(x-1)-p(K+dS).
\tag{24}
$$

所有 $X,Y$ 都通过同一个 $bX+cY=S$ 消去；没有假设它们相等或改变来源。直接计算

$$
K+dS=\frac{2x^2-2x+1}{4x}-a d x.
$$

代入 (24)，再用 (22)，得到准确原残差

$$
\begin{aligned}
a d\,x^2(x-1)-p(K+dS)
&=a d x(x^2-x+p)
-\frac{p(2x^2-2x+1)}{4x}\\
&=\frac{dp}{2}
-\frac{p(2x^2-2x+1)}{4x}\\
&=-\frac{p(x-1)^2}{2x}.
\end{aligned}
\tag{25}
$$

最后一项是旧单位，而原 (19) 要求其为零。因此 $y+z=1$ 的完整原闭面为空。以上为有限普通有理恒等，所有分母已经支付；没有把一个平方零关系降成约化等式。

返还未取该闭面的原商，得到

$$
\boxed{y+z-1\ \text{是原商中的单位}.}
\tag{26}
$$

其意义是原单位证书具有 $1=J+(y+z-1)B$ 的形式，$J$ 属当前原理想，所以 $B$ 就是该因子的商中逆。不需要引用仅在复点上的非零判别。

## 5. 全部活动 Gram 边的显式公式

由 (17)，

$$
H_1(y)-H_1(z)=(y-z)(y+z-1)=:\Delta_H.
\tag{27}
$$

两个因子现在都有真实单位来源。解同一个 (21)，得

$$
\boxed{
X=\frac{R-SH_1(z)}{b\Delta_H},\qquad
Y=\frac{SH_1(y)-R}{c\Delta_H}.
}
\tag{28}
$$

因此归一原活动 Gram 矩阵准确为

$$
\boxed{
\bar G=\frac1q
\begin{pmatrix}
0&0&0&x\\
0&0&K/(bc)&X\\
0&K/(bc)&0&Y\\
x&X&Y&0
\end{pmatrix},
\qquad q^3=-d(d-\tfrac12)(d-1).
}
\tag{29}
$$

$K$、$S$、$R$ 分别由 (15)、(20) 给出，$a,b,c,d$ 则是 (2) 的原插值权。式 (5) 与 $q,g$ 的单位性已经支付 $X,Y$ 为单位；式 (14) 支付 $K/(bc)$ 为单位。所以 (29) 的四条恢复边都是真单位，并未在解线性系统时假定其分子非零。

这些公式具有准确的反向范围：在原插值商及列出的真实单位域上，以 (29) 定义活动边，则 (8)、(11)、(12)、(18) 全部逐式成立，$q=x/t$ 也成立。这只是这四项已使用的原方程的恢复；没有反向声称 (29) 自动满足其余原梯度或物理曲线条件。

## 6. 返回原 $m$ 尺度及保留全部未用方程

撤去第 1 节的归一，实际完整五点 Gram 数据恢复为

$$
U=g(x,y,z,0)^{\mathsf T},\qquad g=2m,
$$

$$
G=\frac gq
\begin{pmatrix}
0&0&0&x\\
0&0&K/(bc)&X\\
0&K/(bc)&0&Y\\
x&X&Y&0
\end{pmatrix},
\qquad
\widehat G=
\begin{pmatrix}G&U\\U^{\mathsf T}&0\end{pmatrix}.
\tag{30}
$$

$q=U_A/G_{AD}$ 是原无量纲比值，故 (10) 不随 $g$ 改变。恢复式没有把原 $m$ 擅自置为一个新独立常数。

对剩余原节点方程，均须用 (30) 的同一个矩阵继续求值。例如：

- 原 $E_B,E_C,E_D$ 仍须为零；
- 原 $\mathcal C_B,\mathcal C_C,\mathcal C_D$ 仍须为零；
- 除已用的 $H(A),H(w)$ 外，其余 $H$ 点值仍须为零；
- 更必须保留完整十一 $H$ 多项式和十六最高多项式，而非只保其五个节点值。

所有五个原物理列仍须来自同一有理正规五次曲线、具有原非零尺度、相互不同并满足原秩条件。式 (30) 只恢复必要的真实 Gram 数据；任意三个复数 $x,y,z$ 与一条形式立方根不会因此自动产生物理解。

## 7. 本次新增范围

本篇支付了两相邻缺边图的完整原四边恢复、同一 $q^3$ 来源、新单位 $v_B+v_C-1$ 以及所有恢复分母。缺边共同顶点为 $B$ 或 $C$ 的情形只需交换原邻点标签。

本篇没有排除此图，也没有处理 $K_4$ 或减一条活动边的另两种剩余图。普通 Hilbert 不变子空间问题仍未完成。没有执行数学程序、重播原已证来源或续接冻结目标。
