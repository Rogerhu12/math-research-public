# Ten actual Gauss steps lower the small-core curvature while worsening its fixed-metric defect

**Heuristic / numerical evidence.** The new complete world is retained, but it does not meet the common-metric or reach requirements. Its lower sampled curvature comes with a larger Gram error, larger enclosing radius and smaller finite normal-ball radius. A subsequently identified latitude-mean obstruction requires replacing this selected target before further fixed-target shape work. This note records the paid calculation without combining the best measurements of different worlds.

## One target, twenty new directions and 120 actual amplitudes

[Run 47285954320](https://github.com/Rogerhu12/math-research-public/actions/runs/47285954320), job 144882548029, restored the complete position 32e0efdeb4cb368aba4c7c82371be91aae34648efb561d1f32c3f37f77a92ac3 from [the previous twelve whole-image steps](2026-12-04-47283058434-twelve-whole-image-steps-on-one-fixed-independent-lapse.md). The four $q$ coefficients and all six $h$ coefficients remained identical to the [selected independent lapse](2026-12-04-47280432575-an-independent-positive-radial-length-opens-the-small-core-diagonal-window.md). The fixed metric was
$$
g={h(r^2)\over q(r^2)^2}\,dr^2+{r^2\over q(r^2)^2}\,du^2.
$$
The 390 spatial coefficients, full original shoulder, complete analytic core and both hard six-jets used the preceding definitions. No old PDE, FFT, core-pose search, target search, direction or nonlinear trial was repeated.

For the same actual Cartesian position, the extra Gauss row is
$$
\delta K_X=\kappa_{\min}\delta\kappa_{\max}
+\kappa_{\max}\delta\kappa_{\min}.
$$
If $J_+=\rho\,\delta\kappa_{\max}$ and $J_-=-\rho\,\delta\kappa_{\min}$ are the existing curvature rows, its normalized derivative is
$$
\rho^2\delta K_X=\rho(\kappa_{\min}J_+-\kappa_{\max}J_-).
$$
On all positive-target-curvature points the extra signed row is $\rho\kappa_{\max}+\rho^2K_g$. Its vanishing inequality selects the common negative-definite branch with the curvature budget. This branch was a constructive choice for this small-core run; the independently proved forced sign for the spindle must not be transferred to this target without its own proof.

The Gauss and signed rows had weights .3 and .4. The whole physical Gram, principal-curvature, ordered normal-ball and enclosing-radius rows remained active. Every direction was scaled against the same complete 97,704 signed six-derivative trust constraints. Two Hessian weights, .14 and .28, generated twenty new directions and 120 new fully evaluated amplitudes. Ten steps accepted amplitude 1: the first three chose .28 and the last seven chose .14.

The first new direction's centered physical differences checked both new row identities on the two working grids. The four discrepancies were $6.315\,10^{-10},3.568\,10^{-10},6.589\,10^{-10},1.908\,10^{-10}$, against derivative magnitudes $.11775,.15394,.11764,.12141$. This is a derivative check, not a continuum error estimate.

The working grids retained every spatial spline knot, five additional fractional subnodes per cell and actual Gauss/sign extremum locations. They were refreshed every three accepted steps. Thus objective values across a refresh are not values of one fixed objective. On each current pair of working grids, the selected step improved its actual objective; the final value was .857568.

## Separate measurements of the complete saved worlds

| Quantity | Incoming twelve-step world | New held grid 0 | New held grid 1 |
|---|---:|---:|---:|
| Maximum relative Gram error | .383963 / .384248 | .455623207 | .455777262 |
| Maximum sampled absolute principal curvature | 6.615655 / 7.498997 | 6.262651277 | 6.336766811 |
| Common-metric lower bound over angular phases | .277350 / .277930 | .298762782 | .299101583 |
| Minimum relative area | .779159 / .779025 | .795199823 | .795156968 |
| Maximum sampled radius about the retained origin | 1.221550 / 1.221543 | 1.252292652 | 1.252268546 |
| Maximum absolute actual Gauss discrepancy | not measured in that report | 17.400282571 | 17.017464124 |
| Positive-target-curvature points with wrong sign | not measured in that report | 7,860 / 36,144 | 14,403 / 67,318 |

The larger Gauss errors occur at $r=.9741534483,u=.0553220698$ and $r=.9526279442,u=.5155109098$. At the latter location the target has $K_g=15.1163546668$ while the actual principal curvatures are approximately $-1.79138409,1.06125173$, giving $K_X=-1.9011094574$. The positive-region signed deficit is 1.377941 and 1.377847 on the two grids, near $r=.952628$.

The entire original core has exactly zero difference in all six derivatives. The hard-rim six-trace discrepancies stay below $6.83\,10^{-16}$. Its pole remains at height 1.14 with principal curvatures $-1.2529411382,-1.1307793772$.

On the whole-piece cloud of 9,590 points and 91,958,510 ordered pairs, the sampled diameter is 2.4626830067679815 and the minimum sampled ordered normal radius is .165011955717321. The incoming values were 2.4236540934569346 and .17125931038913678. The whole-cloud common-metric lower bound is .2949745883960798.

A minimum over finitely many normal-ball pairs is an **upper bound on possible reach**, not a certified lower bound. The new sampled curvature gives the stronger possible-reach upper bound of about $1/6.337$. The true diameter can exceed the sampled diameter. The old design sphere of radius 1.21 is missed, and even a relaxed diameter target cannot repair the current curvature and metric defects.

The previous state 32e0efdeb4cb remains the better common-metric world; the new f566f6b7844a world has the smaller sampled maximum curvature. Neither is replaced by an artificial row assembled from their favorable measurements.

## Why the next step changes the target

The actual Gauss discrepancy is concentrated near the outer positive-curvature band. An angular relabeling at a fixed $r$ cannot change the full-circle range of actual Gauss curvature. A whole-core pose could alter a physical transition, but cannot repair an intrinsically inadmissible target.

The global continuation identified an additional necessary latitude-mean bound from Codazzi. In a rotational metric $ds^2+P(s)^2du^2$, if $|\kappa_i|\le B$, then on a full connected circle with $K>0$,
$$
P K \le B\left|\overline{P\ell}\right|
\le B\bigl(1+B\,\operatorname{TV}(P;\text{waist to circle})\bigr),
$$
where the true waist provides $|\overline{P\ell}|=1$. This tests a different condition from $|K|\le B^2$. For the current outer knot $r^2=.9075$, the analytic coefficient bounds give a conflict with this exact-isometry condition. Its separate proof and scope are recorded by the global continuation; no inference from a $C^0$ Gram tolerance to curvature is made here.

Consequently the next numerical input search retains the actual complete world but admits a new target. For fixed $q$ it uses $j=1/h>0$:
$$
K_g=jK_q-q^2v_0j_x,\qquad
v_0=1-{2xq_x\over q},\qquad x=r^2.
$$
The curvature and positive-latitude mean bounds are affine inequalities in $j$. The full-circle two-by-two Gram bounds can also be converted into intervals for $j$. These gates must be imposed before paying further expensive physical directions. A changed target will be recorded as a new input; it is not refinement of the present fixed metric. The complete exact carrier, its true donor transfer and the required fixed-target refinement remain open.

## Exact return identities and timings

- Trigger: 9b1b2c26c62c98a409a4b8be2d2951d389074195.
- Source blob: 000f08056153fcc74314a338094f5977b264d0d2; source SHA256 3bb4f8ffea04a63c85a4df2f8fd14f57bcc631565f28797d3917411dd66e55ca.
- Configuration blob: b58b94926a8b15d38699ed983204422c951f763b; SHA256 4ebb2f0340bf1e083d63502ea7b9aad7e1636641383a9ae5f8965aa20a37b0a1.
- Workflow blob: b10a7ce1f4206336e9dc69b55f18ac0b6a213d74.
- Final state complete-smaller-core-position-on-the-frozen-independent-lapse.npz: 4647 bytes; SHA256 f566f6b7844a3898eb32414292a0eacb24f3ca685f9e7bbaadcf8faa333b446f.
- Held grid 0 fixed-lapse-complete-smaller-core-layout-0.npz: 2697069 bytes; SHA256 cc54d6bfe301ed8d4cab95e399468d92014054a5279c4e4a7fd701a8e58f0920.
- Held grid 1 fixed-lapse-complete-smaller-core-layout-1.npz: 4997581 bytes; SHA256 93b3f579ddce91a4b5c5acd52296f3f327ce8759a85e9a4a5f85981e61ae6f62.
- Summary: 349397 bytes; SHA256 83b45b7f458264c2728669d7336ba11864625b91fefd68180df764c1561cb7fe.
- Artifact 15818327187: 7974329 bytes; SHA256 330a936f7ce065c01246a7c64550aaad5cfbc3b949e515abb046c6c7eb27d66f.
- Actual outer time 383324173213 ns **includes** inner science time 382864772812 ns.

The root independently read the official final receipt, all ten accepted steps, the complete held measurements and the artifact metadata. No continuous curvature bound, entire normal-tube certificate or completion claim follows from this run.
