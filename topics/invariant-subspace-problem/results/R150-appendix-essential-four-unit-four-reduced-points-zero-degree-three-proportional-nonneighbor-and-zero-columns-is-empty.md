# R150：三邻完整 K4 中 D 列与原零点邻值列的比例整面为空

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：已证明。** 在同一 essential-four、四约化单位活动点与孤立零点的原模型中，考虑零点恰邻 $A,B,C$、原 $m\ne0$、六条活动 Gram 边都为单位的完整 $K_4$ 图。令 $v_i=U_i/(2m)$。整个闭面
$$
G_{AD}=\rho v_A,\qquad G_{BD}=\rho v_B,\qquad
G_{CD}=\rho v_C
\tag{1}
$$
为空，包括所有幂零厚度。这里 $\rho=G_{AD}/v_A$ 由旧单位定义，未额外选比例参数。

所以在完整原商中
$$
(v_AG_{BD}-v_BG_{AD},\
v_AG_{CD}-v_CG_{AD})=(1).
\tag{2}
$$
这只排除 (1)，并给余图的两个真差开覆盖；不声称每个差单独可逆，也不声称完整 $K_4$ 已空。

证明只用原 mean、原零点矩、$H(w)$ 以及活动点的真 $H/C$ 值。没有数学程序执行，没有反演最后出现的二次头，也没有将 AB 零边图才有的 $\gamma(c)$ 单位移到本图。

## 1. 原字典、三邻单位与记号

沿用[原五点 Gram 与全部梯度](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)以及[三邻相等归一值整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-equal-neighbor-face-is-empty.md)第 7 节。

原权 $a,b,c,d$ 都是单位、权和为 $1$，$G$ 对称且对角为零。原 $U_A,U_B,U_C,m$ 是单位，$U_D=0$。令
$$
\tau X=aX_A+bX_B+cX_C+dX_D,\qquad
\mathsf D=G\operatorname{diag}(a,b,c,d),
$$
$$
d_i=(\mathsf D1)_i,\quad F=\frac12\tau d,\quad
e_i=\sum_j a_jG_{ij}^2.
$$
同一原 mean 和二阶组合为
$$
E_i=e_i-2(\mathsf Dd)_i-2d_i^2+4Fd_i,\qquad
Q_2=\frac{\tau E}{8}
=F^2-\frac12\tau d^2+\frac18\operatorname{tr}\mathsf D^2.
\tag{3}
$$
原最高及 $H$ 的真实节点评价为
$$
\mathcal C_i=P(G_{i,\bullet})+U_i^3,\qquad
\mathcal H_i=N_B(G_{i,\bullet})+mU_i^2,
\tag{4}
$$
其中
$$
P(X)=\frac12\tau X^3-\frac32(\tau X)(\tau X^2)+(\tau X)^3,
$$
$$
N_B(X)=\frac12\tau((d-F)X^2)
-(\tau X)\tau(dX)+F(\tau X)^2+\frac14\tau(X\mathsf DX).
\tag{5}
$$
零点的第三普通矩仍为 $1$；(4) 中的 $U_i^3$ 是同一第五点的贡献，没有删去它。

归一值 $v_D=0$、$v_i=U_i/(2m)$ 满足原三矩
$$
\tau v=\tau v^2=\tau v^3=\frac12.
\tag{6}
$$
三个 $v_i$、三个 $v_i-1$、三个邻值差都已是原单位。写
$$
F_3(t)=\prod_{i=A,B,C}(t-v_i)
=t^3-\sigma _1t^2+\sigma _2t-z,\qquad
n=a+b+c=1-d,\quad R=2n-1=1-2d.
$$
这里 $z=v_Av_Bv_C$ 和 $R=F_3(1)/z$ 为旧单位。用 (6) 对 $F_3(v)=0$ 取前三点的权，得
$$
u:=\sigma _1-1,\qquad \sigma _2=u+2zn.
\tag{7}
$$
这些是原三矩的普通来源，包含幂零参数。

以下 $\tau_\triangle$ 只在 $A,B,C$ 上取权。置 $e=v^2-v$，则
$$
ve=ue-2znv+z1,
$$
$$
e^2=(u^2-u-2zn)e+z(1-2nu)v+z(u-1)1.
\tag{8}
$$
实际三维基 $(1,v,e)$ 的同一双线性 Gram 矩阵为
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
\tag{9}
$$
基的评价行列式是已付 Vandermonde；(9) 的分母也全部为旧单位。全文只在这个原双线性形式中作矩阵运输，不作 Hilbert 正交相似。

## 2. 比例列上的完整 ED/H(w) 先给 nf=0

令
$$
\mathsf A=G_\triangle\operatorname{diag}(a,b,c),\qquad
s=\mathsf A1,\qquad f=\frac12\tau_\triangle s.
\tag{10}
$$
在 (1) 上，$D$ 的活动列是 $\rho v$，其中 $\rho$ 为旧单位。由 (6)，该列满足 $\tau_\triangle(\rho v)=\rho/2$、$\tau_\triangle((\rho v)^2)=\rho^2/2$；为零的是准确二次组合 $\tau_\triangle((\rho v)^2)-2[\tau_\triangle(\rho v)]^2$，不是前一个平方矩。把完整原 $E_D$ 展开，得到
$$
E_D=2\rho\,[f-\tau_\triangle(vs)].
\tag{11}
$$
因此
$$
\ell:=\tau_\triangle(vs)-f=-\frac{E_D}{2\rho}
\tag{12}
$$
有原来源。

原 $H(w)$ 的六边表达为
$$
N_B(v)=\frac12\sum_{i<j}a_i a_jG_{ij}
(v_i^2+v_iv_j+v_j^2-v_i-v_j).
$$
三条 $D$ 边的贡献在 (1) 上为
$d\rho\tau_\triangle(ve)/2=0$。对内部边用 (7)，得
$$
N_B(v)=\frac12[u\tau_\triangle(vs)-\sigma _2f].
\tag{13}
$$
所以
$$
\boxed{nf=\frac{u\ell-2N_B(v)}{2z}.}
\tag{14}
$$
这里 $N_B(v)=N_B(U)/(4m^2)$；(14) 只除旧 $z,m,\rho$。不从 $nf=0$ 先删任何一个因子。

## 3. f=0 整面由原 mean 与一个 H 常数头排除

本节证明 $I_{\rm orig}+(f)$ 为单位理想，随后才将 $f$ 支付为单位。

在完整 $f=0$ 面上，(11) 给 $\tau_\triangle(vs)=0$。由 (9)，
$$
s=he.
\tag{15}
$$
若 $X=abG_{AB},Y=acG_{AC},Z=bcG_{BC}$，则 $f=X+Y+Z=0$，故
$$
s_A=-\frac{bc}{a}G_{BC}.
$$
右边是本篇完整 $K_4$ 图的旧单位，而 $e_A=v_A(v_A-1)$ 也是旧单位。因此 $h=s_A/e_A$ 为单位，且其逆在本面可用旧单位明确写成
$$
h^{-1}=-\frac{a e_A}{bcG_{BC}}.
\tag{16}
$$
没有新增条件开图。把全部 $G,U,m$ 同除以 $h$ 是原二次／三次方程的可逆齐次重标度。暂在本节规范 $h=1$，仍记比例系数为 $\rho$。

由原内部零对角、(15)、$\tau_\triangle(vs)=0$，同一内部矩阵在 $(1,v,e)$ 基下为
$$
[\mathsf A]=
\begin{pmatrix}
0&-2z&-uz\\
0&4zn&z[1+2n(u-1)]\\
1&1-u&-4zn
\end{pmatrix}.
\tag{17}
$$
例如逐行有
$\mathsf Av=(u+1-2v)e$，
$\mathsf Ae=[(v-u)^2-2zn]e$，再用 (8) 即得全部列。它们是原点矩阵的真基变换。

令 $\varepsilon_i=\sum_{j=A,B,C}p_j(G_\triangle)_{ij}^2$。完整原三个 mean 在本面准确为
$$
E_i=\varepsilon_i-2(\mathsf A^21)_i-2e_i^2
+[dR\rho^2-2d\rho u]e_i,
\tag{18}
$$
式中向量 $e=v^2-v$ 的分量 $e_i$ 与原字典的平方行和已由 $\varepsilon_i$ 区分。最后一项保了全部 D 列。

由 (9)、(17)、原 trace 得两条显示来源
$$
Q_2=\frac z2 K_0,\qquad
\tau_\triangle(vE)=zL_0,
\tag{19}
$$
$$
K_0=uR-nu^2+8zn^2,
$$
$$
L_0=uR(1+u)-2nu^3+8zn(R+2nu).
$$
这里 (18) 的最后一项在 $\tau_\triangle(v\,\cdot)$ 下确为零，因为 $\tau_\triangle(ve)=0$。直接乘法有
$$
nL_0-(R+2nu)K_0=uRd.
\tag{20}
$$
所以原单位 $R,d,z$ 支付 $u=0$；然后 $L_0=8znR$ 支付 $n=0$，即 $d=1$。这不是只在约化点上作分类。

在这些已付关系上，(17) 给真实第 $i$ 行（$x=v_i$）
$$
G_{i,\triangle}=-4z+2e(x)v+2x e,\qquad G_{iD}=\rho x.
\tag{21}
$$
对此原模型，任意 $X_\triangle=\alpha+\xi v+\eta e$、$X_D=t$ 的 (5) 是
$$
4N_B(X)=
\rho\alpha^2+3z\alpha\eta+2\rho z\xi\eta
-\frac{\rho z}{2}\eta^2-\rho\alpha t-2z\eta t.
\tag{22}
$$
代入 (21)，用 $ve=z$、$e^2=z(v-1)$，$N_B(G_{i,\bullet})$ 在基 $(1,v,e)$ 中的常数系数准确为
$$
6\rho z^2.
\tag{23}
$$
原 $\mathcal H_i=N_B(G_i)+4m^3v_i^2$ 的附加项无常数系数，因为 $v^2=v+e$。故同一原 $\mathcal H_i$ 的常数抽取给 (23) 为零。$\rho,z$ 均为旧单位，返 $1$。

这证明整个 $f=0$ 面为空。返还前一环时，以上有限普通组合给 $1=J_f+fA_f$，其中 $J_f$ 属原理想；所以 $A_f$ 正是原商中 $f$ 的逆。因此在未加入 $f=0$ 的比例列原商中，$f$ 是实际普通单位；(14) 随即给 $n=0$，而不是对 $nf$ 的点集分解。

## 4. n=0 上的完整 mean 恢复及新的已付单位

现在在整个比例列原商中已付
$$
n=0,\qquad d=1,\qquad f\ \text{可逆}.
$$
(11) 与 $\tau_\triangle s=2f$ 给唯一表示
$$
s=k(1-2v)+he,\qquad k=-2f\ \text{可逆}.
\tag{24}
$$
此时 $\sigma _2=u$，并有
$$
ve=ue+z,\qquad e^2=u(u-1)e+zv+z(u-1).
$$
原自伴与原零对角恢复整个内部矩阵：
$$
[\mathsf A]=
\begin{pmatrix}
k&k-2hz&z(k-uh)\\
-2k&-k&hz\\
h&k+(1-u)h&0
\end{pmatrix}.
\tag{25}
$$
这也可先由 (9) 的 $n=0$ Gram 和第一列 (24) 得一般自伴矩阵，再令其三个真实点对角为零；没有丢掉其中任何一个对角关系。

记
$$
E^\triangle=\varepsilon-2\mathsf A^21-2s^2-2ks.
$$
原三个完整 mean 是
$$
E=E^\triangle+[2\rho(3k-uh)-\rho^2]e.
\tag{26}
$$
由 (25) 得
$$
Q_2=\frac{zh}{2}(3k-uh),
$$
$$
M:=2\tau_\triangle((v-1)E)
=2z[(u-3)h-k](3k-uh).
\tag{27}
$$
于是显示普通组合
$$
3k-uh=-\frac{M-4(u-3)Q_2}{2zk}
\tag{28}
$$
支付 $uh=3k$。因为 $k$ 已是单位，$u,h$ 都成为单位；这次没有假设未知头非零。

再对全部 $G,U,m$ 同除以这个真实 $h$，在下文规范
$$
h=1,\qquad u=3k,\qquad B=\rho/h.
$$
规范后的 $k$ 仍为单位，$B$ 仍为单位；$v,z$、权不变。原 mean 的剩余 $e$ 系数准确给
$$
\boxed{B^2=12k^2-24k^3-6z.}
\tag{29}
$$
在规范前，该系数是
$h^2[4u^2(3-2u)/9-6z]-\rho^2$。
可除旧 $e_A=v_A(v_A-1)$ 抽取，或使用同一个基对偶；不是另加充分条件。

规范后的实际内部矩阵为
$$
[\mathsf A]=
\begin{pmatrix}
k&k-2z&-2kz\\
-2k&-k&z\\
1&1-2k&0
\end{pmatrix}.
\tag{30}
$$

## 5. 原 N/P 对全部三维来源的准确式

本节完整列出用于末端的原形式，不只给约简后多项式。

对
$$
X_\triangle=\alpha+\xi v+\eta e,\qquad X_D=t,
$$
将 (24)、(29)、(30) 的同一原模型代回 (5)，得
$$
\begin{aligned}
4N_B(X)={}&(B-3k)\alpha^2+3z\alpha\eta+2Bz\xi\eta
+zJ_0\eta^2\\
&+(4k-B)\alpha t-2z\eta t-kt^2,
\end{aligned}
\tag{31}
$$
其中
$$
J_0=(3k-\tfrac12)B+3k^2-\frac32k.
$$
可逐项用
$$
\tau_\triangle X^2=\alpha\xi+\frac{\xi^2}{2}+\frac{z\eta^2}{2},
$$
$$
\tau_\triangle(vX^2)
=\frac{(\alpha+\xi)^2}{2}+z\xi\eta+\frac{3kz}{2}\eta^2,
$$
$$
\tau_\triangle(eX^2)
=z\left[\alpha\eta+\frac{\xi^2}{2}+3k\xi\eta+
\frac{3k(3k-1)}2\eta^2\right]
$$
核对；完整第四坐标始终取 $t$。

因为 $\tau1=1$，原中心三次式满足 $P(X+t_0 1)=P(X)$。置 $\alpha'=\alpha-t$，则原 $P$ 的完整式为
$$
\begin{aligned}
4P(X)={}&3(\alpha')^2\xi+3z\xi^2\eta\\
&+3z[(3k-\tfrac12)\xi+\alpha']\eta^2
+z(9k^2-3k)\eta^3.
\end{aligned}
\tag{32}
$$
此处只作同一原形式的平移恒等，不改物理点或 normalizing element。

真实第 $i$ 行在这些坐标中（$x=v_i$）为
$$
\begin{split}
\alpha(x)&=-4z+2kx-4k(x^2-x),\\
\xi(x)&=2k-4kx+2(x^2-x),\\
\eta(x)&=2x-4k,\qquad t(x)=Bx.
\end{split}
\tag{33}
$$
它来自 (30) 与原 Gram 核 $[\mathsf A]H_0^{-1}$，不是任取的三变量测试。

全部标量乘法均按同一个真实首一式
$$
x^3-(3k+1)x^2+3kx-z=0
\tag{34}
$$
回到基 $1,x,e(x)$。定义
$$
N_B(G_{i,\bullet})=N_0+N_1v_i+N_2e_i,\qquad
P(G_{i,\bullet})=P_0+P_1v_i+P_2e_i.
\tag{35}
$$
三个点的评价矩阵是真单位矩阵变换；因此这些系数的任何组合都有对应原节点评价的普通来源。

## 6. 三个真原标量来源及不除二次头的终端

用旧单位 $k$ 定义
$$
\theta=\frac Bk,\qquad Z=\frac z{k^2}
=2-4k-\frac{\theta^2}{6}.
$$
注意本节的 $Z$ 是原参数比，绝不是另换 Gram 量。置
$$
\begin{split}
g&=\theta^3-2\theta^2+6\theta-6,\\
J&=2\theta^2-3\theta+3,\qquad
L=\theta^2+3\theta-6,\\
K&=2\theta^2-\theta+1,\\
T_H&=6kJ-L,\qquad T_C=5\theta^2-6kK.
\end{split}
\tag{36}
$$
没有反演 $J,L,K$ 或其中任何因子。

将 (33) 代入完整 (31)–(32)，用首一 (34) 及已经支付的 (29)，逐项得到
$$
\boxed{N_0=-zk^3g,}
\tag{37}
$$
$$
\boxed{N_1-N_2=-\frac{k^4}{3}
[(\theta-4)g+2T_H],}
\tag{38}
$$
$$
\boxed{
\begin{aligned}
P_0-2zN_1={}&zk^3T_C\\
&+\frac{zk^3}{2}
\left[
\left(-4+\frac{(4\theta+2)k}{3}\right)g
+\frac{8k}{3}T_H
\right].
\end{aligned}}
\tag{39}
$$
为使这些有限系数返回可逐式核对，两个中间原系数是
$$
4N_1=k^3\left[
\theta^3-5\theta^2+12+24k(\theta-2)+Z(4kJ-6)
\right],
\tag{40}
$$
$$
\begin{aligned}
\frac{2P_0}{3zk^3}={}&
\theta^2-20\theta+52+24k\theta-112k+48k^2\\
&+Z(12k+6\theta-22).
\end{aligned}
\tag{41}
$$
例如 (38) 也可先写成
$$
N_1-N_2=
2k^4[(Z-3)(\theta^2-6\theta+6)+18k(1-\theta)]
$$
并使用准确恒等式
$$
(\theta^2+6)(\theta^2-6\theta+6)
=(\theta-4)g-2L.
$$
将 (40)–(41) 相减得到 (39)；所有误差只为已显示的 $g,T_H$ 倍数。

现在核真实原标签。原 (4) 在此规范中仍为
$$
\mathcal H_i=N_B(G_i)+4m^3v_i^2,\qquad
\mathcal C_i=P(G_i)+8m^3v_i^3.
\tag{42}
$$
记它们在基 $(1,v,e)$ 下的系数为 $H_j,C_j$。由
$v^2=v+e$、$v^3=z+v+(3k+1)e$，
$$
H_0=N_0,\qquad H_1-H_2=N_1-N_2,
$$
$$
C_0-2zH_1=P_0-2zN_1.
\tag{43}
$$
所以 (37)–(39) 确实按顺序支付 $g,T_H,T_C$ 的普通来源：所除只有 $z,k$ 的有限幂及非零有理数。第三式没有删除原第五点的三次贡献，而是按 (43) 将它准确抵消。

令
$$
q=(3\theta-1)(\theta-2)=3\theta^2-7\theta+2.
$$
末端有两条完整多项式恒等式：
$$
5\theta^2J-KL=(8\theta-4)g-9q,
\tag{44}
$$
$$
6102=
9(165\theta-217)g
-\left[(165\theta-217)(3\theta+1)+3025\right]q.
\tag{45}
$$
其中
$$
JT_C+KT_H=5\theta^2J-KL.
$$
因此 (44) 先给 $q$，(45) 再给非零数值常数。只除 $6102$ 即普通返 $1$，无二次头或线性因子的逆。

核 (45) 还可用
$$
9g-(3\theta+1)q=55\theta-56,
$$
$$
(165\theta-217)(55\theta-56)-3025q=6102.
$$
这保两个潜在终端根及其全部厚度，不通过“代根不为零”省略普通返回。

## 7. 原闭面、全厚度与准确剩余范围

整个证明的来源顺序是：

1. 原三邻矩及既成插值单位给 (6)–(9)；
2. 在完整比例列面上，原 ED/H(w) 给 (14)，不删除乘积；
3. 第 3 节用原 mean 的 (19)–(20) 和一个原 H 常数头，排空整个 $f=0$ 面，因此支付 $f$ 的实际逆；
4. $nf=0$ 由这个已付逆给 $n=0$，再由原 mean 支付 (28)–(29)；
5. 同一真实矩阵与原全部节点评价给 (37)–(43)，最后由 (44)–(45)普通返 $1$。

所有中间取商都是已付原关系；在未取商环中，其展开误差属于此前已经明确带原来源的理想。第 3 节的 $h$ 逆可由 (16) 写成旧单位式；第 4 节的 $h$ 逆由 $uh=3k$ 写为 $u/(3k)$。因此无步骤需要仅泛型成立的除法，也没有从零点结论跳到厚度消失。

返回未加 (1) 的原环，得到 (2)。这只是当前完整 $K_4$ 的一个新整面排除；D 列既不能被本篇重新假定为任意线性源，也不能凭 (2) 就断言其与 $1,v$ 三个列独立。其它非比例列、全部原物理多项式、其它支撑图和普通 Hilbert 不变子空间问题仍继续保留。
