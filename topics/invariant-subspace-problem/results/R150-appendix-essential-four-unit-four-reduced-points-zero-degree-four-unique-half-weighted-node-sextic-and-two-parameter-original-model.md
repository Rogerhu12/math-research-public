# R150：唯一半权四邻图的新加权节点六次条件、全局三根规范与两参数恢复

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：已证明，纯原普通恒等式；数学程序执行次数为0。** 接续[唯一半权完整 mean 压缩](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-half-original-nilpotent-compression-and-three-parameter-mean-model.md)，本文将新加权活动节点恒等式完整送回其原 $C_i,H_i,E_w,P_w$，给一个六次必要式。它把三个 mean 比值参数降到两个参数和整个首一三次的全部有序根。另由真实零点三矩支付一个新节点差单位。没有排除整个唯一半权分支，没有执行一般投影或重放先前两半权失败输入。

## 1. 同一原范围及前篇符号

活动权为 $(b_1,b_2,b_3,1/2)$，$\sum b_i=1/2$，零点恰邻全部四活动点，$U_i,U_D,m=\tau U$ 为单位。记

$$
\sigma_i=2b_i,\quad \sigma X=\sum_{i=1}^3\sigma_iX_i,\quad
\tau_B=\sigma/2,\quad
G=\begin{pmatrix}G_B&r\\r^{\mathsf T}&0\end{pmatrix},
$$

$$
B=G_B\operatorname{diag}(b_i),\quad h=B\mathbf1,\quad
\varphi=\tfrac14\sigma h.
\tag{1}
$$

前篇已由完整原 mean 和节点支付 $\varphi$、非零秩一压缩的全部对角覆盖，并得到

$$
\mathscr C=\beta v\otimes\sigma(v\,\cdot),\quad
\sigma v=\sigma(v^2)=0,\quad
\beta,\ v_i,\ v_i-v_j,\ 1-\sigma_i\in A^\times .
\tag{2}
$$

设

$$
s=v_1+v_2+v_3,\quad q=v_1v_2+v_1v_3+v_2v_3,\quad c=v_1v_2v_3,
\quad t=\frac{\beta c}{2\varphi}.
$$

这里 $c,t$ 都是真单位；$s,q$ 没有被反演。三个 $v_i$ 是同一个

$$
p(T)=T^3-sT^2+qT-c
\tag{3}
$$

的全部有序根，Vandermonde 为旧单位。令

$$
r_i=\rho_0+\rho_1v_i+\rho_2v_i^2,\qquad
K=t^2-s^2+4q,\qquad D=sK-8c.
\tag{4}
$$

前篇真四 mean 精确等于以下三个线性系数：

$$
\begin{aligned}
L_2&=-2\rho_0+(t-s)\rho_1+[s(t-s)+2q]\rho_2,\\
L_1&=(s+t)\rho_0+2q\rho_1+[q(s-t)-2c]\rho_2-4\varphi t,\\
L_0&=-c(2\rho_1+s\rho_2)+2\varphi t(s-t).
\end{aligned}
\tag{5}
$$

真 $D$ 节点 mean 为 $E_D=\varphi L_2$。特别，

$$
W:=D(c\rho_2+2\varphi t)-2\varphi t^2K
=4cL_1+2c(s+t)L_2+K L_0,
\tag{6}
$$

$$
D[s(c\rho_2+2\varphi t)-2\varphi t^2]
=16\varphi t^2c+sW.
\tag{7}
$$

所以 $D$ 是原条件单位。所有这些式保 $s=0$、$K=0$ 和原边零面，不借未知首项逆。

## 2. 原半权块的完整加权节点桥

以下身份先对任意 $G_B,r$ 成立，不先施加 (2) 或 mean。保原完整

$$
P(X)=\tfrac12\tau X^3-\tfrac32(\tau X)\tau X^2+(\tau X)^3,
$$

$$
N(X)=\tfrac12\tau((d-F)X^2)-(\tau X)\tau(dX)
 +F(\tau X)^2+\tfrac14\tau(XDX).
\tag{8}
$$

用 $\tau_B,B,h,\varphi$ 在三点上按同一公式定义辅助
$P_B(X),N_B(X)$；它们仅是原式的块展开，不单独添加新方程。记

$$
\mathcal E_i=e_i^B-2(Bh)_i-2h_i^2+4\varphi h_i,\quad
R=\sigma r,\quad
S_B=\tau_B\bigl(P_B((G_B)_i)-2N_B((G_B)_i)\bigr).
\tag{9}
$$

这里 $R$ 是本篇三条 $r_i$ 的加权和，与其它图的同名字母无关。

对任意 $X=(x,z)$，写 $a_x=\sigma x$。直接从 (8) 分离末坐标：

$$
P(x,z)=P_B(x)-\frac{3z}{8}
 [\sigma(x^2)-a_x^2],
\tag{10}
$$

$$
\begin{aligned}
N(x,z)={}&N_B(x)
+\frac18[\sigma(rx^2)-a_x\sigma(rx)]
-\frac{R}{16}[\sigma(x^2)-a_x^2]\\
&+\frac z4[2\varphi a_x-\sigma(hx)] .
\end{aligned}
\tag{11}
$$

$z^2$ 项准确抵消，因为原半权 $a_D=1/2$；(11) 保全部原
$\tau(XDX)$ 项，不使用节点值代定义。

记 $P_i=P(G_i),N_i=N(G_i)$，
$S_{\rm full}=\tau(P_i)-2\tau(N_i)$。由 (10)(11)、$B$ 的真实自伴性和前篇完整块 mean，可逐项得到普通身份

$$
\boxed{\ 
S_{\rm full}
=S_B-\frac12\tau_B[(h+3r)\mathcal E]
+\frac14\tau_B[(R\mathbf1+2h+r)E]
-\left(\varphi+\frac R2\right)E_D .
\ }
\tag{12}
$$

为核清 $1/2$ 的尺度，另一个完整原身份是

$$
P_D-2N_D
=\frac12\tau_B[r(E-\mathcal E)]-\frac R4E_D.
\tag{13}
$$

因此模真四 mean，$\tau_B(r\mathcal E)=-2(P_D-2N_D)$；
若改写为 $\sigma(r\mathcal E)$，系数才为 $-4$。

一个不省略误差的推导是令
$\mathcal Q=\tau_B\mathcal E=\tau_BE-\tfrac32E_D$，
先将 (10)(11) 在三个外围行加权，得到

$$
\begin{aligned}
S_{B,\rm full}
={}&S_B-\frac54\tau_B(r\mathcal E)
-\frac12\tau_B(rBh)-\tau_B(rh^2)
+3\varphi\tau_B(rh)\\
&+\frac R4\operatorname{tr}(B^2)-\frac R2\tau_B(h^2).
\end{aligned}
$$

再加半个 (13)，用

$$
E_D=-2\tau_B(rh)+2\varphi R,
$$

$$
\tau_B(hE)=\tau_B(h\mathcal E)
-\tau_B(rBh)-2\tau_B(rh^2)
+2\varphi\tau_B(rh)+R\tau_B(h^2),
$$

及 $\mathcal Q=\operatorname{tr}(B^2)-4\tau_B(h^2)+8\varphi^2$，
恰得 (12)。这给全部原 mean 的字面普通乘子，而非只报告取商结果。

## 3. 同三根的有限矩展开

现在进入前篇准确秩一恢复图 (2)。令 $\ell=s-t$、$k=h-4\varphi\mathbf1$。
由同一个 (3) 和 $\sigma\mathbf1=1,\sigma v=\sigma v^2=0$，

$$
\begin{array}{c|c}
j&\sigma(v^j)\\ \hline
3&c\\
4&sc\\
5&(s^2-q)c\\
6&(s^3-2sq+c)c
\end{array}
\tag{14}
$$

而

$$
k=\frac{\varphi}{c}[-2qv+\ell v^2].
\tag{15}
$$

设 $A_2=\sigma(k^2),A_3=\sigma(k^3)$，则

$$
A_2=\frac{\varphi^2}{c}\ell(s\ell-4q),
$$

$$
A_3=\frac{\varphi^3}{c^2}\Lambda,\qquad
\Lambda=-8q^3+12s q^2\ell-6q\ell^2(s^2-q)
+\ell^3(s^3-2sq+c).
\tag{16}
$$

前篇 $\mathcal E=2\mathscr Ck-4\varphi\operatorname{diag}(\mathscr C)/\sigma$
给

$$
\mathcal E_i=2\beta\varphi\ell v_i-4\varphi\beta v_i^2,
$$

$$
\tau_B(h\mathcal E)=\beta\varphi^2 K,\qquad
\tau_B(r\mathcal E)
=-\beta\varphi c[2\rho_1+(s+t)\rho_2].
\tag{17}
$$

这使用 $\sigma(vr)=c\rho_2$ 和
$\sigma(v^2r)=c(\rho_1+s\rho_2)$，始终是同三根的完整和。

## 4. 辅助块 trace 的完整低式

记 $\mathcal C_B=\sum_{i,j}b_i b_j(G_B)_{ij}^3$。由前篇的原边恢复，

$$
(G_B)_{ij}
=2\varphi(\sigma_i^{-1}+\sigma_j^{-1})
 -\beta(v_i-v_j)^2\quad(i\ne j),
$$

以及

$$
\sigma_i^{-1}=3-\frac{2q}{c}v_i+\frac s c v_i^2,
$$

直接按 (14) 展开，得到

$$
\begin{aligned}
\mathcal C_B={}&288\varphi^3+4A_3\\
&+\frac{\varphi^3}{c}
 [72s\ell^2-288q\ell+16t^3+24t\ell^2-16s^3+64sq].
\end{aligned}
\tag{18}
$$

这里实际 $G_B$ 对角仍为零。核 (18) 的一种完整方式是先对两个独立
$\sigma$ 变量 $X,Y$ 展开

$$
\mathcal B(X,Y)=6c-2q(X+Y)+\ell(X^2+Y^2)+2tXY.
$$

非对角边为 $2\varphi\mathcal B/c$；将其全部双和减去实际对角贡献
$16\varphi^3\sum_i\sigma_i^{-1}$。因 $\sigma v=\sigma v^2=0$，
混合项只剩 $X^3Y^3$，系数为 $8t^3+12t\ell^2$；
纯单变量项按 (14) 得 (18)。没有使用抽样或数值秩。

其余完整 trace 为

$$
\begin{aligned}
\operatorname{tr}(B^2)&=24\varphi^2+2A_2,\\
\operatorname{tr}(B^3)&=48\varphi^3-\frac{6\varphi^3\ell K}{c},\\
\tau_B(h^2)&=8\varphi^2+A_2/2,\\
\tau_B(h^3)&=32\varphi^3+6\varphi A_2+A_3/2,\\
\tau_B(hBh)&=32\varphi^3+3\varphi A_2+\beta\varphi^2\ell^2/2,\\
\tau_B(he^B)&=96\varphi^3+16\varphi A_2+A_3+
                 \beta\varphi^2(K+\ell^2).
\end{aligned}
\tag{19}
$$

最后一行也由 $\mathcal E=e^B-2Bh-2h^2+4\varphi h$ 和 (17) 直接得到。
从辅助原 $P_B,N_B$ 定义，

$$
\begin{aligned}
S_B={}&\tfrac12\mathcal C_B-\tfrac52\tau_B(he^B)
 +\tau_B(h^3)+\varphi\operatorname{tr}(B^2)
 +2\tau_B(hBh)\\
&-2\varphi\tau_B(h^2)-\tfrac12\operatorname{tr}(B^3).
\end{aligned}
\tag{20}
$$

代 (18)(19)，$A_3$ 全消，得到

$$
\boxed{\ 
S_B=\frac{\varphi^3}{c}
 [(2s+t)K-8t^2(s-t)-16c].
\ }
\tag{21}
$$

式 (14)–(20) 给 (21) 的完整系数展开来源，特别没有只从某个
$q^2$ 或代理必要式重命名这个 trace。

## 5. 真原节点给新的六次条件及普通乘子

定义

$$
J_6=D^2-t^2(s+2t)D+3t^4K .
\tag{22}
$$

以 $s,t$ 权1、$q$ 权2、$c$ 权3，$J_6$ 为权六次。
记 (12) 的实际 mean 误差为

$$
\mathcal T_E=
\frac14\tau_B[(R\mathbf1+2h+r)E]
-\left(\varphi+\frac R2\right)E_D .
$$

由 (5)(6)(12)(17)(21)，完整关系为

$$
S_{\rm full}
=\frac{2\varphi^3}{cD}J_6
+\frac{3\varphi^2t^2}{cD}W
-\frac{3\varphi^2t}{c}L_0+\mathcal T_E.
\tag{23}
$$

例如先用
$2\rho_1+(s+t)\rho_2=2\varphi t(s-t)/c+t\rho_2-L_0/c$，
再用 (6) 消 $\rho_2$，即得全部符号和系数。

原活动与零点值给恒等式

$$
S_{\rm full}=\tau C-2\tau H-2P_w-mE_w,
\qquad m=\tau U,
\tag{24}
$$

其中 $C_i=P_i+U_i^3,H_i=N_i+mU_i^2$，
$E_w=\tau U^2-2m^2,P_w=P(U)$。若临时将 $m$ 独立，
须保原定义的 $(m-\tau U)E_w$ 误差，不能把 (24) 误称自由 $m$ 恒等式。

因此新的必要式有完整普通来源

$$
\boxed{\ 
J_6=\frac{cD}{2\varphi^3}(S_{\rm full}-\mathcal T_E)
-\frac{3t^2}{2\varphi}W+\frac{3tD}{2\varphi}L_0.
\ }
\tag{25}
$$

(6) 与前篇的真实 Vandermonde 将 $W,L_0$ 送回四原 mean。
所有分母 $c,D,\varphi$ 已有原单位证书。乘有限分母积即给原环中的
普通旧单位正倍数返回。没有任何新数学执行。

## 6. 无 pivot 依赖的全局三根规范

前篇三个对角图上，$v$ 的不同规范只相差一个单位因子；
$\beta$ 按其平方反比变化，$t=\beta c/(2\varphi)$ 同比例变化。
故

$$
w_i=v_i/t
\tag{26}
$$

在图交上准确一致。

这些坐标可直接在整个原商写出。前篇 (2) 的全部 $v_i$ 都为单位，
所以各对角图中每个 $\mathscr C_{jk}$ 都为单位；用前篇的有限普通
对角覆盖合成，它们全局也为单位。若 $\{i,j,k\}=\{1,2,3\}$，

$$
w_i=\frac{2\varphi\,\sigma_k}{\mathscr C_{jk}} .
\tag{27}
$$

自伴性保证交换 $j,k$ 不改变右式。没有取平方根或挑某个复嵌入。

记

$$
n=\sum_iw_i=s/t,\quad
q_0=q/t^2,\quad c_0=\prod_iw_i=c/t^3,\quad
k_0=K/t^2,\quad z=D/t^3.
\tag{28}
$$

$c_0,z$ 为单位，所有 $w_i,w_i-w_j,2w_i-n$ 也是前篇原单位像。
(22) 准确化为

$$
z^2-(n+2)z+3k_0=0,\qquad z=nk_0-8c_0.
$$

因此只除非零有理常数，双向得到

$$
\boxed{\quad
k_0=\frac{z(n+2-z)}3,\qquad
q_0=\frac{k_0+n^2-1}{4},\qquad
c_0=\frac{z[n(n+2-z)-3]}{24}.
\quad}
\tag{29}
$$

故原 weighted trace 后的三个 $w_i$ 是同一首一三次

$$
T^3-nT^2+q_0T-c_0
\tag{30}
$$

的全部有序根。没有选根；真 Vandermonde 和 $c_0$ 的局部化仅保
此前已付的原像。$k_0$、$n$、$q_0$ 和边值的零纤维并未删除。

权恢复为

$$
\sigma_i=\frac{w_jw_k}{(w_i-w_j)(w_i-w_k)},\qquad b_i=\sigma_i/2.
\tag{31}
$$

三个 $r_i$ 仍按 $r_i=\widehat\rho_0+\widehat\rho_1w_i+
\widehat\rho_2w_i^2$，其中

$$
\widehat\rho_2=\frac{2\varphi}{c_0}
 \left(\frac{k_0}{z}-1\right)
=\frac{2\varphi(n-1-z)}{3c_0},
$$

$$
\widehat\rho_1=\frac{\varphi(n-1)}{c_0}
-\frac{n\widehat\rho_2}{2},\qquad
\widehat\rho_0=-\frac{\varphi(n-1)^2}{2c_0}
 +\left[\frac{n(n-1)}4+q_0\right]\widehat\rho_2.
\tag{32}
$$

外围边的紧式为

$$
(G_B)_{ij}
=\frac{2\varphi}{c_0}(w_i-w_j)^2(n-1-2w_k)
\quad(\{i,j,k\}=\{1,2,3\}).
\tag{33}
$$

它来自前篇原边式和
$\sigma_i^{-1}+\sigma_j^{-1}
=(w_i-w_j)^2(n-2w_k)/c_0$。
最后的因子 $n-1-2w_k$ 未被宣称为单位。

式 (29)–(33) 是真 mean 加新 weighted trace 的双向恢复：
参数为 $(n,z)$、全部有序三根及尺度 $\varphi$，随后仍施加其余
全部原节点、零点条件、十一 $H$、十六最高系数和物理列条件。
不是只凭两参数模型就宣布全原商有限或为空。

## 7. 真零点三矩另付一个原节点差单位

此节独立保零点四个值，不能把 $\sigma$ 当作完整四权 trace。
写

$$
d_0=U_D,\quad y_i=U_i\ (i\in B),\quad
M=\sigma y=2m-d_0,
$$

并令 $s_y,q_y,c_y$ 为三个 $y_i$ 的普通对称式。$c_y$ 为原四邻单位。
由真实 $E_w,P_w$，

$$
\sigma(y^2)=M^2+2Md_0+2E_w,
$$

$$
\sigma(y^3)=M^3+3M^2d_0+3Md_0^2+4P_w+6mE_w .
$$

在同三根的首一三次上取 $\sigma$，得到完整普通身份

$$
\boxed{\ 
c_y=M\bigl[M^2+3Md_0+3d_0^2-s_y(M+2d_0)+q_y\bigr]
 +4P_w+(6m-2s_y)E_w.
\ }
\tag{34}
$$

所以 $M=2m-U_D$ 在整个唯一半权原商中为单位，没有先假设三个
$U_i$ 互异，也没有删除它们的任何碰撞。

原 $D$ 节点又给

$$
P_D-2N_D=C_D-2H_D+U_D^2(2m-U_D).
\tag{35}
$$

故 $P_D-2N_D$ 为真原单位。另一方面，由 (13)、(17)、(5)，在
原 mean 商中

$$
P_D-2N_D
=\frac{\beta\varphi t}{2}
 [2\varphi(s-t)+c\rho_2].
\tag{36}
$$

在 (26) 的全局规范和 (29) 中，化为

$$
P_D-2N_D=\frac{2\varphi^3}{3c_0}(4n-4-z).
\tag{37}
$$

未施加新 trace 时，右侧还须加
$2\varphi^3[z^2-(n+2)z+3k_0]/(3c_0z)$，
其普通来源正是 (25)。式 (13) 同时保全部 mean 误差。

由 (34)–(37)，新增实际支持为

$$
4n-4-z\in A^\times.
\tag{38}
$$

同样，(29) 与旧 $c_0,z$ 给
$n(n+2-z)-3$ 为单位。没有支付 $n+2-z$；因此 $k_0=0$ 整面仍在。

## 8. 已成范围与仍须推进的真实条件

新增结果为 (25) 的完整原六次必要式、(29)–(33) 的全局两参数加
整三根恢复，以及 (34)(38) 的原单位。全部 inverse 都有指定原
来源，普通 mean 误差由 (12)、(25) 和前篇线性系数明确保留。
未知活动边、邻值碰撞、首一三次的全部标签和真实物理无穷远点都未删去。

剩余唯一半权图仍须同时满足全部四 $P_i,N_i$ 与同一 $U_i,m$、
原 $N(w)$、完整物理多项式及 rank 条件。本文不称这些图已空，
不把一个几何纤维描述冒作全参数原理想的充分条件。没有数学执行、
pilot、旧失败源修改或尾部续算。

