# Five genuine time columns on the released C3 family

On the complete [released-rim metric](2026-12-02-2f975-fixed-three-developable-rims-and-time-controls.md) 89388d37, start from the C3 position 11f919b8. Each angular basis vector now carries five independent real components in time,
$$
1,\qquad \cos(3h),\qquad\sin(3h),\qquad\cos(6h),\qquad\sin(6h).
$$
The two available angular phases of every positive Fourier order are retained. There are 34 active radial rows, 33 Cartesian angular modes, and five time fibers, giving 5,610 scalar controls. The previous 12 grids are retained and two new full-sector grids are added at $h=\pi/18$ and $h=2\pi/9$. The solver fits a physical normal direction in each time fiber, localizes it to each side with two radial weights, and chooses a joint combination of the resulting 20 directions. The linear program includes signed Gram contacts, curvature rays and branch inequalities. Each proposed combination is tested on the full nonlinear position on all 14 grids and a separate band check at six phases.

The fourteen-grid maximum was 439.474920 ppm before this time refinement. Its first two accepted maxima were **370.755068 and 363.433453 ppm**, on the same fixed metric. At the first acceptance, the maximum magnitudes in the three newly introduced time fibers were .00004305364769, .00001688107630 and .00002339513050. The sampled signed band minima were .00028572049 and .00035982705 after the first and second steps. These finite numerical observations use the full mixed component of the Gram matrix. The second candidate physical identity is `8f19e2e234a67b173fa01a50939f93915a8e4b8de478528ee8e178774c59412b`.

## The second actual position on both entire curved latitudes

At $v=1/40$, use the two independent coordinates $w=u-h\in[0,2\pi/3]$ and $h\in[0,\pi/3]$ as in the [preceding two-parameter certificate](2026-12-02-2f975-fixed-c3-quadratures-and-two-whole-time-circles.md). Each of the five temporal basis functions is enclosed on its actual phase cell. Each has independent sine and cosine spatial quadratures, hence ten independently evaluated radial Fourier tensors. The world-coordinate sector warp still acts on the underlying R436 position first. Add the full time-dependent physical displacement and calculate the oriented Cartesian second form. The following are strict outward bounds on the complete latitude and the entire phase interval.

| Curved chart | Unresolved among initial 18,432 cells | Complete mass | $L$ upper | $H$ upper | Determinant lower |
|---|---:|---|---:|---:|---:|
| 5 | 449 | 1 after one four-way split | −.81530399 | −.0018258784 | .0000032213373 |
| 0 | 0 | 1 on the initial grid | −.71739473 | −.0040166929 | .00310045416 |

The two latitudes have the original strictly positive $K_g$ bounds because this active part of the metric is unchanged. The two leading principal minors prove oriented negative definiteness there at every phase.

For the complete material surface and phase interval, sum the rational spline and derivative bounds over all five time components and both angular phases. Each time multiplier has modulus at most one, and the angular derivative has weight equal to the actual harmonic order. From the individually certified released-rim seed, the added correction has uniform norm below .001003203 and derivative relative to the original certified R436 surface below .058884497. The total perturbation of that original surface is below .003189014 in position and .177840065 in intrinsic derivative. Segment projection at parent reach .370 proves that the new complete surface is embedded for every phase. The resulting own bounds are
$$
D<3.699551878,\qquad \delta_{\rm mat}/D>.05006553177.
$$
The equatorial six labels lie beyond ambient radius 1.39281995559 and all the new spline controls vanish on them. The witness distance from the initial point to the terminal image exceeds .15362197213. The four static distinguishable marker patches and their affine frame are the same as in the released-rim seed, so $\delta_E>0$. No continuous Gram or reach bound for this child follows from the finite 14-grid observations.

For the preceding two-time field 11f919b8, the same full geometry consumer yields $D<3.698800128$, $\delta_{\rm mat}/D>.05007570716$, and witness distance above .15437372212. Its own directed circle result is given in the preceding note.

## Reproduction

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
p=R436/positions
a=r436-fit256/step-7.npz
python scripts/2026-12-02-2f975-fixed-c3-five-time-columns.py \
 "$p/native.npz" "$p/metric.npz" "$a" c3-2/step-1.npz c3-five --steps 5
python scripts/2026-12-02-2f975-fixed-c3-five-time-ring-proof.py \
 "$p/native.npz" "$p/metric.npz" "$a" c3-five/step-2.npz c3-five2-circle.json
python scripts/2026-12-02-2f975-fixed-c3-global-geometry.py \
 "$p/native.npz" "$p/metric.npz" "$a" c3-five/step-2.npz \
 three-rim-geom.json r436-a29-geom.json c3-five2-geom.json
python scripts/2026-12-02-2f975-fixed-c3-global-geometry.py \
 "$p/native.npz" "$p/metric.npz" "$a" c3-2/step-1.npz \
 three-rim-geom.json r436-a29-geom.json c3-2-geom.json
```

| Item | SHA-256 |
|---|---|
| Five-fiber space-time solver | `8e8682c971f9276bd42151eb7edc86c956bc8842cc1087aab9367913a434aeb6` |
| Five-fiber full ring verifier | `0de2f029ad558e38b04e9ec7ce35da0595316e1a8fe1019cdf0c8a501835e4a9` |
| Two- or five-fiber geometry verifier | `cab42be4bc29f9ac81616867380c8d3e0683593ee0b1b9886dc6eeb9bd254fb1` |
| First five-fiber physical identity | `5be396c6c24cc2c079f2f039dde2674481e3b6d9d9c432bea1e8cc02af42eb9c` |
| First five-fiber archive | `ef888713336b1a69ddf18fa6be8fe6c584edd15c1c1d37a6e0220352dca81865` |
| Second five-fiber archive | `6c3f9108bed600aaceb4d616ae9aff562477bb9f0c1734f4fd19a1ff35d2a32f` |
| Two complete space-time circles | `a3bc4e679e4bc90ed518ac3c62e0e33ace93f64ee1b8b22212ac91316d41c448` |
| Second five-fiber full geometry record | `69cd423b494dd72ca8c117435d022bf209fb1863d1ad884f797ae81cd3c2f542` |
| Preceding two-fiber full geometry record | `cb9213eb88ea595ac8559def77eeb85163a6f98b43724e758c31904464afe7ce` |

## Subsequent whole-field exclusion

A later directed evaluation of this same 8f19 field gives an initial chord greater than 3.66258755225318 and an actual absolute principal curvature greater than 2.73345024868970. Their product is greater than 10.01150085555. Thus this field fails the whole-time ten-percent reach requirement, despite its valid complete-circle and embedding conclusions. The exact rational sites and unchanged-field verifier are recorded in [the moving-shoulder and focal-obstruction note](2026-12-02-2f975-closure-five-time-moving-shoulders.md).
