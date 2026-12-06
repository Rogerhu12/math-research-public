# A lower hemisphere supplies a thick moving curved tube and an intrinsic length comparison

Use the true lower hemisphere of the sphere of radius \(S=1.55\), centered at \(o=(0,.62,0)\). Its material boundary is the horizontal equator and its outward normal is horizontal there. Continue its meridian in arclength \(0\le v\le w=.16\) by
\[
 \theta(v)=v(1-v/w)^2/S,\qquad (r',z')=(-\sin\theta,\cos\theta),\qquad (r(0),z(0))=(S,0).
\]
The tangent and both curvatures at \(v=0\) agree with the sphere. At \(v=w\) the tangent is vertical and \(\theta=\theta'=0\). Write \(b=r(w)\), so \(S-w^2/S<b\le S\). The surface there has the two jets of a straight circular cylinder of radius \(b\).

Let \(C\) start vertically upwards, in a fixed vertical plane with horizontal unit direction \(e\), and let its tangent be \(T=\sin\lambda\,e+\cos\lambda\,e_z\), its planar normal \(n=\cos\lambda\,e-\sin\lambda\,e_z\), and \(f=e_z\times e\). Increase \(\lambda\) from zero to any fixed angle strictly below \(\pi\), with \(0\le\lambda'\le1/R\), \(R>S+1\), and \(\lambda'=\lambda''=0\) at the ends. A straight continuation of any nonnegative length is permitted. At its terminal station the tube, in its own straight arclength \(s\), has \(X_s=T,\ X_{ss}=X_{su}=0\) and \(X_{uu}=-bN\), with
\[
 N=\cos(u-\arg e)n+\sin(u-\arg e)f,\quad X=C+bN .
\]
The center starts at \((0,.62,z(w))\). The displayed angle convention gives exactly the original material bearing at the initial circle. Rigidly rotating this entire assembly by any continuous angle about the vertical line through \(o\) preserves its marked metric. The lower spherical image and its marked bottom pole remain fixed. Cross comparisons must use the actual rotation at the same time as the upper disk.

## Both normal balls over the whole lower assembly

In the tube the principal curvature magnitudes are \(1/b\) and \(|\lambda'\cos(u-\arg e)/(1-b\lambda'\cos(u-\arg e))|\). They are bounded by \(\max(1/b,1/(R-b))<1\). The shoulder has magnitude bounds \(1/b\) and \(1/S\), since \(\theta'=(1-v/w)(1-3v/w)/S\).

There is a global argument for the nonlocal part. Extend the terminal tube straight forever. In the bending plane consider \(C(s)+a n(s)\) for every \(|a|\le S+1\), allowing the axis to begin with the entire backwards vertical half-line. For two stations with turning difference \(\Delta\in(0,\pi)\), project their axis displacement onto the tangent at the midpoint angle. Its projection is at least
\[
 R\int_{\lambda_1}^{\lambda_2}\cos(\lambda-(\lambda_1+\lambda_2)/2)\,d\lambda
       =2R\sin(\Delta/2).
\]
The normal shifts can cancel at most \(2(S+1)\sin(\Delta/2)\). Equal tangent angles give a strictly positive axial projection along any nonempty straight interval. The complete normal strips at distinct stations are therefore disjoint. Restoring the independent \(f\) coordinate gives the same property for the three-dimensional tube. It also separates the bent tube from the backwards vertical cylinder of radius \(S+1\).

Normal translates of the lower sphere and short shoulder up to distance one all have height at most \(z(w)\) and horizontal radius at most \(S+1\). On the shoulder \((z+d\sin\theta)'=(1+d\theta')\cos\theta>0\) for \(|d|\le1\). Their own meridian normal chart has no crossing. For two stations with tangent angles \(\theta_1,\theta_2\), project the intervening tangent onto its angular bisector. Along this subarc the cosine of the angle from the bisector is positive. For two stations of the hemisphere this follows from monotonicity; in the shoulder \(0\le\theta\le w/S\), and on a mixed subarc the hemispherical angles between \(\theta_1\ge-\pi/2\) and zero, together with the short positive angles up to \(w/S\), are all within \(\pi/2\) of that bisector. Since \(|\theta'|\le1/S\), the projected displacement is at least \(2S\sin(|\theta_2-\theta_1|/2)\). Two unit normal shifts cannot cancel it. At equal tangent angles the projection is again strictly positive. The radii of the normal parallels off the pole stay positive. At the pole the original smooth spherical formula applies.

Consequently the full open normal strip of radius one is injective on this proper continued surface. Any nearest point in that strip exists and its displacement is perpendicular, which gives uniqueness. This proves both ordered unit-ball conditions for every pair on the retained lower assembly, including points across the two seams. It gives a property of this lower part independently of any joining surface or upper patch.

## A length bound carried by actual material

In the curved tube the metric in its material coordinates is
\[
       (1-b\lambda'\cos(u-\arg e))^2\,ds^2+b^2\,du^2 .
\]
The map preserving \(u\) and replacing axial arclength by \(Z(s)=\int(1-b|\lambda'|)\,ds\) decreases distances to those on a straight cylinder of radius \(b\). In the shoulder the same map advances the cylinder height at unit speed, since \(r(v)\ge b\). On the hemisphere let \(\theta_*=-\arccos(b/S)\). Keep the true lower spherical cap up to this latitude and map the rest of the hemisphere to the cylinder, again at unit meridian speed and identical azimuth. These prescriptions agree on their boundary circles and give a single 1-Lipschitz map for the intrinsic path metrics.

For example, take a terminal port point with angular label \(u\) and comparison-cylinder height \(Z_e\) above the latitude \(\theta_*\). For any lower material point \(Q\) in the retained spherical portion a certified lower bound for the path length on the complete lower piece is
\[
 \min_{\alpha\in\mathbb S^1}
 \sqrt{Z_e^2+b^2\,\operatorname{dist}_{\mathbb S^1}(u,\alpha)^2}
    + S\arccos(N_*(\alpha)\mathbin{\cdot}N_Q).
\]
Before the first crossing of the latitude, the projected curve is on the circular cylinder. Afterwards, collapsing any further cylinder visits onto the boundary latitude is 1-Lipschitz to the round sphere. This proves the inequality even for paths that cross the latitude more than once. For a path from an upper mark to a lower mark on a closed joining surface, use its **last** entry into the full lower piece to apply this bound. The remaining initial portion costs at least the Euclidean distance from the upper mark to that actual port point. The whole marked lower domain can move by a different rigid pose at every time without changing this intrinsic contribution.