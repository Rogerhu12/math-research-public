# Intrinsic ball areas exclude every registration of the balanced bent sphere movie at one part per million

**Proved on 2026-12-05.** Fix the uncorrected initial and terminal physical spheres in the [continuous signed-spine construction](R938-a-closed-bent-sphere-preserves-two-polar-metrics-area-and-the-complete-minimizing-pole-distance-through-a-thick-large-motion.md). Allow arbitrary material diffeomorphisms on both complete images and any common reference. The uniform relative metric error is greater than $.00039$. The calculation uses neither the original meridian labels nor an identified pair of poles. A new physical family may change either image. The general intrinsic area comparison below applies without a prescribed rotational reference.

## What two images must share

Write $I_0,I_1$ for the actual metrics. Relative error $\varepsilon$ against one reference under two registrations gives a map between the images which, in both directions, has length Lipschitz constant $k=\sqrt{(1+\varepsilon)/(1-\varepsilon)}$ and area distortion at most $k^2$. At any terminal point $p_1$ and its initial preimage $p_0$, the image of the initial intrinsic ball of radius $d/k$ is contained in the terminal ball of radius $d$. Thus
$$
  k^{-2}\operatorname{area}_{I_0} B(p_0,d/k)
       \le \operatorname{area}_{I_1}B(p_1,d).
$$
On the first surface, suppose $K\le c$ everywhere and the injectivity radius exceeds $d$. On the second assume $K\ge b$ on the indicated ball. For positive $b,c$ with $d\sqrt{\max(b,c)}<\pi$, scalar Jacobi comparison along the radial geodesics yields
$$
 k^{-2} V_c(d/k)\le V_b(d),\qquad V_h(x)=2\pi(1-\cos(\sqrt h\,x))/h .
$$
Indeed the polar area density has initial data $(0,1)$ and satisfies $J''+KJ=0$. Wronskian comparison with $\sin(\sqrt h\,s)/\sqrt h$ gives the two bounds; any cut locus on the upper-bound side only truncates radial integration. In particular the lower bound uses the injectivity radius only on the initial image.

For the closed embedded initial sphere here, the global curvature and normal tube estimates ensure an injectivity radius far larger than $.2$. On a smooth compact surface the Klingenberg injectivity-radius alternative gives the minimum of the conjugate radius and half the length of a shortest closed geodesic. The curvature upper bound gives conjugate radius at least $\pi/\sqrt{1.31}$. The continuous principal curvatures are bounded by $1/.68$ from the proved reach. A unit-speed closed geodesic is therefore a closed space curve of curvature at most $1/.68$, and the total-curvature theorem of Fenchel gives length at least $2\pi(.68)$. For the piecewise smooth $C^2$ join in these spheres, approximate the embeddings on the compact material sphere in $C^2$ by smooth embeddings. The strict Gaussian comparisons used below persist with the stated weakened constants, and the absolute second-form bound remains below $1/.67$. The resulting smooth injectivity lower bound still exceeds $2$. The metrics and their area densities converge uniformly; squeezing intrinsic balls between arbitrarily close radii proves the same comparisons for the original objects. For the classical compact curvature/injectivity alternative see the [Riemannian length-space treatment and its original references](https://doi.org/10.1016/j.aim.2008.10.002).

## Bounds on the actual two spheres

On the initial sphere $a=1$. Its rounded caps have $K\le1$. With cross-section radius $A\ge1$, positive curvature on its central bent part is at most $1/(2A^2)$, since the positive side has $\cos v<0$ and $K= -\beta_s\cos v/[A(1+A\beta_s(1-\cos v))]$. In this last estimate use $|\cos v|/(1+|\cos v|)\le1/2$. The two straight-axis corridors have absolute meridian curvature at most $4(1.32)/[(1-.035)4.25]$, angular curvature at most $1/(A-W\Delta/16)$, and $W<.94,\ \Delta<.035$. Their product is less than $1.30$.

On the terminal image the unique area root has $a<.72$. At the trial $.72$, $\int w=.0675$, $A\ge .72+.28(.0675)\cos(.09)>.7388$ and $c<1.1503$. Also $I\ge a^2$, from $r\ge a\cos\alpha$, $h_a\ge a$ and $\alpha'\le1$. With $S>7.1425$ and $|2m|<.00001$ at the final turn, the area expression exceeds
$$.7388(7.1425-2(1.1503)+4.4(.7388))+2(.72)^2-.00001>7.01.$$
The [directed receipt](R938-a-closed-bent-sphere-preserves-two-polar-metrics-area-and-the-complete-minimizing-pole-distance-through-a-thick-large-motion.md) gives the target below $7.004$, a strictly positive area derivative, and $a>.71416$.

Take $p_1$ at cap parameter $q=.75$ and any azimuth. The whole intrinsic ball of radius $.2$ stays in the belt $.45<q<1.05$: any path exiting it first travels meridian-coordinate length at least $.3a>.214$. Here $\alpha=q-e/2$, $h_a=a$, $r\le a\cos\alpha+(1-a)(.0675)$ and $\cos\alpha>.497$. Thus
$$
 K={\cos\alpha\over a r}
 \ge {1\over .72[.72+(1-.71416)(.0675)/.497]}>1.80 .
$$
The open bounds leave room for the smooth approximation above.

## Numerical size of the obstruction

Use $d=.2,\ c=1.31,\ b=1.80$. The alternating cosine series on this range bounds $V_h(x)/(\pi x^2)$ between $1-hx^2/12$ and $1-hx^2/12+h^2x^4/360$. Also $k^{-4}>1-4\varepsilon$ for $\varepsilon>0$. If $\varepsilon\le.00039$, the left side of the required area inequality divided by $\pi d^2$ is at least
$$ (1-4(.00039))(1-1.31(.04)/12)>.99407,$$
whereas the right side is less than
$$ 1-1.80(.04)/12+(1.80)^2(.04)^2/360<.994015.$$
This contradiction excludes the two unaltered images under every material registration. The [first actual Cartesian trials](../notes/2026-12-04-47449710055-two-fixed-polar-metrics-survive-the-full-sphere-motion-while-the-common-metric-error-remains-large.md) move physical points and consequently require their own test.
