# R150：四邻非零矩两半权图的全 mean 正规形与半权对边单位

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。
日期：2026-11-29（UTC）。

**状态：已证明，完整原四 mean、同点八个 $H/C$ 节点值与手写一元证书；无数学程序执行。** 在真实 unit $1+1+1+1$ 四邻、$m\ne0$ 图中，权取 $(a,-a,1/2,1/2)$ 及其置换。本文给全部四个活动 mean 的准确普通理想正规形，并证明两个半权活动点之间的 Gram 边为单位。

与前篇的自极接触证明不同，本篇末端只用原 Gram、mean 及完整同点节点值。它仍保持其原物理范围，特别没有将 $m\ne0$ 结论移到 $m=0$，也没有排除一般两半权图。

## 1. 原四邻数据及本条件图的单位

实际活动列记为 $u_A,u_B,u_C,u_D$，实际孤立零列为 $w$。它们是五个不同物理点上的原列，五列独立。权为

$$
(a_A,a_B,a_C,a_D)=(a,-a,\tfrac12,\tfrac12),
$$

$$
U_i=K(u_i,w),\qquad m=\sum_i a_iU_i.
\tag{1}
$$

本篇 $a,U_A,U_B,U_C,U_D,m$ 都是原图单位。由[三半权整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-triple-half-weight-and-three-line-central-cubic-exclusion.md)，在本精确权面内

$$
g=1-2a,\qquad h=1+2a,\qquad \Delta=gh=1-4a^2
\tag{2}
$$

均为真单位。这项来源保持完整原物理条件，不是从一个抽象 mean 子系统自行支付。

记原 Gram 的六条边为

$$
x=G_{AB},\quad y=G_{CD},\quad
p=G_{AC},\quad q=G_{AD},\quad r=G_{BC},\quad s=G_{BD}.
\tag{3}
$$

原三次型的准确原因式为

$$
P_a(X)=a\,p_X\bigl[3J_X^2+\Delta p_X^2-3q_X^2\bigr],
$$

$$
p_X=\frac{X_A-X_B}{2},\quad q_X=\frac{X_C-X_D}{2},\quad
J_X=\frac{X_A+X_B}{2}-\tau X.
\tag{4}
$$

在 $A$ 的原节点行 $G_A$ 上，$p_X=-x/2$。原 $C_A=P_a(G_A)+U_A^3=0$ 因而立即支付 $x$ 为单位：$P_a(G_A)$ 是单位，且含因子 $x$。没有预设任何其它边非零。

原定义保持为

$$
D=G\operatorname{diag}(a,-a,\tfrac12,\tfrac12),\quad
d=D{\bf1},\quad F=\tfrac12\tau d,\quad
e_i=\sum_j a_jG_{ij}^2,
$$

$$
E_i=e_i-2(Dd)_i-2d_i^2+4Fd_i.
\tag{5}
$$

它们就是[完整原五点字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)的四个活动 mean；不是对边参数新求的偏导。

## 2. 保全部零边的线性坐标与四 mean 的完整普通身份

定义

$$
P=\frac{p+q}{2},\quad R=\frac{r+s}{2},\quad
U=\frac{p-q}{2},\quad V=\frac{r-s}{2},
$$

$$
L=P-R,\quad Z=U-V,\quad B=gP+hR,\quad M=gU+hV.
\tag{6}
$$

该变换的普通逆只除以 $2$：

$$
P=\frac{B+hL}{2},\quad R=\frac{B-gL}{2},\quad
U=\frac{M+hZ}{2},\quad V=\frac{M-gZ}{2}.
\tag{7}
$$

另设

$$
T=2B-\Delta x,\qquad \eta=L-2ax,
$$

$$
Y=y+\frac{\Delta\eta}{4a},\qquad
Q=Z^2-\eta^2-\frac{\Delta x^2}{4}.
\tag{8}
$$

这里 $M,T,Y,Q$ 都是本篇新坐标或必要式；没有反演它们。为直接核原来源，定义两个完整普通多项式

$$
\mathcal S=-\frac{B^2}{2}-\frac{\Delta L^2}{2}
+\frac{\Delta Z^2}{2}-4a^2xB+2a\Delta xL,
$$

$$
\mathcal C=a\bigl[(2ax-L)B-2axy\bigr].
\tag{9}
$$

从 (5) 完整展开得到四个未取商身份

$$
\begin{aligned}
E_A&=\frac{\mathcal S}{2}+axT+\frac{\mathcal C}{2a}
       +\frac{M^2}{4}+\frac{MZ}{2},\\
E_B&=\frac{\mathcal S}{2}-axT-\frac{\mathcal C}{2a}
       +\frac{M^2}{4}-\frac{MZ}{2},\\
E_C&=\mathcal C+M(aZ+2a^2x),\\
E_D&=\mathcal C+M(aZ-2a^2x).
\end{aligned}
\tag{10}
$$

例如原 $d$ 与 $F$ 为

$$
d_A=P-ax,\quad d_B=R+ax,\quad
d_C=a(L+Z)+y/2,\quad d_D=a(L-Z)+y/2,
$$

$$
F=aL-a^2x+y/4.
\tag{11}
$$

在 (7) 中 $U^2-V^2=MZ+2aZ^2$，
$gU^2+2aUV=(M^2+2MZ+\Delta Z^2)/4$，
$hV^2-2aUV=(M^2-2MZ+\Delta Z^2)/4$。
代这些式到原 (5)，分别给 (10)；原全部 $d_i^2$ 和 $(Dd)_i$ 都保留。

特别，(10) 给

$$
M=\frac{E_C-E_D}{4a^2x},
$$

$$
\mathcal C=E_C-M(aZ+2a^2x),\qquad
\mathcal S=E_A+E_B-M^2/2,
$$

$$
T=\frac{E_A-E_B-\mathcal C/a-MZ}{2ax}.
\tag{12}
$$

令 $B_0=\Delta x/2$，继续有准确普通身份

$$
Y=-\frac{\mathcal C}{2a^2x}
  +\frac{T}{2}\left(1-\frac{L}{2ax}\right),
$$

$$
Q=\frac2\Delta
\left[\mathcal S+T\left(\frac{B+B_0}{4}+2a^2x\right)\right].
\tag{13}
$$

反向从 (8)、(9) 可恢复 $\mathcal C,\mathcal S$，再由 (10) 恢复全部 $E_i$。所以

$$
\langle E_A,E_B,E_C,E_D\rangle
=\langle M,T,Y,Q\rangle
\tag{14}
$$

在本原局部化环中严格成立。这里所有逆仅为已付 $a,x,\Delta$ 和非零有理常数。

## 3. 全 mean 后的准确边重建

模 (14)，令 $\eta$ 与 $Z$ 保全部根，得到

$$
Z^2-\eta^2=\frac{\Delta x^2}{4},\qquad
y=-\frac{\Delta\eta}{4a},
\tag{15}
$$

$$
\begin{aligned}
p&=\frac{h}{2}(\eta+Z)+\frac{h^2x}{4},&
q&=\frac{h}{2}(\eta-Z)+\frac{h^2x}{4},\\
r&=-\frac{g}{2}(\eta+Z)+\frac{g^2x}{4},&
s&=-\frac{g}{2}(\eta-Z)+\frac{g^2x}{4}.
\end{aligned}
\tag{16}
$$

本篇接着排除 $y=0$。在这个完整闭面，由 (15) 的真单位系数，$\eta=0$，并可定义

$$
\rho=\frac{2Z}{x},\qquad \rho^2=\Delta.
\tag{17}
$$

这是保两根的真 étale 二次环境；没有选择 $\rho$ 的符号。四条 cross 边成为

$$
p=\frac{x h(h+\rho)}4,\quad
q=\frac{x h(h-\rho)}4,\quad
r=\frac{x g(g-\rho)}4,\quad
s=\frac{x g(g+\rho)}4.
\tag{18}
$$

本节未倒这些 cross 边，也未倒 $h\pm\rho$ 或 $g\pm\rho$。所有可能为零的 cross 值均在下文保留。

## 4. 完整原 $P_i,N_i$ 表：不删任何 $mU_i^2$

令

$$
N_a(X)=\frac12\tau((d-F)X^2)
       -(\tau X)\tau(dX)+F(\tau X)^2+\frac14\tau(XDX).
\tag{19}
$$

四个真节点值仍为

$$
P_i=P_a(G_i),\quad N_i=N_a(G_i),\qquad
C_i=P_i+U_i^3,\quad H_i=N_i+mU_i^2.
\tag{20}
$$

由于 $U_i,m$ 为单位，(20) 给全部 $P_i,N_i$ 为原商单位。

为使下面的全部系数可从原式直接核对，写一般输入的
$z_X=\tau X$ 及 (4) 的 $J_X,p_X,q_X$。
在完整 (14) 与 $y=0$ 后，(19) 的准确二次型为

$$
\begin{aligned}
N_a(X)=ax\biggl[
 &\frac{\Delta}{4}z_Xp_X+\frac{\rho}{4}z_Xq_X
 -\frac a2J_X^2+\frac{\Delta}{2}J_Xp_X+\frac{\rho}{4}J_Xq_X\\
 &-\frac{a\rho}{2}p_Xq_X+\frac a2q_X^2
\biggr].
\end{aligned}
\tag{21}
$$

这是从完整 $\tau(XDX)$ 及其余三项得到的二次型，未用 $C_i$ 或 $H_i$ 反推定义。原行的四坐标代入值为

$$
\begin{array}{c|c|c|c|c}
i&z_X/x&J_X/x&p_X/x&q_X/x\\ \hline
A&1/4+a^2&\Delta/4&-1/2&h\rho/4\\
B&1/4+a^2&\Delta/4&1/2&-g\rho/4\\
C&2a^2+a\rho/2&\Delta/4&a+\rho/4&0\\
D&2a^2-a\rho/2&\Delta/4&a-\rho/4&0
\end{array}
\tag{22}
$$

其中 $F=a^2x$。以 (4)、(21)、(22) 逐项代入，得到完整表

$$
\begin{array}{c|c|c}
i&P_i&N_i\\ \hline
A&
\displaystyle\frac{a\Delta x^3}{8}(6a^2+3a-1)&
\displaystyle\frac{a\Delta x^3}{16}(6a^2+2a+4a^3-1)\\[2mm]
B&
\displaystyle-\frac{a\Delta x^3}{8}(6a^2-3a-1)&
\displaystyle-\frac{a\Delta x^3}{16}(6a^2-2a-4a^3-1)\\[2mm]
C&
\displaystyle\frac{a\Delta x^3}{16}(4a+\rho)(1+2a\rho)&
\displaystyle\frac{a\Delta x^3}{32}[4a+\rho(1+4a^2)]\\[2mm]
D&
\displaystyle\frac{a\Delta x^3}{16}(4a-\rho)(1-2a\rho)&
\displaystyle\frac{a\Delta x^3}{32}[4a-\rho(1+4a^2)]
\end{array}
\tag{23}
$$

所有带 $\rho$ 的乘回仅按原首一 $\rho^2-\Delta$ 做普通短除。在原环里，(21)–(23) 的误差也完整保留：先依 (12)–(13) 置 $M,T,Y$ 为零，再以 $y=0$ 置 $\eta=0$，最后按 (17) 短除。每次替换的差都是相应原式乘其普通多项式差商；这些式的已付系数逆已在 (12)–(13) 列全。因而表 (23) 的每项有完整四 mean、$y$ 的普通返回，不把自由二次环境的等式冒作未取商恒等式。

## 5. 同点八原值给必要标量的普通来源

以下只提取需要的原值组合。记

$$
Z_i=U_iH_i-mC_i=U_iN_i-mP_i.
\tag{24}
$$

因 $mN_i$ 为单位，

$$
\frac{U_i}{2m}-\frac{P_i}{2N_i}
=\frac{Z_i}{2mN_i}.
\tag{25}
$$

又有未取商的普通身份

$$
F_i=N_i^2H_i-m(U_iN_i+mP_i)Z_i
=N_i^3+m^3P_i^2.
\tag{26}
$$

所以

$$
T_{AB}=P_A^2F_B-P_B^2F_A
=P_A^2N_B^3-P_B^2N_A^3
\tag{27}
$$

来自同一原 $A,B$ 的四个 $H/C$，没有拼接不同的 $m$。

令 $\omega=a^2$，定义

$$
H=6\omega-1,\qquad X_*=2a(1+2\omega),\qquad Y_*=3a.
$$

(23) 的 $A,B$ 两对括号分别为 $H\pm Y_*$、$H\pm X_*$。它们均由原 $P_i,N_i$ 支付为单位。特别，以下两个实际乘积为单位：

$$
D_{AB}=(H+X_*)(H-X_*)
=-16\omega^3+20\omega^2-16\omega+1,
$$

$$
\begin{aligned}
D_{CD}
&=[4a+\rho(1+4\omega)][4a-\rho(1+4\omega)]\\
&=64\omega^3+16\omega^2+12\omega-1.
\end{aligned}
\tag{28}
$$

这里不是反演未知范数：它们逐项是 (23) 中真 $N_i$ 的已付原单位像。

以 $v_i=P_i/(2N_i)$，从 (23) 得

$$
a(v_A-v_B)
=\frac{2\omega(1-4\omega)(6\omega-1)}{D_{AB}},
$$

$$
\frac{v_C+v_D}{2}
=\frac{128\omega^3-16\omega^2+16\omega-1}{D_{CD}}.
\tag{29}
$$

原定义 $\sum_i a_iU_i=m$ 与 (25) 给

$$
\sum_i a_iv_i-\frac12
=-\sum_i\frac{a_iZ_i}{2mN_i}.
\tag{30}
$$

因此下列六次多项式是必要原式：

$$
\begin{aligned}
R_6(\omega)={}&(-96\omega^3+40\omega^2-4\omega)D_{CD}\\
 &+(192\omega^3-48\omega^2+20\omega-1)D_{AB}.
\end{aligned}
\tag{31}
$$

其普通来源精确为

$$
R_6=2D_{AB}D_{CD}\left(\sum_i a_iv_i-\tfrac12\right)
=-\frac{D_{AB}D_{CD}}m\sum_i\frac{a_iZ_i}{N_i},
\tag{32}
$$

连同 §4 已明确的四 mean 与 $y$ 误差。全部分母为原 $m,N_i$ 或先前已付权、边单位。

另一方面，

$$
(H+Y_*)^2(H-X_*)^3+(H-Y_*)^2(H+X_*)^3=2H E_5(\omega),
$$

$$
E_5(\omega)=1344\omega^5-288\omega^4-924\omega^3
             +432\omega^2-39\omega+1.
\tag{33}
$$

这个式子可直接按偶部核对：括号为
$(H^2+Y_*^2)(H^2+3X_*^2)-2Y_*X_*(3H^2+X_*^2)$。
代 (23) 到 (27)，准确得到

$$
H E_5
=-\frac{2^{17}}{a^5\Delta^5x^{15}}T_{AB}.
\tag{34}
$$

这里也仅除以已经付清的原单位。

## 6. $H$ 的普通付款及真正两一元式

由 (31) 直接代入，

$$
R_6(1/6)=-\frac{544}{243}\ne0.
\tag{35}
$$

例如在 $\omega=1/6$，
$D_{AB}=-32/27$、$D_{CD}=47/27$，
而第二行括号为 $17/9$，故得到 (35)。
定义普通五次商

$$
Q_5(\omega)=\frac{R_6(\omega)+544/243}{6\omega-1}.
$$

分子在 $1/6$ 为零，故这确是 $\mathbb Q[\omega]$ 多项式，且

$$
(6\omega-1)\frac{243Q_5}{544}
=1+\frac{243R_6}{544}.
\tag{36}
$$

所以 $H=6\omega-1$ 在当前原商中为单位；不是先假设该头不零。将 (34) 与 (36) 合并得到 $E_5$ 本身的普通原来源。至此原条件给同一点的

$$
R_6(\omega)=E_5(\omega)=0.
\tag{37}
$$

## 7. 手写模 $5$ 完整 Euclid 与特征零普通返回

$R_6,E_5$ 的实际最高次数为 $6,5$，最高系数为

$$
-9216,\qquad1344,
$$

均为 $5$-整单位。因此它们的模 $5$ 度数不下降。将二式模 $5$ 后乘以 $4$ 首一化，得到

$$
\begin{aligned}
h&=\omega^6+3\omega^5+2\omega^3+\omega^2+1,\\
e&=\omega^5+3\omega^4+4\omega^3+3\omega^2+4\omega+4.
\end{aligned}
$$

设

$$
q=\omega^4+4\omega^3+2\omega^2+\omega+1,\quad
r=\omega^3+4\omega^2+4\omega,
$$

$$
s=\omega^2+2\omega+2,\qquad l=3\omega+1.
$$

完整普通除法链为

$$
\begin{aligned}
h&=\omega e+q,\\
e&=(\omega+4)q+r,\\
q&=\omega r+3s,\\
r&=(\omega+2)s+l,\\
s&=2\omega l+2.
\end{aligned}
\tag{38}
$$

每行均可逐系数乘回，最后余数 $2$ 为 $\mathbb F_5$ 单位。两原 QQ 次数均被真实保持，故其固定 $6+5$ Sylvester 行列式模 $5$ 非零，因而在 $\mathbb Q$ 非零。普遍伴随恒等式给

$$
A(\omega)R_6(\omega)+B(\omega)E_5(\omega)=1,
\qquad A,B\in\mathbb Q[\omega].
\tag{39}
$$

(39) 的普通乘子可不展开地严格定义为该固定 Sylvester 矩阵的首伴随列除以其非零有理行列式；(38) 已支付该常数非零，不需要运行结式。将 (32)、(34)、(36) 与 §4 的全部普通误差代回 (39)，得到当前精确 $y=0$ 原条件理想中的 $1$。

这不是把一个模剩余点排除提升为任意 QQ 图；(38) 用在两个固定整数一元式的完整次数上，以证明其 QQ 互素。原位置、权、边和节点的全部来源在前六节已有明确运输。

## 8. 原结论与后继范围

由上述普通身份，

$$
(I_{\rm phys},\,G_{CD})=(1)
$$

在本篇四邻、$m\ne0$、$(a,-a,1/2,1/2)$ 条件图成立。因此两个半权点之间的原边 $G_{CD}$ 是真单位。结合 (15)，$\eta$ 也在同一范围成为单位；原相反权点间的边 $G_{AB}$ 已由 $C_A$ 支付。

这只关闭两半权图的 $CD=0$ 整面。其余四条 cross 边没有被预先反演；一般 $CD\ne0$ 仍须保全部原 $C_i,H_i$、零节点条件、十一 $H$ 系数、十六最高系数和五个真实物理列条件。全 mean 的准确模型 (14)–(16) 可继续用于该余图，但它本身不等同于整个临界图。

本文没有数学程序执行，没有新的运行记录，也没有修改或续算任何已冻结目标。
