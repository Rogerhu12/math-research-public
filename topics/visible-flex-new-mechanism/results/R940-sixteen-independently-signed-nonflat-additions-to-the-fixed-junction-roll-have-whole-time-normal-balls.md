# Sixteen signed-curvature extensions on the fixed-junction motion

Use the [stationary return](./R940-a-continuous-return-with-every-ruling-direction-and-material-junction-fixed-on-the-whole-time-interval.md), with its [whole-time ball bound](./R940-the-annulus-with-all-junctions-fixed-has-global-balls-on-the-entire-time-interval.md). On the four consecutive turns numbered 5 through 8 one can extend **both** sides by actual nonflat material at every phase. Use the same additions also on the half-turned copy of the four turns. The sixteen pieces can be chosen independently to have positive or negative Gaussian curvature throughout their new interiors. All $2^{16}$ choices have the same geometric bounds below. For a given choice, the metrics on the added regions are fixed in time and the original flat part is unchanged.

## Material and geometry

For a side $\epsilon=\pm1$ set $v=\epsilon(.06+r)$. If $s_*$ starts this turn on the midline, use the material coordinate
$$
 l=(u+qv-s_*)/L,\qquad b=19/64 .
$$
Here $L$ and $q$ are independent of phase. On $b<l<1-b$ add a region of height
$$
 0<r\le h\,S((l-b)/.06)S((1-b-l)/.06)
$$
using the clamped quintic step. The constant upper heights are

|turn|negative side|positive side|
|---:|---:|---:|
|5|.035|.36|
|6|.035|.082|
|7|.64|.046|
|8|.66|.055|

Use the half turn to assign heights at the other four turns, reversing the corresponding material sides. The regions are attached along disjoint bases, as charts of an abstract annulus. These coordinates are local, so the tests below directly address possible global overlaps in space. The boundaries are $C^2$ by the clamped derivatives and the invertible affine chart. The entire $l$ range is strictly in a constant plateau, where the nonzero curvature of a normal section perpendicular to the rulings is
$$
 k=(1+q^2) k_i L/(L-.00072),\qquad .17<k<1.070 .
$$

Set $c=(1+q^2)^{-1/2}$, $\tau=-\epsilon qc$, $\omega=kc$. The following notation uses $\bar u$ measured from a fixed origin on the base in the $u$ direction. On the fictitious continuation of the cylinder write
$$
 X^0=O+k^{-1}E(\omega\bar u-k\tau r)+(\tau\bar u+cr)Y,\qquad N^0=E(\omega\bar u-k\tau r).
$$
Indeed at the base origin choose $E(0)=N$, $D(0)=E'(0)=c(T+qV)$, $Y=\epsilon c(V-qT)$, where $T,V,N$ are the old material frame and its prescribed normal there. Let $E$ describe the unit circle with that initial value and tangent, and $O=X^0(0,0)-N/k$. This gives the old columns $T,\epsilon V$ there. The two column formulas reproduce the entire plateau by its constant curvature and constant ruling direction.

With $\alpha=.00004$ and any $\lambda=\pm\alpha$ take
$$
 J=1+\lambda r^3,\quad p=\sqrt{J^2-\tau^2},\quad
 \rho=p/\omega,\quad d=\sqrt{1-\rho'^2},\quad
 \phi'=-d\tau/(\rho J),\quad Z'=dp/J.
$$
Both primitives start at zero. As in the [helicoidal calculation](./R940-the-exact-moving-annulus-has-two-signed-nonflat-wings-with-a-common-warped-metric-and-controlled-normal-balls.md), now using the varying normal curvature and a fixed ruling at each turn, put
$$
 X=O+\rho E(\omega\bar u+\phi)+(\tau\bar u+Z)Y,\quad
 U=(-\tau D+pY)/J,\quad N'=dE-\rho' U ,
$$
where $N'$ denotes the **new normal**, not a derivative. The columns are $pD+\tau Y,\rho'E+dU$. Thus the metric is $J^2du^2+dr^2$ with $K=-6\lambda r/J$. The two-jets match at $r=0$. The old and new pieces are continuous together in spatial $C^2$ throughout time, since the formula on each fixed rectangle has denominators separated from zero. Separate choices of $\lambda$ on matched half turns need not retain global image symmetry.

## Error bounds relative to the fictitious cylinder

For all these parameters and $0\le r\le.66$ the following hold in the Euclidean coordinates $(\bar u,r)$:
$$
 |X-X^0|\le16\alpha r^3,\qquad |N'-N^0|\le33\alpha r^2,\qquad
 \|D X-D X^0\|<.0008,\qquad
 \|D N'-D N^0\|<.0035 .
$$
Here are quantitative details. The slopes give $c>.809$, $|\tau|<.588$, $\omega>.137$, and $p>.808$. We have $|p-c|\le1.24\alpha r^3$, $|\rho-k^{-1}|<10\alpha r^3$ for positive $r$,
$$
 |\rho'|=|JJ'/(\omega p)|\le28\alpha r^2,\quad
 |\rho''|=|JJ''/(\omega p)-\tau^2 J'^2/(\omega p^3)|\le56\alpha r .
$$
Consequently $1-d\le (28\alpha)^2 r^4$, $|d'|<.000001$. From $\phi'=-k\tau dc/(pJ)$ and the formula for $Z'$ obtain $|\phi'+k\tau|\le3\alpha r^3$ and $|Z'-c|\le3\alpha r^3$. Integration bounds both primitive changes by $.75\alpha r^4$. Using the unit speed of $E$ gives the claimed position and normal errors.

For the derivative bounds, each angle-dependent unit vector $E,D$ changes by at most $.75\alpha r^4$. The change in $U$ is below $.00005$ by its formula. Thus the first and second columns of the position derivative change by less than $.00003$ and $.00056$. For the normal use
$$
 \partial_u N'=d\omega D-\rho'\tau\omega E/J,\qquad
 \partial_r N'=d'E+d\phi'D-\rho''U-\rho'\partial_r U .
$$
Here $|\partial_r U|<.38$ by differentiation using $|\phi'|<.63$ and $|p'|\le 3.72\alpha r^2$. The normal columns change by less than $.00034$ and $.0018$. These component estimates give the stated operator bounds.

## Same-turn comparisons

Consider one whole turn with its two attached pieces and work also on their rectangular supersets (in the affine coordinates $l,r$). In material $(u,v)$ the reference cylinder has interval of section angles of length below $1.070(.70)<.75$. For any two points in the rectangle of the full turn, extended on the same rulings, let $L_0$ denote Euclidean material distance, $D_0'$ reference chord length. Mid-angle projection on the section and the unchanged ruling component give $D_0'\ge .93 L_0$. Moreover both ordered ball tests hold at $1/1.070$ by the single monotone-section comparison, including the end ramps. The slack at $R=.907$ in the squared inequality is at least
$$
 (1-1.070R)(D_0')^2>.025L_0^2
$$
for distinct labels.

For a new versus an old point of this turn, $L_0\ge r$. Changing the new position by at most $\gamma=16\alpha r^3$ and its normal by at most $\nu=33\alpha r^2$ costs in either squared test at most
$$
 2L_0\gamma+2R(\gamma+L_0\nu+\nu\gamma)<.005 L_0^2.
$$
The chord remains nonzero.

For two new points of this turn the straight material segment stays in the full plateau in $l$. It can be used even where the pieces have been tapered, by retaining the formulas on both full rectangles and the reference formula in between. All the derivative estimates apply there in the same orthonormal material coordinates. The chord length changes by at most $.0008L_0$. To bound the change in either normal component, orient the segment from the chosen foot and write the scalar product as
$$
 \int_0^{L_0} X'(s)\cdot(n(0)-n(s))\,ds ,
$$
where the prime is now differentiation along the segment and $n$ the physical normal along it. The difference between actual and reference is at most
$$
 [.0008(1.070+.0035)+.0035] L_0^2/2 .
$$
This follows by subtracting integrands, bounding the change in the normal increment by $.0035s$ and using unit speed for the reference. The total loss including squared chord is below $.006L_0^2$, proving both tests and preserving injectivity. These same-turn arguments do not assume that the retained subdomains are geodesically convex.

## Entire path, old and new feet

The [script](../scripts/r940_sixteen_intrinsically_curved_extensions_at_the_stationary_rulings_with_full_global_ball_control.cjs) and [parameters](../computations/20261211-positive-and-negative-extending-pieces-on-the-four-turns-without-curvature-reversal.json) for run 48698667941 take the same stationary.json from run 48697010808, SHA-256 30e0869c78767917f2265d6d7ee0a96fdbc9d787511a1b6af8c6a39037603393. Use Node with the parameter file and output directory, with the input in its configured place. The SHA-256 of expanded.json is 03a44039e19813be0503cbde38402d63b49a4ba497e0308721f69de8dda29a6d. In addition to the old contraction tests, 12,070 subintervals were accepted at extra time depth at most 5, after 38,919,406 patch or pair tests including parent tests. The smallest plate support margin was greater than $.18753$, the axial lower level exceeded $1.8349$ and the other ordered-pair margin exceeded $.00001000$ before the final arithmetic allowances.

The comparison follows the [fixed-junction ball calculation](./R940-the-annulus-with-all-junctions-fixed-has-global-balls-on-the-entire-time-interval.md) with these details.

* Use the reference rectangle at both extreme ruling labels and the two extreme values of $v$ for each new piece. At every subdivision the reference interpolation in $v$ is exact because the ruling vector and normal are constant along the ruling. Interpolation along the midline has the old error estimates, unchanged by this larger transverse range because the ruling vector is constant throughout each turn. Position and normal errors of $16\alpha h^3,33\alpha h^2$ are added at patch level. These are uniform for **either** sign. Thus references reflected by the half turn with these same allowances cover independently signed copies too.
* The dyadic cuts all stay in the true plateau on the new patches. The translated-plane estimates use the actual phase-dependent cut and both signed shifts, as in the parent proof. The twelve thousand time pieces keep the original correction cube and predictors. The tightened vertex bounds are computed by differentiation of the old frame and position enclosures and interval arithmetic with the new transverse labels. The axial estimate against the central curved extrusion uses the unchanged upper level $-2.35$ on that part.
* For different turn labels compare every added patch against all old return patches of different label, including all planar connectors, and against every added patch of a different label. The side being checked first can be restricted to the first half since the boxes include both signs on the reflected halves. For each pair use four choices $(R,0),(-R,0),(0,R),(0,-R)$ of the two normal shifts. The directional search only proposes a unit-ball vector. The final lower support is the minimum projected second vertex minus its error, less the maximum projected first vertex including its error, minus the patch interpolation allowances including the new ones and $R$. Strictly positive margin after rounding gives the ordered test and rules out coincident positions. Old-old comparisons already hold at $.914$.

Consequently the entire enlarged material annulus is embedded and has both ordered normal balls at $.907$ at **every time**. The initial calculation includes the new vertices and all corresponding allowances, using 1,384 vertices total. The diameter of the enlarged initial annulus is below $8.4052$ and the initial spread of its centers shifted by $-.92N$ plus $1.84$ is below $8.974$. These conclusions hold even with positive curvature on all the new pieces. One can also choose one sign on turns 5 and 7 and the opposite on 6 and 8, with matched copies, to obtain a signed continuation preserving the fixed half turn. The two free boundary components remain to be filled; the new pieces reach depth $.66$ but do not cover the parts of the rim with varying bending sign.