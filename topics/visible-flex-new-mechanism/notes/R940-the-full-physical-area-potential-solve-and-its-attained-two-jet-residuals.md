# The area-potential equations on the complete moving cap

The [script](../scripts/r940_an_area_potential_and_one_common_profile_solve_the_full_closed_physical_oval_without_longitude_unknowns.py) and [parameters](../computations/20261211-full-physical-oval-and-common-area-potential-profile.json) for run 48716019782 start from the actual 93cd01aa772133e825a1ddad28f10f584e9fa9cb56096e23aafdd489a7e235e2 endpoint caps, with the [common-profile equations](../results/R940-a-shared-area-potential-gives-the-common-metric-and-a-direct-cartesian-hessian-solver-on-the-entire-cap.md). Use one area extent $A$ and one profile $W$, cosine potentials on both caps, and all three physical coordinate fields. The free physical and scalar endpoint fields interpolate affinely in time. At every collocation site evaluate the actual covariant Hessian from the spatial two-jet, and the independent norm residual $|\nabla f|^2-W(f)$. Initial potential and profile coefficients are fitted from the common radial metric of the seed, with their exact entrance and pole jets. Geometric constraints have zero penalty in their feasible interior.

The directional Jacobian tests have relative errors $1.41\cdot10^{-10}$ and $5.16\cdot10^{-10}$. After 29 and then 39 accepted attempts the independently sampled nine-clock results are

| stage | largest normalized Hessian component | normalized gradient-norm residual | scaled focal |
|---|---:|---:|---:|
|0|.569568|.038723|1.194630|
|1|.346686|.032497|1.177093|

The Hessian entries are divided by the **seed** angular and transverse metric factors. The norm residual is divided by $C^2$. These are residuals of the new equations, not the relative Gram error of the reconstructed maps. The initial Hessian peaks exceeded 4.09 and 2.58 on the two endpoint disks. The physical cap did change substantially. The final common $A$ is $1.9379149917149145$. Its endpoint polar data are approximately
$$
 (h,k_1,k_2)_0=(1.44123252,-.36403723,.40441480),\qquad
 (h,k_1,k_2)_1=(1.38583050,-.92338871,-.02042367).
$$
Both the sampled focal failure and the unresolved common equations remain. No old whole-tube conclusion is transferred to these new fields.

## Exact pole data for the next physical step

In this reflection-symmetric physical class the polar mixed quadratic coefficient is zero, and the two diagonal shape entries are affine functions of time. If their product is a fixed nonzero Gaussian curvature, both diagonal entries must be constant. To see this write $(a+bt)(c+dt)$. Constancy gives $bd=0$ and $ad+bc=0$, and $ac\ne0$ then forces $b=d=0$. The varying endpoint entries of the attained fields therefore miss a necessary exact pole condition within this affine class.

In the profile basis used here, all fixed terms have zero second derivative in $\eta$ at the pole and only the last free B-spline has a nonzero second derivative there. If that derivative is $d_2$ and the coefficient $b_{\rm last}$, exact compatibility is
$$
 b_{\rm last}=-2A^2 k_1 k_2/d_2.
$$
Share $k_1,k_2$ across all clocks and eliminate this one coefficient. This is a nonlinear coordinate map on the actual solver unknowns, with its complete chain rule. The [next script](../scripts/r940_tie_the_exact_pole_gaussian_jet_to_the_common_area_profile_in_the_actual_full_cap.py) and [parameters](../computations/20261211-area-potential-with-the-same-exact-pole-hessian-at-every-time.json) begin from the attained stage-1 array, averaging the two endpoint pole entries before the new solve. This projection changes the physical fields. It does not declare the earlier fields compatible. An indefinite polar Hessian is permitted by this coordinate formulation, and still requires the actual whole-surface geometry checks.

The `potential-j.npz` hashes, in order, are

- 823ffacec7d3ebc22dc6caf7c8551894bd7d2aa8a997a5ecddb1990192e203ad
- b0480fb4c1d25cc163921e89d4882348d8d76344ff5e329b846d2c33e517cb3f


## Cancel an unintended cubic restriction in the scalar basis

Write $r=1-y$. With the potential basis above the coefficient of $r^3$ at the pole is
$$
 c_3=-10A+4CL+\tfrac32L^2.
$$
The chosen free potential splines vanish through order three there, so they cannot change $c_3$. The physical pole has horizontal expansion $Lr\,n+O(r^3)$ and normal quadratic data. Hence in Cartesian tangent variables $q=Lr\,n$ the actual metric is $I+O(|q|^2)$ with first derivatives $O(|q|)$. The potential is
$$
 f=A-|q|^2/2+(c_3/L^3)|q|^3+O(|q|^4).
$$
Its covariant Hessian therefore has the linear term
$$
 (3c_3/L^3)|q|(I+\widehat q\,\widehat q^T),
$$
whereas $\tfrac12W'(f)g=-I+O(|q|^2)$. The exact equations force $c_3=0$. This unintentionally restricts $A$ to 1.7810664605144162 in the numerical normalization, while the returned solve chose about 1.9379149917149145. It is a restriction of the chosen scalar basis.

To remove it **at the source**, add
$$
 (10A-4CL-\tfrac32L^2)y^3(1-y)^3
$$
to the fixed potential. This cancels $c_3$ for every $A$. Both prescribed waist and pole two-jets are unchanged. The linear dependence on $A$ is included in the Jacobian by adding $10y^3(1-y)^3$ to its basis column. The actual physical position fields remain available without this artificial area relation. The [corrected implementation](../scripts/r940_cancel_the_artificial_cubic_area_potential_jet_while_leaving_the_whole_physical_cap_free.py) is to be applied to the next returned coupled-pole array, retaining its actual accepted steps. The old runs are kept as the stated physical experiments. This correction does not replace their unmet whole-surface metric and geometry checks.

## Actual continuation with one shared pole determinant

The shared-pole calculation has now completed on the actual previous potential arrays. The [script](../scripts/r940_tie_the_exact_pole_gaussian_jet_to_the_common_area_profile_in_the_actual_full_cap.py) and [parameters](../computations/20261211-area-potential-with-the-same-exact-pole-hessian-at-every-time.json) for run 48717636774 preserved the physical and scalar endpoint fields, tied the two pole curvatures across time, and eliminated one common-profile coefficient to enforce $W''(A)=-2\kappa_1\kappa_2$.

Its last output is \`joined-potential-1.npz\`, SHA-256 \`eb2722b756e106beffcb349852c0087c37345b95005b1e90b5fec3457bd135f8\`. Across nine independently sampled clocks the largest normalized Hessian residual is $0.291059628605$, the norm defect divided by $C^2$ is $0.031379558025$, and the largest focal quantity is $1.023850630423$. The common area parameter is $A=1.937541006753$. Both pole curvatures are shared exactly, with values approximately $-0.596786850456$ and $0.252853769195$. This remains an unsuccessful complete-cap solve.

The first-stage directional derivative check had relative discrepancy $1.45\,10^{-10}$. The second-stage centered finite difference gave $5.97\,10^{-5}$ at its fixed perturbation size, in the presence of many active geometric hinges. That check should be repeated at multiple perturbation sizes before treating it as a verified derivative test for the later state.

The sixth-degree scalar correction described above has been applied to a continuation that reads this exact last array. Its [script](../scripts/r940_cancel_the_artificial_cubic_area_potential_jet_while_leaving_the_whole_physical_cap_free.py) and [parameters](../computations/20261211-regular-polar-area-potential-with-a-free-total-area.json) for run 48720641905 leaves the accumulated physical coefficients available and removes the unintended radial cubic. It changes the scalar trial space while preserving both specified endpoint two-jets. No completion claim follows from launching it.

## The attained cap after removing the cubic restriction

**Numerical evidence.** The [script](../scripts/r940_cancel_the_artificial_cubic_area_potential_jet_while_leaving_the_whole_physical_cap_free.py) and [parameters](../computations/20261211-regular-polar-area-potential-with-a-free-total-area.json) for run 48720641905 starts from the saved coupled-pole stage-1 array and makes the explicit scalar-basis correction above. The two stages give independent nine-time Hessian-equation residuals 0.2862566827764236 and 0.2181620819398268. Their norm-equation residuals are 0.03204492349259198 and 0.03343517312725204. The second field has common potential endpoint $A=1.938038764498488$ and common physical pole entries
$$
 (k_1,k_2)=(-0.7232861145255155,0.11592631198033623).
$$
Its endpoint heights are 1.4150656966660387 and 1.3983051774753574. The independent focal maximum is 1.040613635121638 at time 0.25, meridian coordinate 0.0077275 and material coordinate 1.3642578125. The largest Hessian residual occurs at time 1, meridian coordinate 0.193 and material coordinate 0.5205078125.

The first stage direction test has relative discrepancy $3.97629\cdot10^{-10}$. The second stage reports $1.37933\cdot10^{-3}$ at its single finite step. That discrepancy requires a blockwise and multiple-step audit before a derivative-accuracy claim can be made. The focal and common-equation failures already prevent a completion claim.

Run 48720641905 produced artifact 16492616084 with archive SHA-256
`f8e178cbb7c49f9027d1183e6f98e2172cf09d6bd82a862742ea285fe952e5c8`.
The two `joined-potential-j.npz` arrays have hashes

- `9905026e5c4e7167d1630b32cad6e978f16033909c9d06ab5f610a0a288fbea0`
- `c7a1147cdc3f5b86ba717dd6a1ae536da42978edeac0804aca954cdea0bd5ff6`

The next actual input is the second array. Its interior Cartesian coefficients can change area and total mean curvature while preserving both prescribed endpoint jets. Two implicitly solved physical coefficients will impose those global invariants, provided their measured Jacobian stays nonsingular. The [integral and derivative implementation](../scripts/r940_exact_cartesian_area_and_total_mean_curvature_with_two_physical_corrections.py) includes the local residual audit and computes the exact derivative of the discrete integrals before this new continuation is used.
