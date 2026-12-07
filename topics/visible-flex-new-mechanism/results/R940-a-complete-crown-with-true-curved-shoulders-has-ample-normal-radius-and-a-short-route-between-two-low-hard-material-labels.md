# A complete crown with curved shoulders has enough normal radius and a short path between two low hard material labels

The central hard belt is the unit-speed planar longitude $\Gamma_{\lambda_0}(l)$ translated in the transverse $y$ direction, with $\lambda_0=261125/262144$. The prescribed terminal belt uses $\Gamma_\lambda(l)$ at the same material labels. The construction below replaces the straight shoulders of the [two spherical crowns](R940-a-projected-vertical-material-ray-and-a-verified-short-shoulder-path-exclude-the-remaining-marked-window-on-two-different-initial-crowns.md) by concave circular meridians and includes the extra planar underside wherever the upper lobe extends beyond that arc. It admits a complete smoothed initial sphere with reach above $.98884$ and initial diameter within $4\cdot10^{-18}$ of $9.836$. Two low belt labels rule out this initial metric for every $\lambda\in[.760,.880]$ at the allowed one-part-per-million strain.

## A single compact core and all of its physical pieces

Write $n=(T_z,-T_x)$ for the outward unit normal to $\Gamma$ in the $xz$ plane, and $\sigma$ for its signed distance, positive outside. Put
$$
 R=1.997,\quad r=.998,\quad h=.32,\quad d=R-r=.999,\quad S=3.920,\qquad O=(0,0,3.1212).
$$
Form $K=\{\sigma\ge d\}\times[-h,h]$ and $E=\overline B_S(O)\cap\{\operatorname{dist}(\cdot,K)\ge R\}$. The raw body is $E+\overline B_r$. The already certified reach of this complete planar $\Gamma$ is at least one. In particular all its signed parallel curves between offsets $-r$ and $d$ are regular and have unique normal coordinates. In that annulus the distance to the planar set $\{\sigma\ge d\}$ is $d-\sigma$, by the signed-distance Lipschitz inequality and the normal-ray endpoint.

At $|y|\le h$ the boundary of the obstacle complement has foot $Q=\Gamma-rn$. On the upper side its next portion has planar foot $p=\Gamma+(d-R\cos v)n$, height $h+R\sin v$, outward normal $n_A=(\cos v\,n,-\sin v)$ in the planar/transverse splitting, and $0\le v\le\pi/2$. A spherical contact truncates this arc if it arrives first. After rolling by $r$ the curved physical side is
$$
 X(l,v)=\big(\Gamma(l)+d(1-\cos v)n(l),\ h+d\sin v\big).
$$
If the whole arc is inside the sphere, it continues over the plane $y=h+R$ with outward normal $-e_y$. The physical underside of that plane is at $h+d$. At every sphere contact the edge carries the full radius-$r$ normal arc between $n_A$ and $(X_{\rm core}-O)/S$. The upper spherical remainder is the actual outer parallel of the sphere. Reflection in $y=0$ supplies the lower half.

The [first source](../scripts/r940_build_the_complete_curved_shoulder_crown_from_the_exterior_rounded_obstacle_and_test_true_upper_material_paths.py) checks all thirteen meridian segments in 1570 interval boxes. Uniformly,
$$
 m=(\Gamma-O_{xz})\cdot n+d>.513425,\qquad
 S^2-|Q-O_{xz}|^2>.211643>.46^2 .
$$
Thus the sphere contains the full core base up through $y=h$. With $k=(\Gamma-O_{xz})\cdot T$, the squared radius of a lateral contact candidate is $h^2+R^2+k^2+m^2+2R(h\sin v-m\cos v)$. It strictly increases on the entire quadrant. This gives the unique first contact or the full arc. The planar parallel at offset $d$ is a simple closed curve of strictly positive support $m$ about $O_{xz}$, hence its radial angle increases once around the circle. From any full arc the underside runs radially from that parallel up to the horizontal sphere circle of radius $\sqrt{S^2-(h+R)^2}$, including a zero length at a change of regime.

The upper sphere footprint is a closed disk. Start with the disk bounded by $Q$, extend along each unique planar normal through its allowed interval of offsets up to $d$, then, on the surviving arcs of that last parallel, extend along the exterior portions of its radial rays. Both extensions have continuous endpoints. The second set of rays stays outside the parallel and has no intersections, and the first normal segments are disjoint by the planar reach bound. Consequently these strips extend the boundary of the original disk and produce one simple boundary. The upper shell comprises its spherical graph, the entire contact arc strip and the connected curved underside extending back to the central wall. The reflected pieces close a sphere. This accounts in particular for the horizontal underside, which the two spherical-graph models lacked.

## Two-sided normal radius and diameter

Every outward normal $n_A$ to the boundary of the obstacle complement is directed toward a point of $K$ at distance $R$. For any $p,q\in E$ this gives $n_A\cdot(q-p)\le |q-p|^2/(2R)$. At a spherical contact the sphere yields $n_B\cdot(q-p)\le-|q-p|^2/(2S)$. The dot product at their joint edge obeys
$$
 n_A\cdot n_B=(m\cos v-h\sin v-R)/S\ \ge -(R+h)/S.
$$
The same lower bound holds on the underside's circular edge. Hence the active constraints are transverse and every exterior normal is a nonnegative combination of their two normals. For $c=R/S$, $d_0=-(R+h)/S$ and any $\alpha,\beta\ge0$,
$$
 \alpha-c\beta\le
 \sqrt{1+(d_0+c)^2/(1-d_0^2)}\,|\alpha n_A+\beta n_B|.
$$
For a positive left-hand side this follows by using the lower bound $d_0$ in the squared norm and the inverse of the two-by-two Gram matrix with off-diagonal entry $d_0$. Thus all exterior core normals carry a clear sphere of radius at least
$$
 R\left(1+\frac{(h/S)^2}{1-((R+h)/S)^2}\right)^{-1/2}
 >1.98685111713169.
$$
Rolling outward by $.998$ gives the two-sided raw normal radius above $.98885111713169$. The whole core lies in the ball about $O$. Its opposite $y$ poles belong to the core because their common planar foot $(0,3.1212)$ has winding number one inside $Q$ and a certified boundary clearance above $.59474$. Those points attain the raw diameter $2(S+r)=9.836$. Apply [relative smoothing](R940-a-complete-positive-reach-initial-skin-can-be-smoothed-relatively-to-its-actual-hard-open-patches-with-arbitrarily-small-geometric-loss.md) with Hausdorff displacement at most $2\cdot10^{-18}$ and reach at least $.98884$, fixing an open neighborhood of the compact hard belt $|y|\le.30$. This uses the genuine straight physical wall for $|y|<.32$.

## A necessary condition from just two marked points

Two independent searches used 43,768 and 72,180 physical samples over the wall, the true lateral arc, the underside, the edge normal fans, the sphere normal strip and the spherical interior. The [directed replay](../scripts/r940_certify_the_new_short_paths_between_two_actual_low_hard_wall_labels_on_the_curved_shoulder_initial_sphere.py) retained five distinct paths and rebuilt their vertices from the initial material formulas. It enclosed every lateral cutoff by bisection on the increasing squared-radius function. Each interior spherical foot was certified inside $Q$ by winding and clearance. Every consecutive chord $D$ gives a true initial intrinsic upper bound $2\rho\arcsin((D+2\delta)/(2\rho))$, with $\rho=.98884,\ \delta=2\cdot10^{-18}$.

At a lateral endpoint on the same meridian as its hard label, the genuine raw material arc from $y=.30$ has length $h-.30+d v$. Projecting it to the smoothed surface costs at most the factor $1/(1-\delta/\rho)$. Both ends of each retained path can therefore be extended all the way down to prescribed hard wall points. For $\xi=\sqrt{.999999/1.000001}$, every realization in the common metric window must have terminal chord at most the total initial length divided by $\xi$. Selected lower bounds for terminal chord minus this upper bound are as follows.

| $\lambda$ | Excess using just two low hard labels |
|---:|---:|
| .760 | .353585 |
| .800 | .327534 |
| .817 | .303614 |
| .820 | .298375 |
| .830 | .277862 |
| .860 | .186002 |
| .880 | .096870 |

The continuum comparison covered $[.760,.880]$ in 31 accepted intervals. It uses no terminal curvature information and permits any placements of the free part. One independent comparison retaining the short side endpoints and their two finite turning bounds also gave positive excess above $.24550$ at $.900$ and $.10467$ at $.920$. The latter two comparisons require the terminal reach condition. The inputs, degrees of freedom and initial metric are specific to this curved crown.

The geometry source is 1e1b6df371c7b0475af580b11c4f56f2b920a813, blob eafcc920ee53936cecafcb9347007d2e8cd563bd. Run 47739996367, job 146368760486, produced artifact 16025771826, 2417560 bytes, SHA-256 63f53ae795b1bf9d6a50e1dd04b0cc875c66a7934cc88d220a2bfa0c7875fd24. The directed source is f97ef31f88f74507c4ef33f73a5a1b06b97d4dc2, blob 322beea3eecf34e54becba1df3bac0831b9814e9. Run 47740642048, job 146370785722, produced artifact 16025676857, 13097 bytes, SHA-256 5bc4879d350694029e418d596c3aaf640ade1d8f762dd6f9245ab6ea1a214c6c.
