# A nearly normal geodesic from every marked boundary angle at finite metric tolerance

**Proved on 2026-12-05.** Let a compact $C^2$ embedded annulus with induced metric $I$ be labelled by $[0,L]\times S^1$. Assume
$$a^2g\le I\le b^2g,\quad g=ds^2+P(s)^2du^2,\quad 0<a\le b,\qquad P(s)\ge p>0.$$
The two boundary circles have their prescribed angle registers. A fixed permitted rotation of one register is absorbed in $u$. For a chosen lower mark $u_0$ and any $0<\eta<1$, there is a unit-speed curve $\gamma$ joining the boundaries, geodesic throughout its open interval, whose actual length $l$, initial angle $u$ and terminal angle $v$ satisfy
$$aL\le l\le bL,\qquad
 d_{S^1}(u,u_0)\le \frac{(b-a)L}{\eta a p},\qquad
 d_{S^1}(v,u)\le \frac{L}{p}\sqrt{(b/a)^2-1}.$$
At the lower boundary let $e_0$ be the unit tangent to the rim and $m_0$ the inward unit conormal in the actual tangent plane. At the upper boundary let $m_1$ point outward from the annulus into the receiving cap. The actual endpoint tangents satisfy
$$\big|\gamma'(0)\cdot e_0(u)\big|\le\frac{\eta ap}{|X_{0,u}(u)|}\le\eta,\qquad
 \gamma'(0)\cdot m_0(u)>0,\qquad \gamma'(l)=m_1(v).$$
The analogous conclusion from each mark on the upper boundary has an exactly normal endpoint on the lower rim. These statements only use distances constrained to the given annulus. For $a=\sqrt{1-\varepsilon}$, $b=\sqrt{1+\varepsilon}$ and $\eta=\sqrt{\varepsilon}$, the change of both endpoint angles and the initial tangent error are $O(\sqrt{\varepsilon})$.

**Proof.** Among all crossing curves minimize the actual length plus $\eta ap\,d_{S^1}(u,u_0)$, with both endpoints free on their respective rims. Compactness, lower semicontinuity and arclength parametrization give a minimizer. The meridian from $u_0$ is a competitor of length at most $bL$. Every crossing costs at least $aL$. The two bounds yield the first estimate on the initial angle. Minkowski's inequality gives, for any crossing,
$$l\ge a\sqrt{\big(\int |ds|\big)^2+p^2\big(\int|du|\big)^2}
 \ge a\sqrt{L^2+p^2d_{S^1}(v,u)^2}.$$
It yields the bound on the terminal angle, allowing radial reversals and arbitrary winding of the competitor.

A second visit to the lower rim after positive arclength is impossible. Removing that first piece saves at least $ap$ times the distance between the two lower angles, while the penalty increases by at most $\eta ap$ times that distance. If the angles agree the penalty stays fixed and the saving is strictly positive. Similarly the minimizer stops at its first visit to the upper rim. Its interior is consequently a geodesic for the actual metric. The endpoint tangents exist by the geodesic equation in smooth charts with bounded Christoffel symbols. Varying the endpoints along each rim uses boundary-preserving ambient coordinate flows and the first variation of length. At the upper end the endpoint tangent is orthogonal to the rim. At the lower end the two one-sided variations and the Lipschitz bound of the angle penalty give the displayed tangent bound, including its two angular corners. Finally, $|X_{0,u}|\ge aP(0)$ and $\eta<1$ guarantee transversality. The side from which the curve meets each rim fixes the stated signs.

**A hard spatial test.** Suppose the same closed surface has reach at least $r>0$. Set $B=1/r$ and
$$D_B(\theta,d)=\int_0^d [1-\cos((\theta-Bt)_+)]\,dt .$$
For every fixed unit spatial vector $w$, let $\theta_0$ be the minimum possible angle between $w$ and the lower conormal in its allowed interval of initial angles, reduced by $\arcsin\eta$ and clipped below at zero. Let $\theta_1$ be the minimum possible angle to the upper conormal at all permitted terminal angles. Put $C_w=\inf w\cdot[X_1(v)-X_0(u)]$ over the same allowed endpoints. Necessarily
$$ C_w+D_B(\theta_0,aL/2)+D_B(\theta_1,aL/2)\le bL.$$
Indeed the geodesic has spatial curvature at most $B$. Integrate the two tangent losses over disjoint intervals of length $aL/2$. The middle contributes at most its arclength. Any strictly positive excess, proved with enclosures on the actual prescribed hard data, excludes the proposed registration and length at the given tolerance regardless of the intervening shape. If the end phase is free, excluding all phases requires the corresponding uniform test. The test applies after interchanging the penalized and free rims as well. With no reach hypothesis the endpoint and angle conclusions above still hold.

The [earlier two-tangent-plane comparison](../scripts/r938_bound_registered_wide_rim_distances_by_material_paths_and_both_true_endpoint_tangent_planes.py) allows arbitrary shortest-path headings in each plane. The finite-tolerance reach projection argument uses additional hard point and distance information. The present minimization supplies an almost prescribed heading at one movable endpoint and the exact conormal at the other directly from the annular metric.

## Free boundary labels and an ambient starting penalty

There is also a version independent of both angle registers and of $p$. For any fixed physical point $x_0$ of the first rim, minimize the crossing length plus $\eta|x-x_0|$, where $x$ is its starting point and $0<\eta<1$. If every point of each rim has a crossing of length at most $bL$ and every crossing has length at least $aL$, then
$$|x-x_0|\le(b-a)L/\eta,qquad |T(0)\cdot e_0(x)|\le\eta,qquad T(l)=m_1(y).$$
The bound $l\le bL$ is retained. These assumptions follow for every radial reference in the stated tolerance even when all boundary angle labels are free. The triangle inequality gives the shortening argument directly: cutting off a positive first piece ending on the first rim can increase the penalty by at most $\eta$ times that piece's Euclidean chord, hence by strictly less than its length. The ambient norm is 1-Lipschitz along the true rim, so the same endpoint variation gives the tangent bound, including when $x=x_0$. The terminal angle now ranges over the entire second rim.

Suppose an independently verified chord chain on a closed surface of reach $r$ yields $aL\le C$, and a hard point-to-rim lower distance gives $bL\ge F$. Then in the conormal test one may use
$$
 |x-x_0|\le (b/a-1)C/\eta,\qquad l\le bC/a,\qquad l/2\ge aF/(2b).
$$
For each cell of the opposite hard rim one can choose a different support direction and certify the chord cost and the two turning losses there. Excluding **every** terminal cell for a single $x_0$ excludes the whole class. Another valid half-length lower bound in each such test is half its minimum Euclidean endpoint distance. These statements only need the two known boundary curves and their conormals, the reach hypothesis, and the crossing length comparisons. They apply separately to binary input curves and to any continuum curves to which the input enclosures have been transferred.
