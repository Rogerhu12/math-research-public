# The 256-span tail on the old fixed circular shoulder

The [six-step predecessor](2026-12-02-2f975-fixed-r436-six-guarded-steps.md) admits seven more actual nonlinear steps with 1,480 physical XYZ coefficients, 256 spans and angular order 19. The fixed target remains original 53d. The six-grid maxima in ppm are 1643.957515 at the parent, followed by 1479.583485, 887.555130, 798.880372, 782.920435, 776.664183, 699.107216, and 629.307697. Iteration eight found no acceptable step. The individual final errors are 621.475738, 621.174193, 625.631394, 628.253514, 629.307697 and 626.254212 ppm. The maximum observed absolute principal curvature is 2.663345019. The independent band minima after sign reversal are .00080192861 and .00035076640.

| Chart at $v=1/40$ | Fixed $K$ lower | Oriented $L$ upper | Oriented $H$ upper | Oriented determinant lower |
|---:|---:|---:|---:|---:|
| 5 | .01195893484 | −1.02498961 | −.00502155 | .00513540186 |
| 0 | .01194867087 | −.94620429 | −.00624927 | .00719407015 |

The R474 outward-rounded evaluation applies to every angle and time on these two circles. Against the original R436 field, the independent rational result gives uniform displacement below .000774659, intrinsic derivative below .059014176, all-time embeddedness, $D<3.694723168$, material displacement over diameter above .05013096345, and endpoint image witness distance above .15845068258. The stationary marked frame proves positive quotient image separation. Global one-ppm and the child's own reach remain open. The fixed-shoulder Cauchy obstruction excludes an exact realization with these unaltered original rotational Cauchy data.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
p=R436/positions
python -u scripts/2026-12-02-2f975-fixed-r436-guarded-gram.py \
  "$p/native.npz" r436-fit/step-6.npz "$p/metric.npz" r436-fit256 \
  --steps 12 --spans 256 --degree 19 --floor .00035 --curvature 2.69 --damping 5e-8
python scripts/2026-12-02-2f975-fixed-r436-global-geometry-transfer.py \
  "$p/metric.npz" "$p/field.npz" r436-fit256/step-7.npz r436-a29-geom.json
python scripts/2026-12-02-2f975-fixed-r436-curved-circle-proof.py \
  "$p/native.npz" "$p/metric.npz" r436-fit256/step-7.npz r436-a29-ring.json --arc 8192 --n 12288
```

| Item | SHA-256 |
|---|---|
| Physical field | `a08b298f31846444004d9e5139bd93410955f0e6c66130944d62fe730b1ae69b` |
| Actual coefficients | `a291bb157b6b79bd280d6fb829fcefaeda2dfba174f4ca80cb2f8964dc887b61` |
| Complete overlay | `f584457a436ac46902203ac8d4cb2cfdb31f4158ac65a3d151204296a3e897b6` |
| Directed circle record | `4b24c400d4cc9733846af15bfc3c00ecb1131a2ecb8b99ad59cedf54cf287a00` |
| Rational embedding record | `07aff702563cdda15067cf9f738789d8798458ceb526c9516a4e70909e8ee788` |

A 28-order search already started at the time of the fixed-shoulder exclusion. The same command, with parent `r436-fit256/step-7.npz`, output `r436-fit256b`, and switches `--steps 15 --spans 256 --degree 28 --floor .0003 --curvature 2.685 --damping 2e-8`, accepted three additional six-grid peaks of 624.282503, 622.413221 and 620.549551 ppm. The released-rim successor uses the independently geometry-checked seventh step of the 19-order computation.
