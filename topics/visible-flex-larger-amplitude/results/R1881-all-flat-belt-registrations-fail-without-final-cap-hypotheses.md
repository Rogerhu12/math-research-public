# R1881 All registrations of the moving flat belt fail for the initial common-area tower, with no terminal cap hypotheses

## Statement

Keep only the initial R1865 shape, with sufficiently small smoothing as specified below, and the two poses of the flat belt. In particular
\[
 d=6.855,\qquad w=1.015,\qquad k_{\rm initial}=-.7,\qquad k_{\rm final}=1 .
\]
There is no exact common metric with final reach at least \(r=D_0/10\), even allowing **every** material isometry of the belt between its two poses. The final polar disks, poles and free annuli can all be discarded and redesigned. The proof uses no final symmetry assumption off the belt.

Use initial coordinates on the material belt. Its isometry onto the final belt is
\((X,Y)\mapsto(\pm X+\omega,\pm Y)\), with \(X\bmod 4d\), by the intrinsic distances to the two boundary components and unit speed on parallels. By the final J symmetry of the belt alone, interchange of the mouths can be absorbed into the sign-preserving Y case with another shift. Reflection also allows the positive sign for X. The comparison paths below are specified on the actual initial shape. Their preimages work under any material registration of the initial free surface consistent with that belt.

We have \(.99<r\le1\). Indeed \(A>3.70,\ B>1.442\) at the initial phase in R1865, so
\(D_0>D(P)+1.97\ge2\sqrt{A^2+B^2}+1.97>9.90\).
The upper bound follows from the final hard cylinder of unit curvature.

For a regular initial \(C^{1,1}\) path of length L and intrinsic geodesic curvature \(k_g\), suppose the final chord has length \(D>2\pi r\) and both directed final tangent angles to that chord are at least \(\beta\in[0,\pi]\). R1869 gives
\[
 L+\int k_g^2\,ds\ \ge\ D+2r(\beta-\sin\beta).               \tag{1}
\]
Indeed the final unit tangent has spherical speed bounded a.e. by \(\sqrt{1/r^2+k_g^2}\), using invariance of the tangential acceleration under the common metric. On either end interval of length \(r\beta\), let p be the integral of the excess of this bound over \(1/r\). The projection loss on the interval is at least \(r(a-\sin a)\) with \(a=(\beta-p)_+\), since the angle at distance s from that end is at least \((a-s/r)_+\). The intervals fit by chord length. The function \(a-\sin a\) is 2-Lipschitz, and \(2r(\sqrt{1/r^2+k_g^2}-1/r)\le r^2 k_g^2\le k_g^2\). This proves (1) including the stated regularity.

Put \(\delta=\operatorname{dist}(\omega,d+2d\mathbb Z)\in[0,d]\). This is the final displacement of the initial short pair \(X=d,3d\) from high panel centres, and of the initial long pair \(X=0,2d\) from low panel centres. All paths use \(Y=w\) at both ends. Opposite labels at separation \(2d\) have opposite horizontal coordinates and equal height.

## Small shifts from the low panel for the long pair

If \(\delta\le.90\), the last comparison of R1877 applies directly. The initial long mirror has length below 12.8 and \(k_g=0\). On the final belt the horizontal radii exceed 4.386, and the two tangent angles exceed 2.66. Thus (1) requires length greater than \(2(4.386)+1.98(2.66-.47)>13\). This step only uses the long path. The argument of R1877 involving the final pole is unnecessary once the other ranges of shifts are dealt with.

## Intermediate shifts and two displaced ends of the long path

Suppose \(.90\le\delta\le2\). We will move both ends of the initial long path by a common signed amount in X, with magnitude \(a\in[1.399,1.400]\). Choose the sign to reduce the final displacement to \(e=|\delta-a|\le.601\). We first construct the path on the actual initial shape before the last smoothing and area correction.

### The product region

Here x is the long horizontal coordinate and y the short one in R1865. Take x positive at the first long mouth. Before changing the shoulder radii or adding the tower, the convex unit parallel body is an exact product in \(|y|\le1.42\). In fact the convex centre body K has this property. As generators we can take the enlarged turn centres and rectangle vertices, since panel centres are interpolates. By the segment estimate of R1861, every turn centre lies within .0004 of an ideal edge in a fixed quadrant with both horizontal coordinates of magnitude at least B. The generators therefore all satisfy \(|y|>1.42\), also for the modified rectangles. Reflection supplies their opposite y values at equal x and z. Every point of the xz projection thus has all lifts \(|y|\le1.42\) in K, by convexity. The same is true after adding the unit ball, since the projected disk can be added at constant y.

Write \(L_c\) for the half-length of the upper long section of the convex unit parallel body, from the top centre to the mouth. The centre-path computation in R1877 gives
\[
 6.046<L_c<6.066 .
\]
For the lower bound the centre displacement in x exceeds 3.700 and the normal turn exceeds 2.346. There is a flat portion from the top centre to \(x=A'\), where \(3.70<A'<3.71\). The rest of the section up to the mouth stays at \(x\ge A'\) by the monotone normal turn and the final x coordinate above 4.4.

Leave the middle of the new long path on its actual mirror, across the tower and out to \(x=1.90\) on either side in absolute value. The footprint radius is below 1.889 by R1873. From there to the mouth use arclength \(\sigma\) of the original section with
\[
 0\le\sigma\le\ell=L_c-1.90,\qquad \ell>4.14 .
\]
In the product use the lateral displacement
\[
 y=\pm a(3v^2-2v^3),\qquad v=\sigma/\ell .
\]
The two signs are opposite physically by the horizontal half turn. They give the same signed shift in material X because both ends lie on planar panels, where X runs along the transverse coordinate with unit speed. The half-width there is \(d/2-S/c-.7w>1.44\). Both end derivatives of the displacement vanish. Thus the path joins tangentially to the mirror and retains the required tangents \(\partial_Y,-\partial_Y\) at its mouths.

This whole displaced portion belongs to the unchanged product even after (1) and (2) of R1865. For \(1.90\le |x|\le2.70\) the displacement is below \(4.2(.80/4.14)^2<.16\), while the new shoulder starts beyond \(|y|=.255\) by R1873. For \(2.70\le |x|\le A'\) the displacement is below \(4.2(1.81/4.14)^2<.81\). In this range (2) gives \(u(x)\le(A'-|x|)/(2t)\), so the changed shoulder starts at
\[
 B'-tu^2>1.442-.421(1.01/.84)^2>.83 .
\]
Beyond this segment \(u=0\). The central tower is absent from every displaced portion.

### Length and geodesic curvature

The product metric is \(d\sigma^2+dy^2\). On one displaced portion the length excess over the original section and the bending integral satisfy
\[
 \Delta L\le\tfrac12\int y'^2\,d\sigma=\frac{3a^2}{5\ell},
 \qquad
 \int k_g^2\,ds=\int\frac{y''^2}{(1+y'^2)^{5/2}}\,d\sigma
 \le\frac{12a^2}{\ell^3}.
\]
These formulas hold a.e. directly by tangential projection on the extruded \(C^{1,1}\) section. The unchanged middle follows the mirror and adds no geodesic curvature. By R1877 the tower and central disk add less than \(.288+.001\) in length per half. Consequently
\[
 L+\int k_g^2\,ds
 <2\left(6.066+.288+.001+\frac{3(1.4)^2}{5(4.14)}
             +\frac{12(1.4)^2}{4.14^3}\right)<13.95.       \tag{2}
\]

### Taking the actual smooth initial surface

Use smooth zonal approximate identities in the radial averaging of R1865, with the usual bounded rescaled kernel on shrinking caps. Lift the constructed paths to the smooth surface by retaining their radial directions. The spatial radial Hessians have a uniform bound and converge at almost every direction to the original Hessian. This follows by differentiating the rotational averages weakly, transporting the Hessians by rotations approaching identity and using the Lebesgue point property. The smooth cutoff transitions have convergence through order two. The small area correction also tends to zero through order two, including in radial coordinates by positive support.

For either displaced half the map from \((\sigma,a)\) to radial directions is locally bi-Lipschitz in its interior. Indeed \(3v^2-2v^3>0\) there, and radial projection of the product surface is regular by positive support. Thus for almost every a the Hessians converge along almost every point of the curve, simultaneously for both halves and both signs. Fix one such a. Along each lifted path the speeds converge uniformly and are bounded away from zero, the accelerations are bounded and converge a.e., and the normals converge uniformly. Dominated convergence then controls the integral of squared geodesic curvature. The central section remains an actual mirror with \(k_g=0\), and the radial lift preserves the tangential joins. The hard mouth data are retained exactly. We can therefore impose the single additional smallness condition
\[
 L+\int k_g^2\,ds<13.99
\]
on both choices of sign. This is compatible with the other smoothing requirements.

### The final turns force a greater cost

Use the final low panel and adjoining turn coordinates from R1877. At displacement \(0\le e\le.601\), either the position is on the panel \((x_f,y_f)=(4.4425,e)\) with \(E=F_Y=(1,0,0)\), or the turn variable is \((e-2.4125)/\sqrt2\). In the turn the profile angle is below \(-1.280\), including its .0001 smoothing, so \(-\sin\varphi>.957\). The derivative identities in R1877 give
\[
 x_f\ge4.4425-.0215(.601)>4.429,\qquad
 |y_f|\le.601,\qquad E_x\ge.9785,\quad |E_y|\le.0215 .
\]
The outward radial component exceeds
\[
 \frac{.9785-.0215(.136)}{\sqrt{1+.136^2}}>.966
\]
because \(|y_f|/x_f<.136\). The directed endpoint angles to the chord both exceed 2.88. Since \(\sin(2.88)<.26\), (1) requires a value above
\(2(4.429)+1.98(2.88-.26)>14.04\), contradicting (2) with the allowed smoothing error.

## Large displacements from the high panel for the short pair

For \(2\le\delta\le d-1.70\) displace both initial short labels \(X=d,3d\) by a common signed 1.70 to make the final offset from high centres equal to \(\delta+1.70\). For \(d-1.70\le\delta\le d\) keep the original short pair. The final offset from the high centres is now in \([3.70,d]\). We need only a length comparison.

### An oblique initial crossing

Write \(x_i\) for the short mouth radius. For the displaced pair the two initial horizontal coordinates in the long and short convention are opposite vectors with component magnitudes \(1.70,x_i\), where \(2.9956<x_i<2.997\). The initial high panel has half-width \(d/2-S/c+.7w>2.86\). Use the upper graph above the straight projected segment joining these points.

It has exactly the foundation and tower profiles of R1865 along this line up to the tiny central graph. Indeed \(X_0=A'-(9/4)tU>2.00\), so the changed foundation is independent of the long coordinate here. The final sloping plane continues to the panel across this width by the face interpolation in R1865 and the actual panel itself. By R1873 the tower has no shaft.

Let \(y\ge0\) be the absolute short coordinate on a half, and let \(G(y)\) be the inward slope magnitude of its foundation. Set
\(m=1.70/x_i<.568,\ c_*=(1+m^2)^{-1/2}<.871\).
The foundation half-length at zero tilt is below 3.32 by R1873. Its increase due to the tilt is
\[
 \int_0^{x_i}\left(\sqrt{1+G^2+m^2}-\sqrt{1+G^2}\right)dy
 \le\frac{m^2}{1+\sqrt{1+m^2q^2}}\int_0^{x_i}\frac{dy}{\sqrt{1+G^2}},
 \qquad q=.7 .
\]
Here \(1/\sqrt{1+G^2}\ge q\). The circular portion of radius \(\rho>3.8\) has \(dy=\rho\cos\alpha\,d\alpha\) and \(G=\tan\alpha\) up to \(\theta=\arccos q\). Thus
\[
 \int_0^{x_i}\frac{dy}{\sqrt{1+G^2}}
 \le x_i-\rho\left(h-\frac{\theta+qh}{2}\right)
 <2.997-3.8(.65\cdot.714-.398)<2.75 .
\]
The upper bound ignores a further saving on the last plane. The factor involving m increases with m, so the half-length increase is below .429.

Now let b denote horizontal distance from the origin along this line. The inward slope of the foundation in b is \(P=c_* G(c_* b)\). Write F for the radial inward slope of the added tower. For \(0\le b\le R<1.889\) we have
\[
 P\le .871\,\frac{\mu}{\sqrt{1-\mu^2}},\qquad
 \mu=(.871 b-.255)_+/3.8,\qquad P\le.183 b .
\]
Indeed \(y_0>.255\), and the first bound is convex in b and vanishes at zero. Its secant on \([0,1.889]\) gives the second bound.

Write \(\langle\cdot\rangle_F\) for averaging with weight \(F\,db\) of mass
\(H=2.399(1-\sqrt{1-S_*^2})<.922\).
The half-length increment from the tower is at most
\[
 \begin{split}
 \int_0^R F\int_0^1\psi(P+vF)\,dv\,db
 &\le H\psi\big(\langle P\rangle_F+\langle F\rangle_F/2\big),\\
 \psi(z)&=\frac{z}{\sqrt{1+z^2}} .
 \end{split}
\]
This follows by integrating the derivative of the speed and using concavity on nonnegative arguments. On the two arcs at the same \(s\in[0,S_*]\), the radii are
\(.004+1.365s,\ R-1.034s\), with \(F=s/\sqrt{1-s^2}\) and weights proportional to 1.365 and 1.034. Their weighted mean radius is
\[
 .004+1.034 S_*+(1.365-1.034)s\le.004+1.365 S_*<1.079 .
\]
Therefore \(\langle P\rangle_F<.198\). Also
\[
 \langle F\rangle_F
 =\frac{\operatorname{artanh} S_*-S_*}{1-\sqrt{1-S_*^2}}<.73 .
\]
The ratio increases as a weighted mean of the increasing slope. At .787 the numerator is below \(1.065-.787\), by expanding \(\exp(2.13)\) through degree ten to bound it below by more than \(1.787/.213\). The denominator is above .382.

We obtain \(\psi(.198+.365)<.493\) and a half-increment below .455. Including the tiny central graph and sufficiently small smoothing, the full oblique path has length below
\[
 2(3.32+.429+.455)+.010=8.418<8.42 .
\]
Here it suffices to lift the path radially and use uniform \(C^1\) convergence. The unshifted short path already has length below 7.67.

### Final chord

Write X for the final distance from the high centre in \([3.70,d]\), using reflections and the half turn. The low panel has horizontal radius at least 4.4425. In the intervening turn the exact R1777 variables are
\[
 -.526<u=(X-4.4425)/\sqrt2\le\pi/2+.0001,\qquad
 v=u+\sqrt2(1.015)>u+1.435 .
\]
At this phase the diagonal and ruling directions are horizontal and orthogonal. The diagonal component exceeds \(3.275+\cos u\). Indeed \(d/\sqrt2-S>3.2752\) and the profile contribution is at least \(\cos u-.0001\). For the latter inequality integrate the true sine of the angle from \(|u|\) to S, using the unchanged circular portion through \(\pi/2-.0001\) and the nonnegative terminal part. Hence the horizontal radius squared is above
\[
 (3.275+\cos u)^2+(u+1.435)^2 .
\]
For negative u this exceeds \((3.275+.864)^2+.909^2>4.23^2\). For nonnegative u use \(\cos u\ge1-.637u\), first by concavity to \(\pi/2\) and then directly over the last .0001. The sum is at least
\[
 \frac{(4.275+.637(1.435))^2}{1+.637^2}>4.23^2 .
\]
Thus the chord exceeds 8.46, longer than either initial path. This finishes the last interval of shifts.

All trigonometric roundings can use the sine and cosine polynomials through degrees 15 and 16 with first omitted term bounds. The finitely many strict smoothing requirements can be imposed together. The proof does not infer control of the bending integral from mere \(C^1\) proximity of arbitrary perturbations. It uses the specific radial averaging in the construction. A genuinely different initial metric, or a moving belt that does not identify the full initial and final flat annuli, remains open.
