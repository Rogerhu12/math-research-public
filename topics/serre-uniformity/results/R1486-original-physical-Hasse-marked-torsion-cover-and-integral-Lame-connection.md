# R1486　原短六阶源的 Weierstrass 模型、满二与射影三挠覆盖及 CM 周期的整 Gauss–Manin 框架

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；o1_theta_resume / root。**已证明下述实际模型、标记覆盖、整联络及特殊纤维 p 曲率。** 原共同零、模 p² 全胶合与 Serre 主目标仍开放。全文纸证。


取 $p=6k-1\equiv-1\bmod12,\ p>37$，$m=3k-1,\ N=k-1,\ a=2k,\ n=2k-1$。$Q(z)$ 是 R1475 的移动 Jacobi 多项式，$Q(0)=1$。$Q_{\rm J}(B)$ 是 R1229 的首一多项式；写 $B=b^3,\ X=1-B,\ A(b)=bQ_{\rm J}(B),\ q(X)=Q_{\rm J}(1-X),\ Q_0=\binom mN,\ A_1=q(0)=-Q_0$。$Q_{\rm J}(1-B)=-Q_{\rm J}(B)$。以下 $s$ 是 R1275 的 Fermat 坐标 $z$，以便保留 $z$ 表示移动参数。字面 Hasse 标量采用短模型及 $\omega_f=dx/(2y)$ 的规范 $[x^{p-1}](x^3+Lx+M)^m$。

## 1. 同一 Hasse 系数和原 Igusa 曲线

R1483 的椭圆二次原函数记为 $\mathcal A$，以区别于 $A(b)$。它在 $E_{\rm aux}:y_*^2=b^3-1$ 上，$u=b^{-3},\,D_*=-y_*\partial_b/3$，满足
$$
 -4D_*^2\mathcal A=f(u),\qquad f(u)=(1-u)^k J_N(u),\qquad J_N(u)=Q(1-u)/Q(1).
 \tag{1}
$$
这个有理函数是以下整 Weierstrass 族在特征 $p$ 的字面 Hasse 标量：
$$
 \mathcal E_u:\ y_u^2=x_u^3-3(1-u)x_u+(1-u)(2-u).
 \tag{2}
$$
取 $z=1-u,\ t_0^2=z$。R1475 §3 的真六次盖商是 $Y^2=T^3-3T-(1+z)/t_0$。其 Hasse 标量为 $-t_0^{-N}(-1)^N\binom mN Q(z)$，因为 R1475 的归一变量满足 $\lambda^6=t_0$，原 $N$ 槽等于归一槽的 $\lambda^{6N}$ 倍，而商的拉回微分含 $t^4-1$ 的负号。取 $r^2=-t_0$ 并令 $(x_u,y_u)=(r^2T,r^3Y)$。系数给 (2)，微分乘 $r^{-1}$，字面 Hasse 乘 $r^{p-1}$（亦可取上述二项式的 $p-1$ 槽直接验证）。$m,N$ 均奇，$r^{p-1}t_0^{-N}=(-t_0)^m t_0^{-N}=-z^k$。又
$$
 Q(1)=\binom{2m}N/\binom mN=-1/\binom mN,\qquad A_1Q(1)=1 .
 \tag{3}
$$
故 Hasse 正是 (1) 的 $f$。等式为有理多项式恒等，不依赖选择 $r$。该模型的判别式为 $-432u^2(1-u)^2$；Hasse 读数在奇异参数处是同一模型的系数延拓。

令 $u=b^{-3}$ 并取 $(x_b,y_b)=(b^2x_u,b^3y_u)$，得到
$$
 \mathcal E_b:\ y_b^2=x_b^3+3bXx_b+X(1-2B),\qquad
 \Delta_b=-432X^2,\quad j_b=6912BX,\quad\omega_b=b^{-1}\omega_u .
$$
此处 $z=-X/B$。R1478 的原 Pfaff 给 $Q(z)=A_1^{-1}B^{-N}q(X)$。因 $k$ 偶且 $3(k+N)=p-2$，在函数域内
$$
 f(b^{-3})=\frac{X^k q(X)}{b^{p-2}}
   =\frac{h(b)}{b^{p-1}},\qquad h(b)=X^kA(b).
 \tag{4}
$$
故 $\mathcal E_b$ 的字面 Hasse 正是原 $h(b)$。特别原 R1229 的 $I:u_I^m=h$ 给 $-4D_*^2\mathcal A=(u_I/b^2)^m$，在实际纤维积上按可分拉回读取源的函数值。在普通开集，绝对 Cartier 固定的非零微分 $t\omega_b$ 的条件为 $t^{p-1}=h$，因为绝对 Cartier 对底域标量取 $p$ 次根。该帧的 $\{\pm1\}$ 商由 $t^2=u_I$ 给出，正是 $I$ 的函数域。比如在原简单 SS 根的赋值一保证两个 Kummer 方程的相应次数确足。这里不从特殊纤维的帧指定整的 Frobenius 分裂。

## 2. 在原 CM 标记上得到真实平滑族

在原 Fermat 三次曲线 $F:b^3+s^3=1$ 上令 $r_s^2=s$。取 $x_b=sx,\ y_b=r_s^3y$，得到
$$
 \mathcal E_F:\quad y^2=x^3+3bs x+s^3-b^3,\qquad
 \Delta_F=-432,\quad\omega_b=r_s^{-1}\omega_f .
 \tag{5}
$$
各坐标等式指重叠函数域；右边的整数方程本身延拓过 $s=0$ 的三个点，那里判别式仍为单位。$h(b)=s^m\mathfrak h$ 而 $h(b)=s^{3k} A(b)$，故
$$
 \mathfrak h=\operatorname{Ha}(\mathcal E_F,\omega_f)=sA(b)=A_1 f_1 .
 \tag{6}
$$
最后一步用 R1275.4 的原 $f_1=sbQ_{\rm J}(s^3)/Q_0$ 及上述反射。$s=0$ 处由 $A(b)\ne0$ 知 $\mathfrak h$ 是简单零。因而原 $b$ 模型在 CM 的高阶零中，来自三次参数和二次扭的因子均已保留。

取 R1275 的 $v_0^2=-108,\ \gamma^3=-4v_0^2,\ \kappa=\gamma/(2v_0)$，整式在含这些单位及 $\zeta_3$ 的 $p$ 进未分歧基环上读取（或先在特征零代数数域作，再于 $p$ 约化）。同一三次商及标记为
$$
 E_0:\ V^2=U^3+v_0^2,\quad U=\gamma bs,\quad V=v_0(b^3-s^3),\quad
 Q_E=(0,v_0),\quad \omega_0=dU/(2V),\quad D=d/\omega_0 .
$$
$D U=2V,\ D V=3U^2,\ \partial=\kappa D,\ \partial s=b^2,\ \partial b=-s^2$。于是 (5) 真下降到 $E_0$ 的仿射部上
$$
 \mathcal E:\ y^2=x^3+Lx+M,\qquad L=\ell_0 U,\quad M=m_0 V,\qquad
 \ell_0=3/\gamma,\quad m_0=-1/v_0 .
 \tag{7}
$$
$4\ell_0^3+27m_0^2=0,\ 4L^3+27M^2=27$。原 $E_{\rm aux}$ 的 (1) 和原 $E_0$ 上的 (7) 通过同一 $b,s$ 和 (4) 相接；它们的导子分别是 $D_*,D$。

## 3. 满二与射影三标记分别给原三次商和倍二塔

以下先在含原标记的几何函数域上核对分裂域。该层的整数阶均素于 $p$。令 $\zeta=\zeta_3$，则 (5) 的三个二挠横坐标为
$$
 e_i=\zeta^i b-\zeta^{-i}s\quad (i=0,1,2).
$$
直接代入 (5) 得三根；判别式为单位，故仿射部无碰撞。由对 $i$ 作三个角色和可以反求 $b,s$（例如 $b=\sum\zeta^{-i}e_i/3$）。因此二挠分裂域精确是原 $F/E_0$ 三次域。取 $e_0$ 作首根则 Legendre 参数为 $(e_2-e_0)/(e_1-e_0)$；若再选 Legendre 微分，尚有 $(e_1-e_0)^{1/2}$ 的坐标因子。

三挠的四条无向线由横坐标的四次多项式
$$
 x^4+2Lx^2+4Mx-L^2/3
$$
给出。此式亦由 $x(2P)=x(P)$ 的切线式直接得到。令四根之和为零，把三种成对分组的根和分别平方，记所得三个值为 $t_i$。四根可写成 $(s_1+s_2+s_3)/2,(s_1-s_2-s_3)/2,(-s_1+s_2-s_3)/2,(-s_1-s_2+s_3)/2$，其中 $s_i^2=t_i,\ s_1s_2s_3=-4M$。比较四次的系数给
$$
 (t+4L/3)^3=16(4L^3+27M^2)/27=16,\qquad
 t_i=-4(U-U_i)/\gamma,\quad U_i^3=-v_0^2 .
 \tag{8}
$$
所以这四个横坐标的分裂域，恰由 $\sqrt{U-U_i}$ 的任意两项生成。常数 $-4/\gamma=4\kappa^2$ 已是指定底域中的平方。函数 $U-U_i$ 的除子是 $2(T_i)-2(O)$，$T_i=(U_i,0)$。取两项或两项的积若为平方，其半除子必须主，从而会使 $T_i=O$ 或 $T_i+T_j=O$；均与三非零二挠的群律矛盾。因此这确是四次域。并且
$$
 U(2P)-U_i=
 \frac{\big((U(P)-U_i)^2-(U_i-U_j)(U_i-U_l)\big)^2}{4V(P)^2},
 \quad \{i,j,l\}=\{1,2,3\},
$$
故该域嵌进实际 $[2]:E_0\to E_0$ 源域，次数相同决定为等号。这份计算是在一般点作的函数域等式，随后由正规化取全部点，不在 $M=0$ 的二挠标记处除 $M$。

因此相对 (7) 同时分裂全部二挠点与全部三挠无向线的覆盖是
$$
 F\times_{E_0,[2]} E_0\longrightarrow E_0 ,
 \tag{9}
$$
度 $3\cdot4=12$，两域次数互素；两映射均为原椭圆上的可分无歧同源（$F$ 选一个映至 $O$ 的无穷点作原点）。这是同一物理族的射影满六标记：在三挠上固定全部四线的线性变换恰是标量 $\{\pm1\}$，在二挠上 $-1$ 本已无作用。有向三挠点的纵坐标或选取中心符号时须保留这最后一层。这里的结论是 (7) 的相对扭点域；未从粗 $j$ 相等替代坐标、微分或有向 Weil 基。

## 4. 整联络、两个 CM 初值与完整 $p$ 曲率

在 (7) 的相对 de Rham 空间取 $\omega_f=dx/(2y),\,\eta=x\omega_f$。置
$$
 c=\ell_0/(3m_0)=-v_0/\gamma=-1/(2\kappa).
$$
有 $DL=6cM,\ DM=-4cL^2/3$。对纤维坐标作微分，写 $F_x=x^3+Lx+M$，则 $d_{\rm fib}(R/y)=(2R'F_x-RF_x')\omega_f/F_x$。分别取 $R=-c(x^2+2L/3)$ 和 $R=cLx/3+cM$，正好得到 $D\omega_f-c\eta$、$D\eta-cL\omega_f/3$ 两差的有理恰当微分。因为 (7) 在整个仿射部判别式单位，这给整 Gauss–Manin 联络的同一矩阵
$$
 \nabla_D\omega_f=c\eta,\qquad \nabla_D\eta=cL\omega_f/3,\qquad
 \nabla_D^2\omega_f=-U\omega_f/4 .
 \tag{10}
$$
最后一步用 $c^2\ell_0/3=-1/4$。在 $Q_E$ 的特征零形式水平平凡化中，两标量解取 $f_0(Q_E)=1,\ Df_0(Q_E)=0$ 和 $g_1(Q_E)=0,\ Dg_1(Q_E)=1/\kappa$。唯一性把纤维微分的完整水平读数定为
$$
 [\omega_f]= f_0[\omega_{f,Q_E}]-\tfrac12 g_1[\eta_{Q_E}].
 \tag{11}
$$
$D^2+U/4$ 与初值均是 R1275.2–3 的原 good 方程。在原允许的短 $p$ 进约化范围内，R1275.4 的 $f_1$ 给 $g_1$ 的相应 jet；(11) 没有把整个特征零形式解等同于有界的特征 $p$ 多项式。

在特征 $p$ 上，R1275.5、(6) 与 $A_1=-Q_0\in\mathbf F_p$ 精确给
$$
 \mathcal C_{E_0}(\omega_0/\mathfrak h^2)=-\omega_0 .
$$
R1275 §2 的 $\tau=\Psi/\delta,\ D\tau=1$ 和 $p$ 基 $1,\ldots,\tau^{p-1}$ 给 $D^p=0,\ \mathcal C_{E_0}(h\omega_0)=(-D^{p-1}h)^{1/p}\omega_0$，故 $D^{p-1}\mathfrak h^{-2}=1$。令 $e_{\mathfrak h}=c\mathfrak h\,\eta-(D\mathfrak h)\omega_f$，则由 (10) 与同一 $\mathfrak h$ 的 Lamé 方程，$\nabla_De_{\mathfrak h}=0$ 且 $\nabla_D(\omega_f/\mathfrak h)=e_{\mathfrak h}/\mathfrak h^2$。因此真实 $p$ 曲率 $\psi_D=\nabla_D^p-\nabla_{D^p}$ 完全为
$$
 \psi_D(\omega_f)=\mathfrak h\, e_{\mathfrak h},\qquad
 \psi_D(\eta)=\frac{D\mathfrak h}{c}\, e_{\mathfrak h}.
 \tag{12}
$$
使用了 $p$ 曲率的函数线性，这里也直接由 Leibniz、$D^p=0$ 得出。第二列由 $\psi_D(e_{\mathfrak h})=0$ 得。公式在普通开集推出，右侧无分母 $\mathfrak h$，故也延到全部有限 SS 零点。各处 $\mathfrak h,D\mathfrak h$ 不同时零（R1275.4 全部零点简单），因而秩一且平方零。尤其在 SS 真实第二列为 $-(D\mathfrak h)^2\omega_f/c$。这里确定的是特殊纤维的 $p$ 曲率，尚未从两列指定跨 SS 的模 $p^2$ Frobenius 矩阵。

## 5. 原固定权的逐点尺度及端点

对 R1447 的非零 $q$ 节点 $X$，置 $B=1-X$，由 $\partial=\kappa D$ 及 $\mathfrak h=s b q(X)$，
$$
 D\mathfrak h=3X(1-X)q'(X)/\kappa,\qquad
 v_X^2=\frac1{[X(1-X)q'(X)]^2}=\frac9{\kappa^2(D\mathfrak h)^2}.
 \tag{13}
$$
故 R1478.7 的 Frobenius 固定因子确是同一物理联络的 SS 第二列的倒数乘已给节点因子；所需的两个三次幂权 $\alpha^a,(1-\alpha)^a$ 仍由原立方升点保证。在 $E_0$ 的 $Q_E,-Q_E$，$D\mathfrak h=A_1/\kappa$，分别由 $s=0,b=0$ 的直接微分得出。其余 $q$ 根每个在 $E_0$ 上都有三个零点，由 $U^3=-4v_0^2X(1-X)$ 给三个不同 $U$，其中 $X=1/2$ 也全取。R1275.7 的全部 Petri 和于是按原尺度成为
$$
 \sum_{q(X)=0} v_X^2=\frac3{\kappa^2\delta}-\frac6{A_1^2}.
 \tag{14}
$$
具体地 $\sum_{\operatorname{div}_0\mathfrak h}(D\mathfrak h)^{-2}=1/\delta$，两个端点各贡献 $\kappa^2/A_1^2$。这个总和确定同一权及其原几何来源；带 $V^p$ 或 $M$ 的指定求积仍须保留全部节点和 R1478 的无穷标记。原 $e,K_4$ 非同时零与 O4 的饱和末项仍未证明。

来源为 R1229.2–3、R1275.1–7、R1447、R1475 §3、R1478.1–8、R1483 的椭圆平方源。全部为纸面推导。
