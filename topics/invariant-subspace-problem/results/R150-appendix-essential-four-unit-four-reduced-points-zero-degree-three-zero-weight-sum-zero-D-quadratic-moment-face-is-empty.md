# R150：零权和、零 D 中心二次值面的同 m 加权节点普通排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**结论。** 在原三邻、$m\ne0$、完整活动 $K_4$ 中，整个闭面
$$
n=1-d=0,\qquad Q=\mu^2-\frac12\tau_\triangle T^2=0
$$
为空。这里 $T_i=G_{iD}$、$\mu=\tau_\triangle T$。前稿已在该面普通支付 $\mu,h,\kappa,W$ 为单位；本篇用完整原 $P/N$ 的同一个加权节点身份给
$$
\tau_\triangle(P-2N)=-\kappa hW,
$$
从而普通返回 $1$。因此在整个 $n=0$ 原商中，$Q$ 是单位。本篇不排除一般 $n=0$ 面，不执行数学程序。

## 1. 完整前置与同一真三点代数

只引用[零权和、零 D 中心二次值面的全 mean 恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-zero-D-quadratic-moment-original-recovery-and-kappa-unit.md)。该文来自原完整 mean，保留所有 nil 厚度，并先由整个 $n=\mu=0$ 面排除支付 $\mu$。按原齐次尺度规范 $\mu=1$ 后，
$$
d=1,\qquad
F_T(x)=x^3-(\kappa+2)x^2+2\kappa x-W,\qquad F_T(T)=0.
\tag{1}
$$
其中 $W=T_AT_BT_C$ 为原三条 D 边的乘积单位。

设
$$
e=T^2-2T,\qquad \xi=\frac{2\kappa}{3},\qquad
\mathcal D=W+\frac12\xi^2(\xi-2).
\tag{2}
$$
$\xi$ 只是恢复参数，不是原权。全 mean 已普通给
$$
\lambda=2f=-\xi h,\qquad
C:=27Wh^2+4\kappa^2(\kappa-3)h^2+9
=9(1+3\mathcal D h^2)=0.
\tag{3}
$$
前稿另完整排除 $h=0$ 和 $\kappa=0$；所以 $h,\kappa,W$ 均为当前原商中的单位。本篇不额外反演 $\mathcal D$。

真基 $(1,T,e)$ 的 Gram 仍为
$$
H=\begin{pmatrix}0&1&0\\1&2&0\\0&0&W\end{pmatrix}.
\tag{4}
$$
$\det H=-W$ 已付，故下面的基和求迹均覆盖原整个面，没有先假设点泛型互异。全部真实权矩由 (1) 给
$$
\begin{array}{c|rrrrrrr}
j&0&1&2&3&4&5&6\\ \hline
\tau_\triangle T^j&
0&1&2&4&8+W&16+(\kappa+4)W&
32+(\kappa^2+4\kappa+12)W
\end{array}.
\tag{5}
$$

## 2. 保留 D 点的原行、原算子与二次节点

令 $\mathsf A$ 为内部三点的真实加权 Gram 算子。由前稿的完整恢复及 (3)，
$$
\mathsf A=h\mathsf B,\qquad
\mathsf B=
\begin{pmatrix}
\xi&2\xi-2W&-\xi W\\
-\xi&-\xi&W\\
1&2-\xi&0
\end{pmatrix}.
\tag{6}
$$
完整四点算子和度数为
$$
\mathsf D_{\rm full}=
\begin{pmatrix}h\mathsf B&(0,1,0)^{\mathsf T}\\(1,2,0)&0\end{pmatrix},
\qquad H_{\rm full}=H\oplus1,
\tag{7}
$$
$$
d_\triangle=T+hq(T),\qquad d_D=1,\qquad F=1-\xi h/2,
$$
$$
q(x)=x^2-(\xi+2)x+\xi.
\tag{8}
$$

对一个真实三角点 $x=T_i$，定义
$$
r_0(x)=-2W+\xi x-\xi(x^2-2x),\qquad
r_2(x)=x-\xi.
$$
该原行 $X=G_i$ 的前三基坐标和 D 坐标准确是
$$
X=\bigl(h r_0(x),\,h q(x),\,h r_2(x),\,x\bigr).
\tag{9}
$$
下文只为排版省略 $(x)$。

计算原 $N$ 时会出现
$$
\mathsf Bq=\xi(W-\xi)+WT+\xi(\xi-1)e,
\qquad
(\mathsf BT)(x)=r_0+2q.
\tag{10}
$$
所有这些是同一个原 $\mathsf A,\mathsf D_{\rm full}$ 的乘法，不是一个辅助三点问题。

原节点函数保完整定义：
$$
P(X)=\frac12\tau X^3-\frac32(\tau X)\tau X^2+(\tau X)^3,
\tag{11}
$$
$$
N(X)=\frac12\tau((d_{\rm vec}-F1)X^2)
-(\tau X)\tau(d_{\rm vec}X)+F(\tau X)^2+\frac14\tau(X\mathsf D_{\rm full}X).
\tag{12}
$$
这里 (11)–(12) 的 $\tau$ 均作用在全部四个实际活动点上；只有最后对节点函数求和时才用 $\tau_\triangle$。

具体地，若
$$
R_x(y)=r_0+qy+r_2(y^2-2y),
$$
则
$$
\tau X=hq+x,\qquad
\tau X^2=h^2(2r_0q+2q^2+Wr_2^2)+x^2,
$$
$$
\tau(d_{\rm vec}X)
=h^2(\mathsf Bq)(x)+h(r_0+2q)+x,
$$
$$
\tau(X\mathsf D_{\rm full}X)
=h^3(r_0,q,r_2)H\mathsf B(r_0,q,r_2)^{\mathsf T}
+2xh(r_0+2q).
\tag{13}
$$
最后一项是完整的 D 交叉项，不能丢掉。

## 3. 原 P/N 的有限展开

在真实三点代数 (1) 内写
$$
P=h\mathcal P_1+h^2\mathcal P_2+h^3\mathcal P_3,\qquad
N=h\mathcal N_1+h^2\mathcal N_2+h^3\mathcal N_3.
\tag{14}
$$
直接将 (9)、(13) 代入 (11)–(12)，得到
$$
\mathcal P_1=\frac32qx^2,\qquad
\mathcal P_2=-3xr_0q-\frac32xWr_2^2,
$$
$$
\begin{aligned}
\mathcal P_3={}&\frac32r_0^2q+\frac32Wr_0r_2^2
+\frac32Wq^2r_2\\
&+\frac32(\kappa-1)Wqr_2^2
+\frac12\kappa(\kappa-2)Wr_2^3,
\end{aligned}
\tag{15}
$$
以及
$$
\mathcal N_1=-\frac12xr_0-\frac14\xi x^2,
$$
$$
\mathcal N_2=\frac12r_0^2+Wqr_2+\frac12(\kappa-1)Wr_2^2
-x(\mathsf Bq)(x)-\xi qx,
$$
$$
\begin{aligned}
\mathcal N_3={}&-\frac34\xi r_0^2-\xi r_0q-\xi q^2
+\frac32Wr_0r_2+Wqr_2\\
&+\frac38\xi(\xi-2)Wr_2^2-q(\mathsf Bq)(x).
\end{aligned}
\tag{16}
$$

说明 (16) 中 D 交叉项的运输。原
$\tau_\triangle R_x^2=2r_0q+2q^2+Wr_2^2$，
而
$$
H\mathsf B=
\begin{pmatrix}
-\xi&-\xi&W\\
-\xi&-2W&(2-\xi)W\\
W&(2-\xi)W&0
\end{pmatrix}.
$$
把 (13) 的 $2xh(r_0+2q)$、(8) 的 $F$ 和 D 点的 $x^2$ 全部保留，$h$ 次项恰为 $\mathcal N_1$；其余两次项就是 (16)。这里没有提前使用 $C=0$，也没有对 $h$ 作渐近展开；(14) 是有限多项式恒等式。

## 4. 六个原加权系数与完整 mean 误差

使用 (5)，(15)–(16) 给
$$
\tau_\triangle\mathcal P_1=\frac32W-3\xi,\qquad
\tau_\triangle\mathcal N_1=W-\frac32\xi,
$$
$$
\tau_\triangle\mathcal P_2=6\xi^2-3(\xi+2)W,\qquad
\tau_\triangle\mathcal N_2=3\xi^2-\frac32(\xi+2)W,
\tag{17}
$$
$$
\begin{aligned}
\tau_\triangle\mathcal P_3={}&
\frac{9\xi-15}{2}W^2\\
&+\frac{9\xi^4-33\xi^3+36\xi^2+12\xi}{4}W-3\xi^3,
\end{aligned}
$$
$$
\begin{aligned}
\tau_\triangle\mathcal N_3={}&-3W^2
+\frac{-6\xi^3+15\xi^2+6\xi}{4}W-\frac32\xi^3.
\end{aligned}
\tag{18}
$$
这些只需真实六阶矩。比如
$$
\tau_\triangle(r_0^2q)
=\xi^2\left(\frac34\xi^2-3\xi+5\right)W-2\xi^3,
$$
$$
\tau_\triangle(r_0r_2^2)=(3\xi-4)W+\xi(\xi-2)^2,
$$
$$
\tau_\triangle(q^2r_2)=\xi^2-\frac32\xi W,
\quad
\tau_\triangle(qr_2^2)=W-\xi^3+2\xi^2-2\xi,
$$
$$
\tau_\triangle r_2^3=3\xi^2-6\xi+4.
\tag{19}
$$
代入 (15) 就给 (18) 的第一式；(16) 与同一矩表给第二式。

因此三个差系数准确为
$$
\tau_\triangle(\mathcal P_1-2\mathcal N_1)=-W/2,\qquad
\tau_\triangle(\mathcal P_2-2\mathcal N_2)=0,
$$
$$
\tau_\triangle(\mathcal P_3-2\mathcal N_3)
=\frac32(3\xi-1)W\mathcal D.
\tag{20}
$$
结合 $3\xi=2\kappa$，得到**保留原 mean 的完整误差身份**
$$
\boxed{
\tau_\triangle(P-2N)+\kappa hW
=\frac{hW(2\kappa-1)}{18}\,C.}
\tag{21}
$$
(21) 在前稿已付的 $K=3\lambda+2\kappa h=0$ 恢复商中是普通恒等式。前稿明确给出 $K$ 与 $C$ 对全部原 mean 的普通回填，故这里没有把某条只在点集成立的关系当来源。

## 5. 同一个原 m 返回单位

原三个节点保
$$
C_i=P_i+8m^3v_i^3,\qquad H_i=N_i+4m^3v_i^2.
$$
原三矩给
$\tau_\triangle v^3=\tau_\triangle v^2=1/2$，因此
$$
\tau_\triangle(P-2N)
=\tau_\triangle(C-2H)-8m^3
\bigl(\tau_\triangle v^3-\tau_\triangle v^2\bigr)
\tag{22}
$$
是全部原节点和原矩的普通来源。这里左边的 $P,N$ 就是 (11)–(12) 的完整原函数，原 $m$ 始终是同一个，没有给三点分别选择根。

(21)–(22) 加上完整 mean 来源 $C=0$，给 $\kappa hW=0$。前稿已普通支付三个因子为单位，故明确返回
$$
\boxed{
1=\frac{2\kappa-1}{18\kappa}\,C
-\frac{\tau_\triangle(P-2N)}{\kappa hW}.}
\tag{23}
$$
所有分母均有已刊普通单位来源。将其各自的原逆关系回填，(23) 就是同一个原理想中的普通单位证书；不取 radical、不选三次根，也不删除任何 nil 厚度。

## 6. 范围

整个 $n=Q=0$ 面普通排空，因此在整个原 $n=0$ 商中，$Q$ 成为单位。结合先前整个 $n=\mu=0$ 面排除，当前 $n=0$ 商已支付 $\mu Q$ 为单位。

本篇不宣布 $n=0$ 本身为空；一般非零 $Q$ 的同源原 $N/P$ 仍须另付。它也不把只在 $Q=0$ 恢复中成立的 $h,\kappa,f$ 单位传到整个非仿射 K4。普通不变子空间问题仍开放。
