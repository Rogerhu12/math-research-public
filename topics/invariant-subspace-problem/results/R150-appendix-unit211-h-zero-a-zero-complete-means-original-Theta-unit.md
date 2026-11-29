# unit211 的 a=h=0 图：完整 PB/NB 与四个真实 mean 支付 Θ_B 单位

日期：2026-11-29（UTC）。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明，没有数学执行。** 本篇在原 $a=h=0$、$t$ 单位图中证明 $\Theta_B$ 是原商单位。使用的是完整 $P_B,N_B,E_B$ 及真实 $E_0,E_1,E_C$，不增加 NV 头为零的条件，也不使用某个未返的计算。证明在 $\Theta_B=0$ 的整个原商中得到 $s^2=0$，而原 $q=\kappa s$ 已为单位；因此厚度直接由普通恒等式排除。

本篇不证明整个 $a=h=0$ 图为空，不把任何形式偏导另添为原条件。

## 1. 原范围与既有普通恢复

沿用
[原 PB/NB/EB 的 J 单位及同点二次模型](R150-appendix-unit211-h-zero-a-zero-original-NB-PB-mean-joint-head-unit-and-two-quadratic-model.md)
与
[完整两均值的首一 s² 及 NV 一次式](R150-appendix-unit211-h-zero-a-zero-true-mean-monic-s-square-and-original-NV-linear-model.md)
的原定义。这里
$$
a=h=0,\quad b+c=1,\quad B=bc,\quad d=c-b,
$$
$$
G=\begin{pmatrix}0&0&p&q\\0&A_1&r&s\\p&r&0&t\\q&s&t&0\end{pmatrix}.
$$
原 $b,c,t,p,q,p-q,P_0$ 及 $d$ 为单位；$d$ 的来源是
$$
2P_0=bc\,d(p-q)^3.
$$
完整 $P_B,N_B,E_B$ 已支付 $r,J_B$。这些实际单位是本篇唯一初始局部化；没有使用 $A_1$ 单位。

置
$$
m=r+ct,\qquad X=p-m,\qquad
J_B=X^2+2btX+r^2+Bt^2,
$$
$$
\Theta=\Theta_B=d(2rX-2crt-cdt^2),\qquad
U=\frac{(2X+t)\Theta}{J_B},
$$
$$
q_*=\frac{\Theta-2XU}{2cr},\qquad
\kappa=\frac{p-t}{r}.
\tag{1}
$$
原同点恢复差为
$$
R_A=A_1-(U-2cs),\qquad
R_q=q-(q_*+\kappa s).
\tag{2}
$$
前篇已给它们对完整 $P_B,N_B,E_B$ 的普通来源。任一原多项式减去 (2) 的代入值，依次按 $A_1$、$q$ 作普通差商即可返回 $R_A,R_q$；没有泛域消元的剩余分母。

记当前完整原理想为 $I$。目标是准确证明
$$
\boxed{I+(\Theta)=(1).}
\tag{3}
$$

## 2. 在整 Θ=0 商中先支付同点条件单位

本节及以下直到最后都在 $I+(\Theta)$ 的商中推导；每个新单位均在该商中明确支付，不外推到未加 $\Theta$ 的大环。

由 (1)、(2)，有
$$
U=0,\qquad q_*=0,\qquad A_1=-2cs,\qquad q=\kappa s.
\tag{4}
$$
因为 $q$ 是原单位，$\kappa$ 与 $s$ 都是该商单位。普通身份是
$$
1=\frac{\kappa}{q}s+\frac{q-\kappa s}{q},
\qquad
1=\frac{s}{q}\kappa+\frac{q-\kappa s}{q}.
\tag{5}
$$
所以不是预先删除 $\kappa=0$ 或 $s=0$。

在 (4) 上，完整原 $2f=2bm$、$u=bp+c\kappa s$、$d_1=br-cs$。使用真正的双数交叉式
$$
E_1=2\tau(g_0g_1)-2\tau(\mathbf d g_1)-4ud_1+4fd_1
$$
及简单 mean
$$
E_C=\tau(g_C^2)-2\tau(\mathbf d g_C)-2d_C^2+4fd_C,
$$
得到以下完整普通组合：
$$
\boxed{
E_1+cE_C
=4c\{(1+2c)\kappa-1\}s^2+b\Theta.
}
\tag{6}
$$
这里的式子在 (4) 的两恢复差商之后成立，未先删任何 $s$ 次数。为核对常数项，直接有
$$
[E_1]_{s^0}=2bd\,rX,\qquad
[E_C]_{s^0}=bd\,t(t-2m),
$$
所以两常数的和确为
$$
bd\{2rX+ct(t-2m)\}=b\Theta.
$$
一次项分别是 $2bc(2X+t)s$ 与 $-2bc(2X+t)s$；二次项给 (6)。

由 (5)、(6)，
$$
K_\theta:=(1+2c)\kappa-1=0.
\tag{7}
$$
因此 $1+2c$ 也在当前商中为单位。

引入纯权坐标
$$
\rho=-\frac1c.
$$
准确地
$$
c=-\frac1\rho,\quad
b=\frac{\rho+1}{\rho},\quad
d=-\frac{\rho+2}{\rho},\quad
\kappa=\frac{\rho}{\rho-2}.
\tag{8}
$$
这里 $\rho,\rho+1,\rho+2$ 分别由原 $c,b,d$ 支付，而 $\rho-2$ 由 (7) 与 $\kappa$ 单位支付。所有替换均有以下普通关系：
$$
c\rho+1=0,\quad b\rho-\rho-1=0,\quad
d\rho+\rho+2=0,\quad
(\rho-2)\kappa-\rho=\rho K_\theta.
\tag{9}
$$
没有把 $\rho^2-4\rho+1$ 或任何新多项式反演。

## 3. 同一点的 PB 与 Θ：真正二次和一次余式

用旧 $t$ 单位归一
$$
x=\frac rt,\qquad y=\frac Xt.
$$
因为 $X=(\kappa-1)r+bt$，(8) 给
$$
\boxed{
y=\frac{2x}{\rho-2}+\frac{\rho+1}{\rho}.
}
\tag{10}
$$
完整 $\Theta$ 在同一点为
$$
\frac{\Theta}{t^2}=d\{2x(y-c)-cd\}.
$$
因此定义
$$
Q=4\rho^2x^2+2\rho(\rho^2-4)x-(\rho^2-4),
\tag{11}
$$
有完整普通来源
$$
\boxed{
Q=\frac{\rho^2(\rho-2)}{dt^2}\,\Theta.
}
\tag{12}
$$
(12) 使用 (9)、(10) 的已付差式。$Q$ 的二次头 $4\rho^2$ 是已证明的单位。

原 $P_B$ 没有换成别的点值：
$$
\Pi=\frac{2P_B}{t^3}
=3xy^2-x^3-3Bx-Bd,\qquad
B=-\frac{\rho+1}{\rho^2}.
\tag{13}
$$
记
$$
D=\rho^2-4\rho+1,\qquad A=\rho^2-4,\qquad
L=2\rho D x-(\rho-2)^2.
\tag{14}
$$
按 $Q$ 的单位二次头作一次普通短除，有
$$
\boxed{
\Pi=(\chi_1x+\chi_0)Q
-\frac{\rho+2}{8\rho(\rho-2)}\,L,
}
\tag{15}
$$
其中完整商系数为
$$
A_3=\frac{8+4\rho-\rho^2}{(\rho-2)^2},
\qquad
A_2=\frac{12(\rho+1)}{\rho(\rho-2)},
$$
$$
\chi_1=\frac{A_3}{4\rho^2},\qquad
\chi_0=\frac{A_2}{4\rho^2}-\frac{A_3A}{8\rho^3}.
\tag{16}
$$
例如 (10) 代入后，$\Pi$ 的 $x^3,x^2$ 系数恰为 $A_3,A_2$，(16) 是通常长除法的两个商系数；(15) 同时保留余式的全部一次和常数项。

$\rho+2$ 已付，所以 (15) 给 $L$ 的完整原来源。这个步骤没有倒 $D$，也没有把 $L$ 的未知一次头当单位。

## 4. 不倒一次头的普通纯权三次来源

置
$$
R=4\rho^3-12\rho^2-9\rho-2.
\tag{17}
$$
以下是未取商的普通多项式恒等式：
$$
\boxed{
D^2Q-
L\{2\rho D x+(\rho-2)^2+AD\}
=(\rho-2)R.
}
\tag{18}
$$
验证可将 $2\rho D x$ 记作 $a$、$(\rho-2)^2$ 记作 $b$：左侧消去 $(a-b)(a+b+AD)$ 后，只剩
$$
b^2+ADb-AD^2
=(\rho-2)\{(\rho-2)^3+3(\rho+2)D\}
=(\rho-2)R.
$$
$\rho-2$ 已付，因此 (18) 返回 $R$，并保留 $D=0$ 的整面。

又有
$$
R=4(\rho+1)D+3(\rho-2).
\tag{19}
$$
定义
$$
X_{\rm lin}=3\rho x+2(\rho+1)(\rho-2).
$$
则另一条完全普通的身份为
$$
\boxed{
2\rho xR-4(\rho+1)L
=2(\rho-2)X_{\rm lin}.
}
\tag{20}
$$
所以原 $P_B,\Theta$ 与 (7) 的同点商给
$$
R=0,\qquad X_{\rm lin}=0.
\tag{21}
$$
(18)、(20) 就是这两个条件的完整原标签；没有执行一个 $\rho$ 消元或选择 $R$ 的根。

## 5. 完整 E0/EC 的同点差，直接返回 s²

保留原 $E_0$：
$$
E_0=bp^2+cq^2-2\{bpm+cq(s+bt)\}-2u^2+4fu.
$$
在 (4) 中，$f=bm$、$q=\kappa s$。完整展开为
$$
\boxed{
E_0=bd\,p(p-2m)-2B\kappa(2X+t)s
-c\kappa(d\kappa+2)s^2,
}
\tag{22}
$$
而真实 $E_C$ 的完整式为
$$
\boxed{
E_C=2(\kappa-1)s^2-2b(2X+t)s
+bd\,t(t-2m).
}
\tag{23}
$$
所有一次项在 $E_0-c\kappa E_C$ 中精确抵消。由 (7)，
$$
\boxed{
E_0-c\kappa E_C=-c\kappa s^2+bd\,t^2J,
}
\tag{24}
$$
其中
$$
J=\left(\frac pt\right)\left(\frac{p-2m}{t}\right)
-c\kappa\left(1-\frac{2m}{t}\right).
$$
以 $p/t=1+\kappa x$、$m/t=x+c$ 和 (8) 代入，得到全部系数
$$
\boxed{
J=\frac{\rho(4-\rho)}{(\rho-2)^2}x^2
+\frac4{\rho-2}x
+\frac{(\rho+2)(\rho-1)}{\rho(\rho-2)}.
}
\tag{25}
$$
该二次式有如下精确普通分解：
$$
\boxed{
J=
\frac{4-\rho}{4\rho(\rho-2)^2}Q
+\frac16X_{\rm lin}
-\frac{R}{12(\rho-2)}.
}
\tag{26}
$$
可以先按 $Q$ 除法，余式为
$$
\frac{\rho x}{2}+\frac{3(\rho+2)}{4(\rho-2)};
$$
再用 $4(\rho+1)(\rho-2)^2-9(\rho+2)=R$ 即得 (26)。

由于 $c\kappa=-1/(\rho-2)$，(24)–(26) 给出所需的完整原返回：
$$
\boxed{
\begin{aligned}
s^2={}&(\rho-2)E_0+E_C\\
&-bd\,t^2\left\{
\frac{4-\rho}{4\rho(\rho-2)}Q
+\frac{\rho-2}{6}X_{\rm lin}
-\frac{R}{12}
\right\}.
\end{aligned}
}
\tag{27}
$$
每项都已由 (12)、(15)、(18)、(20) 运输回完整原式。未显示的恢复差严格是 (2)、$U$、$q_*$、(7)、(9)、(10) 的普通倍数；它们的来源已逐项给出。没有把 $Q=0$ 或纯权三次只当数值条件。

## 6. 普通单位证书与范围

由 (27)，$s^2$ 属于 $I+(\Theta)$。原 $q$ 为单位，而 (4) 保留 $q-\kappa s$ 的原来源，故有完整恒等式
$$
\boxed{
1=q^{-2}\{\kappa^2s^2+(q-\kappa s)(q+\kappa s)\}.
}
\tag{28}
$$
把 (27) 及之前所有显示普通组合代入，得到 (3)。条件单位 $s,\kappa,\rho-2$ 的来源已在 (5)、(7)、(9) 支付；清除它们时可用这些普通逆的来源替代，因此不会丢失原整零面或 nilpotent 增厚。

最终
$$
\boxed{\Theta_B\in(\mathcal O/I)^\times.}
\tag{29}
$$
等价地，原 $P_B$ 的显示系数组合
$$
\Theta_B=\frac{d}{3b}\{\mathcal P_p+\mathcal P_t\},
\qquad \mathcal P=2P_B,
$$
现在由完整 $N_B$ 与四条真实 mean 联动支付为单位；这些形式偏导自身从未被添为原方程。

本证明不使用 $N(V)$、$\lambda,k,w$ 的额外零面，也不支付 $(2X+t)$ 或 $U$ 为全图单位。原关系
$$
J_BU=(2X+t)\Theta_B
$$
仅说明在当前完整原商中，$U$ 与 $2X+t$ 关联；两者若继续研究，必须保它们的共同整零面。其它原 $N/P$、双点 jet、完整物理最高／二阶系数及原 $U_0$ 尺度始终保留。本篇没有数学执行，没有恢复任何旧冻结尾。
