# A returned constant-torsion orbit, its closure obstruction, and the next physical continuations

**Status: floating numerical evidence, except for the separately proved Codazzi flux identity.** Session Astra-new-mechanism-4fe8b2c7-20261202.

## Actual orbit scan

The scientific source is `scripts/torsion_binormal_closed_orbit_scan.py`; the first parameter file is `computations/run-torsion-closed-orbit-scan-20261202.json` at checkout `5928848428e6c8e36a3f4c6a794d6de60e1595c1`. Run [46849095254](https://github.com/Rogerhu12/math-research-public/actions/runs/46849095254), job 143348842312, returned after **3528344546 ns** in the numerical main call. It checked 8192 Sobol triples and the two reference triples, retained 6930 real closed branches, and refined 32 inputs. The numerical summary is 12236 bytes with SHA-256 `2e0de863e9b641c3d7b03ddd4d526e1ec938d06da2b110e5ddc4c4b12407f017`; temporary artifact 15586559743 is a 3930-byte ZIP with SHA-256 `d26dd7ded1ea3fe631f34fe82dc7f47ca638e361dc1cb8e241484c59a87f60bb`. The unsuccessful first run 46848651102/job143347326623 reached the final JSON serialization and failed on a NumPy integer. Its exclusive scientific time was not emitted and is **unknown**, not zero; the recovery's time does not replace that cost.

One refined input passed both requested *floating sample* ratios:
$$
(c,p,q)=(0.6689368993043899,-0.8111401181668043,0.1759909000247717).
$$
Its actual closure equation gives $\cos\beta=0.8320852322421853$ and $\sin\beta=0.5546477857924508$. The curve is reconstructed by integrating $B\times B'$ with its nonconstant speed and using true arclength labels. The closure residual is approximately $1.5\cdot10^{-15}$; no endpoint drift is removed to conceal a nonzero closure.

| Quantity | Returned value |
|---|---:|
| Actual orbit length | 6.991055096269759 |
| Finite-band halfwidth | .015 |
| Diameter sample on centerline | 2.7178116475048952 |
| Diameter with arclength/width padding | 2.769658694680738 |
| Equal-arclength material chord lower witness | .8321931399268887 |
| Witness / padded diameter | .3004677585455404 |
| Maximum sampled centerline curvature | 3.122408603725445 |
| Maximum sampled centerline surface principal curvature | 3.4152158638964307 |
| Minimum sampled normal radius on five width layers | .29330329670075406 |
| Minimum of sampled centerline local and finite-band normal radius, / diameter | .10571961835345853 |

The four labels are the arclength fractions $1/4,3/4,0,1/2$, and the selected material phase is $3/4$. Their actual parameter values are $\pi/2,3\pi/2,0,\pi$. A common Euclidean alignment, including reflection, cannot change their chord-length difference; half that difference is the stated material witness. The width layers include boundary conormals in the sampled normal cone. None of these floating numbers is a continuous normal-tube lower certificate. The local principal value in the table is at the centerline; finite-width global coverage is still required.

The $c=1/2,p=q=0$ explicit reference has material ratio .35769045 but local radius ratio .04480296. The nearly circular $c=2-\sqrt3,p=q=0$ reference has local radius ratio .14393238 but material ratio .06964200. The three-parameter change has therefore materially improved the joint screen. It has not supplied a transverse closure.

The exact local metric of $X(s,u)=\gamma(s)+uB(s)$ is $du^2+(1+u^2)ds^2$. Arclength phase shifts are exact material isometries of this band, with the same image. A complete solution still requires a closed connected carrier, an independent positive image change, the true full diameter, and all-time global reach. In particular, this band cannot be counted as a solution of the topic.

## The full closure condition that cannot be skipped

The separate [Codazzi flux proof](../results/R935-Codazzi-flux-and-transverse-closing-of-constant-torsion-binormal-ribbons.md) applies to $C^2$ embeddings. With the same primitive longitudinal generator and a coherently oriented normal, $J=\int a\,\mathrm{II}_{su}\,ds$ is constant and equals $-L$ on this band. Any smooth pole, separating orbit, or full axial collar has zero flux. Thus this circle-action closure strategy must find a genuine transverse torus period; adding ordinary spherical caps cannot work. The proof does not assert that the torus period exists.

## Two other computations now use physical continuation

The fifth-work successor `scripts/r935_ode_radial_jets_for_the_two_pole_fifth_work.py` comes from agent commit `a64716739376b488b9d9961ea48d7dc966439f69`. It reconstructs the first and second fields' radial jets using their actual equations, retains the genuine bordered residual in the third field, accumulates cofactors in extended precision, and independently differentiates its stored positions for all three Gram coefficients. The runner `scripts/r935_continue_the_received_fifth_roots_with_ode_jets.py` starts from the two actual selected states of run46844926257, keeping their original four-dimensional affine profile slice. It improves the same discrete spectral eigenvalues by an extended-precision DCT Rayleigh quotient, reporting the dense eigenvalue discrepancy and spectral residual. The potential and eigenvectors remain double precision; this is not a continuous spectral certificate. After a local correction on 384/8/256, it keeps all nine profile coefficients, $x$, $q$ fixed on 576/9/384 and 768/10/512. Parameters and official-input hashes are in `computations/run-r935-ode-fifth-refinement-20261202.json`.

The independent cap source `scripts/r938_cartesian_cauchy_on_the_original_released_oval_ring.py` comes from commit `fb78a34b6b0d0b87d45047439bf354db16d321dd`. It evolves actual Cartesian positions and unit meridian velocities from the genuinely arclength-labelled oval. The same original ring metric determines the normal acceleration, rather than an area-only or pole-height fit. Parameters `computations/run-r938-cartesian-cauchy-ring-20261202.json` prescribe the circle consistency test and four noncircular phases on four simultaneous angular/radial refinements. The actual normal-curvature denominator, Gram components, principal curvatures and ordered normal-chord samples are reported up to the last accepted position. This is not a cap closure or a time-uniform tube certificate.
