# Registered chord work bounds the spatial second derivative of an isometric velocity on a complete surface

**Proved.** Let $X:(M,g)\to\mathbb R^3$ be a compact connected embedded surface without boundary, with principal curvatures bounded in absolute value by $B$ and reach at least $r>0$. Suppose a $C^2$ vector field $V:M\to\mathbb R^3$ satisfies $\operatorname{sym}(dX^\top dV)=0$. Write $C=\sup_{|\xi|_g=1}|(\nabla^2_g V)(\xi,\xi)|$, using the ambient derivative on the target. A family differentiable in time with a spatially $C^2$ first velocity and one exact metric satisfies these hypotheses. A time-continuous family in the $C^2$ topology need not have such a velocity.

For two genuine material points define $d=X_i-X_j$ and $\Delta V=V_i-V_j$. If their intrinsic distance is $\ell$, then

$$
 |d\cdot\Delta V|\le BC\,\ell^4/12 .
$$

Choose a minimizing unit-speed intrinsic geodesic and write $T=(X\circ\gamma)'$, $U=(V\circ\gamma)'$. Pointwise $T\cdot U=0$, $|T'|\le B$ and $|U'|\le C$. Expanding the double integral gives

$$
 d\cdot\Delta V
 =-\frac12\int_0^\ell\int_0^\ell
      (T(s)-T(t))\cdot(U(s)-U(t))\,ds\,dt .
$$

The integral of $|s-t|^2$ is $\ell^4/6$. If $|d|<2r$, one valid upper bound on $\ell$ is $h=2r\arcsin(|d|/(2r))$. This applies to the shortest path on the complete initial surface. No assumption about its remaining within one cap is required. The reach comparison is Theorem 1 of Jean-Daniel Boissonnat, André Lieutier and Mathijs Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces* (2019). [Primary paper](https://doi.org/10.1007/s41468-019-00029-8)

## A work certificate with location and velocity uncertainties

Use a finite graph on true material points, a subset $H$ with prescribed first velocities, and arbitrary signed real edge weights $w_{ij}$. Suppose stored positions $x_i$ are within $\epsilon_i$ of the true positions. At each hard point the stored velocity $v_i$ has error at most $\eta_i$. Assume $|V_i|\le V_H$ and $\|dV_i\|_{\rm op}\le G_H$ on $H$. For each oriented edge $e=ij$ put $\delta_e=\epsilon_i+\epsilon_j$ and take a verified intrinsic upper price $h_e$. For example, substitute $|x_i-x_j|+\delta_e$ for the Euclidean chord in the reach comparison when that value is below $2r$. Let $D_i$ be the cost of any graph path from $i$ to a hard point using these prices, with $D_i=0$ on $H$.

Form the forces on the stored coordinates by $f_i=\sum_j w_{ij}(x_i-x_j)$, with the same weight for the two ends of an unoriented edge. Set $L=|\sum_{i\in H}f_i\cdot v_i|$. Then every admissible $V$ satisfies

$$
\begin{aligned}
L \le {}&
  \sum_{i\in H}|f_i|\eta_i
 +\sum_{i\notin H}|f_i|(V_H+G_H D_i)
 +G_H\sum_e |w_e|\delta_e h_e\\
&+ C\left\{
 \frac{B}{12}\sum_e |w_e|h_e^4+
 \frac12\sum_{i\notin H}|f_i|D_i^2+
 \sum_{e=ij}|w_e|\delta_e h_e
             [\min(D_i,D_j)+h_e/2]\right\}.
\end{aligned}
$$

In particular, the positive part of the measured work minus the three terms on the first line, divided by the coefficient of $C$, is a rigorous lower bound. It is legitimate to select the weights with an inexact linear solver. Discrete equilibrium at a free node is unnecessary because its entire force is paid explicitly.

Indeed $\sum_e w_e(x_i-x_j)\cdot(V_i-V_j)=\sum_i f_i\cdot V_i$. The geodesic Taylor estimate gives $|V_i|\le V_H+G_H D_i+CD_i^2/2$. The diagonal bound defining $C$ bounds the full bilinear operator norm of $\nabla^2V$. To see this, project onto each ambient unit vector and apply the real symmetric scalar spectral theorem. Transporting an intrinsic unit tangent along a minimizing geodesic thus gives $\|dV_i\|_{\rm op}\le G_H+CD_i$. Applying the same estimate along the edge gives $|\Delta V_e|\le h_e[G_H+C(\min(D_i,D_j)+h_e/2)]$. Replacing the stored chord by the true chord costs at most $\delta_e|\Delta V_e|$. Substitution proves the formula.

If only the hard velocities are prescribed, the independent bound $G_H\le C\,\operatorname{diam}_g(M)$ is available. For every scalar component $a\cdot V$ with $|a|=1$, the gradient vanishes at a maximum. Parallel transport to the point of interest gives the claimed inequality after taking the supremum over $a$. A bound that uses only the ambient diameter $D$ is $\operatorname{diam}_g(M)<\pi r(1+D/(2r))^3$. On a longest minimizing geodesic place points at spacing $\pi r$. All distinct marked pairs have ambient separation at least $2r$ by the reach comparison. Their disjoint open radius-$r$ balls have union of diameter at most $D+2r$. The Euclidean isodiametric inequality bounds their count by $(1+D/(2r))^3$.

## Scale of the prescribed Enneper motion

On the standard disk write $z=p e^{iu}$, $g=(1+p^2)^2|dz|^2$ and $F_\tau=R_z(-\tau)F(p,u+\tau)$. Direct differentiation gives $V=(4\,\operatorname{Im}z^3/3,4\,\operatorname{Re}z^3/3,-2\,\operatorname{Im}z^2)$. In the Euclidean parameter plane the directional second derivative has norm at most $\sqrt{16+64p^2}$ and the differential has operator norm at most $4p\sqrt{1+p^2}$. The geodesic connection term on a Euclidean unit direction has norm $2p/(1+p^2)$ since it is the reflection of the conformal logarithmic gradient. Therefore

$$
 |(V\circ\gamma)''|
 \le\frac{\sqrt{16+64p^2}+8p^2/\sqrt{1+p^2}}{(1+p^2)^2}
 \le\frac{4+16p^2}{(1+p^2)^2}\le\frac{16}{3}.
$$

The numerical comparison on the entire $q=1.075$ cap used **47773010246 / 146473612488**, 10,905 free vertices, 21,231 faces and 1,280 genuine analytic hard anchors. The 577 cut vertices remained free; their largest displacement from the analytic boundary is $.001839539$. The coarse 378-free-point minimax linear program attained $9.1402168$. For the 1,149- and 3,636-free-point graphs the stored-weight lower prices, conditional on the exact listed locations, were $30.5075$ and $98.5780$. The first uncertainty estimate, which paid location errors at each force instead of per edge, retained $29.3737$ and $80.0136$ at free-location tolerance $10^{-5}$ and returned zero at tolerance $.002$. The finest single-triangulation fit gave RMS normalized chord work $.0042472$ at the cost of free speeds up to $4985.76$. The original finite Wells body has yet to place the whole analytic hard disk on its physical zero set. These listed-point estimates consequently do not certify those positive numerical lower bounds on that original continuous body.

[Complete registered graph kernel](../scripts/r940_project_the_analytic_waist_velocity_on_two_entire_free_caps_and_measure_the_work_of_the_unbalanced_edge_stress.py) · [Enneper configuration](../computations/r940-full-real-smaller-enneper-cap-physical-first-velocity-20261207.json) · [Directed arithmetic for true registered feet and velocities](../scripts/r940_certify_chord_work_on_a_fixed_smooth_closed_cap_with_registered_position_and_hard_velocity_errors.py). The Enneper artifact is 16039945283, 1,503,670 bytes, SHA-256 **39d7ae34e9529d8746938fbd634c04b709a6a2e867c7dbbd85fdb9de59b48776**.
