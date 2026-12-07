# An exactly isometric sector moves the receiving boundary of an entire spherical cap

The [fixed spherical cap and rising translation saddle](R940-a-fixed-spherical-cap-and-one-moving-saddle-on-a-thick-sphere-pass-the-full-hard-material-test-through-two-separating-latitudes.md) can be separated by an annulus with a genuinely moving upper boundary. The upper prescribed domain is a whole disk. It contains the old sphere cap, a complete annulus beyond its boundary, and a small rectangular sector whose terminal normal turns by $.0614304$ radians. The upper induced metric stays exactly fixed. The lower saddle keeps its own full analytic metric. The complementary annulus still requires one common metric.

## A convex cylindrical cutoff

Keep $a=2.315$, $b=1.85$, $R=.465$ and $c=(0,0,-1.12)$. Put $\delta=.003$, $\nu_*=.22$, and use the orthogonal frame
$$
 n_0=(\sqrt{1-\nu_*^2},0,\nu_*),\quad d=(\nu_*,0,-\sqrt{1-\nu_*^2}),\quad e=(0,1,0).
$$
Write $S(s)$ for the quintic $10v^3-15v^4+6v^5$ on $v=s/.10\in[0,1]$ and extend it by zero and one on the adjacent half-lines. Set
$$
 \theta_t(s)=(.01t+.08t^{512})S(s),\qquad
 Y_t(s)=\int_0^s\cos\theta_t,\qquad Z_t(s)=-\int_0^s\sin\theta_t .
$$
The physical cylinder and its outward normal are
$$
 C_t(x,s)=c+x e+Y_t(s)d+(a-\delta+Z_t(s))n_0,\qquad
 n_t=\sin\theta_t\,d+\cos\theta_t\,n_0 .
$$
It is a complete concave graph in its outward direction, with metric $dx^2+ds^2$, because its generating curve has unit speed. Its maximal curvature is $1.6875<1/R$. Its inward parallel is therefore a regular convex hypograph $J_t$ with boundary $C_t-Rn_t$. Replace the old core by
$$
  K_t=\overline B(c,b)\cap J_t\cap E_t,\qquad
  \Sigma_t=\partial(K_t+\overline B_R),
$$
where $E_t$ is the same true epigraph of the inward saddle. For $s\le0$ the plane and its half-space are fixed. Before the offset its changing part has strictly positive $d$-coordinate, since the derivative of $Y_t-R\sin\theta_t$ is $(1-R\theta'_t)\cos\theta_t>0$. At a mixed edge with positive $d$-coordinate both supporting normals have nonnegative $d$-component. Thus the entire corresponding upper portion in the negative $d$ half-space is stationary.

The bearing on the upper side can be checked without tracing the whole changing edge. For $\alpha=\theta_t(s)$ the core support of the cylinder in direction $n_\alpha$ is
$$
 (a-\delta)\cos\alpha-R+
 \int_0^s\sin(\alpha-\theta_t(v))\,dv\ \ge\ (a-\delta)\cos\alpha-R .
$$
The directed computation verifies that all points of the lower inward graph lying in $\overline B(c,b)$ satisfy every such supporting inequality strictly. Thus the two non-spherical active regions are separated. All upper contacts are convex. At lower contacts the previously certified global exterior-ball inequality is unchanged. The support about $c+.90t e_z$ on the newly added faces is positive by the same formula. Consequently the closed surface stays a sphere with reach at least $R$ for the entire interval. Its initial diameter stays $4.630$ since both unaffected opposite equatorial supports survive. The four earlier marks, centered initial ball and terminal low point survive, keeping the displacement and unmarked conclusions.

## A whole upper material domain

Let $\vartheta$ and $\varphi$ be spherical colatitude about $c$ and azimuth, respectively, and let $\vartheta_*=\arccos .22$. Keep the complete cap $n_z\ge .282$ fixed. Add its stationary sector $|\varphi|\le .030$, $\vartheta\le\vartheta_*-.003$, and attach the cylinder material rectangle $|x|\le.025$, $-.025\le s\le.060$. The rectangle overlaps the sector in a genuinely open flat patch. The intrinsic union is a disk with a piecewise smooth receiving circle and contains a complete circular collar beyond the old latitude $.285$. Its corners may be rounded within the available open material margins; a shorter transverse cut near the terminal edge preserves the stated moving boundary trace.

Every material point of the rectangle survives on the physical outer boundary: at $t=0$ its inner center has squared radius no greater than $(b-\delta)^2+.060^2+.025^2<b^2$. For positive $s$, $0\le Y_t(s)-R\sin\theta_t(s)\le s$ and $0<a-\delta+Z_t(s)-R\cos\theta_t(s)\le b-\delta$. The latter follows by integrating $\sin\theta_t(1-R\theta_t')\ge0$. The flat part is unchanged. The full two-jets follow by differentiating $C_t$. In particular at $s=.060$ the material normal has turned through $.09 S(.060)=.0614304$ at the endpoint, and the real shape operator and conormal are prescribed along the same boundary segment.

The raw outer parallel is $C^{1,1}$. For a common $C^2$ material upper disk one can first replace the convex sphere/cylinder maximum in the core by a smooth convex maximum that agrees with it outside an arbitrarily small transition. Use defining functions $(|X-c|^2-b^2)/(2b)$ and $z-H_t(y)$ in the $(e,d,n_0)$ graph coordinates, where $H_t$ is the concave inward graph. With a convex even smooth approximation to absolute value from above, the smoothed sublevel stays in the original upper supporting half-space. It equals the exact sphere throughout the retained spherical cap and the exact cylinder in an open neighborhood of the rectangle. It is stationary on the open negative-$d$ neighborhood of the angular sector. The $R$-parallel of its smooth convex boundary keeps the same global convex normal support. The distant lower edge can be smoothed relatively, preserving the hard domains. For sufficiently small common smoothings the reach is still $>.464$ and $D_0<4.631$.

## Every hard-material pair

Any two points on the enlarged upper disk have terminal bare distance at most their initial bare distance. This is automatic for two static points. For two cylinder points it follows from the unit-speed generating curve and its initially straight geometry. For a static point and a moved point use the hinge coordinates of the plane. The static point has $d$ and outward $n_0$ coordinates both nonpositive relative to the hinge plane and its origin. The moving point has longitudinal coordinate $Y_t(s)\le s$, outward displacement $Z_t(s)\le0$ and $Y_t(s)^2+Z_t(s)^2\le s^2$. Expanding the squared distance gives the claim. These inequalities remain valid after the stated stationary, convex upper smoothing. The lower-to-lower comparisons use the same directed lower rectangle, lower metric, injectivity and interior slab as before.

For mixed pairs the two old latitude cuts at $-.59$ and $.285$ are untouched. The new initial middle band has centered radius at least $a-\delta-\eta$ for arbitrary small smoothing allowance $\eta$: the upper-only convex core contains $\overline B(c,b-\delta-\eta)$. Radial projection of this true initial band onto the unit sphere bounds its path lengths below by $(a-\delta-\eta)$ times spherical distance. The changed middle leg therefore loses at most $\pi(\delta+\eta)$. The short fixed spherical extension from $.285$ to $.282$ costs two additional meridian arcs. The total loss is less than $.025$, leaving strict clearance in every old mixed rectangle.

Initially all new sector and tongue endpoints have $|\varphi|\le.034$ and $.190\le n_z\le .285$, apart from points already in the fixed upper cap. For each continuous target direction in this wedge take the last visit to $-.59$ before the first visit to its own colatitude cone. The lower chord to the first crossing remains exact, the middle leg is bounded by $(a-\delta-\eta)$ times great-circle distance, and the upper leg is bounded by $(a-\delta-\eta)$ times the unit chord between the crossing direction and the target direction. The latter follows by expanding a chord between any two radii both at least $a-\delta-\eta$. In the future the target point differs from its old spherical direction of radius $a$ by at most $\delta+\eta+.060(.09)$, including the true material bending. The source performs the two unknown azimuth minima, the full lower material boundary, wedge latitude and longitude gaps, and every time interval. The mixed comparisons survive throughout the prescribed hard domains by the same path decomposition as for the stationary cap.

## Directed and physical evaluations

The frozen source is [the full sector and whole-body evaluator](../scripts/r940_release_a_full_material_sector_of_the_fixed_spherical_cap_through_a_bounded_curvature_cylindrical_face.py), blob `7291e52a33a36b49dffa609719a72efba8de50b9`, with [its parameters](../computations/r940-real-parabolic-release-of-the-complete-spherical-cap-on-the-rising-saddle.json). [Run 47891706924](https://github.com/Rogerhu12/math-research-public/actions/runs/47891706924) completed all fifteen jobs. The support proof used 220,205 interval boxes to depth 36. The earlier 393,216 target rectangles paid a further $0.024109043$ and retained more than $0.0235$. The eight new wedge blocks cover 92,160 lower-label/latitude/longitude stations. Their certified guard includes both unknown crossing angles and every interval between 313 time stations. The eight residual lower bounds in units of $10^{-6}$ are $287702,213077,212943,186137,181884,425485,617834,500303$.

Each of the five archived physical phases has 110,210 world vertices and 220,416 triangles. Each includes the actual full two-jet and normal on the parabolic material rectangle. The largest radial reconstruction discrepancy over all five is $6.99\,10^{-10}$ and the direct maximum error in the three entries of the rectangle's metric is below $3.4\,10^{-16}$. The initial and terminal whole triangle areas are $66.5878083184$ and $54.8996435352$. These are numerical diagnostics of the literal connecting annulus. Its material metric over time has not been certified.

| Phase | Full geometry artifact | Compressed bytes | SHA-256 |
|---|---:|---:|---|
| 0 | 16091923367 | 5012352 | `3c59043c4aa065302059a865d047ac63f38facbbc55fb9bcd51be77b647b98cf` |
| 0.25 | 16091857311 | 5016970 | `10c789e8c410e3a87884f429d4d48fb5cbe59442b6f26e2e125f3f719de1b706` |
| 0.5 | 16092502295 | 5012487 | `530a8dba8914ea21ccccb0b2c9ac28d3be3a3484b6842d76914b442fa2e7a80a` |
| 0.75 | 16091754321 | 5016623 | `b24ec3a0fc00ed6416b1f131905df56453922462c48e76fb50350efb99ae499e` |
| 1 | 16092860199 | 5041887 | `b8a5465c8d01b4e40d8c5feb39709126f90638fe2060697e8d32db6d6158b9ec` |

The source of the time law is the displayed $0.01t+0.08t^{512}$ on this one physical body. A two-generator translation patch whose two bending angles depend on the lower saddle clock would define a separate input and would require fresh whole-body and path estimates.

This supplies an exact moving boundary frame on a complete material annulus outside a fixed positive-curvature cap. Its moving sector crosses a flat open region before bending as a cylindrical strip. This avoids the strictly negative closed-characteristic restriction for projected convex circles. The remaining annulus down to the saddle still needs an embedding inducing the same material metric at every phase.
