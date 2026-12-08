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
