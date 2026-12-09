# Optimizing the physical similarities together with the common metric scale

Let $X_t:M\to\mathbb R^3$ be a continuous family in $C^2$ of embeddings of a compact closed material surface, for $0\le t\le1$. Fix a continuous positive definite comparison tensor $h$ on $M$. Let $m_t,M_t$ be the minimum and maximum of the Rayleigh quotient of $G_t=X_t^*e$ relative to $h$ over all material points and nonzero tangent directions. Write $k_t=1/\operatorname{reach}(X_t(M))$. Fix the required physical radius $r>0$ and keep the initial world unchanged. If $rk_0>1$ no time-dependent similarity with $s_0=1$ can meet this chosen radius.

Suppose the terminal motion has been certified throughout a closed ray $s_1\ge b$. The certificate may come from separate Procrustes lower bounds in both orthogonal components and from a terminal chord strictly longer than the initial diameter. Write
$$
 B=\max\{M_0,\ \max_{0\le t\le1}M_t(rk_t)^2,\ M_1b^2\}.
$$
Among continuous choices $s(t)>0$, $s_0=1$, $s_1\ge b$ and common tensors of the form $\alpha h$, the smallest ordinary relative error subject to $\operatorname{reach}(s_t X_t(M))\ge r$ at every time is
$$
 \epsilon_*=\max\left\{\max_t\frac{M_t-m_t}{M_t+m_t},
                              \frac{B-m_0}{B+m_0}\right\}.
$$
This statement concerns the specified material registration, comparison shape and terminal ray. A motion witness valid on more than one interval of scales can give other admissible terminal choices.

Indeed $(1-\epsilon)\alpha h\le s_t^2G_t\le(1+\epsilon)\alpha h$ and the physical tube at time $t$ require exactly
$$
 L_t=\max\left\{rk_t,\sqrt{\alpha(1-\epsilon)/m_t}\right\}
 \ \le s_t \le\
 U_t=\sqrt{\alpha(1+\epsilon)/M_t}.
$$
The two spectral bounds form a nonempty interval precisely when $\epsilon\ge (M_t-m_t)/(M_t+m_t)$. Its intersection with the required reach ray is nonempty precisely when $\alpha\ge M_t(rk_t)^2/(1+\epsilon)$ as well. At the initial time one needs $rk_0\le1$ and $M_0/(1+\epsilon)\le\alpha\le m_0/(1-\epsilon)$. At the terminal time the additional bound is $\alpha\ge M_1b^2/(1+\epsilon)$. These statements give $B/(1+\epsilon)\le\alpha\le m_0/(1-\epsilon)$ and the formula. The choice $\alpha=(B+m_0)/2$ works even when the worst individual time determines a larger optimum. All quantities are finite, $m_t>0$, and $\epsilon_*<1$.

The bounds give one movie in the required topology. The unit tangent bundle is compact, so $m_t$ and $M_t$ are continuous. For $k_t$, use the two-point reach quotient
$$
 \frac{2\,\operatorname{dist}(X_t(q)-X_t(p),\,dX_t(T_pM))}
      {|X_t(q)-X_t(p)|^2}.
$$
Its supremum is reciprocal reach by Federer's characterization. In a material chart put $q=p+av$ with $|v|=1$. Taylor's formula and continuity into $C^2$ give its continuous limit
$|\mathrm{II}_t(v,v)|/G_t(v,v)$ at $a=0$, uniformly on compact subcharts and in time. Off the diagonal the chord remains nonzero by embeddedness. Compactifying the pairs by including these tangent directions gives a single compact domain for the maximum, hence continuity of $k_t$. Set $s_1=\max\{b,L_1\}$ and project $(1-t)+ts_1$ to $[L_t,U_t]$ pointwise. This positive continuous scale fixes both endpoints as required. Multiplication of the original embeddings by $s_t$ then gives a continuous family in $C^2$.

For a computational certificate the direction of the bounds matters. Upper enclosures of $k_t$ and $M_t$, together with a positive lower enclosure of $m_t$, give a sufficient interval of scales when the interval itself is certified on all times. A finite table of curvature and normal-chord ratios gives a lower bound for reciprocal reach at the sampled times. It can expose an obstruction or produce explicit trial scales for independent testing. If the sampled rows come from an area-normalized physical calculation, multiplying the geometric ratios by that calculation's area scale and dividing its generalized eigenvalues by the squared scale recovers the raw-world quantities. This permits a direct test of the new physical world without transferring an unproved continuum area approximation.

## Rescaling a complete registered torus

Four broad world steps specify a closed physical map at every time. Its 263 stored affine returns are interpolated with the source's smoothstep. A new continuous positive similarity scale was fitted simultaneously with one constant comparison-metric scale. The first independent inspection found normalized focal and ordered-ball ratios $1.00472839$ and $1.00416914$. After incorporating those feet a second 69-time inspection gave $.99983935$ and $.99920825$. The final 239-knot physical scale runs from $.97789787$ to $1.02367472$, with $s(0)=1$ and $s(1)=1.0046629494345325$. The comparison tensor is multiplied by $1.0048961231830005$. The full generalized spectrum over the joined finite table lies in $[.58955890,1.41044110]$. These tables use the original sufficient radius $.2634433801231$. [Physical scale source](../scripts/r940_choose_the_actual_time_dependent_world_similarity_and_the_common_metric_scale_on_one_registered_torus_using_both_tube_sides_and_end_motion.py), run `48236549026`, job `148072952970`, artifact `16252304072`, 35,996 bytes, SHA-256 `25ba57bffb64024aa1f10e69fcd5b99627d1b5a67604fe52368dd045a8382563`.

A separate directed computation evaluates the two physical endpoints at the exact binary terminal scale. It recovers the 17 actual inverse harmonic-chart feet and the full world return, including each broad quadratic map. The two orthogonal material-motion bounds exceed $.30309097986D_0$ and $.46576701503D_0$. The new terminal chord exceeds $2.77679354361644$, so the unmarked Hausdorff motion exceeds $.07117987119$ in world units even using the previous initial-diameter cap $2.634433801231$. With the [stronger diameter proof](R940-the-complete-nonlinear-convex-hull-bound-reduces-the-same-initial-torus-diameter-to-2-632816509409.md) the same chord gives $\delta_E>.07198851710$. The global derivative bound on the additional ambient displacement is $.09545872$, giving its positive ambient diffeomorphism. The unmarked proof uses the diameter difference under every rigid motion and reflection. The endpoint conclusions are independent of the unresolved whole-time reach. Interior geometry and the common tensor still require full spacetime control. [Directed endpoint source](../scripts/r940_certify_absolute_image_motion_and_both_orthogonal_material_signs_on_the_explicitly_rescaled_broad_world_torus_after_harmonic_registration.py), run `48237870510`, job `148077349313`, artifact `16253257654`, 797 bytes, SHA-256 `061a2a2afe283377d19d770a0075fdd4cd2e9a2601aa90c57ac20fe0cf1308f0`. Earlier run `48237455354` stopped at a restored dependency before the endpoint evaluation.
