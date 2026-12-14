# A power of the area loss controls the whole distribution of contact lengths

**Proved.** Use the nonexpanding homeomorphism and notation of [the all-contact area estimate](./R940-all-long-contact-arcs-together-cost-cubic-area-under-a-single-short-marking.md). Assume the [finite jet version](./R940-one-rational-polynomial-middle-excludes-the-contact-oscillator-at-every-allowed-radius.md) of the oscillator exclusion, and put $m$ equal to its last derivative order plus two as in the [width gap](./R940-active-circular-bands-cost-a-definite-fraction-of-their-area-even-for-a-one-sided-metric-comparison.md). Write $A(h)$ for the physical area of all the feet on fibers containing a spherical arc of length at least $h$. Then for every $0<h\le\pi r$, $0<r\le R$,
$$
        \Delta\ge c\, A(h)^3\, r^{4m+6}\,
                              \min(1,h/r)^{4m+20}.                              \tag{1}
$$
The constant depends only on the metric and upper radius, not on a marking, radius or length threshold. Here $\Delta$ is total material area minus physical area. The powers are sufficient bounds and no optimality in $h$ is claimed.

For an application suppose additionally that the hypotheses of [the exact arc pressure identity](./R940-an-exact-price-on-genuine-contact-arcs-at-positive-radius.md) hold on the physical surface with maximal angular length at most $d<\pi$. In particular its actual curvature satisfies the two stated gaps there. If the **positive** part of $-\sigma r H$ on the relative interiors of the arcs of sign $\sigma$ is bounded by $B\,dA_S$, then
$$
             F_{\rm pressure}(1)
           \le C_d B\min\left(1,
                  \left(\frac{\Delta}{r^{4m+6}}\right)^{1/(2m+13)}\right).        \tag{2}
$$
Here and below a subscript $d$ allows also the fixed metric and radius bound. Indeed on arcs with angular length less than $\eta\le1$ the weight is at most $C\eta^2$. The remaining sites have area at most $A(r\eta)$, with weight bounded by $\sec(d/2)-1$. Insert (1) and use $\eta=(\Delta/r^{4m+6})^{1/(4m+26)}$ when this lies in $(0,1)$. At zero use the limit, and for larger loss use the uniform bound. The same estimate applies to the integral of the nonnegative weight against area itself, with $B=1$, even without a pressure equation whenever the indicated arc interiors are disjoint and measurable. It does not assert that the positive-part hypothesis is automatic for an arbitrary unilateral stress.

## Scale the charts to the length threshold

Put
$$
    \eta=\min(1,h/r),\qquad b=r\eta,\qquad
               \Delta_*=\Delta/b^2,\qquad \zeta=b^{m+3}/r^2 .
$$
Use length units $b$ on the material and physical surfaces. The scaled reach is at least one and the supporting spheres have radius $1/\eta$. The scaled material metrics $g/b^2$ have uniform smooth bounds in normal coordinates of a fixed small radius. Indeed such coordinates are obtained from fixed-metric normal coordinates by argument scaling by $b\le R$. In particular the injectivity and convex normal radii have positive uniform lower bounds. The number $\zeta$ is bounded above; in comparisons using smallness we may replace it by $\min(1,\zeta)$, which is comparable.

We detail the dependence of the preceding all-contact proof on this choice of units. The coarea inequality (2) of that proof uses the scaled area loss $\Delta_*$. Its local inverse distance bound (3) is uniform since the scaled reach is at least one. The small Jordan disk argument there is uniform in the scaled metrics: a fixed small ball has uniformly small area compared with the full material area by the lower bound on total scaled area and the uniform normal charts.

Use the two-anchor reduction in that proof with anchor separation $\min(h,\pi r/4)/b$ in scaled units, between $\pi/4$ and $1$. Keep the first third as before. After choosing a sign, one anchor index and a compact subfamily, the accounted scaled area is at least $A(h)/(8 b^2)$. The midpoint chart boxes of the crossing construction have fixed small size in scaled units. At most $C/b^2$ boxes suffice: choose a maximal separated set of physical positions at a fixed small scale. Disjoint smaller ambient balls each contain a uniform area in a tangent graph. The total scaled area is at most $A_g(M)/b^2$. Only a fixed finite number of unit-direction boxes is needed at each position.

Consequently one box accounts for scaled area at least $c A(h)$ before restricting to the kept short pieces. Its crossing label set $Y$ in a bounded interval has measure $y=|Y|$ satisfying
$$
                              y\ge c A(h)\eta^2 .                              \tag{3}
$$
To verify this, the label-to-initial-data Lipschitz bound in the all-contact proof is uniform: the contact pieces have lengths bounded below, the normal is 1-Lipschitz and the circle equation has acceleration $\sigma\eta N$. Continuing the circles from these data for times in $[-2\pi/\eta,2\pi/\eta]$ covers the original sites of the box. Their explicit formula is
$$
     X(s)=X(0)+\eta^{-1}\sin(\eta s)T(0)
                     +\sigma\eta^{-1}(1-\cos(\eta s))N(0).
$$
On that time range the Lipschitz bound in the label is $C/\eta$ and the speed in time is one. The area is at most $Cy/\eta^2$, by rescaling the label by $1/\eta$ before using the Lipschitz area estimate. This proves (3). On a **fixed small central** interval $I=[-a,a]$ all derivatives through order two in $s$ have uniform Lipschitz bounds in the label. The full coarea length excess estimate there is $\le C\Delta_*$.

## Retain the size of the two-geodesic comparison

Assume (1) fails along a sequence, so that
$$
                          \Delta_*=o(y^3\zeta^4) .                             \tag{4}
$$
Indeed $b^2(A(h)\eta^2)^3\zeta^4=A(h)^3 r^{4m+6}\eta^{4m+20}$. We can take $y>0$. At least half of $Y$ has material length excess on $I$ bounded by $e=C\Delta_*/y$ with a fixed large constant. For some $\xi\downarrow0$ sufficiently slowly one still has $\Delta_*=o(\xi^2 y^3\zeta^4)$. Partition the bounded label range into intervals of length $\xi\zeta$. One part contains two good labels at separation $\delta$ with
$$
                c\,y\xi\zeta\le\delta\le\xi\zeta,\qquad
       \delta+\frac{\sqrt e+\sqrt{\Delta_*}}{\delta}=o(\zeta).                  \tag{5}
$$
This follows by the measure bound and (4). In particular both errors tend to zero in the scaled coordinates. Denote the two circles by $X_1,X_2$ and set $Z=(X_2-X_1)/\delta$. This is uniformly bounded with uniformly bounded first derivative on $I$.

As in the all-contact proof approximate their material pullbacks by constant-speed minimizing geodesics $\gamma_i$ in the scaled metric, uniformly within $C\sqrt e$ on $I$. The speeds are $1+O(e)$. By the inverse distance bound and (5), their positions are $O(\delta)$ apart, and the same holds for their initial data since the interval has fixed size. Linearize the geodesic flow at $\gamma_1$ using the initial data difference divided by $\delta$. This gives a bounded Jacobi field $Y_0$ whose product by $\delta$ approximates the geodesic difference with error $O(\delta^2)$ in a fixed normal chart. We may take the base geodesic to have unit speed: changing both speeds to one with unchanged initial points and unit directions costs $O(e)$ in each position, absorbed by $C\sqrt e$. All these constants are uniform by the scaled normal chart bounds.

On a fixed smaller interval and for $u=0,1,-1$ compare the first site at time $s$ with the second at $s+u\delta$. In the scaled distance estimate the chord is $O(\delta)$, so the additive error there is at most $C(\delta^3+\sqrt{\Delta_*})$. Taylor expansion of the geodesic flow, the distance in a smooth chart and the circles gives
$$
      \big|\, |Y_0+u\gamma_1'|_{g/b^2}-|Z+u X_1'|\,\big|
             \le C\left(\delta+\frac{\sqrt e+\sqrt{\Delta_*}}{\delta}\right)
                  =o(\zeta).                                                   \tag{6}
$$
For the distance expansion one may simply compare the metric on an $O(\delta)$ coordinate ball with its value at the initial site. The inequalities use no differential of the inverse marking.

The normal component of $Z$ relative to the first circle is $O(\delta)$ by the rolling inequalities. Its component $Q$ along the first fixed binormal is trigonometric with frequency $\eta$. At zero its absolute value is bounded below uniformly by transversality of the label and the horizontal component bound on the tangent, exactly as in the all-contact proof. Therefore $|Q|\ge c_2>0$ on a uniform smaller interval centered at zero. Square (6) and compare the constant and linear terms in $u$. For the transverse scalar Jacobi component $J_0$ this yields $|J_0^2-Q^2|=o(\zeta)$ uniformly there. After a sign choice $|J_0-Q|=o(\zeta)$, with both functions bounded below in absolute value.

Use now the original arclength variable $b s$ on this interval. The scalar field satisfies the original Jacobi equation and the trigonometric width has frequency $1/r$. The length $L$ is a fixed positive multiple of $b$. The relative lower bound in the width gap is at least
$$
                    c\frac{L^{m+3}}{L^2+r^2}\ge c'\zeta,
$$
contradicting (6). This proves (1).

The original all-contact proof used fixed positive $h$. This refinement allows it to decrease independently of the radius and the comparison error. The loss-to-pressure exponent in (2) is less than one and by itself gives no zero-loss continuation theorem.
