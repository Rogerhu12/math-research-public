# The Gauss-area distribution couples two boundary moments of a positive polar annulus

Let a registered arclength annulus have metric \(ds^2+P(s)^2du^2\), with \(s\) increasing from the shoulder to the pole and \(u\) of period \(2\pi\). Assume \(K=-P''/P>0\) on the open interval \(a<s<b\), allowing \(K=0\) at an end. The inward spherical core continues past \(b\) to a regular pole and has positive curvature. Suppose a \(C^2\) isometric immersion on this disk agrees with the two specified spatial rims, including their tangents. Use the common outward normal \(n=(X_u/P)\times X_s\) and the branch on which \(dn\) has positive principal curvatures. Write \(T_i=X_s(i,u)\), \(q_i=X(i,u)\) for \(i=a,b\). Suppose the two boundary Gauss curves are disjoint simple graphs of increasing longitude, of degree one, with the curve at \(b\) above the curve at \(a\). Denote their heights by \(f_a(\Theta)<f_b(\Theta)\). The formulas below also apply to two nested regular spherical domains when their area and orientation give the same covering degree.

## The known distribution

The Gauss map of the cap starting at \(i\) covers the spherical graph domain \(z>f_i(\Theta)\) once. On the interior it is a local orientation-preserving diffeomorphism. The number of preimages is a nonnegative integer, constant off the boundary curve on each component. The oriented simple boundary gives a jump of one. For the registered orientation, \((u,s)\) is positive in the source and the polar component is on the left of the increasing-longitude boundary. The count is one larger there. The total Gauss area of the cap is
\[
 2\pi\int_i^{s_{\rm pole}} KP\,ds=2\pi(1+P'(i)).
\]
Here \(P'(s_{\rm pole})=-1\). In the single-turn polar case \(-1<P'(i)<1\), so the area is less than \(4\pi\). A further whole spherical sheet is impossible. This degree argument extends to a rank-one boundary by counting regular target points off that boundary. Apply it at both rims. The open annulus covers exactly
\[
 \Omega=\{(\Theta,z): f_a(\Theta)<z<f_b(\Theta)\},
 \qquad d\sigma=d\Theta\,dz .
\]
In particular, a shorter great-circle arc inside this domain supplies the positive-radius support inequalities of the [relieved rim and positive tail](R938-the-relieved-rim-admits-a-convex-closure-and-forces-support-inequalities-on-a-positive-polar-tail.md). The argument needs the positive interiors of the two caps. A finite flat subannulus with positive material area must be removed and treated on its own.

On \(\Omega\) set \(w(n)=1/K(s(n))\). Its complete distribution follows from the radial metric. For every bounded measurable \(h\),
\[
 \int_\Omega h(w)\,d\sigma=2\pi\int_a^b K(s)P(s)\,h(1/K(s))\,ds.               \tag{1}
\]
Moreover \(w\) is integrable, with integral \(2\pi\int P\,ds\). This remains true when \(K\) tends to zero at the flat end.

## Two independent spatial boundary vectors share one transport

The following vectors use the physical hard data in the same ambient coordinates:
\[
 A=\frac12\int_0^{2\pi}(q_a\times \partial_uq_a-q_b\times \partial_uq_b)\,du,\qquad
 M=\int_0^{2\pi}(P(a)T_a-P(b)T_b)\,du.                                    \tag{2}
\]
Translation of either entire rim leaves both unchanged. A common proper rotation acts on both vectors by that rotation. Stokes' theorem applied componentwise gives \(A=\int n\,dA\). The identity \(\Delta_g X=-(\kappa_1+\kappa_2)n\) and the two outward conormals \(-T_a,T_b\) give the second vector. Thus, on writing \(\rho_i=1/\kappa_i\) and \(m=\rho_1+\rho_2\),
\[
 A=\int_\Omega n w\,d\sigma,\qquad M=\int_\Omega n m\,d\sigma,\qquad
 \rho_1\rho_2=w .                                                              \tag{3}
\]
If the proposed closed carrier has reach at least \(r\), both \(\rho_i\ge r\). Consequently \(w\ge r^2\) and
\[
                 2\sqrt w\ \le m\le w/r+r.                                  \tag{4}
\]
This includes the nonnegative principal-radius slack on an open positive band even when one principal radius diverges toward its boundary. Both sides of (4) are integrable under (1).

For each unit direction \(d\), take the increasing quantiles of \(d\cdot n\) on \(\Omega\) and \(w\) under (1), both in the same unnormalized mass coordinate \(0<z<|\Omega|\). The integral of their products in reverse order is a lower bound for \(d\cdot A\); the integral in the same order is an upper bound. Indeed, replacing a counter-ordered pair of assigned values by an ordered pair increases the sum of products by the product of the two nonnegative differences. Approximate by equal-mass step functions, then truncate \(w\) and use its integrability. The simple bounds \(K_{\min},K_{\max}\) generally lose this information.

A stronger test keeps both vectors simultaneously. Given ambient vectors \(d,e\) put
\[
 H(n,w)=(d\cdot n)w+2\sqrt w(e\cdot n)+(w/r+r-2\sqrt w)(e\cdot n)_+ .
\]
Let \(\mu\) be spherical area on \(\Omega\) and \(\nu\) the radial measure (1). The actual assignment \(n\mapsto w(n)\) is a coupling of these known measures. It follows that
\[
 d\cdot A+e\cdot M
 \ \le\ \sup_{\pi:\ \pi_n=\mu,\ \pi_w=\nu} \int H(n,w)\,d\pi .             \tag{5}
\]
Testing arbitrary signed \(d,e\) includes the lower supports. The trace choice in \(H\) is the maximizer over the interval (4). Enlarging assignments to all couplings gives a necessary test. These inequalities do not impose the Codazzi equations or force a spatial solution. Where the hard sections have both material mirrors and the upright pose, \(A,M\) are vertical. The test for vertical \(d,e\) then only needs the one-dimensional distribution of the spherical height and that of \(K\).

## A finite upper bound without dividing by small curvature

A continuous or bounded Borel function \(v(n)\) gives the following computable upper bound for the right side of (5):
\[
 \int_\Omega v(n)\,d\sigma+
 2\pi\int_a^b P(s)\sup_{n\in\Omega}
 \big\{d\cdot n+2\sqrt{K(s)}\,e\cdot n+
 [1/r+rK(s)-2\sqrt{K(s)}](e\cdot n)_+-K(s)v(n)\big\}\,ds .                \tag{6}
\]
This follows by subtracting \(v\) inside the coupling and maximizing over the spherical point at fixed \(K\). It avoids individual divergent \(1/K\) evaluations near the start. Taking \(v\) constant on height bins is admissible. The spherical mass of \([l,h]\) equals
\(\int[\min(h,f_b)-\max(l,f_a)]_+\,d\Theta\), including partially covered boundary bins. For a rigorous numerical exclusion every bin mass, radial bound and physical scalar on the left needs outward enclosure. Ordinary optimization can propose \(d,e,v\); only a positive outward-enclosed gap then gives an exclusion. A nonpositive tested gap leaves the original geometric question open.

## Selecting a new metric with a prescribed registered Gauss field

On a single positive branch use any smooth increasing intrinsic scalar \(t(x)=-P_s\) on a working interval \(0<x<1\). Let \(\eta(x)=P\,ds/dx>0\) be the material area weight of each longitude. A field in Gauss longitude has height \(Z(x,\Theta)\), mean \(\langle Z\rangle_\Theta=t\), and material density \(j=U_\Theta>0\) with \(Z_x=t_x j\). The metric and curvature are then determined by
\[
 P(x)^2=P_L^2-2\int_0^x t\,\eta\,dx,\qquad
 \frac{ds}{dx}=\frac{\eta}{P},\qquad K=\frac{t_x}{\eta}.                    \tag{7}
\]
The same original-angle mean of the vertical normal is
\[
 \langle n_z\rangle_u=\langle Zj\rangle_\Theta
   =t+\frac{1}{2t_x}\frac{d}{dx}\operatorname{Var}_\Theta Z .
\]
This formula is evaluated by \(\langle Zj\rangle_\Theta\) wherever \(t_x=0\). Thus end radius and projected spatial area together impose two *linear* equalities on the one positive function \(\eta\):
\[
 \int_0^1 t\eta\,dx=\tfrac12(P_L^2-P_R^2),\qquad
 \int_0^1\langle Zj\rangle_\Theta\eta\,dx=A_z/(2\pi).                      \tag{8}
\]
The second requirement uses the same finite or exact hard curves as the first. Equivalently, let \(D_i=\pi P_i^2-\tfrac12\int(q_i\times q_{i,u})_z\,du\) be the deficit in their horizontal signed projected area. Then
\[
 D_L-D_R=-\pi\int_{t_L}^{t_R}w(t)\,\partial_t\operatorname{Var}_\Theta Z\,dt .
\]
The statement concerns a prescribed whole family of normal rings and is independent of its spatial fitting algorithm. A field of round horizontal Gauss latitudes has zero variance and requires equal deficits at the two ends. The full vector form of the second row of (8) is \(\int\eta\langle n\rangle_u\,dx=A/(2\pi)\).

These rows allow a positive clock search to keep both physical ends from the outset. Choosing \(t_x=O(x^2)\) and a smooth strictly positive \(\eta\) at the junction with a flat segment gives \(K=K_s=0\) there. At a spherical core of radius \(S\), keep \(\eta=S^2t_x\) on the entire adjoining spherical collar. The necessary inequalities \(K\le 1/r^2\) and \(|N_u|\le P/r\) become \(\eta\ge r^2t_x\) and \(P(x)^2\ge r^2\sup_u|N_u|^2\). Both are linear in \(\eta\) with \(P^2\) replaced by (7). Positive \(P^2\), the meridian length, the second moment vector in (3), spatial boundary registration, actual two-form matching and the complete normal tube must still be checked on any selected metric.
