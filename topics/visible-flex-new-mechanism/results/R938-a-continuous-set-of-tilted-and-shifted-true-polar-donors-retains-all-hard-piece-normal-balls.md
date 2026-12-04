# A continuous set of true polar poses preserves the hard-piece diameter and all signed normal fibers

**Proved for two distinct inputs.** The entire exact smaller spherical spindle core and the entire widened ruled spindle with receiving coefficient $P=.5455024611671766$ each have a three-dimensional range of pole positions and a range of proper orientations that can be used with their common, fixed relieved shoulder. Place the upper pole at $C=(a_1,a_2,H)$, with $|a|\le.005$. Use $1.14\le H\le1.17$ for the small core and $1.205\le H\le1.22$ for the widened donor. Map an original upper cap to
$$
 X_{\rm new}(u,s)=C+O\{X_{\rm old}(u+\omega,s)-H_{\rm old}e_z\},
 \qquad O\in SO(3),\qquad e_z\cdot Oe_z\ge\cos(.13).
 \tag{1}
$$
The yaw and material phase have their entire ranges. The lower cap is the actual horizontal reflection of the new upper cap. These transformations preserve the complete hard metrics, second jets in the corresponding coordinates, and individual normal tubes. All four hard pieces jointly lie inside $B(1.25)$ and retain their full signed normal fibers through radius $.25$; in particular the radius-$.25$ tangent balls do not meet a different hard component. Their union has diameter at least $2H$ and at most $2.5$. The angular coordinates and spatial traces at the free interface must be updated using (1). A middle annulus is still required, including its own embedding, full reach and all pairs with the hard pieces. This assertion imposes no central inversion symmetry on that annulus.

## An estimate about the actual pole

Write $Y=X_{\rm old}-H_{\rm old}e_z$, $w=-Y_z$, $b=|Y|$. If a receiver satisfies $w\ge c b^2$ pointwise, then at a tilt $\beta=\arccos(e_z\cdot Oe_z)$ one has
$$
 |H e_z+O Y|^2-H^2
 \le -(2Hc\cos\beta-1)b^2+2H b\sin\beta
 \le \frac{H^2\sin^2\beta}{2Hc\cos\beta-1}                          \tag{2}
$$
whenever the denominator is positive. The vertical projection changes by at most $2b\sin(\beta/2)$. For a signed offset use $Y+dN$ in the latter difference, so its height loss is at most $2(b+|d|)\sin(\beta/2)$. This vertical bound holds for arbitrary roll about the axis and for every material phase. The horizontal displacement of the pole adds at most $|a|$ to the world radius.

For the smaller core use $a_0=.46,b_0=.77,c_0=.075$, $S=(4a_0b_0)^{-1/2}$, $\alpha_* =2\arctan\sqrt{b_0 c_0/a_0}<.684$, and $.94\le h\le1$. The core formula gives $b\le S\alpha<.58$ by the meridian length and $w\ge Sh(1-\cos\alpha)$. Indeed $\cos(\phi/h)\le\cos\phi$ and $d\cos\phi=\cos\alpha$ in its sphere coordinates. Thus
$$
 w\ge\frac{h}{2S}(1-\alpha_*^2/12)b^2>.53b^2 .
$$
Also $d\cos(\phi/h)\ge\cos\alpha-\alpha(1/.94-1)$, whence $w<.226$. For $\beta\le.13$ the denominator of (2) exceeds $.19$ throughout this height range. Consequently the upper cap radius is below $.005+\sqrt{1.17^2+1.17^2(.13)^2/.19}<1.23$. Every post-tilt cap point has height $>1.14-.226-2(.58)\sin(.065)>.838$, so even its negative signed offset of size $.25$ has height greater than $.588$. These strict arithmetic bounds cover the stored binary representations of the three decimal core parameters. [Registered spherical core and true normal tube](R938-an-exact-noncircular-spherical-core-and-its-normal-tube-inside-the-long-registered-polar-metric.md)

For the widened donor the positive core has $S=.35,h=.94$ and the taper has width $2^{-38}$. Before the taper, $w>.73t^2$ away from the pole, where $t$ is the meridian distance from the pole and $b\le t$. On the taper $w>.065-2^{-38}$ and $b<.226$. On the true straight continuation, with outward ruling distance $\sigma$, the reached circle satisfies
$$
 0\le\sigma\le(P-P_*)/v_0<(.545503-.21)/.798<.421,\quad
 .065+.532\sigma<w<.077+.648\sigma,\quad |Y_h|<.226+.856\sigma .
$$
The function $.065+.532\sigma-.61[(.226+.856\sigma)^2+(.077+.648\sigma)^2]$ is concave and positive at $0$ and $.421$. Therefore $w\ge.61b^2$ on the complete donor and $b<.685$. In (2) the denominator exceeds $.45$. Its upper-cap radius is less than $.005+\sqrt{1.22^2+1.22^2(.13)^2/.45}<1.25$. Before tilting, each ruled normal offset of size at most $.25$ has height above $1.205-.077-.648(.421)-.25(.831)>.647$; the core and taper have the larger lower bound $1.205-.103-.25$. After tilting every such signed offset still has height $>.647-2(.685+.25)\sin(.065)>.525$. All the raw new cap points have height $>1.205-.077-.648(.421)-2(.685)\sin(.065)>.765$. [Original core descent and shoulder diameter](R938-the-two-retained-spindle-caps-and-shoulders-fit-inside-the-ball-through-the-actual-poles.md) · [True taper, ruling coordinates and offset vertical bounds](R938-the-actual-nonrotational-spindle-disk-extends-isometrically-to-a-wide-ruled-rim-with-its-full-normal-tube.md)

The complete retained shoulder starts on the horizontal waist and has unit-speed material meridians of length $.24$. Its raw heights therefore satisfy $|z|\le.24$; every offset with $|d|\le.25$ satisfies $|z|\le.49$. Its own full signed tube is injective and its world radius is below $1.209$. The cap bounds separate entire normal slabs, also after reflection. For the stronger cross-piece ordered ball comparison, the upper cap centers have $z>.525$ while the shoulder points have $z\le.24$. In the other order shoulder centers have $z\le.49$ while the cap points have $z>.765$. Both gaps exceed $.25$. Reflection and the larger gap between the two caps cover all remaining cross-component pairs. The true upper and lower poles have the same horizontal coordinates and are $2H$ apart. This argument applies to the retained pieces of either specified construction, independently of a new spatial interpolation. [Full relieved shoulder](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md)

## Selecting an allowed true rotation

For a fixed landing point $C$ and material phase $\omega$, the [two-rim harmonic bending objective](R938-one-proper-rotation-and-one-material-phase-select-the-two-rim-harmonic-bending-seed-on-the-complete-annulus.md) has the form $E_*+2\operatorname{tr}(O M)$. The tilt condition in (1) can be enforced at its true optimum. Parametrize $O$ by a real unit quaternion $q$. The objective and $e_z\cdot Oe_z$ are both linear functions of the real symmetric matrix $Q=qq^t$. Minimize the objective over $Q\succeq0$, $\operatorname{tr}Q=1$, and the one linear tilt inequality. This compact convex program has a rank-one minimizer. If an extreme feasible matrix had rank $k\ge2$, there would be at least $k(k+1)/2\ge3$ independent symmetric perturbations on its range. At most two equalities, the trace and the possibly active tilt, must be preserved. A nonzero such perturbation may be added and subtracted at sufficiently small size while preserving positivity and any inactive inequality, contradicting extremality. An extreme minimizer therefore supplies a true proper rotation. The argument applies to this single angular restriction; an arbitrary list of further independent orientation inequalities does not inherit the rank-one conclusion. The free annulus and its radius remain subject to independent physical tests after pose selection.
