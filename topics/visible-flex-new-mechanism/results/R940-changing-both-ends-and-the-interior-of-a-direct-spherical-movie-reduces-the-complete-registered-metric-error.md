# Changing both ends and the interior of a direct spherical movie reduces the complete registered metric error

The independent seventeen-clock maximum absolute log eigenvalue fell from **1.9045264158 to 0.7541673554** in twelve accepted changes. Both physical endpoints, the physical interior and the material correspondence changed. The original forty-two-section movie had a registration-independent obstruction already at its pair of endpoints. This construction starts directly at its own initial sphere and does not traverse that pair.

## Definition on the complete time interval

The input consists of three 49-entry coefficient vectors for the reciprocal radial function in the saved spherical polynomial basis (degrees zero through six). At time \(t\) use
\[
 c(t)=(1-t)c_A+t c_B+4t(1-t)c_M,\qquad x_t(n)=n/u_{c(t)}(n).
\]
Write \(A,M\) for the area and integral of the outward mean curvature of this raw section; the mean curvature is half the sum of the signed principal curvatures. Starting from the reference raw values \(A_*,M_*\) and the inherited constant \(d_*\), use
\[
 s=\sqrt{(M_*^2-4\pi A_*)/(M^2-4\pi A)},\qquad
 d=d_*+(M_*-sM)/(4\pi),\qquad X_t=s x_t+dN_t.
\]
Where the raw surface is a regular sphere, the discriminant ratio is positive and this normal parallel is regular without crossing a focal value, the Steiner identities give exactly \(M(X_t)=M_*+4\pi d_*\) and \(A(X_t)=A_*+2d_*M_*+4\pi d_*^2\). These identities specify the mathematical section using exact integrals. The optimizer evaluates the two raw integrals by angular quadrature. The angle field used in the fit is the normalized saved degree-eight vector harmonic field, with endpoint term proportional to \(t\) and middle term proportional to \(4t(1-t)\) added to the saved rotating seed. All positions, scales, normals, material maps and the induced initial comparison tensor are recomputed when a coefficient changes.

A search among nineteen rigid presentations selected the initial connecting movie. The first derivative check exposed a wrong tuple index for the generalized eigenvectors; it stopped before a physical update. The corrected run restored the selected seed. In the corrected initial Jacobian, two centered checks of simultaneous perturbations of both ends, the middle and both material fields differed from the full log-spectrum derivative by less than \(1.7\cdot10^{-6}\) on the tested directions.

## Actual twelve-step movie

| Quantity | Seed | Twelfth accepted movie |
|---|---:|---:|
| Five-clock maximum absolute log eigenvalue on the working rays | 1.8338160744 | 0.6258385194 |
| Seventeen-clock maximum on the independent angular grid | 1.9045264158 | 0.7541673554 |
| Physical initial diameter, numerical pair search | 8.0716195503 | 7.5208591714 |
| Smallest tested focal/support budget on the independent time and angular grid | 0.6705654252 | 0.7794130393 |
| Minimum sampled material Jacobian numerator on that grid | 0.0307050001 | 0.0349480886 |
| Same-endpoint signed displacements on the independent rays, proper / improper | 2.4324203265 / 3.0626086854 | 2.2596909663 / 2.9961013770 |

The final five working peaks in chronological order are \(0,.57374022,.58744895,.60057687,.62583852\). The proper endpoint displacement on the working rays was 2.2517276671, below the nominal numerical budget \(.3D_0=2.2562577514\). The independent signed witness exceeded that budget. A proof must use rigorous upper diameter and lower displacement at the same actual endpoint. The two grids also give different focal budgets. The seventeen-clock table gives finite numerical diagnostics, including the values between the five working clocks. Continuous-time reach and the full metric require uniform estimates.

## Reproduction

Use [the direct physical and material solver](../scripts/r940_change_both_physical_spheres_and_the_interior_of_their_direct_two_integral_movie_against_one_fixed_reference.py) and its saved input. The [twelve-step run](https://github.com/Rogerhu12/math-research-public/actions/runs/48867164560) produced `changed-both-ends-and-the-actual-direct-spherical-movie`, artifact `16565748615`, ZIP SHA-256 `56dee4afb420daf6e654301e2c2fd7a67c112d205fef16a7eb128edd8cb1d9e6`. Its member `both-physical-ends-interior-and-the-complete-material-path.npz` contains all thirteen states, both angular corrections, the rotation, the true initial, terminal and middle raw vectors, and the independent prices. The old thirty-two-step endpoint and its different focal obstruction are recorded [separately](R940-the-material-isotopy-and-the-two-signed-displacements-persist-after-a-true-change-of-the-two-integral-sphere.md).
