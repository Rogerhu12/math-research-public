# Almost every point of a critical limit must saturate curvature or have an actual distinct contact

**Proved.** Keep the class of [three-mirror motions with fixed initial map and metric, fixed six marks and a uniform double displacement witness](./R940-only-the-tube-can-stop-uniform-descent-on-a-three-mirror-sphere-at-one-fixed-initial-metric.md). Use the same interval $I=(.298826,.298830)$ of permissible strict tube thresholds, the same log factor $u$ of the initial metric, and arbitrary $0<\eta<1/4$. This proof gives a different fixed objective between $1/(1+\eta)$ times the maximum absolute log error and that error. Its infimum $E(R)$ is nondecreasing on $I$.

At every $R\in I$ with finite upper left slope of $E$, hence almost everywhere in $I$, the following holds. If $E(R)>0$, every minimizing sequence admits individual poses along a subsequence converging in $C^{1,\alpha}$ to a maximizing $C^{1,1}$ embedded sphere $X$ with reach $\ge R$ such that at **almost every** material point $p$ at least one of the following is true:
$$
  \begin{split}
        &\max_i|\kappa_i(X,p)|=1/R,\quad\text{or}\\
        &\text{there is }q\ne p\text{ giving equality in the
            radius-}R\text{ normal-chord bound in either order}.
  \end{split}                                                       \tag{1}
$$
The first condition concerns the actual almost-everywhere Hessian at $p$, not an essential supremum over a neighborhood. This distinction matters for arbitrarily dense oscillations. The [one free open patch criterion](./R940-one-free-open-patch-anywhere-on-the-actual-limiting-sphere-suffices-for-descent.md) uses a different bounded functional. Neither result rules out a fully saturated limit. The implication that zero infimum is equivalent to zero infimum of true unweighted strain is common to both.

## A bounded functional with a first variation detectable at small scales

For $j\ge1$ put $k_j=2^{j^2}$, $a_j=k_j^{-1/2}$, and cycle the coordinate index $i_j$ through $1,2,3$. Take a smooth odd function $f$ equal to $z$ for $|z|\le .7$ and zero for $|z|\ge .9$. Write $N$ for the outward unit normal. Define
$$
 \begin{split}
     B_j(X)&=\int_{S^2} f(N_{i_j})\sin(k_j X_{i_j})\,dA_X ,\\
     B(X)&=\sum_j a_j B_j(X),\qquad
     S(X)=\tfrac12+\pi^{-1}\arctan B(X).
 \end{split}                                                       \tag{2}
$$
Use (1) of the one-patch proof with this $S$ replacing its signed-distance sum. All values are invariant under the mirrors and independent of registration. The same net argument, common compactness window and weighted error comparison apply. In particular, if the infimum is positive, a fixed finite net suffices to capture all near-maximal costs in that window, and the extrema of the new maps after normalization are also controlled there.

We record two estimates for a velocity $V$ along the maps. Constants are uniform on the normalized class of bounded log factor and tube bounded below, in a fixed finite atlas. Norms and integrals on the right can use the round metric.
$$
 \begin{split}
        |D B_j[V]|&\le C(1+k_j)\int |V|,\\
        |D B_j[V]|&\le C\int(|V|+|dV|).                            \tag{3}
 \end{split}
$$
For the first estimate differentiate the integral. The coefficients of $dV$ depend smoothly on $dX$ and the sine and their first weak derivatives are bounded by $C(1+k_j)$ by the uniform spatial Hessian bound. Integrate by parts, giving the estimate. For the second, the only unbounded multiplier in the differentiated integral is $k_j\cos(k_j X_i)$, with $i=i_j$, multiplied by $f(N_i)V_i$. On the support of $f$ the surface gradient of $X_i$ has squared length $1-N_i^2$ bounded below. Write this multiplier as the derivative of the sine along
$$
                           \frac{\nabla_{G} X_i}{1-N_i^2}
$$
and integrate by parts, using a smooth cutoff away from $|N_i|=1$. This vector and its weak derivatives are uniformly bounded there. This proves the second estimate. Both arguments apply to the $C^{1,1}$ limits. For each fixed $j$ the original derivative formula before integration by parts is continuous under $C^1$ convergence of maps and velocities. Therefore the derivative series in (2) converges uniformly on the bounded classes of velocities here, including along sufficiently short straight updates, by the second estimate. It gives uniform first-order expansions by finite truncation and integration of derivatives. The derivative of the final arctangent transformation is bounded away from zero on the bounded area window.

## A point with genuine slack

Take a maximizing limit $X$ and suppose the complement of (1) has positive measure. Choose in it a point off all mirrors and net labels where $dX$ is differentiable. Such points have full measure among the candidates by Lipschitz regularity. In a small chart centered there take the quadratic Taylor polynomial $Z$ of $X$. At zero the Hessian has the asserted two-sided curvature slack. Symmetry of the second derivative at the chosen point can also be required, since it holds almost everywhere. For any sufficiently small $\beta>0$ there is $r_0>0$ such that on $|z|\le 4r_0$
$$
              |X-Z|\le\beta |z|^2,\qquad
                    |dX-dZ|\le\beta |z|.                          \tag{4}
$$
Fix a curvature gap $d>0$ quite small compared with the slack. By shrinking the chart, $Z$ has absolute normal-chord quotients $\le 1/R-5d$ for all pairs there, by Taylor's integral formula.

Here and below a signed quotient at $p$ based on a second point $q$ is
$$
 L_X(p,q)=2N_X(p)\cdot J_X/|\Delta X|^2,\qquad
 J_X=\Delta X-dX_p(q-p),\quad \Delta X=X(q)-X(p).
$$
If $\ell=|q-p|\ge |p|/4$ for a pair in the chart, (4) gives
$|J_X-J_Z|\le C\beta\ell^2$ and $|\Delta X-\Delta Z|\le C\beta r_0\ell$. Hence on these pairs $|L_X|\le1/R-4d$ for small enough $\beta$. Also by the absence of any distinct contact at zero, all pairs touching a sufficiently small closed ball about zero and having the other endpoint outside $|z|<2r_0$ have a fixed strict gap, by compactness and possibly shrinking that ball. Take $r_1<r_0/8$ with this property on $|z|\le 4r_1$. All these choices are made disjointly on the reflected chart copies.

## A tapered correction with negligible first-order tube cost

Let $h>0$ be small, ultimately $1/k_j$. Consider a smooth material velocity $A_h$, supported in $|z|\le C_0h$ and its reflected copies, with
$$
              |A_h|\le h^2,\qquad |d A_h|\le C_1 h,\qquad
                                |D^2 A_h|\le C_1.                 \tag{5}
$$
The constants for the test below can be fixed before making $\beta,r_0,r_1$ small. In the chart use a smooth cutoff $0\le\zeta\le1$, equal to one up to radius $r_1$ and zero from $2r_1$ on. For an even power $m=8$ set
$$
          \chi_h(z)=\zeta(z)(1+|z|^2/h^2)^{-m/2},\qquad
          P_Y=\chi_h(Z-Y),\qquad V_Y=A_h+C_2 P_Y .                \tag{6}
$$
Use reflected copies and extend by zero. Here $Y$ is $X$ or a nearby smooth input. Work at fixed $h$ and require the neighborhood sufficiently small that for $r=|z|$
$$
     |Y-Z|\le 2\beta(h+r)^2,\qquad |dY-dZ|\le 2\beta(h+r).         \tag{7}
$$
In particular on the support, $|D^b\chi_h|\le C(h+r)^{-b}(1+r^2/h^2)^{-m/2}$ for $0\le b\le2$, using a rescaled cutoff. Thus
$$
     \int |P_Y|\le C\beta h^4,\qquad \int |dP_Y|\le C\beta h^3 ,
                  \qquad \|P_Y\|_{C^2}\le C                      \tag{8}
$$
on smooth inputs, with the last bound understood weakly at $X$.

We claim that on all sufficiently near-active ordered pairs of $Y$ the derivative of the absolute quotient along $V_Y$ is at most $C(r_1) h^8$. The required gap defining near activity may depend on $h$. Pairs touching the support with the other endpoint outside the larger chart have strict slack by the preceding choice and uniform convergence. For pairs within the chart with $\ell\ge(h+|p|)/4$, the strict gap for $X$ passes to $Y$ at **fixed** $h$ by uniform $C^1$ closeness. Hence consider $\ell<(h+|p|)/4$. Along such a segment $h+r$ is comparable to $h+|p|$. If $|p|<r_1/2$, it stays inside the region $\zeta=1$ for small $h$. The cutoff derivatives and (7) give
$$
        J_{P_Y}=\chi_h(p)(J_Z-J_Y)+O(\beta\chi_h(p)\ell^2),
 \qquad |dP_Y(p)|+|\Delta P_Y|/\ell\le C\beta\chi_h(p)(h+|p|).
$$
Indeed the product remainder consists of the cutoff's second remainder times $Z-Y$ at the base and its first difference times the first difference of $Z-Y$. In the signed derivative formula (3) of the [actual-limit proof](./R940-recovering-a-free-region-of-the-actual-limit-despite-curvature-peaks-in-the-approximants.md), the derivative of the normal and of the denominator then costs $O(\beta\chi_h(p))$. Replacing the normal and the scaled squared denominator of the $Z$ quotient by those of $Y$ costs $O(\beta)$ before multiplying by $\chi_h(p)$. For $|L_Y|>1/R-d$ this yields
$$
            \frac{d}{ds}|L_{Y+sP_Y}|\bigg|_{s=0}
                                  \le -2d\chi_h(p)               \tag{9}
$$
for sufficiently small $\beta$. The derivative cost of $A_h$ is uniformly bounded by (5), and zero unless one endpoint is within $C_0 h$ of zero. In that case $|p|\le C_3 h$ by the short-segment condition, so $\chi_h(p)$ has a fixed positive lower bound. Choose $C_2$ in (6) large enough to absorb the cost by (9), independently of $h,\beta$.

Finally if $|p|\ge r_1/2$ the short-segment condition keeps the whole segment at a fixed positive distance from zero. The cutoff and its first two derivatives are $O_{r_1}(h^8)$ there. The same estimate on the quotient derivative follows, since $A_h$ vanishes there. This proves the claim. In particular the rapid taper avoids assuming a power rate in the Taylor approximation (4). Taking a fixed bump cutoff at radius $h$ directly would instead cost $O(\beta)$ at its moving edge.

## Gain from one frequency

Choose an index $i$ with $|N_i(0)|\le1/\sqrt3$. Thus the local coordinate function $X_i$ has nonzero derivative at zero. Along the subsequence $i_j=i$, put $h=1/k_j$. There is a point $p_h$ within $C h$ of zero with $k_j X_i(p_h)$ an integer multiple of $2\pi$: follow a fixed coordinate direction with derivative bounded away from zero across an interval of sufficiently large fixed multiple of $h$. On a ball of sufficiently small fixed multiple of $h$ about $p_h$ the cosine exceeds $1/2$ and $|N_i|<.7$. Choose $A_h$ there equal to a fixed nonnegative smooth bump rescaled by $h$ in space and $h^2$ in amplitude, times $N_X(0)$. Include disjoint equivariant copies. Choose the unscaled bump nonzero and bounded by one. This gives (5).

At $X$ the variation of $B_j$ on this support is the variation of the flux of $\sin(k_j X_i)e_i$ because $f(N_i)=N_i$ there. The divergence theorem, or integration by parts in the local parametrization, gives
$$
              D B_j[A_h]=k_j\int\cos(k_j X_i)\,
                                (N\cdot A_h)\,dA_X\ge c h^3.
$$
The oriented identity holds for $C^{1,1}$ by smooth approximation, and the reflected terms add. The constant $c>0$ is independent of $h$. By (3) and (8), $|C_2 D B_j[P_X]|\le C C_2\beta h^3$. Take $\beta$ small enough also for this to cost at most half the gain. Constants used here depend only on local bounds, the gap at the point and the fixed bump, independently of the final small choice of chart radii. Terms with smaller index have total absolute variation at most
$$
                 C h^4\sum_{\nu<j}a_\nu(1+k_\nu)=o(a_j h^3);
$$
larger indices cost at most $C h^3\sum_{\nu>j}a_\nu=o(a_j h^3)$. These follow from the two different estimates in (3) and $k_{j+1}/k_j=2^{2j+1}$. Consequently
$$
                         D S_X[V_X]\ge c' h^{7/2}.                \tag{10}
$$

At the finite net orbits the original log derivatives are only $O(h^4)$. To see the extra power compared with absolute first derivative estimates, apply the Cauchy-transform formula (3) of the [pole calculation](./R940-a-failure-of-finite-conformal-control-forces-a-planar-disk-which-supplies-the-missing-second-variations.md) separately to each orbit. Each velocity vanishes near all these labels. On the remaining support the integral is linear in $dV$ with Lipschitz coefficients, uniformly bounded with their first weak derivatives since $dX$ is Lipschitz and the rational kernels have no poles nearby. Integrate by parts and use (5), (8). This also justifies using the same expression at a $C^{1,1}$ limit. Thus at every active label the derivative of the new weighted cost is bounded above by $-c''h^{7/2}$ for sufficiently small $h$, by (10), positive limiting cost and the quotient rule.

## The contradiction at a finite-slope tube threshold

Suppose $E(R)>0$ and every maximizing limit in the compact tail of a minimizing sequence has a positive-measure complement to (1). Fix $\varepsilon>0$. At each such limit choose the patch and then $h$ small as above. Multiply $V_Y$ by $4/(c''h^{7/2})$. On a neighborhood all the signed active derivatives are below $-3$ by continuity at this **fixed** scale. By the taper estimate the upper near-contact derivative is at most $C(r_1) h^{8-7/2}$ after scaling, so can be made less than $\varepsilon$ before choosing the neighborhood. At submaximal limits take zero. The constants for the scaled velocities may be large but a finite subcover fixes all of them. These material changes preserve the axes, and their smooth time-dependent combinations are continuous in the smooth spatial topology for each actual motion.

Use the same time partition, uniform first-order estimates and near-contact tests as in the actual-limit proof. Conditions defining the active net, the bounded window, fixed initial time and strict inactive gaps are exactly the same because $0\le S\le1$ is independent of the label. The variation of $S$ is linear and has uniform expansion by (3). Hence $E(R-3R^2\varepsilon s)\le E(R)-s$ for all sufficiently small $s>0$. Choosing $\varepsilon$ before the cover contradicts the finite upper left slope. This proves (1).

This argument uses first-order deformation of normalized positions, with a fixed bounded change to the error functional. No spatial oscillation is added to the target metric or to the data of the original problem. It remains to decide whether such almost-everywhere saturation is possible along a sequence that prevents exact motion at the required ratios.
