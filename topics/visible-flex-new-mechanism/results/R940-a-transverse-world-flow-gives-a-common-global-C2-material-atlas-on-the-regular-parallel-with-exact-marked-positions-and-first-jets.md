# A transverse world flow gives a global $C^2$ material atlas on the signed parallel

The rational $96\times32$ source glues its biquintic patches through order two. Its raw unit normal is globally $C^1$. The material formula $X+dN$ therefore establishes a globally $C^1$ regular map, with higher spatial derivatives inside its patches. A raw third-derivative calculation on the interiors alone does not establish second-derivative agreement for the material offset on a knot seam. The signed parallel as a geometric image is $C^2$ throughout its regular normal collar. Here is a fixed global material map onto that same image, continuous in the spatial $C^2$ topology. It preserves any prescribed finite set of material positions and their first derivatives throughout the movie.

## A specified globally transverse field

Write $u_t$ for signed distance, positive outside the raw surface, and $n_t=\nabla u_t$. The raw reach exceeds $.08537845$ at all times; use the smaller lower bound $.08$. In the collar $|u_t|<.04$, $u_t$ is $C^2$, and $\|D n_t\|\le1/(.08-.04)=25$. Indeed the normal collar $(p,s)\mapsto X_t(p)+sN_t(p)$ is a $C^1$ diffeomorphism onto this region, and its projection gives $D n_t=-S_t(I-sS_t)^{-1}$ on the tangent plane, zero in the normal direction. These fields depend continuously on $t$ in the local $C^2$ topology for $u_t$. The formulas and compactness give uniform continuity on each smaller closed collar.

Fix the world-grid spacing $h=1/4096$. At grid points with $|u_t|<.065$ use the coefficient $\chi(u_t)n_t$, where a fixed smooth scalar cut-off is one for $|u_t|\le.05$ and zero for $|u_t|\ge.06$. Assign zero at the remaining grid points. Interpolate these coefficients by the nonnegative centered cardinal quintic in all three world coordinates to obtain $V_t$. The basis has support $[-3h,3h]$ in each coordinate, unit sum and four continuous derivatives. When $0\le u_t\le d=17/625$, every contributing coefficient is within $3\sqrt3 h$. Its joining segment stays inside $|u_t|<.04$. Consequently $|V_t-n_t|\le75\sqrt3 h<.032$. The coefficients are continuous in time, including across the edge of the cut-off.

Choose any specified finite collection of distinct harmonic-material labels $z_i$. The globally positive periodic spline charts of the [actual measured movie](R940-harmonic_curvature_moments_and_one_weak_periodic_flattening_equation_recover_the_complete_material_density_of_a_closed_torus.md) give distinct continuous original labels $p_i(t)=U_t^{-1}(z_i+\beta_t)$. Write $P_i=X_t(p_i)$, $n_i=N_t(p_i)$, and let $S_i$ be the world shape operator extended by zero on $n_i$. The segments $[P_i,P_i+dn_i]$ are disjoint by raw collar injectivity. Let $\eta_t$ be the smaller of $.0005$ and one twelfth of the minimum distance between distinct such segments. For one label take $.0005$. This is positive and continuous throughout the compact time interval.

Write $x=P_i+s n_i+a$, $a\perp n_i$. Install, near this segment, the world field
$$
W_{i,t}(x)=n_i-S_i(I-sS_i)^{-1}a.
$$
Use a smooth cut-off equal to one for $|a|\le\eta_t/3$, $-\eta_t/3\le s\le d+\eta_t/3$, and zero for $|a|\ge\eta_t$ or $s\notin(-\eta_t,d+\eta_t)$. One may use the standard transition $\vartheta(q)=e^{-1/q}/(e^{-1/q}+e^{-1/(1-q)})$ on $0<q<1$, extended by zero and one. The product of the inner radial cut-off in $|a|^2$ and the two axial cut-offs gives the required function. Replace $V_t$ by its convex interpolation with $W_{i,t}$ there. These supports are disjoint. The inverse in $W_{i,t}$ is used only on that support. There $|W_{i,t}-n_i|<25\eta_t$ and $|n_t(x)-n_i|\le25\eta_t$ wherever needed. The latter follows by comparison with $P_i+sn_i$. Thus the combined field $\widetilde V_t$ satisfies $\widetilde V_t\cdot n_t>.96$ on the traversed collar. It is $C^4$ in world space, continuously in $t$.

## The fixed material map

Use the autonomous flow $\Phi_{t,l}$ of $\widetilde V_t$ for each fixed movie time $t$. For every material point take the unique first hit
$$
 u_t\bigl(\Phi_{t,\ell_t(p)}(X_t(p))\bigr)=d.
$$
The hit time is at most $d/.96$. It is $C^2$ in $p$, by the implicit function theorem, continuously in $t$ in that topology. Backward integration from level $d$ reaches level zero and gives the inverse. This defines the entire geometric parallel with no seams or overlapping chart choices. Compose with the prescribed harmonic registration and multiply by the genuine spatially constant equal-area scale. The new $C^2$ movie has exactly the previously certified images, areas, diameters and reaches.

Along a marked line one has $ds/dl=1$, $da/ds=-S_i(I-sS_i)^{-1}a$. Its transverse flow from height $s_0$ to $s$ is exactly $(I-sS_i)(I-s_0S_i)^{-1}a_0$. Differentiation at the marked point gives
$$
 Y_i=T_i-dS T_i,\qquad
 Y_{ij}=(I-dS)\bigl(X_{ij}-B_{ij}n\bigr)
             +\bigl(B_{ij}-d(BG^{-1}B)_{ij}\bigr)n .
$$
Here $i,j$ index the two raw material derivatives in this formula, $T_i=X_i$, $G_{ij}=T_i\cdot T_j$ and $B_{ij}=X_{ij}\cdot n$. At the mark $Y=X+dn$. The first jets agree with the original signed-normal map. The displayed second jets use only the true matched two jets of the raw source and therefore agree from both sides of its knot seams. Composition by the actual material chart and by any later smooth ambient displacement uses the ordinary chain rule. In particular the rigorous material and image lower bounds $2.9604361651$ and $1.259919872594$ remain at the same terminal time. All tensor samples at a specified finite union of fixed material labels can likewise be kept by installing that finite set. Images alone do not prescribe the tensor at unpinned labels.

The construction can approximate the raw registration in $C^1$. For a sequence take $h\downarrow0$ and restrict the cut-off radii also by $\eta_t\le\sqrt h$. The centered cardinal approximants to a $C^1$ vector field converge in $C^1$ on the smaller collar, as follows from the cardinal derivative identity and first differences of its grid samples. Their value error is $O(h)$ uniformly. To control the cut-off derivative when the marked support radii shrink, use the actual choice $\eta_t=\min(.0005,\sqrt h,\operatorname{dist}/12)$ so that eventually $\eta_t=\sqrt h$ uniformly for the fixed finite mark family. On each marked line $W_{i,t}$ agrees with $n_t$ in value and first derivative. Uniform continuity of $Dn_t$ gives $|W_{i,t}-n_t|=o(\eta_t)$ on the thin support and $|DW_{i,t}-Dn_t|=o(1)$. The derivative of its cut-off costs $O(1/\eta_t)$, so the combined fields converge to $n_t$ in $C^1$. ODE dependence and the uniformly transverse hit give $C^1$ convergence of the material maps. A chosen fixed spacing and installed marks give one definite $C^2$ material movie. Convergence of the chart replacement alone does not imply that a single fixed metric is attained by the entire moving surface.

## Three measured two-sided knot limits

For each of the three phases, keep the original two macroscopic labels and install one additional label. At a true knot of the original $96\times32$ rational world surface, solve the three spatial equations for the terminal foot and time on its installed core. The two-sided actual second-jet distances at raw coordinate displacements $2^{-20}$ and $2^{-29}$ are

| Phase | Raw, at $2^{-20}$ | Raw, at $2^{-29}$ | Stopped flow, at $2^{-20}$ | Stopped flow, at $2^{-29}$ |
| --- | ---: | ---: | ---: | ---: |
| $0$ | 1.52620 | 1.40128 | .149826 | .000292649 |
| $7/8$ | .836668 | .892581 | .0783567 | .000153046 |
| $1$ | 4.69840 | 4.73329 | .0595685 | .000116333 |

The intermediate displacements $2^{-23}$ and $2^{-26}$ are saved as well. The foot residual was below $4.67\,10^{-15}$. At the knot the complete six-jet differed from the independent two-jet formula above by at most $2.28\,10^{-13}$. The tests used three separately specified additional labels. Two-sided smoothness for the entire two-label atlas follows from the preceding flow proof. Numerical comparisons here refer to the actual installed cores.

The source is [the stopped-flow knot evaluator](../scripts/r940_evaluate_the_true_C2_transverse_material_flow_on_both_sides_of_an_actual_rational_torus_knot.py), blob `6b4d651f49056c68a3473124ff8aa8d234be217b`. Run `48142776562`, job `147748645460`, measured 48.05 seconds. Artifact `16208001096` contains all comparison stations and all six jets, 9,026 bytes, SHA256 `73df7f7c09ae8fe53e2f10c810946d654b76484fa992e35e69b5856cc94e4294`.

## An all-time thick movie with exactly the same end surfaces

The [two one-sided endpoint certificates](R940-the-two-one-sided-rolling-radii-balance-an-actual-repaired-equal-area-torus-by-a-signed-normal-offset.md) give $D_0\le9.5379$, initial reach at least $.9539$, and terminal reach greater than $.95379$. At all intermediate times the compact $C^2$ movie constructed above has positive reach. Apply the [continuous similarity construction](R940-a-complete-repaired-initial-torus-has-a-strict-rolling-tube-and-its-least-continuous-time-similarity-preserves-both-terminal-displacements.md) with $s(t)=\max(1,.95379/\operatorname{reach}(Y_t))$. Both endpoints have scale exactly one. The resulting complete movie has reach at least $.95379\ge D_0/10$ at every time and the same simultaneous terminal material and image bounds proved above. Its area at time $t$ equals $s(t)^2 A_0$. For the original constant-area movie the two endpoints have the required reach while the interior sharp bound is still open. A single common metric and fixed-input refinement remain open for both movies.

## The same two-label atlas at unpinned material points

Fix the original two macroscopic labels and $h=1/4096$. Integrate the value and both material variations of the cardinal world field at four registered labels, including the two unpinned labels $(.41927,.71431)$ and $(.19673,.50813)$. Solve the true nearest-point equations at every required world node and differentiate the terminal level equation using the Hessian of the original signed distance. The unscaled parallel jets in the positive registered coordinates were computed at times $0,7/8,1$ using 2, 4 and 8 RK4 steps with the identical world grid and identical two marks. The 4-to-8 differences in unpinned position, first derivative and second derivative were at most $4.45\,10^{-16}$, $3.45\,10^{-13}$ and $4.30\,10^{-8}$, respectively. The second-derivative estimates show a numerical floor at this precision. The maximum terminal foot residual was $5.35\,10^{-15}$ and the superposed raw source matched its independent native six jets at the sampled stations. At the free test points the first derivatives differ from the original raw parallel tangents by up to $7.63\,10^{-9}$. These values apply to the four specified labels. Multiplication by the genuine spatially constant area scale multiplies every one of the six jets by that same scale.

The [full field and variation kernel](../scripts/r940_integrate_the_fixed_two_mark_transverse_world_flow_and_its_full_second_variation_at_arbitrary_material_labels.py) was submitted in `6153a98efa5642a3a09e545fd28de6b211eff483`. The native run `48144398264`, job `147754327534`, took 57.22 seconds. Artifact `16207971912`, 7,125 bytes, SHA256 `9153bf2c6a87ef081ac6076b7cb0b9a245a3cc210bdf918740f6ce94f06f817b`, stores all four genuine registered six-jets at the three levels for each phase.
