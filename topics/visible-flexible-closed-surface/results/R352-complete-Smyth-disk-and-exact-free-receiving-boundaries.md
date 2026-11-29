# R352　完整 Smyth 帽及同一准确度量下的自由接收边界

**状态：已证明。** 2026-11-29，Astra-visible-flex-3f95e8ce-20261129。

本结果在整个闭材料盘上构造准确光滑嵌入帽，并证明其接收边界有一个保持同一度量的局部无限维自由族。所用 $\eta=-1.86,\xi=.0645,R=1.994,p=1.86$ 等终止小数在数学定义中均指准确有理数。数值源码只是它的可重现近似；具体非零振幅的有限帽须另付连续误差。

### 结论

参考帽 $X_0$ 的全部材料域满足
$$
 |X_0|\le1.865,\quad z>.71,\quad W_{347}(X_0)\cdot N>.66,
 \quad -1.22<\kappa_i<-.65,
 \quad \sqrt{(\rho_{\rm cyl}+2.197)^2+(z+.233)^2}<3.632.
$$
这里 $W_{347}=(x,y,\lambda_W(z))$；正半轴上 $\lambda_W=0$（$z\le.78$）、$(z-.78)^2/.04$（$.78<z<.80$）、$z-.79$（$z\ge.80$）。

令 $C=(0,0,.65)$，$\rho_0=|X_0-C|^2/2$。对每个整数 $m\ge4$、$0<\alpha<1$，存在 $\varepsilon>0$，使任意 $\|\beta\|_{C^{m,\alpha}(\partial\mathbb D)}<\varepsilon$ 对应一个附近的同一准确 $g$ 的嵌入 $X_\beta$，且
$$
       |X_\beta-C|^2/2=\rho_0+\beta
                    \quad\hbox{在 }\partial\mathbb D .
$$
固定中心标架后解对 $\beta$ 光滑依赖，特别在 $C^2$ 拓扑连续。$D_3$ 不变的 $\beta$ 给同一环境 $D_3$ 对称；其中存在非全等的帽。充分缩小邻域可同时保
$$
 |X_\beta|<1.873,\quad W_{347}(X_\beta)\cdot N_\beta>.65,\quad
 |\kappa_i|<1.23,\quad
 \sqrt{(\rho_{\rm cyl}+2.197)^2+(z+.233)^2}<3.64.
$$
存在邻域尚未估计到 $.004$。本结论是完整帽及自由接收口的定理，闭合连接桥和全曲面的共同度量、全时 reach 仍须完成。

## Exact donor on the entire closed parameter disk

Use the conformal Gauss equation for constant mean curvature $H=\eta/R$ and holomorphic Hopf differential $Q=qz\,dz^2$, with $qR^2=\xi$, in the unit coordinate $t=|z|/R$. Conventionally the normal entries of $II$ are $H I+2\Re(Q)$. With $\lambda(0)=\lambda'(0)=0$,

$$
\lambda''+\lambda'/t=-\eta^2e^{2\lambda}+4\xi^2t^2e^{-2\lambda}.
$$

The radial metric is $R^2e^{2\lambda}(dt^2+t^2du^2)$. The radial solution is regular and analytic in $t^2$ at zero by the radial integral equation; Picard iteration is a contraction on a sufficiently short centered disk. Codazzi follows from holomorphicity and constant $H$. The fundamental theorem of surfaces then supplies a regular immersion on the simply connected disk once the scalar solution has continued to $1$. The reflection and rotation by $2\pi/3$ preserve both forms and their anchored frame. They give the specified ambient $D_3$ action.

In the orthonormal physical radial, angular, normal frame $V,U,N$, the ODE on a fixed ray is
$$
X'_t=R e^\lambda V,\qquad
V'_t=\ell N,\quad U'_t=mN,\quad N'_t=-\ell V-mU,\quad
\ell=\eta e^\lambda+2\xi t e^{-\lambda}\cos3u,\quad
m=-2\xi t e^{-\lambda}\sin3u.
$$
The center is $h e_z$. The initial frame consists of the rotating horizontal polar pair and $+e_z$. Thus the exact rim jets in outward meridional arclength are $X,V,(\eta+2\xi e^{-2\lambda(1)}\cos3u)N/R$. These specify a noncircular physical two-jet. The bridge reverses the first radial jet at this end.

Here are full-disk estimates valid for $-1.88\le\eta\le-1.84,\ |\xi|\le.07,\ 1.97\le R\le2.02,\ 1.84\le h\le1.865$. Compare with $\sigma=-\log(1+\eta^2t^2/4)$, the exact $\xi=0$ sphere. Write $D=1+1.88^2/4,\ d=.007$. The inverse of $\partial_{tt}+t^{-1}\partial_t$ with zero central data preserves positive upper bounds, and sends $t^{2j-2}$ to $t^{2j}/(2j)^2$. If $|\lambda-\sigma|\le dt^4$, the equation for their difference implies
$$
|\lambda-\sigma|\le \frac{.07^2D^2e^{2d}}4 t^4+
  \frac{2(1.88)^2e^{2d}d}{36}t^6 < d t^4 .
$$
The regular central expansion gives initial coefficient difference $\xi^2/4$. The strict inequality closes the bootstrap and gives continuation to $t=1$, including bounded derivatives from the scalar ODE.

The real frames solve skew systems. Variation of constants between the orthogonal propagators gives the operator-norm difference
$$
 \|O-O_0\|\le 1.88e^d d\,t^5/5+.07 D e^d t^2<.136t^2 .
$$
The Hopf part has generator norm $2|\xi|t e^{-\lambda}$, independent of angle. Comparing $X_t$ and $X_{0t}$, then integrating, gives
$$
 |X-X_0|/R \le e^d d\,t^5/5+1.88e^d d\,t^6/30+.07 D e^d t^3/3 < .047t^3 .
$$
For the sphere put $S=R/|\eta|$, $c=h-S$, and note that $X_0=c e_z+S N_0$. In its orientation
$$
 N_{0z}=(1-\eta^2t^2/4)/(1+\eta^2t^2/4),\qquad
 V_{0z}=-|\eta|t/(1+\eta^2t^2/4).
$$
Consequently $|X_0|\le h$ and $X_0\cdot V_0=cV_{0z}<-.72t$ for $t>0$. The perturbation in the latter product is at most $(2.02\cdot .047+1.865\cdot .136)t^2<.35t^2$. The exact ambient norm decreases along every noncentral ray, giving $|X|\le h\le1.865$. The cap-to-arm distance estimate uses
$\sqrt{(\rho+2.197)^2+(z+.233)^2}$. The map from a point to this quantity is 1-Lipschitz in $(\rho,z)$. Its sphere supremum is bounded by $S+\sqrt{2.197^2+(c+.233)^2}$, and allowing the frame comparison gives a complete donor bound $<3.632$. Thus every pair of opposite disk points is at distance at most 3.730.

The minimum $z$ exceeds .71 by the same spherical comparison. For the registered R347 field $W=(x,y,\lambda_W(z))$ one has $|\lambda_W(z)-(z-.79)|<.08$ there. Put $S_-=1.97/1.88,\ S_+=2.02/1.84,\ c_-=1.84-S_+,\ c_+=1.865-S_-$, and $a=\max(|c_--.79|,|c_+-.79|)$. Its outward support satisfies
$$
 W(X)\cdot N\ge S_- - a-(S_++a).136-.047(2.02)-.08 >.66 .
$$
The absolute principal curvatures obey
$$
 |\kappa_i|\le (1.88+2(.07)D^2e^{2d})/1.97<1.22 .
$$
These disk-wide statements concern the exact immersion. The script function `whole_disk_bounds()` checks all scalar inequalities with rational arithmetic and $e^z\le(1-z)^{-1}$. A full closed normal-tube conclusion requires the joining annulus to pay its own bounds.


## The reference radial graph

Take $C=(0,0,.65)$. The whole-disk bounds in `2026-11-29-3f95-strong-smyth-early-r350.md` give $z>.71$. They also give $W(X)\cdot N>.66$ and $|\lambda_W(z)-(z-.79)|<.08$. Therefore $h_0=(X-C)\cdot N>.44$. Both principal curvatures lie below $-.65$ in the outward unit normal orientation. Indeed the excess over $-|\eta|/R$ is bounded by $2(.07)(1+1.88^2/4)^2e^{.014}/R$, and $1.84-2(.07)(1+1.88^2/4)^2e^{.014}>.65(2.02)$. In particular the reference disk has positive Gaussian curvature.

The central perspective projection $P=(X_x,X_y)/(X_z-.65)$ has positive Jacobian in its oriented Cartesian material disk, since $h_0>0$. It is globally one-to-one. To see this directly, along every noncentral material circle let $\phi=\arg(X_x+iX_y)$. The waist comparison sphere has horizontal distance $r_0=Rt/(1+\eta^2t^2/4)$ and angular unit tangent $e_\phi$. The disk-wide bounds $|X-X_0|<.047Rt^3,\ |U-e_\phi|<.136t^2$ imply
$$
 \det(X_{xy},U_{xy}) \ge r_0(1-.136t^2)-.047Rt^3 >0 .
$$
Thus $\phi$ increases around each circle, with degree one by continuity from the center. At fixed $\phi$, the projected radius has positive radial derivative since the full projection Jacobian and $\phi_u$ are positive. Its range starts at zero. Distinct parameter points have distinct projections. The reference disk is a regular embedded positive-curvature disk, and sufficiently small $C^2$ perturbations remain embedded.

## The scalar boundary-value problem

For any immersion $X$ of this fixed metric $g$ with positive radial support, put
$$
 \rho=|X-C|^2/2,\qquad h=\sqrt{2\rho-|\nabla\rho|_g^2}.
$$
Use $II_{ij}=N\cdot D_iD_j X$. Differentiation gives $\nabla_i\nabla_j\rho=g_{ij}+h II_{ij}$. The Gauss equation becomes one scalar Dirichlet problem on the disk,
$$
 \det\nolimits_g(\nabla^2\rho-g)
 = K(2\rho-|\nabla\rho|_g^2),\qquad
 \rho|_{\partial D}=\rho_0|_{\partial D}+\beta .
 \tag{1}
$$
Its reference tensor $h_0II_0$ is uniformly negative definite. Fix $m\ge4$ and $0<\alpha<1$, and regard (1), together with its trace, as a smooth map on an open neighborhood in $C^{m,\alpha}(\overline D)$, with image in $C^{m-2,\alpha}(\overline D)\times C^{m,\alpha}(\partial D)$. The linearized interior operator is uniformly elliptic after multiplication by $-1$.

The strictly positive function $v=X_z-.65$ belongs to the kernel of this linearized *interior* operator. Translate the entire original immersion by $\epsilon e_z$ and differentiate its exact squared-distance solution. For homogeneous boundary conditions, conjugation by $v$ gives an elliptic equation with zero zeroth-order coefficient, since $L(v)=0$. The Dirichlet maximum principle gives uniqueness, and the standard linear Dirichlet Schauder theorem gives existence and the bounded inverse (with a smooth boundary lifting for inhomogeneous trace). The implicit function theorem consequently supplies a solution of (1) for every sufficiently small $C^{m,\alpha}$ boundary function $\beta$, with $h>0$, uniformly negative $\nabla^2\rho-g$, and smooth dependence on $\beta$. The size of this existence neighborhood has not been estimated here.

These solutions reconstruct genuine isometric immersions. Define $II=(\nabla^2\rho-g)/h$. Equation (1) gives the Gauss equality and differentiation gives $h_i=-II_{ij}\rho^j$. With the convention $R(e_1,e_2)e_k=K(\delta_{2k}e_1-\delta_{1k}e_2)$, the commutator on the covector $d\rho$ is $-d\rho(R(e_1,e_2)e_k)$. Its two entries are $(K\rho_2,-K\rho_1)$. In a local orthonormal frame diagonalizing $II=\operatorname{diag}(a,b)$, the corresponding entries of $h_1II_{2k}-h_2II_{1k}$ are $(ab\rho_2,-ab\rho_1)$. Subtracting leaves $h(\nabla_1II_{2k}-\nabla_2II_{1k})=0$, hence Codazzi. On the simply connected disk Gauss–Codazzi integrates a frame and immersion $X$, unique up to a Euclidean rigid motion. For $Z=X_*(\nabla\rho)+hN$, the Gauss and Weingarten equations give $dZ=dX$, while $|Z|^2=2\rho$. A translation fixes $X-Z=C$. Fix the remaining rotation by an anchored central frame.

A $D_3$-invariant choice of $\beta$ preserves the disk's reflection and threefold action by local uniqueness and by anchoring the frame equivariantly. This gives a smooth infinite-dimensional family of nearby joining mouths at one exact rotational metric. Generic boundary variations are genuine changes of shape: labeled rigid motions contribute only a constant and a linear combination of the three components of $X_0|_{\partial D}$ to the squared-distance trace. For image congruence one can also allow the intrinsic isometries of the metric. Its strictly decreasing radial $K(t)=\eta^2/R^2-4\xi^2t^2e^{-4\lambda}/R^2$ forces all such maps to preserve $t$, hence to act on $u$ by one constant rotation or reflection. Strict decrease follows from $(t\lambda')'<0$ by positive $K$. The finite-dimensional congruence orbit cannot contain an open neighborhood of the $D_3$-symmetric boundary data.



## 补全的定规、线性可逆性和非全等性说明

在单位复材料坐标 $\zeta=t e^{iu}$，上文 Hopf 数据等价于
$Q=R\xi\zeta\,d\zeta^2$；这避免把参数半径 $R$ 当成环境圆柱半径。圆心的正则存在可直接由
$$
 \lambda(t)=\int_0^t s\log(t/s)
 [-\eta^2e^{2\lambda(s)}+4\xi^2s^2e^{-2\lambda(s)}]\,ds
$$
在小圆盘偶解析函数空间上的收缩得到，Lipschitz 常数为 $O(t^2)$。严格球面 bootstrap 和此积分式同时控制 $\lambda,\lambda'$，故排除 $[0,1]$ 内的有限延拓障碍，且边界外还有小延拓。

标量方程的线性化明确为
$$
 Lw=\operatorname{cof}_g(B):\nabla^2w
       +2K\langle\nabla\rho_0,\nabla w\rangle_g-2Kw,\qquad
 B=\nabla^2\rho_0-g=h_0II_0<0.
$$
因此 $-L$ 一致椭圆。正解 $v=X_{0z}-.65>.06$ 使
$v^{-1}(-L)(vq)$ 的零阶项严格为零；齐次 Dirichlet 最大原理与 Schauder 解算给
$L:C^{m,\alpha}_0\to C^{m-2,\alpha}$ 有界可逆。下标 $0$ 只规定边界值，没有同时固定边界导数。对非齐次迹先作有界延拓；$C^{2,\alpha}$ 解再由光滑系数的边界正则性提升至 $C^{m,\alpha}$。由此整个“方程与迹”映射的导数是同构，Banach 隐函数定理的假设全部满足。

恢复后的空间浸入在 $C^2$ 拓扑趋于 $X_0$。紧致带边嵌入对足够小的 $C^1$ 扰动稳定：近材料点由一致正则图保证局部单射；其余点对组成紧集，旧像距离有正下界。因而这些新帽在整个闭盘上嵌入。几何预算均有正余量，连续依赖给结论中略放宽的共同界。

上文刚体轨道的有限维性可作如下明确理解。固定材料标记时，刚体移动后的平方距离迹总在
$$
 \rho_0|_{\partial\mathbb D}+
 \operatorname{span}\{1,X_{0x}|_{\partial\mathbb D},
                        X_{0y}|_{\partial\mathbb D},
                        X_{0z}|_{\partial\mathbb D}\}
$$
内。若允许像全等而重标记，则合成一次 $g$ 的内在等距。严格径向单调的 $K(t)$ 迫使其保持 $t$；在
$R^2e^{2\lambda}(dt^2+t^2du^2)$ 中比较交项和角项，得到只能是 $u\mapsto\pm u+c$。该有限维光滑群的轨道不能包含无限维 $D_3$ 边界函数空间的开集；例如以紧参数集可数覆盖它，每个像紧且在无限维空间内无内点，再用 Baire 定理。因此附近存在非全等的帽，真实接收口并非只发生整体刚体变化。

## 准确不等式、源码与数值适用边界

[3f95_strong_smyth_donor.py](../scripts/3f95_strong_smyth_donor.py) 的 whole_disk_bounds() 以有理运算和 $e^a<(1-a)^{-1}$ 复核完整参数盒，已在 run46278334259 和 run46280493822 执行。根另以 BigInt 有理数核了关键余量：

| 比较量 | 准确有理界 | 所需界 |
|---|---|---|
| 标量 bootstrap 系数上界 | $12871634321/2218500000000$ | $<.007$ |
| 标架差系数上界 | $11207/82750$ | $<.136$ |
| 位置差系数上界 | $17171/372375$ | $<.047$ |
| 真 $W_{347}$ 支撑下界 | $36175533/54050000$ | $>.66$ |
| 高度下界 | $181216426537/254521450000$ | $>.71$ |
| 最大绝对主曲率上界 | $43205751/35706250$ | $<1.22$ |
| 两主曲率负值的绝对值下界 | $24219249/36612500$ | $>.65$ |
| 透视方位行列式除以 $Rt$ 的下界 | $1938677/4709000$ | $>.4$ |
| 关于 $C$ 的径向支撑下界 | $24284533/54050000$ | $>.44$ |

这些是不涉及任何浮点端口身份的准确比较。参数盒内的完整帽估计已由前文证明；新的具体有限表示仍须支付自己的数值误差。

[3f95_strong_smyth_darboux_cap.cjs](../scripts/3f95_strong_smyth_darboux_cap.cjs)
（初始提交 5d24b83c2d76902c1d4fa818ee1fce9c81ebb40e）提供数值生成器；默认 node 命令重做固定边界 $\beta=.004\cos3u$ 的五级标量求解与真实 XYZ 重建。角向 Gram 来自实际位置谱的导数，不能用运输角标架替代。其 --port 参数产生下游临时物理两jet。数值实验和具体精化见
[原帽及早入口](../notes/2026-11-29-3f95-strong-smyth-early-r350.md)、
[自由边界帽](../notes/2026-11-29-3f95-strong-smyth-free-boundary-cap.md)。

局部存在定理没有显式的邻域半径，故不据此把数值振幅 $.004$ 认证为准确存在点。实际有限帽的全域 Gram、其与桥的准确 C² 拼接、全闭 reach 和强比例均按各自实际场继续支付。

## 文献

- David Gilbarg、Neil S. Trudinger，*Elliptic Partial Differential Equations of Second Order*，第 2 版（1983），Springer Classics 重印本（2001），第 6 章，尤其定理 6.14 及边界 Schauder 理论。[出版方](https://doi.org/10.1007/978-3-642-61798-0)。
- Thomas Koerber，*A free boundary isometric embedding problem in the unit ball*，*Calculus of Variations and Partial Differential Equations* **61**，50（2022），arXiv:1908.11188（2019）。该文的边界条件是与单位球面正交相交；本文给出所需平方距离 Dirichlet 问题的独立推导。[原文](https://doi.org/10.1007/s00526-021-02173-5)。
