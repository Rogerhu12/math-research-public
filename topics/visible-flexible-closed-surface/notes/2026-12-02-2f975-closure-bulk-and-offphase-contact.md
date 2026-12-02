# Complete-Gram bulk updates and a directed off-endpoint reach test

**Finite numerical results and a proved point obstruction, kept separate.**
The actual input is `a5b6201bbfc98688a4abe3c489b6e75fa96f4dfc6794a58d06164885a5b38c19`.
Keep the complete four-mark b11c metric, both 13-span R464 collars, closure and
time interval. Retain 32 radial spans, raise the azimuthal order from eight to
ten and the Chebyshev time degree from four to five: the native world-position
space grows from 7905 to 11718 scalar controls. Nested knot/zero-padding
initialization preserves the preceding physical field.

At each step the weighted three-component relative-Gram normal direction uses
a complete six-chart fit grid in a nested 567-dimensional subspace. The
off-diagonal component has its full Frobenius weight. The larger native space
repairs signed Gram and principal-curvature contacts. Nonlinear acceptance
uses five complete finite grids, including the preceding 31/71/15 and the
33/73/17 grid that exposed the off-endpoint curvature. Peak recorded RSS after
an accepted step was 290776 KiB.

## Five actual accepted updates

Bulk multiplier one and line factors .025, .025, .006, .006, .006 produced the
control prefixes `f8a64219`, `c71db790`, `c64e5e74`, `082e0c9c`, `fde44f54`.
The final field is
`fde44f54eb0d365923e48ec8222f146d347b1caf6f51f2a5c0363f71b4adbff4`.
The five final grid Gram peaks are .228558234, .229782160, .230010108,
.232606834 and .232403198; their curvature peaks are 2.730554479,
2.728036639, 2.733534495, 2.734587382 and 2.733024363.

A new independent 35/79/19 grid with shift .183 used 365864 points. Its full
six-chart Gram peak was .23275046200188482 and curvature peak
2.7351488371473147, at final time in chart 3, $x=.2623714285714286$,
$u=2.4005744572987524$. These are finite observations. Directed evaluations of
this field's entire initial surface and endpoint minimum widths give
$D\le3.698336888081$, $\delta_{\rm mat}/D\ge.052944113768$,
$\delta_E\ge.073475198580$, and $\delta_E/D\ge.019867091831$.
These size and displacement statements do not imply embedding or reach.

## Proved obstruction on the two actual fields

At time zero take the upper and lower outer-wall points at $v=29/64$ and
azimuths $54(2\pi)/64$ and $22(2\pi)/64$. Each chord is evaluated with that
field's own zero-time spline coefficients. At
$t=(1-\cos(11\pi/16))/2$, use lower outer chart 5, $v=221/256$,
$u=835(2\pi)/1024$, and the material tangent direction $(dv,du)=(32,6)$.

| Field | Initial true chord lower bound | Absolute normal curvature lower bound | Product lower bound | $\inf_t\operatorname{reach}(F_t)/D$ upper bound |
|---|---:|---:|---:|---:|
| `a5b6201b` | 3.668209453686 | 2.739037585913 | 10.047363566650 | .099528597066 |
| `fde44f54` | 3.668649961500 | 2.730860277739 | 10.018570452790 | .099814639695 |

A $C^2$ embedded surface has reach no greater than the reciprocal of its
largest absolute principal curvature; the largest absolute principal
curvature dominates the absolute normal curvature in every actual tangent
direction. The initial true chord is no greater than the initial diameter.
Therefore either an embedding requirement already fails or the stated upper
bound on the minimum-over-time reach ratio holds. Both fields fail the 10%
reach condition. This is a necessary-condition rejection of these two
physical fields, not a conclusion about every field for the fixed metric.

The off-endpoint consumer encloses each actual Chebyshev factor
$T_j(1-2t)=\cos(11j\pi/16)$ by integer half-angle arithmetic at the 1024th
roots of unity, then evaluates every physical Fourier and spline coefficient
with directed intervals. It retains the original R464 endpoint first- and
second-jet transport and both derivative control sets of the quintic spline.
The 256-panel midpoint speed integral has interval remainder $h^3s''/24$,
as in the earlier directed curvature proof. The normal-curvature expression
is exactly

\[
 \frac{|(X_v\times X_u)\cdot
 (1024X_{vv}+384X_{vu}+36X_{uu})|}
 {|X_v\times X_u|\,|32X_v+6X_u|^2}.
\]

## Producer and reproduction

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/2f975-closure-bearing-bulk.py /tmp/rims/parents.json /tmp/a5b6/latest.npz /tmp/fde44 --steps 5
python -c "import numpy as np; np.load('/tmp/a5b6/latest.npz')['c'].tofile('/tmp/a5b6.bin'); np.load('/tmp/fde44/latest.npz')['c'].tofile('/tmp/fde44.bin')"
node scripts/2f975-closure-bearing-offphase.cjs /tmp/rims /tmp/a5b6.bin 256
node scripts/2f975-closure-bearing-offphase.cjs /tmp/rims /tmp/fde44.bin 256
node scripts/2f975-closure-bearing-size.cjs /tmp/rims /tmp/fde44.bin fde44f54eb0d365923e48ec8222f146d347b1caf6f51f2a5c0363f71b4adbff4 13 32 10 5
node scripts/2f975-closure-bearing-width.cjs /tmp/rims /tmp/fde44.bin fde44f54eb0d365923e48ec8222f146d347b1caf6f51f2a5c0363f71b4adbff4 32 10 5 4096 96
```

The solver source SHA-256 is
`db23a6b4e8ddee6c14d36a94a8a262950496ae1cf0dbc099b1b5dc9a7231f27d`.
The off-endpoint source SHA-256 is
`36a51d8a700a2e29d5444dc5d8c1d470897feb7b3c2d8d7fc94fdd0c0e9c0d3d`.

At about 07:42 UTC the execution backend changed mounts: both the prior
workspace and its temporary files became unavailable. The five accepted-step
prefixes, final full coefficient hash, independent observer, and both
directed scalar receipts above had already been read before that change.
They are preserved as those actual results. The two sources are restored
against their recorded hashes. Intermediate full hashes and separate maxima
of the newly available angular/time blocks had not been retrieved before
the mount loss; they are not invented. A cold reconstruction must check the
recorded final full hash before later geometry is attributed to this field.

The next physical update must retain this off-endpoint material point and
its neighbourhood, the other exposed curvature sites, and all five grids.
Further tube verification of these two rejected fields cannot repair their
proved failure. More accurate diameter bounds may help a later changed
field; they cannot erase either same-field chord lower bound above.

## Cold reconstruction after the mount change

The five accepted physical arrays were regenerated in their original order,
with these full coefficient identities:

1. `f8a64219b836590bdf374a311d5dbfc2a9b86ce6c3c266c277715f03594fe436`
2. `c71db7907a3e7ef753165a159a127cd30a70e0cc52c241149f10b8170d7b4a04`
3. `c64e5e743757536895df85851d1f39627c181ed28574748f5e6f991a8ed077fc`
4. `082e0c9c6f45f72acca7f6ad7184415a14f7b11e9eedce25347f46ac1b66a6bc`
5. `fde44f54eb0d365923e48ec8222f146d347b1caf6f51f2a5c0363f71b4adbff4`

The final array has shape `(6,31,21,3)`. In its new angular blocks 17 through
20 the maximum absolute control is `5.2981905117521995e-05`; in its new
fifth-degree time block it is `1.8375301753781934e-05`. Both blocks were
zero in the nested incoming field, so the accepted solve used both new types
of unknowns. These scalar checks were read from the cold reconstruction,
not retrospectively attributed to the lost first-run log. Finer neighbourhood
observation subsequently found sampled curvature `2.7379883250`; that site
and the directed off-endpoint site are retained in the physical successor.
