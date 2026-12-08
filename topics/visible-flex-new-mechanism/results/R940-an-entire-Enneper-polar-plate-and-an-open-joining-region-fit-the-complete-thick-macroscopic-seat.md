# An entire Enneper polar plate with both joining regions open to physical motion

Start with the support-function carrier having the two transverse allocations \(+.85,-.85\), the original full circular seat, and *unmodified* planar end plates. Its continuous closed body with the actual moving panel has reach at least .940, and its initial diameter is at most 9.311383521 throughout \(2.10\le L\le2.32\). For the non-circular sections used here the smaller endpoint support of the fourth-power norm is \(\eta/(1+\eta^4)^{1/4}>.348\) with \(\eta=.35\). The other chosen sections have minimum support at least .35. Each entire true end plate therefore contains the material radius \(.348(.530/2)(2.10-.04)^2>.3913\).

Set \(A=1/25000,\ C=A^2/3,\ H=1.081\). Put \(w=S((|y|-H)/(3-H))\), with the quintic smoothstep extended by its two constant values. On the full body apply the single Cartesian map
\[
 T(z,y)=(z-Cw\bar z^{\,3},\ y+\operatorname{sgn}(y)Aw\operatorname{Re}z^2),
 \qquad z=x+i z_{\mathrm{world}} .
\]
On the equatorial slab \(T\) is exactly the identity with both derivative jets. On the **whole** upper and lower end plates \(w=1\); the metric in true Cartesian polar material is exactly
\[
 (1+3C|z|^2)^2\,|dz|^2.
\]
The negative curvature at each true pole is \(-4A^2\). The upper formula also holds as an ambient map on the whole side above height 3, so there is no inner radius at which the Enneper chart is multiplied by an angular cutoff. A radius-.39 material disk can be fixed at each pole. The remaining top material, the seam of the previous plate, and every remaining region connecting the disk to the equatorial seat are free to undergo new space deformations. In particular the [fixed metric with the polar obstruction](R940-a-fixed-polar-metric-can-force-a-strict-positive-all-level-Green-gap-for-every-smooth-exterior.md) is absent. Any actual candidate still has to satisfy the full circle-action criterion.

## Uniform reach and initial diameter for this same movie

If a compact smooth embedded surface has reach \(r\) and \(T=I+f\) on its convex hull with \(\|Df\|\le u<1,\|D^2f\|\le v\), its transformed reach is at least
\[
 r_T=\frac{(1-u)^2r}{1+u+rv}.
\]
Indeed the old normal chord satisfies \(2r|\Delta X\cdot n_p|\le|\Delta X|^2\). The new normal at \(T(p)\) is perpendicular to \(DT_p(T_pM)\); consequently the normal component of \(DT_p\Delta X\) is bounded by \((1+u)|\Delta X|^2/(2r)\). The Taylor remainder contributes at most \(v|\Delta X|^2/2\). Injectivity and the lower secant bound \((1-u)|\Delta X|\) hold on the entire convex hull. These estimates give the two-sided tangent-ball characterization of reach, including arbitrarily near and arbitrarily far pairs.

At every phase the original occupied solid lies in the fixed centrally symmetric uncut carrier and hence in the origin-centered ball of radius \(D/2<4.656\). Write \(B=4.656,\ p=1.875/1.919,\ q=5.78/1.919^2\). Since \(\operatorname{sgn}(y)w(y)\) and \(w(y)\) vanish on a whole open equatorial neighborhood, both obey the same derivative bounds \(p,q\). The displacement, first and second derivative norms on the whole convex ball are bounded by
\[
 m=CB^3+AB^2,\quad
 u=C(3B^2+pB^3)+A(2B+pB^2),\quad
 v=C(6B+6pB^2+qB^3)+A(2+4pB+qB^2).
\]
The cubic estimates use the complex multiplication norm and apply to arbitrary real directions. These give \(m<.000868,\ u<.001220,\ v<.002170\), and \(r_T>.93465\) for the whole moving panel body. The new initial diameter is below 9.313120. The static uncut carrier remains symmetric under both horizontal coordinate reflections and exchange of top and bottom. The large removed panel is unchanged in its actual protected seat. Its material chord and the previous central-volume-inertia noncongruence certificate continue to compare true complete bodies at the same phases.

For each mirror meridian the original physical length is bounded above by \(H+4.656+2(.530/2)(2.32)^2+2.32+.940\pi/2<12.5\), using the monotone height, decreasing original multiplier, and nonnegative increasing expansion weight. Either length therefore changes by less than \(12.5u\). The old two opposite endpoint signs are at most \(-.189318976\) and at least \(+.054528074\); subtracting twice this uniform change preserves both signs. Some real \(L\in(2.10,2.32)\) again makes both meridians equal for the entire transformed surface.

## An open physical variation class, including the former polar transition

The bare side-to-plate junction lies in the freely variable region. Arbitrarily supported smooth ambient changes on this region are allowed so long as the strict geometric budget is respected. A concrete finite first trial uses six even height functions, with their sign reversed on the reflected lower half. On the upper body let \(c=(0,H+L+.940,0)\), \(P=(x,y,z)\), and set
\[
 b_{ab}(P)=S((y-H)/1.1)\,S((|P-c|-.4)/.9)\sin^2(ax)\sin^2(bz)
\]
for \((a,b)=(.7,1.3),(1.3,.7),(.7,.7),(1.8,.9),(.9,1.8),(1.4,1.4)\). Add \(\epsilon\sum c_{ab}b_{ab}\) to world height. Each mirror curve is fixed pointwise, every member preserves the exact .39 disks and equatorial slab, and changes are allowed on both sides of the old polar join. The \(.4\) ball protects the actual Enneper disk because the horizontal displacement from its material value there is at most \(C(.39)^3\) and the vertical displacement at most \(A(.39)^2\).

At \(\sum|c_{ab}|\le1,\ |\epsilon|\le.00002\), the added ambient displacement is at most .00002; its derivative norm is at most .000148, and the Hessian norm at most .001449. For the radial cutoff use \(\|D^2S_r\|\le\max(5.78/.9^2,1.875/(.9\cdot.4))\); the other cutoff has bounds \(1.875/1.1,5.78/1.1^2\). The sine product has first norm at most \(a+b\le3.6\) and second norm at most \(2(a+b)^2\). The product rule gives the bounds just stated, including across all zero-support boundaries. The new map acts independently on both halves, being constant on the full equatorial slab between them, so the same estimates cover both simultaneously. Applying the two-point deformation lemma a second time gives \(r_{\rm final}>.93296\) and \(D_{0,\rm final}<9.31317\). These are continuous geometric bounds for each recorded finite deformation. Equality of the whole material metrics remains open.

[Physical construction and both charts](../scripts/r940_apply_the_exact_Enneper_map_to_the_entire_polar_plate_and_reopen_the_whole_soft_metric_corridor.py). The full upper material two-jets and a reflection describe both hemispheres, with genuine regular Cartesian charts at both poles. Fixed source blob `a5fa3f70813e2ac8f26c6addbd8486067f85e4bc`, configuration `09cd10376802eca04bd3340923a17c08d394a118`.

## Actual complete-hemisphere check

The physical length root was (L=2.278326546313053); both independently integrated mirror meridians measured 6.608906596973838. The endpoint signed differences were −.345646424216 and +.083439589657. The whole polar Cartesian metric was compared through the true material map at every retained plate site, with maximum error (4.45\cdot10^{-16}) on both grids.

| True hemisphere vertices | Area | Positive all-level price before the soft step | Same physical positive step | Its opposite | World adjoint / central difference |
|---:|---:|---:|---:|---:|---:|
| 135169 | 81.49990 | 10.4872048399 | 10.4871277592 | 10.4872819201 | −3.854024320 / −3.854024143 |
| 483841 | 81.16001 | 10.1798569829 | 10.1797819111 | 10.1799320541 | −3.753573800 / −3.753573439 |

The single combination selected by the first grid was used on both. The second grid's largest positive contributions are 4.1418741 on levels .05 to .4 and 3.4435284 on levels 1 to 2. The chart reaches the literal pole and has the correct ordinary rank there. Independent half-body reconstruction from the accepted side and polar jets was checked to (2\cdot10^{-13}). These two finite PDE solves do not bound the continuous all-level defect. Native 47983708963, job 147198898480, artifact 16133447788, 152781630 bytes, SHA-256 `5266331094af3b00a6d361d6b70f230b387951b40f9f8b97c76cc5434e6e5558`. The artifact contains actual points, triangulations, Green fields, both adjoints, material labels, and regular physical 2-jets on both complete accepted world charts.
