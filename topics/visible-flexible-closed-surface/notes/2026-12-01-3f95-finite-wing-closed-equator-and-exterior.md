# Closing the finite Cauchy wings across the inner equator

Both complete fields use the R447 fixed metric b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db on six material charts. The annulus reaches v=.82 on both halves. Its first .0025 uses the exact moving-frame R449 rim, Hermite-smoothly switched to the R455 finite Cartesian field. All points from .0025 to .82 coincide up to rigid motion with the certified field in R455. The exterior is the built-in 13b physical input.

On the upper annulus mirror the actual position about the plane z=H and translate its cut centroid vertically to the height of the original surface of revolution. Reflect this whole sheet about z=0 for the lower half. At the cut form the Fourier coefficients of the displacement from the revolution and its derivatives in true signed meridian arclength. For each angular coefficient join the two complete sets of boundary data by a common quintic, then add the revolution. Its angular and mixed derivatives are derivatives of that same position. Outside the two cuts the pose tapers to zero with two derivatives before reaching the outer equator.

| Physical field | independent observation | maximum relative Gram | maximum absolute curvature | minimum chosen branch margin |
|---|---:|---:|---:|---:|
| `acae9177db34a89e2033679737148d5fd0401499278d37bd0e6366a0349082d6` | 41 radial grid parameter, 83 angles, 9 phases | 0.048294152404729 | 2.7162749535371 | -0.11074494895505 |
| `34a5ca2ba6a901af480e43e42177f104dc50368b3eae2945c28a4093f061952b` | 53 radial grid parameter, 103 angles, 13 phases | 0.033211995814055 | 2.7516526123475 | -0.119929482233 |

The second row uses archive `e06b18cff2eeffb98efa2501963c3e0e8dea5ac212ef9d4351f06990544ef684`. The full coupled meridian, Fourier and Cartesian band solver accepted 30 exterior changes over five fitting phases in a 12-span, 5-mode position space. Each endpoint had its six actual material labels constrained. Their final material displacement estimate was 0.19909736389257. The two reported observation grids differ. Each child was evaluated from its own archived coordinates on its stated independent grid. The largest Gram term for the second field occurs on chart 0 at x=0.63461538461538, u=1.6630920488314, h=0.61086523819802. Its curvature and branch margin still exceed their respective search deficits. The complete reach and Gram targets remain open.

At all six seams the largest position discrepancy was 2.2204e-16 and the largest arclength first- or mixed/second-derivative discrepancy was 1.5103e-14. Centered finite differences of the position and first derivatives differed from reported jets by at most 2.1574e-08. The two physical definitions agree on the retained wings and the central return.

Run with one OpenBLAS and OpenMP thread. Produce the R455 world and moving-frame archives first.

```sh
python 3f95_strong_waist_finite_wing_closed_return.py wing-256.npz foot-256.npz --grid 41 83 9
python 3f95_strong_waist_finite_wing_return_fit.py wing-256.npz foot-256.npz exterior.npz --spans 12 --modes 5 --steps 6 --phases 5
```
