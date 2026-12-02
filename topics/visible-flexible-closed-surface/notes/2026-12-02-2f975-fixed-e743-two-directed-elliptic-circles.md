# Opposite meridional bending directions on the two positive-K circles of e743

**Proved for this specific C² neighborhood at the fixed 53d metric.** On each
flat chart take the material radius $r=1.02+0.1v$ with $v=3/10$. The 53d
metric is rotational on this circle. No exact immersion in a sufficiently
small C² neighborhood of the actual e743 initial surface can induce that metric
on the circle and its surrounding material collar. The same conclusion
holds for a near-isometric sequence converging to that initial surface in C².

On the active chart the fixed metric is $E(v)dv²+G(v)du²$. Parseval and periodic
integration by parts give $G''=2⟨|X_{vu}|²-X_{vv}\cdot X_{uu}⟩$ on its
literal reference field. Hence its intrinsic curvature is
$(E'G'/E+(G')²/G-2G'')/(4EG)$.
Use meridional direction $v$ and the pullback orientation of the production
normal $-(X_x\times X_u)$ in its original chart coordinate $x$. On chart 4
the flat radius increases with $x$ and on chart 1 it decreases. The second
form signs in the table use the unnormalized normal. Positive coordinate
factors have no effect on the signs.

| Chart | Directed fixed K bounds | First $u/(2\pi)$ | Directed first meridional II | Second $u/(2\pi)$ | Directed second meridional II |
|---:|---|---:|---|---:|---|
| 4 | [0.002737974560852383, 0.002737976081020254] | 5/256 | [0.0005034922217180258, 0.0005034926785573583] | 113/768 | [-0.0003899834465985615, -0.0003899829897604686] |
| 1 | [0.0027385650434577735, 0.002738566566984581] | 0 | [0.0006914012065540322, 0.000691401692634416] | 1/6 | [-0.0005566559596137153, -0.0005566554735959641] |

Here each pair refers to points on the same initial immersion, with angular
reflection used for the negative relative phase. D3 parity makes the signed
meridional scalar even in the angle and periodic modulo $2\pi/3$.
Positive Gauss curvature of an exact immersion forces its oriented second
form to be definite by the Gauss equation. The continuous scalar
$II(\partial_v,\partial_v)$ therefore cannot change sign on this connected
latitude. The two strict point inequalities persist under sufficiently small
C² perturbations. This proves the stated exclusion. The second listed point
of each actual approximate field has a negative determinant. A sign bound
for this determinant is unnecessary for the exclusion; using only the
intersection of the positive-determinant regions would miss these witnesses.

The consumer uses the same rational quintic-to-Bernstein transform and interval
arclength enclosure as the native R435 certificate. It builds only the
clamped radial polynomial spans queried at this latitude. D3 is checked on
the literal coefficients. The reference's even Fourier contractions use the
mirror-completed sector sum on the full 384-point circle. The shifted
positions use 1536 full-angle nodes, including the four displayed exact rational
angles. Arithmetic on the scalar triple products is outward throughout.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -u scripts/2026-12-02-2f975-fixed-directed-flat-ring.py \
  green512-6/step-6.npz R435/positions/waist-design.npz e743-ring.json \
  --arc 2048 --n 1536
```

Physical SHA-256 `e7439399692cfd0c1e889647db0764c3d881a7010143736f385fc18682000165`, metric `53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d`,
producer SHA-256 `eeba90fefe6abe86c6e91c2f51810559230d1722fe4945774285738c7b8fd5e9`,
receipt SHA-256 `936a174af53e1db187fede74722839b1bff9927ae51191a30338cd30d93d4a5d`.
The proof supplies no numerical floor on the C⁰ Gram error. It restricts the two signed neighborhoods, leaving other embeddings of the same metric open.
