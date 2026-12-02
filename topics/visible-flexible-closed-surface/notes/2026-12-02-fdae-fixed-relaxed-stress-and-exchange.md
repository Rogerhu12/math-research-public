# Characteristic normal waves and nonlinear contact exchange on the fixed 53d waist

**Numerical evidence, 2026-12-02.** All fields below retain R435’s complete frozen metric `53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d`, the four stationary marks, the original phase interval and all six joined charts. The new fitted positions change the Cartesian map on the active charts. The strongest field below has a **ten-grid** maximum of 38.03621120 ppm. The complete continuum error, tube, and image separation of these new fields have not been certified.

| Parent → physical position | Native spans / degree | Test grids | Joint peak before → after, ppm | Proved material lower bound, absolute | Maximum sampled absolute curvature |
|---|---|---:|---:|---:|---:|
| e58fef97 → 296b8ac2 | 256 / 85 | 9 | 49.04519374 → 48.95307248 | .1959753868851 | 2.553886642 |
| 296b8ac2 → 11cf8b73 | 256 / 121 | 10 | 48.95307248 → 48.92563894 | .1959752238218 | 2.553887377 |
| e7439399 → b0be1aba | 512 / 121 | 10 | 38.13294877 → 38.13091193 | .1960088547268 | 2.616961997 |
| b0be1aba → 76709444 | 512 / 121 | 10 | 38.13091193 → 38.10315153 | .1960088923175 | 2.616961989 |
| b0be1aba → 2dd18ce4 | 512 / 121 | 10 | 38.13091193 → 38.03621120 | .1960087567574 | 2.616961971 |

The two last fields are alternatives from the same parent, found after one and three exchanges. Each accepted position passed every sampled `K/rho/D/support/offset` gate and its own material witness. Individual grids can rise. In their original order the ten peaks of `2dd18ce4` in ppm are 37.62070, 37.86470, 37.64636, 37.62066, 37.89650, 37.63851, 38.02870, 37.84606, 37.97102 and 38.03621.

## What changed

Let $H=[X_v/\sqrt E,X_u/\sqrt G]$, $R=H^TH-I$, $n=(H_1\times H_2)/|H_1\times H_2|$, and $B$ be the actual second form in these whitened directions. In a saddle region choose a phase covector $\xi$ with $B(\xi^\perp,\xi^\perp)=0$ and $R(\xi,\xi)<0$. For local phase $\phi$, displace by a Gaussian envelope times $n\cos\phi+Y\sin\phi$. Choose
$$
a=2B\xi/|\xi|^2-\xi(\xi^T B\xi)/|\xi|^4,\qquad Y=H(H^TH)^{-1}a .
$$
The normal wave contributes $-2B\cos\phi$ to the first metric variation. Differentiating the sine gives $(\xi a^T+a\xi^T)\cos\phi$. Their sum vanishes in the longitudinal row and column. At the selected center its transverse entry also vanishes. Derivatives of the envelope and $Y$, and deviations from the center’s asymptotic direction, are retained in every actual evaluation. The normal and relaxed physical packets are projected onto the native Cartesian spline/Fourier basis. A full-native Stiefel–Poisson direction completes the search span.

For the finite, frozen-weight energy $\sum w\|H^TH-I\|_F^2/4$, the full Hessian on a displacement gradient $D$ is the Gauss–Newton form $\sum w\|H^TD+D^TH\|_F^2/2$ plus the signed term $\sum w R:D^TD$. The 25-dimensional searches had respectively 0, 8, and 10 negative eigenvalues on e58fef97, 296b8ac2 and e7439399. For e7439399 the smallest was $3.66440785\,10^{-6}-2.15425080\,10^{-5}=-1.78781001\,10^{-5}$. For 296b8ac2 it was $6.61641645\,10^{-6}-2.94134982\,10^{-5}=-2.27970817\,10^{-5}$. These are genuine signed Hessians of the finite sampled energy, measured with the weighted derivative norm. They do not prove a negative second derivative of the continuum supremum.

For the subsequent 33-dimensional search, evaluate $H(a)=H+\sum_j a_jD_j$ at each exchanged material point. Use both signed extreme eigenvalues of $H(a)^TH(a)-I$ and their analytic derivatives. Solving an epigraph problem on 320 initially selected points, then adding actual violating sites, gives the two alternatives. The first directional-derivative check had relative discrepancy $1.024\,10^{-6}$ or smaller. No contact-only maximum serves as acceptance.

A **failed** 61-dimensional trial from 2dd18ce4 added 36 inverse-Sobolev representers at 18 signed sites with length scales .036/.09. Four rounds and 16 actual fractions gave no accepted position. The first model peaks were about 36.202 ppm, while the true ten-grid unit step was 1712.423 ppm. SLSQP reached its 75-iteration limit. The smaller model value provides no bound on the true trial.

## Exact reproduction

Use the original R435 ZIP for `P=positions/contact256.npz` and `G=positions/waist-design.npz`. Use `E` for the [sixth accepted 512-span e743 archive](2026-12-02-2f975-fixed-r435-six-enriched-steps.md), SHA-256 `c4906ff71724bdf2c761c86668de4f2d703148f8a36b5e6f1848f708b3197ef8`. In the following commands set `S` to the topic scripts directory, `W` to a new temporary directory, and `P,G,E` to those file paths. Name the registered producers as shown or use local aliases that preserve their adjacent imports. Set one thread for each BLAS library.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir -p "$W"
cfg=(--scripts "$S" --reference "$G")
h58=e58fef97f0b71b54a85946999b2cde648a831dee5485a6afc5756c41775426b7
h29=296b8ac2e933ba011cba7bed94806dd74b09db889b8de4b9eec8ff8d2122cd95
he7=e7439399692cfd0c1e889647db0764c3d881a7010143736f385fc18682000165
hb0=b0be1aba0eb174a71242096059078b28f115c3bc1a276426e008f8ae121c5857
h2d=2dd18ce4b0c0eff1fec0b06884f438e7349357d1362ae757f844650ede90bf43

python "$S/fdae-fixed-residual-stress.py" "${cfg[@]}" --parent "$P" --out "$W/p0" \
  --sites 2 --rates .55 --eigenvectors 1 --fractions 1 .2 --steps 1
python "$S/fdae-fixed-relaxed-stress.py" "${cfg[@]}" --parent "$W/p0/step-1.npz" \
  --allow-parent "$h58" --out "$W/r1" --sites 3 --rates .65 .82 \
  --eigenvectors 2 --fractions 1 .2 .045 --steps 1

# The first nine grids are the three R435 contact grids and the six retained
# e743 grids. Append the shifted tenth explicitly for both computations.
run10() {
  python -c 'import importlib.util,sys
from pathlib import Path
path=Path(sys.argv.pop(1))
spec=importlib.util.spec_from_file_location("relaxed",path)
r=importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
r.base.GRIDS=r.base.GRIDS+[(887,193,.913)]
r.base.training_contacts=r.asymptotic_sites
r.base.native_directions=r.relaxed
r.base.main()' "$S/fdae-fixed-relaxed-stress.py" "$@"
}
run10 "${cfg[@]}" --parent "$W/r1/step-1.npz" --allow-parent "$h29" --out "$W/r2" \
  --spans 256 --degree 121 --fit-radial 425 --fit-angles 119 --sites 3 \
  --rates .63 .81 --eigenvectors 2 --fractions 1 .2 .045 --steps 1
run10 "${cfg[@]}" --parent "$E" --allow-parent "$he7" --out "$W/re7" \
  --spans 512 --degree 121 --fit-radial 639 --fit-angles 119 --sites 3 \
  --rates .63 .81 --eigenvectors 2 --fractions 1 .2 .045 --steps 1
python "$S/fdae-fixed-packet-minimax.py" "${cfg[@]}" --parent "$W/re7/step-1.npz" \
  --allow-parent "$hb0" --out "$W/ex" --sites 4 --rates .63 .81 --maxiter 65 \
  --rounds 3 --fractions 1 .35 .1 --seeds 0 .65
python "$S/fdae-fixed-signed-packet-exchange.py" "${cfg[@]}" --parent "$W/ex/round-3.npz" \
  --allow-parent "$h2d" --out "$W/failure" --sites 3 --rates .65 .82 --maxiter 75 \
  --rounds 4 --fractions 1 .5 .18 .045 --seeds 0 .65 --greens 18 --ell .036 .09
```

| Run | Position SHA-256 | NPZ SHA-256 | Original stdout SHA-256 |
|---|---|---|---|
| 9-grid 296b | `296b8ac2e933ba011cba7bed94806dd74b09db889b8de4b9eec8ff8d2122cd95` | `15ca35154f126bcca5cd2f49d6b37abe2079797d1c22986f257fb927b2c31fb1` | `3206fb4950f8d94447e5f9c4d59cc22a6c3c985f89ee2d588aaf64a83fe61e9a` |
| 10-grid 11cf | `11cf8b73c7638b9cea85a1243128ee74abf7cd9cce56b24c048594c1f1aee952` | `cbd023b40adddfd397a48b57fe1753c306c90ffece84bef973c9653f7d11693f` | `bff48ccd8a618b21223c13dc2222cee209ea89c2636aeea96c3e0fb909bbed85` |
| 10-grid b0be | `b0be1aba0eb174a71242096059078b28f115c3bc1a276426e008f8ae121c5857` | `0ea4c871618ef5911d1369ee70a6e5faefcf55a02cbe4e65863ca840501ff534` | `a122c0380f203482c67d54b493992663029226ecd32e7fab18aaa02fbb046ca4` |
| 10-grid 2dd1 | `2dd18ce4b0c0eff1fec0b06884f438e7349357d1362ae757f844650ede90bf43` | `75e7dcd474410518c101e781e146d5a62581d562d1dc3a6c8ed255da3b497e72` | `580580d1db1b54f3c8dfd5893c7b444335679ffbf366beea19eaa37313c654b5` |
| 61D rejected | none | none | `f174364f747b312a7d7a53eee7deb995ce60848131ea6cb810cda32aecb0da12` |

The stdout includes path labels and settings. These hashes identify the original logs; changing the local path labels changes the text.
