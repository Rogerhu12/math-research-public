# A single thick Enneper disk with a nonanalytic common-metric collar and genuine image motion

**Status.** Proved for a smooth compact disk with one boundary component. One fixed smooth metric has a smooth family of embedded realizations with distinct initial and terminal images, full rigid-motion material discrepancy at least $144/125$, and all-time reach at least $.48$ as a closed subset of space including its boundary. Its whole diameter is below $3.7$. A compact closed sphere still needs a complementary disk with the same material metric throughout and with the quantitative two-sided tube across the complete join.

## The single physical disk and its exact reach

Write complex horizontal position first. On $|z|\le R=6/5$ use
$$
 P(z)=(\bar z-z^3/3,\operatorname{Re}z^2),\qquad P_\alpha(z)=P(e^{i\alpha}z),\qquad
                       0\le\alpha\le\pi/4.
$$
The first form is $(1+|z|^2)^2|dz|^2$, the absolute principal curvatures are $2/(1+|z|^2)^2$, and an oriented second form is $2\operatorname{Re}(e^{2i\alpha}dz^2)$ up to an overall sign. These follow by differentiating the three Cartesian coordinates. The two opposite labels $z=\pm R$ have distance $2(R-R^3/3)$ initially and $2(R+R^3/3)$ at the end. The triangle inequality gives material discrepancy at least $2R^3/3=144/125$ after any ambient orthogonal motion and translation. For $z=re^{iq}$,
$$
 |P|^2=(r+r^3/3)^2-\tfrac13 r^4\cos^2(2q).
$$
The whole original disk has diameter $2(R+R^3/3)=444/125$, attained by an opposite diagonal pair.

For $w,z$ in the parameter disk put $m=(w+z)/2$, $\xi=w-z$, $h=|\xi|$ and $d=|P(w)-P(z)|$. In their difference the horizontal part is $\bar\xi-m^2\xi-\xi^3/12$ and the vertical part is $2\operatorname{Re}(m\xi)$. Removing the last horizontal cubic leaves the differential of $P$ at $m$, of norm $(1+|m|^2)h$. The material straight segment has spatial length $L$. Therefore
$$
 d\ge h(1+|m|^2-h^2/12),\qquad
 L=h(1+|m|^2+h^2/12),\qquad L-d\le h^3/6 .
$$
The first bound proves injectivity and applies to the disk slightly beyond $R$ as well. The complete simply connected abstract Enneper metric is smooth and has $K=-4/(1+r^2)^4<0$. Its radial distance from the center is $r+r^3/3$. Every centered parameter disk is thus a geodesically convex ball by the Cartan–Hadamard comparison.

Suppose $d<1$. The concave function $h-h^3/12$ is greater than $1$ at both endpoints of $[1.2,2.4]$, so $h<1.2$. The true minimizing geodesic in the disk has length at most $L<1+1.2^3/6=1.288<\pi/2$. Its spatial curvature is bounded by $2$. Schur comparison gives $d\ge\sin(\mathrm{length})$ and hence $\mathrm{length}\le\arcsin d$. By the metric-distortion characterization of reach for closed subsets, this proves reach at least $1/2$, including the boundary normal cone. Curvature $2$ at the interior center gives the reverse bound. The same argument holds for all radii up to $1.21$, since $2.42-2.42^3/12>1$. The known comparison result used here is Theorem 1 of J.-D. Boissonnat, A. Lieutier and M. Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces*, Journal of Applied and Computational Topology (2019), https://doi.org/10.1007/s41468-019-00029-8 .

## A material curvature change that every phase can pass

Let $s$ be unit outward radial arclength measured from $r=R$, so $s=r+r^3/3-(R+R^3/3)$. Write $\rho(s)=r(1+r^2)$ for the unmodified angular radius. Choose nested intervals $I_0\Subset I_1\Subset I_2$ about $q=-\pi/8$ with $I_2$ of half-width at most $\pi/16$. Choose a nonnegative smooth circle function $\chi$ supported in $I_0$, with two strict local maxima of different heights at distinct nonantipodal points and with no other positive local maxima. Its stabilizer in $O(2)$ is trivial. Let $\eta(s)$ be a compactly supported smooth function on the real line, zero for $s\le0$ and equal to $\exp(-1/s^2)$ for small $s>0$. Prescribe the single metric
$$
 g=ds^2+H(s,q)^2dq^2,\qquad H=\rho(s)\,[1+\epsilon\eta(s)\chi(q)] .
$$
Across $s=0$ all jets agree with the exact disk. Take $\epsilon>0$ sufficiently small that on a fixed initial larger ring $K=-H_{ss}/H<0$, well above $-4$. The compact support can be chosen in that ring so that the same metric formula extends to the complete negatively curved parameter plane. Only its short initial ring will be spatially developed. Take an outer cutoff of positive width where $\eta>0$.

In the orthonormal frame $E=\partial_s$, $T=H^{-1}\partial_q$ set $l=II(E,E),m=II(E,T),n=II(T,T)$. At $s=0$ the absolute value of $n$ equals
$$
 2|\cos(2(q+\alpha))|/(1+R^2)^2 .
$$
It is bounded away from zero uniformly on $I_2$ for the full closed phase interval. In that interval solve the genuine Gauss–Codazzi Cauchy problem
$$
 l=(K+m^2)/n,\qquad
 n_s=m_q/H+(H_s/H)(l-n),\qquad
 m_s=l_q/H-2(H_s/H)m .
$$
The initial $m,n$ are the actual disk values at the actual material angles. The two characteristic speeds, up to the convention for the sign of $q$-transport, are $(m\pm\sqrt{-K})/(Hn)$. They are real, uniformly distinct, and bounded near these data. This is a smooth one-space-dimensional strictly hyperbolic system. To see explicitly how the local theorem applies, extend the coefficients and initial data smoothly a little past $I_2$ with $n$ of its original sign and $K<0$. The two real eigenspaces give a uniformly positive smooth symmetrizer locally, for example the sum of the squares of the spectral projections. The smooth quasilinear symmetric-hyperbolic Cauchy theorem applies. Uniqueness and finite propagation apply to the difference from the unperturbed solution with the same initial data. Compactness of the time-parameter interval and uniform bounds on the data allow a single positive radial width for all phases. Solutions vary smoothly in $\alpha$ and converge in every fixed finite spatial norm to the Enneper solutions as $\epsilon\to0$ on a possibly smaller common strip. Relevant standard references are R. Racke, *Lectures on Nonlinear Evolution Equations*, second edition, chapter 5, and J. Rauch, *Precise Finite Speed and Uniqueness in the Cauchy Problem*, https://dept.math.lsa.umich.edu/~rauch/weyl.pdf .

Choose the width smaller than the angular buffer divided by a common upper characteristic speed, and smaller than the arclength to $r=1.21$. Forcing is supported in $I_0$. On both sides of $I_1$ there are open overlap strips inside $I_2$ on which the solved forms equal the original Enneper forms. Use the original forms around the rest of the full circle, including all characteristic directions of the radial Cauchy data there. This yields smooth forms on a complete angular annulus. At $s=0$ all normal derivatives of the difference vanish by differentiating the system in the safe sector. The other sectors already coincide with the original disk. The whole disk with attached annulus is simply connected. The fundamental theorem of surfaces gives a single spatial immersion at each phase, with pose fixed to equal $P_\alpha$ on the hard disk. Hence there is no independently assumed return of a developed frame. At zero perturbation the solution is the exact larger embedded disk. Uniform $C^2$ closeness after the material rotation gives embeddings for every phase on a sufficiently small nonzero perturbation.

## Distinct spatial images and reach on the entire enlarged disk

The center is the unique curvature minimum $-4$. Every isometry of this common metric fixes it. All rays from it have unchanged radial parameter $r+r^3/3$, and all are the geodesics issued in their corresponding directions. An isometry has orthogonal differential at the center and must therefore have the form $(s,q)\mapsto(s,\pm q+\beta)$ everywhere on the enlarged disk. At any circumference with $\eta(s)>0$, preservation of the angular metric requires preservation of $\chi$. The two distinguished nonantipodal maxima force the identity. Thus the enlarged disk has trivial intrinsic isometry group. A Euclidean congruence of the two endpoint images would give such a material isometry, and consequently would have to preserve the distance of the two opposite labels individually. Their different distances exclude that congruence. Compactness also gives positive quotient Hausdorff distance between these two actual images. The discrepancy $144/125$ already uses only the original disk.

For the reach fix $\tau=.48$. The perturbed disk is still a centered geodesically convex ball in the complete negatively curved extension of its metric. For two physical points with $d<.96$, uniform position closeness makes their corresponding unperturbed chord less than $.99$. Its material straight-segment length is less than $1.288$, by the preceding estimate at radius at most $1.21$. Uniform metric closeness gives perturbed minimizing length less than $1.35<\pi\tau$. Uniform curvature closeness gives both absolute principal curvatures less than $1/\tau$, because the original upper bound is $2$. The true minimizing geodesic stays in the disk and has spatial curvature at most $1/\tau$. Schur then gives $\mathrm{length}\le2\tau\arcsin(d/(2\tau))$. The closed-set reach theorem proves the assertion including the entire new rim. By possibly reducing the positive width and perturbation the diameter is less than $3.7$ throughout.

## Placement constraints for a future complementary disk

For any eventual enclosed sphere with reach $\tau=D_0/10$, consider the opposite diagonal points $q=\pi/4,5\pi/4$ on the original rim. They have zero height and horizontal length $A=R+R^3/3$. Their horizontal normal components are opposite, of length $s_\beta=2R/(1+R^2)$, and perpendicular to the respective horizontal positions. Their vertical normal components agree. Hence the distance of the two inward $\tau$-ball centers is $2\sqrt{A^2+\tau^2s_\beta^2}$, independently of which orientation bounds the interior. The diameter of the enclosed solid equals its boundary diameter and contains both balls for every smaller radius by reach. Therefore
$$
 D_0\ge 2\sqrt{A^2+\tau^2s_\beta^2}+2\tau .
$$
For $R=6/5$ this implies $D_0>4.57$. The range near $D_0=4.8$ satisfies this necessary test, keeps $\tau\le.48$, and retains ample material displacement.

At $\tau=.48$ all individual tangent balls, of either orientation on the original disk, fit inside the ball of radius $2.4$. Indeed $P\cdot N=\pm c r^2\cos2q$ for $c=(1+r^2/3)/(1+r^2)$. Completing a square in $\cos2q$ gives $|P\pm\tau N|^2\le(r+r^3/3)^2+\tau^2(1+3c^2)$. For $r\le1.1$ use $c\le1$. For $1.1\le r\le1.2$ use $c<.64$. Each bound is strictly below $1.92^2$. The same enclosure persists on a sufficiently small open continuation by continuity. This enclosure and the reach of the disk by itself still require a global complementary-surface rolling test.

R1059 concerned a reciprocal Enneper annulus and its two special cuffs. R1495 used two reflected radius-$.7$ disks. R1496 and R1702 imposed the reflected two-cap meridian geometry. R1706 applies to even one moving disk if finitely many image patches extend analytically across their boundaries. The change in $H$ here is infinitely flat at its onset and angularly localized. Its curvature develops a nonradial term there since $H_{ss}/H$ changes where $(\rho^2\eta')'\chi$ is nonzero. Analytic continuation of the Enneper metric across that onset cannot give the changed curvature germ. Downstream closure in finitely many analytically extendible pieces is therefore not being assumed. No complementary disk, closed-surface precision certificate or whole-body reach is asserted here.
