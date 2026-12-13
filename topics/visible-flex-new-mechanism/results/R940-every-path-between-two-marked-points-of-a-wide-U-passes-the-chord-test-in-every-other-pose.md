# Every path between two marked points of a wide U passes the chord test in every other pose

**Proved.** There are smooth embedded spheres varying smoothly with pose, with
$$
 D_0<9.980,\qquad {\rm reach}>1,\qquad
        \delta_{\rm mat}>3.059,\qquad\delta_{\rm E}>1.413 .
$$
The two changes hold at the last pose. A closed annulus of width $.60$ around the entire moving outline has a fixed metric. It includes two fixed marks that suffice for the material bound. It has both signs of Gauss curvature, with no flat open region. On the whole sphere one can preserve the area form, solid volume and integrated mean curvature.

Take **any** two points of this annulus and **any** ordered pair of poses. Every path on the entire source surface between the points is at least as long as their target chord. Paths leaving a specified larger collar are longer by more than $.03$. Both statements include paths over either free disk and paths travelling through the terminal caps. The test leaves open the full metric problem on the complementary disks.

## 1. The smaller required transfer

Use the geometry of the [annulus through the inflections](R940-a-full-isometric-annulus-through-both-inflections-of-a-travelling-U.md), first with constant half-width. Write
$$
 a=2.04,\quad b=1.005,\quad H=3.65,\quad e=.04,\quad
 W=2.49,\quad Z=.30,\qquad R=a+b,\quad r=a-b .
$$
The planar spine starts at $(-a,h)$, descends to $(-a,0)$, goes along the lower semicircle to $(a,0)$ and ascends to $(a,2H-h)$. Change $h$ from $H$ to $e$. The core is the product with $|z|\le W$, the sphere its distance level $b$. Mark its vertical product at $|z|\le Z$ by planar arclength $s$ around the whole outline and transverse $z$. Start $s$ at $(-R,h)$ going down the left outside wall. All four junctions of the two terminal arcs are fixed arclength stations. Initial and last diameters are
$$
  2b+\sqrt{(a+\sqrt{a^2+h_*^2})^2+4W^2},
       \qquad h_*=H,\ 2H-e ,
$$
respectively less than $9.97908$ and greater than $12.80810$. This uses the full product, with the longest planar chord from the longer leg end to the turn.

Choose the left inside mark initially at height $H-e-.76$ and the right terminal mark at
$$
               (a-b\cos(.62),\,2H-h+b\sin(.62)).
$$
Both are at $z=0$. In the last pose the first mark is already in the turn at
$$
                   (-r\cos(.76/r),-r\sin(.76/r)).
$$
Their initial and last distances are respectively below $2.64757$ and above $8.76639$. Half the difference exceeds $3.05940$. This uses a point that changes from a straight wall to the inner turn. It allows a shorter leg than using just the two tips, leaving room for the width $2W$.

## 2. Geometry up to the crest

Write
$$
 S_o=2H+\pi R,\quad S_i=2H+\pi r,\quad S_m=2H+\pi a,\quad
 d=\pi b/2,\quad P=S_o+S_i+4d,\quad V=W-Z,\quad U=V+d .
$$
The four intervals of the material circle have lengths $S_o,2d,S_i,2d$ in order. Their tags $0,1,2,3$ are outside wall, right terminal, inside wall, left terminal. Let $p$ be arclength from the start of the respective interval.

Away from the two crests use transverse arclength $u$, equal to $z$ for $|z|\le W$. For $|u|=W+b\alpha$, $0\le\alpha<\pi/2$, one has
$$
            |z|=W+b\sin\alpha .
$$
The planar section at this height is the parallel of the spine of radius $b\cos\alpha$. At $|u|=W+d$ this radius vanishes and the whole crest is the spine at the corresponding height. Follow the same normal direction of the planar spine from the section of radius $b$ to label each parallel. Thus at a terminal cap a label fixes a radial direction of the terminal semicircle. At a leg it fixes $y$ and at the turn it fixes the polar angle. In particular $u$ and the transported $s$ are orthogonal, and the speed in $u$ is one. In the order straight wall, outside turn, inside turn, terminal arc the speeds in $s$ are
$$
         1,\qquad (a+b\cos\alpha)/R,\qquad
                   (a-b\cos\alpha)/r,\qquad \cos\alpha .
$$
This follows directly by differentiation and also supplies lengths across the finitely many joins by the piecewise regular charts. Below the roundings all speeds are one.

Consider a path leaving $|u|<W$ but never touching a crest, and let $\alpha$ be its greatest rounding angle. Define $B(s)$ by integrating the positive part of the original signed curvature from $0$ to $s$. On the four tags it equals, respectively,
$$
 \left[(p-h)/R\right]_0^\pi,\qquad
      \pi+p/b,\qquad 2\pi,\qquad 2\pi+p/b ,
$$
with brackets denoting truncation to $[0,\pi]$. The speed of the projected path in the circle coordinate $s-cB(s)$, $c=b(1-\cos\alpha)$, is at most the actual longitudinal speed. This uses speed one as a lower bound in the inner turn. Write $s_1\le s_2$, $\Delta=s_2-s_1$, $B_*=B(s_2)-B(s_1)$. The circle distance in that coordinate is
$$
              L=\min(\Delta-cB_*,P-\Delta-c(3\pi-B_*)).
$$
The total transverse variation is at least $2V+2b\alpha$. Integrating the pair of absolute longitudinal and transverse speeds gives the lower bound
$$
              \sqrt{L^2+(2V+2b\alpha)^2}.                                  \tag{1}
$$
This includes paths making additional turns or excursions to both sides.

## 3. Paths touching a crest

Assign a scalar $\sigma\in[0,S_i]$ to each point by taking its planar spine station and measuring from the left along the inside wall. Use the endpoint stations on each entire terminal cap. On the four tags at $|u|\le W$ one obtains
$$
       \sigma=p-2bB,\quad S_i,\quad S_i-p,\quad 0
$$
respectively. This scalar is constant along the transverse profiles. Its rate along any longitudinal line is at most one. It extends across both crests, since the two walls and each terminal cap give the same station upon reaching the crest. For the pair $(u,\sigma)$ the metric inequality
$$
                  |du|^2+|d\sigma|^2\le ds_{\rm surface}^2
$$
holds as a length comparison, also across the crests. Indeed on an ordinary crest arc the transverse coordinate is signed by top or bottom and folded at its extreme, and the two charts meet there with the same longitudinal station. At a terminal pole $W+d-|u|$ is the spherical distance from the pole on the terminal portion. Both functions are locally Lipschitz there, using the adjacent regular chart on the leg. One can integrate the differential inequality on the chart interiors and on their seams, where the tangential inequalities agree. For rectifiable curves use arclength and the fact that almost everywhere on the preimage of each smooth seam the derivative is tangent to it, with zero derivative almost everywhere on the preimage of a point.

Consequently a path touching either crest has length at least
$$
                \sqrt{4U^2+(\sigma_2-\sigma_1)^2}.                         \tag{2}
$$
A stronger bound will be used when mark 1 is on the outer wall. Take the first crest reached, at station $q\in[0,S_i]$, and define
$$
   w=p_1-bB(s_1),\qquad A(q)=q+b[(q-h)/r]_0^\pi .
$$
These are spine arclengths. Before reaching the crest one can measure longitudinal travel on a circle made from the spine on the outside, the inner wall on the inside, and the two terminal arcs collapsed. The speed comparison follows from the four speeds above, taking the smallest radius on each wall separately. At the limit of the first approach the endpoint of the projected path is at $A(q)$ on the outside or $q$ on the inside, allowing both at the terminals. The minimum possible projected distance is at least
$$
           F(q)=\min(|w-A(q)|,\ w+q,\ S_m-w+S_i-q).
$$
Indeed the last two terms give the two ways to the inside. For the outside, any alternative route via both terminals has to cover at least the inside distance from one of them to $q$. The length up to this first crest is therefore at least $\sqrt{U^2+F(q)^2}$.

For mark 2 put $j=|q-\sigma_2|$ and let $\ell=\min(p_2,2d-p_2)$ on a terminal tag, zero on a wall. Measuring backward to the chosen crest, we claim a lower bound
$$
                 \min\left(\sqrt{U^2+(j+\ell)^2},\
                                  V+\sqrt{d^2+j^2}\right).
$$
On a wall (2)'s argument for just this part gives the first term. On a terminal arc consider the initial part of this backward path up to leaving that terminal or reaching $|u|=W$, whichever occurs first. Throughout that part $\sigma$ is constant. In the first case there has already been longitudinal travel of at least $\ell$ on the terminal arc. Adding absolute longitudinal and transverse speeds as in (1), and using $\sigma$ for all remaining longitudinal travel, gives the first term. In the second case at least $V$ has already been used, and the remaining part must pay at least $d$ in transverse variation and $j$ in the scalar coordinate. This proves the claim with no single-crossing hypothesis. Thus for every possible first station $q$ we can use
$$
       \sqrt{U^2+F(q)^2}
         +\min\left(\sqrt{U^2+(j+\ell)^2},\ V+\sqrt{d^2+j^2}\right).           \tag{3}
$$

## 4. A finite bound uniform in both poses

The [verification script](../scripts/r940_certify_all_pairs_and_both_poses_across_the_crest_of_the_wide_U.js) uses only elementary real bounds. Run with Node. For each of ten ordered tag pairs the variables are the two local arclengths and the source and target left leg lengths, each independently in $[e,H]$ for the latter two. For equal tags one can restrict to $p_1\le p_2$. The following describes the complete verification.

* At the target left leg length $k$ on a wall, put $t=p-k$ on the outside, $t=S_i-p-k$ on the inside and use $m=R,r$ respectively. Put $\theta=[t/m]_0^\pi$. The planar position is
$$
              (-m\cos\theta,\ \max(0,-t,t-\pi m)-m\sin\theta).
$$
  The first coordinate is nondecreasing in $t$, and the second decreases then increases with its minimum at $t=\pi m/2$. Terminal coordinates are $(\pm a+b\cos(p/b),L_\pm+b\sin(p/b))$, with $L_-=k$ and $L_+=2H-k$. These give the coordinate ranges in the function named dest. Use their largest coordinate differences and $2Z$ in the third direction to bound the chord from above.
* At the source the function named source bounds $B,\sigma,w,\ell$ by the formulas above. In particular on the outside $\sigma,w$ are nondecreasing in both $p$ and $h$ since $2b<R$. In (1) divide $[0,\pi/2]$ into 64 equal intervals, use the upper endpoint for $c$ and the lower for transverse travel. Use lower bounds on both arclengths and upper bounds on both positive turn increments, flooring the resulting distance at zero.
* For paths reaching a crest try (2) first. If needed and the first tag is zero, divide $[0,S_i]$ into 192 equal intervals and test (3) on all of them. The function $A$ is nondecreasing in $q$ and nonincreasing in $h$. For absolute differences take the distance of the two enclosing intervals.
* A box passes when both the noncrest and crest bounds exceed the chord by more than $.035$. Otherwise bisect a longest current variable. No box is discarded by the depth limit, which would raise an error. If a lower bound fails partway through an angle or station loop, the box is subdivided. The script ends after 45,186 visits with 22,598 passing leaves, depth at most 30. It tests 2,255,078 angle intervals and 2,984,560 crest intervals.

For clarity the numerical slack has the following absolute error allowance in binary64. All input endpoints have error below $10^{-13}$, using $3.141592653589793<\pi<3.141592653589794$. At each bisection regard the exact box as split in the same chosen coordinate at its exact midpoint. Taking minima and maxima does not increase the largest endpoint error, and each averaging adds less than $10^{-14}$ here. The comparison for disjoint equal-tag boxes includes $10^{-7}$ clearance. The endpoints at depth up to 48 thus have error below $10^{-12}$. Predicates for a sine maximum or a coordinate minimum that straddle the rounding uncertainty may use a neighboring endpoint at distance below $10^{-10}$, costing below $10^{-10}$ by unit speed.

Sines use the degree 33 Taylor polynomial on arguments of magnitude below $3.142$. Its remainder is below $3.142^{35}/35!<10^{-17}$. In the recurrence for the polynomial the intermediate magnitudes are below 4 by descending from the terms with divisor at least 42, then using divisors 20 and 6. Each step's new floating error at fixed argument is below $10^{-14}$, amplified through the lower steps by a product bounded by two since only the divisor 6 has ratio above one. The final multiplication gives less than $2\cdot10^{-12}$ arithmetic error. Exact sine has unit Lipschitz bound. Every square root is checked by squaring to absolute tolerance $10^{-10}$ and all root arguments are between $.3$ and $10^4$. Thus the root arithmetic error is below $3\cdot10^{-10}$ including the final square check. To propagate the input errors through the formulas, the angles and clipped quotients have errors below $10^{-11}$ since all divisors other than integers exceed one. The planar coordinates and $B,\sigma,w,A$ have errors below $3\cdot10^{-10}$ including the endpoint selection above. The arguments of each Euclidean norm, including the two projected circle distances in (1), have errors below $10^{-8}$ by addition and multiplication with $c\le1.005$ and turn at most $3\pi$. The norms are Lipschitz in the Euclidean norm, with the squared sums themselves incurring less than $10^{-11}$ arithmetic error. Taking extrema and adding at most three norms leaves a total comparison error below $10^{-6}$. Hence the margin is greater than $.034$ in exact arithmetic.

This proves the distance test for all reference paths reaching $|u|=W$. A path staying in the vertical product uses exactly the same metric in either pose, so also passes the test. We will need a little extra room for the smoothing. A path remaining in the vertical product but reaching $|u|\ge2.35$ has length at least
$$
       \sqrt{\min(\Delta,P-\Delta)^2+4(2.35-Z)^2}.
$$
The target chord is at most $\sqrt{\min(\Delta,P-\Delta)^2+4Z^2}$. Since $P<34$, the margin exceeds $.47$.

## 5. Smooth realization with nonzero curvature

First increase the core half-width to $W+\eta\min(y,0)^2$ with $\eta>0$ sufficiently small. This releases the constant cross section of the [fixed-section test](R940-turning-a-straight-leg-into-a-fixed-section-bend-costs-over-two-thousand-ppm.md). The bend and the straight leg now have different section lengths. The two inequalities in Section 1 of the annulus proof concerning the projection radius and preservation of the leg cuts still hold. The distance levels converge in $C^1$ graphs to the constant-width reference, uniformly in pose, by the projection estimate there.

Apply Sections 2 to 4 of the annulus proof. On each inside wall use a fixed curvature zero at distance $.01$ from its terminal arc as before. Use the analytic continuation through both zeros, keeping the exact metric in $(s,u)$ through $|u|\le 2.36$. In the actual product region of the radially smoothed carrier the two cutoffs can now be taken at $2.37$ and $2.40$. Choose the flat patch for the integral adjustment near $z=2.44$ and the other two on the transverse rounding and terminal sphere as before. These choices allow the same strict tube argument with $1/b<.99503$, and give the three constant integrals. The tip and arclength origins differ from those in that proof only by a fixed shift of the arclength coordinate. The signed curvature on the outside and inside is controlled there by the same function $\psi$ for all poses.

For precision concerning paths, the modified surfaces admit identifications from the references with uniform length distortion tending to one. On the common product charts through $|u|\le2.35$ take the $(s,u)$ identification above. Elsewhere use the uniform $C^1$ graph convergence, first as $\eta$ and the smoothing radius tend to zero, then with sufficiently close analytic approximations and sufficiently small transverse parameter. One can project along a smooth transverse field on a finite collection of local graphs, taking positive combinations of outward directions on overlaps. The projections are $C^1$ close to identity in these graphs. In an overlap inside $2.35<|u|<2.36$ cut off the small difference between these maps and the prescribed identification in the product charts. The maps remain locally invertible and globally one-to-one by closeness, and the length comparison follows from the first derivative bounds. The surfaces and the marked positions converge uniformly at the same time. Consequently paths leaving the identified collar $|u|<2.35$ retain a margin greater than $.03$ by Section 4. Indeed their lengths are bounded below by a factor tending to one times the reference target chord plus $.034$ inside the same factor, and the chords are uniformly bounded. Paths within the collar use the common metric there, so they too dominate the target chord.

The material registration needs to agree with these coordinates only on the smaller annulus $|u|\le Z$ and a small open extension. Use the reflected disk registrations and relative area correction in the annulus proof. The larger collar remains available for comparing paths geometrically even when its points outside the marked strip are relabelled. The common metric and the two controlling marks on $|u|\le Z$ are unchanged. All bounds in Section 1 on the macro displacements and initial diameter have enough slack for these perturbations.

The conclusion compares every source path to an ambient target chord between registered marks. It gives no upper bound on the intrinsic distance in the target disk and makes no assertion that the path tangents or curvature costs of transport can all be realized.
