# Twelve full spatial steps halve the smaller-core metric error on one frozen independent lapse

This is a new complete numerical world on the **same** target chosen in [47280432575](2026-12-04-47280432575-an-independent-positive-radial-length-opens-the-small-core-diagonal-window.md). It does not satisfy the requested metric or reach test. In particular, the two independent grids disagree substantially on the largest curvature, and the finer grid still reaches 7.499.

## The fixed object and the actual change

[Run 47283058434](https://github.com/Rogerhu12/math-research-public/actions/runs/47283058434), job 144873077929, restored selected state 26920cefa94fde0aa301fb2a2ac835b3aa26fe862fd7bce67e1f753b9862e359. It retained all four \(q\) coefficients and the six selected \(h=\lambda^2\) coefficients .24. The target
\[
 g={h(r^2)\over q(r^2)^2}dr^2+{r^2\over q(r^2)^2}du^2
\]
was unchanged in all 24 new directions and 144 nonlinear amplitudes. The complete analytic core, the saved original shoulder and both hard six-jets were retained. The spatial freedom is the same 390-coordinate field with every Fourier mode from 0 through 6 in each ambient coordinate. Interior halfturn and mirror constraints are absent; the lower material hemisphere still uses the prescribed horizontal reflection.

For the conversion from the original inward unit coordinate \(s_0\) to the fixed new inward coordinate \(s\), put \(a=q/(\sqrt h\,q_0)\). The code uses
\[
 X_s=aX_{s_0},\qquad
 X_{ss}=a^2X_{s_0s_0}-{q\over\sqrt h}a_rX_{s_0},
 \qquad X_{su}=aX_{s_0u}.
\]
On unchanged physical points the independent check gave position difference exactly zero, principal-curvature difference \(5.33\,10^{-15}\), and normal difference \(3.52\,10^{-16}\).

Each direction fits two orthonormal tangent columns and three covariant Hessian columns. With \(p=r/q\) and \(p_s\) in this new inward coordinate, these are
\[
 X_s,\quad X_u/p,\quad X_{ss},\quad
 (X_{su}-(p_s/p)X_u)/p,\quad
 (X_{uu}+pp_sX_s)/p^2 .
\]
The symmetric normal target has determinant \(K_g\) and eigenvalues bounded by \(1/.242\). Every positive-\(K_g\) component uses the **same negative second-form branch**, including the component attached to the exact core. This is a choice in the constructive search. No per-point choice of opposite definite signs is used. It is not a proof that the target jets integrate.

The coupled rows also include actual Gram eigendirections, actual generalized principal directions, enclosing radius and ordered normal-ball pairs. Both moving endpoints and the moving source normal enter the ball derivatives. Every raw direction is scaled against all 97,704 signed component constraints on a separate six-derivative grid before any trial amplitude is evaluated. The working grids explicitly include whole circles around \(r=.72727\), where the previous angular metric defect was largest.

## New work and finite results

Twelve accepted steps each selected amplitude 1. Two different Hessian weights, .055 and .14, were tried per step, each at six new nonlinear amplitudes. Step 4, counting from zero, chose .055; the other eleven chose .14. All directions were archived before their amplitudes. No old target search, old spatial direction, old spatial trial, old core pose, shoulder PDE, or old trace FFT was recomputed.

| Measurement | Incoming selected target on old image | New held grid 0 | New held grid 1 |
|---|---:|---:|---:|
| Maximum normalized Gram error | .704905 / .704520 | .383963226 | .384247651 |
| Maximum sampled absolute principal curvature | 7.481604 / 7.461264 | 6.615655290 | 7.498996598 |
| Common-metric lower bound from angular phases | .552978 | .277349686 | .277929976 |
| Minimum relative area | about .613 | .779159110 | .779024637 |
| Maximum enclosing radius | 1.218804864 | 1.221549590 | 1.221543408 |
| Maximum absolute hard-rim six-trace discrepancy | below \(6.2\,10^{-16}\) | below \(6.2\,10^{-16}\) | below \(5.8\,10^{-16}\) |

The entire core has exactly zero six-jet difference on both independent checks. Its pole curvatures remain \(-1.2529411382,-1.1307793772\), with product \(1.4168=K_g(0)\).

The whole-piece finite cloud again contained 9,590 points and 91,958,510 ordered pairs. Its sampled diameter lower bound is 2.4236540934569346, and its minimum sampled ordered normal radius is .17125931038913678, compared with .14170363883379636 in the incoming image. This finite-pair increase does **not** establish a larger true reach: the finer curvature sample 7.499 itself limits any possible reach to about .1334. Neither the finite cloud nor the two curvature grids give a continuous upper bound on curvature. The true diameter may also exceed the sampled lower bound; .242 is still less than one tenth of that lower bound.

The larger new curvature occurs near inward distance \(s=.6164210321\), angle \(u=5.768051683\). The worse Gram error occurs near \(s=.8758041403,u=5.461554838\). The angular common-metric lower bound remains substantial. The retained enclosing-radius design 1.21 is also missed.

## Newly exposed peaks and the continuation

The working objective cannot be compared across different point sets as if it were one fixed merit. It decreased from .9832084 to .7961916 during the first four steps. Refreshing the actual extrema enlarged the working sets and exposed a value 1.4767304 on the same fourth-step world. The next four steps reduced that larger objective to 1.1765009. A second refresh changed it to 1.1783391, and the final four steps reduced it to .9262750. Each accepted amplitude improved the objective on its own two current working sets. No monotone continuous curvature improvement is inferred.

The next actual continuation keeps this selected \(q,h\) and the new full position. It adds the **actual** Gauss determinant residual and the chosen common negative-definite condition on positive-\(K_g\) regions, together with more independent angular and radial extremum coverage. For the already available actual principal-curvature Jacobians,
\[
 \delta K_X=\kappa_{\min}\delta\kappa_{\max}
           +\kappa_{\max}\delta\kappa_{\min}
\]
provides an additional physical row without requiring third spatial derivatives. This is an exact differential identity for the same Cartesian position, not another target choice. No direction or amplitude from the present run should be repeated.

## Pinned return and included timings

- Trigger 153d708ae67b13b59bb513f95ba89a584347b07a.
- Source blob 2f035519d3f665a87d992e02cdc026a2ecbd358c.
- Configuration blob 3143a46b22c308545f067316705c8ac0fa8385b4; SHA256 cd85c9bbb765f149ef114b8047ccf0ade515a3028ca980444834c6b20771d1a6.
- Workflow blob 6d4b3a3866f6fc8b65263359959bb44b17afa439.
- Final state complete-smaller-core-position-on-the-frozen-independent-lapse.npz, 4649 bytes, SHA256 32e0efdeb4cb368aba4c7c82371be91aae34648efb561d1f32c3f37f77a92ac3.
- Held grid 0: 1891580 bytes, SHA256 8fe3a90c2a475e0472fd17ec8e98a463020d5217d3518c869b48119929da2e0a.
- Held grid 1: 3544267 bytes, SHA256 db7cdfac1f968b85c698f624fba744b0fd7612ef02f2437af341eff79904fd64.
- Summary: 274633 bytes, SHA256 ac2eaa7a8a46d84ad4ef53dff528abb12bcbe2ca1a0ab5dbd36186fef90d5156.
- Artifact 15817540025: 5754625 bytes, SHA256 c770c4ae68b7ea9dd66897553bb3cd4a3922066f865488463a9675b63ff18504.
- Actual outer time 223242152856 ns **includes** inner science time 222611775945 ns.

The root independently read the official job, every step's accepted amplitude, both final held measurements, the receipt and artifact metadata. The same complete object still needs a much smaller Gram defect, a certified whole normal tube, transfer to the true smooth donor and the required fixed-target refinement.
