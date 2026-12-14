# A fixed outer shoulder and one diagonal rule out the original active disk even at the middle of the U

The [one-sided opening U](R940-two-entire-shoulder-disks-close-at-the-initial-metric-on-a-macroscopically-opening-U.md) solves both left shoulder disks. Its **genuine initial metric** on the remaining right disk cannot be continued to the prescribed last pose, even if the right waist is reduced to its middle circle at $z=0$. A particular path from the fixed left meridian to a moving right mark gives a common-target lower bound greater than **6.6 ppm**; with the retained right height $.40$ the lower bound exceeds **550 ppm**. Both are strict on the suitably smoothed, actual closed examples. A second argument proves exact locking on any taller version with the same connected positive-curvature shoulder. Changing the bend radius, height and straight length can make the whole family of diagonal path tests below pass at one ppm while preserving a thick full carrier and both macroscopic motions. To address the actual disk extension one must also change its rigidity or change its prescribed boundary motion.

## A path on the actual initial disk

Use the notation of the opening construction, put $R=a+1$, $w=W-Z$ and let $x\in(0,\gamma)$ be angular length on the initially circular outer shoulder. The initial outer profile, measured from the top of the fixed vertical wall, has angular metric coefficient $R$ on $-w\le v\le0$ and $J(v)=a+\cos v$ on its upper meridian, $0\le v\le u\le\pi$. At the fixed cross section just before the active bend take the point $A$ at meridian coordinate $u$. Take the material foot $B$ on the moving outer wall at height $Z$ and initial angle $x$ further along the bend. Join them by making angle a linear function of transverse arclength. This gives the physical initial path length
$$
 L=\int_{-w}^u\sqrt{1+x^2J(v)^2/(w+u)^2}\,dv,\qquad
 L^2\le (w+u)^2+\frac{x^2}{w+u}
  [wR^2+(a^2+\tfrac12)u+2a\sin u+\tfrac14\sin(2u)] .
$$
At the final pose this portion of the outer wall is straight, and its same labels have the same arclength from the fixed cross section. The fixed shoulder point is $1-\cos u$ nearer the center, at height $W+\sin u$. Thus their final spatial chord has squared length
$$
 C^2=(w+\sin u)^2+(1-\cos u)^2+(Rx)^2 .
$$
These formulas are for the limiting shape. On the actual regularization, start at the stationary material plane $\sigma=H+a(\pi-\gamma)-2h$ and end at the corresponding outer arclength label a further $Rx$ along the circle. Since $x<\gamma$ the final foot lies in the released straight part with strict end margins. Use the actual rounded meridian arclength above the waist, with the initial angle affine along that arclength. The metric lengths and endpoint positions converge uniformly on the indicated compact ranges by the explicit pipe parametrization. Strict numerical witnesses therefore persist in a fixed true smooth example.

The [directed script](../scripts/r940_price_the_fixed_shoulder_to_active_wall_diagonals_on_the_opening_U.js) gives the following in the limit. For any common comparator with relative Gram error $E$, preservation of these two actual marks implies $C^2/L^2\le(1+E)/(1-E)$, independent of the rest of the last disk.

| Retained right height $Z$ | $u$ | $x$ | Upper bound on initial path | Lower bound on terminal chord | Lower common error |
|---|---:|---:|---:|---:|---:|
| $0$ | $.21$ | $1.395$ | $4.91396804$ | $4.91400094$ | $6.69$ ppm |
| $.40$ | $.64$ | $1.39$ | $4.89640917$ | $4.89911133$ | $551$ ppm |

An initial isometric disk with any other implementation of its interior has the same path length. The marked witnesses lie in the two prescribed parts, and consequently all the world geometry of the free terminal disk may be changed in this exclusion.

## An exact threshold for this test family in the limiting profile

Expanding the squared chord minus the upper path bound at small $u>0$ gives
$$
 \frac{u^3}{3}\big(Rx^2/w-w\big)+O(u^4).
$$
Conversely if $w^2\ge Rx^2$, **every** such affine-angle path has length at least its final chord, at every $u\in[0,\pi]$. To check the actual length in this converse, use the triangle inequality for the integral of $(1,xJ/(w+u))$ to get $L^2\ge S^2+x^2(R-\Delta/S)^2$, with $S=w+u$ and $\Delta=u-\sin u$. Its difference from $C^2$ is bounded below by
$$
 2\Delta(S-Rx^2/S)-\Delta^2-(1-\cos u)^2
 \ \ge\ 2u\Delta-\Delta^2-(1-\cos u)^2
 \ =\ u^2-4\sin^2(u/2)\ \ge0.
$$
The same bound works at intermediate times between the initial and last poses. The outer rail after the fixed seat has arclength $Rx$ to the mark. Its projected displacement from that seat has norm at most $Rx$ and nonpositive component along the initial outward radius, since the turn is convex and within $\pi$. Including the inward displacement of the fixed upper point therefore gives the same upper chord bound. These are tests of the stated paths; the intrinsic shortest distance might be smaller.

For a real retuning take $a=2.02,H=3.72,W=2.46,\gamma=1.4$. The initial diameter is below $9.957$, the reach can again exceed $.997$ (core radius $2.02>2$), $\delta_{\rm mat}>3.0725$ and $\delta_{\rm E}>1.56$. The two waist marks have initial terminal arguments $1.18,.12$; both are on the hard pieces. Now $W-.025=2.435>\sqrt{3.02}\,1.4$. Hence the entire ideal family with $0\le Z\le.025$, $0\le u\le\pi$, $0\le x\le1.4$ passes. The smoothed path lengths and chords are uniformly close and $L\ge2.435$. Choosing one sufficiently small smoothing makes every actual path in this parameterized family pass with any assigned positive relative allowance, including one ppm. This is a geometric retuning on the actual carrier, not an inverse for its common-metric disk equation.

## Why the exact disk also locks at arbitrary height

In the initial pipe take an interior angular interval stretching from the literally fixed left portion to a compact interval of the active bend, entirely inside the range where the actual smoothed initial spine has constant curvature $1/a$. On its outside choose the thin open upper shoulder $0<z-W<\eta$ in the $Q_\eta$ transition. The product parametrization on this open set is analytic, and both principal curvatures have the same strictly positive product. The angular circles have a nonzero horizontal normal component, and the curvature of the meridian $d^2+Q_\eta(W-z)=1$ is positive there because $Q_\eta''>0$ and $d>0$. This connected positive corridor extends all the way down to $z=W$ in its closure.

Any $C^2$ isometric immersion of the actual initial metric is smooth on this corridor. Locally choose a height direction close to the surface normal. Its covariant Hessian is definite, and it satisfies the uniformly elliptic local Darboux equation
$$
 \det(D^2f-\Gamma\,df)=K\det g\,(1-|df|_g^2).
$$
Taking a smaller disk gives definite eigenvalue bounds; the interior elliptic Monge–Ampère regularity theorem followed by Schauder bootstrapping applies. Applying this to three independent nearby height directions gives smoothness of the immersion. The positive-curvature relative rigidity theorem of Ghomi and Spruck now applies on the connected open corridor. The two immersions have the same mean-curvature orientation there because they coincide on a fixed open piece and the sign cannot change in a positive component. Agreement on that open piece fixes the entire corridor. One may alternatively use analytic elliptic continuation on the displayed analytic metric. See [Ghomi and Spruck, Theorem 1.1](https://arxiv.org/abs/1805.02580) and [local positive-metric regularity via Darboux](https://doi.org/10.1017/S0004972700028653).

Letting $z\downarrow W$ now fixes each material foot $(p_0,W)$ of the upper outer edge, including those directly above the active interval. For the corresponding retained point, with any $0\le Z\le W$, the initial wall supplies a vertical path of length exactly $W-Z$. The prescribed terminal point is $(p_1,Z)$, whose distance to that fixed upper foot is $\sqrt{(W-Z)^2+|p_1-p_0|^2}$. Some $p_1$ differ from $p_0$: choose a short open arc which lies in the initial radius-$a+1$ outer circle and whose terminal arclength labels lie strictly in the straight distal segment. Its initial and terminal curvatures are different. This contradicts equality of the intrinsic metric. Only the upper disk is used; the lower disk need not be supplied first. The exact obstruction survives the retuning that defeated the elementary path excess. A replacement disk must interrupt this positive continuation to the old taut vertical generators, move the matching fixed data, or replace the initial geometry of that disk.
