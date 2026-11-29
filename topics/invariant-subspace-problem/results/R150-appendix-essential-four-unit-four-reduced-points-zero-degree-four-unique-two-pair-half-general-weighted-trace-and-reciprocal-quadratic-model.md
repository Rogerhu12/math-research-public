# R150：唯一 2+2 半权一般图的完整节点加权迹、首一倒数二次式与同点权恢复

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。  
性质：完整纯证明；没有数学程序执行。本篇不重算已完成的 U0、T0 或另行冻结的 S0 输入。

> **发表时序。** 本稿在 S0 首次返回前冻结；下文“尚待登记”仅指该写作时点。3866 已据唯一实际运算关闭整个 S0 并支付 S/z/η；本稿仍使用原来更大的参数环境，不借该新单位删面或改变任一恒等式。

## 1. 原范围与已付单位

取原四约化活动点、孤立零点四邻、$m\ne0$ 的唯一 2+2 半权图。记

$$
a+b=c+d_{\rm wt}=\frac12,\qquad
A=ab,\quad B=cd_{\rm wt},\quad h=b-a,\quad k=d_{\rm wt}-c.
\tag{1}
$$

原块内权边为 $\alpha=A G_{AB}$、$\beta=B G_{CD}$。此前全原结论已经付清 $A,B,A-B,\alpha,\beta,K$；U0 的完整首次原返回又付清 $U=\alpha-\beta$。该次实际记录是 run46313198959/job141504061652，不以其曾经的条件图单位外推一般图。

[T0 的完整首次原返回](../notes/2026-11-29-unique-two-pair-opposite-internal-edges-entire-Tzero-first-success-8542.md) 已付清 $T=\alpha+\beta$。以下使用的真尺度及参数为

$$
g=U/2,\quad t=T/U,\quad
\alpha=g(t+1),\quad\beta=g(t-1),\quad
z=\frac S{16g},
$$

$$
X=\frac1A,\quad Y=\frac1B,\quad
r=X+Y-32,\quad d=Y-X,\quad
\eta=4ABz^2,\quad H=hkz.
\tag{2}
$$

这里 $S$ 是完整 cross 块在两中心坐标乘积上的原系数。$d$ 不是第四个活动权。再置

$$
x=t^2,\qquad D=x-\eta,\qquad L=x-1.
\tag{3}
$$

$g,t,L,D,d,X,Y$ 都是原单位：其中

$$
K=64g^2D,\qquad d=\frac{A-B}{AB}.
\tag{4}
$$

本篇不反演 $\eta,h,k,H,F,S$。特别，$S=0$ 的全部零面及幂零仍在本篇的普通恒等式中；本篇不使用该面尚待登记的首次运算结果。

完整权恒等式是

$$
h^2=\frac14-\frac4X,\quad
k^2=\frac14-\frac4Y,\quad
z^2=\frac{\eta XY}{4},
$$

$$
H^2=\frac{\eta(r^2-d^2)}{256}.
\tag{5}
$$

(5) 的系数 $4$ 与所有平方厚度均保留。

## 2. 全部四 mean 的普通恢复

引用[完整 mean 行列式单位及四次余式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-full-mean-determinant-unit-and-quartic-remainder.md)。该结果是在原四 mean 理想中的双向恢复，不是单独采用某个泛点求得的有理式。

采用块坐标 $e_A=(b,-a)$、$e_B=(d_{\rm wt},-c)$，cross 块写成

$$
G_{\rm cross}=P+Qe_A+Re_B+Se_Ae_B.
$$

令 $\mathcal P=P/g,\mathcal Q=Q/g,\mathcal R=R/g,\mathcal S=S/g$，并定义

$$
\ell=\frac{x+\eta}{D},\qquad j=\frac{2t}{D},
\qquad p=1-j,\quad q=1+j,\quad c_0=1-\ell.
\tag{6}
$$

这些辅助字母不指原活动权。可直接核对

$$
\ell^2-\eta j^2=1,\qquad
tc_0=-\eta j,\qquad tj=2-c_0.
\tag{7}
$$

完整 mean 恢复在其前三个线性关系商中给

$$
\mathcal Q=-4\ell hX-8p\,kz,\qquad
\mathcal R=4\ell kY-8q\,hz,\qquad
\mathcal S=16z,
$$

$$
\mathcal P=\frac{4[t(t+2)+\eta]}{t+1}
+\frac{\ell(r-d)}2+8pH.
\tag{8}
$$

剩余原 mean 的准确缩放为

$$
J=8D^2+L(x+\eta)r-32tLH
=\frac{J_{\rm mean}}{512ABg^4}.
\tag{9}
$$

(8) 三个恢复差及 (9) 合起来生成完整四 mean 理想，所用对角系数仅含已付单位。原来未取商时的三个恢复差始终保留；后面的有限代换差商把它们普通乘回。

两个对称化式很有用：

$$
\mathcal P_{\rm sym}
=\frac{4t(x+\eta-2)}L-\frac{\ell d}2+8H,
\qquad
\mathcal P-\mathcal P_{\rm sym}=\frac{J}{2DL}.
\tag{10}
$$

在 $J=0$ 上，写

$$
H_0=\frac{(x+\eta)r}{32t}+\frac{D^2}{4tL},
\qquad H-H_0=-\frac{J}{32tL},
\tag{11}
$$

$$
\mathcal P_0=
\frac{x+\eta}{4t}r-\frac{\ell d}2+
\frac{2(3x^2+\eta^2-4x)}{tL}.
\tag{12}
$$

由 (10)–(11)，

$$
\mathcal P-\mathcal P_0
=\left(\frac1{2DL}-\frac1{4tL}\right)J
\tag{13}
$$

在 (8) 已施的商中准确成立。没有反演新的线性头。

## 3. 真 P、N 与未取 mean 商的误差

令 $\widehat G=G/g$、
$\widehat D=\widehat G\operatorname{diag}(a,b,c,d_{\rm wt})$、
$\widehat{\boldsymbol d}=\widehat D1$、
$f=\tau\widehat{\boldsymbol d}/2$。完整原型为

$$
\widehat P(Z)=\frac{\tau Z^3}2-
\frac{3\tau Z\,\tau Z^2}2+(\tau Z)^3,
$$

$$
\widehat N(Z)=
\frac{\tau[(\widehat{\boldsymbol d}-f)Z^2]}2
-\tau Z\,\tau(\widehat{\boldsymbol d}Z)
+f(\tau Z)^2+\frac{\tau(Z\widehat DZ)}4.
\tag{14}
$$

四个同点真节点是

$$
p_i=\widehat P(\widehat G_{i\bullet}),\qquad
n_i=\widehat N(\widehat G_{i\bullet}).
$$

原 mean 为

$$
\widehat E_i=\sum_j a_j\widehat G_{ij}^2
-2(\widehat D\widehat{\boldsymbol d})_i
-2\widehat d_i^2+4f\widehat d_i.
\tag{15}
$$

置 $\epsilon=\widehat{\boldsymbol d}-2f1$，并记

$$
V=\tau\epsilon^2,\quad W=\tau\epsilon^3,\quad
J_c=\tau(\epsilon\widehat D\epsilon),\quad
J_\triangle=\operatorname{tr}(\widehat D^3)/6,
$$

$$
C_{\rm edge}=\sum_{i<j}a_i a_j\widehat G_{ij}^3.
$$

由 (14) 直接展开得到普通恒等式

$$
\begin{aligned}
\tau(p_i-2n_i)={}&
C_{\rm edge}-16f^3-24fV-4W-3J_c-3J_\triangle\\
&+\tau[(f-\tfrac52\widehat{\boldsymbol d})\widehat E],
\end{aligned}
\tag{16}
$$

$$
\tau n_i=3fV+W+\frac32J_\triangle
+\frac12\tau[(\widehat{\boldsymbol d}-f)\widehat E].
\tag{17}
$$

后文每次使用 mean 商都保留 (16)–(17) 的这些显示误差。

## 4. 全部中心矩与完整四三角

以下列出足以逐项重展主结论的完整低式。定义

$$
u_-=\frac{r-d}{8}=h^2X,\qquad
u_+=\frac{r+d}{8}=k^2Y,\qquad
a_0=t+c_0,\quad b_0=t-c_0.
$$

完整度数为

$$
f=2t+\mathcal P/4,
$$

$$
\epsilon_A=4+\xi_Ae_A,\qquad
\epsilon_B=-4+\xi_Be_B,
$$

$$
\xi_A=2(a_0hX-2p\,kz),\qquad
\xi_B=2(b_0kY-2q\,hz).
\tag{18}
$$

记

$$
\Delta_V=-(D+2c_0)d-4\eta jr+64\ell H.
$$

由两块的真实二、三矩得

$$
V=16+\frac12\left(1+\frac{4\eta}{D^2}\right)
\{(x+\eta)r-32tH\},
\tag{19}
$$

$$
\begin{aligned}
W={}&6\Delta_V+
4\{a_0^3u_-^2+b_0^3u_+^2
+3\eta(a_0p^2+b_0q^2)u_-u_+\\
&\hspace{12mm}
-6H(a_0^2p\,u_-+b_0^2q\,u_+)
-2\eta H(p^3u_++q^3u_-)\}.
\end{aligned}
\tag{20}
$$

这里 $H^2=\eta u_-u_+/4$ 是 (5) 的普通权身份，不是选根。

完整算子的第一内部块为

$$
\widehat D_{AA}(v_0+v_1e_A)
=(t+1)\{4v_0+2hv_1+(2hXv_0-4v_1)e_A\};
\tag{21}
$$

第二块将 $t+1,h,X,e_A$ 换为 $t-1,k,Y,e_B$。cross 作用取完整 (8)，包括 $\mathcal S=16z$。于是

$$
\begin{aligned}
J_c={}&64t-8\mathcal P
+2t\left(4-x-3\eta+\frac{12\eta}D\right)r\\
&-2\left(D+\frac{4\eta}D\right)d
+32\left(3x+\eta-8-\frac{12\eta}D\right)H.
\end{aligned}
\tag{22}
$$

四个真实三角之和是

$$
\begin{aligned}
J_\triangle={}&t\mathcal P^2+
\frac{\mathcal P}{2}\{\ell(td-r)+16(j-t)H\}\\
&+4(1+\eta tj)d+4\eta(j-t)r-64\ell H-64t\eta.
\end{aligned}
\tag{23}
$$

例如原未压缩三角式为

$$
\begin{aligned}
J_\triangle={}&t\mathcal P^2-A\mathcal Q^2+B\mathcal R^2
+\frac{\mathcal P}{2}[(t+1)h\mathcal Q+(t-1)k\mathcal R]\\
&+\frac{\mathcal S}{2}[(t+1)hB\mathcal R+(t-1)kA\mathcal Q]
-tAB\mathcal S^2,
\end{aligned}
$$

所以 (23) 没有遗漏含任何零 cross 边的三角。

现在令

$$
n=D-2,\qquad
\omega=\frac rt-\frac{2d}D+\frac{8(3x+\eta)}{tL}.
\tag{24}
$$

把 (11)–(12) 代入 (18)–(23)，得到

$$
\boxed{
f=\frac{x+\eta}{16}\omega+\frac{2tn}{L},\quad
V=-\frac{4n^2}{L},\quad
J_c=J_\triangle=Dn\omega.}
\tag{25}
$$

这些是完整 mean 商内的普通身份；本篇没有把 $n,f,\omega$ 当单位。

## 5. 全部 edge cube 与新线性节点迹

为了核对涉及所有四个真节点的相消，再列全部 edge cube。置

$$
M_\Sigma=\frac{1+\eta+2\eta j^2}{4}r
-\frac{\eta j}{2}d-8\ell jH,
$$

$$
A_c=3+\eta+6\eta j^2,\qquad
B_c=j(3-3\eta+2\eta j^2).
$$

两个内部边贡献

$$
C_{\rm in}=
\frac{t(x+3)}2[(r+32)^2+d^2]
-(3x+1)(r+32)d.
\tag{26}
$$

四 cross 边的完整加权贡献为

$$
\begin{aligned}
C_{\rm cross}={}&
\frac{\mathcal P^3}{4}
+12\mathcal P(M_\Sigma+4\eta)
+\ell^3rd+3\eta\ell j(r^2-d^2)\\
&-8H[A_c(r+16)+B_cd]+48\eta\ell jr.
\end{aligned}
\tag{27}
$$

(27) 也可由下列未经压缩的普通立方公式逐项得到：

$$
\begin{aligned}
4C_{\rm cross}={}&
\mathcal P^3+
3\mathcal P(A\mathcal Q^2+B\mathcal R^2+AB\mathcal S^2)\\
&+Ah\mathcal Q^3+Bk\mathcal R^3
+3AB\mathcal S^2(h\mathcal Q+k\mathcal R)
+6AB\mathcal Q\mathcal R\mathcal S
+ABhk\mathcal S^3.
\end{aligned}
\tag{28}
$$

全部三次项都来自同一个真实 $\widehat G$。

代入 (11) 后，完整权式 (5) 变为

$$
Q_w=r^2+\frac{16(x+\eta)}Lr+\frac{64D^2}{L^2}
+\frac{4x\eta}{D^2}d^2=0.
\tag{29}
$$

该式不是新任选的 conic。若
$E_H=H^2-\eta(r^2-d^2)/256$，则未取商的准确关系是

$$
Q_w=\frac{1024t^2}{D^2}E_H
+\frac{32t(H_0+H)}{D^2L}J.
\tag{30}
$$

原权环内 $E_H$ 恒为零。

令 $\Psi$ 是 (16) 第一行，以 (19)–(23)、(26)–(27) 计算，并作 (11)–(12) 的代换。消去 $\mathcal P^3$ 后它只对 $r,d$ 二次。以下表给出全部系数；令

$$
c_w=\frac{3(D^2+4\eta)}{8t}.
$$

| 项 | $\Psi$ 的准确系数 |
|---|---|
| $r^2$ | $c_w$ |
| $rd$ | $0$ |
| $d^2$ | $4x\eta c_w/D^2$ |
| $r$ | $16(x+\eta)c_w/L+2D^2/t$ |
| $d$ | $-8$ |
| $1$ | $64D^2c_w/L^2+16D^2(3x+\eta)/(tL)$ |

因此有完整普通等式

$$
\Psi=c_wQ_w+
\frac{2D^2}{t}\left(r+\frac{8(3x+\eta)}L\right)-8d.
\tag{31}
$$

联 (16)、(30)，得到本篇的新主式：

$$
\boxed{\quad
\tau(p_i-2n_i)=
\frac{2D^2}{t}\left(r+\frac{8(3x+\eta)}L\right)-8d
=2D^2\omega+4(D-2)d
\quad}
\tag{32}
$$

在完整四 mean 商中。其 $d$ 头恰是常数 $-8$；没有把 $D-2$、$\eta$ 或任何权差当单位来消元。

## 6. 新条件的全部原节点与零点来源

写 $M=m/g$、$u_i=U_i/g$，原定义是 $M=\tau u$。原节点及零点误差归一为

$$
C'_i=p_i+u_i^3,\qquad
H'_i=n_i+Mu_i^2,\qquad
E'_w=\tau u^2-2M^2,
$$

$$
P'_w=\frac{\tau u^3}{2}-\frac{3M\tau u^2}{2}+M^3.
$$

其普通组合是

$$
\tau(p_i-2n_i)=
\tau C'_i-2\tau H'_i-2P'_w-ME'_w.
\tag{33}
$$

所以 (32) 右端为零是同一个原四节点、$P_w,E_w$ 和四 mean 的必要条件。它不是从八个无关的节点值随意选择参数。

为使未取商来源完整，按以下有限步骤运输：

1. 保 (16) 显示的 $\widehat E$ 乘子。
2. 对 (8) 的三个恢复差依次作有限幂差。若 $F$ 是任一显示多项式，使用
   $F(v)-F(v_0)=(v-v_0)\sum_{\ell=0}^{n-1}v^{n-1-\ell}v_0^\ell$
   逐单项定义普通差商；三个恢复差本身是原四 mean 的组合。
3. 对 $H-H_0$ 与 $\mathcal P-\mathcal P_0$ 使用 (11)、(13)，仍只有原 $J$ 乘子。
4. 将 (31) 中的 $Q_w$ 用 (30) 换回 $J$ 与恒零的原权式 $E_H$。
5. 最后用 (33) 代回八个真节点及两个零点误差。

所有分母均是 (4) 的旧单位与非零有理数。此清单定义了完整普通来源的有限 DAG；不依赖点集上的替换、根理想、泛域逆或参数偏导。

## 7. 用旧单位 d 得到真正首一倒数二次环境

由 (32)–(33)，置

$$
q_0=r+\frac{8(3x+\eta)}L.
$$

则

$$
q_0=\frac{4td}{D^2}.
\tag{34}
$$

右端全为旧单位，所以 $q_0$ 在原商中为单位。其付款有 (32) 的普通误差，不能在未施原条件的裸参数环中预先宣布。

取

$$
\rho=\frac{16t}{Lq_0}
=\frac{4D^2}{Ld}.
\tag{35}
$$

第二个等式说明它可直接以原先已付的 $d$ 定义。没有反演一个未知线性头。$r,d,H$ 的反向恢复是

$$
d=\frac{4D^2}{L\rho},\qquad
r=\frac{16t}{L\rho}-\frac{8(3x+\eta)}L,
$$

$$
H=\frac{x+\eta}{2L\rho}
-\frac{t(x+3\eta)}{2L}.
\tag{36}
$$

把 (34) 代回 (29)，准确得到

$$
\left(1+\frac{\eta D^2}{4}\right)q_0^2
-\frac{32x}{L}q_0+\frac{256xD}{L^2}=0.
$$

再用 (35)，其等价形式是

$$
\boxed{\quad
D\rho^2-2t\rho+1+\frac{\eta D^2}{4}=0.
\quad}
\tag{37}
$$

$D$ 已付，所以 (37) 是真正首一二次环境。它的判别式为

$$
\eta(4-D^3).
\tag{38}
$$

整个 $\eta=0$、$4-D^3=0$ 和所有平方厚度均保留。常数项 $1+\eta D^2/4$ 没有付款，也没有把它的范数反演。

在这些关系下，(25) 进一步写成

$$
\omega=-\frac{8(D-2)}{L\rho},
$$

$$
\boxed{
\frac Fg=
\frac{(D-2)(4t\rho-x-\eta)}{2L\rho},\qquad
V=-\frac{4(D-2)^2}{L},\qquad
J_c=J_\triangle=-\frac{8D(D-2)^2}{L\rho}.}
\tag{39}
$$

本篇只给这些准确原式；不从乘积分解单独支付 $D-2$、$F$ 或 $4t\rho-x-\eta$。

## 8. 完整权根、相关关系与环境范围

先在

$$
R_0=\mathbb Q[t,\eta,(tLD)^{-1}]
$$

上取 (37) 的首一商。它在尚未局部化前是真自由二元环境。随后按原图支持局部化 $\rho,X,Y$ 及其他原已付单位的实际像；不以这些像的范数当作 $R_0$ 上的新单位。

用 (36) 恢复

$$
X=\frac{r+32-d}{2},\qquad
Y=\frac{r+32+d}{2},
$$

再保全部三个首一权式与同点相关关系

$$
h^2-\frac14+\frac4X=0,\qquad
k^2-\frac14+\frac4Y=0,\qquad
z^2-\frac{\eta XY}{4}=0,\qquad hkz-H=0.
\tag{40}
$$

三个首一式在这个已声明的基环上给真实八元环境，再对最后的同点关系取商。不能只保三个范数或任择其平方根。尤其 $h=0,k=0,z=0$ 及其幂零全都保留。

活动权由

$$
a=\frac14-\frac h2,\quad b=\frac14+\frac h2,\quad
c=\frac14-\frac k2,\quad d_{\rm wt}=\frac14+\frac k2
$$

恢复。随后以 (8)、(12)、(36) 恢复完整 $\widehat G$，再乘原 $g$。两块内边始终是 $(t+1)X$ 与 $(t-1)Y$。原零点的 $U_i,m$ 及剩余全部节点、mean、$P,N,H$ 条件按同一恢复带回，绝不以本篇的一条 weighted trace 取代它们。

反向上，由 (37)、(40) 得到 (29)，(36) 直接给 (9) 与 (34)，完整四 mean 恢复遂给四个原 mean，而 (32) 给其真实 weighted 节点组合。故这是原“全部四 mean 加一条 weighted 原节点组合”子系统的双向局部化模型。它没有宣称原全临界图已空。

对一个固定合法 $(t,\eta)$ 几何纤维，首一 $\rho^2$ 环长度至多 2；按旧支持局部化不会增加该有限 Artin 长度。再加三个全部权根的首一二次环境，未取最后相关关系前长度至多 16，取商后仍至多 16。此界仅指归一的权及 Gram 核心：原自由尺度 $g$、物理位置及其额外方程另计。全基环上的未知像局部化也不能被省略后冒称全局自由十六维。

## 9. 与已完成输入的关系

本篇使用已完成 U0、T0 排除支付的 $U,T$，保留原 $S=0$，未调用另一个 S0 首次源的任何计算结果。没有重建或续算 U0/T0 的 gcd、因式域或终端。

新增内容是一般图的完整普通线性 trace (32)、旧 $d$ 倒数给出的首一二次式 (37)、以及全部权根/相关关系的 (40)。所有未付头和原物理零面仍明列。没有数学程序执行，也没有预报这一新两参数模型的秩、互素性或空性。
