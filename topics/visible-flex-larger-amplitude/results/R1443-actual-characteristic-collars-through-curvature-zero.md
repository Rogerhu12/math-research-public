# R1443 — Actual common-metric Euclidean characteristic collars through a true curvature sign change

Normalize the temporal quadratic coefficient to one and write the squared radius as \(w_t=w_0+t z+t^2/2\), where \(z=w_1-w_0-1/2\). On a strictly supercritical patch \(|dz|_g^2>1\), the chord coefficient in R1438 gives the **flat Lorentzian metric** \(h=g-dz^2\), by the graph-curvature formula. Conversely, in any simply connected flat chart \(h=dX^2-dY^2\) take \(g=h+dz^2\), positive when \(P=-1-\nabla_h z\cdot\nabla_h z>0\). The dot denotes the constant Lorentzian product. All objects below may be smooth. Local Euclidean development will only be invoked where support and squared radius are positive. The nondegenerate chart concerns \(K\ne0\).

Write \(x=(X,Y)\), \(w_t=b+(z+t)^2/2\), \(b=f+(x\cdot x)/2\), \(p=\nabla_h z,\ l=\nabla_h f,\ H=2f-2x\cdot l-l\cdot l\), \(a=(x+l)\cdot p-z\). Directly,
\[
 2w_t-|dw_t|_g^2=H-(t-a)^2/P .
\]
In particular positive support anywhere in time requires \(H>0\). Put \(\lambda=\sqrt{H/P}\), and \(S=a-\lambda P,\ T=a+\lambda P\).

To derive the two physical equations, the inverse of \(g=h+dz^2\) is the rank-one update of the inverse of \(h\), with denominator \(J=1+p\cdot p=-P\). Its connection is \(\Gamma^k_{ij}=z_{ij}p^k/J\); its curvature is \(\det_h(D^2z)/J^2\). Consequently \(g-\nabla_g^2w_t=-D^2f-(t-a)D^2z/J\). Substitute this and the displayed support into \(\det_g(g-\nabla^2_gw_t)=K(2w_t-|dw_t|_g^2)\). The quadratic term cancels identically. The affine and constant terms, with the *ordinary* two-by-two Hessians in these coordinates, are exactly
\[
 \operatorname{cof}(D^2z):D^2f=0,\qquad J\det(D^2f)=H\det(D^2z).
\]
For reference on a positive-definite flat-base chart the same derivation works with plus sign in \(h\) and \(J=1+|p|^2\); the supercritical characteristic equations below use \(J<0\). In the supercritical chart both equations together mean
\[
 \det(D^2f-\lambda D^2z)=\det(D^2f+\lambda D^2z)=0.
\]
If \(\det D^2z\ne0\), these matrices each have rank one with different null lines. Thus one may take a local characteristic net \((\xi,\eta)\), with \(l_\xi=-\lambda p_\xi,\ l_\eta=+\lambda p_\eta\). Indeed raising an index by \(h\) preserves the vanishing covector on each corresponding direction.

Differentiating \(a,H,P\) gives
\[
 d(a\pm\lambda P)=(D^2f\mp\lambda D^2z)[p\mp (x+l)/\lambda,\ \cdot\,].
\]
It follows \(T=T(\xi),S=S(\eta)\). Either function is allowed to be constant. As long as \(dp\) and \(dx\) have rank two, these statements are reversible by the following constructive equations, which contain no division by \(S'\) or \(T'\).

Specify two smooth functions \(T(\xi)>S(\eta)\), and two intersecting characteristic data curves for the vector \(p\), with a common corner. Solve
\[
 2p_{\xi\eta}+\frac{T' p_\eta-S'p_\xi}{T-S}
 +\frac{2}{P}\big[(p\cdot p_\xi)p_\eta+(p\cdot p_\eta)p_\xi\big]=0 .
\]
Set \(\lambda=(T-S)/(2P)\). This is the closure of \(dl=-\lambda p_\xi d\xi+\lambda p_\eta d\eta\), so integration determines \(l\) up to its corner value. Solve the two linear equations for a vector \(b_*=x+l\):
\[
 b_*\cdot p_\xi=T'/2+\lambda p\cdot p_\xi,\qquad
 b_*\cdot p_\eta=S'/2-\lambda p\cdot p_\eta.
\]
Set \(x=b_*-l,\ z=b_*\cdot p-(T+S)/2,\ f=(\lambda^2 P+2x\cdot l+l\cdot l)/2\). The displayed linear equations give \(dz=p\cdot dx\). To verify \(df=l\cdot dx\), use \(df-l\cdot dx=\lambda P\,d\lambda+\lambda^2dP/2+b_*\cdot dl\), \(dP=-2p\cdot dp\), and \(d(\lambda P)=(dT-dS)/2\); both coefficients vanish. If \(\det(dx)\ne0\), these are the correct gradients in the reconstructed flat chart, hence the rank-one Hessians, the static, linear and quadratic chord equations all hold. For \(S<t<T\) the support square is \((T-t)(t-S)/P>0\), so \(2w_t>0\) too. Local spherical development of \((g-d\rho_t^2)/\rho_t^2,\ \rho_t=\sqrt{2w_t}\), gives Euclidean immersions with actual radii \(\rho_t\) for the full time range. Frames can be chosen smoothly in time. A sufficiently small regular material neighborhood may be chosen embedded uniformly for a compact time interval.

There is classical local existence here directly from the written equation. Denote by \(G(\xi,\eta,p,A,B)\) the smooth right-hand side for \(p_{\xi\eta}\) wherever \(P>0,T>S\). Starting from the given boundary values, integrate \(G\) once in each direction for \(A=p_\xi,B=p_\eta\), and twice for \(p\). On a sufficiently small rectangle these three integral equations are a contraction in the uniform norm on a closed ball containing the initial data, since the Lipschitz constant of \(G\) on that ball is finite. Differentiating the integral equations recovers \(A,B\), the PDE, and the smoothness of smooth data by successive differentiated linear integral equations. Positive \(P\), the two rank conditions and strict support on a compact time interval persist by continuity; derivatives up to order two in the data are used for the rank of \(dx\).

For a rational corner example take \(T=\xi,S=\eta,\ (\xi_0,\eta_0)=(2,-1/2)\), \(p(\xi,\eta_0)=(\xi-2,3/2+(\xi-2)^2)\), \(p(\xi_0,\eta)=(0,2+\eta)\), \(l_0=0\). At the corner \(p=(0,3/2),p_\xi=(1,0),p_\eta=(0,1),p_{\xi\eta}=(7/5,-1/5),P=5/4,\lambda=1\). The reconstruction gives \(x=(1/2,-2)\), \(x_\xi=(-5,0),x_\eta=(0,11/5)\), \(z=9/4,f=5/8\), \(D^2 z=\mathrm{diag}(-1/5,-5/11),D^2f=\mathrm{diag}(1/5,-5/11)\). The actual curvature is \(-16/275\), and the support square is at least \(4/5\) for all \(0\le t\le1\). Both temporal support endpoints now vary independently on the constructed patch.

The R1440 sector is itself in this characteristic chart. With its radius parameter \(\xi=x_m\), angle \(\eta=q\), scale \(\mu\) and normalized duration \(1/\mu\), put \(r=2\mu x_m^{3/2}\). Write \(x=(r\sinh q,r\cosh q)\) and \(z=\mu(3x_m-1+t_m)-1/2\). Then \(f=3\mu^2x_m^2/2,\ p=-(\sinh q,\cosh q)/\sqrt{x_m},\ l=\mu x_m p,\ T=1/2+\mu(1-2x_m-t_m),\ S=1/2+\mu(-1-t_m)\). Both coordinate matrices \(dx,dp\) are invertible on its compact regular sector. To continue across a lateral characteristic \(q=q_0\), keep the genuine \(p(x_m,q_0)\), use the genuine \(p(x_0,q)\) on the transverse characteristic, and set \(S(q)=S_{\rm old}+\delta\,\exp[-c/(q-q_0)]\) for \(q>q_0\), equal to the original constant for \(q\le q_0\), with any fixed \(c>0,\delta\ne0\). One may instead use a smooth transition on a prescribed width, flat at its start. The Goursat theorem gives a positive collar. To cover a compact boundary arc, solve successively on finitely many rectangles in \(x_m\), transmitting the already constructed transverse data from one rectangle to the next and decreasing the new thickness if needed. On overlaps both characteristic data are those of the same preceding solution, so Goursat uniqueness applies. One does not independently impose the old transverse data on every rectangle. All jets at the old side agree by the smooth integral equations and the flat start. Overlap with a thin genuine collar determines one spherical development, with a single time-dependent rotation to reproduce the original physical coordinates. The common \(g\), original actual states and all angular jets persist up to the join, while \(S\) varies on every open interval immediately beyond it. No congruence fixing the open donor and preserving its chosen origin can identify this new temporal endpoint function with continuation of the unchanged original sector.

This is a local construction on a sector, not a periodic longitude or a closed material sphere. It does not by itself match the other donor, solve the remaining global boundary value problem, or prove a whole-object normal tube or material displacement.

## Removing the rank loss at a true sign change

At any point with \(K=0\), \(\det D^2z=0\). If both rank-one pencils \(D^2f\pm\lambda D^2z\) stay nonzero on a neighborhood, their two signs are locally constant; the determinant of their difference is minus the product of their signed factors times the square of the area of their null/principal directions. Therefore the curvature cannot change sign there. The next construction allows an entire rank-one pencil to vanish at the crossing.

Choose a smooth real \(\alpha(\xi)\), permitted to have a simple zero; write \(T'(\xi)=\alpha(\xi)d(\xi)\). Solve a regular system with unknowns \(p,A,B\), where \(p_\xi=\alpha A,\ p_\eta=B\):
\[
 2 A_\eta + {d B-S' A\over T-S}
       +{2\over P}[(p\cdot A)B+(p\cdot B)A]=0,\qquad B_\xi=\alpha A_\eta .
\]
Supply \(A(\xi,\eta_0), B(\xi_0,\eta)\) and \(p\) at the corner. Integrate \(p\) along the lower edge by \(p_\xi=\alpha A\) and along vertical lines by \(p_\eta=B\); the written equations give the other partial everywhere. The same Picard construction works, with no \(1/\alpha\). Integrate \(dl=-\lambda\alpha A\,d\xi+\lambda B\,d\eta\). Solve
\[
 b_*\cdot A=d/2+\lambda p\cdot A,\qquad b_*\cdot B=S'/2-\lambda p\cdot B.
\]
The same \(x,z,f\) formulas and differentiation apply also when \(\alpha=0\). If \(\det(A,B)\det(x_\xi,x_\eta)\ne0\), \(g=h+dz^2\) is a regular metric and \(P>0\) its signature condition. All temporal roots extend through the zero by continuity, or directly from their coefficients. In this chart
\[
 K={\alpha\det(A,B)\over P^2\det(x_\xi,x_\eta)}.
\]
One can therefore prescribe a true simple curvature zero while keeping all time states and support regular.

For a fully rational crossing use \(\alpha=\xi,\ d=1+\xi,\ T=2+\xi^2/2+\xi^3/3,\ S=-1/2+\eta\), intersecting data \(A(\xi,0)=(1,0), B(0,\eta)=(0,1)\) and \(p(0,0)=(0,3/2), l(0,0)=0\). At zero \(P=5/4,\lambda=1,\ A_\eta=(7/5,-1/5),\ b_*=(1/2,-2)\). Differentiating the normalized two-by-two reconstruction gives \(x_\xi=(1/2,0), x_\eta=(0,11/5)\). For example at \(\xi=0\) the derivative of \(b_*\cdot A\) with respect to \(\xi\) is \(d'/2=1/2\), and that of \(b_*\cdot B\) is zero there. Consequently \(K_\xi(0,0)=32/55>0\). Solving with data for positive and negative \(\xi,\eta\) gives an actual neighborhood with both signs, all of time \([0,1]\), and positive Euclidean support. The numerical example called 'new' below measures its positive-\(\xi\) side.

There is also a direct crossing attached to the concrete Euclidean R1440 sector, preserving its actual positions on an open set. Choose the physical scale \(\mu=3\), normalized duration \(1/3\), midpoint \(t_m=-.23\), starting \(\xi_0=.345,\eta_0=0\). In this paragraph \(\xi\) denotes the original material \(x_m\). Retain the true auxiliary data on the characteristic \(\xi=\xi_0\) and set \(A(\xi,0)=(0,1/(2\xi^{3/2}))\), \(d=-2\mu\), \(S=S_{\rm old}\) constant. Take \(T(\xi_0)=T_{\rm old}(\xi_0)\), \(\alpha=1-2L((\xi-\xi_0)/\ell)\), with \(L(v)=e^{-1/v}/[e^{-1/v}+e^{-1/(1-v)}]\) on \((0,1)\) and constant smooth extensions. On the unmodified side \(\alpha=1\); uniqueness returns exactly the old sector.

Here the crossing is not a mere coordinate fold in a new example. The following estimates guarantee positive widths for this attached collar. On the mirror axis, \(A\) has only a vertical component \(A_y\), and \(B\) only a nonzero horizontal component (its scalar linear continuation on the axis preserves this). Write \(p_y\) for the vertical component of \(p\). Then
\[
  (b_*)_y=\lambda p_y-d/(2A_y)=\lambda p_y+2\mu \xi^{3/2},\qquad
  (x_\xi)_y=\lambda_\xi p_y+2\lambda\alpha A_y+3\mu\sqrt{\xi}.
\]
The formula \(\lambda_\xi=\alpha[d/(2P)+2\lambda(p\cdot A)/P]\) contains no derivative of \(\alpha\). At \(\xi_0\), the bracket is \(\mu\), \(p_y=-1/\sqrt{\xi_0}\), and \(2\lambda A_y=\mu/\sqrt{\xi_0}\). The two terms carrying \(\alpha\) cancel. On the whole short interval of length \(\ell\), \(p,T,\lambda,A_y\) on the axis differ by \(O(\ell)\) from their base values since \(|\alpha|\le1\). Hence \((x_\xi)_y=3\mu\sqrt{\xi_0}+O(\ell)\) uniformly even at the zero and on the negative side.

For completeness the bounds extend to a common positive angular width as \(\ell\) decreases. Write the right side of the regular equation as \(G\) for \(A_\eta\). The integral equations for \(A,B,p,l\) on \([0,\ell]\times[-v,v]\) have bounded smooth coefficients on a fixed neighborhood of the genuine initial data, and the only free axis derivative needed, \(dA(\xi,0)/d\xi\), is bounded independently of \(\ell\). Differentiating gives \((A_\xi)_\eta=G_A A_\xi+\alpha(G_p A+G_B G+G_T d)\) and \((B_\eta)_\xi=\alpha(G_A G+G_B B_\eta+G_p B+G_\eta)\), using the obvious explicit-\(\eta\) term. Neither system contains \(\alpha'\). The same holds for their \(\eta\)-derivatives used to bound the angular change of \(x_\xi,x_\eta\). Gronwall on the two coordinate intervals bounds these quantities uniformly as \(\ell,v\) decrease. On the axis \(x_\eta\) tends uniformly to its original nonzero horizontal vector, since \(B_\eta,p,l,A,B\) differ from the base axis data by \(O(\ell)\); \(A_\eta=G\) remains continuous, and the normalized \(b_*\) matrix is uniformly invertible. The mixed off-axis position entries are \(O(v)\) from their axis limits. Thus \(\det dx\) stays negative and \(\det(A,B)\) positive on some common rectangle, as do the strict margins \(P>0,S<0,1<T\). At its center-radius line \(L(1/2)=1/2,\ L'(1/2)=2\), so the displayed curvature formula crosses transversely from negative to positive. The fast transition does not introduce a coordinate singularity: principal curvatures depend on the shape Hessians obtained from \(dp,(dl),(dx)^{-1}\), whose bounds here use no \(\alpha'\). The uniform local embedding and the time-dependent development are anchored on the old Euclidean open sector by using its frame. No explicit lower bound for these proven positive widths is inferred from the numerical run.

**Direct finite development.** The companion `chord_characteristic_sleeve.js` has no dependencies. Its CLI is `node chord_characteristic_sleeve.js N Q mode .012 .035`. Original inputs were (32,20,'base'), (32,20,'signed'), (64,40,'signed'), (128,80,'signed'), (32,20,'new'), (64,40,'new'). All six finished. The 'signed' word used exactly the fixed-width law above. It integrates the normalized first-order system, reconstructs the actual flat chart and both potentials, differentiates those scalar positions with five-point formulas, then, for the R1440 data, develops Gauss–Weingarten frames from the genuine \(t=0,1/2,1\) boundary curves. The final first form and curvatures are differentiated from the independently obtained Cartesian positions. On the signed three successive grids the largest relative Gram row discrepancy was .00104091, .000043291, .000020500; the scalar Gauss discrepancies were .18664, .05083, .01356. At the finest sampling the signed curvature ranged from −.1813241 to +.1681199, minimum actual support square 1.6503878, determinant of the recovered flat coordinates between −6.711 and −6.427, and maximum Cartesian principal curvature magnitude 1.099837 across the three sampled times. The largest exit difference between the Cartesian Gaussian curvature and the characteristic formula on that grid was .004394. The unsigned base control at 32×20 had maximum Cartesian Gram discrepancy .00007638; the rational crossing positive-side scalar checks returned maximum .000000259 and .000000954 on their two grids, with increasing sensitivity of the twice-differentiated reconstruction to roundoff. These are finite diagnostics, separate from the local existence proof.

On a periodic angular domain, a globally single-valued flat chart would require closure of \(l\) and \(x\), including the period of the displayed \(dl\). A general flat Lorentzian annulus can instead have nontrivial affine holonomy: its developed \(x,p,l\) need only be deck-equivariant, while \(z,w_t,g\) must descend. In either case the physical spherical development must have identity SO(3) holonomy for every time. The local signed collar pays none of these whole-loop conditions, the second cap, or the global normal tube. Vanishing \(\oint\lambda\,dp\) is not asserted as a universal necessary condition when affine flat-base holonomy is permitted.


## Independent full-budget review

Root independently reran all six original finite budgets with the complete unmodified dependency-free source. The signed32×20,64×40,128×80 Cartesian Gram maxima were respectively .0010409031085061174, .00004329046616891041, .00002049914155588528. On the finest signed grid actual Cartesian principal curvature was at most1.0998364466714046 across the three original times, the formula K ranged from−.1813240758695634 to+.16811989234960048, minimum directly recovered support square was1.6503878667882184, and the exit Gauss discrepancy was at most.0043930744407752464. All original scalar and geometric diagnostics, including the nonzero residuals and the nonmonotone rational-example second-derivative roundoff, remain part of the source return. No numerical width, closed loop, full tube, displacement, or ppm conclusion is inferred from these finite runs.
