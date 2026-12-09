# A positive area flow with fixed points and prescribed material differentials

Let $f_0,f_1>0$ be smooth equal-mass densities on the unit flat torus. At finitely many distinct marked points $m$ prescribe positive matrices $G_0(m),G_1(m)$. There is a smooth degree-one diffeomorphism $\Phi$ isotopic to the identity and fixing every $m$, for which
$$
\Phi^*(f_1\,dy)=f_0\,dy,\qquad
D\Phi(m)^T G_1(m)D\Phi(m)=
\frac{f_0(m)}{f_1(m)}\sqrt{\frac{\det G_1(m)}{\det G_0(m)}}\,G_0(m).
$$
For a smooth time-parametrized family of the data on a compact interval with the marks fixed, all these maps can be selected continuously in the smooth topology. This assertion prescribes full differentials only at the finite set. It also applies to finite positive approximations of the world area density. In that application the transported form is precisely the chosen approximation.

Choose a periodic flux $J$ with $\operatorname{div}J=f_0-f_1$, for example $\nabla\Delta^{-1}(f_0-f_1)$. Set $f_\sigma=(1-\sigma)f_0+\sigma f_1$. The flow of $J/f_\sigma$ satisfies $\Phi_\sigma^*(f_\sigma\,dy)=f_0\,dy$ by the transport identity. At a fixed point of this flow its time-one differential equals
$$
D\Phi(m)=\exp(L DJ(m)),\qquad
L=\int_0^1 f_\sigma(m)^{-1}\,d\sigma.
$$
Write $a=(f_0/f_1)\sqrt{\det G_1/\det G_0}$ at the marked point. The unique positive symmetric solution of $D G_1 D=aG_0$ is
$$
D=G_1^{-1/2}\bigl(G_1^{1/2}(aG_0)G_1^{1/2}\bigr)^{1/2}G_1^{-1/2}.
$$
Its determinant is $f_0/f_1$, hence $\operatorname{tr}(\log D)/L=f_0-f_1$, also when $f_0=f_1$. Put $R=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. Set $v=-J(m)$ and $B=L^{-1}\log D-DJ(m)$. The latter matrix is traceless, so $R^TB$ is symmetric. On a disjoint small disk around $m$ add the divergence-free field $R\nabla h$, with $h$ a smooth cutoff of the quadratic polynomial with gradient $R^Tv$ and Hessian $R^TB$ at its center. This makes the flux vanish at every marked point and gives its required derivative without altering the divergence. Compactness and strict positivity ensure a global flow for the full integration interval. Matrix square root, matrix logarithm, the positive denominator integral and the finitely many cutoff jets depend smoothly on positive input data.

## Test on the five-step physical torus

The first actual finite implementation used 17 time knots, 22 protected material sites including the 17 macroscopically moving witnesses, and a positive constant plus a squared trigonometric polynomial for each knot density. One simultaneous Fourier fit imposed 110 value and derivative conditions. Its largest and smallest singular values were $8.17149$ and $1.97858\cdot10^{-6}$. The near dependence produced large free-site velocities. At the final time the selected marked two-time comparison measured approximately $.0201$ after full auxiliary transport, down from $.3993$. The integration on the rest of the torus overflowed and refining the endpoint from 32 to 64 integration steps failed. This is a failed numerical registration. It provides no full-surface positive-Jacobian or common-metric estimate. [Implementation](../scripts/r940_register_the_complete_five_world_step_torus_by_a_positive_relative_area_flow_with_prescribed_full_differentials_at_its_true_material_witnesses.py) · [Run 48224339996](https://github.com/Rogerhu12/math-research-public/actions/runs/48224339996), job 148032150417, artifact 16245889500, SHA-256 `155ad77961f6b8af29e4eef60184e0e11594763cab20e6f7296f8cf4d08cac09`.

## A stable positional interpolation and the independent shear test

Keeping only the 44 landmark velocity equations in the global Fourier system improved the smallest singular value to $.00597184$. A separate local quadratic Hamiltonian supplied the remaining tangent conditions. The free Fourier coefficients were fitted to the first variation of all three entries of the physical metric. The largest global positional residual was $4.03\cdot10^{-16}$, and the largest local Hessian coefficient was $19.302$. In 17 independent phases and 1,245 material sites, the numerical flow now remained oriented. Its smallest sampled determinant was $.23907$ and the full auxiliary-density transport error was $8.16\cdot10^{-4}$. The all-site, all-phase physical relative metric error rose from $.40517$ to $1.11782$ already at one thirty-second of the flow. At that partial integration time the protected-site two-state test decreased from $.39931$ to $.39163$. The full flow reached a metric error above $5{,}000$. This branch is discarded as a candidate common registration. [Full physical shape derivative and local interpolation](../scripts/r940_choose_a_stable_divergence_free_material_flux_from_all_three_physical_metric_components_before_fixing_the_landmark_differentials_locally.py) · [Run 48224952765](https://github.com/Rogerhu12/math-research-public/actions/runs/48224952765), job 148034243712, artifact 16246717992, SHA-256 `a721a61a520682241fbb93cf7b637c685a65e4a0b2885b760c6d784e64fe7cbe`.
