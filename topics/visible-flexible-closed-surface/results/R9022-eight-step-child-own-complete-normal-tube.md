# R9022：八个实际下降步后ea21子场自己的完整全相位法管

**已证明的几何结论，非全域等距证明。** 本结果认证ea21自身的法管；不沿用[R9018](R9018-five-band-field-own-complete-normal-tube.md)母场的法管。

# Own uniform normal tube of the eight-step frozen-metric child

The physical child adds the 45-by-51 Cartesian spline/Fourier field with coefficient SHA-256 `ea21a270f37a5c05c6343bf63e2e8f8baeee1479894317f779d7ea3eb5ed4762` (archive `cbd0802bf2d99531a4ae5f222a0a1997ea0cdcd100ef8a1a36451458e1fe1ba1`) to the five-band field with table digest `faf0a3c57a6088a9608724410ce5f9edc92f7752f667cdd1afecf1f4d8e1750f`. The upper-shell child addition is a degree-five B-spline with four zero controls at each end. It has both angular polarizations through frequency 24. The lower shell is reflected, the two cylindrical seams preserve three jets, and the original window marks and external material witness are retained.

For every phase its unmarked normal map is injective for $|s|<.126$. The marked phases satisfy reach at least $62999622000567/500285000000000>.12592746$, diameter less than $1.256518$, material motion greater than $.05499D$, and strictly positive image motion. The evidence for the full original metric remains finite: an independent angularly shifted 1401-by-384 screen, augmented at the five transition estimates, gives peak $.0028273907846316235$ at $y=.8413640$, maximum absolute principal curvature $7.59932199$, and positive actual Gaussian curvature on all 678 tested positive-target rings, with minimum $.00057602483$. The eight accepted optimization steps used their retained multi-grid objective; these higher-density measurements separately describe their final field.

**Proof of the tube.** Regenerate the five-band parent using `replay_five_parabolic_fields.py`. The new tube consumer accepts the child archive only after checking the archive, coefficient and five-band parent digests and the end-zero convention. Insert four literal zero controls at each end for each Cartesian/angular channel, evaluate all radial spline derivatives with exact rational de Boor and Taylor enclosures, and sum them with the local bands before differentiating in the rotating angular frame. The six resulting *physical child* jets enter the same directed two-end test as in the five-band tube proof. The true meridian and all unmodified parent terms are recomputed or loaded with their independent checksum. Use 8192 radial cells over $[0,1]$ and 768 angle cells over all $[0,2\pi/3]$. Bounds are rounded down in the table.

| Signed offset | Native radial position | Height | Longitude Jacobian | First focal minor | Focal determinant | Normal at section turns | Unresolved section pairs |
|---|---:|---:|---:|---:|---:|---:|---:|
| $-.126$ | .28968 | .01036 | .08328 | .027240 | .0043383 | .99932 | 0 |
| $+.126$ | .03768 | .01036 | .001356 | .004659 | .0011253 | .99932 | 0 |

The two signed offsets are embedded longitude graphs with embedded complete upper sections and reflected lower halves. The positive focal minors and R472 yield the full unmarked normal tube. The directly evaluated unmarked diameter is below $1.25651732$. The R9009 transported marking changes diameter by at most $2\times10^{-9}$ and applies the explicit reach transfer to this child's tube. The outer material chord lower bound $.06910$ and the strict marked chord difference survive untouched.

The eight accepted physical updates can be reproduced from the R9018 five-band producer and the R9011 archive; each of the eight independently regenerated NPZ files compared byte-for-byte equal to its original. The independently tested optimizer used 48 contact samples per constraint family and radial bin, 600 active-column budget, trust $10^{-5}$, minimum-L1 contact selection, and curvature ceiling $7.75$. A 36-contact run used fewer constraints and produced a different geometry. In the verification, disk and memory interruptions required resuming from the independently regenerated second and third archives. On the last restart only the redundant first-step diagnostic was skipped. The contact matrix, solver, physical update and acceptance calculations were unchanged.

In the public source layout define `source` as the directory containing `finite_twojet.py` and place the fixed solver on `PYTHONPATH`, then run:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python replay_five_parabolic_fields.py parabolic-ring-fields-01.json
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python ../resonant-nonlinear-work/window_released_contact_v2.py \
  --source "$source" --parent ../resonant-nonlinear-work/window-fixed01-4.npz \
  --parabolic parabolic-ring-fields-01.json --output ../resonant-nonlinear-work/window-parabolic01.npz \
  --spans 48 --modes 8 --steps 8 --contacts 48 --active 600 --trust .00001 --minimal-contact --curvature 7.75
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python parabolic_field_tube.py \
  ../resonant-nonlinear-work/window-fixed01-4.npz \
  253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630 \
  'n:.88/.966/.015' parabolic-ring-fields-01.json --child ../resonant-nonlinear-work/window-parabolic01-8.npz \
  --meridian 8192 --angular 768 --block 4 --radius .126 --sharp
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python parabolic_ring_audit.py \
  --record parabolic-ring-fields-01.json --child ../resonant-nonlinear-work/window-parabolic01-8.npz --ny 1401 --nu 384
```

`parabolic-child-08-tube.log` SHA-256 is `7cfa51ecd6caa52c6a74213805bc8d54979c0c34a4a5c4302ab25fa2c75e412a`; the independent audit `parabolic-child-08-audit.json` has `a1934fc663c244e0f8f0f78dd360cff9cfa9741128d156b680de1eed28ff65d8`. The shared directed consumer is identified in [R9018五带全管](R9018-five-band-field-own-complete-normal-tube.md). The sampling-only `parabolic_child_provider.py` has SHA-256 `c4533dd6a42a5e03c7e5b03f6a715b585d1d34a0a94dfe922cec699987a7a256` and `parabolic_ring_audit.py` has `de84734df23c57c23b29d28622fb3431c3d0a852e32a8b73556f3defbfebe9cb`.

The first regenerated physical coefficient hash is `10a29458d931be25676be706980e06fb081c8b4fbfc1dd8191e1b89f12e8a3a5` (archive `23bbce8db172f6e98743cca6b9b2bd541e8badf8de6efe7ac73a969e721778c7`). The eighth matches both full identities in the first paragraph.


全部八步本身、后来96径/12角的真正嵌套与同一目标记录见[固定g实位置连续求解note](../notes/2026-12-02-fdae-parabolic-physical-descent-and-nested-refinement.md)。公开源的临时复算布局同R9018；输出阵列、区间缓存和重放manifest不存Git。
