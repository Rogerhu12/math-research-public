# Lifted hard-rim distances and a single winding integer for a registered annulus

**Proved.** Fix a labelled material annulus with radial coordinate $a\le t\le b$ and angle $\theta$ in radians. Its prescribed metric has the form
$$
g=m(t)^2dt^2+D(t)^2(d\theta+c(t)dt)^2
$$
with continuous $m,D>0$ and $c$. Consider an annular region on an embedded candidate shell whose two whole rim registrations are prescribed, with angular degree $+1$. The following gives the exact material distance in every lifted endpoint class. It also gives an obstruction to a uniform relative Gram tolerance for a specified physical candidate, allowing *all* two-dimensional registrations of its interior with these two rim maps. Here distances are taken inside the marked annulus. A shorter route through a cap does not enter the argument.

## 1. Exact distances on the material cover

Write $D_* = \min_{[a,b]} D$, $C=\int_a^b c(t)dt$ and let $T$ be the **lifted** angular increment in radians between the endpoints, including the winding of the path. The infimum of lengths in that class is
$$
 d_g(T)=\max_{|p|\le D_*}\left\{\int_a^b m\sqrt{1-p^2/D^2}\,dt + p(T+C)\right\}.
 \tag{1}
$$
For continuous coefficients this is an identity of intrinsic length metrics. The maximum on the compact interval is attained.

Indeed the closed one-form
$$
 \omega_p=m\sqrt{1-p^2/D^2}\,dt+p(d\theta+c\,dt)
$$
has dual norm one. Its integral on every piecewise $C^1$ path with the stated lift is the expression in braces, regardless of radial backtracking. Both signs of the integral are bounded by the length. This proves one inequality. For $|p|<D_*$ take the monotone radial path with
$$
 \theta'(t)=-c(t)+\frac{p m(t)}{D(t)^2\sqrt{1-p^2/D(t)^2}} .
$$
Its tangent is a positive multiple of $\omega_p^\sharp$ everywhere. Its untwisted increment is $J(p)=\int pm/(D^2\sqrt{1-p^2/D^2})dt$. The function $J$ is continuous, strictly increasing and odd in this open interval. If $T+C$ belongs to its image, the calibrated path gives equality in (1). If it equals or exceeds the positive limit $J_*$ at $D_*$, that limit is finite. Choose $p\uparrow D_*$ and insert a positively oriented circular arc at a minimizer of $D$, with angular increment $T+C-J(p)$. Translation of all subsequent angular coordinates leaves their velocities and lengths unchanged. The added length is $D_*[T+C-J(p)]$. The difference between the full length and the right-hand expression in (1) evaluated at this $p$ is $(D_*-p)[T+C-J(p)]$, which tends to zero. Negative increments follow by reversing the sign of the angular coordinate after untwisting. This argument also applies to a minimizing circle at either rim. If curves must lie in the open annulus except at their endpoints, the circular portion can be moved inside by an arbitrarily small amount. The expression for the integral is continuous up to $|p|=D_*$ by dominated convergence.

## 2. Using the same integer for every physical path

Give the physical raw annulus a periodic coordinate with the actual angular labels on the two rims. For a piecewise smooth physical path $P$ directed from the first rim to the second, let $d_P$ be its actual *unwrapped* angular increment in **turns**. If the raw angle is not already the prescribed angle on a rim, use the corresponding fixed lift of its rim registration when forming $d_P$. Lift a candidate registration from the physical annulus to the material annulus by fixing the lift on the first boundary. Its lift on the other boundary differs from the prescribed second lift by a single integer $k$, independent of the endpoint. This follows from continuity of the difference of two lifts of the same circle map. Equivariance adds the raw path's own winding to both sides. In particular $k$ is common to every tested path. Reversing a path exchanges the endpoints and negates the total lifted increment.

Suppose the embedding of this material satisfies $F^*h\succeq(1-\eta)g$, $0\le\eta<1$, on the annulus. For a certified upper bound $U_P$ on the length of this *physical* path in the candidate, (1) gives
$$
 d_g(2\pi[d_P+k])\le U_P/\sqrt{1-\eta}.
 \tag{2}
$$
One can reuse the original fixed-material Clairaut records without repeated integration. Let $L_p$ and $d_p$ denote the length and lifted endpoint increment in turns of the positively radially directed calibrated path for the **signed** momentum $p$. Section 1 gives, for each path and each such signed record,
$$
 \big|L_p+2\pi p(d_P+k-d_p)\big|\le U_P/\sqrt{1-\eta}.
 \tag{3}
$$
The absolute value comes from the unit dual norm of both $\omega_p$ and $-\omega_p$. For $p=0$ this recovers the meridian test. For nonzero $p$, (3) is a closed interval in $k$ obtained by solving the two linear inequalities and reversing order for negative $p$. Intersect the intervals of all physical paths and both momentum signs **before** looking for an integer. Empty integer intersection rules out the stated tolerance on this actual shape for every such registration. A surviving integer meets only these necessary tests. For outward-rounded data it is enough to retain a superset of each interval. A single violation at a guessed winding is insufficient to exclude the other windings.

## 3. Shape variations and verified paths

The physical side can be generated by minimizing $\ell(P)-2\pi p d_P$ on a directed radial graph or by deforming its angular vertices on the actual surface. A graph cost or sampled quadrature alone is not an upper bound on a surface path. A test may instead specify exact piecewise linear curves **in material parameters**, split at every angular seam and radial formula boundary, and sum directed upper bounds on $|X_t t'+ X_\phi\phi'|$. No surface geodesic search or lower bound on physical distance is required for (3).

For a fixed regular path the variation of its measured length under a spatial change $Z$ is exactly $\int\langle T,Z_t t'+Z_\phi\phi'\rangle$, where $T$ is its unit physical tangent. When optimizing the two free angular endpoints, the subtraction of $2\pi p d_P$ adds $+2\pi p$ to the initial turn derivative and $-2\pi p$ to the final one. These formulas identify concrete directions to lengthen a certified offending path under spatial correction. The fixed target and every other material and geometry condition are still required. A certificate for one shape makes no assertion about later spatial increments.
