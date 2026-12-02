# Both angular Fourier phases and two full space-time circle proofs on the new metric

Start with the [six-step space-time field](2026-12-02-2f975-fixed-three-developable-rims-and-time-controls.md), physical f54571fb, on the complete fixed metric 89388d37. For each positive allowed frequency $k$, add $k^{-1}\partial_u Z_k$ as an independent Cartesian column alongside the original threefold basis vector $Z_k$. This gives the second real quadrature for both vertical and horizontal modes, with independent coefficients on each radial basis and in each time fiber. These columns preserve rotation through $2\pi/3$. Reflections are free. The 34 supported radial rows and 33 angular columns in each of two time fibers give 2,244 actual scalar unknowns. The former ten nonlinear grids are retained. A full threefold sector at phase zero and a full sector at phase $5\pi/18$ add two independent tests.

The sign-recovery step permits a temporary increase of the twelve-grid maximum. It changes the minimum tested signed principal root on both complete bands on the four retained time slices from −.000124593078 to +.000270143375. The Gram observation increases from 440.185933 to 440.271280 ppm. The new angular quadrature is populated, with maximum absolute new coefficient .000005527273569. A separate invocation restarts from this actual field with the same physical evaluator. The next step reduces the joint sampled Gram maximum to **439.474920 ppm**, with band minimum +.000248966314 and largest odd coefficient .000005695675524. Another invocation at the same settings finds no accepted step. These band observations are finite.

## Directed all-angle and all-time statement

For the second field 11f919b8, the actual oriented second forms on both curved material latitudes $v=1/40$ are strictly negative definite at every longitude and throughout $h\in[0,\pi/3]$. The fixed target on these curved walls remains the prescribed metric with coefficient 53d. Its complete-circle Gaussian curvature bounds on charts 5 and 0 exceed .01195893484 and .01194867087, respectively, from the directed R474 calculation.

Use material body longitude $w=u-h$. Simultaneous threefold rotation restricts $w$ to $[0,2\pi/3]$ while $h$ ranges independently over its full interval. The R436 root and 8,192-panel arclength enclosure, 256-span old remapped correction, and 128-span untrimmed space-time correction have independent radial evaluations. Stored Cartesian quintic coefficients are their exact dyadic values. For the new columns evaluate both the cosine/sine Fourier jets and their quarter-period quadratures. The six resulting ambient Cartesian derivatives are expressed in the cylindrical orthonormal basis at world longitude $u=w+h$.

Apply the actual stationary world map to the six old position jets by the chain rule. At a rectangle, the world projection of a sector axis in that basis is $(\cos(u-2i\pi/3),-\sin(u-2i\pi/3),0)$. The clamped positive-part cubic and clamped cutoff derivative formulas include all rectangles crossing support boundaries. The small-angle sine, cosine decrement and primitive series have explicit outward remainder allowances. After the warp add both actual space-time correction fibers, including the interval $\cos(3h)$ factor. For every variable angular harmonic use the directed centre sine or cosine enlarged by the wavenumber times the angular half-width. The phase has a separate such enclosure. The final polynomials in the Cartesian derivatives give the bounds below with orientation $-(X_x\times X_u)$. All accepted rectangles have both oriented diagonal entries strictly negative and a strictly positive determinant.

| Chart | First full rectangles | Unresolved after first pass | Complete paid mass | $L$ upper | $H$ upper | $\det II$ lower |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 768 × 24 | 143 | 1 after one four-way split | −.84562587 | −.0025091662 | .0000013415522 |
| 0 | 768 × 24 | 0 | 1 on first pass | −.74083792 | −.0042355215 | .00381153656 |

The checker accounts for each chart's exact rectangle parameter mass. This statement addresses precisely the two indicated circles of 11f919b8. The full-surface metric and new normal tube have separate outstanding requirements.

## Commands and identities

Use the original native and reference packets, a291 overlay, and [f54571fb reproduction](2026-12-02-2f975-fixed-three-developable-rims-and-time-controls.md). With `--steps 1` each solver invocation releases its large curvature-gradient arrays on exit. The original first invocation had saved its actual accepted step before a subsequent allocation hit the local address-space cap. The subsequent invocation starts from that saved physical state.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
p=R436/positions
a=r436-fit256/step-7.npz
python scripts/2026-12-02-2f975-fixed-c3-two-angular-phases.py \
 "$p/native.npz" "$p/metric.npz" "$a" three-time/step-6.npz c3-odd --steps 1
python scripts/2026-12-02-2f975-fixed-c3-restart.py \
 "$p/native.npz" "$p/metric.npz" "$a" c3-odd/step-1.npz c3-2 --steps 1
python scripts/2026-12-02-2f975-fixed-c3-two-parameter-ring-proof.py \
 "$p/native.npz" "$p/metric.npz" "$a" c3-2/step-1.npz c3-circle.json \
 --arc 8192 --body 768 --time 24 --depth 4
```

| Item | SHA-256 |
|---|---|
| C3 field/first solver source | `d3c1b72aae5d22d9eff1304fa8a632f9575286d28cc77532d841c41f466627a0` |
| Fresh-process continuation entry | `e18be1211ceb9e4b282f4cb368c003f7785d3ef4493c81a615702367e8a91c26` |
| Two-parameter interval source | `8223b78374b5a0568f954db4436bcd88c7cd255642a495cc15d4c19882716022` |
| First actual physical family | `a111576b86e05399f4ffc92df701b8473b8ed50733ee7a880e1b6d93290156b3` |
| First new tensor archive | `9cc7b6bbf3b6a126973763d80efbba19d1d134776e37d23d5af0a2f7bf174029` |
| Second actual physical family | `11f919b878eb0b920986c07b8bd09ba492cb763b9bf294f0e4a5c4c18ad27db6` |
| Second new tensor archive | `17c8e22da0a6694f01ed31eb0f66080d3e014b040366d37825388231127f7cee` |
| Both full circle domains receipt | `2d702bafda3d2dcf2a7725b0c48b8a0474f3f2a18e582b6bc8a9cd072979c82c` |
