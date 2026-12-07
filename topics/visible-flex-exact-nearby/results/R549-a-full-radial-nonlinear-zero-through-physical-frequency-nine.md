# A zero of the full radial nonlinear system through physical frequency nine

Here $z$ denotes displacement from the negative-quintic comparison field; the external auxiliary column is frozen at the historical positive-quintic input. The correction gives both coordinate radii and verifies the unchanged shooting and rotation estimates. [Source sign and corrected shooting coordinates](../notes/2026-12-07-e68bc6c3-R549-physical-quintic-sign-and-shooting-coordinates.md)

There is a real solution of the augmented nonlinear annular equations, with the complete normalized meridional interval between the original material cuts and angular test space
$$E_3=\operatorname{span}\{1,\cos(3\theta),\cos(6\theta),\cos(9\theta)\}.$$
The two boundary equations are the projections onto this space of the two actual slope primitives of the genuine R484 nonlinear caps. The new scalar satisfies the original physical center and material angular-amplitude constraints. Using the $m=3$ comparison field $v_0=v_b-q_3+\Gamma a_3$, write the solution as $(v_0+z,\eta_0+\delta\eta,\delta\kappa)$, retaining its two chosen moderate shell coefficients in the physical metric. The auxiliary profile is frozen at the historical positive-quintic smooth input. Then
$$
 \|(z,16\delta\eta,\delta\kappa)\|_{H^1(d\tau\,d\theta/(2\pi))\oplus\mathbb R^2}
 <3.005667\,10^{-9}.
$$
All three scalar frame-Hessian increments, in the starting metric, are $<1.448\,10^{-5}$ on the entire annulus. In particular the solution has a genuine complete Dirichlet fill on both caps. The four projected primitive matches leave the outgoing higher angular harmonics untested. The original positive-quintic reference has the R540 values of the rotation and subprincipal phase. Both moderate controls stay fixed in this argument; the two phase equations at the new solution, vanishing of the auxiliary variable, and the equations in the remaining angles are open. The zero is unique inside the tube described below; the uniform derivative estimate and its control graph are proved in the supplement.

[Starting point and two physical controls](../notes/2026-12-07-e68bc6c3-R540-first-order-physical-foot.md) · [Full raw slope primitive](../notes/2026-12-07-e68bc6c3-R539-primitive-node-jacobian.md) · [Complete cap chart](R484-a-full-scalar-dirichlet-chart-on-both-threefold-positive-polar-caps.md)

## A finite shooting degree on the full meridian

Let $\mathcal N$ consist of the weak physical density $w^2 F/W^{3/2}$ with the frozen external auxiliary column, the two R539 exterior primitives and the two material gauges. All field variations and tests have values in $E_3$. Let $L=D\mathcal N(X_0)$ at the smooth R540 input, $r=\mathcal N(X_0)$, and $h=(z,\delta\eta,\delta\kappa)$. Use the continuous homotopy
$$
 (1-s)Lh+s[\mathcal N(X_0+h)-\mathcal N(X_0)]=-r,\qquad 0\le s\le1.                 \tag{1}
$$
Its strong annular equation is an ordinary system of four second-order equations. The determinant is affine in the meridional acceleration, and $W$ has no such derivative. In a consistent overall sign its highest matrix is the orthogonal compression of multiplication by $(1-s)D_0+sD_h$, where $D=-B_{\theta\theta}W^{-3/2}$. Here and below $B=\nabla^2v-g$ has unit-frame entries $X,M,C$ and $J=W^{-3/2}$. The sign and weights are retained before angular compression. The starting closed-box lower bounds on $D$ follow from the original middle inverse and both positive collars. In the tube below the largest coefficient change in $D$ is strictly smaller than $.001$; the minimum starting $D$ exceeds $.09$ (the measured middle coefficient $1/\inf D$ and the two collar reciprocals are each $<11.11$). Thus this matrix is invertible on an open neighborhood of the closed tube. The strip of slopes between each cap and annulus also remains in $W>4.39$.

Choose the four initial material Dirichlet coefficients and four initial slopes at the southern cut, together with the two scalar parameter increments. These give ten real shooting variables. For any initial vector whose strong equation stays in the regular neighborhood, integrate to the northern cut. The remaining equations in (1) give four projected primitive rows at each end and two gauge rows, hence a map to $\mathbb R^{10}$. The physical profile and original trial are continuous in the coefficients required by the equation, with the finitely many prescribed radial joins treated on their original pieces. The right hand side after solving for the acceleration is locally Lipschitz in the low values, slopes and parameters. Consequently the IVP solution, the one-sided limiting derivatives on the pieces, and the ten rows depend continuously on $s$ and the ten initial data. The nonlinear cap outputs and both recovered means are analytic on the actual trace domain used below. At $s=0$ the shooting map is affine. Its homogeneous kernel vanishes by the full R539 inverse, and its ten by ten linear part is invertible. Its single zero is the actual signed Newton correction of norm $<2.259053\,10^{-9}$.

Take the open tube consisting of energy $<R=3.63\,10^{-9}$ and strict bounds on the six scalar jets (value, two first derivatives and three Hessian entries) on every original closed box of the two positive collars and the middle interval. Each bound is twice the corresponding [proved directional Newton upper bound](../notes/2026-12-07-e68bc6c3-R539-middle-radial-strong-recovery.md). Also impose twice each of the four cut prices for the normalized meridional slope, angular slope, second angular derivative and mixed derivative in $L^2_\theta$. The original Newton correction satisfies all these strict tube inequalities. The tube in the ten variables is allowed to depend on $s$ through the integrated trajectory. It is open relative to $[0,1]\times\mathbb R^{10}$. Its closure has bounded initial values, slopes and parameters. On such trajectories the coefficient lower bounds, the finite jet bounds, the cut chart and the continuation theorem for the IVP extend every limit trajectory to the whole interval. In detail the bounded first jets give equicontinuity of the field and bounded second jets give equicontinuity of the first jets. A convergent subsequence of initial data and parameters then yields the same unique IVP trajectory on every piece, including its endpoint evaluations. Its second derivatives converge by its continuous acceleration formula there. The closure stays strictly inside the regular shooting domain. Hence the zero set in the closed tube is compact.

We show below that any zero in its closure has energy at most $.828008R$, middle and collar jet ratios at most $.803435$, and south and north cut ratios at most $.695865$ and $.662332$. Thus no homotopy zero is on the tube boundary. Ordinary finite-dimensional Brouwer degree on this open tube is constant from $s=0$ to $s=1$. Equivalently, near the compact zero set at each fixed $s$ one may choose a bounded open neighborhood whose closure stays inside the tube and use excision and local homotopy invariance; a finite cover of the parameter interval gives the assertion. At $s=0$ the degree is $+1$ or $-1$ by the affine isomorphism. Its nonzero endpoint degree furnishes the claimed solution.

## Directed bounds on the boundary of the tube

Put $Q(h)=\mathcal N(X_0+h)-\mathcal N(X_0)-Lh$. The [full directional Taylor calculation](../notes/2026-12-07-e68bc6c3-R539-true-newton-remainder.md) uses upper bounds on the input only. Apply it with the above doubled jet and cut enclosures and $E=R$. All angular outputs of both actual caps are included, using a holomorphic disk of radius $1000$ along the specific candidate direction. On this larger real tube the maximum relative $W$ variation is $<7.952\,10^{-7}$, and the complex R484 angular trace norm is below $.001697$ on both disks. The weak remainder satisfies
$$
 \|Q(h)\|_*<8.83285\,10^{-14}.
$$
Equation (1) thus gives $\|h\|\le \|L^{-1}r\|+\|L^{-1}\|\,\|Q(h)\|_*<3.005667\,10^{-9}$ using $\|L^{-1}\|<8452.69$. This is an estimate on the solution of (1) anywhere in the tube, at the original operator.

For the pointwise strong price write $\gamma=g\delta\eta$, $u_1=u+\gamma'$, $w_1=w e^\gamma$, $K_1=e^{-2\gamma}(K-\gamma''/w^2)$. If $H$ is the Hessian of $z$ in the initial metric and $p=v_\tau,\ a=v_\theta$, the exact final matrix is
$$
 B_1=e^{-2\gamma}\left[B+I+H+
 \frac{\gamma'}{w^2}\begin{pmatrix}-(p+z_\tau)&-(a+z_\theta)\\-(a+z_\theta)&p+z_\tau\end{pmatrix}\right]-I.
$$
Similarly $W_1=2(v+z)-e^{-2\gamma}[(p+z_\tau)^2+(a+z_\theta)^2]/w^2$. For any such quantity let $d$ denote its total change upper bound and $e$ its Taylor remainder after subtracting the first derivative, both in absolute value. Thus $e_W$ is bounded by $1.0001(H_s^2+H_a^2)+4.0001|\gamma|(1.514H_s+.514H_a)+2.0001\gamma^2(2.56)$ and $e_K$ by $2.0001|\gamma|(|K\gamma|+|\gamma''|/w^2)$. The displayed matrix gives each $d_X,d_M,d_C$ and $e_X,e_M,e_C$ directly. With $F=\det B-KW$, the directed unnormalized second-order price obeys
$$
 J e_F\le |XJ| e_C+|CJ|e_X+2|MJ|e_M+
 J[d_Xd_C+d_M^2+|K|e_W+W e_K+d_Kd_W].
$$
The analogous total-increment price $Jd_F$ replaces each $e$ in the nonquadratic terms by $d$. The scalar density weight is $A=e^{2\gamma}(W_1/W)^{-3/2}$. Writing $e=d_W/W$ gives
$$
 d_A\le 2.0001|\gamma|+1.5003e,\qquad
 e_A\le2.0001\gamma^2+1.5003e_W/W+1.877e^2+3.001|\gamma|e .
$$
It follows that the strong value of the raw remainder divided by the **initial** $w^2$ is bounded by $Je_F+d_A Jd_F+|JF|e_A$. This estimate is unprojected in physical angle. The 96 middle upper prices have maximum $6.451\,10^{-11}$. The southern and northern outer maxima are $4.308\,10^{-11}$ and $2.971\,10^{-11}$. The code retains the individual prices in each row of the positive Green kernels.

For the strong boundary load use the differentiated slope primitive before integration by parts. Its separate upper, divided by the initial $w_c^2$, uses the same holomorphic price on $D(P)P'$ and the same fixed-slope integral price. Add $|\Delta D(p_a)|\,|z_\tau|$ to cover the annular endpoint. At either cut the absolute change of $D(p_a)$ is bounded by
$$
 .60|z|+.002 |z_\theta|/w_c^2+.121 |z_{\theta\theta}|/w_c^2+
 .121|z_\tau|/w_c^2+51|\gamma|.
$$
The intervals for $w_c$ in R484 make the extra factor $1.0003$ sufficient when normalizing by the lower cut radius. The normalized south and north boundary prices are $3.001\,10^{-11}$ and $2.425\,10^{-11}$ respectively. Once projected, the differentiated angular loads cost at most $9$ times the corresponding price.

Any zero of (1) now solves the **original linear** strong system with prescribed load $-r-sQ(h)$. Feed the just-proved middle, two polar and two boundary prices (with $s\le1$) into the original triangular meridional slope and polar Green inequalities, using the a priori energy $R$. This supplies the strict interior jet and cut ratios stated above. The interpolation and projected radial coefficient are exactly the original ones. The maximum frame-Hessian bound for the new solution follows from $.803435\cdot 2\cdot9.0080\,10^{-6}<1.448\,10^{-5}$.

[Directed endpoint and whole-interval evaluator](../notes/2026-12-07-e68bc6c3-R539-nonlinear-radial-degree.mjs) · [Short m3 receipt](../notes/2026-12-07-e68bc6c3-R539-nonlinear-radial-degree-receipt.json)

## The exact local control graph

At the true zero the full material inverse costs less than $28621$. The proof holds uniformly on the entire shooting tube and proves uniqueness there. Both moderate shell parameters may therefore vary locally with the actual augmented radial equations still solved. [Complete derivative and both genuine cap differences](../notes/2026-12-07-e68bc6c3-R549-regular-shooting-graph.md)

## A common rectangular domain for the solved radial equations

The same solution graph and prices hold on the entire closed rectangle
$$ |x|\le6.317\,10^{-8},\qquad |y|\le4.803\,10^{-7}. $$
Indeed its sum of absolute coordinates is at most $5.4347\,10^{-7}<5.435\,10^{-7}$. The [actual compact-load model](../notes/2026-12-07-e68bc6c3-R540-four-certified-material-responses.md) bounds each averaged column over the larger moderate rectangle and adds $|x|$ and $|y|$ times the directed residuals of the corresponding selected trial; the shell-free piece and both cap traces are independent of the two controls. The [particular strong source](../notes/2026-12-07-e68bc6c3-R540-first-order-physical-foot.md) uses the same sum in its displayed unconditioned estimates. Only the argument selecting the tighter bounds on the two coordinates used the phase conditions. The coefficient cover underlying R549 takes the whole sign-symmetric sum of $5.435\,10^{-7}$ in all 12345 middle leaves, with both polar collars unchanged. Thus the proof and its strict margins apply on every fiber in the rectangle. The unique local solutions from the ordinary shooting implicit function theorem agree on overlapping neighborhoods by tube uniqueness. This establishes a single continuously differentiable graph of genuine augmented radial solutions on a neighborhood of this rectangle. It does not give the two required phase values on that solved graph.

At the actual $m=3$ moderate-lock parameters, the rotation displacement of the nonlinear projected solution is within $2.9259\,10^{-8}$ cycles of $\alpha_{1693}$. The two moving turns and the true meridional increment are included. [Signed physical-band calculation and odd endpoint charts](../notes/2026-12-07-e68bc6c3-R549-projected-rotation-drift.md)
