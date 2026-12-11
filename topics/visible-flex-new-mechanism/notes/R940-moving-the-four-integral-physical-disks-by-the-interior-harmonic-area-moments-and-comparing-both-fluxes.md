# Moving the whole physical disk by its harmonic interior area distribution

**Numerical evidence.** This computation uses the [registered disk moments](../results/R940-two-harmonic-disks-and-their-area-moments-characterize-a-whole-sphere-with-the-registered-circle-action.md), [mixed energy comparison](../results/R940-harmonic-coordinate-area-moments-test-the-complete-disk-including-its-conformal-scale.md) and [quadratic flux bound](../results/R940-a-quadratic-harmonic-moment-error-bound-from-two-explicit-flux-residuals-on-the-physical-sphere.md) with the four physical correction columns, keeping all four targets fixed. The input is the first accepted field of the [local spline solve](./R940-the-common-log-density-on-actual-corrected-disks-and-the-first-minimized-boundary-matrix-motion.md#a-conforming-spline-space-and-the-full-two-clock-pairing). The first attempted run 48764997117 computed the input tests but failed while printing a duplicated log argument. The [corrected calculation](https://github.com/Rogerhu12/math-research-public/blob/12a98a70a186384be80f7353238af5b98fc218cb/topics/visible-flex-new-mechanism/scripts/r940_change_the_physical_support_with_the_minimized_boundary_energy_matrices_and_all_four_constraints.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/12a98a70a186384be80f7353238af5b98fc218cb/topics/visible-flex-new-mechanism/computations/20261211-moving-the-physical-support-by-the-optimized-odd-traces.json) in run 48765270884 uses separate keys for the log event and evaluation sample.

## Tests and physical controls

Each disk has two Galerkin coordinate functions with the true physical traces $\cos S,\sin S$. For even $m$, $n=m+2j$, use the polynomials
$$
 \sqrt{(1+[m>0])(n+1)}\,\operatorname{Re}(z^m)P_j^{(0,m)}(2|z|^2-1),
$$
where $P_j^{(0,m)}$ is Jacobi. The two mirrors suppress the odd angular numbers and the sine tests in physical axes. Normalize by physical area. For $m>0$ the target is zero. For $m=0$ eliminate the common value by subtracting the across-time mean, including this projection in the derivative. The energy residual also contains both minimized boundary matrices minus the identity, upper triangles with off-diagonal factor $\sqrt 2$. The prescribed arclength lift remains fixed while the actual support varies. The adjoint at the initial clock gave relative directional errors $4.48\,10^{-8}$ for the moment block and $2.65\,10^{-8}$ for the combined block at step $3\,10^{-7}$ or less.

The first 23 steps used three clocks, degree eight and four odd traces, the next 35 steps five clocks, degree ten and six traces. For each physical step the area, total mean curvature and two true mirror lengths were restored. Before checking on independent clocks the correction coefficients were recentered in the time spline space, preserving the physical shapes exactly up to floating point. The remaining maximum magnitude after subtracting the projection was zero at the first stage and .00019324 at the second. Both independent four-root solves returned with integral errors below $3.38\,10^{-13}$ and minimum correction singular value above .6336.

## Independent results

The first test rule uses order 8 on each radial knot interval and 39 angular cells per quadrant, the second order 11 on each radial knot interval and 51 angular cells. Both use the same radial extension space. The separate checks include degree twelve and seven odd traces. The maximum radial deviation depends on the clocks used to define its mean.

| field | rule | clocks | max angular moment | max radial deviation | max $E/(2\pi)-1$ | least Ritz energy |
|---|---|---:|---:|---:|---:|---:|
| input | first | 5 | .0305234842 | .00578845 | .00016351925 | .99587005 |
| input | second | 3 | .0305234842 | .00552547 | .00016351918 | .99587004 |
| after 23 | first | 9 | .0294188410 | .00528286 | .00016910623 | .99584693 |
| after 58 | first | 9 | .0178667518 | .00233023 | .00036112985 | .99245648 |
| after 58 | second | 3 | .0178667522 | .00231622 | .00036112959 | .99245648 |

The largest off-radial component remains $(m,n)=(2,8)$ at time zero. The energy discrepancy worsened. The independent time grids of 17 and 33 clocks returned largest focal ratios 1.071992 and 1.072171 and nesting ratios 1.025565 and 1.039460. The final initial radius is 1.48182261. Neither physical return passes the complete tube test.

## Actual unnormalized second moment

For $\operatorname{Re}z^2$ the two mirror symmetries make the physical mixed integral vanish. Multiply the signed physical moment by $\cos(\pi t)$ in the marked chart. The load primitive uses integration of the cell Gauss interpolant from each node to the pole. Each dual scalar uses the opposite mirror parity, zero value at the pole and free boundary at the waist. The Poincaré estimate is evaluated by integrating the area weight from each radial node to the pole first, reversing the two integrals. The quadrature values below include the signed adjoint correction.

| field, second rule | clock | marked moment | primal flux error | adjoint flux error | quadratic allowance |
|---|---:|---:|---:|---:|---:|
| input | 0 | .02708741 | .03458876 | .02881263 | .00488477 |
| input | 1 | −.05844761 | .03951395 | .03298043 | .00926922 |
| after 58 | 0 | .02461595 | .04605116 | .03613760 | .00882642 |
| after 58 | 1 | −.03288005 | .06638764 | .05114761 | .01935610 |

After subtracting the two allowances and optimizing over orders of the tested clock pairs, the numerical tolerance estimate changed from .00082915 to .00033580. Agreement between angular refinements does not control radial extension error. The sizable dual discrepancies and the worsening energy spectrum motivate new radial trial spaces, more physical time checks and simultaneous energy and mass weighting. No directed interval estimate or certified impossibility for either physical return is asserted.

Archive 16512592330 SHA-256 65635198bd9f87bb32b3b83f753d5a8fba2eb9d42b1e773df78795195b906723, `moment-support-0.npz` and `moment-support-1.npz` SHA-256 3bd38d9a3aa6da6597a37a9d2d4192aad6707a35428581d0433088022c23752f and 6dc24d245aa282062f3f2c1caf43944ebbaa8b57975bbcbdd531eb4841ecd61d.