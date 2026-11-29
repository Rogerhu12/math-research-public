# R888. A displaced oval cylinder with a global normal tube and a marked cap whose two axial paths have nearly equal length

## 1. One physical input

All displayed decimal geometry constants are exact rationals. Set
\[
 a=.36,\quad b=.34,\quad d=.42,\quad e=.006,\quad c=.36,\quad r=.105,\quad
 h=.735,\quad T=.44,\quad \epsilon=.0001,\quad \ell=.001,\quad B_*=.06 .
\]
Write \(n_\theta=(\cos\theta,\sin\theta)\), \(v_\theta=(-\sin\theta,\cos\theta)\). The central solid has height \([-h,h]\) and strictly convex horizontal support
\[
 h_0(\theta)=(a^2\cos^2\theta+b^2\sin^2\theta)^{1/2}
                 +d\cos\theta+e(\cos3\theta-\cos\theta).
\]
The centre of the stationary circular filling is the origin in these same horizontal coordinates. The upper half above the cylinder has base height \(h+t\), \(0\le t\le T\). Take \(g(0)=g'(0)=0\), \(g''=2S_5(t/\epsilon)\) up to \(\epsilon\), \(g''=2\) afterwards, \(S_5(x)=10x^3-15x^4+6x^5\), \(f=g/g(T)\). At \(t\ge\epsilon\), \(g=t^2-\epsilon t+2\epsilon^2/7\). Set \(v=\max(0,(t-T+\ell)/\ell)\) and
\[
 B(t)=B_*v^3[1-(1-v)^{1/3}],\qquad
 H(t,\theta)=(1-f)h_0(\theta)+fc-B(t).
\]
The point at angle \(\theta\) is \(p=(Hn_\theta+H_\theta v_\theta,h+t)\). Fill its top horizontal circle with the complete disk of radius \(c-B_*=.30\). Reflect below the cylinder to close the base solid \(K\). The unmarked physical shell is the boundary of \(K+\overline B_r\). Attach the four fixed, disjoint logarithmic height markings of R885 §3 within horizontal radius .020 on the two end disks, with three upper noncollinear centres and one lower centre. Use the explicit radial cutoff and amplitude \(10^{-8}\) of the R885 world evaluator. All phases keep these two marked disks fixed point by point.

The plane radius of curvature of the base cross-section is
\[
 H+H_{\theta\theta}=(1-f)\left({a^2b^2\over (a^2\cos^2\theta+b^2\sin^2\theta)^{3/2}}-8e\cos3\theta\right)+fc-B
 \ \ge \min(b^2/a-8e,c)-B_* > .21 .
\]
This supplies real strictly convex sections and strictly increasing boundary orientation. For the central offset oval \(\Gamma\), add \(r\) to the initial support and its curvature radius. Its period-\(2\pi\) material mark, anchored at \(\theta=0\), is
\[
 D_0={|\Gamma|\over2\pi},\qquad
 D_0\phi(\theta)=L_{\rm ellipse}(\theta)+r\theta-(8e/3)\sin3\theta .
\]
Here \(L_{\rm ellipse}\) is the exact ordinary ellipse arclength from normal angle zero, continued with its true period. The \(\cos3\theta\) component of \(h_0(\theta)-h_0(\theta+\pi)\) prevents central symmetry about *any* horizontal point. A change of centre adds only a first harmonic to the support difference. The true input has both a second and a third angular variation. Its two opposite material marks at horizontal normals \(+e_x,-e_x\) differ by precisely \(\pi\). The boundary points there have zero second Cartesian coordinate.

## 2. The offset is a closed embedded surface with a two-sided tube

The product defining the trim is nonnegative, nondecreasing and convex on the last interval: both factors and their first two derivatives are nonnegative there. At its starting end the product vanishes through order three. One has \(g(T)\ge T^2-\epsilon T\), \(-.092\le h_0\le .78\). For the latter upper bound, if \(\cos\theta\ge0\) the harmonic change \(e(\cos3\theta-\cos\theta)=-4e\sin^2\theta\cos\theta\) is nonpositive; on the other half-circle \(h_0\le a+2e<.78\). Therefore
\[
 H_{tt}\le {2(.36+.092)\over .44^2-.0001(.44)}<4.68=M .
\]
This one-sided estimate extends at the initial joins to both halves and the middle cylinder, on which the support is constant in height. At the terminal join write \(y=(1-v)^{1/3}\). The true base height is \(h+T-\ell y^3\), while the support is \(.30+.06y+O(y^3)\), with angular part \(O(y^3)\) and bounded corresponding angular derivatives. The final filled disk is a regular \(C^2\) join in horizontal coordinates, including its zero height gradient and Hessian. At the equator \(f=O(t^5)\) matches the complete cylindrical jet. Thus the section construction gives a compact solid with a regular \(C^2\) boundary.

For a regular lateral point the outward unit normal is \((n_\theta,-H_t)/(1+H_t^2)^{1/2}\). Test it against any point in the solid using the support of that point's *own* horizontal section at this same \(\theta\). Taylor's one-sided inequality along the entire real height interval gives
\[
 N_p\cdot(q-p)\le \tfrac12M|z_q-z_p|^2\le\tfrac12M|q-p|^2 .
\]
If the numerator of the geometric support comparison is negative this conclusion holds directly. At the top and bottom planes the same bound follows from their supporting heights and passage to the rim. Any point exterior to \(K\) at distance less than \(1/M\) has a unique nearest point: competing points in the last display give the strict quadratic lower bound with factor \(1-M\,{\rm dist}(x,K)\). Each outward normal segment of length smaller than \(1/M\) realizes its indicated distance by the same strict bound. Consequently the offset boundary is exactly \(p+rN_p\), with the correct unit normal. It has inner rolling radius \(r\), by the radius-\(r\) ball centred at \(p\), and exterior rolling radius at least \(1/M-r>r\). The normal graph differential is nonsingular, and the transported normal is \(C^1\) in regular graph coordinates, so the physical shell is \(C^2\). This proves unmarked reach at least .105 globally. The raw base normal-angle parametrization of a general \(C^2\) offset need not itself provide its \(C^2\) chart.

Specifically at the round physical top, \(H_t\to-\infty\). In the true terminal variable \(y\) the physical horizontal radius is
\[
 .30+.06y+(3\ell r/.06)y^2+O(y^3),\qquad
 Z=h+T+r-\ell y^3+O(y^4).
\]
The tangential horizontal component is \(O(y^3)\) and the first radial coefficient is positive. The horizontal polar inverse is regular there. In these physical coordinates the full joining two-jet is planar and the marked angle is the true world polar angle. One can interpolate the interior angle from the exact equatorial arclength inverse to this hard polar angle, with a \(C^3\) switch, and realize the terminal chart just as in R885. These statements specify both true joins independently of coordinate quadrature.

Put \(Z_*=h+T+r=1.28\). If a nonplanar upper point has \(Z<1.1175\), the vertical separation from every upper mark exceeds \(1.28-.0001-1.1175>.162\). In the remaining band project the point on its own \(n_\theta\). For \(\cos\theta\ge0\), \(h_0\ge b\), since \(\cos\theta(d-4e\sin^2\theta)\ge0\); thus this projection exceeds \(b-B_*=.28\). If \(\cos\theta<0\) and the trim is absent, \(H_t=f'(c-h_0)\ge0\). Thus \(Z\le h+t\), \(t\ge.3825\), and \(d(1-f)<.104\), by the displayed formula for \(g\). The projection is at least \(b-(d+2e)(1-f)>.232\). In the terminal trim \(1-f<.005\), so it still exceeds \(b-B_*-.005(d+2e)>.277\). The horizontal part of the actual parallel normal only increases this supporting coordinate. All such mixed pairs, under every relative rotation, therefore have distance greater than \(2(.081)\). Opposite-end marks are separated by height. On a marked flat filling the graph Hessian has norm below 1 by the R885 bound; the same graph includes all unmarked flat points in its disk. The graph tangent-plane Taylor bound supplies both orders and both signs of the radius-.081 point-pair inequality. Restoring the marks gives a closed embedded shell of reach at least .081 at every phase.

## 3. Complete diameter, grip and displacement

For every base point \(\rho\le.78-.42f\), as follows by maximizing the appropriate section support over the whole circle. With \(C=.42/.44^2\) the square of its spatial norm is bounded by
\[
 (\,.78-Ct^2\,)^2+(.735+t)^2+.00015 .
\]
Indeed the positive error in the radius before squaring is at most \(.42\epsilon/T<.000096\); the base expression stays positive. The derivative of the displayed principal polynomial is \(1.47+(2-3.12C)t+4C^2t^3\), which is positive on the full interval: use \(2.16<C<2.17\) and \(t^3\ge .27t-.054\) to bound it below by \(1.47+(2-3.12\cdot2.17)t+4(2.16)^2(.27t-.054)>0\). At the endpoint the entire square is \(<1.23^2\). The cylinder meets the same radial bound. Hence every unmarked physical point is in the open origin ball of radius \(1.335\). The tiny stationary markings are separately within this ball. The complete reference diameter is strictly below \(2.67\) and the open held disk has diameter .60.

Allow phases \(0\le\alpha\le\pi\). On all active pieces the same material point \((u,\phi)\) maps to \(R_z(\alpha)F(u,\phi-\alpha)\). At each round end rotation cancels the shift pointwise on the fixed disk rim and its full two-jet. The two marked disks are filled by the same stationary material points throughout. This gives a strongly \(C^2\)-continuous family of embedded worlds and gives the same rotational material metric if the remaining Gram equations are solved. On the actual original shell the endpoint images are already macroscopically separated. Take \(p=(.885,0,0)\) on the initial cylinder. In the phase-\(\pi\) cylinder the maximum first coordinate is \(a-d+r=.045\), so its distance from \(p\) is at least .84. In the phase-\(\pi\) upper and lower caps the first coordinate is at most \(c+r=.465\), including the fillings. This is the support of each original base section at \(\theta=\pi\), plus the largest horizontal component of the offset. Also \(Z\ge h\) on the upper cap, since \(H_t\le Mt\) and \(t-rH_t/(1+H_t^2)^{1/2}\ge(1-rM)t\) when \(H_t\ge0\). The cap contribution thus has distance at least \((.42^2+.735^2)^{1/2}>.84\); reflection covers the lower cap. Therefore \(\delta_{\rm hold}\ge.84>.30D\), and \(.081>.03D\) throughout. The same four independent static signatures as R885 give actual noncongruence. A common rigid registration of the unmarked parent nevertheless gives an upper bound .0002 on the marked, rigidly registered endpoint Hausdorff distance. The large lower bound is for unaligned images.

## 4. What is different at the two boundaries

At each of the two true normals \(0,\pi\), the horizontal first angular derivative of every section support vanishes. Both axial curves are in the same vertical plane. In the outward \(n_\theta\) coordinate their respective supports vary with derivatives \(-d f'-B'\), \(+d f'-B'\). Up to the last \(\ell\) their base speeds are identical, despite the macroscopic offset. The signed parallel-curve length change is exactly \(-r[\arctan H']_0^T=+r\pi/2\) on each axis. Its derivative factor is positive by §2. In the remaining interval the 1-Lipschitz speed \(p\mapsto\sqrt{1+p^2}\) bounds their length difference by \(2d\int_{T-\ell}^T f'\le4dT\ell/g(T)<.00383\). These are the actual two axial paths from the hard cylinder to the actual round rim. A path length upper bound need not be the intrinsic distance, and other starting angles and shorter nonaxial paths must be checked separately. In particular none of the R887 bounds on the old R885 world is inherited by this different source.

In the common core-and-collar material clock the noncircular seam gives \(P=e_z,\ T=\Gamma_\phi/D_0,\ N=P\times T\), \(q=0,\ c_\Gamma=D_0/\mathcal R_\Gamma(\theta)>0\) and \(a_\Gamma=0\). The two normals on the preceding axes have different curvatures since their curvature radii differ by \(16e\). There is also a genuine analytic, periodic negative-curvature isometric development of an initial collar for the separate choice \(D(s)=D_0+s^3/100\). To verify the scope of this statement, the positive ellipse root, the displayed curvature radius and its reciprocal extend analytically to a thin complex strip by the real lower bound in §1 and compactness; so does the marked inverse by its positive derivative and periodicity. On a narrower strip the Fourier norms of \(c_\Gamma,c_\Gamma^{-1},\partial_\phi c_\Gamma\) are finite. The R885 §4 analytic evolution with \(B=-D D_{ss}\) then applies about \(c_\Gamma,q=0\); at \(s=0\) the right side is analytic, since \(U=0,\ c_\Gamma>0\). The local Cauchy–Kovalevskaya solution has a positive *uniform* width by compactness of the full initial circle, uniqueness on overlaps and periodicity. The genuine radial frame and position development starts at the actual translated \(\Gamma\), and closes by its periodic Gauss–Codazzi equations and its original position data. Its two-jet at the seam is precisely the cylinder jet. This collar is an available exact boundary input. Its material cannot be silently identified with the material of a full approximate cap. No claim that an exact collar reaches the opposite disk follows.

The first full problem keeps the physical support, plane marks and both joins above. It allows actual 3D deformations and jointly solves all three material Gram coefficients, with independent radial and angular material motion. It must freeze the full radial metric and the entire phase interval before refinement, compare at the same material points on two independent meshes, and check changed geometry through every phase. The undeflected seed's target equalities are unresolved; even close axial path lengths do not imply a uniform boundary distance or a rotational metric. Its strict reach, diameter, pointwise grip and unaligned motion are certified properties of the physical starting shell.
