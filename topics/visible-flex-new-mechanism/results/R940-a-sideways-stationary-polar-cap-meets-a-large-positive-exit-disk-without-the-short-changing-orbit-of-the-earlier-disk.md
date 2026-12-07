# A sideways polar cap and a different complete positive-exit disk

Set $C=.20$, $d=.17$, $c_0=2$ and $P_\mathrm{end}=2.05$ in the [two-harmonic radial Gauss–Codazzi development](R940-a-large-two-harmonic-polar-disk-reaches-a-noncharacteristic-positive-curvature-rim-with-macroscopic-orbit-displacement.md). The unit radial coordinate increases from the central pole. The coordinate-frame normal is $N=F_s\times F_u/P$. For this object its physically outward side is $-N$. The second hard component is the flat disk of radius $a=.12$, centered at $c=(0,1.8,-.2)$, with outward normal $+e_z$. Both the cut and the center differ from those of the previously excluded $C=.25,d=.13$ donor. We test the actual normal radius $r=.375$.

Use the material motion
$$
F_\tau(s,u)=c+R_z(-\tau)\{F(s,u+\tau)-c\},\qquad 0\le\tau\le\pi/4.
$$
The receiving disk with increasing $u$ and inward meridian $-e_\rho$ is pointwise stationary under the same rule. Complete hard sets, their respective signed offsets, and their inward-ball hull at any phase are a single rigid rotation of their initial counterparts. The claim holds because the receiver centered on this rotation axis is a full circular disk. It does not require the donor pole to lie on that axis. In fact the donor pole sweeps a horizontal circle of radius $1.8$.

## Whole radial data and actual interface

The genuine Fermi metric is $ds^2+P(s)^2du^2$. The first regularized origin slab and 32,784 positive-radius Arb cells give the following continuous bounds.

| Quantity | Directed enclosure |
|---|---|
| Entire absolute principal curvature | $<2.522956$ |
| Only sign change of $K$, in coordinate $P$ | $(2.01768749999,2.01775000001)$ |
| Receiving $s$ of the donor | $(1.3506958339,1.3506968665)$ |
| Receiving $P'$ | $(2.0011883117,2.0011936576)$ |
| Receiving $K$ | $(.0706990787,.0707053095)$ |
| Minimum and maximum of $II_{uu}/P^2$ for frame normal $N$ | minimum $>.02802238$, maximum $<.72049157$ |

Thus every point of the complete exit has positive circumferential normal curvature relative to $N$, with the opposite sign in the outward convention. For the same disk there are 129 actual radial rows and 512 world azimuths. The independent coarse development agrees in all six jets at shared points within $1.45\,10^{-13}$. The arrays use the order $F,F_s,F_u,F_{ss},F_{su},F_{uu}$. The independent positive exit is not a continuation of the previously excluded object.

At $\tau=\pi/4$ the 512-rim-label full $O(3)$ Procrustes RMS is $1.266373396667415$ numerically. The inward diameters among the actual sampled donor and across the two hard components are $3.4796688$ and $3.5531849$, respectively. Across the full sampled donor and the continuous receiving disk the bare distance is at least $1.2630274$ and all six signed clearances exceed $.1700050$. These three-dimensional values in this paragraph are measurements at the indicated radial and angular grids.

## All-orbit and two-end checks

The finite hard-orbit test groups material pairs by two radii and relative angle. For a fixed group let $a_*$ and $b_*$ be the smallest and largest chord over its common angle. It checked the stronger full-circle inequality $a_*\ge 2r\sin(\min(\pi/2,b_*/(2r)))$ on 69,696 groups, with 33 radial levels and 128 angular labels per level. The exactly coincident polar labels give equality. The least clearance in groups with $b_*\ge\pi r$ is $.0348018650$. The diametric outer weak pair starts at $.7848018650$ and reaches $2.6955485887$. This is the same type of test that excluded the earlier positive exit.

For a cross pair $p,q$ let $D=p-q$, with outward unit normals $N_p,N_q$. The quantity
$$
\max_{\sigma,\eta=\pm1}|D+r(\sigma N_p+\eta N_q)|-4r
$$
was bounded below by $.1841613291$ over the sampled donor and the full receiver. To see what this checks, take a maximizing unit direction $w$ in the support-function form of this expression. It gives
$$
D\cdot w-r(2-|N_p\cdot w|-|N_q\cdot w|)>2r .
$$
Given any two starting unit tangents, each admissible in its own tangent plane, one can turn along a radius-$r$ arc toward the appropriate one of $\pm w$ until its signed progress becomes nonnegative, and then continue straight. The maximum initial loss of that projection is at most $r(1-|N_i\cdot w|)$ for each endpoint. Therefore this pair cannot be forced inside distance $2r$ merely by the two initial tangents and an ambient geodesic-curvature limit $1/r$. This single-pair test makes no assertion of simultaneous integrability of the selected continuation curves.

The radial source, full physical motions and receiver are fixed. A full bridge still has to provide the same material metric at all phases, both physical seam jets, diameter and its complete normal tube. If one imposes a purely radial shared metric throughout the bridge, the eccentric receiver also breaks one reflection of the initial donor. A continuation retaining noncharacteristic Cauchy uniqueness and the donor's two reflections all the way to the receiver cannot produce that side attachment. The problem also permits a genuinely nonradial common metric outside the hard donor.

[Physical source](../scripts/r940_develop_the_positive_exit_with_a_sideways_stationary_receiver_and_price_every_orbit_pair.py) · [Frozen input](../computations/r940-positive-eccentric-focal-and-orbit-20261207.json). Run **47750499099**. Directed radial job **146401978798**, artifact **16029933118**, 1,518,374 bytes, SHA-256 **d1e00fc73d18549f3743d90a13830ab2f99d324f5d110b776c71e183182647d3**. Complete actual disk job **146401979082**, artifact **16030097430**, 8,314,080 bytes, SHA-256 **f941ea1f48cfc06b224f4533b526f05d31a4a6e954d443fde904fd7602d3fb2f**.

## Directed world values and all material chords

Sixteen separately preserved interval integrations cover the entire disk. Reflecting the 257 angular source nodes in the two material axes gives 1,024 world azimuths. Each enclosure includes the whole radial and angular Voronoi cell using the embedded radial speed $ds/dP<1.001$, angular speed $P$ and principal-curvature bound $2.53$. Positions and normals are enclosed independently in Euclidean norm. The complete inward-ball hull has diameter at most $3.574928$; its donor-only part has diameter at most $3.523778$. These are the hulls of the two actual hard pieces. Cross-piece bare separation is at least $1.252723$, all six ordered ball margins are at least $.148165$, and the two-end tangent support margin is at least $.163446$. The eight fixed material marks at angles $j\pi/4$ yield a displacement lower bound $1.261322811$ after all rigid motions including reflections and translations. The centered cross-covariance has a horizontal $2$ by $2$ block and a vertical entry by the genuine two mirror symmetries. The code evaluates the nuclear norm as $\sqrt{\|A\|_F^2+2|\det A|}+|a_{33}|$ and deducts both world-position errors.

For the whole-disk self-chord assertion take arbitrary material points in any phase for which the ambient chord $d$ is below $.75$. A complete interval tree discards any cell pair already separated by $.75$. For each remaining pair it constructs a material path through the pole, or a radial path joined to the smaller radius's circle arc. All these upper lengths are strictly below $\pi r$. The radial leg is integrated from the certified $ds/dP$ intervals. Reflection symmetry reduces only the common first-point angle; the second ranges through the complete disk. The intrinsic shortest path therefore has length $\ell<\pi r$. This path is a smooth disk geodesic, including for rim endpoints: the rim has strictly positive inward geodesic curvature $P'/P$, so a minimizing path between different endpoints cannot locally run along it or touch it at an interior parameter. The pole is a regular interior point. Its ambient curvature is at most $2.53<1/r$. Comparing its unit-speed tangent dot products to $\cos((t-s)/r)$ and integrating over the squared length gives $d\ge2r\sin(\ell/(2r))$. Since every phase has exactly this disk metric, every other phase chord of the same material pair is at most $\ell$. This proves the short-chord condition throughout the continuum of phase, angle and radius.

The directed hard job was **146402990792**. Job **146402990814** proved the short-chord statement on **145,420,704** separated boxes or leaves and **5,016,269,169** short-path cell pairs, with **zero** undecided. [Directed physical pair prices](../scripts/r940_certify_the_eccentric_positive_exit_disk_its_orbit_short_chords_and_both_rolling_balls.py).
