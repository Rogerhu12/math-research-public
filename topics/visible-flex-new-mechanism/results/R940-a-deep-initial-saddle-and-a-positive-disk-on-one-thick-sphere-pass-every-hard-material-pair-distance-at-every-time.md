# A fixed-radius sphere with a deep saddle passes the whole initial-distance test for both moving hard patches

There is a smoothable complete initial sphere and a full-time geometric family carrying a positive disk and a broad negative-curvature rectangle with their own exact metrics. The $C^{1,1}$ spheres have reach at least $.465$, $D_0=4.630$, and ten marked points with displacement at least $1.47205$ after all rigid motions. The family has distinct unmarked images on an open terminal interval. For an appropriately small relative $C^2$ smoothing, the initial diameter stays below $4.631$ and the reach stays above $.464$ at all times.

On that same complete smoothed initial sphere, every two material points of the union of the two prescribed patches satisfy
$$
 d_{\Sigma_0}(p,q)\ \ge\ |X_t(p)-X_t(q)|\qquad(0\le t\le1).
$$
This is a necessary distance test for a global common metric. The metric on the open complementary annulus still has to be matched. The preceding [moving-radius sphere](R940-a-complete-sphere-with-two-isometric-patches-of-opposite-curvature-has-a-global-normal-tube-and-opposite-signed-bending-integrals.md) had a sizeable numerical shortcut; the estimates here use a different initial sphere.

## Physical input and thickness

Keep the preceding analytic upper disk $H=1/16$, $q=27/500$ and the lower sine-translation saddle with amplitude $.06$, scale $.92$ and material rectangle $[-.72,.72]\times[-.75,.75]$. The new upper eigenvalue is $\lambda=6-17t/3$, the lower parameter is $\mu=10-9.9t$, its depth is $h=3.23-1.85t$, and its physical rotation around the vertical axis is $\pi/8+9t/4$. Set the containing-core sphere radius to $b=1.85$ throughout, its central ordinate to $c_z=-1.12+.60t$, and its outer offset to $R=.465$.

Using these values, intersect the whole ball with the upper-disk inward-center support half-spaces and with the epigraph of the whole lower inward parallel. Take the $R$-offset. For every time, all upper inward centers have squared clearance $b^2-|A-c|^2>.02$, lower retained centers have clearance $>.05$, and the upper supports stay separated by $>.01$ from the entire part of the sphere below the maximum lower ordinate. Every lower inward center on the sphere or within it has support $>.005$ relative to $c$. The same global normal-inequality proof as for the preceding sphere applies with $R+r_s>1.228$ and $b e\sqrt{100.01}<1.111$. It gives the stated reach, radial topology, two analytic hard collars and relative smoothings for the entire family.

Initially the two equatorial centers $c\pm be_y$ survive all constraints. At the terminal end $c\pm be_x$ survive them. Thus the initial and terminal diameters are both $2(b+R)$. Their unique minimum enclosing ball centers are $c$ at the respective times. Initially every upper center support relative to $c$ exceeds $.5$; the whole ball $B(c,.5)$ also satisfies the sphere and lower constraints. Hence the minimum radial distance from the enclosing-ball center to the initial boundary is at least $.965$. At the last time the upper origin is a boundary point at distance $.52$. The same distinction holds on a terminal interval. Compactness of the relevant rigid motions makes the noncongruence stable under sufficiently small Hausdorff perturbations.

Four antipodal upper pairs have angles $\pi/2,5\pi/8,3\pi/4,7\pi/8$. A lower antipodal pair has representative $(-.72,.75)$. Their pair masses are $.225,.065,.025,.025,.66$. Centering separates horizontal and vertical covariance. For the horizontal $2\times2$ block $C$, its nuclear norm is $\sqrt{\operatorname{tr}(C^TC)+2|\det C|}$; add the absolute vertical covariance for the full $O(3)$ problem. Directed quadrature gives $1.4721\pm .0000493$. Relative smoothing keeps every one of these true marks.

## All mixed boundary paths

Fifteen closed physical balls are strictly in the initial solid. Their centers and radii appear in the [directed source](../scripts/r940_build_the_deep_initial_saddle_and_certify_all_mixed_rim_paths_by_fifteen_actual_enclosed_balls_on_one_fixed_radius_sphere.py). For each $B(o,a)$, the containing sphere includes $B(o,a-R)$, all positive support planes contain it, its center is in the lower epigraph, and the entire lower inward graph stays at distance greater than $a-R$. The support and lower checks close in 1,841 and 477 boxes, respectively. Strictness lets these fixed balls survive relative smoothing.

Let $p,q$ be opposing boundary marks, $d=|q-p|$, $e=(q-p)/d$, $u=(o-p)\cdot e$ and $v=|o-p-ue|$. If $0<u<d$, every path on the initial surface crosses the plane through $o$ perpendicular to $e$ outside the disallowed open ball $B(o,a)$. This gives the lower bound
$$
  \sqrt{u^2+(a-v)_+^2}+\sqrt{(d-u)^2+(a-v)_+^2}.
$$
Take the maximum over the 15 true interior balls and the bare chord. There are 256 upper angles, 64 stations on each of the four lower edges, and 513 equally spaced times. The checked integer Cartesian coordinates have component error below $.001$. Each mixed pair has at most $.14$ total allowance for initial and evaluated boundary angular gaps, clock gaps and quantization.

For the temporal allowance the sum of the two world speeds is less than 72. For the upper disk treat $\lambda$ and $\lambda^{-1}$ as separate inputs along their true joint path: each partial position norm is $<.20$, by differentiating its formula with $|\xi|\le .054$, $\max(\lambda,\lambda^{-1})\le6$, and $d\ge 1-37q^2$. For the saddle, each corresponding partial norm is $<.05$: the elliptic horizontal derivative is bounded by $.92(.75)(10)(.06)^2/.8$, and the vertical derivative by $.92(.06)/2$. Add the translation and rotation contributions $1.85+2.25(.92)\sqrt{.72^2+.75^2}$. Together these yield the required bound using $|(\lambda^{-1})'|\le51$, $|(\mu^{-1})'|\le990$. The remaining angular allowances are twice the intrinsic half-cell arcs at each end. The mixed comparison is strict by $>.01$ over every one of the 65,536 boundary rectangles and the complete time interval.

## Both same-side families

On the initial smooth surface the injectivity radius is at least $\pi\rho$, $\rho=.464$. The curvature bound gives the conjugate-radius bound by comparison, and the shortest closed geodesic has length at least $2\pi\rho$ by Fenchel and the normal-curvature bound. Klingenberg's formula gives the claim.

Each hard domain is intrinsically geodesically convex in the local sense needed here: a length minimizer within the patch between boundary endpoints is a geodesic. The upper disk has positive inward geodesic curvature on its round material boundary since $1-3q^2>0$. In the rectangular patch the Christoffel entries $\Gamma^y_{xx}=p' q/(1-p^2q^2)$ and $\Gamma^x_{yy}=p q'/(1-p^2q^2)$ point to the interior along each respective side, and its corners have angle less than $\pi$. A pair with an in-patch path shorter than $\pi\rho$ therefore has the true patch geodesic as its globally minimizing path on the whole initial surface. Its intrinsic length bounds all future bare chords because the hard metric is exact.

For all other boundary pairs use the free complement. The upper projected rim is strictly convex (256 directed intervals for its turning determinant; its simple winding also follows from the graph). The lower projection is a rectangle in fixed rotated horizontal coordinates. Two solid horizontal disks prevent a free excursion from using the other vertical boundary branch without a large length cost:

* For $|v|\le1.73$ the point $(.81v,-2.20)$ belongs to the core and is strictly within $R$ of $(v,-2.40)$. The latter disk lies in the physical solid. Every upper hard point has $z\ge-32(6)q^2>-.560$. A free path that crosses the interior upper projection must pass below this disk, at a two-leg cost exceeding $3.68$, while every future upper chord is at most $64q=3.456$.
* For $|v|\le1$ the point $(v,-1.65)$ is interior to the core. Initially every lower retained point has $z\le-3.23+.92(.06)(10)/2<-2.95$. A free path that enters the lower projection from the upper branch has length exceeding $2.60$, while all future lower chords are below $1.92$.

The two physical plane checks take nine interval boxes. Vertical sections of the core are intervals with a convex horizontal footprint: intersect the convex upper core with the epigraph strictly below its upper surface, as certified by the separated constraints. The same interval property holds for its outer offset: at a physical horizontal coordinate $v$, eligible core coordinates belong to the convex set $\pi(K)\cap\overline B(v,R)$, and their intervals enlarged by the vertical ball sections form a connected union. Within a hard projection the corresponding upper or lower boundary is the actual analytic graph. For small relative smoothing the same exclusion follows from the strict interior disks and the true graph collar around each rim: away from that collar the remaining compact boundary is separated from the solid slab on the hard side.

A free path that stays outside its hard projection has horizontal variation at least the shorter planar boundary arc $a$. Indeed nearest-point projection onto the closed convex planar domain is nonexpanding and maps the exterior to its boundary. The actual spatial path then has length at least $\sqrt{a^2+(\Delta z)^2}$. The upper material straight-chord competitor at boundary angular separation $\delta$ has exact length
$$
 U(\delta)=64q\sin(\delta/2)\,[1-q^2(2+\cos\delta)/3].
$$
For two lower labels the material straight chord gives $U\le .922|\Delta(x,y)|$. These are upper bounds for all future world chords. At each sampled pair either the near test passes with room for both endpoint arcs, or the planar perimeter comparison passes after both initial and future endpoint allowances. The perimeter lower bounds are integer sums of directed Euclidean chords. The final squared comparisons are integer comparisons.

| Boundary | Stations | Near rectangles | Far rectangles | Smallest finite surplus after endpoint allowances |
| --- | ---: | ---: | ---: | ---: |
| Upper | 2,048 | 581,632 | 1,516,544 | $.0197550$ |
| Lower | 1,024 | 438,358 | 86,442 | $.3179921$ |

Every far comparison certifies surplus $>.0005$. Near pairs use injectivity. All separator and ball containments persist in an appropriate common relative smoothing.

Finally, decompose any rectifiable path between hard material points into pieces in the hard patches and excursions through their complement. Map each hard portion through its prescribed isometry; its length bounds its future chord. Each complementary excursion has endpoints covered by one of the three comparisons above. The triangle inequality proves the asserted global distance test. Countably many excursions follow by approximation, since their lengths are summable and the prescribed maps on the compact union of the two smooth hard domains are locally Lipschitz in the initial surface distance.

## Records and remaining equation

The new complete physical and mixed-path run 47868489816 has 13 successful jobs, using source d2977abe96bf1899d6841b07d13bb89b769a8dcc / blob c6520751b5d2260bd7bdaaf90bc696c10420717e. The 10,226-point full initial, middle and terminal meshes are artifacts 16081112306, 16082411604 and 16081517365. Their common radial mesh gauge measures physical shapes; the analytic arrays give the prescribed material registrations. The floating mesh fields played no role in the distance proof. The 15 exact interior balls are artifact 16082426566.

The [two same-side proofs](../scripts/r940_certify_the_remaining_both_self_boundary_families_using_injectivity_projected_perimeters_and_physical_solid_separators.py) are source 00c99956ff498d68955bc237a2b9e1e1ff1fbe5c / blob 540af5fba0b0875a4964975b4aff3cd12cda4f5a. The planar separator succeeded in job 146803399066 of run 47869114734. Its other two jobs stopped at an Arb-to-Python-integer conversion before any distance comparison. Run 47869532783 resumed just those two jobs, with independently checked integer proposals, and both succeeded. The remaining task is a common metric on the genuine connecting annulus at every time, including its boundary registrations and its area density.
