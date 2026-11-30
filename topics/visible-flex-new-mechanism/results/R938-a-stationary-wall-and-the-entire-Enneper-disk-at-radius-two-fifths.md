# A stationary wall and complete Enneper disk at absolute normal radius $2/5$

The complete closed placement at $Z_t=-11/10$ is excluded by [the complementary-ball obstruction](R938-complementary-balls-exclude-the-minus-eleven-tenths-wall.md). The point-to-ball conclusions below retain their stated scope; the lower-wall construction translates this stationary piece before trying a closed completion.

This physical input keeps the original hard Enneper disk and its open extension, its marked angular variable, the hard outer rim radius $R_b=\operatorname{fl}(1.02)+3/10$, the width of the planar upper flange, and the three bottom engraving profiles. Change the upper flange height to $Z_t=-11/10$, the stationary parallel radius to $S=2/5$, and the equatorial added depth to $\Delta=1/16$. All phases use the same stationary wall. Changes to the moving connectors and target metric are independent choices. The diameter and radius estimates below use the new placements.

## Stationary geometry and six traces

Set $R_i=\operatorname{fl}(R_{b,\mathrm{old}}+.001)+3/10$, where $R_{b,\mathrm{old}}=\operatorname{fl}(1.02)$, $c=\operatorname{fl}(.003)$, $h=1/16$. On $0<\theta<\pi$ let
$$
 b(x)=\frac{35\Delta}{32h}[1-(x/h)^2]_+^3,\qquad
 L=S+c/\sqrt{\sin\theta}+b(\cos\theta).
$$
Starting at $(R_i,Z_t)$ integrate $(r_\theta,z_\theta)=L(\cos\theta,-\sin\theta)$. Use the unchanged R906 antiderivatives for the $c$ and $b$ terms with these new constants. The metric in these labels is $L^2d\theta^2+r^2d\phi^2$. With $T=\cos\theta\,e_r-\sin\theta\,e_z$ and $n=\sin\theta\,e_r+\cos\theta\,e_z$, the six spatial traces in continued arclength are $(r e_r+z e_z,T,r e_\phi,-n/L,\cos\theta\,e_\phi,-r e_r)$. At the two flat seams $1/L\to0$. The upper flange is the genuine annulus $R_b\le r\le R_i$ at $Z_t$. The bottom disk at $z(\pi)$ retains all three downward marks. These formulas give a single regular $C^2$ stationary piece including its material seams. The bottom height and local stationary metric have changed.

For the unmarked side and both planar faces subtract $S n$. The side then has meridian tangent density $c/\sqrt{\sin\theta}+b(\cos\theta)>0$, and $dr/dz=-\cot\theta$ decreases as $z$ increases. Its circled profile and two planar disks form a convex body $K$, and the unmarked stationary points are on the boundary of $K+\overline B_S$. Each such point has an inner $S$-ball and a supporting plane. This gives the two ordered normal-ball inequalities between all unmarked stationary points. For pairs on the engraved bottom disk the graph Hessian norm is below $.314$ by R893 §2, so Taylor's inequality gives $2S|n_p\cdot(q-p)|\le S(.314)|q-p|^2$ in either order. Engraved points have radius $<.223$ and all side and upper flange points have radius $\ge R_b>1.3199$; their separation exceeds $2S$. Thus the stationary part passes both signs and source orders at $S$.

## The whole physical disk and every disk–stationary pair

Use $E(p)=(p-\bar p^3/3,\Re p^2)$ in complex horizontal coordinates, throughout $|p|\le r_a<.754$ up to the end of the authentic extension. For two points put $h=q-p=\delta e^{i\alpha}$, $m=(p+q)/2$ and $g_p=1+|p|^2$. The exact formula for the chord is $E(q)-E(p)=dE_m(h)-(\bar h^3/12,0)$. Since $|dE_m(h)|=(1+|m|^2)\delta$, its squared length divided by $\delta^2$ is at least $1+2|m|^2-\delta^2/6$. Expanding the exact normal dot product in R910 §3 and using $p=m-h/2$ gives
$$
 \frac{n_p\cdot(E(q)-E(p))}{\delta^2}
 =\left(1-\frac{\delta^2}{3g_p}\right)\cos(2\alpha)
 +\frac{2\delta}{3g_p}\Re(m e^{-3i\alpha}).
$$
The parenthesis is positive. Subtract $2S$ times the absolute normal dot product from the squared chord and divide by $\delta^2$. Since $.8/(3g_p)-1/6>0$, the difference exceeds $.2+2|m|^2-.534\delta|m|\ge .2-.036\delta^2>.11$. This proves the strict ball inequalities for every distinct ordered pair on the disk. Its horizontal projection is injective since the cubic term has Lipschitz constant at most $.754^2<1$.

For a ball based at a stationary side point, the horizontal radius of its center is at least $R_i$. Indeed $r-S\sin\theta=R_i+2c\sqrt{\sin\theta}+\int_0^\theta b(\cos v)\cos v\,dv\ge R_i$, with the last integral nonnegative by symmetry. Both balls centered from the upper flange have horizontal radius at least $R_b$. The disk satisfies $|E_h|\le r_a+r_a^3/3<.898$, leaving horizontal distance greater than $S$ to these centers. On the bottom even the upward-displaced center of an engraved point has height at most $Z_t-2S+S=-1.5$, more than $S$ below the entire disk.

Conversely the lower extent of either $S$-ball based at $E(p)$ is bounded below by
$$
 -x-\tfrac25(1-x)/(1+x)-\tfrac25,\qquad x=|p|^2\le .754^2 .
$$
The right side decreases with $x$ and is greater than $-1.09$. Every stationary point has height $\le -1.10$, hence lies outside either ball. The gap in height also separates the two physical pieces. All these inequalities are invariant under axial rotation and consistent angular registration of the disk.

## Whole-shell diameter budget and remaining tests

The stationary points are within $S+.000025$ of the closed cylinder $r\le1.33$, $-1.576\le z\le-1.49$. In the meridian after subtraction of $S n$, the radial excess over $R_i$ is at most $2c+\Delta h/(2\sqrt{1-h^2})$, and the depth below $Z_t-S$ is at most $c\pi+\Delta$ since $\sqrt{\sin\theta}\le1$. Engraving depth is bounded by $.000025$. The stationary diameter is therefore less than $\sqrt{2.66^2+.086^2}+.80005<3.47$.

One useful admissible envelope for the moving pieces is
$$
 r\le1.53,\quad -1.12\le z\le 1.05,\qquad
 (r+1.33)^2+(z+1.576)^2\le(3.599)^2 .
$$
Any two points in this envelope have separation at most $\sqrt{3.06^2+2.17^2}<3.76$. The maximum separation of an envelope point from the above cylinder is bounded by $\sqrt{(r+1.33)^2+(z+1.576)^2}$ because $z\ge -1.12$. Its separation from any engraved stationary point is less than $3.599+.400025<4$. The complete rotated Enneper disk satisfies this envelope. A new closed completion whose moving points satisfy it in phase zero therefore has $D<4$, so the tested absolute radius $2/5$ exceeds the required $D/10$. The bottom disk itself has a fixed open subset of diameter greater than $0.2(4)$ available for the holding region.

The proof covers the new stationary part, the full hard disk and every contact between them. The connector metric, its physical realization, the all-phase contacts involving any connector, and the held displacement are additional conditions. The diameter estimate for a future completion requires that completion to satisfy the stated envelope or furnish its own diameter bound.
