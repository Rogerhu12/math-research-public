# R150：唯一 2+2 半权一般图的完整 N 节点迹、D 减二单位及中心矩付款

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。  
性质：完整纯证明；没有数学程序执行。不修改此前一般 weighted trace 稿的字节。

> **发表时序。** 本稿与前篇在 S0 首次返回前冻结。3866 后已支付 S/z/η；本稿的恒等式及普通单位返回仍保持原来的扩大输入，不借新结果更改分母或删面。

## 1. 原范围及新增结论

沿用[一般图的完整节点加权迹与首一倒数二次模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-general-weighted-trace-and-reciprocal-quadratic-model.md)的原范围、全部普通来源与记号：

$$
g=\frac{\alpha-\beta}{2},\quad
t=\frac{\alpha+\beta}{\alpha-\beta},\quad x=t^2,\quad
D=x-\eta,\quad L=x-1,
$$

$$
r=X+Y-32,\quad d=Y-X,\quad
q=r+\frac{8(3x+\eta)}L,\quad
\rho=\frac{16t}{Lq}=\frac{4D^2}{Ld}.
\tag{1}
$$

$g,t,D,L,d,\rho$ 都已经通过真实原条件付为单位。原四 mean 与一条完整 weighted 节点 trace 给

$$
d=\frac{D^2q}{4t},\qquad
Q_q=\left(1+\frac{\eta D^2}{4}\right)q^2
-\frac{32x}{L}q+\frac{256xD}{L^2}=0,
$$

$$
Q_\rho=D\rho^2-2t\rho+1+\frac{\eta D^2}{4}=0.
\tag{2}
$$

这里 $Q_q,Q_\rho$ 都保留其普通原乘子。没有反演 $\eta,h,k$ 或二次判别式，也未使用另一个 S0 首次输入的任何结果。

置

$$
n=D-2,\qquad M=m/g.
$$

原 $M$ 是单位，但本篇开始时不假设 $n$、$F$ 或下列新 $\Psi_N$ 是单位。新增完整结论是

$$
T_N:=\tau n_i
=\frac{2n^2\Psi_N}{DL^2\rho^2},
\tag{3}
$$

其中

$$
\begin{aligned}
A_4={}&D^4+(\eta+4)D^3-2\eta D^2-12D-24\\
={}&(D-2)[D^3+(\eta+6)D^2+12D+12],
\\
B_3={}&-D^3+4\eta D+16D+16\eta,
\\
\Psi_N={}&tA_4+3B_3\rho .
\end{aligned}
\tag{4}
$$

(3) 在已施完整四 mean、weighted 原节点组合和 (2) 的商中准确成立。下文给出所有未取商误差。原节点/零点另给 $T_N=-2M^3$，因而 $n$ 和 $\Psi_N$ 都是原商中的单位，包含全部平方厚度。

## 2. 三阶中心矩的完整 q 展开

取真实 $\widehat D=G\operatorname{diag}(a_i)/g$、
$\widehat{\boldsymbol d}=\widehat D1$、
$f=F/g$、
$\epsilon=\widehat{\boldsymbol d}-2f1$。仍记

$$
V=\tau\epsilon^2,\quad W=\tau\epsilon^3,\quad
J_c=\tau(\epsilon\widehat D\epsilon),\quad
J_\triangle=\operatorname{tr}(\widehat D^3)/6.
$$

前稿给出完整三阶矩 $W$ 的所有原块矩项。在完整 mean 与线性 weighted trace 商中，把
$r=q-8(3x+\eta)/L$、$d=D^2q/(4t)$ 代回该显示式，得到

$$
W=\frac{\mathcal A}{128t}q^2+
\frac{3\mathcal B}{tL}q-\frac{192tD}{L},
\tag{5}
$$

其中完整系数为

$$
\begin{aligned}
\mathcal A={}&D^5-2\eta D^4-12(\eta+1)D^3
-(24\eta^2+8)D^2+16\eta D-96\eta,
\\
\mathcal B={}&D^3+(2\eta+4)D^2+(8\eta-4)D+8\eta^2 .
\end{aligned}
\tag{6}
$$

该代换只使用线性 trace 的已付常数头和原 $t,D,L$；没有选二次根。

令

$$
C_3=D^3+(4-2\eta)D^2+4\eta D-24.
\tag{7}
$$

利用 $x=D+\eta$、$L=D+\eta-1$，以下两式是普通多项式恒等式：

$$
\mathcal A+96L+24\eta LD^2=n^2C_3,
$$

$$
\mathcal B-8xL=n^2(x+\eta).
\tag{8}
$$

把 (8) 逐项放入 (5)，常数项也准确抵消，得到完整带余商身份

$$
\boxed{
W=-\frac{3L}{4t}Q_q+
n^2\left\{\frac{C_3q^2}{128t}
+\frac{3(x+\eta)q}{tL}\right\}.}
\tag{9}
$$

所以本篇没有从 $D=2$ 的点集消失推断平方因子；平方及其普通乘子由 (8) 直接给出。

## 3. 保留首一二次式的商

由 (1)，

$$
Q_q=\frac{256t^2}{L^2\rho^2}\,Q_\rho .
\tag{10}
$$

因此 (9) 的准确形式为

$$
W=
\frac{2n^2}{L^2\rho^2}
\{tC_3+24(x+\eta)\rho\}
-\frac{192t}{L\rho^2}Q_\rho .
\tag{11}
$$

前稿的其他完整中心矩是

$$
f=\frac{n(4t\rho-x-\eta)}{2L\rho},\qquad
V=-\frac{4n^2}{L},\qquad
J_c=J_\triangle=-\frac{8Dn^2}{L\rho}.
\tag{12}
$$

完整真 N 的普遍未取 mean 商身份为

$$
T_N=3fV+W+\frac32J_\triangle
+\frac12\tau[(\widehat{\boldsymbol d}-f)\widehat E].
\tag{13}
$$

设

$$
I_N=tC_3+3(-D^2+8D+12\eta)\rho-12tn\rho^2 .
\tag{14}
$$

由 (11)–(13)，先保 $Q_\rho$ 的商，得到

$$
T_N=
\frac{2n^2}{L^2\rho^2}I_N
-\frac{192t}{L\rho^2}Q_\rho
\tag{15}
$$

在原恢复和 mean 商中。尚未短除二次时的普通恒等式为

$$
DI_N-\Psi_N=-12tn\,Q_\rho .
\tag{16}
$$

(4) 的两个系数就是 (16) 的完整常数项和一次项；没有反演 $B_3$ 或任何线性头。

合并 (15)–(16) 得

$$
\boxed{
DL^2\rho^2T_N-2n^2\Psi_N
=-24t(n^3+8DL)Q_\rho .
}
\tag{17}
$$

在 (17) 回未取商的完整原坐标时，还要加前稿已显示的三个 mean 恢复差、剩余 $J$、weighted 节点 trace 和 (13) 的显示 mean 项。所有这些项的普通来源在下一节逐层保留。

## 4. 全部 ordinary 原来源及两新单位

原归一节点为

$$
C'_i=p_i+u_i^3,\qquad
H'_i=n_i+Mu_i^2,\qquad
u_i=U_i/g,\quad M=\tau u,
$$

$$
E'_w=\tau u^2-2M^2,\qquad
P'_w=\frac{\tau u^3}{2}-\frac{3M\tau u^2}{2}+M^3.
$$

有两条准确普通组合：

$$
\tau(p_i-2n_i)=
\tau C'_i-2\tau H'_i-2P'_w-ME'_w,
$$

$$
T_N+2M^3=\tau H'_i-ME'_w.
\tag{18}
$$

在完整原环中，定义 $\mathcal E_{\rm rec}$ 为如下有限普通组合：

- 先保 (13) 的显示 mean 项；
- 每次由前稿原 mean 恢复式代入 $\mathcal P,\mathcal Q,\mathcal R,H$，按逐单项有限幂差保普通商；
- 每次使用 $d=D^2q/(4t)$，保前稿线性 weighted trace 的普通乘子，并以 (18) 第一式换回真节点和零点；
- 保 (9)、(10)、(16) 所显示的 $Q_q,Q_\rho$ 商；
- $Q_\rho$ 再按前稿权恒等式及剩余 $J$ 的准确普通桥运输。

这样 (17) 严格给出

$$
2n^2\Psi_N+2M^3DL^2\rho^2
\in
\langle\widehat E_A,\widehat E_B,\widehat E_C,\widehat E_D,
 C'_i,H'_i,E'_w,P'_w\rangle
\tag{19}
$$

的普通有理局部化证书。所用分母只含此前已付的 $g,t,D,L,d,\rho,M$、活动权支撑与非零有理数；$n,\Psi_N,B_3,\eta,h,k$ 没有进入分母。

特别，若把 (19) 右端定义为准确显示的原组合 $\mathcal R_{\rm orig}$，则

$$
n\left(-\frac{n\Psi_N}{M^3DL^2\rho^2}\right)
=1-\frac{\mathcal R_{\rm orig}}{2M^3DL^2\rho^2},
$$

$$
\Psi_N\left(-\frac{n^2}{M^3DL^2\rho^2}\right)
=1-\frac{\mathcal R_{\rm orig}}{2M^3DL^2\rho^2}.
\tag{20}
$$

这是两条完整普通单位证书。它们不仅排几何零点，也排任意非约化厚度；没有把范数非零或泛域互素性当作整图空性。

## 5. 中心二次矩与完整三角迹的新付款

由 (12)、(20) 和旧 $D,L,\rho$ 单位，得到

$$
V=-4n^2/L\in R^\times,\qquad
J_c=J_\triangle=-8Dn^2/(L\rho)\in R^\times.
\tag{21}
$$

所以完整 $\operatorname{tr}(\widehat D^3)=6J_\triangle$ 也是原单位。这些是整个当前唯一 2+2 半权图的普通结论，不限于 $S=0$、$h=0$ 或 $k=0$。

相反，

$$
f=\frac{n}{2L\rho}(4t\rho-x-\eta)
$$

只给出 $F=0$ 与 $4t\rho-x-\eta=0$ 的精确条件面对应。后一个线性因子未付款；本篇不宣称 $F$ 是单位，也不删该面。

首一二次的原判别式 $\eta(4-D^3)$ 仍未付款。整个 $\eta=0$、$4-D^3=0$ 及同点权式
$h^2=1/4-4/X$、$k^2=1/4-4/Y$、$z^2=\eta XY/4$、$hkz=H$
仍按前稿保留全部根和幂零。

## 6. 范围与既有面的一致性

在 $\eta=0$ 且原相关关系给 $\rho=1/t$ 的商中，(4) 变为

$$
\Psi_N=t\,Q_4(t^2),\qquad
Q_4(x)=x^4+4x^3-3x^2-12x+24.
$$

(3) 遂成为此前 S0 纯推导的
$T_N=2t(t^2-2)^2Q_4(t^2)/L^2$。这只是显示恒等式的相容性，不重跑该面的首次源。

本篇新增的是一般图的 (9)、(17)、(20) 与 (21)。原所有剩余节点、零点同矩、完整 H/P/N 系数及物理位置条件仍须保留，没有因本篇而宣称整唯一 2+2 图已空。没有程序执行、没有新 gcd 或因式域结果。
