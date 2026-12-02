# Three accepted same-53d collar steps with signed principal-curvature constraints

The incoming physical field is the [fifth 0a81 correction](2026-12-02-2f975-fixed-five-guarded-gram-steps.md).
The two positive-curvature latitude tests stay at exactly the same material
coordinate, and the immutable complete metric is 53d. The search adds a compact
256-span, degree-13 XYZ correction to the saved 512-span parent, with 1,036
free physical controls. It uses the previous full six-grid joint objective.
For an actual metric-normalized principal direction $(p,q)$ put $U_d=pV+qU$,
$T=p^2X_{xx}+2pqX_{xu}+q^2X_{uu}$ and $N=-V\times U$, $n=N/|N|$.
Differentiating the signed Rayleigh quotient at its stationary direction gives
$$
 \delta k=\frac{\delta N\cdot(T-kn)}{|N|}
   +n\cdot\delta T-2k\,U_d\cdot(p\delta V+q\delta U).
$$
Both curvature signs above the grid threshold contribute sparse half-spaces
to the same normal-metric projection as the two band constraints. The linear
curvature target is 2.694 and actual accepted positions must satisfy the original
2.700 nonlinear grid ceiling. The number of retained curvature inequalities
is finite, and the actual band positivity and the six nonlinear observations
are recomputed after each proposed step.

| Accepted step | Six-grid peak (ppm) | Maximum sampled curvature | Curvature inequalities | Field SHA-256 |
|---:|---:|---:|---:|---|
| 1 | 3570.32555146 | 2.659380319 | 1145 | `c0f92d24c9bdffec0bc907f249522f5984820593b35f9f19ff5c37ba5700d5cb` |
| 2 | 3559.65071214 | 2.659351122 | 1245 | `a5c26175eaecbcb8dc98fb6460f8381bc70c5d43bbd56600de0239e91e1bebac` |
| 3 | 3549.00784331 | 2.659321359 | 1231 | `37120c53be85cfff6e7d3aa39a2c60e73c139d7c60e3ec479c2904e0fdbb110a` |

The joint peak falls from 3953.27109895 to 3549.00784331 ppm. The next iteration
does not find an accepted step. The fifth inherited grid's remaining maximum is
on flat chart 1 near $x=.53721$, $u=.02454$. Physical size and the full normal
tube of the final family are still unverified. All actual equatorial label
coordinates and their absolute displacement lower bound .19600892910 persist.

The literal final field was separately enclosed on both complete $v=3/10$
latitudes, including every angle and phase, by the directed consumer with
8192 arclength panels and 12,288 full angles. The strict lower bounds for
the signed meridional coefficient and determinant, rounded down, are

- Chart 4 gives $L>0.001127735073$ and determinant $>0.00000077878690$.

- Chart 1 gives $L>0.000723975139$ and determinant $>0.00000012903709$.

These directed bounds certify the two surviving positive definite forms.
They do not control all meridian radii.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -u scripts/2026-12-02-2f975-fixed-signed-curvature-gram.py \
  axial-fit/step-5.npz R435/positions/waist-design.npz curv256-sparse \
  --steps 18 --spans 256 --degree 13 --curvature 2.694
python -u scripts/2026-12-02-2f975-fixed-directed-flat-ring.py \
  curv256-sparse/step-3.npz R435/positions/waist-design.npz 3712-ring.json \
  --arc 8192 --n 12288
```

Final archive `138bc057d734a6f0ab898dcbcabd83211ec1e5431f1651a3d479aa6add4679cb`, search producer `11ee81add1aef7844e50144c5359779df8e31f22552935c391ee3531631f448e`,
stdout `40df648a5df0e9559d5da257c5d0f00f18e61e4a78f60ed736bb6acf174fc01f`,
and directed receipt `ebc3324895fb87f87279addc783ace2fae2cb04e03dd26917685c93ddfc64fe7`.
