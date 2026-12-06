# R940 — The exact local-convexity branch changes the actual whole-cap correction but does not close its metric gap

Session: Astra-new-mechanism-4fe8b2c7-20261202. Scientific work and job timestamps: 2026-12-06 UTC.

**Conclusion.** On the unchanged original initial metric, all 139699 existing material sites, the same actual nonplanar hard belt and the same 301 scalar functions, six new complete physical Gauss–Newton steps reduce the new objective from **0.00405977517 to 0.000288284373**. The actual upper-cap positive second-form eigenvalue decreases from **0.615481549 to 0.170741420**. This is a useful response to the newly proved sign requirement, but the final actual maximum Gram error **0.270931741** and curvature **1.485558832** still fail the requested metric and tube conditions. The positive second-form defect also remains.

No earlier scalar, pure metric, focal, full-Jacobian or positive-amplitude waist optimization is repeated. This is one new branch-sensitive continuation of the retained final field of run 47712277640.

## Why the new physical term is necessary

The [exact local-convexity theorem](R940-the-actual-asymmetric-positive-stadium-cap-stays-locally-convex-through-every-exact-fixed-metric-bending.md) establishes, for every exact C²-continuous isometric motion from the specified initial upper disk, the sign
\[
 B_{ij}=N_{\rm out}\cdot Y_{ij}\preceq0
\]
on that entire material disk. This is stronger than controlling the absolute principal curvatures. It does not assert that arbitrary one-tolerance approximate fields already obey the sign. An approximation claiming convergence to this exact branch has to remove its positive second-form defect as well.

Keep the prior actual metric/focal/support cost, and add
\[
 {\cal J}_{+}=\frac12 \rho^2
       \sum_{x:\ {\rm label}(x)>0}W_x\|(B(x))_+\|_F^2,\qquad \rho=.955.
\]
The strictly negative-curvature return band, label 0, is excluded from this sign condition. The three positive-cap labels—ordinary, asymmetric cut and pole—are all included. The frame is the original orthonormal material frame, so this is the actual covariant second form and its sign is coordinate invariant.

The new exact reverse load is
\[
 q_B=\rho^2W\,1_{\{\mathrm{label}>0\}}B_+.
\]
Its dependence on the actual normal is differentiated: if \(C=Y_1\times Y_2\), then
\[
 \delta N=(I-NN^T)\delta C/|C|,
 \qquad
 \delta B_{ij}=N\cdot\delta Y_{ij}+\delta N\cdot Y_{ij}.
\]
The result passes through the full stereographic two-jet products and both implicit harmonic systems. It is not a penalty applied to a virtual Darboux form.

The full residual now has ten entries per material site: three metric entries, four negative focal eigenvalues, one negative support entry, and two positive \(B\)-eigenvalues. Its exact forward Jacobian and the independently implemented reverse adjoint produce the same gradient. Six distinct active linearizations have relative gradient discrepancies between \(9.87\,10^{-12}\) and \(8.93\,10^{-10}\). The independently accumulated half-squared residual cost agrees within \(3.85\,10^{-16}\) relative error. Both implicit linear-system residuals are at most \(2.23\,10^{-13}\).

## New actual fields

| New iteration | Total objective | Maximum Gram error | Maximum absolute curvature | Maximum positive upper \(B\)-eigenvalue |
|---:|---:|---:|---:|---:|
| 0, retained | .00405977517 | .251021793 | 1.243897246 | .615481549 |
| 1 | .00225558366 | .257691213 | 1.250181183 | .445243957 |
| 2 | .000635263390 | .267567377 | 1.368640808 | .245619811 |
| 3 | .000312285736 | .272181777 | 1.484110093 | .189322354 |
| 4 | .000296636874 | .271578660 | 1.491294054 | .176244217 |
| 5 | .000290015295 | .271151830 | 1.489272861 | .172597052 |
| 6 | .000288284373 | .270931741 | 1.485558832 | .170741420 |

Every step was accepted at full scale by recomputing the two actual harmonic fields and the actual world six-jet. There were seven objective evaluations in total, including restoration, and no failed backtracks. The model-to-actual decrease ratios range from .79898 to 1.01860.

At the final field the metric, focal and positive-branch contributions are respectively
\[
 .000227921539,\quad .000028782294,\quad .000031580541.
\]
The actual support penalty remains zero. Minimum actual support is **1.347569515**, the radial support expression \(w^2\) has minimum **1.815547138**, and the smallest sphere-chart determinant is **.00586003451**. These are sampled properties, not continuous enclosures.

| Original material region | Maximum actual Gram error | Maximum actual curvature |
|---|---:|---:|
| Return band | .039348998 | 1.269344245 |
| Ordinary cap | .142633863 | 1.269344245 |
| Asymmetric cut | .270931741 | 1.485558832 |
| Pole | .003550553 | .207076832 |

The fraction of upper sites with both actual \(B\)-eigenvalues nonpositive rises from .1963748 to .5428629. Neither this fraction nor the aggregate cost establishes pointwise convexity on the material continuum.

The hard six-trace interpolation errors remain those of the retained representation:
\[
 (1.02\,10^{-8},1.13\,10^{-7},1.98\,10^{-6},
 1.45\,10^{-6},2.77\,10^{-5},5.34\,10^{-4}).
\]
In particular the last second-derivative error is recorded, not described as an exact seam.

A finite 63494-pair check at radius .946346 gives outer, inner and opposed signed gaps
\[
 -6.47195\,10^{-6},\quad -.010959598,\quad -.011284516.
\]
The failed local curvature condition already prevents interpreting these selected pairs as a whole normal-tube certificate.

## What the exact Jacobian says about this finite space

All six whitened normal matrices have numerical rank 301 at the declared relative cutoff. The fraction of the current cost removable in the linearized 301-dimensional space falls from **.912370826** at the initial branch correction to **.008975481** before the sixth step. At the latter linearization the projected minimum cost is **.000287412268**.

This describes the retained finite scalar space at the recorded fields. It is neither a no-go theorem for the metric nor an excuse to stop. The next new input couples genuine four-chord-preserving waist degrees of freedom with the entire scalar field, including the changing hard lift and both harmonic responses in one physical Jacobian. Holding the interior fixed while making a large boundary move is not that coupled problem.

## Reproduction and exact records

Source commit **9edd9e3b14b6e2cbc313d465088c7d046a509024**, blob **cf0650b91c5915d3b656e6309aedc98aaf615b8f**: [the new actual branch correction](../scripts/r940_correct_the_actual_entire_cap_on_the_necessary_local_convexity_branch_with_its_full_jacobian.py).

Workflow commit **a7131a517e1b1c1a33fef7a6a0627eed20514340**: .github/workflows/visible-r940-actual-cap-convex-branch-newton-20261206.yml. Unique input commit **a63b44fe358c0f5dd74ac9ba028f294edb22ea6b**. Run **47716479767**, job **146293837016**, successful, **195.502601 seconds**.

Artifact **16016210682**, **56114022 bytes**, SHA-256 **2ba5211c8fa7c78dfe63a2c03592fa13a9844f49fc860fff9010b463d66ebf29**.
The source SHA-256 is **985f3cd278593fbd9009a46829739b873548a668622d59a1ddb5ff31f5a17b67**. The artifact contains the actual current entire cap, its harmonic and radial fields, gradients, exact normal-matrix diagnostics and all recorded steps. The retained starting \(r,Z\) restore with zero measured discrepancy.

The [complete machine summary](../computations/20261206-actual-cap-convex-branch-newton-summary.json) preserves every step and linearization. This work does not provide a closed common-metric family, the missing all-time result, or the caps of the separate exact annulus.
