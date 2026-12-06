# A common curvature budget for the center, tangent and two labelled harmonics through a bent pipe

Let a regular \(C^2\) immersion \(Y\) realize the specified metric exactly with principal curvatures bounded in absolute value by \(1/r\). No assumption on the shapes or planarity of its material latitude curves is needed. The equations below include the averaged unit meridian tangent, which makes the three previous [two-harmonic pipe inequalities](R940-a-thick-isometry-of-a-marked-bent-round-pipe-transports-the-entire-first-angular-frame-and-the-section-center.md) into a forced finite-dimensional evolution. A support test propagates through a preceding deformable surface of revolution as well as the nonaxisymmetric pipe.

Write \(\langle Z\rangle=(2\pi)^{-1}\int Z\,du\). In a pipe with original planar-axis arclength \(s\), cross radius \(a\), curvature \(\kappa(s)\ge0\), and \(j=a\kappa<1\), use the true common metric \(h^2ds^2+a^2du^2\), \(h=1-j\cos u\). Set \(T=Y_s/h,\ f=Y_u/a\) and let
\[
 v=\langle T\rangle,\quad c=\langle Y\rangle,\quad
 P=2\langle Y\cos u\rangle/a=-2\langle f\sin u\rangle,\quad
 Q=2\langle Y\sin u\rangle/a=2\langle f\cos u\rangle .
\]
These are vectors in physical space. Put \(\mu=a/r,\ \Delta^2=\mu^2-1,\ b=\sqrt{(1+\mu^{-2})/2}\). Existence already requires \(\mu\ge1\). With \(\sigma^2=\langle|T_u|^2\rangle\), the following equations hold:
\[
 \begin{split}
 v'&=b^2\kappa P+E,\qquad
 |E|\le (1+j)(\Delta^2-\sigma^2)/(a\mu), \\
 P'&=-\kappa v-a^{-1}\langle(2\sin u-\tfrac j2\sin2u)T_u\rangle,\\
 Q'&=a^{-1}\langle(2\cos u-\tfrac j2\cos2u)T_u\rangle,\qquad
 c'=v+j\langle\sin u\,T_u\rangle .
 \end{split}                                                     \tag{1}
\]
Consequently \((v,bP)\) evolves by a spatial-vector-valued planar rotation of angle \(b\int\kappa\), with coupled forcing. In particular \(\sigma\le\Delta\). The derivative of \(j\) does not enter.

To prove (1), take the signed second form \(N\cdot D^2Y\) in the orthonormal frame \((f,T)\), multiplied by \(a\), as the matrix with entries \(k,m,n\). Its determinant is \(d=a^2K=-j\cos u/h\). Both matrix inequalities \(-\mu I\le a\,II\le\mu I\) imply
\[
 \left|n-\frac{d\,k}{\mu^2}\right|
 \le\frac{\mu^2-k^2-m^2}{\mu}.
                                                               \tag{2}
\]
Indeed on \(|k|<\mu\) the Schur complements bound \(n\) above by \(\mu-m^2/(\mu-k)\) and below by \(-\mu+m^2/(\mu+k)\). Multiply by \(\mu^2-k^2\) and add \(km^2\) to get (2). At \(|k|=\mu\) one has \(m=0\) and direct equality. The true connection gives \(f_u=kN,\ T_u=mN,\ T_s=-\kappa\sin u\, f +hnN/a\). Since \(\langle f\rangle=0,\ |f|=1\), Wirtinger's inequality yields \(\langle k^2\rangle\ge1\). Replace \(nN\) by \(dkN/\mu^2\) plus (2) in the equation for \(v'\). The term containing \(d\) is \(-\kappa\langle\cos u\,f_u\rangle/\mu^2=-\kappa\langle\sin u\,f\rangle/\mu^2\). The remaining three equations follow from \(Y_s=hT\) and angular integration by parts.

## A deformable entry

For a preceding piece with metric \(ds^2+p(s)^2du^2,\ p>0\), use the same definitions with \(T=Y_s,\ f=Y_u/p,\ a\) replaced by \(p\) *only in the definitions of* \(P,Q\). The scale \(b\) remains the pipe scale when matching the endpoint. In this section \(k,m,n\) denote the dimensional entries of \(II\). The connection yields
\[
 f_u=-p'T+p kN,\qquad f_s=mN,\qquad T_s=nN .
\]
With \(K=-p''/p,\ \zeta^2=r^2\langle m^2\rangle\), (2) now gives
\[
 \begin{split}
 v'&=(r^2Kp'/p)v+E_0,\qquad
 |E_0|\le r^{-1}\bigl(1-r^2(1-p'^2)/p^2-\zeta^2\bigr),\\
 P'&=-2\langle\sin u\,mN\rangle,\quad
 Q'=2\langle\cos u\,mN\rangle,\quad c'=v .
 \end{split}                                                      \tag{3}
\]
Here \(\langle kN\rangle=(p'/p)v\) follows by integrating \(f_u\). The bound on \(\langle k^2\rangle\) uses \(\langle|f_u|^2\rangle\ge1\). In particular (3) applies to a free isometric realization of the entire flare, without fixing its outgoing frame.

## Support calculation and true boundary data

Propagate the linear part in (1),(3) with state \((v,bP,bQ,c)\). For a chosen constant terminal linear functional, let the four vector costates \((A,B,C,D)\) be its homogeneous pullback to station \(s\). The excess over the predicted terminal functional is at most the integral of the following local support, plus the support of any initial uncertainty. On the pipe the local support is at most
\[
 \max_{0\le z\le\Delta}
       \frac{(1+j)|A|}{a\mu}(\Delta^2-z^2)+ z
       \sqrt{\frac{
       |jD-2bB/a|^2+|j bB/(2a)|^2+
       |2bC/a|^2+|j bC/(2a)|^2}{2}}.                            \tag{4}
\]
This uses Cauchy–Schwarz in the same field \(T_u\) for all three other moments; the four sine/cosine functions are mutually orthogonal. For radial entry put \(d_0^2=1-r^2(1-p'^2)/p^2\). The local support is at most
\[
 \max_{0\le z\le d_0}\frac{|A|}{r}(d_0^2-z^2)
                +\frac{\sqrt2\,b}{r}\sqrt{|B|^2+|C|^2}\,z.       \tag{5}
\]
Both scalar maximizations are exact for the indicated upper relaxation. Any chosen costate with a strictly separated terminal value rules out a solution under the stated curvature and hard-boundary assumptions. Passing these tests leaves the untracked higher modes open.

For the clamped collar rising from a fixed planar circle, each material point at radius \(\rho\ge r_1\) lies in the ball of radius \(e\) about its planar reference point if
\[
 e^2\ge \sqrt{r_0^2-r_1^2}\,\|q\|_\infty\int_{r_1}^{r_0}q(\rho)\,d\rho .
\]
This follows from the [two tangent-chord estimate](R940-tangent-material-chords-bound-every-finite-tilt-of-a-nearly-flat-annular-collar.md) by dropping a radial weight bounded by one. Thus at the inner end \(|c|\le e\), and the vector pair \(P,Q\) differs from its two planar axes by the first harmonic of a pointwise error bounded by \(e\). For their joint costate the resulting support is at most \(\sqrt2\,b e\sqrt{|B|^2+|C|^2}/r_1\). For any backward meridional arclength \(h_0>0\) contained in this collar one also has
\[
 |v|\le 2e/h_0+h_0/(2r).
\]
The meridians are geodesics, so \(|v'|\le1/r\); compare \(v\) with the backward difference of the two centers to obtain the estimate. The true dyadic inward collar therefore supplies finite starting data without presuming the flare or elbow remains a round surface.

These curvature identities require the exact material metric, or a limit with the needed regularity and hard data. Merely bounding the \(C^0\) error of a first fundamental form at one finite resolution does not supply its connection coefficients.

## Releasing the terminal cap or tracing a single material point

For a closing freely deformable cap whose fixed metric is \(ds^2+p^2du^2\), (3) continues on any compact subinterval where \(p>0\). Its end value \(c\) at the regular pole is the physical polar point. Let \(Z=Y-c-p(P\cos u+Q\sin u)\) on one latitude. For each angle the following positional error bound holds:
\[
 |Z(u)|\le p\sqrt{7/2-\pi^2/3}\,
 \sqrt{p'^2+p^2/r^2-1}.
\]
Indeed \(f_u=-p'T+pkN\), so \(\langle|Y_{uu}|^2-|Y_u|^2\rangle
\le p^2(p'^2+p^2/r^2-1)\). In the angular Fourier series the squared weight is \(m^2(m^2-1)\), and Cauchy–Schwarz uses \(\sum_{m\ge2}2/[m^2(m^2-1)]=7/2-\pi^2/3\). The stronger pointwise budget in the square root subtracts \(p^2\langle m_{\rm mix}^2\rangle\), where \(m_{\rm mix}\) is the dimensional mixed second form. This allows a specific marked point at a terminal section to be tested with unknown terminal normal and higher harmonics. For the pipe itself the same statement holds with \(p=a,\ p'=0\).

There is also a tensor form of (2) for any unit material vector \(V\) and a right-angle tangent rotation \(J\):
\[
 \big|\nabla_g^2Y(V,V)-r^2 K\,\nabla_g^2Y(JV,JV)\big|
     \le r^{-1}-r|dN(JV)|^2 .
\]
The Hessians are Euclidean vectors and their normal coefficients are the entries of \(II\). Apply the two Schur complements in the orthonormal basis \((JV,V)\). This form makes the coefficient of the linear second-order operator intrinsic; its forcing budget still depends on the actual spatial normal.

## Directed tests on the eccentric handle

Run 47608056519, job 145951114052, tested nine specified spatial endpoint frames. The complete twelve-component calculation allowed the radial entrance, flare and pipe to bend under the common exact metric. For the original contracted pose (yaw 2.38, vertical straight length .265, zero phase), the rounded dual direction gave measured support greater than .99990522 and an allowance less than 1.16490502. The closest of the nine cases was the redistributed turn parameter .32, yaw 2.38 and straight length .5413934426229509, with directed separation lower bound −.07320709. None of the selected directions gave a positive strict separation. These are one-sided tests of necessary conditions. The endpoint distances alone give a stronger exclusion for [the original rigid placement](R940-diagonal-material-paths-exclude-three-rigid-stations-of-the-contracted-handle-while-its-two-motion-witnesses-remain-available.md).

For physical repairs retaining circular sections, constant radius and the old material area, the integral pipe length fixes the centerline length. Allowing full three-dimensional bending, the tube thickness and the normal curvature bound of its inner side imply the centerline curvature is at most (1/(a+r)). The directed initial diameter lower bound 9.8433266404 permits the necessary radius .984. Chord comparison on the prefix from the fixed flare end to the upper mouth gives a required center distance greater than 3.6678699230. The prescribed distance at the contracted pose is less than 3.1985691386. The strict gap exceeds .4693007844. This particular fixed-center, circular-section repair cannot supply the missing area. The general twelve-component test allows noncircular sections and has distinct hypotheses.

Artifact 15970317556, 2148 bytes, SHA-256 `dd188a71636a25336cceb978507765760bceb8f423ddaa4ef92aac963ff18135`. Numerical dual selection and independently outward bounds are both retained. No previous pose search or boundary-value integration was rerun.
