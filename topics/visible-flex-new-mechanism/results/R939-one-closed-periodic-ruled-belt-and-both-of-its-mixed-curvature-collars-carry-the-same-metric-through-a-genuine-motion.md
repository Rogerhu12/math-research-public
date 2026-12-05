# One closed periodic ruled belt and both of its mixed-curvature collars carry the same metric through a genuine motion

The annulus in this result is periodic in its angular material coordinate. It has two boundary components. We construct one fixed metric for the entire motion, prove both ordered normal-ball inequalities of radius \(0.39\) on a belt reaching positive Gaussian curvature on both sides, and distinguish two of its spatial images up to unrestricted Euclidean isometry. The proof gives a common positive width for the two transition collars. A separate two-resolution calculation develops collars of width \(0.025\). Closing the remaining two disks and attaining the required displacement on a complete surface are open.

## The actual moving circles

Write \(e_r=(\cos\xi,\sin\xi,0)\), \(e_\phi=(-\sin\xi,\cos\xi,0)\). Put
\[
 \theta=C+A\cos3\xi+B\cos6\xi,\quad d=\sin\theta\, e_r+\cos\theta\, e_z,\quad
 s=|d_\xi|,\quad v=\int_0^\xi s\,d\xi,\quad e=d_v,\quad f=d\times e .
\]
Take \(C_0=.78,A_0=.022,B_0=.004,\ B_t=.004-.010t\), \(0\le t\le1\). Set \(L=\int s_0\,d\xi\) and \(\alpha=-\int\sin^2\theta_0\,d\xi/\int\cos\theta_0\,s_0\,d\xi\). Integrals without limits range over one full period. At each \(t\), solve
\[
 \int s\,d\xi=L,\qquad \int(\sin^2\theta+\alpha\cos\theta\,s)\,d\xi=0
\]
for \(C,A\). The directed calculation below encloses a single connected real analytic branch issuing from the specified initial curve. The material \(v\) has period \(L\) at every time. Define \(\gamma_v=\alpha d+f\), fixing translation by the threefold symmetry axis and the reflection at \(\xi=0\). The vertical period is the second equation. Threefold symmetry makes the horizontal period zero. Thus \(Y(r,v)=\gamma(v)+r d(v)\) is single-valued for every real \(r\). With \(p=\sqrt{1+r^2}\),
\[
 g=(dr+\alpha\,dv)^2+p^2dv^2,\quad N=(-e+rf)/p,\quad
 b_{rr}=0,\quad b_{rv}=-1/p,\quad b_{vv}=(kp^2-\alpha)/p,
 \qquad k=\frac{\sin\theta(\sin\theta\cos\theta-\theta_{\xi\xi})+2\theta_\xi^2\cos\theta}{s^3}.
\]
Here \(b_{ij}=N\cdot Y_{ij}\), \(K=-p^{-4}\), and \({\rm tr}\,S=(kp^2+\alpha)/p^3\). The two true boundaries are \(r=\pm w,\ w=.48\). The material map \((r,v)\mapsto(-r,-v)\) is realized by the fixed ambient proper rotation \({\rm diag}(-1,1,-1)\). In particular the two continuations below can use one upper-boundary construction and its reflected copy.

Run **47579985065**, job **145862007149**, uses 64 overlapping parameter continuations, 320 ordered trapezoid nodes for each periodic integral, and 384 angular intervals in each time cell. For complex \(|{\rm Im}\,\xi|\le.10\), the real part of the squared angular speed exceeds .38 on the full proposed parameter boxes. The analytic square root agrees with the positive real branch. All period integrands and their three parameter derivatives used in the interval calculation have modulus below 16. The mean trapezoid error is bounded by \(32/(\exp(.10 n)-1)\) by summing the two tails of aliased Fourier modes. A dyadic inverse and interval derivative give an inward Krawczyk image with weighted contraction below one in each full \(B\)-cell. The image at the shared endpoint is in the next uniqueness box. The first box contains the prescribed exact root.

On both edges \(b_{vv}>1.1335777\) and \(\operatorname{sign}(r)N_z>.2231127\). On the entire real \(r\)-axis both principal curvatures have magnitude below \(2.098546\). The intrinsic minimum \(K=-1\) singles out the central circle. There its unsigned normal curvature in the angular direction is \((k-\alpha)/(1+\alpha^2)>0\). At one initial point \(k>1.61656180\), while every terminal point has \(k<1.48047594\). These endpoint images differ under every rigid motion and every reparameterization.

## Two-sided spatial tube

Write \(\gamma_h=A_g e_r+B_g e_\phi\). The horizontal primitive error \(u=\gamma_h-e_\phi\) has
\[
 |u|\le\frac{2\pi}{3\sqrt3}\sup|u_\xi|,\qquad
 u_\xi=(1+\alpha s\sin\theta-\sin\theta\cos\theta)e_r+\theta_\xi e_\phi .
\]
Indeed \(u(\xi+2\pi/3)\) is the rotation of \(u(\xi)\) by \(2\pi/3\). The certificate encloses \(A_g,B_g-1\) by this bound, with \(B_g>0\). Put \(c=\cos\theta,\ a=\sin\theta,\ z=\theta_\xi\). The numerator of \(-N_h\cdot Y_h\) in denominator \(sp\) is
\[
 ca^2 r^2+[ca(A_g+z)-B_g z]r+aB_g+czA_g .
\]
After subtracting \(.40s(1+r^2/2)\) its leading coefficient, constant and four times their product minus the squared linear coefficient are all strictly positive on each interval. Thus \(-N_h\cdot Y_h>.40\) on the *infinite* ruled cylinder.

For \(|u|\le .395\) each \(Y+uN\) is regular and its normal remains \(N\). Its projection to \((z,\arg X_h)\) is transverse because \(-N_h\cdot(Y+uN)_h>0\). It is proper because \(\cos\theta\) is bounded away from zero and the vertical coordinate tends uniformly to opposite infinities at the two radial ends. This is a covering of the infinite cylinder of absolute degree one. Indeed the angular winding of \(Y(0,v)_h\) is one by \(B_g>0\), and the whole offset homotopy avoids the axis. On each fixed horizontal ray and fixed height the intersection radius has derivative \(1/(N\cdot e_{\rm radial})<0\) in \(u\). The parallel surfaces are disjoint. Properness gives a nearest foot to any finite point; a second foot at distance below .395 would contradict this normal-coordinate injectivity. Both ordered empty normal balls therefore hold through radius .395, including equality by continuity.

## Continuation of both entire edges through a sign change of \(K\)

Extend the same metric form with a new radial function \(p\). At the upper edge put \(p_0=\sqrt{1+w^2},\ p_1=w/p_0,\ c=p_0^{-3},\ x=r-w,\ l=x/\delta\), and take
\[
 p=p_0+p_1x+c\delta^2(l^2/2-l^3/3),\qquad p''=c(1-2l),\qquad 0\le x\le\delta .
\]
The common metric is \(C^2\) at the seam and has \(K=-p''/p\). Let \(V=b_{vv}, M=b_{rv}, E=(M^2-pp'')/V\). With the periodic initial data above the two Codazzi equations are
\[
 M_r=E_v+(p'/p)(\alpha E-M),\qquad
 V_r=M_v+(p'/p)\{V-2\alpha M+(\alpha^2+p^2)E\}.
\]
There is a \(\delta_0>0\) independent of the physical time for which these equations have a classical solution over \(0\le x\le\delta\) for every \(0<\delta<\delta_0\). To obtain a lifespan independent of the inverse transition width, extend \(p''\) by its endpoint values in \(x\) and integrate twice. On a fixed short \(x\)-interval \(p,p',p''\) are uniformly bounded and \(p\) bounded away from zero. The initial data are uniformly analytic in periodic \(v\) on some common strip. This follows from the analytic implicit parameter branch and inversion of \(dv/d\xi=s>0\) on the compact real family. Shrink the strip so \(|V|>1\) there. On nested sup-norm holomorphic strips, with the unknown translated by the initial data, the rational coefficients have uniformly bounded Lipschitz constants near zero. The sole angular derivative costs at most a constant divided by the strip loss. The forcing at zero has the same bound. These are the continuous-radial-time Banach-scale Cauchy–Kowalevski hypotheses with constants independent of \(\delta\). The physical-time parameter can be included as a continuous Banach-valued parameter in the strip norms. The iteration gives uniform existence and \(O(x)\) variation of \(V,M\) on a smaller fixed strip. No \(p'''\) bound enters these estimates. See T. Nishida, *A note on a theorem of Nirenberg*, J. Differential Geom. 12 (1977), 629–633, and the continuous-time statement in [Xie, Theorem 3.3](https://ejde.math.txstate.edu/Volumes/2008/93/xie.pdf).

Develop the actual periodic frame from the original ring, writing \(Y_r=T_1,\ Y_v=\alpha T_1+pT_2\). Its radial equations are \((T_1)_r=EN,\ (T_2)_r=(M-\alpha E)N/p,\ N_r=-ET_1-(M-\alpha E)T_2/p\). The Gauss and Codazzi equations make the angular equations and \(Y_v=\alpha T_1+pT_2\) propagate from the edge. All position and frame data are periodic from the outset. The matching \(p,p',p'',M,V\) give the same actual two-jet at the seam. The other edge uses the fixed half-turn above. Thus both whole positive-\(K\) boundaries arise on the same connected fixed-metric surface.

The shape operators in the shrinking transition can change by finite amounts. In the orthonormal frame \((T_1,T_2)\) the limiting matrix at \(q=p''/c\in[-1,1]\) is
\[
 \begin{pmatrix}0&M/p_0\\ M/p_0&(V-2\alpha M)/p_0^2\end{pmatrix}
 +\frac{1-q}{p_0^2V}(1,-\alpha/p_0)^{\mathsf T}(1,-\alpha/p_0),
 \qquad M=-1/p_0 .
\]
At \(q=1\) its norm is below 2.099. At \(q=-1\) it is positive definite. The original certificate gives \(1.13<V<2.72\) from its lower bound and \(|k|<1.624\); \(.85<|\alpha|<1,\ \alpha<0\) also follows directly from the initial trigonometric bounds. Its trace is at most
\(2(p_0^2+1)/(p_0^4V)+(V-2(.85)/p_0)/p_0^2<2.4\), by convexity and evaluation at both endpoints. Convexity of the operator norm and the uniform estimates on \(V,M,p\) give \(\|S\|<2.5\) on both full transition regions for all sufficiently small \(\delta\).

Both ordered balls of radius .39 then hold on the **whole extended belt**. Otherwise take \(\delta_j\longrightarrow0\), failed pairs and convergent times and material points in the fixed limiting compact annulus. For distinct limit points, the old radius .395 gives a strict margin proportional to the squared chord. Coincident limit images have coincident material preimages. In a local convex material coordinate box (truncated at a radial boundary if necessary), integrate along the straight material segment with difference \(h\). The first form and its inverse and Christoffel symbols are uniformly bounded, \(\|S\|<2.5\), and the first derivatives of \(Y,N\) are uniformly Lipschitz for \(Y\) and bounded for \(N\) in the required estimates. More explicitly \(DY\) and \(N\) are uniformly Lipschitz by the Gauss and Weingarten formulas. Consequently the squared chord equals \(g_i(h,h)+O(|h|^3)\). The tangential acceleration projected on the source normal costs \(O(|h|^3)\) after integration, and the projected normal acceleration contributes at most \(2.5g_i(h,h)/2+O(|h|^3)\). This contradicts failure at .39 since \(2.5<1/.39\). The same argument excludes self-intersection. It uses bounded \({\rm II}\), without requiring a common continuity modulus of \({\rm II}\) across shrinking transitions. The collar Gaussian curvature stays above \(-.8\), so the unmarked central-circle test still applies to the extended belt.

## Finite width actually developed

The run evaluated five physical times at 96 and 144 angular stations, using a periodic spectral derivative and an independent 12,289-point primitive for the stored initial positions. At \(\delta=.025\) the computed terminal \(K=.6541278526641029\). The 144-station outer circles gave the following largest absolute Gram-component discrepancies and principal curvature magnitudes.

| Physical time | Gram discrepancy | Curvature magnitude |
|---:|---:|---:|
| 0 | \(1.37\,10^{-12}\) | 1.311060 |
| .25 | \(9.65\,10^{-13}\) | 1.205481 |
| .50 | \(9.36\,10^{-13}\) | 1.135051 |
| .75 | \(4.02\,10^{-12}\) | 1.356127 |
| 1 | \(3.32\,10^{-10}\) | 1.610313 |

At \(t=1\) the independent 96-station terminal Gram discrepancy was \(2.861\,10^{-8}\). At 144 stations the terminal angular position/frame integrability discrepancies were \(1.12\,10^{-10}\) and \(2.24\,10^{-8}\). These finite measurements specify the tested width. The continuous existence and normal-ball proof above gives some uniform positive width. The first run 47579817793 stopped on a real interval norm square root straddling zero before saving a completed time box or developing a collar. Replacing each component by its absolute upper endpoint before squaring supplied the rigorous norm bound.

[Reconstruction and certificate source](../scripts/r939_continue_an_entire_periodic_material_annulus_from_a_common_ruled_saddle_through_parabolic_circles_to_positive_gauss_curvature.py) at blob 9d7cbf7a43dc4f0f2f91a297266dfaabc19cf690. [Registered input](../computations/complete-periodic-near-latitude-family-with-a-strict-global-tube-and-two-positive-curvature-outer-circles-20261205.json) at 89b42a51c48ad784939414d547f658d8009d56ee. Artifact 15958460248 contains every box and the ten complete field packs, 1,187,283 bytes, SHA-256 2f782e6fa971f0666dfcba4315b19929ad039517e560dfc906afcba7dfdb224c. The fixed metric here ends at the two positive outer circles. A pair of disk completions, their normal-ball interaction with the belt, complete initial diameter, and macroscopic displacement still require proof.
