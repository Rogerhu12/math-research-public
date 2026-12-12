# One actual thick sphere motion exact on a curved waist belt and both polar disks

**Proved.** Take the [analytic turning-angle waist motion](./R940-the-118-interval-sphere-with-exact-angular-arclength-at-every-time-and-two-exact-polar-disks.md) on all 118 time intervals. For every sufficiently small prescribed neighborhood of the waist one can choose a **single** comparison metric $\hat g$ that equals its original nineteen-control mixture $g$ outside that neighborhood and has the same waist one-jet as $g$. There is an entire closed motion, continuous in spatial $C^2$, with
$$
  D_0<2.98712,\qquad \operatorname{reach}F_t>.29872,\qquad
     (1-.00146)\hat g<F_t^*e<(1+.00146)\hat g .
$$
It realizes $\hat g$ **exactly** at all times on an open belt about the whole waist and on open disks about the two poles. The belt retains the actual moving planar waist, its fixed material angle and its normal-plane first jet. Its intrinsic curvature at the waist is one seventh of the curvature of the previous mixture. This changes the common metric in a thin region once, with no change of metric during the motion. Both displacement tests hold simultaneously. The two remaining annuli still need a much smaller error at fixed input.

## Quantitative moving Cauchy data

Use physical variables $s=\sigma C\phi$, $r=\sigma L v$, with the constants of the linked construction. At the waist every one of the original 19 positions has first derivatives the unit planar tangent and the common vertical unit vector. Its only second partials there are
$$
 X_{ss}=-\frac{\alpha'_j}{\sigma C}n_j,\qquad
 X_{rr}=-\frac{C K_w(\phi)}{\sigma\alpha'_j} n_j .
$$
Here prime denotes $\phi$ derivative, $n_j$ is the horizontal outward unit normal, and $K_w$ is the common trigonometric polynomial with coefficients immediately after the scale in the original packed vector, in frequencies $0,4,\dots,24$. These formulas follow by differentiating the waist jets of the parent quintic. The metric of each has identity value and vanishing first partials, so the same holds for $g$. The curvature of $g$ there is $K_w/\sigma^2$. Indeed in the high dimensional realization by the tuple of controls with square-root weights both second derivatives are normal, the mixed one is zero, and the Gauss products add with the weights.

Use [the actual full-turn enclosure](https://github.com/Rogerhu12/math-research-public/blob/37fd3f28ad21a7325244423e62032454355eb772/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/37fd3f28ad21a7325244423e62032454355eb772/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48967736832, archive 16614146482 SHA-256 a6fded86f52ce19033005950c69e0ed028e26bcbc0964450580fc2ce28d39d9a, germ.json SHA-256 4e4cf8065dd095a2a3b86bf468528c10e089b966e1fa00215a14ff002c7d5fcf, with the same arrow-1.npz as in the preceding proof. With $R=.298725$ this gives for **all** waist labels and times
$$
 .00767853<\alpha'_t<3.320922,\quad
 \frac{R\alpha'_t}{\sigma C}<.978032,\quad
          \frac{RC|K_w|}{\sigma\alpha'_t}<6.295031 .                \tag{1}
$$
These are upper tests. In particular the last estimate alone would not establish a focal excess. For the computation use 4096 equal intervals per quadrant. On each interval take the hull of the turning rates at all the actual time nodes on the first half; the rate on each time segment is their affine interpolation. Positivity is tested before dividing. The other half follows by exchange. The same computation integrates $\sigma C\cos(\alpha_0)(\alpha_{t_1}-\alpha_0)$ over the first quadrant and gives $[-.0082\pm .0000564]$ for the derivative of the initial physical horizontal intercept in the **fractional first interval** parameter. This also gives a genuine nonconstant last interval under exchange.

## A fixed analytic intrinsic belt

Near $r=0$ prescribe
$$
           g_b=dr^2+a(s,r)^2 ds^2,\qquad
       a=1-\frac{K_w(s/(\sigma C))}{14\sigma^2}\,r^2 .
$$
This metric is real analytic, periodic and even in $r$, with curvature $K_b=-a_{rr}/a$. Its first jet at $r=0$ agrees with the previous mixture. Write the desired second form in the order $s,r$ as $l,m,n$ with respect to the horizontally outward normal there. The actual Cauchy data for each time are
$$
    l=-\alpha'_t/(\sigma C),\quad m=0,\quad n=(K_b a^2+m^2)/l .
$$
Use the last equation everywhere to eliminate $n$. The two Codazzi equations
$$
         \nabla_r b_{ss}=\nabla_s b_{rs},\qquad
         \nabla_r b_{sr}=\nabla_s b_{rr}
$$
are resolved for $l_r,m_r$ with analytic right sides in $(s,r,l,m,l_s,m_s)$ where $l\ne0$. The analytic Cauchy theorem gives a solution on a common positive width. In detail, on each of the finitely many time pieces the input is jointly analytic in $s$ and the affine time parameter and extends across its endpoints. Treat that parameter as an additional tangential variable, which is never differentiated on the right. The strict bound in (1) and compactness give a finite covering of the initial cylinders. Local analytic uniqueness glues the solutions, makes them periodic and gives equality at shared time endpoints by the same theorem without the parameter. We may shrink to one fixed width.

For actual positions, prescribe $F(s,0)=\sigma O_t(\phi)$ and $F_r(s,0)=e_3$ from the linked construction, and use the outward normal. The entire initial frame satisfies the tangential Gauss–Weingarten equation by these first jets and the values of $l,m$. Solve the frame and position equations in $r$. Their tangential equations propagate by commuting the derivatives, since Gauss and both Codazzi equations hold and the connection is torsion free. This gives periodic genuine positions with no period left to impose. Reflection in the horizontal plane accompanied by $r\mapsto-r$ gives the same initial problem, so the two halves are compatible. The axial symmetries follow by the same uniqueness. At the waist the two absolute focal ratios are bounded by .978032 and $6.295031/7<.900$. They stay strictly below one on a common positive width by continuity.

## One closed motion and the two disjoint exact ends

The analytic isometric belt and the old angle motion agree to first order everywhere on the common waist. Their difference $D$ is $O(r^2)$ with first derivatives $O(|r|)$ uniformly in $s,t$. Change to the exact belt near the waist by adding $\chi D$ to the old positions. Use $\chi=1$ for $|r|\le h\exp(-M)$, zero for $|r|\ge h$, and a smooth step in $\log(h/|r|)/M$ in between. Then
$$
             |r\chi'|+|r^2\chi''|\le c/M .
$$
Take $\hat g=g+\chi(g_b-g)$ on this same neighborhood. It is a single positive metric and unchanged away from the belt. As $h\to0$ the metric changes uniformly by $O(h^2)$ and the positions converge uniformly in $C^1$. Second derivatives in the transition are the convex mixture of the old and exact ones plus $O(1/M)$. At the waist their first derivatives and unit normals agree. Hence the normalized second forms close to it are within $o_{h\to0}(1)+O(1/M)$ of convex mixtures of the two waist second forms in the same orthonormal basis. The old strict focal inequalities and (1) with the factor $1/7$ give a common margin. Choose $M$ large and then $h$ small. This retains the strict focal tests with radius $R$ on the changed set.

Use the [exact polar construction and near-pair argument](./R940-exact-isometries-at-both-poles-for-the-actual-metrics-of-the-118-interval-path-and-five-cubic-spheres.md) separately at both poles. They are disjoint from the new belt, so the original mixed metric still applies there. Both changes are uniformly small in $C^1$ with the required near-pair focal bounds. The same compactness proof for pairs with distinct limiting labels and the geodesic chord proof for coincident limiting labels retain any fixed tube radius strictly between .29872 and .298725 by taking the widths small enough. The strict global 1460 ppm test persists by compactness and uniform closeness of the metric and first derivatives. The same holds for the initial diameter and the two displacements at a fixed late witness of the preceding proof. This proves the simultaneous assertion. All the exact widths are positive for the resulting object. No passage to shrinking widths yields the requested global accuracy.