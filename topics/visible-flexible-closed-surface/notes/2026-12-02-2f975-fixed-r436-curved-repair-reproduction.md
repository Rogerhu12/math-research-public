# Reproducing the R436 curved-branch repair, two-circle certificate, and global embedding transfer

Use the archive R436-compatible-waist-e8c98584.zip and its three designated position files.
The numerical search acts on the original trimmed 256-span, 75-angular-order overlay, not on the
untrimmed R435 field. The two new supports leave the entire original exact rotational shoulders and
the four stationary marked patches untouched. Code and data use the fixed 53d metric throughout.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
p=R436/positions
python -u scripts/2026-12-02-2f975-fixed-r436-curved-axial.py \
  "$p/native.npz" "$p/field.npz" "$p/metric.npz" r436-wall \
  --range .023 .027 --rings 9 --margin .0015
python -u scripts/2026-12-02-2f975-fixed-r436-curved-circle-proof.py \
  "$p/native.npz" "$p/metric.npz" r436-wall/field.npz r436-wall-ring.json \
  --arc 8192 --n 12288
python -u scripts/2026-12-02-2f975-fixed-r436-global-geometry-transfer.py \
  "$p/metric.npz" "$p/field.npz" r436-wall/field.npz r436-wall-geometry.json
```

| Item | SHA-256 |
|---|---|
| physical identity | `5bf100c037dfc49d4d2237efd800dc23fc875fd1cf90c974c682f76ba3df7352` |
| coefficient | `d00826c7056f37b32caa5e048aea82af8b969fab81376b975d440e0c74cd6f97` |
| overlay archive | `cae68c85847882f0be17c6d05a5a8a34d24d0a2d2c1cc94d51c85eccb17d7cc7` |
| full search log | `36280efed9402c7f908b0857f8608e0b1b691e08bb3a18342a2e4ce28995b221` |
| r436-curved-axial | `a0b128fcb8e31c3e9568aa3912e27af256904584ed990680e101dbff59395ce1` |
| r436-curved-circle-proof | `bba3884cab51efc27702f268a3f3eaf48a1b42972101eee99f23dce5afd845b2` |
| r436-global-geometry-transfer | `d4dd797dcf23711a1bb92b05790c5c75bdf5ea40afe6ee30e814976208c7d22a` |
| r436-wall-ring | `feb294f2f5c69844ecb68e4f3d3f50e7506b65af35253366dc2720fb4b10ba6b` |
| r436-wall-geometry | `744301ad1d2a95bf96316257e0125139cd9e34493c35b057d2d52d85d4402ec6` |

The six finite-mesh peaks in ppm are 2718.478358, 2685.192932, 2726.895763, 2716.096784, 2731.333000, 2726.949582. The independent two-band minimum eigenvalues after sign adjustment are [0.0015002260293177638, 0.0014864270313114103]. Use the directed circle receipt for full-angle statements. The embedding-transfer receipt uses binary64 spline entries as exact dyadic rationals.
