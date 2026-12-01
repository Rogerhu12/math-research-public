# The cc15 period trial as a new fixed-metric input

The original six-positive-time period trial used the closed six-chart R434 position field. It reduced the discretized period objective from `4.9196197877073984e-12` to `7.10917151979506e-17`. Its five paired-Gram observations ranged from 902.421 to 923.529 ppm. It failed the original discovery ceiling of 200 ppm. All five sampled curvature, material, and normal-pose checks passed, as did the 2,373 retained physical rays. Their smallest margin was 0.0005868268261712399. The native position and the two original time-endpoint first forms remain part of that record. [Original trial and five-grid evidence](2026-12-01-3f95-multiphase-period-actual-terminal.md)

The new fixed target is the full first form of this trial's own initial position, in the six original material charts, with all four physical marks. It is held constant over the full time interval from zero to $\pi/3$. The basis uses relative angle $u-h$ and world rotation $R_h$ at rate one, with the original material labels. Later coefficient changes have to be measured against this one initial metric. Its digest and physical digest are emitted after the actual archive and original source closure have been verified locally.

| Bound input | SHA-256 |
|---|---|
| R434 native position controls | `c493afb3920915cf8ac12add0f7f004e9ab83b4c46a8fe5242f454341a8cba78` |
| Discovery reference controls | `53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d` |
| Period parent controls | `ef48d964f823a5ab22e252dae91a61c5276d323ba16087e64e5c46e45ef05922` |
| Full scale-one period direction | `829dadf427a98b686845f0f856f0ba283274c641717a5cdc6f79fbd268042c6f` |
| New input controls | `cc15b6f994ac04dff33669dd4b37aa593c59e9992e564e23ed704943477455eb` |
| Original compressed candidate archive | `feb2d04eef7179b06e0079f9535a17130946449f160903540a41beeb0ced17e1` |

## Reproduce the input

Use the original registered source closure and numerical environment, with the R434 package's `positions/direct128.npz` and `positions/waist-design.npz`. The original period solve used `3f95_root_marked_period_multiphase_newton.py` (SHA-256 `a37e5193bccc0779c00e908bbbbc7e6a64775a5499a208f5863222e41bdb7654`). If the preserved file is present, read it directly. Replaying the original numerical direction is necessary only if its archive is absent. Set `S` to the local script directory, `ROOT434` to the original R434 package, `WORK` to the output directory, and `EF48`, `DELTA`, and `CC15` to the parent, direction, and candidate NPZ paths. The preserved multiphase outputs were written under the local `root-period-adjoint/multiphase-ef48-q3*` family of paths. Select the candidate by the full archive hash above and check the direction by its actual `direction` tensor.

```bash
NATIVE="$ROOT434/positions/direct128.npz"
OLDREF="$ROOT434/positions/waist-design.npz"
BASE="$S/3f95_root_c493_complete_family.py"
FREEZE="$S/3f95_r262_frozen_discovery_family.py"
NEW="$S/3f95_r262_cc15_frozen_period_input.py"
mkdir -p "$WORK"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1

# Optional recomputation of the original period step.
python "$S/3f95_root_marked_period_multiphase_newton.py" \
  --factory "$FREEZE" --inputs "$BASE" "$EF48" "$OLDREF" "$NATIVE" "$NATIVE" "$OLDREF" \
  --radial 8 --angles 24 --degree 3 --quadrature 5 --time-nodes 5 --endpoint-weight .2 \
  --directions 1 --fd-step .00001 --checkpoint "$WORK/period-potential-cache" \
  --save "$DELTA" --coefficient-archive "$EF48" --candidate-out "$CC15"

python "$NEW" --native-factory "$BASE" --candidate "$CC15" \
  --native-parent "$NATIVE" --old-reference "$OLDREF" --out "$WORK/inspect" \
  --period-parent "$EF48" --period-direction "$DELTA"
```

The independent input wrapper is `scripts/3f95_r262_cc15_frozen_period_input.py` at commit `11bc59d54592801fc4f44c6c39485d9a673461b1`. It checks the archive, the 3,168 physical controls, their (24,5,3) basis, the angular registration, and both recorded source hashes. The optional replay recomputes the little-endian binary64 digest of $c_{\rm parent}+d=c_{\rm trial}$. The frozen family forms the initial tensor using the finite exact dyadic expansion of $\sum_l(-1)^l c_l$, then restores the complete native position and all its first and second derivatives. The inspection command compares all three independent Gram entries at 72 initial material points and evaluates 216 later material samples. The current record supplies the command and input definition. Its inspection output and new metric digest still require execution on the original archive.

## Fixed-target search

Pass the new archive as **both** registered archive arguments. Pass the original reference once in the native factory inputs, so the old physical basis can be rebuilt. Select rate one. The following commands use the actual physical target returned by `NEW` and the full time/space Jacobian of the moving field against that fixed target.

```bash
solver="$S/3f95_r262_corotating_registered.py"
fixed=(--parent "$CC15" --reference "$CC15" --family-factory "$NEW"
       --family-inputs "$BASE" "$CC15" "$NATIVE" "$OLDREF"
       --basis-rotation-rate 1 --compact-edge --normal-pose
       --material-witness triangle --material-floor .1848 --material-headroom .00003
       --diameter-search 3.694 --curvature-search 2.704)
python "$solver" "${fixed[@]}" --physical-fixture --out "$WORK/physical-fixture"
python "$solver" "${fixed[@]}" --spans 12 --modes 3 --time-degree 2 \
  --radial 7 --angles 67 --phases 3 --steps 6 --out "$WORK/fixed12"
python "$solver" "${fixed[@]}" --spans 24 --modes 5 --time-degree 3 \
  --radial 12 --angles 80 --phases 5 --steps 6 \
  --warm "$WORK/fixed12/field.npz" --out "$WORK/fixed24"
python "$solver" "${fixed[@]}" --spans 48 --modes 9 --time-degree 5 \
  --radial 18 --angles 92 --phases 7 --steps 6 \
  --warm "$WORK/fixed24/field.npz" --out "$WORK/fixed48"
```

These are three new XYZ correction spaces of 756, 3,168, and 16,416 unknowns. The unmodified trial is the common physical parent. Each stage must report the same measured fixed-metric digest. Coorientation can be evaluated separately using the curvature and connection of this initial metric. The original 960,744 sample observations and the 2,373 retained material rays describe the period trial in the old comparison. Each new field requires fresh checks at those material labels. Full positivity of the new reference, continuous fixed-Gram bounds, normal-tube and size bounds, material displacement, image noncongruence, and convergence under further refinement remain to be established for this branch. No fixed-target optimization step is claimed here.
