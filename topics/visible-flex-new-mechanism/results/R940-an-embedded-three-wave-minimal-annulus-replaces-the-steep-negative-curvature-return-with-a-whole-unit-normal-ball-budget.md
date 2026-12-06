# An embedded three-wave minimal annulus replaces the steep negative-curvature return with a whole unit normal-ball budget

There is a full nonaxisymmetric annulus, defined at every longitude, which changes the intrinsic radial speed from .01 to \(\sqrt{1-.004^2}\) within a physical circumference-radius ratio below \(1.05\). All its ordered pairs satisfy both open supporting-ball inequalities at radius one. This supplies a new **choice of radial metric and actual position on the negative-curvature return** of the [long two-mode construction](R940-two-adjacent-angular-modes-on-one-long-physical-meridian-between-two-genuine-flat-end-collars.md). The surface of revolution realizing the earlier return has a principal curvature above six. The new middle piece has different metric data. Its two boundary positions and frames still require genuine spatial connections.

## Actual surface and radial metric

Let \(z=\rho e^{iu}\), \(0<\rho<\infty\). In horizontal complex notation set
\[
 X_h=-\frac{c}{2}\left(\frac1{\bar z}+\frac{z^7}{7}\right),\qquad
 X_3=\frac c3\operatorname{Re}z^3,\qquad c>0.
\]
These explicit functions are the real primitives of the Weierstrass forms with Gauss map \(z^4\) and base differential \(c z^{-2}dz\). All primitives are single-valued. Direct differentiation gives \(I=R^2((d\log\rho)^2+du^2)\), where
\[
 R=\tfrac c2(\rho^{-1}+\rho^7),\qquad
 ds=R\,d\log\rho,\qquad p=R_s=\frac{7t-1}{1+t},\quad t=\rho^8 .
\]
In particular \(dp/d\log\rho=J(p)=(p+1)(7-p)\). The unit normal has horizontal part \(2z^4/(1+t)\) and vertical part \((t-1)/(1+t)\). Differentiating it shows that the two actual principal curvatures are \(\pm\sqrt{J(p)}/R\). The ratio of radii is
\[
 \frac{R(p_2)}{R(p_1)}
  =\left(\frac{1+p_1}{1+p_2}\right)^{1/8}
   \left(\frac{7-p_1}{7-p_2}\right)^{7/8}.
\]
Take \(p_1=.01,\ p_2=\sqrt{1-.004^2}\) and \(R(p_1)=3.4485\). This radius fixes one positive scale \(c\). Then \(3.60<R(p_2)<3.63\), so the whole return lies below the outer opening radius \(3.65\).

The negative-curvature region has a physical three-wave vertical displacement. Its latitude at \(p\) oscillates in height with amplitude \(2R\sqrt t/[3(1+t)]\). The principal-curvature bound also extends outside the proposed annulus. On the complete immersed domain \(\mathbb C^*\),
\[
 \frac{d}{dp}\log\frac{J(p)}{R^2}=\frac{6-4p}{J(p)}.
\]
The maximum occurs at \(p=3/2\). Substitution in the radius formula gives \(\sqrt{55/4}/R(3/2)<.99\). Both ends have infinite intrinsic radial length since \(R\) grows like \(c/(2\rho)\) near zero and \(c\rho^7/2\) near infinity.

## Every pair and both signs

For the closed subannulus \(p\in[p_1,p_2]\) the horizontal projection is injective. In \(q=1/\bar z\) it is \(-c(q+\bar q^{-7}/7)/2\). For any two points,
\[
 |\bar q_1^{-7}-\bar q_2^{-7}|\le 7\,|\Delta q|\min(|q_1|,|q_2|)^{-8}
 \le(7/3)|\Delta q|.
\]
This follows by factoring the difference of seventh powers of \(1/\bar q\); its validity is independent of convexity of the annulus. Thus the horizontal map has a global inverse on its image and the physical annulus is embedded.

Let \(\Delta u\) be the shortest angular difference. If \(|\Delta u|\ge.91\), set \(A=c/(2\rho_{\max})=R(p_2)/(1+t_{\max})>2.58\). The first Fourier term of the horizontal chord has size at least \(2A\sin(|\Delta u|/2)\); the difference of the seventh Fourier terms has size at most \(2At_{\max}/7<2A/21\). Therefore \(|\Delta X|\ge 2A[\sin(.455)-1/21]>2.02\). Either unit normal-ball center is then at distance strictly greater than one from the other point.

For \(|\Delta u|<.91\), use a path which advances linearly in both \((s,u)\). Its length is bounded by \(\sqrt{(3.65/7)^2+(3.65\cdot.91)^2}<3.364\), since \(ds=R\,dp/J(p)\) and \(J\ge7\) here. The whole complete immersed domain, with its nonsingular metric, admits a minimizing geodesic between the two material points. It has length no greater than this path, even if it leaves the subannulus. Its Euclidean acceleration is bounded by \(B=.99\) on the entire domain. For \(r=1\), the [short-geodesic ordered-ball bound](R939-the-circulation-of-a-prescribed-isometric-position-form-measures-its-uniform-distance-from-one-physical-primitive-on-both-hard-caps.md) has threshold
\[
 L_*=[2\pi-2\arcsin(Br)]/B>3.45 .
\]
To see why it applies to an immersed extension, fix a signed unit normal center \(C\) at the first point. For \(f=(|\gamma-C|^2-r^2)/2\) one has \(f(0)=f'(0)=0\) and \(f''+B^2f\ge(1-B^2r^2)/2>0\). The sine Green kernel gives \(f>0\) up to length \(\pi/B\). From \(\pi/B\) to \(L_*\) the chord projected on the midpoint tangent is at least \(2\sin(BL/2)/B\ge2r\). Our strict path-length bound is below \(L_*\). This proves the two signed-ball inequalities for every ordered pair of distinct points in the proposed annulus. No supporting-ball or nearest-point assertion about the rest of the complete minimal immersion is needed. These pair tests and the principal-curvature bound refer to the surface normals, including at the cut edges. Pairs involving other physical pieces remain to be checked.

## The two metric transition regions

Take the new virtual rise radius \(2.32\), rise width \(1.073\), plateau width \(.054\), plateau radial speed .01 and smoothing fraction .03 as in the earlier construction. The end of the plateau is \(b=3.447\). Write \(\ell=.003\), \(R_-=R(p_1)=b+\ell/2\), and \(R_+=R(p_2)\). The prescribed radial metric has \(g=ds^2+r(s)^2du^2\), \(dr/ds=p\). To match the plateau and the final logarithmic fade without jumps in the metric curvature, let \(p(r)\) be the inverse of the increasing \(R(p)\) above evaluated at \(\xi(r)\):
* on \(b\le r\le b+\ell\), use \(\xi=b+\ell/2+\ell(t^3-t^4/2)\), \(t=(r-b)/\ell\);
* on \(b+\ell\le r\le R_+-\ell/2\), take \(\xi=r\);
* from \(R_+-\ell/2\) to \(R_++\ell/2\), use \(\xi=R_+-\ell/2+\ell(t-t^3+t^4/2)\), with \(t\) running from zero to one.

Then \(0\le\xi'\le1\), the first boundary has \(p=p_1,\ p'=0\) and the last has \(p=p_2,\ p'=0\). On the open middle region the explicit spatial minimal patch has precisely the prescribed radial metric. The two end slivers prescribe only metric data with \(K=-J(p)\xi'/(r\xi)\); they do not yet describe surrounding spatial patches that meet the edge positions and the second fundamental form of the minimal surface. A .012 log fade to the original accumulating tail still leaves an actual flat outer collar. For the scalar transfer one may use \(p\) on the exact sliver-free part and \(\log w=\tfrac12\log(1-p^2)-\log p\). All actual six spatial jets of the middle piece are available by differentiating the displayed Laurent powers.

The surface's sectional second fundamental form in the angular direction changes sign six times on every circle. In particular, specifying the two true circular frame traces and invoking one uniform noncharacteristic Cauchy solve would leave real exceptional azimuths. The two radial metric slivers, a genuine spatial continuation to both hard openings, the global tube across pieces and the macroscopic moving closed family require additional work. This complete annular result costs no small-flapping or large-cover limiting argument.

## A flat outer opening rules out retaining the far edge of this entire positive branch

This obstruction concerns the *complete* positive-\(p\) return in this result. It applies after arbitrary common rigid repositioning of the patch, independent of the material angle on the outer circle. At one latitude write \(A=c/(2\rho), B=A\rho^8/7, C=c\rho^3/3\). Its full uniform-angle centroid is zero. Orthogonality of modes \(1,7,3\) gives the centered covariance
\[
 \operatorname{diag}((A^2+B^2)/2,\ (A^2+B^2)/2,\ C^2/2).
\]
Thus its maximum distance to any affine plane is at least \(\min(\sqrt{A^2+B^2},C)/\sqrt2\). On the actual farther retained boundary \(r_2=R_+-\ell/2\) one has \(r_2>3.60,\ p(r_2)>.98\). For the latter inequality, the explicit radius formula gives \(R(p_2)-R(.98)>.004\), while \(\ell/2=.0015\). Here \(C/r_2=\sqrt{J(p)}/12\), and \(A/r_2=1/(1+t)\ge3/4\). The required distance to a plane is consequently greater than .70. A reparameterization cannot change the fact that this entire compact rim is present.

Suppose a closed completion of reach at least one induces some exact radial metric \(ds^2+r(s)^2du^2\) whose final radius is monotone increasing to the flat hard opening \(r=b_h=3.65\), with \(r_s(b_h)=1\). The actual Gauss equation forces \(|K|\le1\). Since \((r_s^2)_{r^2}=-K\), every such clock satisfies \(r_s^2(r)\ge1-(b_h^2-r^2)>.637\) on the remaining interval. The distance along *each* material meridian from \(r_2\) to the planar hard opening is then smaller than .063. This contradicts the preceding .70 lower bound. This also rules out transferring the proposed metric slivers to a solution by merely changing their clocks within that whole monotone exact class. For the specific prescribed clock the discrepancy is stable under a sufficiently small relative metric tolerance and small uniform physical motions of the two boundary sets, since the constructed radial paths and the two separated numerical bounds persist. A finite-tolerance statement for an independently unknown radial clock would require its own curvature or length control.

The following search therefore changes both the retained part and the physical input. The reversed order-six branch in [the confined-geodesic bound](R940-near-pair-normal-ball-certificates-on-one-sided-radial-minimal-annuli-only-use-curvature-up-to-the-actual-outer-cut.md) approaches its planar end on increasing physical radius. Its outer opening radius, the relative rigid pose of the annulus, its two physical cuts, and the whole placement with the existing transverse endcap are tested together. No numerical completion of the excluded far edge was launched.
