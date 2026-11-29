# unit211 的完整 NV 头零面：Lcal 单位及固定四次商的普通常数证书

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。

**状态：完整纯证明；没有数学程序执行。** 本篇继续真实 simple-$B$ 分歧的同一 $a=h=0$ 图。整 $v=0$ 已由独立首次八值、十六原终端排除；本篇使用该原 $v$ 单位，不重建或运行其八值。

本篇在完整 $NV$ 的新 $t$ 头 $\mathcal H=0$ 上，排除另一完整纯权零面 $\mathcal L=0$。证明始终保留原 $E_0,F_N,F_P,NV$ 与三矩来源，最后在一个固定四次环中给出普通伴随恒等式。模 $3$ 只用于证明这个**有理常数矩阵的行列式非零**；结论来自随后的 QQ 普通身份，不把模素数点集空性直接提升为特征零。

## 1. 原图与所用完整来源

沿用

- [整 v0 的完整八值与十六原单位排除](R150-appendix-unit211-h-zero-a-zero-entire-v-zero-complete-eight-value-sixteen-original-unit-exclusion.md)；
- [完整 NV 真头、K 单位与四次环境](R150-appendix-unit211-h-zero-a-zero-v-nonzero-true-NV-head-zero-K-unit-and-complete-quartic-model.md)。

统一旧单位规范 $p-q=1$。记
$$
b+c=1,\quad B=bc,\quad d=c-b,\quad
u=bp+cq,\quad v=cp+bq=u+d,
$$
$$
p=u+c,\quad q=u-b,\quad T=B-u^2,\quad C=ck.
\tag{1}
$$
这里 $b,c,d,p,q,u,T,v$ 均在当前原图已付单位。

原三矩是
$$
M_1=w+ck-\lambda,\quad
M_2=2w+ck^2-2\lambda^2,\quad
M_3=3w+ck^3-4\lambda^3.
\tag{2}
$$
置 $j=k-2$。同一普通参数 DAG 给
$$
\lambda=\frac{2k-3}{2j},\quad
c=\frac{2k-3}{2kj^3},\quad
w=C(k-1)(k-3).
\tag{3}
$$
它的清分母来源为旧单位
$2kj^2\lambda(k-2\lambda)$ 乘三个原矩，而不是一个新权投影。

为避免与实际 Gram 混淆，本篇的新纯权符号固定为
$$
\ell=1-2\lambda,\quad
\mathcal K=k+\ell,\quad
\mathcal L=\ell+C\mathcal K,\quad
\mathcal E=1-2C\mathcal K.
\tag{4}
$$
上一完整模型已经给
$$
\mathcal H
=uT\mathcal K(bk-1)
+v(2kuT\mathcal K-T\mathcal L-ud\mathcal E),
\tag{5}
$$
以及完整常数分子 $\mathcal J$，满足
$$
4uT\,NV=\mathcal J+2B\mathcal Ht+
\text{已显示的 }E_0,F_N,F_P,M_1,M_2\text{ 普通倍数}.
\tag{6}
$$
本篇研究整个 $\mathcal H=0$ 原商，故 $\mathcal J=0$ 有完整原来源。没有在该商反演 $\mathcal H$。

上一模型中 $A,z,H$ 的完整仿射恢复、未取矩商的 (6)、全部剩余八原值及物理条件继续保留。本篇只使用其中一部分原值取得新的必要单位，因此结论也适用于完整物理子图。

## 2. 一条保全部头的普通桥

在 (2) 的原矩商，(3) 精确给
$$
j\ell=-(k-1),\qquad
j(\mathcal K-1)=(k-1)(k-3),\qquad
w=Cj(\mathcal K-1).
\tag{7}
$$
这些差仍有 (2) 的普通 DAG 来源。

为显示新桥，暂记 $\eta=C-vt$；它只是原 $t$ 的仿射多项式，不是新自由谱参数。原恢复式可以写为
$$
A=\frac{2Bd}{T}\eta,\qquad
z=w+2\eta,
$$
$$
H=H_c+
\left(-\frac{Bd}{uv}-\frac{2Bd}{T}+\frac{2T}{u}\right)\eta,
\qquad
H_c=\frac{BdC}{uv}+\frac{T(w-\tfrac12)}u.
\tag{8}
$$
这些等式仅是前篇原差商的重写；没有声称 $\eta=0$ 是一个物理解。

记完整 $4NV$ 沿该线为 $V_0+V_1t$，所以
$\mathcal J=uTV_0$、$V_1=2B\mathcal H/(uT)$。
将这个普通一次式在 $\eta=0$ 的系数读出，即在多项式中取 $t=C/v$，直接得到
$$
V_0+\frac CvV_1
=\frac{2wq}{jv}\{(jC-1)v-bk\}
+2\mathcal L(H_c+wq).
\tag{9}
$$
这里的系数读取只用于恒等式推导，所有实际原条件仍在同一个未固定的 $t$ 上。

将 (9) 全部清除所显示分母，得关键普通身份
$$
\boxed{
\begin{aligned}
&jv\mathcal J+2jBC\mathcal H
-2wq\,uT\{(jC-1)v-bk\}\\
&\qquad=2jT\mathcal L
\{BdC+vT(w-\tfrac12)+uvwq\}.
\end{aligned}}
\tag{10}
$$
(10) 只使用三矩商中的 (7)；将 (7) 的误差逐一用原参数 DAG 送回，就得到未约化原环的标签。它没有反演 $\mathcal L$、$\mathcal K$、任何未知 norm 或新头。

因此，在整
$$
\mathcal H=\mathcal J=\mathcal L=0
$$
商中，由旧 $2wq\,uT$ 单位严格得到
$$
\boxed{(jC-1)v=bk.}
\tag{11}
$$

## 3. 整 Lcal 零面的固定四次及全部坐标恢复

令
$$
Q_j=j^2+j-1,\qquad
F_j=2j^4-3j^2+j+1.
\tag{12}
$$
由 (3)–(4)，准确有
$$
\mathcal K=\frac{Q_j}{j},\qquad
C=\frac{2j+1}{2j^3},\qquad
\mathcal L=-\frac{F_j}{2j^4}.
\tag{13}
$$
所以整 $\mathcal L=0$ 原商等价于 $F_j=0$；$j$ 是旧单位，未删任何四次因子或重数。

以下两条是未取商的普通多项式身份：
$$
\boxed{
(jC-1)Q_j=1-\frac{F_j}{2j^2},\qquad
CQ_j=j+1-\frac{F_j}{2j^3}.
}
\tag{14}
$$
因此，在整个 $F_j=0$ 商内，$Q_j$ 与 $jC-1$ 互为逆。这个逆是 (14) 的实际原结果，不把四次商当成域。

定义
$$
V=j^3+3j^2-3,\qquad W=(j+2)Q_j=V+j+1,
$$
$$
U=V(W+1)-j-1.
\tag{15}
$$
由 (11)、(14)，依次恢复
$$
\boxed{
v=V,\quad b=\frac VW,\quad c=\frac{j+1}{W},\quad
d=\frac{j+1-V}{W},\quad u=\frac UW.
}
\tag{16}
$$
每一步误差都由 (11)、$F_j$、原矩的普通倍数给出；$W=kQ_j$ 的单位由旧 $k$ 和 (14) 支付。特别并未挑选四次的任何一个代数根。

相应
$$
B=\frac{V(j+1)}{W^2},\qquad
T=\frac{V(j+1)-U^2}{W^2}.
\tag{17}
$$
旧 $u,T,p,q,v$ 的物理单位范围仍全部保留；(16)–(17) 没有把不知来源的参数分母反演进模型。

## 4. 真 NV 头给第二个整数多项式

在 $\mathcal L=0$ 上，
$$
\mathcal E=1+2\ell=-\frac{k}{j}.
$$
由完整 (5)，精确有
$$
\boxed{
\mathcal H=\frac{uk}{j}
\left\{T\bigl(j^2-1+2Q_jv\bigr)+vd\right\}.
}
\tag{18}
$$
这里仅使用 (7)、(13) 及
$\mathcal K(bk-1)=k(\mathcal K-1)-\mathcal L$；所有误差仍保原来源。

定义完整整数多项式
$$
A_j=j^2-1+2Q_jV,
$$
$$
\boxed{
G_j=A_j\{V(j+1)-U^2\}+V(j+1-V)W
\in\mathbb Z[j],
}
\tag{19}
$$
其中 $V,W,U$ 完全按 (15) 定义，不省略任何系数。

代入 (16)–(17)，(18) 准确成为
$$
\boxed{G_j=\frac{jW^2}{uk}\,\mathcal H.}
\tag{20}
$$
在未代入原环中，(20) 的差由 (16) 的普通差商、$F_j$、(11) 及三矩返回。分母 $u,k,j,W$ 均已明确付清。

于是整个待排原商满足同一对
$$
F_j=G_j=0.
\tag{21}
$$
以下给这两个**已显示整数多项式**的 QQ 普通单位证书，不再请求任何数学运行。

## 5. 固定四元代数中的完全普通伴随证书

取
$$
f_j=\frac{F_j}{2}
=j^4-\frac32j^2+\frac12j+\frac12.
$$
这是 $\mathbb Z[1/2][j]$ 中的首一四次。其完整商以
$1,j,j^2,j^3$ 为自由基，乘 $j$ 的矩阵为
$$
J=
\begin{pmatrix}
0&0&0&-\tfrac12\\
1&0&0&-\tfrac12\\
0&1&0&\tfrac32\\
0&0&1&0
\end{pmatrix}.
\tag{22}
$$
固定
$$
M=G_j(J)\in {\rm Mat}_4(\mathbb Z[1/2]),\qquad
\Delta=\det M.
\tag{23}
$$
式 (19)、(22)–(23) 已完整定义这个有理常数矩阵；它不含任何仍可变化的权参数。

现在只用模 $3$ 的手工恒等式证明 $\Delta\ne0$。
$f_j$ 模 $3$ 为
$$
h=j^4+2j+2,\qquad j^4=j+1\pmod h.
$$
在整个 $\mathbb F_3[j]/(h)$ 中，由 (15)、(19) 逐项得
$$
\overline V=j^3,\quad
\overline W=j^3+j+1,\quad
\overline U=j^2,\quad
\overline {A_j}=j^3+j+1=\overline W.
\tag{24}
$$
例如
$$
\overline U=j^6+j^4+2j^3-j-1\equiv j^2,
$$
并没有假定这个四次商是域。

令
$$
g=j^3+2j+1.
$$
直接相乘有
$$
\boxed{(j^3+j+1)g=j^2h+1}
\quad\text{于 }\mathbb F_3[j].
\tag{25}
$$
所以
$$
\begin{aligned}
\overline G_j
&\equiv j^3\overline W
+j^3(j+1-j^3)\overline W\\
&=-j^3\overline Wg
\equiv-j^3\pmod h.
\end{aligned}
\tag{26}
$$
因此
$$
\overline M=-\overline J^{\,3},\qquad
\det\overline J=2,\qquad
\boxed{\Delta\equiv 2^3=2\pmod3.}
\tag{27}
$$
此处的 $(-1)^4=1$ 已包含在行列式中。$\Delta\in\mathbb Z[1/2]$，故 (27) 严格证明它是一个非零有理常数。

为给出未取 radical 的普通返回，令
$$
(\omega_0,\omega_1,\omega_2,\omega_3)^{\mathsf T}
=\operatorname{adj}(M)e_0,\qquad
\Omega(j)=\sum_{i=0}^3\omega_i j^i.
$$
从 $M\operatorname{adj}(M)e_0=\Delta e_0$ 得
$$
Q_F(j)=\frac{\Omega(j)G_j(j)-\Delta}{f_j(j)}
\in\mathbb Z[1/2][j],
$$
该商因为 $f_j$ 首一且余式为零，确为普通多项式。于是有完全确定的 QQ 身份
$$
\boxed{
\Delta=\Omega G_j-\frac12Q_FF_j.
}
\tag{28}
$$
除以已证明非零的**有理常数** $\Delta$，得到
$(F_j,G_j)=(1)$ 于 $\mathbb Q[j]$。

这里没有用未知参数 norm 的逆。模 $3$ 只认证 (23) 这个固定矩阵的行列式非零；真正回到原商的证书是 (28)。它同时覆盖整个四次商的所有根和所有幂零厚度。

## 6. 返原、条件单位和剩余范围

沿 (20)、(16)、(11)、(10)、(6) 及原三矩 DAG 逆向回代 (28)。每一恢复差都使用普通差商
$$
P(x)-P(x_*)=(x-x_*)\,\frac{P(x)-P(x_*)}{x-x_*}.
$$
只有已经显示来源的 $j,k,u,T,v,w,q,W$ 等单位分母出现；清它们的正幂后，(28) 成为原 $E_0,F_N,F_P,NV,M_1,M_2,M_3$、$\mathcal H,\mathcal L$ 的普通单位组合。

因此在当前原单位图有
$$
\boxed{
(E_0,F_N,F_P,NV,M_1,M_2,M_3,\mathcal H,\mathcal L)=(1).
}
\tag{29}
$$
结论是：$\mathcal L$ 在整个 $\mathcal H=0$ 原商中为单位。它与前篇在同一头零面支付的 $\mathcal K$ 相容；本篇不把 $\mathcal L$ 扩大为全 $a=h=0$ 图上的单位。

在前篇四次
$$
\mathcal H=-2k\mathcal K u^4+h_3u^3+h_2u^2+h_1u-Bd\mathcal L
$$
中，四次头与常数项因此都在头零图已付。特别原关系本身给
$$
u(-2k\mathcal Ku^3+h_3u^2+h_2u+h_1)=Bd\mathcal L.
$$
它可在该四元环境内直接表示已有原 $u$ 的逆；这不另计为新的 $u$ 单位结论。

整个 $\mathcal H=0$ 图仍须满足前篇 $\mathcal J_{\le3}$ 和完整八个剩余原值，保留同一个实际 $F/t$，以及原位置、尺度、全部 Gram 与完整 $P/N$ 其余系数。上述 (29) 只关闭 $\mathcal L=0$ 这一真实新分支，不声称全头零图或整个 ISP 已闭。
