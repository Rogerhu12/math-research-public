# A positive error plateau requires concentration or unbounded metric gradients with no time compactness assumption

**Proved.** Use the fixed metric and protected open regions of the [two remaining annuli](./R940-finite-direction-descent-on-both-remaining-annuli-of-one-thick-motion-with-exact-collars.md). There is a descent search on actual positions, using a finite list of spatial directions at each iteration and continuous time weights, with the following property. Suppose its errors decrease to $E_*>0$, and the strict geometric margins are uniformly positive. Then at least one of the following must occur.

* The first spatial derivatives of the **induced first forms** are unbounded in the fixed material charts.
* There is a sequence of individual poses at which a positive amount of material area survives arbitrarily close to the global spectral peaks. More precisely, for some $\eta>0$, iterations $k_j\to\infty$, times $t_j$ and $h_j\downarrow0$,
$$
  \operatorname{area}_g\{x:\ \|G_{k_j,t_j}-g\|_{g,\rm op}
                                  \ge E_{k_j}-h_j\}\ \ge\eta .
$$
If the first alternative fails, the latter conclusion gives a $C^{1,1}$ limit pose, with convergence in $C^1$, attaining $E_*$ on a set of area at least $\eta$.

No uniform time modulus or uniform continuity of the spatial second derivatives is required for this positive-error alternative. The directions leave the full exact collar data unchanged. There is still a need to control gradients, concentration and margins in the actual iteration. Even error convergence alone would not imply a spatial $C^2$ limit.

## Zero-area descent for a limit pose

First extend the [zero-area peak argument](./R940-thin-active-sets-cannot-arrest-the-entire-closed-motion-at-a-fixed-metric.md) to a $C^{1,1}$ immersion with the given $C^1$ comparison metric. The separation, signs, vector measures and the definition of $J=J_+-J_-$ are unchanged. We supply details of the two regularity issues at a double support point.

The two ambient line fields and the projection $P$ onto the positive one are now locally Lipschitz because the generalized eigenvalues are separated. Approximate $P$ uniformly by smooth convolutions with locally uniformly bounded first derivatives. The divergences of the products with $J$ are bounded as measures by $C|J|$ since $\operatorname{div}J=0$. Passing to the distributional limit gives
$$
                 T=\operatorname{div}J_+=\operatorname{div}J_-,
                   \qquad |T|\le C(|J_+|+|J_-|) .
$$
No derivative of a Lipschitz function on a singular measure is assumed.

Locally choose initial linear coordinates $(u,v)$ so the positive and negative material directions are $(1,p)$ and $(q,1)$, respectively, with $p,q$ Lipschitz and $|p|,|q|<1/10$. Define $y$ to be the starting height at $u=0$ on the first flow and $x$ the starting abscissa at $v=0$ on the second, on a sufficiently small rectangle around the origin. These are Lipschitz first integrals. Indeed the distances in the transverse variable between two solutions lie between the initial distances times $\exp(\pm L |u|)$ or $\exp(\pm L|v|)$ by the scalar flow and inverse flow estimates with Lipschitz constant $L$. Hence almost everywhere $y_v,x_u$ are positive and uniformly close to one after shrinking, and $y_u=-p y_v$, $x_v=-q x_u$. The latter identities follow by differentiability along the flow at every differentiability point. Thus the map $\Phi=(x,y)$ is a local bi-Lipschitz change: the Lipschitz constant of its difference from the identity on a smaller convex rectangle is strictly less than one by the derivative bounds and smoothing.

To transport the two divergence equations, compose compactly supported smooth tests in the image with smooth mollifications $\Phi_\delta$ and let $\delta\downarrow0$. For the first current the coefficient $y_{\delta,u}+p y_{\delta,v}$ tends uniformly to zero by the first-integral identity and the Lipschitz bound for $p$. The coefficient $x_{\delta,u}+p x_{\delta,v}$ is bounded above and strictly below away from zero. The corresponding statements, with the roles exchanged, hold for the other current. Pass along a subsequence to weak star limits of these bounded scalar coefficients relative to the total variations of the respective vector measures. Thus in the new rectangle the two currents have just the components $(A,0),(0,B)$, with total variations locally comparable to the pushforwards of the original total variations. This last statement uses that the surviving coefficients are strictly positive, each current has only one material direction and $\Phi$ is injective. In particular
$$
           \Phi_* T=\partial_x A=\partial_y B,\qquad
                   |\Phi_* T|\le C'(|A|+|B|).
$$
Both measures are still supported on area-null sets since $\Phi$ is Lipschitz. Horizontal and vertical disintegration exactly as in the zero-area proof gives $\Phi_*T=0$. The separate equilibria again contradict their positive total trace. This proves strict descent at such a limit pose.

## Compactness of individual poses and uniform geometric stability

Suppose the metric gradients are bounded. The error bound $E\le E_0<1$ gives common positive lower and upper metric bounds. In fixed compact material charts the tangential coefficients of $\partial_{ij} F$ are the Christoffel symbols of $G$ and hence uniformly bounded. The normal components are bounded by the tube inequality and the upper metric bound. Thus the maps are uniformly $C^{1,1}$. Positions are bounded because the protected data come from a compact motion and the material diameter is bounded in the comparison metric. Arzelà–Ascoli gives precompactness of **all individual positions** in $C^1$. Every limit is a $C^{1,1}$ immersion; the protected data pass to a subsequential limiting time.

Here uniform geometric margins mean fixed slack in the diameter and the two displacement tests at a chosen time and a common tube radius $R_0$ strictly larger than the radius to be retained. These conditions persist under uniformly small spatial $C^2$ perturbations, with a common allowable size under the above bounds. To verify the tube claim directly, let $d$ denote a fixed smooth material distance. There is a common lower bound on $|F(x)-F(y)|/d(x,y)$. For close material labels this follows from the metric and second derivative bounds. For separated labels use the following estimate. If two image points are at distance $l<R_0$, projection of their straight segment to the surface gives a path of length at most $2l$. Indeed the segment lies at distance at most $l/2$ and projection there has Lipschitz constant at most $1/(1-l/(2R_0))$. This follows by applying the two-point normal inequality at the two projected points to their displacements from the segment and taking a scalar product with the chord of the projections. The lower metric bound proves the claim also in this case. For $l\ge R_0$ use compact material diameter.

For a small perturbation of $C^2$ norm $\delta$, the change in the squared chord is $O(\delta)d(x,y)^2$. The change in the scalar product of the chord with the normal at its first label has the same bound: subtract the linear Taylor term separately, which annihilates the respective normal, and use the common second derivative bound. For distant material labels the estimates follow just by increasing the constant. The perturbed squared chord thus stays positive off the diagonal and the uniform two-point normal inequalities persist for the smaller radius. The other margins follow by the triangle inequality. None of these estimates requires a common modulus of continuity of $\partial^2 F$.

## A finite search using weights chosen from the actual motion

Fix a countable dense list $V_i$ of the spatial directions used in the annulus proof, including zero, with rational coefficients before averaging. These fields vanish through second order at the protected cuts. At step $n$ use the first $n$ directions and the finitely many pairs
$$
                  s=1/a,\quad b=1/c,\qquad 1\le a,c\le n .
$$
For the **current** global error $E$ and the single-time spectral cost $e$ define
$$
         w_i(t)=\big[E-b-e(F_t+sV_i)\big]_+ .
$$
When their sum is positive at every time, try the actual perturbation $s\sum_i w_i(t)V_i/\sum_i w_i(t)$. Also try the same rule on each initial segment of the first $n$ directions. If desired average the perturbation over the given finite material, ambient and time symmetries. Keep the admissible candidate with greatest actual decrease, allowing the zero update. These are finite alternatives at each iteration, with continuous time coefficients because the cost is continuous. The rule uses exact suprema and admissibility tests, and no numerical complexity guarantee for their evaluation is made.

Assume both listed alternatives fail and $E_k\downarrow E_*>0$. In the compact space of individual $C^1$ snapshots take the intersection of closures of the tails of the sequence of snapshot sets. Every point of that intersection has spectral cost at most $E_*$. At a point with cost equal to $E_*$ the active set has area zero; otherwise uniform $C^1$ convergence along the defining sequence gives the second alternative. By the limit-pose result and cutoff away from the two protected neighborhoods, there is a spatial list direction strictly decreasing all active signed evaluations there. At a point with smaller cost one can use zero.

For each such limit there is consequently a $C^1$ neighborhood, constants $c_0,s_0>0$ and one list direction such that for all actual nearby snapshots $F_t$ of sufficiently late iterations
$$
                        e(F_t+sV_i)\le E_k-c_0 s,\quad 0<s<s_0 .
$$
Indeed at a maximizing limit, on an open neighborhood of its active signed directions the linear term is uniformly negative and stays so for nearby maps. Off this neighborhood there is a fixed gap below $E_*$ and the quadratic expansion is uniform. The same gap argument applies to a strictly submaximal limit. A finite subcover and the definition of the tail intersection give one finite prefix and common positive constants for all sufficiently late snapshots, with no condition on how fast they move in time.

Choose $s=1/a$ sufficiently small and $b=1/c$ with $c_0s/3<b<2c_0s/3$. Such reciprocal integers exist for small $s$. The fixed prefix now gives a positive weight sum at every time. The signed squared length at a convex combination of these trial positions differs from its convex average by at most $C s^2$, the variance bound with the fixed finite velocity list. The same bound holds after symmetry averaging, since the original family is equivariant and the transformed trial costs at the corresponding times satisfy the same estimate. Thus the maximum of the actual weighted update is at most $E_k-b+Cs^2\le E_k-b/2$. All trial combinations are geometrically admissible for sufficiently small $s$ by the uniform stability just proved. The finite search includes that prefix and pair at every sufficiently late step. A decrease bounded below by $b/2$ contradicts convergence of the errors to a positive number.

The argument applies with radial polynomial fields and a single radial polynomial metric on the annuli, so the entire finite search preserves the class and the exact protected regions. The positive-error conclusion is a necessary alternative. It does not establish a uniform gradient bound or prevent area concentration in the limit.