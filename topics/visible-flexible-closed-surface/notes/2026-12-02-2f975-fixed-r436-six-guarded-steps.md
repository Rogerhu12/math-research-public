# Six physical XYZ steps on the repaired R436 curved walls

The [R474 repair](2026-12-02-2f975-fixed-r436-curved-repair-reproduction.md), physical 5bf100c0, retains the fixed 53d metric, the four stationary marked patches, the original exact rotational shoulders, and both repaired curved latitudes. Introduce 578 scalar Cartesian controls, with 128 radial quintic spans and angular order 16, restricted to the two collar neighborhoods. Exact knot insertion stores each accepted physical change in the family's original 256-span overlay. The weighted normal solve uses grids 1, 3 and 5. Its optional projection uses the low second-form eigenvectors and high-curvature principal directions. The nonlinear acceptance checks the union of all six original grids and a separate 35-by-264 sector array in each curved band. The joint observed maxima in ppm were

| Incoming | Step 1 | Step 2 | Step 3 | Step 4 | Step 5 | Step 6 |
|---:|---:|---:|---:|---:|---:|---:|
| 2731.333000 | 2172.354247 | 2063.814723 | 2022.642628 | 1819.897872 | 1729.655220 | 1643.957515 |

The seventh step found no permitted descent. The final six separate peaks are 1626.137424, 1621.126442, 1635.880866, 1639.597435, 1643.957515 and 1635.950228 ppm. The largest observed absolute principal curvature is 2.696149187. The independent band minimum eigenvalues after sign reversal are .00040565127 and .00441041921. These are finite measurements. The directed consumer separately proves, for chart 5 and chart 0 in that order, the full-circle oriented meridian bounds $L<-.78318608,-.61253946$, latitude bounds $H<-.00851079,-.01264288$, and determinant lower bounds .00535651622 and .00969382092. The fixed intrinsic curvature lower bounds are .01195893484 and .01194867087. These particular all-phase circles use outward material parameter $v=1/40$.

Relative to original R436, uniform displacement is below .000945846 and relative intrinsic derivative below .065830694. The R474 projection argument proves embeddedness at every time, $D<3.695065541$, material displacement over diameter above .05012631848, and terminal witness distance above .15810830981. The four distinguishable stationary marks give positive quotient image separation. The child’s own normal-tube and global one-ppm bounds remain open. The later quantitative Cauchy exclusion applies to exact preservation of the rotational shoulder data.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
p=R436/positions
python -u scripts/2026-12-02-2f975-fixed-r436-guarded-gram.py \
  "$p/native.npz" r436-wall/field.npz "$p/metric.npz" r436-fit \
  --steps 12 --spans 128 --degree 16 --floor .0004 --curvature 2.686
python scripts/2026-12-02-2f975-fixed-r436-global-geometry-transfer.py \
  "$p/metric.npz" "$p/field.npz" r436-fit/step-6.npz r436-13a-geom.json
python scripts/2026-12-02-2f975-fixed-r436-curved-circle-proof.py \
  "$p/native.npz" "$p/metric.npz" r436-fit/step-6.npz r436-13a-ring.json --arc 8192 --n 12288
```

| Item | SHA-256 |
|---|---|
| Solver | `3ef81af446a0b6248ca877d93bf1d72b487fcfe5bc3ba5a9fe6cfbbc168721eb` |
| Step-six controls | `13a02d1ebf53650a3875d5813c1380e9984e596b293ae1afdf4b8760e7416de2` |
| Overlay archive | `ca08f952345e3d5914263d01e66a55c9d04843b2dfb50298f461ad00bfc6892c` |
| Rational embedding record | `505db8b9fbc4c1f433f6eb9feaf24466e8009016ad60a385f2b400c9e80b3b95` |
| Directed two-circle record | `1fb4bc00d529064e43c4a63df74abf06f92b859f0b0e17fdfea66bb919972bec` |
