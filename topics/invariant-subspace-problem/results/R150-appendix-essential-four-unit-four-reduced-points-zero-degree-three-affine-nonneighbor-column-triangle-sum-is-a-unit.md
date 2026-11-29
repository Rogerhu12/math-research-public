# R150：三邻完整 K4 仿射 D 列上的内部三角和为原单位

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：已证明。** 在同一 essential-four、四约化单位活动点、孤立零点恰邻 $A,B,C$、$m\ne0$ 的完整 $K_4$ 原图上，加入真实列关系
$$
G_{iD}=\alpha+\beta v_i\quad(i=A,B,C),\qquad
v_i=\frac{U_i}{2m},\quad v_D=0.
\tag{1}
$$
则内部三角和
$$
f=abG_{AB}+acG_{AC}+bcG_{BC}
\tag{2}
$$
是这个完整原商中的普通单位。证明排除整个 $f=0$ 面，包括全部幂零厚度；不只排除其约化点。

本篇不宣称仿射列面已经为空，不反演 $1+2d$，也不把 (2) 的单位性搬到未加入 (1) 的一般完整 $K_4$。没有数学程序执行。

## 1. 原输入及已刊两闭面的准确用途

使用[原五点 Gram、mean 与全部节点字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)、[三邻归一值碰撞面整闭](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-equal-neighbor-face-is-empty.md)第 7 节，以及两篇已经发表的原闭面结论：

- [常数 D-star 整面为空](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-constant-nonneighbor-star-is-empty.md)；
- [D 列与零点邻值列的比例整面为空](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-proportional-nonneighbor-and-zero-columns-is-empty.md)。

这里 $a,b,c,d,m$、六条活动 Gram 边，以及三个 $v_i$、三个 $v_i-1$、三个邻值差，均为此前已经付款的原单位。权和为 $1$，$G$ 对称且对角为零。记
$$
\tau X=aX_A+bX_B+cX_C+dX_D,\qquad
\mathsf D=G\operatorname{diag}(a,b,c,d),
$$
$$
d_i=(\mathsf D1)_i,\quad F=\frac12\tau d,\qquad
E_i=\sum_j a_jG_{ij}^2-2(\mathsf Dd)_i-2d_i^2+4Fd_i.
\tag{3}
$$
其原二阶组合为
$$
Q_2=\frac{\tau E}{8}
=F^2-\frac12\tau d^2+\frac18\operatorname{tr}\mathsf D^2.
\tag{4}
$$
本篇内部三角和 $f$ 与完整四点的 $F$ 不混用。

同一原形式是
$$
P(X)=\frac12\tau X^3-\frac32(\tau X)(\tau X^2)+(\tau X)^3,
$$
$$
N_B(X)=\frac12\tau((d-F)X^2)
-(\tau X)\tau(dX)+F(\tau X)^2+\frac14\tau(X\mathsf DX).
\tag{5}
$$
因为 $U_D=0$，原 D 节点给 $P(G_D)=N_B(G_D)=0$；原 $H(w)$ 给 $N_B(v)=0$。这些是原节点或完整多项式的实际取值，未引入新的充分条件，也未删除零点的第三普通矩 $1$。

设
$$
n=a+b+c=1-d,\quad R=2n-1=1-2d.
$$
原三矩给
$$
\tau v=\tau v^2=\tau v^3=\frac12.
\tag{6}
$$
令 $z=v_Av_Bv_C$、$u=\sigma_1-1$，则
$$
F_3(X)=\prod_{i=A,B,C}(X-v_i)
=X^3-(u+1)X^2+(u+2zn)X-z.
\tag{7}
$$
$z$ 与 $R=F_3(1)/z$ 都是旧单位。记 $\tau_\triangle$ 为前三点取权，$e=v^2-v$。实际基 $(1,v,e)$ 的双线性 Gram 为
$$
H_n=
\begin{pmatrix}
n&1/2&0\\1/2&1/2&0\\0&0&-zR/2
\end{pmatrix},
\qquad
H_n^{-1}=
\begin{pmatrix}
2/R&-2/R&0\\-2/R&4n/R&0\\0&0&-2/(zR)
\end{pmatrix}.
\tag{8}
$$
其评价矩阵为旧 Vandermonde 单位；全部分母均已付。

(1) 中的 $\alpha,\beta$ 是由前两条实际边和 $v_A-v_B$ 唯一恢复的元素，第三式是新增的仿射面关系。加入 $\alpha=0$ 后，(1) 正是已经排空的比例列面；加入 $\beta=0$ 后正是已经排空的常数列面。因此 $\alpha,\beta$ 在仿射列原商中都是普通单位。这一步使用两篇的完整理想返回，不从点集非零推单位。

把全部 $G,U,m$ 同除以 $\alpha$ 是可逆齐次规范，且保持三个 $v_i$ 不变。下文先规范 $\alpha=1$；原来的 $f$ 同除以 $\alpha$。最后恢复该旧单位尺度即可。

## 2. 仿射列的三个准确原来源，含未取商误差

为避免把一个中心二次组合误称普通二阶矩，本节先保一般 $\alpha,\beta$。写
$$
T=\alpha+\beta v\ \text{在前三点上},\qquad T_D=0,
$$
$$
\mathsf A=G_\triangle\operatorname{diag}(a,b,c),\quad
s=\mathsf A1,\quad f=\frac12\tau_\triangle s,\quad
\ell=\tau_\triangle(vs)-f.
$$
令
$$
\mu=\tau_\triangle T=n\alpha+\frac\beta2,\qquad
Q=\mu^2-\frac12\tau_\triangle T^2
=\frac{R\alpha(n\alpha+\beta)}2.
\tag{9}
$$
这里 $Q$ 不是 (4) 的 $Q_2$。原 D 三次值准确为
$$
P_D:=P(T)=-\frac{dR\alpha^2}{4}(2n\alpha+3\beta).
\tag{10}
$$
完整 D mean 为
$$
\boxed{
E_D=-2[RQ+2d\alpha f+\beta\ell].}
\tag{11}
$$
例如 $\tau_\triangle(Ts)=(2\alpha+\beta)f+\beta\ell$，而完整 $F=f+d\mu$，代入 (3) 即给 (11)。D 列的全部贡献保留。

令 $N_w=N_B(v)$、$N_D=N_B(T)$。原 $H(w)$ 的内部边式给
$$
\boxed{2N_w=u\ell-2znf.}
\tag{12}
$$
三条 D 边的附加项为
$d[\alpha\tau_\triangle e+\beta\tau_\triangle(ve)]/2=0$。
更重要的是下式在代入 $P_D=N_w=0$ 之前就严格成立：
$$
\boxed{
N_D-\beta^2N_w-dP_D
=\frac{\alpha(1+2d)}2(d\alpha f+\beta\ell).}
\tag{13}
$$
因此后续出现 $1+2d$ 时，保有全部原误差，而不是只写一个约化后的必要关系。

可直接核 (13)。原内部零对角给
$$
\tau_\triangle(v^2s)+\frac12\tau_\triangle(v\mathsf Av)
-\tau_\triangle(vs)=2N_w.
\tag{14}
$$
将 $N_B(T)$ 中的两项
$\tfrac12\tau_\triangle(sT^2)+\tfrac14\tau_\triangle(T\mathsf AT)$
按 (14) 合并，余下完整 D 部分恰为 $dP_D$。$f$ 与 $\ell$ 的两个系数分别化成
$d(1+2d)\alpha^2/2$ 与 $(1+2d)\alpha\beta/2$，得到 (13)。

## 3. 整个 f=0 面先由原来源迫 d=-1/2

现在在 $\alpha=1$ 的规范中加入 $f=0$。从 (10)，只除旧 $d,R$ 和非零有理数，支付
$$
\beta=-\frac{2n}{3}.
\tag{15}
$$
由于 $\beta$ 在整个仿射列商中已是普通单位，$n$ 在本面也成为单位。由 (9) 得
$$
Q=\frac{nR}{6},\qquad RQ=\frac{nR^2}{6}\ \text{可逆}.
\tag{16}
$$
置两个有原标签的元素
$$
\overline E=-E_D/2=RQ+\beta\ell,\qquad
\overline N=N_D-\beta^2N_w-dP_D
=\frac{1+2d}{2}\beta\ell.
$$
则不反演 $1+2d$ 的普通身份为
$$
(1+2d)\overline E-2\overline N=(1+2d)RQ.
\tag{17}
$$
由 (16) 的实际逆，(17) 支付 $1+2d=0$。于是同一完整商中准确有
$$
d=-\frac12,\quad n=\frac32,\quad R=2,\quad
\beta=-1,\quad T=1-v,\quad Q=\frac12.
\tag{18}
$$
(11) 给 $\ell=1$，再由 (12) 给 $u=0$。所有等式都来自普通原组合，未把平方零元素直接置零。

在 (18) 中，
$$
\tau_\triangle s=0,\qquad \tau_\triangle(vs)=1.
$$
由 (8)，存在唯一 $h$ 使
$$
s=-1+3v+he.
\tag{19}
$$
这里没有假设 $h$ 可逆。

## 4. 同一实际内部矩阵与完整 mean

在 $u=0,n=3/2$ 下，真实点满足
$$
v^3-v^2+3zv-z=0,\qquad
ve=z-3zv,\qquad e^2=-3ze+zv-z.
\tag{20}
$$
写 $t=zh$。原内部矩阵在 $(1,v,e)$ 基下准确为
$$
[\mathsf A]=
\begin{pmatrix}
-1&1-2t&0\\
3&-1+6t&-2t\\
h&h&2-6t
\end{pmatrix}.
\tag{21}
$$
(21) 可以不用任何新分母核回：其第一列是 (19)，$H_{3/2}\mathsf A$ 对称，且在同一评价基下
$$
\operatorname{tr}\mathsf A=
\operatorname{tr}(M_v\mathsf A)=
\operatorname{tr}(M_e\mathsf A)=0.
$$
旧 Vandermonde 单位使这三条 trace 恰等价于三个实际点对角为零。对三点零对角对称 Gram，给定实际行和 $s$ 后边是唯一的：
$$
G_{ij}=\frac{p_i s_i+p_j s_j-p_k s_k}{2p_i p_j},
\qquad \{i,j,k\}=\{A,B,C\}.
$$
其分母全为旧权单位。因此 (21) 是同一原矩阵的恢复，不是另造一个满足部分方程的矩阵。

为区分字典中的平方行和，记
$$
\varepsilon_i=\sum_{j=A,B,C}p_j(G_\triangle)_{ij}^2.
$$
在 (18)–(19) 中，完整四点变量为
$$
d_\triangle=s-\frac12(1-v),\qquad d_D=1,\qquad F=-\frac12.
$$
把这些直接代入 (3)，三个完整原 mean 准确为
$$
\boxed{
E_\triangle=\varepsilon-2\mathsf A^21-2s^2-1-v-7e.}
\tag{22}
$$
其中 $-1-v-7e$ 是保留 D 边之后的准确项，不能删作“内部 mean”。

(21)–(22) 给两条实际标量来源
$$
\boxed{q_1:=4Q_2=36t^2-24t-1,}
\tag{23}
$$
$$
\boxed{q_2:=\tau_\triangle(vE)=24t^2-12t-1.}
\tag{24}
$$
为明确它们使用的是同一完整 mean，可核以下中间值：
$$
\tau_\triangle s^2=3-th,\qquad
\operatorname{tr}\mathsf A^2=12-48t+72t^2-4th.
$$
因为 $E_D=0$、$\tau_\triangle e=0$，(22) 给
$\tau E=72t^2-48t-2$，这就是 (23)。

对 (24)，有
$$
\tau_\triangle(v\varepsilon)
=\operatorname{tr}(M_v\mathsf A^2)
=2-12t+24t^2-2th,
$$
$$
\tau_\triangle(v\mathsf A^21)=-1+6t-th,\qquad
\tau_\triangle(vs^2)=2-6t,
$$
$$
\tau_\triangle[v(1+v+7e)]=1.
$$
代回 (22) 就得 (24)。没有用 $t$ 或 $h$ 的逆。

## 5. 显式常数返回、原厚度回填及范围

置
$$
L=3q_2-2q_1=12t-1.
$$
直接的普通多项式身份是
$$
\boxed{11=L^2-6L-4q_1
=(L-6)(3q_2-2q_1)-4q_1.}
\tag{25}
$$
由 (23)–(24) 的真原标签，(25) 支付整个 $f=0$ 商中的 $1$；未代入两个二次根，也未用根基或点集论证。

从第 3 节返回原环时，每次等式化简的误差都属于此前已显示的原来源：(15) 来自 $P_D$，(17) 来自 $E_D,N_D,N_w,P_D$，$\ell=1,u=0$ 来自 $E_D,N_w$，(21) 是实际 Gram 恢复，(23)–(24) 来自完整原 mean。因此所有步骤合成
$$
1=J+fB
\tag{26}
$$
其中 $J$ 属仿射列上的完整原理想；$B$ 只含已经付款的权、边、邻值差、$m,\alpha,\beta,z,R$ 的有限逆幂。第 3 节 $n$ 的逆由 (15) 的 $\beta$ 逆明确提供，没有暗加新开图。恢复规范前的 $\alpha$ 尺度，(26) 正给原 (2) 的普通逆。

本结论还准确缩小后继特殊分支。在完整仿射列的 $d=-1/2$ 闭面上，仍规范 $\alpha=1$。令 $k=2f-1$，原 (11)–(12) 给
$$
\ell=1-f,\qquad u(k-1)+3z(k+1)=0.
\tag{27}
$$
本篇 $f$ 单位性给 $k+1$ 可逆；并且
$$
(k-1)(u+3z)=-6z
$$
给 $k-1$ 可逆，再由 (27) 给 $u$ 可逆。这三个付款只陈述在该特殊闭面上；不将其外推整个仿射面。

其余 $d=-1/2$ 的原 mean/节点、$1+2d$ 非零图、一般非仿射 D 列及全部原物理多项式仍开放。本篇新增的是准确的 $f$ 单位与其普通来源，不是整个 $K_4$ 或普通不变子空间问题的完成证明。

