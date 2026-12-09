# A single material area form and eight fixed full metric tensors on the thick torus

The [fifth released-start film](R940-changing_the_initial_world_surface_restores_the_entire_324_interval_tail_of_the_exactly_equal_area_torus.md) has a time-continuous $C^2$ material registration with the following simultaneous properties.

* The entire induced area form equals the fixed initial area form at every time.
* At eight specified material points the full induced metric equals the initial metric at every time, and the points have their original physical trajectories.
* Every image is embedded, $D_0\le10713999/4194304$, and its reach is at least $10713999/41943040$. At the same terminal time the two orientation components of the material motion exceed $0.39778029076D_0$ and $0.47502200181D_0$. The unregistered image motion exceeds $0.22348450$ in world length.

Two independent components of the tensor on the rest of the material torus remain to be controlled. The construction below specifies an actual registration on the whole surface. The metric at a finite list of points alone gives no uniform estimate between them.

## The eight physical witnesses

Use the saved $25\times29$ material grid with its original binary64 representatives, the precise terminal shift, and the exact area-normalized world field. The proper component uses labels 102, 280, 437 and 641. The improper component uses labels 76, 226, 411 and 587. The weights and disjoint correcting radii are in the artifact. The numerical search removed unnecessary masses from the old signed measures. A separate directed check evaluated the actual two endpoint fields, the full terminal scale interval, and both covariance trace bounds. The accepted bounds are respectively greater than $0.39778029076980260$ and $0.47502200181438719$ in initial-diameter units. A reparameterization fixing these eight material points preserves both lower bounds.

[Run 48346351046](https://github.com/Rogerhu12/math-research-public/actions/runs/48346351046), job 148454387103, [sparse witness source](../scripts/r940_certify_actual_sparse_material_anchors_for_a_point_and_tangent_fixed_area_registration_of_the_whole_thick_equal_area_torus.py) blob `51460738a697fe4b5d0c5d62f17457f91328c2d5`, trigger `aab15594913b94ae5dde3019add39503c3c541e6`, artifact 16306166146, 1673 bytes, SHA-256 `13d97b94b1e5ee24e31c9714d4f4c3c10f28000d34671bd404d82061e1c2fd20`.

## Flux and prescribed material differentials

Work in the unit material torus. Let $G_t$ be the metric of the certified film and let $\mu_t=\sqrt{\det G_t}/A_0$, where $A_0$ is its constant physical area. Thus $\int\mu_t=1$. For each real time $t$ independently introduce the auxiliary interpolation $\mu_s=(1-s)\mu_0+s\mu_t$, $0\le s\le1$. Solve the mean-zero flat Poisson equation $\Delta v=\mu_0-\mu_t$, and put $W=\nabla v$. This is the volume-element transport from [Moser's original paper](https://doi.org/10.1090/S0002-9947-1965-0182927-5), with the following extra point and differential conditions.

At each protected point $a$, let $S=G_t(a)^{1/2}$ and define
$$
L=S^{-1}(S G_0(a) S)^{1/2}S^{-1},\qquad
B=\log L-\tfrac12\operatorname{tr}(\log L)I.
$$
Then $L$ is positive definite, $L^T G_t(a)L=G_0(a)$ and $\det L=\mu_0(a)/\mu_t(a)$. Choose a divergence-free correction to the flux so the resulting $Y_s$ satisfies
$$
Y_s(a)=0,\qquad
DY_s(a)=\mu_s(a)B-\tfrac12(\mu_t(a)-\mu_0(a))I .
$$
The trace of the required derivative equals $\operatorname{div}W(a)$. Consequently the derivative left to add is trace-free. With $R(x,y)=(-y,x)$, every trace-free matrix $D$ has $R^TD$ symmetric. A stream function with gradient $R^T(-W(a))$ and Hessian $R^TD$ therefore corrects both jets. Multiply its linear-plus-quadratic Taylor polynomial by $(1-|z-a|^2/r_a^2)_+^6$ in the stored disjoint disks. The cutoff equals one and has zero gradient at the center. The polynomial has zero constant term. The prescribed first and second jets survive the cutoff exactly. The sum of these streams gives one global correction.

The executable optionally first fits a smooth divergence-free trigonometric field to those jets by a fixed positive ridge system, then applies the same local construction to the residual. Both operations are specified by the [transport source](../scripts/r940_evaluate_a_fixed_eight_landmark_area_transport_with_exact_target_tangent_metrics_on_the_certified_equal_area_torus.py), blob `f68ad94ff583edc0045960d3461f616fef31d975`. This choice varies continuously with $t,s$ and leaves both jet conditions exact when applied to the exact densities.

Integrate $\partial_s\phi_s=(Y_s/\mu_s)\circ\phi_s$ from the identity. The positive density has a uniform lower bound on the compact space and time domain. The actual spatial quintic fields have sufficient regularity for a $C^2$ diffeomorphism depending continuously on $t$ in $C^2$. The transport equation yields $\phi_s^*(\mu_s\,du\wedge dv)=\mu_0\,du\wedge dv$ everywhere. Since the velocity vanishes at $a$, the point stays fixed throughout. Its differential solves a matrix ODE with the explicit solution
$$
D\phi_s(a)=\sqrt{\mu_0(a)/\mu_s(a)}\exp(sB).
$$
At $s=1$ this is $L$. At physical time zero the entire flux vanishes and the registration is the identity. The new maps $X_t\circ\phi_1$ give the asserted area form and pointwise full tensors while preserving every image and every original witness. For this specific registration the relative tensor eigenvalues on the rest of the surface have product one. Controlling their ratio globally would control all three Gram entries.

## Independent prices of the remaining anisotropy

The area flow and its differential were integrated at 23 physical times. At the terminal time a second $101\times113$ grid and 112 auxiliary RK steps gave maximum area discrepancy below $8.48\times10^{-5}$, zero displacement at the eight numerical anchors and maximum anchor-metric discrepancy below $9.75\times10^{-6}$. The sampled eigenvalues away from the anchors ranged from $0.0129831$ to $77.02058$. The version with the anchor conditions removed still had a sampled upper eigenvalue above $10.8803$ against the initial metric. The exact identities above settle the area form and the protected differentials. This particular transport leaves a large residual in the remaining anisotropy.

[Run 48347236548](https://github.com/Rogerhu12/math-research-public/actions/runs/48347236548), job 148457588777, trigger `d1f8d3ff43af13404a8a38986f786388e9a649d3`, artifact 16305484320, 905341 bytes, SHA-256 `baa8d43bc1fb0834e9dc20bc61bd434ecc616798ef884f9bece3131afbbd0a8b`. The subsequent physical world changes and their direct full three-Gram prices are recorded [with their respective input fields](R940-changing_the_initial_world_surface_restores_the_entire_324_interval_tail_of_the_exactly_equal_area_torus.md).
