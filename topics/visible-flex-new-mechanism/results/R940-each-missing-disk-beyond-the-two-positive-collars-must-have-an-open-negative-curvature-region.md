# Each missing disk beyond the two positive collars must have an open negative-curvature region

**Proved.** Take the [actual moving annulus](R940-a-moving-entire-annulus-crosses-two-parabolic-circles-and-turns-into-positive-curvature-on-one-exact-metric.md) at times $0$ and any $t\in[.99,.995]$. Suppose its two boundary curves are filled by two $C^2$ disks giving closed embeddings on one exact metric, of initial diameter at most $2.84$, with principal curvature magnitudes bounded by $1/.27$ at both times. Then **each** disk has $K<0$ on a nonempty open set. The cap metric can be nonradial. No symmetry of the caps is assumed and the proof includes possible open planar or developable regions. The curvature bound follows in particular from the requested reach ratio, since the initial waist has diameter at least $2(1.359)$. The sign conclusion concerns exact continuations.

The reason is a quantitative comparison for two isometric roofs. Once their outward vertical normal components are strictly positive and the roofs are concave, the full height discrepancy is bounded by the boundary discrepancy. Even a very different horizontal registration then has limited effect on the length of a projected short section.

## The actual terminal rim faces up and strictly supports itself

Use the upper edge $l=.310$, with the frame, $B,A,p,q,Z,h$ and estimates of the annulus proof. At fixed $u$ the mass angle speed is $B+q/(Ap)$. From $p>.303$ and $|p_{xx}|\le190$ one has
$$
 |p_x|\le\sqrt{380(p-.303)},\qquad |p_x|/p^2<39.
$$
The first inequality follows by Taylor comparison in the direction of decrease for distance $|p_x|/190$. The maximum in the second is at $p=4(.303)/3$. Along the material meridian the log variation of $p$ up to the rim is bounded by
$$
 \frac{.48(.300)^2/2+.56(.025)}{.999(.303)}
 +.0031+39\frac{.300(.020)+.010(.076)}{.999}<.39.
$$
In particular the maximum of $p$ there is less than $1.48$ times its minimum. The positive part of $K$ integrates to at least $.002$ on this interval and the negative magnitude to less than $.000754$, from the step prescription. Since $N_{z,l}=m T_z+(Kp+q^2/p)V_z$, one gets
$$
 N_z>.303(.002(.99987)-1.48(.000754))-.000011>.00025
$$
at every rim point. Here $.000011$ bounds $.0004\int|m|$. The spread of rim heights between all labels and times is at most
$\epsilon=.310(1-.99987)=.0000403$.

The horizontal projection of the rim is a strictly convex oval. Its planar curvature lies between $.20$ and $3.32$, as follows from the signed numerator $kV_z-hN_z$, and its winding is one. The horizontal normal azimuth of the surface also increases strictly, with derivative $J(kV_z-mT_z)/|N_H|^2$ in material $u$ and the same winding. Thus the rim Gauss map is a simple graph over horizontal angle.

At a projected point $P$ the outward projected-oval normal $\nu$ differs from $N_H/|N_H|$ by less than $.000007$, since $N_H\cdot T_H=-N_z T_z$, $|N_z|<.015$, $|T_z|<.0004$ and the signs agree. For another projected point $Q$ at distance $d$, 
$$
 \nu\cdot(Q-P)\le-d^2/10 .
$$
Indeed the supporting radius-five disk at $P$ contains the oval. For the difference of oval support minus disk support in normal angle one has $f''+f\le0$ and zero value and derivative at the starting angle. Integration against the sine kernel in either direction up to $\pi$ gives $f\le0$. For $d\ge.01$ the quadratic separation more than pays for $.000007d$ in angle error and $.015\epsilon$ in vertical error after restoring the factor $|N_H|>.999$. For $d<.01$ the shorter projected turning is less than $.034$ and the corresponding spatial arc length is less than $.0105$, by the middle-tangent estimate of the annulus proof. Along this arc the normal changes by at most $3.35(.0105)$, so the acceleration $-hV-kN$ has strictly negative component along the starting normal. This proves strict support for every pair of distinct rim points.

## Why a nonnegative disk must be a concave roof

Around the rim there is a narrow band of strictly positive curvature in the known extension. By local strict curvature and compactness, the strict two-point support property persists on a sufficiently thin closed such band. Its interior normals are one-to-one. Take the support of the convex hull of the band. On a neighborhood of the rim normal circle this support is the ordinary smooth support of the regular positive band, with positive definite radius tensor. There is a closed strictly convex surface agreeing with that band in a smaller open neighborhood of the rim. To see this, smooth the support by averaging small rotations and add an arbitrarily small positive constant. Its radius tensor is now everywhere positive. In the regular neighborhood use a fixed smooth cutoff to restore the original support at the rim. The correction is arbitrarily small in $C^2$ there, preserving positivity. The known band is at least $C^3$, sufficient for a $C^2$ position. This is the [local support restoration argument](R940-every-normal-of-the-actual-chiral-parabolic-rim-exposes-one-rolling-center-and-admits-a-complete-thick-smooth-positive-cap.md).

If a proposed filling disk had $K\ge0$, attach it at the rim to the lower part of this auxiliary convex sphere. The result is a closed immersed $C^2$ sphere with $K\ge0$, with no prior embedding assumption on the auxiliary join. We recall the convexity argument for this case, related to S.-S. Chern and R. K. Lashof, [On the Total Curvature of Immersed Manifolds](https://doi.org/10.2307/2372684), 1957.

* For any direction whose two signs are regular values of the Gauss map, the height is Morse with only extrema, hence has exactly two critical points by the Euler characteristic. All its critical planes support the image. Such directions have full measure by the $C^1$ equal-dimensional Sard theorem. Local invertibility at $K>0$ and passage to the limit give support at every positive point and its closure.
* Outside that closure take a rank-one point. It lies on a tangent line along which the normal is constant, reaching the closure of the positive set. For the local assertion write the flat piece as a graph $f(x,y)$ over the tangent plane with $f_{xx}\ne0$ and take coordinates $v=f_x,y$. Vanishing determinant gives $f_y=g(v)$ and $x_y|_v=-g'(v)$, hence $x=a(v)-y g'(v)$. In particular $g'$ is $C^1$ by subtraction at two fixed $y$ values. The fixed-$v$ curve is straight on the graph, with constant tangent plane, and $1/f_{xx}=a'(v)-y g''(v)$ is affine along it. Continue the line in the same horizontal coordinates, using local graph branches. The affine expressions match on overlaps. Its length must be finite by boundedness of the image, and compactness and intrinsic completeness give an endpoint. The Hessian is bounded there in these coordinates because the tangent plane is unchanged and the immersion is $C^2$. The reciprocal formula prevents rank loss, so the endpoint must meet the closure of the positive set. The original tangent plane therefore supports the whole image as well.
* Every remaining planar open component has constant tangent plane, which supports by continuity at its boundary. Indeed rank-zero points not in the interior of the rank-zero set are limits of the already covered points. This proves support everywhere. The positive patch fixes the outward sign globally by continuity since the image is not planar.

In particular the Gauss map of the new upper disk cannot return to any rim normal at an interior point. The supporting plane of that normal touches a strictly positive point of the sphere, hence touches only there. More explicitly the image is the entire convex hull boundary since the local immersion into that boundary is open by invariance of domain and the image is closed. It is a covering and hence one-to-one since the convex boundary is a sphere. A second support point would give a segment through the strictly convex patch.

The rim normal graph separates the normal sphere, and the upper disk lies on its northern side. At the rim the positive shape operator carries the inward direction to the same side of the normal curve as on the auxiliary convex sphere. Equivalently the oriented normal boundary with increasing azimuth has its positive side above it. Thus $N_z>.00025$ throughout the disk. Horizontal projection is everywhere regular and maps it onto the convex planar region bounded by the projected rim, one-to-one by degree. The height is a concave graph there.

## A maximum principle allowing flat subsets

For two such embeddings $X_0,X_1$ of the same material disk with metric $g$, let $z_i$ be their heights and $S_i$ their nonnegative shape forms. With covariant derivatives and metric determinants,
$$
 \nabla^2 z_i=-(N_i)_z S_i\le0,\qquad
 \det_g(-\nabla^2 z_i)=K(1-|\nabla z_i|_g^2).
$$
The Gauss curvature is intrinsic also for these $C^2$ embeddings. For instance smooth approximation in a chart passes the Gauss equation to distributions, since the Christoffel symbols converge uniformly and the second forms converge uniformly. The extrinsic determinants are continuous.

We show that $\max(z_0-z_1)$ is reached on the boundary. Write $\delta=\min(N_0)_z>0$, choose $M>0$ bounding $\| \nabla^2 z_0\|$, and take finite $C\ge\sup|X_0|$. Set
$$
 \phi=|X_0|^2/2-Lz_0,\qquad
 \nabla^2\phi=g+(L(N_0)_z-X_0\cdot N_0)S_0\ge g
$$
for large $L$. Also $\nabla z_0\cdot\nabla\phi\le C^2/(4L)$. Choose $L$ so $C^2/(2L)<\delta^2/(2M)$. At an interior maximum of $z_0+\eta\phi-z_1$ for small $\eta>0$ one would have
$$
 -\nabla^2 z_0\ge-\nabla^2 z_1+\eta g .
$$
This forces $K>0$ at that point, and the ratio of the determinant for $1$ to that for $0$ is at most $(1-\eta/M)^2$. But $\nabla z_1=\nabla z_0+\eta\nabla\phi$ makes the ratio of the two right sides greater than $1-\eta/M$ for sufficiently small $\eta$, a contradiction. Send $\eta$ to zero and interchange the embeddings. It follows that $|z_0-z_1|\le\epsilon$ on the entire disk from the rim height spread above.

## A short projected section cannot become the forced long chord

Mark the two upper boundary points with material labels $u=0,\pi$. Their horizontal distance $d_0$ initially is at most $2(.49229)+2(.310)(.017)<1$. At the later time their horizontal distance $d_1$ must satisfy
$$
 d_1-d_0>2(.99)(.8667)-4(.310)(.017)>1.69 .
$$
This uses the two waist half-chords in the annulus proof and the meridian bound on $|V_H|$.

Take the material path over the straight initial horizontal segment. In world zero its graph is a concave planar arc, of turning at most $\pi$ and length $L\le d_0+2(2.84)<6.68$. Parameterize by arclength in both embeddings. The integral of absolute geodesic curvature is at most $\pi$, by the first embedding. The sum of the integrals of $|z_i''|$ on this path is therefore at most $2\pi+L/.27$, using the second embedding's normal curvature bound. For $w=z_1-z_0$ integration by parts gives
$$
 \int_0^L |w'|^2\le\epsilon(4+2\pi+L/.27).
$$
The horizontal speeds are $\sqrt{1-(z_i')^2}$, so their difference in absolute value is at most $\sqrt{2|w'|}$. Two applications of Cauchy–Schwarz yield
$$
 d_1-d_0\le \sqrt{2L\sqrt{L\epsilon(4+2\pi+L/.27)}}<1.14 .
$$
This contradiction proves the assertion for the upper disk. Reflect the entire argument for the lower one.

Consequently an exact two-disk closure at this scale must pass back through curvature zero after entering the positive collar on **each** side. This does not preclude sign-changing caps, changes to the original moving waist, or closures with other topology. The comparison uses equal metrics and gives no finite error threshold without further work.
