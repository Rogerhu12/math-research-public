# The full R884 insertion and the fixed radius used in the whole-shell test

At every phase of the complete R884 cone the marked left rim forces the relative radius threshold above \(0.08902\). At the circular phase it exceeds \(0.10448\). This uses two actual marked points of the inserted surface. It applies to either shoulder, every old spatial control, and either rigid registration of this phase.

## The radius at the true left material cut

Write \(D_+\) for the radius at the hard end of the right angle transition, \(I_R\) for the signed integral of its radial speed in increasing material arclength, and \(B\) for the flat length. The R877 radius decreases along that flat interval with slope \(-3/4\). The two genuine cut radii therefore satisfy
\[
 D_R=D_+-I_R,\qquad D_L=D(43/100)=D_R+3B/4 .
\]
This uses the positive length \(B\) and the oriented right integral. The immutable R877 material is \(\texttt{R877-a1over25-w6over25-fixed-two-angle-shoulder-v1}\). Its completed run 46258662556, job 141333053458, gives the following integer enclosures in units of \(2^{-88}\) under \(\texttt{new_distinct_fixed_material}\).

| Quantity | Lower numerator | Upper numerator |
| --- | ---: | ---: |
| \(D_+\), first component of \(\texttt{outer_cut_radius_and_derivatives}\) | 312872200163210789748079556 | 312872200163210789748079557 |
| \(I_R\), \(\texttt{actual_signed_right_radius_integral}\) | 28984379694566097452400598 | 30154067846856561552503679 |
| \(B\), \(\texttt{exactly_determined_flat_length}\) | 341647512238310358812083631 | 343340613252013416817626841 |

Subtracting the upper endpoint of \(I_R\) for the lower bound gives
\[
 \frac{2155815065980347989218554401}{1237940039285380274899124224}
 \ \le D_L\le\
 \frac{2165573121630619019635596359}{1237940039285380274899124224}.
\]
In particular \(D_L>1.74145>17/15\). The source terminal and full native artifact have respective SHA-256 digests \(\texttt{5d9bca1bcb94abd0ab4044dc6aaae91c4f83ff75ee290a4ed81d63dff48069c3}\) and \(\texttt{cc7e33eb3c4c1942279f6f222a07ec84a1e60151ca9178f0ad43610716b63221}\).

## The marked pair on the whole image

At the phase \(\beta=\pi/2\), both amplitude conventions in R884 give zero because their phase multiplier is \(\cos^2\beta\). The explicit continuous port then has \(w=0,\ k=1\) and its marked circles are horizontal round circles of material radius \(D(s)\). At the left cut the two marked angles \(0,\pi\) give opposite endpoints of a diameter. At full insertion \(b=1\) the cutoff is one at this cut. Thus these two actual points belong to every closed shoulder completion of this inserted cone. Their separation gives
\[
 D_{\rm whole}\ge2D_L>3.48290,\qquad .03D_{\rm whole}\ge .06D_L>.1044872.
\]
The fixed test \(\tau=.068\) consequently fails the required comparison \(\tau\ge .03D_{\rm whole}\). A diameter common to all phases defined by an upper bound on the individual diameters obeys the same lower bound. The two points need no nearest-point argument. Their separation is invariant under \(E(3)\).

The problem fixes the reference diameter at phase zero. The following bound applies directly to that phase even when it is noncircular. Put \(A\) equal to the positive horizontal magnitude of the transverse unit vector \(P\) on the right circle. For the logarithmic port \(A=\sqrt{1-v^2}>.639\) by \(v<.769\). For the small oval \(A=|U|/k\ge .75/1.04>.639\). In both ports \(k=\theta'=|U|/A\); \(k\) is even in the marked angle, is \(\pi\)-periodic and has mean one. The four source quadrants each turn through \(\pi/2\). The right oval is centered on its two reflection axes, with outward \(x\)-normal at marker zero and \(x=0\) at marker \(\pi/2\). Its actual horizontal half-width on the \(x\)-axis is therefore
\[
 R_{\rm in}=D_R\int_0^{\pi/2}\frac{\sin\psi}{k(\alpha(\psi))}\,d\psi
 \ \ge\ \frac{.639}{.75}D_R,\qquad \psi=\theta-\pi/2 .
\]
At the two opposite \(x\)-markers the ruling slope \(w\) vanishes in both ports. The true ruling parameter at the left cut is \(\lambda=-B\). The new horizontal coordinate gains \(BA\) in each outward direction, and the two opposite points have the same height. In particular, for the stated full-insertion family, including the declared initial phase,
\[
 {\rm diam}(F_\beta)\ge 2(R_{\rm in}+.639B)
 \ge 2\,\frac{.639}{.75}\,D_L>2.9674,\qquad
 .03\,{\rm diam}(F_0)>.08902>.068 .
\]
This argument uses no freedom to relabel which phase is the reference.

For any finite representative, a complete whole-image reading can establish the same obstruction with two certified position enclosures at the corresponding material labels. If their respective Euclidean error bounds are \(e_0,e_\pi\), its diameter is at least \(2D_L-e_0-e_\pi\). In particular the obstruction remains strict whenever \(e_0+e_\pi<2(D_L-17/15)\). At an arbitrary phase the corresponding sufficient condition is \(e_0+e_\pi<2((.639/.75)D_L-17/15)\). These conditions account for evaluation, discretization and registration errors. It assigns no exact circle to a rounded angle grid.

## The stationary shoulder bounds the true reach of this complete surface

For the actual R884 closed world there is also a necessary upper bound on the reach. The full-shell reader uses the fixed R851 outer shoulder at every phase. Its actual meridian, as specified by \(\texttt{rim}\) and \(\texttt{bend}\) in \(\texttt{r851_marked_closed_shell.py}\), has meridian turning angle \(\theta\) from zero to \(\pi\). Write \(e_r\) for a fixed horizontal radial unit vector and work near \(\theta=\pi/2\), away from all seams. Differentiation of the defining analytic meridian gives
\[
 (R',Z')=(.070+.003/\sqrt{\sin\theta})(\cos\theta,-\sin\theta).
\]
The outward unit normal there is \(N=\sin\theta\,e_r+\cos\theta\,e_z\). Therefore the signed curvature of the unit-speed meridian in that normal direction at \(\theta=\pi/2\) is \(-1/.073\). For two points \(X,Y\) of this particular meridian separated by a signed arclength \(\ell\) with \(X\) at that interior latitude, Taylor expansion gives
\[
 |Y-(X-\tau N_X)|^2-\tau^2
 =|Y-X|^2+2\tau N_X\cdot(Y-X)
 = (1-\tau/.073)\ell^2+o(\ell^2).
\]
For every \(\tau>.073\) the inward ordered ball contains other shoulder points for all sufficiently small nonzero \(\ell\). Consequently the actual reach of the complete closed surface is at most \(.073\). This bound uses the two points on the stationary meridian itself and survives adding any other surface patches. Combined with the reference-phase diameter bound it gives
\[
 \operatorname{reach}(F_0)\le .073 <.08902 < .03\,\operatorname{diam}(F_0).
\]
Thus complete insertion with this particular stationary meridian fails the actual relative reach condition. In any branch that retains the same stationary meridian, a necessary diameter bound is \(D\le .073/.03=73/30\). Partial insertion and changes of the old spatial controls may change the reference diameter and require their own checks. Replacing the stationary meridian changes the global geometry used in this upper bound. The two-point diameter and curvature arguments supply no positive lower bound on aligned image change.
