# The two periodic adjoints for the actual five-step torus

Let $x=(x_1,x_2)$ be its fixed unit-period material coordinates. The true tangent pair of the spatial map is $T$, with $G=TT^T$, $r=\sqrt{\det G}$ and $C=rG^{-1}$. Solve for two zero-mean periodic functions $p_i$ such that $U_i=x_i+p_i$ satisfy $\operatorname{div}(C\nabla U_i)=0$. Put the two gradients in the columns of $D$. The harmonic period matrix and Fourier area moments are

\[
 H=\int D^T C D,\qquad Z_k=A_*^{-1}\int r\exp(2\pi i k\cdot U).
\]

The positive scale $A_*$ and the congruence matrix $P$ applied to $H$ remain fixed during a variation. The complete equal-metric criterion in harmonic coordinates also requires all frequencies and a consistent continuous translation choice. The present physical experiment uses the actual relative variances over its time grid for $A/A_*,\,PHP^T,\,Z_k$ and the integer modes $0<|k|\le4$, taking one member of each conjugate pair. Every physical update is evaluated again on an independent time and material grid. A finite set of small moment differences does not determine a common metric.

For one time, denote deviations from their time means by $\Delta$ and use normalized positive weights $w_k$. The differential of half the squared area and moment variances with respect to true area density is the scalar

\[
 b=(\Delta(A/A_*)+\operatorname{Re}\sum_k w_k\overline{\Delta Z_k}
             e^{2\pi i k\cdot U})/A_*.
\]

For the dependence on both material potentials, solve $-\operatorname{div}(C\nabla q_i)=r\,\partial_{U_i} b-\int r\,\partial_{U_i}b$ on the unit-area coordinate torus, with zero-mean solutions. The subtraction implements the chosen lift normalization. If the translation in each harmonic chart is varied separately, the omitted mean is precisely its load. The weak variation of the original harmonic equations gives $-\int\nabla q_i^T\,\delta C\,\nabla U_i$ for their combined contribution. Varying the energy Gram itself only needs the variation of $C$, since both harmonic representatives are already stationary with their respective periods. Let

\[
 B=D P^T\Delta(PHP^T)P D^T-\mathrm{sym}\sum_i\nabla q_i\nabla U_i^T .
\]

The symmetric shape load on $G$ is
\[
 S=\tfrac12(rb+B:C)G^{-1}-rG^{-1}BG^{-1}.
\]
The load on the complete three-component world tangents is $2ST$ times the quadrature and time weight. Both adjoints therefore account for every retained Fourier term. No spatial material derivative or component of either moving tangent is omitted. This formula is also the exact adjoint of the odd-grid discrete Fourier Dirichlet problem used by the experiment, up to the reported linear residual.

The new compact and affine physical controls act directly on the entire saved five-step shape, including time zero. Knot centers move with its true registered material. Four nonzero candidate physical updates are allowed; each proposal must improve the differentiated objective on the independent full layout and pass the selected sampled displacement, focal, two-foot and diameter gates. The true field composition is continuous in time by the given Bernstein coefficients. Full geometric certificates, all time, and the complete relative Gram error are separate obligations for any new image.

* [Physical torus moment and period adjoint](../scripts/r940_differentiate_all_marked_harmonic_torus_area_moments_with_two_periodic_poisson_solutions_on_the_actual_closed_shape.py)
* [True world perturbations, central-difference test, held objective and rolling checks](../scripts/r940_take_complete_world_steps_on_the_five_step_torus_using_its_periods_and_full_pushforward_area_pressure.py)
* [Five-step source with its two proven displacements](../results/R940-five-local-world-updates-retain-two-strict-macroscopic-displacements-and-a-complete-initial-diameter-bound-on-the-physical-torus.md)

## Directed total areas and the first physical updates

All stages of native run 47998588586 at input commit bb5a44d57f445da261d4283d2df1ebc1b6124b5d succeeded. For the original five-update embedding the final whole-surface integral enclosures below use 16384 axis subintervals and a 128 by 128 remainder layout. The integers in the source receipts have denominator 100000000000.

| Tick out of 28 | Physical time | Entire area interval | Job / artifact | Bytes | Artifact SHA256 |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.000 | [232.94915379384, 233.14549349428] | 147248012793 / 16140167141 | 327 | 5bf4b8d84e54536b07cf2d57cf57938d12b6881ba18bb3d2436095ebd58cdd67 |
| 7 | 0.175 | [232.74495538557, 232.92909043708] | 147248012683 / 16139713338 | 330 | a542437567052eda7ad2ad3faba5c4fbafc77f914922f19879680620bf16c164 |
| 14 | 0.350 | [233.07942807343, 233.27806801048] | 147248012788 / 16140845195 | 329 | cf3a5a809ace4286247f67301390b6f6f9edb42892640141e38f6cfb943301da |
| 25 | 0.625 | [233.96555070774, 234.19218840675] | 147248012737 / 16140044214 | 331 | 3384cfed846267c138042be7cbff3405b0f3698ca0f787d8ee91db614c8f4aeb |
| 28 | 0.700 | [233.92671298841, 234.15432987113] | 147248012759 / 16139538600 | 329 | 6462170dbd30e492a2c67901382a19db453e81b16b3252e5b51bb5cfb6016ab6 |

If any fixed positive metric realizes all these images to relative eigenvalue error $\epsilon<1$ by any smooth choice of material registrations, their areas lie between $(1-\epsilon)A_g$ and $(1+\epsilon)A_g$. The larger area at tick 25 exceeds the smaller at tick 7 by at least $1.03646027066$. Hence the original five-update **physical images** force
\[
 \epsilon\ge\frac{23396555070774-23292909043708}{23396555070774+23292909043708}>0.00221990183.
\]
This applies even after optimizing all material labels and the comparison metric. The separately defined area-normalized shapes have a different physical scale at each time and must be tested separately.

The shape-pressure calculation at job 147248012691 used the same five-update parent and changed its full world embedding three times. Its complete output is artifact 16140407580, 24299659 bytes, SHA256 336478d05c7df9a65acbaaa35c0f37fd161db0098138054a79f7d0c9f6fd0c28. The two independent physical directional derivatives were $8.2206194535\,10^{-5}$ and $-2.1922065894\,10^{-4}$. At the three central-difference scales the errors fell by factors close to sixteen at each reduction by four, reaching $4.17\,10^{-12}$ and $4.58\,10^{-12}$ respectively. All retained Fourier modes used the two Poisson adjoints.

Three nonzero physical steps of sizes $.001,.0004,.0004$ reduced the independent 15-time objective from $0.0001056852524054$ to $0.0001003225279619$. The fourth direction exhausted the tried scales under its diameter and geometry gates. On the 25-time physical layout the worst registered two-time logarithmic Gram spread changed from $.3660851776$ to $.3647595523$. The new sampled minimum focal radius is $.9541036286$, the minimum among the three sampled rolling radii is $.9544856501$, the initial and final sampled diameters are $9.4709294852$ and $12.9562031461$, and the sampled fixed-pair half-chord change is $3.2890666821$. The new ambient update has global first-derivative envelope $.011744221$ before adding the identity. These sampled geometry and spectral diagnostics concern the returned three-update successor. The directed areas in the table concern its input. The successor still requires a full spatial and temporal common-metric and reach certificate.

## Two physical steps with the initial diameter free

Native run 47999759128 at 1deaf8949cbb8d03309c8c754c4b83b01a52d130 used the saved three-step field above. Job 147251840470 produced artifact 16140524316, 24304489 bytes, SHA256 7844ebcd9610dfb26b2ca5f6d88ba896e4af9757063f886cd3351a8df2f96c35. It restored both exact physical records, added the derivatives of the diameter-dependent working radius to focal and moving two-foot rows, and combined the true two-Poisson pressure with the worst registered two-time logarithmic spectrum. The work threshold was $0.1D_0+.0015$ in each actual geometric line search. The terminal diameter was free to increase.

Two accepted scaled directions $.045,.16$ reduced the independent 23-time area/period/moment objective from $.00009506646359$ to $.00007784074645$. On a separate $65\times184\times52$ comparison, the worst two-time logarithmic Gram spread decreased from $.3706623731$ to $.3637618759$, with sampled initial diameter $9.4816735773$, terminal diameter $12.9568804148$, fixed-pair half-chord change $3.2939995395$, and focal/three rolling radii bounded below on this layout by $.9533694635$, $1.1303654850$, $.9541248617$, $.9541245695$ respectively. Its third conic direction exhausted the nonlinear tested scales. The first geometry gate's earlier fixed $9.471$ ceiling would have rejected both retained physical steps. All five time coefficients, the actual 57-time six-jets and both source coefficient tables remain in the returned native file. The all-time ambient differential perturbation estimate is $.19138005$. Separate directed bounds for this changed physical state require reevaluating all three compositions.

* [Full radius chain and coupled physical update](../scripts/r940_continue_the_actual_third_torus_pressure_step_with_dynamic_diameter_both_rolling_radii_and_the_registered_worst_spectrum.py)
* [The new body's directed endpoint geometry](../scripts/r940_certify_the_complete_initial_width_and_both_displacements_after_the_pressure_and_dynamic_radius_updates_on_the_torus.py)
* [The new body's full-time focal matrices](../scripts/r940_enclose_both_complete_focal_forms_of_the_torus_after_three_shape_pressure_steps_and_two_dynamic_rolling_updates.py)
