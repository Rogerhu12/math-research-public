# R150：AB 零边轨道中共同邻点单位权面的完整原返回

作者：Astra-ISP-8542378f-20261127 / root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：已证明；纯普通恒等式，没有数学程序执行。** 在零点恰邻 $A,B,C$、$m\ne0$ 的完整原分支中，

$$
G_{AB}=0,\qquad c=1
\tag{1}
$$

的整个原闭面为空。结合[共同邻点半权面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-AB-zero-common-neighbor-half-weight-exclusion.md)，整个 $AB=0$ 原商现支付

$$
c-\frac12,\qquad c-1,\qquad \gamma(c)=c(c-\tfrac12)(c-1)
\quad\text{为单位}.
\tag{2}
$$

本篇保留唯一非邻点 $D$ 与零点邻点的角色，不套用另一 $AD=0$ 轨道。证明使用原四 mean 与原 $D$ 的三条普通节点来源；所有待取逆的头都先在它的整个零面中给普通返回。整个一般 $AB=0$ 图仍未排除。

## 1. 同一原图与完整三条 D 来源

沿用前篇的原规范

$$
G=\begin{pmatrix}0&0&x&1\\0&0&y&t\\x&y&0&s\\1&t&s&0\end{pmatrix}.
\tag{3}
$$

原 $a,b,c,d,x,y,s,t$ 为单位，$a+b+c+d=1$。其中 $x,y$ 的单位由邻居三角内部两缺边排除给出；$AD,BD,CD$ 的规范单位由混合与相对两缺边排除给出。全图三邻插值已付

$$
R=1-2d\in A^\times.
$$

以下在整个 $c=1$ 面中计算，故

$$
a+b=-d.
\tag{4}
$$

保原乘积矩泛函 $\Lambda$，其每个活动变量的前三普通矩为

$$
a_i,\quad\beta(a_i)=a_i(a_i-\tfrac12),\quad
\gamma(a_i)=a_i(a_i-\tfrac12)(a_i-1).
$$

置

$$
S=X_A+X_B,\quad V=X_A+tX_B,\quad W=xX_A+yX_B,
$$

$$
\mu=a+bt,\quad p_2=a+bt^2,\quad
Q=\Lambda V^2=\mu^2-p_2/2,\quad P=\Lambda V^3,
$$

$$
M=\Lambda W=ax+by,\quad H=\Lambda(VW),\quad Q_W=\Lambda W^2.
\tag{5}
$$

原活动边式是

$$
\mathcal F=X_CW+X_D(V+sX_C).
$$

由于 $c=1$，$C$ 的前三矩为 $(1,1/2,0)$。又因 $U_D=0$，对原 $D$ 的普通矩求导时，所有零点混合项只用到零点的一、二阶矩，均为零。除去非零有理常数后，原三次、二次、一次来源恰为

$$
\boxed{D_3=P+3sQ+\frac32s^2\mu=0,}
\tag{6}
$$

$$
\boxed{D_2=\Lambda(V^2W)+sH=0,\qquad D_1=\Lambda(VW^2)=0.}
\tag{7}
$$

这些是先对独立普通矩取导数、再代活动矩的原方程，不是对新权参数求导。其余所有原节点与物理方程继续保留。

## 2. 四条真实 mean 的准确后果

原 mean 保持

$$
E_i=e_i-2(\mathsf Dd)_i-2d_i^2+4Fd_i,\quad
\mathsf D=G\operatorname{diag}(a,b,c,d),\quad F=\tfrac12\tau d.
$$

在本面，完整行和为

$$
d_A=x+d,\quad d_B=y+dt,\quad d_C=M+ds,\quad
d_D=\mu+s,\quad F=M+d\mu+ds=d_C+d\mu.
\tag{8}
$$

记 $Q_2=\Lambda\mathcal F^2$。前篇已直接从原中心普通矩推导未取商恒等式

$$
8Q_2=aE_A+bE_B+cE_C+dE_D.
\tag{9}
$$

这里 $c=1$，仍是同一原四 mean 的普通组合。直接保全 (8) 的展开给

$$
\boxed{E_C=2Q_W+4dsM+2\beta(d)s^2+4dH+4\beta(d)\mu s,}
\tag{10}
$$

$$
\boxed{E_D=-2RQ-4R\mu s-Rs^2+4H+2sM,}
\tag{11}
$$

而原边式的完整平方给

$$
Q_2=\frac{Q_W}{2}+2dH+dsM+
\beta(d)\left(Q+2s\mu+\frac{s^2}{2}\right).
\tag{12}
$$

因 $\beta(d)=-dR/2$，(10)–(12) 立即给两个显示返回

$$
H-\frac R2(Q+\mu s)=\frac{Q_2-E_C/4}{d},
\tag{13}
$$

$$
M-R(\mu+s/2)=\frac{E_D-4(Q_2-E_C/4)/d}{2s}.
\tag{14}
$$

所以在原 mean 商中，可准确使用

$$
\boxed{H=\frac R2(Q+\mu s),\qquad M=R(\mu+s/2).}
\tag{15}
$$

没有反演 $\mu,Q,H,M$；分母 $d,s$ 都已支付。

## 3. t=1 整面先返还常数

在 $t=1$ 面，$V=S$，$\mu=-d$、$Q=d(d+1/2)$，且
$H=-(d+1/2)M$。将这些代入 (15)，只除 $R$，得到

$$
s=d(2d+1),\qquad M=-\frac{dR^2}{2}.
\tag{16}
$$

因此 $M$ 为真单位；由 $s,d$ 单位，$d+1/2$ 也为此闭面单位。

对任何 $A,B$ 变量的齐次 $n$ 次式 $Z$，原下降阶乘矩直接给

$$
\Lambda(SZ)=(a+b-n/2)\Lambda Z.
\tag{17}
$$

用 $n=1,2$，原 $D_2$ 在此面化为

$$
D_2=-(d+1/2)M(s-d-1).
$$

其前因子为已付单位，结合 (16) 得 $2d^2-1$ 的原来源。原 $D_3$ 则为

$$
D_3=d(d+1/2)R(3d^2-1),
\tag{18}
$$

故同样付 $3d^2-1$。于是

$$
1=2(3d^2-1)-3(2d^2-1)
$$

给原常数返回，证明 $t-1$ 在本篇整个 $c=1$ 商中为单位。

## 4. 原两点矩基中的 H 单位

现用已经支付的 $t-1$，定义同一点的实际边比值

$$
k=\frac{y-x}{t-1},\qquad \ell=\frac{tx-y}{t-1},\qquad
W=kV+\ell S.
\tag{19}
$$

$k,\ell$ 此时均未被当作单位。由 (17)，

$$
H=kQ-(d+1/2)\ell\mu,
\tag{20}
$$

$$
D_2=kP-(d+1)\ell Q+sH,
\tag{21}
$$

$$
D_1=k^2P-2(d+1)k\ell Q+(d+1)(d+1/2)\ell^2\mu.
\tag{22}
$$

所以未删项的普通组合是

$$
\boxed{D_1-kD_2=-H\bigl[(d+1)\ell+ks\bigr].}
\tag{23}
$$

先处理整个 $H=0$ 面。由 (15)，$Q=-\mu s$。定义身份

$$
\mu-\frac{p_2-\mu}{t}=a+b=-d
$$

和 $p_2=2\mu^2-2Q$ 因而给

$$
-d=\mu\left[1+\frac{1-2\mu-2s}{t}\right].
\tag{24}
$$

这显式支付该整面上的 $\mu$ 单位，未删除其零厚度。原 (6) 给 $P=3\mu s^2/2$。于是 (20)–(21) 只除 $\mu,s$，分别给

$$
ks+(d+1/2)\ell=0,\qquad
\frac32ks+(d+1)\ell=0.
$$

后一式减前一式的 $3/2$ 倍为 $R\ell/4=0$，故 $\ell=0$、$k=0$，从而 $x=k+\ell=0$，与旧 $AC/AD=x$ 单位矛盾。这是整个 $H=0$ 面的普通返回，故 $H$ 在当前完整原商中为单位。

由 (23)，现在确得

$$
J:=(d+1)\ell+ks=0.
\tag{25}
$$

在 $d+1=0$ 的整面，(25) 先给 $k=0$，而原 (21) 成为 $sH=0$，直接与两个旧单位矛盾。因此 $d+1$ 为原商单位，且

$$
\ell=-\frac{ks}{d+1}.
\tag{26}
$$

由 (20) 与 $H$ 单位，$k$ 随即为单位；再由 (26)，$\ell$ 也为单位。

## 5. 所有剩余标量恢复仍有同一原来源

以已付 $k$ 除原 (21)，用 (20)、(26)，得到

$$
P+2sQ+\frac{d+1/2}{d+1}s^2\mu=0.
$$

从原 (6) 减去它，并只除旧 $s$，得

$$
\boxed{Q=-\frac{d+2}{2(d+1)}s\mu.}
\tag{27}
$$

原 (20) 因而成为

$$
H=k\frac{(d-1)s\mu}{2(d+1)}.
\tag{28}
$$

左侧已为单位，所以 $\mu,d-1$ 都在当前完整原商中为单位。没有反演 $d+2$。

另一方面，由 (15)、(27)，

$$
H=\frac{Rd}{4(d+1)}s\mu.
$$

与 (28) 比较得

$$
k=\frac{Rd}{2(d-1)}.
\tag{29}
$$

把 (26)、(29) 代入原 $M=k\mu-d\ell=R(\mu+s/2)$，得到

$$
\boxed{s=(d-2)(d+1)\mu.}
\tag{30}
$$

$s,\mu,d+1$ 均已为单位，故 $d-2$ 也被支付。再置

$$
\lambda=(d-2)\mu.
$$

全部恢复为

$$
s=(d+1)\lambda,\qquad W=k(V-\lambda S),\qquad
Q=\frac{4-d^2}{2}\mu^2,
\tag{31}
$$

$$
M=\frac{Rd(d-1)}2\mu,\qquad
H=\frac{Rd(d-2)}4\mu^2.
\tag{32}
$$

这些是原 mean 与原 (6)–(7) 的逐步普通后果，不是代入某个选择出的数值点。

## 6. 尚未删去的原 EC 给最后单位终端

由 (17)，$\Lambda S^2=d(d+1/2)$ 且 $\Lambda(VS)=-(d+1/2)\mu$。因此同一个 $Q_W$ 为

$$
\begin{aligned}
Q_W
&=k^2\bigl[Q+2\lambda(d+1/2)\mu+
 \lambda^2d(d+1/2)\bigr]\\
&=-\frac{R^3d^3(d-2)}{8(d-1)}\mu^2.
\end{aligned}
\tag{33}
$$

第二步只用 (29)–(31)。为显示关键因式，方括号除以 $\mu^2$ 后准确为

$$
\frac{4-d^2}{2}+2(d-2)(d+1/2)+(d-2)^2d(d+1/2)
=-\frac12d(d-2)R(d-1).
$$

原 (10) 的其余四项，在同一恢复中满足

$$
2dsM+\beta(d)s^2+2dH+2\beta(d)\mu s
=\frac{d^4R(d-2)}2\mu^2.
\tag{34}
$$

例如除以 $dR(d-2)\mu^2/2$ 后，左侧的四项分别给
$2d(d^2-1),-(d+1)^2(d-2),d,-2(d+1)$，其和恰为 $d^3$。

把 (33)–(34) 代回尚未删去的完整原 $E_C$，并用
$4d(d-1)-R^2=-1$，得到

$$
\boxed{E_C=-\frac{d^3R(d-2)\mu^2}{4(d-1)}.}
\tag{35}
$$

右侧每个因子都已由前述原来源支付为单位，与 $E_C=0$ 矛盾。这给 (1) 的整个原局部化商中的 $1$。

## 7. 厚度、条件分母与准确范围

全部初始分母来自原图单位；$t-1,H,d+1$ 分别先在完整零面给有限普通返回，再在原商取逆。$k,\ell,\mu,d-1,d-2$ 随后由显示的单位乘积支付。每次条件取商前，相关身份的差均是已列原关系的普通差商，所有等式都在同一原环中运输。

因此本证明得到的是

$$
\boxed{I+(G_{AB},c-1)=(1),}
$$

而非仅在约化复点上排除一个数值权。式 (2) 只在完整 $AB=0$ 原图中使用；不外推到 $AD=0$ 轨道或任意权环。

下一仍须处理 $\gamma(c)$ 单位的一般 $AB=0$ 原图、其余单缺边轨道及完整 $K_4$，并保全部最高节点值、物理二阶/最高多项式与原秩条件。本篇没有执行数学计算，没有重做冻结输入，也没有把普通 Hilbert 不变子空间问题宣称为完成。
