# A directed off-grid reach failure and an actual 16,650-control curvature repair

The [five-time solver](2026-12-02-2f975-fixed-five-time-fibers-and-two-whole-circles.md) continued to 362.911842, 362.861785 and 362.771794 ppm on its fourteen original time/space grids in steps 3 through 5. The fifth field is b878bda6. A new evaluation of its actual Cartesian position and derivatives at off-grid longitude, latitude and time finds larger extrema. A labelled chord on its initial surface and a principal curvature at a later phase give a strict obstruction to its required reach.

## Reach of the specific fifth field

Angles in the table are fractions of a full turn. Set $u=w+h$, where $w$ is body longitude and $h$ the original phase. The chart variable $x$ is the native material coordinate.

| Use | Chart | $x$ | $w/(2\pi)$ | $h/(2\pi)$ |
|---|---:|---:|---:|---:|
| First end of the initial chord | 0 | 11217/20000 | 1/6 | 0 |
| Second end of the initial chord | 5 | 46903/100000 | 2/3 | 0 |
| Absolute principal curvature | 5 | 2444761/50000000 | 40511/200000 | 20383/200000 |
| Relative Gram error | 0 | 19488657/20000000 | 74567/500000 | 1/6 |

The directed evaluation uses the actual 16,384-panel meridian enclosure, all ten radial tensors of the five-time C3 position, the complete world-sector map, and exact-angle interval trigonometric evaluations. The Cartesian distance of the first two labelled points is greater than 3.66258755225. At the third row the absolute principal curvature is greater than 2.73216891900, and the directed product with the initial chord is **greater than 10.00680787338**. For a $C^2$ surface of reach at least $r$, the tangent-ball inequality $2|n\cdot(q-p)|\le |q-p|^2/r$ applied along a principal direction gives $|\kappa|\le 1/r$. As the chord is at most $D$, the fifth field therefore violates the required reach lower bound at that phase. The fourth row separately gives actual relative Gram error greater than .00041064582283. Both conclusions concern the physical field b878bda6. They use only strict pointwise lower bounds and the actual initial labelled chord.

## Physical repair

Transfer all five actual time fibers, with both C3 angular quadratures, by quintic knot insertion from 128 to 256 radial spans. Pad the independent cosine and sine columns separately from angular order 16 to 22. The space increases from 5,610 to 16,650 scalar controls. The largest observed discrepancies of the zeroth, first and second spatial derivatives across the transfer are, respectively, $1.31\times10^{-18}$, $4.17\times10^{-17}$ and $1.78\times10^{-15}$. The positions below are evaluated after this floating coefficient transfer.

A direct search on the Cartesian map at 13 phases, 49 body longitudes and a combination of uniform and localized radial nodes produced starting contacts. Local optimization in all three continuous variables produced the high-curvature measurements 2.7321717986 on chart 5 and 2.7304893179 on chart 0. The new working set keeps all sixteen physical observation grids, 152 further actual contacts and neighbors, both signed principal curvatures, and the curved-wall sign guards. For 1,669 linear inequalities solve for a minimum-norm coefficient correction by a dual working set of 114 rows. The trial accepted with scale 2.2 is an actual nonlinear position, physical 3a5348e2. On the complete retained finite set, its joint Gram maximum fell from 410.785836 to **409.743790 ppm**, the largest observed absolute principal curvature fell from 2.732171799 to **2.693203626**, and the independent curved-band signed minimum rose from .00037428852 to .00039328096. This is a finite repair of the detected obstruction. Its own whole tube requires a continuous argument.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
p=R436/positions
a=r436-fit256/step-7.npz
python scripts/2026-12-02-2f975-fixed-c3-gram-curvature-pricing.py \
 "$p/native.npz" "$p/metric.npz" "$a" c3-five/step-5.npz c3-five-3d-peaks.json \
 --radial 31 --angles 49 --phases 13 --refine 4
python scripts/2026-12-02-2f975-fixed-c3-curvature-diameter-point.py \
 "$p/native.npz" "$p/metric.npz" "$a" c3-five/step-5.npz c3-five5-actual-point.json --arc 16384
python scripts/2026-12-02-2f975-fixed-c3-five-space-transfer.py \
 "$p/native.npz" "$p/metric.npz" "$a" c3-five/step-5.npz c3-five256-seed.npz --spans 256 --degree 22
python scripts/2026-12-02-2f975-fixed-c3-curvature-contact-repair.py \
 "$p/native.npz" "$p/metric.npz" "$a" c3-five256-seed.npz c3-five-3d-peaks.json c3-five256-contact.npz
```

| Item | SHA-256 |
|---|---|
| Fifth input physical identity | `b878bda60bc46b6b35756cc689085d4a3d90018b783663a734531e7a1d49c47b` |
| Fifth input archive | `73c1a23ad0deb007888edd8395cb1a00deec4349c79c460e959eba2fe894e36a` |
| Real three-variable contact finder | `713421485668310c10df46f9804f3b45b41b16ee345622345b5ed3c145ecc9dc` |
| Finite contact set | `16807c027009ff279523e8c694d9c35dbb308eec2d78b68d1a451e6a2aa5b7f6` |
| Directed point/chord consumer | `acb1becb0ccfcabc1ff99bb61bf36ede2ef9637f2e2ecd2c09765793e8089662` |
| Strict reach exclusion and point Gram receipt | `9c4a969dc11b0d57181126b3e303fb6b2bdbc9666a92f4884ff1ba68a684365d` |
| Space transfer producer | `5590727d850863fbff899534a05190adc2ca5fc8d2d3b2703f0d8ada997f277f` |
| Enriched archive before the physical step | `eecaec05d4495fe2b36e08db40266a67c8993e5bc0e591ce8fad61d6785f0679` |
| Compact physical grid / curvature ray dependency | `fe1ee17454d591d2cd2e87b2f1e8c11776d84f7e6f2444dc12e071b1627c34ee` |
| Curvature repair producer | `22379b21aca90f3076b80827c344fb6a282fa1780201dc37edf34fccbdcf2df8` |
| Repaired physical identity | `3a5348e2e0f6642030216dceee4c9be676c02abaf5eabbbb2e610ac047a745e0` |
| Repaired archive | `62d0147fd8510044dd7c182b61c4062ec8486e74d30366e6ae859f8b791a2676` |
| Nonlinear correction receipt | `45eb27cc0165d2ab79a31ce3ced6f1ec52f40773da1a021a970e8d7e182fcc6e` |
