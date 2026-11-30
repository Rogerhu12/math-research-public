# The opposite meridian of the scale-four shell restricts upper-cap translation

In the [fixed scale-four reference](R938-motion-forced-on-the-upper-hard-cap-of-the-scale-four-reference.md) let $B_- =(-1,0,-1)$ be the marked lower disk's material point with $u=-1,v=0$. Let $U_-$ be the terminal image of the upper material label $s=.505,p=\pi$. Every exact isometric completion of this reference with the required reach satisfies
$$
 (U_-)_x < .136 .
$$
The example $Q(t)=R_y(t),\ b(t)=(.74t,0,-.62t)$ in the [positive-meridian construction](R938-the-forced-meridian-and-a-large-inclined-upper-cap-at-scale-four.md) has $(U_-)_x>.51$. It clears the whole opposing hard disks and realizes the other meridian with controlled curvature, but cannot complete the intervening shoulder isometrically with the required reach. The conclusion concerns the registered negative meridian in the full original metric.

Along the negative meridian from $B_-$ to $U_-$ the lower developing coordinate stays to the left of the bend and all three small marks. On the upper shoulder the coordinate is $-(s-a(s)/16)$, where $s-a(s)/16$ increases from a value exceeding $.50$. Throughout any portion where the initial cylindrical transformation can act, the abscissa is below $-.9$. The hard cap and the upper part where marks could have a matching abscissa lie outside the lower material disk carrying those marks. The initial reference equals the unbent surface locally along this whole arc. In a sufficiently small angular neighborhood it is reflection symmetric about $p=\pi$. Hence $g_{sp}=0$, $\partial_sg_{sp}=0$, $\partial_pg_{ss}=0$ there on the meridian. Its Christoffel symbol $\Gamma^p_{ss}$ vanishes, and arc-length parametrization removes $\Gamma^s_{ss}$ as in the positive-meridian proof. Its initial unit spatial tangent from $B_-$ towards the annulus is $-e_x$, including at terminal time since this end is in the unmoved flat part. The registered arc length is less than $1.954$ by the *unbent* estimates in the reference proof: the upper part costs less than $.511$, the two quarters less than $.952$, the vertical middle less than $.486$, and the terminal radial part is $.005$. The first three inequalities are strict. Replacing the positive abscissa by its negative preserves the norms of all unbent velocities, and $\cos(2p)=1$ on both arcs.

The initial whole-image diameter gives a reach radius at least $r=.26094$. For unit-speed length $L$ a geodesic has spatial curvature at most $1/r$. Its initial angle to $+e_x$ is $\pi$. If $L\le r\pi$ its net projection is at most $-r\sin(L/r)\le0$. Otherwise the first $r\pi$ arc projects by at most zero and the remaining arc projects by at most its length. It follows that
$$
 (U_-)_x\le -1+\max(0,1.954-.26094\pi)<.136 .
$$
The strict estimate uses only $\pi>3.14$. At the stated terminal pose, writing $a=.505-.505^3/48$ and $h=.505^2/4$ gives $(U_-)_x=.74-a\cos 1+h\sin 1>.74-.505(.541)+.063(.84)>.51$. No uniqueness assumption for geodesics is needed. A bound on the three metric components alone does not control their first derivatives. This proof does not transfer the registered-geodesic conclusion to an approximate metric.

More generally write $d=U-B$ for either registered hard meridian, and let $T_0,T_1$ be its physical initial and final unit directions, oriented towards the upper disk. For a chosen constant unit vector $e$ set $f(z)=\arccos z-\sqrt{1-z^2}$. On two disjoint end intervals integrate the two endpoint angle estimates. This gives
$$
 e\cdot d+r\{f(e\cdot T_0)+f(e\cdot T_1)\}\le L
$$
whenever $L\ge r[\arccos(e\cdot T_0)+\arccos(e\cdot T_1)]$. The latter follows for both meridians here even with $r=.28$: each unbent turn spans horizontal and vertical distances exceeding $.299$, their material lengths exceed $.47$ each by the registered speed bounds, and the top and middle contribute more than $.49$ and $.47$ respectively. For the positive meridian the published sharper lower bound is $1.926$. A required lower reach radius applies in the inequality; $.28$ may be used as an independent design radius. These signed projections let all rigid rotations and all translations vary during the next physical trial. Each test uses its two actual end labels and directions.

## A terminal exclusion with the radial metric tolerance

For the particular terminal pose $Q=R_y(1)$ and $b=(.74,0,-.62)$, with its original upper material registration, there is also an obstruction when the radial Gram component merely satisfies its required relative error $10^{-6}$. The other parts of the shoulder may change freely. The following argument uses actual shortest curves and hard surfaces. It makes no estimate on the connection of a perturbed metric.

Put $e=(a,0,1/2)$ with $a=\sqrt3/2$. The original negative meridian provides a path of length at most $1.954\sqrt{1+10^{-6}}<1.954001$ from $B_-$ to $U_-$. The terminal formulas give $(U_-)_x>.51$, $(U_-)_z>-.17$ and
$$
 e\cdot(U_--B_-)>1.51(.866)+.83/2>1.722 .
$$
Write $d=.505/4$, $n_h=2d/(1+d^2)>.248$ and $n_v=(1-d^2)/(1+d^2)>.968$. An initial unit normal to the regular upper disk at this label is $(n_h,0,n_v)$. Its terminal rotated unit normal $N$ satisfies
$$
 e\cdot N=(a\cos1-\tfrac12\sin1)n_h+
             (a\sin1+\tfrac12\cos1)n_v>.974 .
$$
Here $.841<\sin1<.842$ and $.54<\cos1<.541$. The terminal angle of any incident unit tangent to $e$ is at least $\beta=\arcsin |e\cdot N|$. Consequently a terminal interval of length $r\beta$, for $r=.26$, contributes a loss relative to the maximal unit projection of at least $r(\beta-\sin\beta)>.095$. Indeed $\arcsin(.974)>1.34$ and the function $x\mapsto\arcsin x-x$ increases.

Take a shortest arc in the induced metric of a hypothetical regular closed completion from $B_-$ to $U_-$. It is a $C^2$ geodesic by the local variational equation and has physical curvature at most $1/r$. Let $W$ be its first exit from the actual lower material disk. Its material coordinates obey $u^2+v^2=R^2$, $R=1.005$. The true hard boundary has no mark at $W$.

* For $-.94\le u\le-.1$ set $w=u+1$. The exit lies on the horizontal piece. The initial arc's length minus its $e$ projection is at least $\sqrt{R^2-1+2w}-aw$. This concave function has its minimum on $[.06,.9]$ at an endpoint, and both endpoint values exceed $.30$. Adding the remaining projection already puts the total above $1.954001$.
* For $-.1\le u\le.7$, $|v|>.72$. Both endpoints have $y=0$. The sum of the two spatial chords through $W$ is at least $\sqrt{|U_--B_-|^2+4v^2}$: in the vectors from $B_-$ to $W$ and $W$ to $U_-$ give the two $y$ components the same sign and apply the triangle inequality. This bound exceeds $\sqrt{1.722^2+4(.72)^2}>1.954001$ for any exit height.
* For $u\ge.7$ the exit is on the terminal straight ray with $J(u)=J(1)+(u-1)\sin\Theta>.60$. The bound $J(1)>.901$ is recorded in the [actual endpoint comparison](../notes/2026-11-30-r938-nineteen-exact-comparisons-for-the-real-upper-cap-meridian.md). For every displacement $v_0$, $|v_0|\ge(a,0,-1/2)\cdot v_0$. Applying it to $v_0=W-B_-$ shows that the initial arc loses at least $J(u)$ relative to its $e$ projection.

There remains $u<-.94$, giving $|U_--W|>1.45$. A shortest arc of length below $1.954001$ heading to this exit cannot first encounter a mark. Before and after such a point the two horizontal displacements alone cost more than $.44+.38$, since all marked abscissae lie in $(-.556,-.417)$. It likewise cannot visit the bending strip before this exit, since reaching $u=-.1$ and returning would already cost $.9+.84$. The entire initial arc lies in the horizontal plane and is straight. Its length is $s=\sqrt{R^2-1+2w}$ and its unit tangent $T$ has $T_x=z=w/s$. If $w>0$, then $s>2z$ and $z<.17$: the quotient $w/\sqrt{R^2-1+2w}$ increases on $[0,.06]$. The tangent at this first exit is also the starting tangent of the remaining arc. The two end intervals of that remaining arc fit disjointly, because $r(\arccos(az)+\beta)\le.26(3\pi/2)<1.45$.

Let $f(c)=\arccos c-\sqrt{1-c^2}$ as above. The initial straight segment and the turn after $W$ lose at least
$$
 s(1-az)+r f(az)\ge r f(0)>.148 .
$$
For $z\le0$, $f$ decreases so this follows at once. For $z>0$, convexity gives $f(az)\ge f(0)-az$ because $f'(y)=-\sqrt{(1-y)/(1+y)}$. The remaining term is nonnegative by $s>2z$ and $2(1-.17a)>ra$. Adding the separate upper endpoint debit gives total length exceeding $1.722+.148+.095>1.954001$. This exhausts every possible first exit. It uses the lower hard disk's actual flat pieces, boundary ordinates and terminal straight ray. The rounded generator between them enters the middle-exit bound only through its unaltered $y$ coordinate. Both the analytic terminal hard disks and the registered terminal Hermite primitive satisfy these particular comparisons.

For a different rigid upper pose and registration, the same shortest-path test can be evaluated with its own $U,N$. For each exit, a first lower bound is $|B_--W|+|U-W|$. At a flat, mark-free exit reached by a straight initial segment, a further lower bound is
$$
 s+e\cdot(U-W)+r\{f(e\cdot T)+\arcsin|e\cdot N|-|e\cdot N|\}.
$$
It applies when the corresponding end intervals fit. A possible encounter with a mark or another piece before that exit must first be included as a different branch or excluded by its cost. Each test direction supplies a lower bound for that same exit. To rule out the pose, the lower bound must exceed the available material length for every admissible exit. The proof above establishes this conclusion only for the displayed pose; the upper rigid parameters in the coupled shoulder solve remain free.
