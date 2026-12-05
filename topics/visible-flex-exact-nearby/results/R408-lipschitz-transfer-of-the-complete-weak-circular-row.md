# R408. A Lipschitz estimate for the entire weak circular row of the R395 positive caps

Let $C[Q]$ denote the single-valued circular row of [R399](R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md). On the fixed R395 metric, take any two primitives admitted by its boxes. Put $g=C[Q_1]-C[Q_2]$, $\Delta=\operatorname{osc}(Q_1-Q_2)$, $\mathcal P h=h-\langle h\rangle$, and $J=(-\partial_\theta^2)^{-1}\mathcal P$ with zero mean. Then
$$
 |\langle g\rangle|\le 3216\,\Delta,\qquad
 \|Jg\|_\infty\le6379\,\Delta.                                  \tag{1}
$$
These inequalities hold both for two smooth inputs on the same sufficiently small strict cut and for their complete weak-* root responses, including admissible $C^{1,1}$ inputs. In particular, if $Q_N$ approximates the full true primitive with oscillation error $10^{-8}$, its transfer costs in these two quantities are at most $.00003216$ and $.00006379$. The normalized second trigonometric moment also satisfies $|\langle g\cos2\theta\rangle|\le6097\Delta$. The estimate controls a twice-integrated circular row. A pointwise circular-curvature error or equality of an actual seam requires additional information.

## The spherical Codazzi representation

Normalize each physical primitive to zero at the common pole. R399's maximum principle gives $\operatorname{osc}_{\rm disk}w\le\Delta$ and hence $|w|\le\Delta$ on the entire disk, where $w=q_1-q_2$. On the spherical tail set $K_0=1/40$, $R=\sqrt{40}$, let $r=L-y$ be distance from the pole, and put
$$
 x=R\tan(r/R),\quad c=\cos(r/R),\quad a=R\sin(r/R)=xc .
$$
Use the Euclidean gnomonic coordinate $z=xe_\theta$ in the plane, with $e_\theta=(\cos\theta,\sin\theta)$. The cap contains the full disk $x\le X=.6$, as verified below.

A smooth symmetric Codazzi tensor $S$ on this simply connected spherical disk can be written $S=\nabla^2 h+K_0h\,I$. Here is a direct construction. In the standard round sphere's Euclidean realization integrate the vector-valued one-form sending a tangent vector $Y$ to $SY$ in the ambient tangent plane. Its exterior derivative has zero tangential component by Codazzi and zero normal component by symmetry of $S$. If $V$ is its primitive and $N$ the unit spherical normal, put $h=R\langle V,N\rangle$. Then $V=\nabla h+(h/R)N$, and differentiating gives the asserted formula. Choose the integration constant so $h=0$ and $\nabla h=0$ at the pole. This choice also gives the tensor's half-turn symmetry to $h$.

Set $G(z)=h(r,\theta)/c$. In the radial and unit angular bases, if $A,B,C$ are the corresponding entries of $S$ with **outward** increasing $r$ in this formula, then
$$
 D^2G=
 \begin{pmatrix}c^3 A&c^2 B\\ c^2B&c C\end{pmatrix}
 =c\,\operatorname{diag}(c,1)S\operatorname{diag}(c,1).           \tag{2}
$$
For example $(h/c)_{xx}=c^3(h_{rr}+K_0h)$, and the angular Hessian component is $(h/c)_x/x+(h/c)_{\theta\theta}/x^2=cC$. The mixed component follows by differentiating $(h/c)_x$ in $\theta$ and subtracting $(h/c)_\theta/x^2$ after the angular normalization. The physical primitive in the inward convention of R399 satisfies
$$
 q=G-z\cdot DG=-a h_r+c h .                                     \tag{3}
$$
Indeed the radial derivative of the last expression is $-aA$, and its angular derivative is $-a^2 B$ for the outward mixed component. Both sides vanish at the pole.

Write $u=G_1-G_2$. The determinants in (2) agree identically, equal to $c^4K_0$. The exact two-dimensional determinant difference therefore gives
$$
 E:D^2u=0,\qquad E=\operatorname{cof}\big((D^2G_1+D^2G_2)/2\big).
$$
This matrix is positive. In its radial and angular components,
$$
 \frac{E_{rr}}{E_{\theta\theta}}
 \le\kappa=\frac{7.33^2}{K_0}(1+K_0 X^2)=2168.498404 .
$$
In fact each individual $S$ has eigenvalues in $[K_0/7.33,7.33]$ by R399. Formula (2) applies before taking the average and the cofactor. Thus this is a bound on the two actual caps. Also $u(0)=0$, $Du(0)=0$ and $u(\theta+\pi)=u(\theta)$ on every circle.

## An explicit estimate for the scaling derivative

For every $0<x_0\le X$ we claim $\|u(x_0,\cdot)\|_\infty\le\beta\Delta$, with
$$
 T=2048,\quad \nu=1+1/T,\quad d=2\nu/(1-1/T),\quad
 \beta=\nu+d(\kappa+7.7)<4358.                                  \tag{4}
$$
Rescale the Euclidean disk of radius $x_0$ to unit radius and denote the rescaled function by $U$. It still satisfies an equation with positive coefficient matrix obeying the same radial ratio. By (3), $|U-sU_s|\le\Delta$ at normalized radius $s$. For $t=1/s\in[1,T]$ put $v(t,\theta)=U(s,\theta)/s$. Then $v_t=U-sU_s$ and $|v_t|\le\Delta$. Define
$$
 p(t)=(d-\nu)(t-1)-d\log t,\qquad
 h^+(\theta)=\max_{1\le t\le T}(v-\Delta p),\quad
 h^-(\theta)=\min_{1\le t\le T}(v+\Delta p).
$$
If $\Delta>0$, $p'(1)=-\nu$ and $p'(T)=\nu$ put both extrema at interior $t$. For $\Delta=0$ one can use any positive upper bound for $|w|$ and then take it to zero.

If a smooth $\phi$ touches $h^+$ from above, at a maximizing $t$ the planar function $s[\phi(\theta)+\Delta p(1/s)]$ touches $U$ from above. The Hessian of $s\phi$ has only the angular entry $(\phi+\phi'')/s$. The radial correction has no mixed entry; its radial and angular entries multiplied by $s$ are $t^2p''=d$ and $p-tp'=\nu-d\log t$. The elliptic equation at contact consequently implies $\phi+\phi''\ge-(\nu+d\kappa)\Delta$. Tests touching $h^-$ from below give the reversed upper bound. These inequalities also hold in distributions: subtract a twice-antiderivative of the continuous right side in the corresponding inequality for the second derivative. The resulting upper-test condition is the elementary one-dimensional characterization of a convex function; the lower-test version gives a concave function.

On the circle of length $\pi$, the inverse of $1+\partial_\theta^2$ for ordinary angular integration has the nonnegative kernel $\tfrac12|\sin\theta|$ of mass one. Its derivative jump at zero is one and the periodic operator has no kernel. Hence $h^+\ge-(\nu+d\kappa)\Delta$ and $h^-\le(\nu+d\kappa)\Delta$. Finally $v(t)-v(1)$ has absolute value at most $(t-1)\Delta$, and
$$
 (t-1)-p(t)=(1+\nu-d)(t-1)+d\log t\le d\log T .
$$
It follows that $h^+\le U(1,\cdot)+d\log T\,\Delta$ and $h^-\ge U(1,\cdot)-d\log T\,\Delta$. Together these are the two required bounds for $U(1,\cdot)$, proving (4) since $\log T=11\log2<7.7$.

Take $m=(\max w+\min w)/2$ over the full disk. Then $|m|\le\Delta/2$. The function $u-m$ still satisfies the same elliptic equation and has scaling derivative $w-m$ bounded by $\Delta/2$. The proof of (4) uses only this bound and the half-turn symmetry. Applying it with $\Delta/2$ gives
$$
 |\langle u(X)\rangle|\le(\beta+1)\Delta/2,\qquad
 \operatorname{osc}_\theta u(X)\le\beta\Delta .                    \tag{5}
$$
The original $u$ still has its zero pole jet and will be used for integration.

## Exact removal of the polar integral

Throughout the constant-curvature portion $W=a_y^2+a^2K=1$, and $dr/a^2=dx/x^2$ exactly. Since $u(0)=Du(0)=0$, (3) gives the entire angular identity
$$
 \int_0^{r(X)}w\,dr/a^2
 =\int_0^X (u-xu_x)\,dx/x^2=-u(X,\cdot)/X .                    \tag{6}
$$
Thus the singular part of each identity in R399 (12) is controlled linearly in $\Delta$. On the remaining annulus one has $a\ge a_{\min}=X/\sqrt{1+K_0X^2}$ by concavity in $r$, its value at $x=X$, and the strict rim's radius $>1.14$. Since $r(X)\ge X/(1+K_0X^2)$ by integrating the derivative of arctangent, set
$$
 I=\frac{1.686-X/(1+K_0X^2)}{a_{\min}^2}<3.06 .
$$
The integral of $dy/a^2$ on this regular annulus is at most $I$. Use $W\le10.665$, $|b_\epsilon|\le1/1.14$, $\|J\|_{\infty\to\infty}<.317$ from R399. Since oscillation is at most $\Delta$, $\|\mathcal Pw\|_\infty\le\Delta$ and $\|Jw\|_\infty\le.1585\Delta$ by centering. The explicit normalized convolution kernel of $J$ is $G(t)=\tfrac12(t-\pi/2)^2-\pi^2/24$ on $[0,\pi]$. Thus $\mathcal P-J=I-(1+G)*$ is the identity minus averaging against a nonnegative probability density. In particular $\|(\mathcal P-J)u(X)\|_\infty\le\operatorname{osc}_\theta u(X)$. R399 (12), (5) and (6) give
$$
 \begin{aligned}
 |\langle g\rangle|&\le \frac{\Delta}{1.14}
  \left[\frac1{1.14}+10.665 I+\frac{\beta+1}{2X}\right],\\
 \|Jg\|_\infty&\le \frac{\Delta}{1.14}
  \left[\frac{.1585}{1.14}+(1+.1585\cdot10.665)I+\frac{\beta}{X}\right].
 \end{aligned}
$$
The bracketed expressions after division by $1.14$ are below $3216$ and $6379$, respectively. For even $n\ge2$, center each angular function at the middle of its range. Since $\langle|\cos n\theta|\rangle=2/\pi$, formula (12) tested on this mode gives
$$
 |\langle g\cos n\theta\rangle|
 \le \frac{\Delta}{1.14\pi}
 \left[\frac1{1.14}+(n^2+10.665)I+(n^2-1)\frac{\beta}{X}\right].
$$
Here the polar multiplier is exactly $n^2-1$. At $n=2$ the coefficient is below $6097$, as claimed. The strict-cut bounds pass to the limiting disk by R399's weak-* uniqueness, or by (6) on the common polar region and bounded integration on the regular annulus. Symmetric convolution as in R399 includes its $C^{1,1}$ primitive boxes.

The [fixed-point scalar check](R408-weak-map-gnomonic-scalars.mjs) takes 640 equal steps to $y=1.05930$ for the R395 equation $a''=-Ka$ on R403's certified amplitude interval. On each step of width $h$ the trial cell intervals $a\pm2h,v\pm8h$ enclose the actual state by the tested first-exit inequalities $|v|<2,|Ka|<8$. The second-order enclosures are $a_{\rm next}=a+hv-(h^2/2)(Ka)_{\rm cell}$ and $v_{\rm next}=v-h(Ka)_{\rm left}-(h^2/2)(K'a+Kv)_{\rm cell}$. They give $.6247577<a(1.05930)<.6253013$ with outward rounding. Since the spherical meridian starts on the near-pole side of its hemisphere, its gnomonic radius there exceeds its intrinsic circle radius and in particular exceeds $.6$. The same scalar check gives $\beta<4357.65$, $I<3.05882$, and bounds $3215.533,6378.174,6096.648$ before the rounding in (1).

The 640-step fixed-point calculation produced stdout SHA256 `01943ccc88b25607d604dbbed3cf9f61f1def9df37fcfb4b95923053eda71bb1` in V8. The standalone checker SHA256 is `a92579b04fa648f7bb753e5efebcbaf14a2b4a740d929d7d082cff10aadbc176`.
