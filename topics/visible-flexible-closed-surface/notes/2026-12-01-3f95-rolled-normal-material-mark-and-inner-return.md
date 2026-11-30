# The four material marks as normal graphs over an analytic developable annulus

Keep the complete R395 material metric, the R419 shoulder archive `8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42`, and the upper and lower R424 bands from archive `9f09643cfa49631c23047149661c6581c37d0348bf437d43de031588aeb78d64`. This gives a new full six-chart position. A fixed material mark moves along the phase-dependent normal of the rolled surface. The material height function and its locations are those of R395.

## The marked region

Use the seam frame and the material and spatial ruling maps of R419 on the whole annulus \(1\le r\le51/50\). For \(|v|\le.027\) the original proof gives \(J=r_0+v(1-\beta'+\beta^2)>.22021\), \(|\beta|<4.04\), \(|\beta'|<12.3\), and \(K<2.462\). Every circle of the indicated annulus is reached exactly once by the angular inverse, by the positive derivative and degree argument of the noncharacteristic rolled collar note. The entire support of each marked bump lies strictly inside this analytic annulus.

Write the co-rotated, translated and appropriately reflected upper or lower developable as \(Y_h\). Select the unit normal \(n_h\) with positive vertical component. On this annulus the new position is \(Y_h+b(r,u)n_h\). The original target is the planar polar metric plus \(db\otimes db\). Thus the exact difference is \(-2bII+b^2III\) in Euclidean material coordinates. In each marked disk, writing \(q\) for squared distance divided by \(.003^2\), the height is \(10^{-7}q^p(1-q)^6\), \(p=1+j/12\), \(j=1,2,3,4\). The four disks are disjoint. The rational proof script bounds height by \(5.666\,10^{-9}\), gradient by \(.000116\), and Euclidean Hessian by \(.135208\). The target dominates the planar metric. The relative Gram error throughout the complete annulus, over all angles and phases, is strictly below \(2.8\,10^{-8}\).

In material Cartesian coordinates \(|D^2Y_h|\le K\), since the planar Christoffel symbols vanish. Take \(a\) as the true seam angle. The identities \(e_a=T+\lambda\beta n\), \(n_a=-\lambda(\beta e+T)\) and their derivatives bound the spherical frame. Two differentiations of the explicit scaled spherical determinant bound \(|\beta''|<46.922\). In the local orthonormal basis \(q_v=(1,-\beta)\) and \(q_a=(v\beta,r_0+v(1-\beta'))\). For any unit material direction, \(|a_i|\le4.17/.2202\) and \(|v_i|\le1+.027(4.04)|a_i|_{\max}\). Implicitly differentiating this same planar inverse again gives the bounds for \(a_{ij}\) and \(D^2n\) in the script, including the two mixed terms. Its resulting upper bound is 7913.383. The normal graph has least singular value at least \(1-|b|K\). Hence its two absolute principal curvatures over the whole marked annulus are bounded by
\[
\frac{K+\|D^2b\|+2\|Db\|K+|b|\|D^2n\|}{(1-|b|K)^2}<2.598.
\]
A direct three-phase six-jet test compared both first derivatives and the three second derivatives to centered differences, with maximum discrepancy \(2.24\,10^{-8}\). The exact normal-graph Gram identity evaluated to within \(5.56\,10^{-16}\).

## The physical return on the curved inner wall

The R424 position from radius 1.02 outwards is retained. At precisely 1.02 both sides have the same six jets of the rolled seam. On the old flat material circle at radius 1 define \(F\) for \(1\le r\le1.02\) as the new bare developed sheet minus the R424 bare sheet on that same side. Continue \(F\) by zero above 1.02. For \(r<1\), add to the R424 sheet
\[
  \sum_i w_i F(1+k_i(1-r),u,h),\qquad (k_1,k_2,k_3)=(1/5,1/2,2).
\]
Here \(w_i\) are the exact Lagrange weights at \(-1\) for the three distinct nodes \(k_i\). For each radial derivative order \(j=0,1,2\), the identity \(\sum_i w_i k_i^j=(-1)^j\) matches the corresponding transverse and mixed derivatives across radius 1. The marks vanish in neighborhoods of both joins. All material charts and knot traces are consequently \(C^2\); the return is zero at and below radius .9. The two outer walls, the R419 shoulders and the R424 equatorial material point triples retain their actual positions.

At the two centers with material angle zero the height, gradient and Hessian of the marked term vanish. Nonzero leading normal terms have four distinct Hölder exponents \(j/6\) in the Hessian. Elsewhere the finite splines have locally Lipschitz second derivatives, as do the regular seams between smooth pieces. These exponents distinguish the four points in the immersed image wherever it is embedded. The top and bottom points with angle zero have the same horizontal projection and opposite bare heights. At phases zero and \(\pi/3\) their seam starting angles are 0 and \(-\pi/3\), their ruling coordinate is \(-.01\), and \(\beta=0\). The change in \(\gamma_z\) is the magnitude of a positive half-wave of \(r_0\sin(\alpha\sin3\xi)w/k\), \(\alpha=1/64\). It is bounded below by
\[
L=r_0(2/3)(\alpha-\alpha^3/6)(1-\alpha^2/2)/(1+2\alpha^2+\alpha^4/12).
\]
The two radial directions' vertical components differ by \(6\alpha/(k\sqrt{1+9\alpha^2})\). The resulting absolute change in vertical chord exceeds \(2(L-.01\cdot6\alpha)=6239715359/322279835200>.0193\). With complete embeddedness this supplies the endpoint noncongruence witness.

## Complete numerical position and remaining proof

The integral and inverse-coordinate evaluators numerically evaluate the analytic definitions above. With the stated two archives, instantiate `3f95_strong_waist_rolled_complete_normal_graph.py::Outer(shoulder,field)`; `six(j,t,u,h,mark=True)` returns the six world Cartesian jets in the original material coordinates. The seam check gave position discrepancy \(6.06\,10^{-17}\) and discrepancy after physical arclength conversion of first and second derivatives \(3.81\,10^{-15}\). A 27 by 49, five-phase six-chart observation gave Gram .004574931 and curvature 2.692950. Independent observation concentrated on both changed inner walls, 77 by 167 at five phases, gave Gram .002092719, curvature 2.650067 and normal support greater than 1.167328. The strict annular estimates above cover every phase. The changed curved wall still requires its own continuous Gram and global normal-tube verification. The stated numerical extrema on those walls do not supply them.

The three source files are `3f95_strong_waist_rolled_normal_marker.py`, `3f95_strong_waist_rolled_normal_marker_bounds.py`, and `3f95_strong_waist_rolled_complete_normal_graph.py`. The first and second may be run without arguments. The third accepts the R419 shoulder and R424 two-band archive, in that order. The previous restricted common-shift obstruction and its precise assumptions appear in `2026-11-30-3f95-strong-rolled-mark-common-shift.md`.
