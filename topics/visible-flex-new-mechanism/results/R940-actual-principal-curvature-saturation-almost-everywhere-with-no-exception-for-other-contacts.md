# Actual principal curvature saturation almost everywhere with no exception for other contacts

**Proved.** Use the fixed smooth initial metric and image, six axis trajectories, double displacement witness and tube window $I=(.298826,.298830)$ of [the fixed initial problem](./R940-only-the-tube-can-stop-uniform-descent-on-a-three-mirror-sphere-at-one-fixed-initial-metric.md). For almost every $R$ in this window, if the infimum of the uniform log error is positive then there is a conformally registered embedded $C^{1,1}$ individual peak sphere $X$ for the equivalent weighted problem $E_0(R)$ of [the limiting equilibrium](./R940-vanishing-heat-weight-gives-a-nonzero-contact-stress-calibrated-by-the-limiting-immersion.md). Its reach is $R$ and
$$
              \max(|\kappa_1(p)|,|\kappa_2(p)|)=1/R
                          \quad\text{for almost every }p.           \tag{1}
$$
This includes points on actual two-sided sheets at distance $2R$. The same sphere has a nonzero calibrated focal stress with full spatial support. The statement concerns the actual Hessian of the limit. Its metric need not be the target when the infimum is positive.

Put $k=1/R$. By [the circular arc formula](./R940-every-short-two-point-contact-is-a-probability-of-focal-variations-on-a-real-circle.md) the limiting equilibrium is
$$
   b DS_X[V]=\sum_m \alpha_m\operatorname{sgn}(w_X(m)-u(m))\dot w_X(m)[V]
                     +\int T_X[V]\,d\rho+\int D\Gamma[V]\,d\sigma .    \tag{2}
$$
Here $b>0$, the label probability is supported on a finite net, and the last integral over diameter chords has absolute value at most $C\int|V|\,d\zeta$ for their finite endpoint measure $\zeta$. The focal operator is
$$
         T_X[V]=\epsilon N\cdot\nabla^2_G V(a,a)
                               -2k\,dX(a)\cdot dV(a)
$$
on signed $G$-unit directions, $G=X^*e$. In particular for the smoothings $X_\delta$ of the equilibrium proof one has
$$
                         T_X[X_\delta]\to -k\quad\text{in }L^1(\rho).
                                                                    \tag{3}
$$
No regularity of the supports of these measures is assumed.

## What diameter pairs can pay

Use ordinary local chart distance. At almost every $p$, and at all its reflected copies, $\zeta(B(p,r))\le C_p r^2$ for all small $r$ by differentiation of finite measures. Work also away from the mirrors and net and at a differentiability point of $dX$. Take $A_h$ as in (1) of the limiting equilibrium proof, including its copies. Along the same frequency subsequence, $h=1/k_l$,
$$
        DS_X[A_h]\ge c h^{19/5},\quad
        \max_m|\dot w_X(m)[A_h]|\le C h^4,\qquad
        \|D^i A_h\|_\infty\le C h^{2-i}\quad (0\le i\le2).
$$
The diameter term in (2) is now $O_p(h^4)$. The focal operator is uniformly bounded on these bumps and vanishes off the copies of $B(p,C h)$. Hence the spatial projection of $\rho$ gives $\overline B(p,C h)$ mass at least $c' h^{19/5}$ for sufficiently small such $h$, by reflection invariance. This proves full support.

## Testing (2) at a differentiability point

Suppose both principal curvatures at such a $p$ have absolute value strictly less than $k$. In material coordinates centered at $p$ let $Z$ be the quadratic Taylor polynomial of $X$. For some $d>0$, in a sufficiently small chart
$$
                         T_X[Z]\le-k-4d
$$
for **all** signed unit directions there. This follows by evaluating at $p$, using the strict gap for the Hessian term and $-2k$ for the second term, then using continuity of $G$, its Christoffel symbols and $X,dX$. For any sufficiently small $\beta>0$ shrink further to have $|X-Z|\le\beta r^2$ and $|dX-dZ|\le\beta r$ for $r$ the distance to the center.

Take a smooth cutoff $\xi$ equal to one on the inner half of the chart, supported in it, and $\chi=\xi(1+r^2/h^2)^{-4}$. Include disjoint reflected copies as usual. In (2) take
$$
                         V_\delta=A_h+C_2\chi(Z-X_\delta).
$$
Fix $h$ first and pass to $\delta\downarrow0$. In the region $\xi=1$ the limiting focal integrand for the correction before multiplication by $C_2$ is
$$
                 \chi\,(T_X[Z]+k)+O(\beta\chi)
                         \quad\text{in }L^1(\rho)                  \tag{4}
$$
by (3) and the product rule. Indeed the cutoff derivatives have size at most $C\chi/(h+r)^i$ for orders $i=1,2$, and the factors with zero or one derivative on $Z-X_\delta$ converge uniformly to the Taylor differences. The constants here can be taken independent of the final chart radius. On the fixed outer transition region the integrand is $O_{\xi}(h^8)$ in the limit by the same product rule. Choose $C_2$ large enough to absorb the bounded $T_X[A_h]$ on its support, where $\chi$ has a fixed positive lower bound, then $\beta$ sufficiently small. Thus the limiting **upper** focal cost in (2) is at most $C_\xi h^8$.

The diameter term for the correction is bounded in the limit by a constant times
$$
                \int (1+r^2/h^2)^{-4} r^2\,d\zeta=O_p(h^4).
$$
Sum on dyadic annuli and use the upper quadratic mass bound at the center. The net derivatives remain $O(h^4)$ and the limiting $S$ derivative is at least $c'' h^{19/5}$ for small $\beta$ and $h$. For the details, $\chi(Z-X)$ has $L^1$ norm $O(\beta h^4)$ and its derivative has $L^1$ norm $O(\beta h^3)$. Apply the two estimates (3) of the [lacunary proof](./R940-almost-every-point-of-a-critical-limit-must-saturate-curvature-or-have-an-actual-distinct-contact.md) with coefficients $k_l^{-4/5}$ and its off-net integration by parts. The main-frequency cost of this correction is at most $C C_2\beta h^{19/5}$, and the earlier and later frequencies are smaller order. The derivative passages hold in $C^{1,\gamma}$ for fixed $h$ and $\gamma<1$. We can choose $\beta$ after $C_2$ and before fixing the chart radius, since the main estimates use only the local uniform bounds, the gap and the fixed bump shape.

Consequently (2) implies $bc''h^{19/5}\le C_p h^4+C_\xi h^8$ along the subsequence, a contradiction. This proves (1). In particular an exclusion of such peak spheres can now use a single pointwise curvature inclusion almost everywhere, without a second alternative on the set of diameter contacts.
