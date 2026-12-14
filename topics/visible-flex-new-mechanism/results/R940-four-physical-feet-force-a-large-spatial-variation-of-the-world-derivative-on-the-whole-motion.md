# Four physical feet measure how rapidly a world-coordinate correction must change

**Proved by outward interval arithmetic.** Start with the [40-span closed motion](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) and its original material labels. Let $H_t$ be differentiable changes of world coordinates and let $e$ be the relative squared-speed error against one positive definite material metric for $H_t\circ X_t$. Let $s$ bound $\|DH_t-I\|$ at the four points below. Let $K$ bound the two secant quotients of $DH_t$ between the points of each pose. If $s\le70\cdot10^{-6}$ and $K\le\sqrt3\,(70\cdot10^{-6})$, then
$$
                  10^6 e>65.06668461721 .
$$
At $s\le70\cdot10^{-6}$, a one-ppm price requires $K>.00112310966404$. Thus the [world-map derivative budgets](./R940-integrated-coordinate-stretches-give-a-convex-whole-motion-metric-test-with-a-certified-tube-and-free-endpoints.md#degree-five-world-maps-on-the-same-whole-motion) leave a positive floor even with arbitrary additional temporal and spatial columns satisfying the same bounds.

## Four measurements on two complete poses

Take the material points $p=(.002,23\pi/240)$ and $q=(.0045,18\pi/240)$. At each choose its positive radial material tangent, scaled to unit speed at the initial pose. At affine vertices $t=0,35$ write $u_t,v_t$ for the resulting world tangents at $p,q$, and $P_t,Q_t$ for their positions. Define
$$
 d_t=|u_t|^2-|v_t|^2,\quad n_t=\|u_tu_t^\top-v_tv_t^\top\|_*,\quad
 h_t=|P_t-Q_t|\min(|u_t|^2,|v_t|^2),\quad b_t=|u_t|^2+|v_t|^2 .
$$
The subscript $*$ denotes the sum of the singular values. Restriction to the span gives $n_t^2=d_t^2+4|u_t\times v_t|^2$. The actual measurements obey
$$
\begin{aligned}
 d_{35}-d_0&>.00029437808153101099,\\
 n_0+n_{35}&<.021840791843686551,\\
 h_0+h_{35}&<.127903624579804446,\\
 b_0+b_{35}&<3.999998998745850862.
\end{aligned}
$$

Put $C_t=(DH_t)^\top DH_t-I$. If its four operator norms are at most $c$ and its two secant quotients are at most $k$, then
$$
 d_{35}-d_0\le c(n_0+n_{35})+k(h_0+h_{35})+e(1+c)(b_0+b_{35}).       \tag{1}
$$
Indeed, one pose changes the squared-speed difference by $u^\top C(P)u-v^\top C(Q)v$. For a single matrix $C$, the absolute value of its pairing with $uu^\top-vv^\top$ is at most $c n_t$. Evaluate the common matrix at either foot and pay the remaining secant term using the smaller squared speed. For a fixed material ray, any two squared speeds $\xi,\zeta$ within relative error $e$ of the same value satisfy $|\xi-\zeta|\le e(\xi+\zeta)$. Apply this inequality once at each label and sum. Output rotations leave (1) invariant. For $DH=I+A$ take $c=2s+s^2$ and $k=2(1+s)K$. Substitution gives both bounds above.

The [search](../scripts/r940_measure_a_uniform_ambient_hessian_budget_on_four_real_spatial_and_temporal_feet.py) compared neighboring material rays on the complete original table in [run 49349544514](https://github.com/Rogerhu12/math-research-public/actions/runs/49349544514). The [independent outward computation](../scripts/r940_enclose_the_four_true_feet_that_limit_uniform_world_hessians_on_the_macro_motion.py) reconstructs the actual 72 controls from SHA-256 5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566. It uses the left endpoints of radial cells 2, 4 and angular Taylor panels 46, 36, scales positions into world units, and normalizes the radial tangents separately at the initial pose. [Run 49350017980](https://github.com/Rogerhu12/math-research-public/actions/runs/49350017980), job 151868409473, encloses the spectral floor in $65.06668461721571462801736\pm6.30\cdot10^{-24}$ ppm and the necessary secant quotient in $.0011231096640423761191882074\pm5.53\cdot10^{-29}$. Archive 16787564979 has SHA-256 eaa2949647c28bf1cbf339b72c508f5c156efc332f59c44569a868117624f723.

## Releasing the two measured material derivatives

A genuine material change holds both tested radial speeds at their initial values throughout the original motion. On disjoint material charts about $p,q$ take smooth bumps $f_i=(v-v_i)\chi_i$ with $\chi_i=1$ near the foot, $|\partial_v f_i|\le4$, and support away from the marked axes, waist and poles. Extend by the material mirrors if desired. Set $\beta_i(t)=|\partial_v X_0(p_i)|/|\partial_v X_t(p_i)|-1$. The original 79 ppm estimate gives $|\beta_i|<.000080$. The map
$$
       (v,\theta)\longmapsto\left(v+\sum_i\beta_i(t)f_i(v,\theta),\,\theta\right)
$$
has positive radial derivative and agrees with the identity outside the charts. It fixes both feet and multiplies each tested speed by $1+\beta_i$. This continuous family of spatial $C^2$ diffeomorphisms keeps the complete images, reach and marked-axis displacement witnesses. It controls the two specified radial values. A common tensor on the full material surface requires further physical or registration changes.
