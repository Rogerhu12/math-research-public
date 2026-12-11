# R1882. Closing both entire developed graph caps and the moving waist while keeping the full angular metric

**Proved on the actual balanced R1808 sphere.** One closed strongly spatially $C^2$ continuous family of embeddings joins the two aligned marked endpoints. It has the exact common metric on both complete disks $|x|\ge16/5$ of [R1878](R1878-true-complete-graph-caps-from-the-balanced-latitude-through-the-pole.md), including their two rims, and on a fixed open waist ribbon. It has the exact $g_{qq}$ everywhere. Both endpoint amplitude conclusions persist. There is a positive common reach, with the specified $.1D_0$ bound on time neighborhoods of both ends. No lower bound $.1D_0$ for the remaining times is proved. The two other metric rows on the two intervening annuli remain open.

The construction uses the height trace of R1878. The spatial latitude of R1836 is no longer imposed. In particular one cannot import its meridian reserves, fixed pole positions or the R1848 joint contact estimates into the following family.

## Matching without discarding any part of either disk

Write $b=16/5$, $G=g_{qq}$ and $W=\operatorname{diag}(1,1,.12)$. Use the aligned endpoint surfaces of R1820, its centered moving waist and the entire graph disks of R1878. Both endpoints satisfy the positive weighted support inequality $WF\cdot n>0$ and have strictly star-shaped horizontal projections of all the interior material circles, by R1820. The same is true in the waist ribbon. On the developed northern disk, use a horizontal translation so the pole projects to zero, as fixed in R1878. Its full horizontal projection is a diffeomorphism onto a strictly convex domain containing zero. In particular the rim is a smooth positive radial graph with increasing azimuth and with horizontal speed bounded away from zero.

Use $q=0$ as marked starting point. The projection there has azimuth zero by the reflection normalization of R1878. For each fixed azimuth $\phi$ the projected material circles near this rim on the inside are graphs with radial derivative $R_x|_\phi<0$. Indeed the projected chart is regular, $x$ increases inward, and the outward planar normal has positive dot product with the radial direction. The sign is uniform in time by compactness. The same conclusion holds on a short strip just outside the disk after matching the two-jet at the rim.

We give the matching explicitly, since the graph theorem need not hold beyond the stated domain. For any given regular star-shaped latitude use as fields the projected radius $R(x,\phi)$, the starting angle lift $\phi_0(x)$ at $q=0$, and the physical height $Z(x,q)$. On the northern intervening cylinder start with the linear interpolation in time of these fields of the two full endpoints, keeping the indicated independent variables. They obey $R>0$, $|Z_q|<\sqrt G$. Both endpoint starting lifts are zero. In the waist collar interpolate by a spatial cutoff with the actual ribbon fields, using the continuous lift from zero at the central waist. On the other end take the differences between the three actual graph fields and their interpolated references at $x=b$, through two $x$ derivatives from inside the disk. Add their degree-two Taylor polynomials in $x-b$ to the references on the free side, multiplied by a cutoff supported in a narrow exterior collar and equal to one near $b$.

All three differences and their jets vanish at the two end times. Smooth dependence in the tangential variable and continuity of the required jets hold by the boundary regularity of R1878. A sufficiently narrow fixed collar preserves both strict inequalities by convexity at $b$ and uniform continuity. These input fields match the graph data through two derivatives. The same procedure works at the southern disk. One can use the centrally inverted northern construction with the material half-turn, since the endpoint data and the centered waist germ have this symmetry. Equivalently do the southern interpolation with its own matching jets.

For every interpolated circle put
$$
 \sigma(q)=\sqrt{G-Z_q^2},\quad
 v(\phi)=\sqrt{R^2+R_\phi^2},\quad
 m=\frac{\int_0^{2\pi}\sigma(q)\,dq}{\int_0^{2\pi}v(\phi)\,d\phi}.
$$
Use the unique increasing azimuth lift satisfying
$$
 m\int_{\phi_0}^{\phi(q)}v(\alpha)\,d\alpha=\int_0^q\sigma(u)\,du .
$$
The output horizontal position is $mR(\phi(q))(\cos\phi(q),\sin\phi(q))$. Together with $Z$ this has the exact $G$. This operation is the identity on every true prescribed star-shaped latitude: $m=1$ and the original azimuth solves the equation. Consequently it preserves the full matching two-jets at the rim. To see this directly, apply the same formula to the actual graph fields just inside the rim and differentiate twice from both sides. All required tangential derivatives of the input jets coincide, the denominators are strictly positive, and the value on the graph side is exactly the graph. The result equals the given endpoints at both times. On the disk interior keep its original embedding, without assuming that any deeper family of material circles is star-shaped.

## An embedding criterion that uses only a rim collar

Write $R$ for the resulting geometric radius on the free annulus, and express its height $Z$ at fixed azimuth. In such a half-plane the function
$$
 \Psi=Z/R^{.12}
$$
has strictly positive $x$ derivative where $WF\cdot n>0$ in the chosen orientation. In particular it is increasing near the waist and on the entire free part at both end times. On the northern graph use the actual independent planar radial coordinate $R$. Its graph height $Z^{\rm cap}(R,\phi,t)$ needs
$$
 .12 Z^{\rm cap}-R Z^{\rm cap}_R>0,                            \tag{1}
$$
which means that $\Psi$ increases strictly towards the pole. The left side is continuous up to the projected center using the Cartesian product $X_{xy}\cdot\nabla Z^{\rm cap}$ there. Both endpoint graphs satisfy (1) by their weighted support and positive vertical normal. At intermediate times a uniform large upward translation gives (1) on the entire northern disk, including the center. Use the reflected inequality and a downward translation in the south.

Here is a simultaneous choice. Let $T(x)$ vanish near the waist, become positive on the northern free annulus and be a positive constant on the entire northern disk. Arrange
$$
 T'-.12 T\, R_x/R\ge0
$$
on the free annulus, strictly outside the fixed near-waist region. To construct it solve $T'=kT+\chi$ from zero with a nonnegative smooth forcing beginning in the known positive waist collar, using $k>\sup .12|R_x/R|$ on the compact free strip. Taper the right side smoothly to zero inside the uniform rim strip where $R_x<0$. This keeps the required strict inequality on the taper and the constant part near the rim. Use a negative reflected choice in the south. The derivative inequality there follows in the same way from $R_x>0$ near the southern rim and a common bound on both annuli.

Add $A(t)T(x)$ to the vertical coordinate. A nonnegative sufficiently large $A$ makes (1) and its southern counterpart strict and makes $\Psi_x>0$ on all free parts, since the relevant minima against a strictly positive correcting coefficient are on compact sets. The near-waist inequality is preserved. Take $A(t)=0$ at both endpoints and ramp to the large value within endpoint time windows where the original inequalities already hold. The correction leaves the height derivative in $q$ unchanged. On each entire disk it is a single rigid translation at each time. Thus it preserves the three full-metric regions and the global angular row, including the full jets at each join.

In any open vertical half-plane from the axis the two graphs, intervening strips and waist now concatenate with a strictly increasing $\Psi$ from south to north. On the graphs this uses the projection diffeomorphisms and (1), irrespective of the shape of the inner material latitudes. A distinct pair in that half-plane cannot coincide. Different azimuths are disjoint off the axis, and precisely the two poles lie on the axis, with opposite signs of height. The strict derivative and nonzero angular speed give immersion on the strips. The disks are regular through their poles. This proves a closed embedding at each time with the asserted strong spatial continuity.

## Quantitative scope

The compact family of embeddings has a positive common reach. In a finite atlas, uniform immersion and second derivative bounds give a uniform bound for $2|n(p)\cdot(F(q)-F(p))|/|F(q)-F(p)|^2$ near the diagonal. Away from that diagonal use positive compact separation. The normal ball criterion follows directly since two distinct nearest points would violate it at any strictly smaller radius. Near each end the same estimates can use the strict endpoint margin over $.1D_0$ by taking the diagonal limit via the second fundamental form and then using compactness off the diagonal. The prescribed endpoint positions preserve the initial diameter, the full Euclidean marked displacement and unequal enclosed volumes of R1808.

The added translations can make meridians long, so the construction provides no estimate approaching the required free $g_{xx}$ or $g_{xq}$. Its gain is that the two full isometric regions reach the specified intermediate latitudes and both poles in a single actual closed embedding for every time.
