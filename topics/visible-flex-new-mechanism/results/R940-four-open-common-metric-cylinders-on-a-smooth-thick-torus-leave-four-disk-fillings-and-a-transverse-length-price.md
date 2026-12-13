# Four open cylinders in one smooth thick torus and the transverse disk lengths

**Proved.** Change both planar outlines of the [long-waist opening](R940-a-longer-outer-waist-and-two-whole-material-meridians-on-a-smooth-thick-torus-opening-past-three-tenths.md). On the new torus the two complete meridians thicken to open exact strips of width $.06$ crossing the two exact waist collars. Their union has four disk complements. The whole auxiliary closed motion satisfies
$$
 D_0\le9.966,\qquad \operatorname{reach}\ge1.003,\qquad
 \delta_{\rm mat}>3.014,\qquad \delta_{\rm E}>1.090
$$
at the same terminal time for both displacements. The hard part can be retained at every time with an exactly fixed metric. The proposed **auxiliary** disks violate a transverse length condition and must be changed. We specify the cost in terms of physical paths independently of any marking in their interior.

## Creating straight segments of sufficient length without a curvature jump

Follow the previous support construction with $R=3.92$, $a=2.055$, $q=5.07$, still using angular convolution radius $10^{-4}$ and adding $.001$. The common raw perimeter is between $22.005$ and $22.006$; the values at $b=2.075,2.077$ lie in $(22.003,22.004),(22.0068,22.0069)$ respectively by the same arcsine series. The smoothed interpolants $E_t$ contain the radius-$2.056$ disk, are contained in the radius-$(3.921+1.15t)$ disk, and have $x$ intercepts $a_t$ with
$$
 2.056\le a_0\le 2.056392,\qquad
 5.070493\le a_1\le 5.071,\qquad a_1-a_0>3.014.
$$

Let $\nu=.0001$. Choose $f$ smooth convex on the line, with $f=0$ on the negative half-line and $f'$ increasing strictly from zero to one on $(0,\nu)$, constant one thereafter. For example take $f''$ proportional on that interval to $\exp[-1/(s(\nu-s))]$ with integral one. For a reflection-symmetric convex body $E$ define
$$
 E[l]=\{(x,y):(x,f(|y|-l))\in E\}.
$$
It is convex because every vertical fiber of $E$ is centered and $y\mapsto f(|y|-l)$ is convex. It has a vertical straight part $|y|\le l$ at each $x$ tip. For a smooth strictly convex initial $E$ with positive curvature the new boundary is smooth: near a tip use $x$ as a smooth function of the new $f$ coordinate, and elsewhere use the inverse wherever $f>0$. In the inverse argument $f^{-1}(v)+l$ is a pure vertical translation by $l$ of the upper boundary for $v>0$. The two straight parts thus give
$$
 \operatorname{per}(E[l])=\operatorname{per}(E[0])+4l.
$$
Here $E[0]$ lies between $E$ and its Minkowski sum with the vertical segment of half-length $\nu$, since $s-\nu\le f(s)\le s$ for $s\ge0$. Perimeter monotonicity follows by integrating planar supports. The perimeter increase at $l=0$ lies in $[0,4\nu]$. Choose $l_t$ to give exactly $.14$ more perimeter than $E_t$. Then $.0349\le l_t\le.035$, and $l_t$ depends smoothly on $t$. Indeed the smooth local boundary charts just described vary smoothly, including at the straight parts. The new outer outline $D_t=E_t[l_t]$ retains $a_t$ and has radius at most $3.9561+1.15t$.

For the inner hole $D_i$, apply this same construction with $l=.031$ to the radius-$.004$ disk and add the disk of radius $2.008$ by Minkowski sum. The resulting smooth convex body has $x$ intercept $r_i=2.012$, contains the radius-$2.012$ disk, lies in the radius-$2.0431$ disk, has straight vertical tips on $|y|\le.031$, and has a supporting interior radius-$2.008$ disk at every foot. Smoothness of this outer parallel follows from convexity and regularity of the outward normal map.

## Rolling on both complete surfaces and the open common part

Keep $H_t=.12+(a_1-a_t)/2$, $B_t=3.98+2t$, $s=1.003$. In the preceding construction (1) replace $d_t$ by the signed distance to $D_t$ and $r_i-\rho$ by **minus** the signed distance to $D_i$. The common smooth maximum rounding width may be any sufficiently small positive number at most $10^{-4}$, fixed throughout. The compact smooth family of boundary curves has a uniform normal coordinate neighborhood by the inverse function theorem and compactness, so only smooth distances participate in the rounding. The inner and outer smooth joins are separated at the common radius $2.05$ and on an open neighborhood thereof. The upper and lower bounds on $B_t$ needed there and on $|z|\le.11$ hold because $H_t<1.628$, the new outer radius is at most $3.9561+1.15t$, and $B_t=3.98+2t$. The radius-$2.05$ disk stays in the first section through the top. Each horizontal section through the core is again a convex disk minus a convex hole with common interior center. As in the earlier proof both ends close on smooth flat annuli.

Here is the inner rolling check without a circular hole. If a foot in the inner transition has planar coordinate $p$ at distance $u$ from $D_i$, write $n$ for the outward normal of its projected planar foot. For $q$ at distance $v$ from $D_i$, the interior supporting disk of radius $b=2.008$ gives
$$
 |q-p+(b+u)n|^2\ge(b+v)^2,
 \qquad -n\cdot(q-p)\le -(v-u)+|q-p|^2/(2b).
$$
All core points have $u,v\ge0$. The transition normal is $(-\alpha n,\beta)$, $\alpha\ge0$, of unit length. Convexity of the smooth maximum constraint as a function of the scalar distance and height gives $-\alpha(v-u)+\beta(z'-z)\le0$ for every other core point. Hence the upper bound on the signed normal product is again the squared spatial chord divided by $2b$. The outer constraint remains convex. The core has reach at least $b>2s$, giving the whole tube of the outward offset at $s$ exactly as before.

For $|y|<.030$ near each of the two $x$ meridians, the entire core boundary is a product with the $y$ interval. Indeed the two outlines have the stated straight tips. Near them the signed distances are the corresponding linear $x$ functions. Farther along the top the radial constraints are inactive by convexity and the straight intervals. The sphere constraint is inactive throughout these strips, since
$$
 \sqrt{a_t^2+.030^2+H_t^2}<B_t-.001
$$
by checking endpoints and using convexity in $t$. Thus the entire rounded rectangle at $y=0$ is extruded unchanged in $y$ there. Its normal has no $y$ component, so its offset is an exact product too. No statement about unrelated branches at that same $y$ is needed because the normal map is injective.

The offset meridian length is fixed by the constant $2H_t+a_t$ and the identical corner roundings. Full arclength and $y$ are an isometry on each open meridian strip. Use also the two vertical collars $|z|<.10$ over the new outward and inward planar parallels. Outer perimeter is constant by construction and the inner one is unchanged in time. Their oriented arclength charts with vertical height agree with the strip charts up to fixed Euclidean coordinate changes because their overlaps are actual planes. As before the charts extend to a single smooth material movie. The meridians cut the upper annulus between the collars in two disks since each gives one disjoint essential connecting arc there. Reflection gives the other two disks. Keeping a smaller closed union of the strips and collars if desired gives the same topology and exact metric.

The original diameter, reach and two endpoint arguments now give $D_0\le9.966$, reach at least $1.003$, and marked displacement exceeding $3.014$ by the changed $x$ opening. The terminal diameter exceeds $12.146$, so the quotient Hausdorff displacement exceeds $1.090$. These assertions hold on the actual smooth auxiliary tori.

## Necessary extrinsic change of the four free disks

Consider paths between the two waist circles at height zero. At the first time any such path crosses radius $2.05$. In the core at that radius both constraints are slack except on the horizontal top and bottom. On the **offset**, an inner foot point with outward normal $(-\alpha n,\beta)$ can only decrease its planar radius: before offset its radius is at most $2.0431+10^{-4}$ in the turning region and $p\cdot n\ge2.012$ by containment of the centered disk. Outer side points or their upper corner roundings involving the planar outline have radius at least $2.056-2\cdot10^{-4}$ and the offset cannot decrease it. The spherical constraint and any of its active joins have radial component pointing outward and radius at least $\sqrt{(3.98-.001)^2-1.628^2}>3.6$ before offset. Consequently at radius $2.05$ the physical height is exactly $\pm(H_0+s)$. The same argument works at later times. Initial path length between the two waist sets is therefore at least
$$
 2(H_0+s)>5.26 .
$$

At the final time there is a short material crossing in the plane $x=0$, from the positive outer $y$ tip to the positive inner $y$ tip. The sphere constraint is inactive there. The two tips have normals along the axis, and the signed distances are linear near the active feet along this axis by the choice of rounding width. Before offset the upper half of the rounded rectangle has length at most $2H_1+d_y$, where $d_y$ here denotes the planar radial difference. More explicitly the difference is at most $2.077+.001+.0351-2.012=.1011$, since convolution near the $y$ tip of the terminal raw support leaves the constant $b$ unchanged. Rounding a right angle by a monotone convex arc only decreases its length compared with the two legs. After offset the crossing length is at most
$$
 2(.12)+.1011+\pi(1.003)<3.50 .
$$
This uses the actual top path, with the reflected bottom path giving the same estimate. Therefore any registration mapping each material waist to the same designated waist at both times would need common relative metric error at least
$$
 \frac{5.26^2-3.50^2}{5.26^2+3.50^2}>.386 .
$$
In particular a completion retaining the first auxiliary image and the hard data would have to lengthen every terminal crossing to more than $5.26\sqrt{(1-10^{-6})/(1+10^{-6})}$. The inequality does not require the crossing's interior to be registered in the symmetry plane. It also allows a different initial filling, in which case the initial separator height must be reevaluated. This eliminates the displayed auxiliary caps from consideration as full common-metric solutions; the open exact cylinders and their complement problem remain.
