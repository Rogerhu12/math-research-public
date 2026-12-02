# The fixed 53d marked-coordinate searches and their physical successors

**Finite field evaluations unless an exact statement is specified.** All tabulated maxima use the same ten retained angular/meridian grids: the three R435 grids, the six 512-span e743 grids, and the independent (887,193,.913) grid. The space-time Gram supremum and the required full normal tube are outstanding.

| Physical input | Material or position change | Ten-grid maximum in ppm |
|---|---|---:|
| ebff7412 | Initial physical input | 3479.406277 |
| ebff7412 | Four flat-collar registrations, terminal 68fa0d0e | 3348.657407 |
| ebff7412 | Five further all-ray updates, terminal 502cf7ce | 3003.866415 |
| ebff7412 | Two more recorded updates with both curved charts released, 9d4b382f then 51f01202 | 2909.621099 → 2863.377978 |
| R474 field 5bf100c0 | Initial physical input | 2731.333000 |
| 5bf100c0 | First R474 registration 7708c7c9 | 2181.666201 |
| 5bf100c0 | Subsequent registrations 108c3298, eaa3392d, and 53cce18e | 2036.389766 → 1893.873110 → 1840.100753 |
| Frozen 53cce18e registration | New physical overlay 44922635 | 1769.079772 |

The ebff flat-only family reaches exactly the eighth grid’s unchanged curved-wall peak. The ensuing two ebff four-chart steps overcome it by changing the curved-wall material maps. The run requested four iterations. Before the executor replacement, its log and persisted fields confirmed two accepted iterations; no additional ebff update is included.

## Which geometry transfers

On ebff’s flat collars use $v=(r-1.02)/.1$ and $v\mapsto v+(v-.3)p(v)$, with separate 18-span clamped quintics. Both end two-jets of the displacement vanish. The two exact positive-curvature circles stay fixed pointwise, and their definite second forms transform by congruence under the material derivative. The final flat-only warp’s exact derivative is greater than .991199129820. The four-chart successor adds $x\mapsto x+p(x)$ on charts 5 and 0. Its endpoint jets still fix all equator labels. The initial ebff displacement witness remains greater than .1960089291073. Each material-only field has exactly ebff’s images. No full reach certificate for ebff follows from material re-registration.

For R474 the actual geometry is its trimmed native-plus-overlay family; a plain R435 positional archive is not its evaluator. On each flat chart only $r>r_c$ may move, where $r_c$ is the exact shoulder cap of R436. With $s=(r-r_c)/(1.12-r_c)$ use $s\mapsto s+p(s)$. Both shoulders $r\le r_c$ keep their original position and first jets. On curved chart 5 use $v=x$, on curved chart 0 use $v=1-x$, and set $v\mapsto v+(v-1/40)p(v)$. Thus the entire two negatively definite R474 circles are fixed pointwise, including all phases. Each spline has 28 spans, and the first and last three control coefficients vanish. The resulting space-time family is closed, $C^2$, and embedded, has $D<3.694493756$, material change divided by $D$ greater than .05013407636, and positive image separation by R474's own image/label conclusions. Its own reach remains unknown.

For controls $c_i$ and knots $t_i$, the derivative controls are $d_i=5(c_{i+1}-c_i)/(t_{i+6}-t_{i+1})$. The derivative of the flat coordinate map is at least $1-\max|d_i|$. For the two curved maps use $1-\max|c_i|-(39/40)\max|d_i|$. The exact dyadic/rational consumer gives strict derivative lower bounds .955987324629 for 7708c7c9 and .941551405980 for 53cce18e across the four charts. Hence the material maps are global increasing diffeomorphisms. The ten final 53cc Gram peaks were 1825.58968, 1651.03423, 1713.54685, 1825.62028, 1651.03423, 1713.54681, 1807.08582, 1840.10075, 1827.18497 and 1833.82669 ppm.

With the 53cc map frozen, the Cartesian code composes every candidate’s actual six jets with this map, keeping all equatorial spline controls unchanged. Its independently assembled starting peak reproduced 1840.10075269 ppm. A real full-position directional difference of .87456267256 agrees with analytic adjoint .87456225429. One accepted step gave physical identity 44922635 and measured Gram 1769.079772 ppm; its own triangle witness remained .1852200320823966 and its sampled signed band margins on curved charts 5/0 were .00150037522/.00148636492. These are fresh physical results. The earlier image-based geometric conclusions do not transfer to this new position without their own argument.

**R475 applies** to each 5bf100 registration and to the 44922635 physical overlay. The material maps keep both shoulders unchanged and the trimmed native physical correction vanishes with first derivatives at the same rim. R475 then precludes an exact fixed-53d $C^2$ limit of this class. The finite decreases in this section do not provide such a convergence sequence. Subsequent physical degrees of freedom must change the shoulder Cauchy trace. Simply pinning an exact rotational circle at a slightly smaller radius with nonzero latitude curvature would leave the uniqueness propagation in place.

## Reproducible commands

Use one OpenBLAS, OMP and MKL thread. Let S be the absolute topic scripts directory, G the literal R435 metric archive `275cc811`, P the ebff archive `e23a4a23`, N the R436 ZIP’s `positions/native.npz`, and R the [R474 repaired overlay](2026-12-02-2f975-fixed-r436-curved-repair-reproduction.md) `cae68c85`. The R436 ZIP’s `positions/metric.npz` is the same G. Use these registered source names or equivalent aliases preserving the adjacent imports.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python "$S/fdae-fixed-flat-meridian-registration.py" --scripts "$S" --parent "$P" --reference "$G" \
  --allow-parent ebff7412e4cd9957c748911a8f18ab11888ede5643eaa8085b789ca21341a661 \
  --out flat01 --spans 18 --trust .0009 --steps 4
python "$S/fdae-fixed-flat-meridian-all-rays.py" --scripts "$S" --parent "$P" --reference "$G" \
  --warm flat01/step-4.npz --out flat02 --max-slope .0004 --steps 6
python "$S/fdae-fixed-flat-meridian-monotonicity.py" flat02/step-5.npz
python "$S/fdae-fixed-four-chart-meridian.py" --scripts "$S" --parent "$P" --reference "$G" \
  --warm flat02/step-5.npz --out four --max-slope .00048 --steps 4 --threshold .5

python "$S/fdae-r474-marked-meridian.py" --scripts "$S" --native "$N" --parent "$R" --reference "$G" \
  --out warp01 --spans 28 --max-slope .0005 --steps 1 --threshold .72
python "$S/fdae-r474-marked-meridian.py" --scripts "$S" --native "$N" --parent "$R" --reference "$G" \
  --warm warp01/step-1.npz --out warp02 --max-slope .00055 --steps 3 --threshold .72
python "$S/fdae-r474-meridian-monotonicity.py" warp02/step-3.npz
python "$S/fdae-r474-composed-cartesian.py" --scripts "$S" --native "$N" --parent "$R" --reference "$G" \
  --warp warp02/step-3.npz --out xyz01 --expected-start-ppm 1840.10075269 \
  --temp-ppm 24 --step-ppm 110 --ell .019 --steps 1
```

| Calculation | Terminal coefficient SHA-256 | Terminal archive SHA-256 | Original stdout SHA-256 |
|---|---|---|---|
| ebff flat 4 | `68fa0d0ef9e7e8c4c07db0e6d5ee414ccf79b5cb87793c63979fd8d8221dfaea` | `b43a94240d084453fa60842f2aa599a0c911d60bc96718f4df52cd9403032875` | `585a2af01f5bbbc6b094ce4cfc7a3298f1ffcdba1da4e600c81714e6baedb592` |
| ebff flat all-ray 5 | `502cf7ce0bc195b6933f45d7df3dbe164d33acf7ddc6e6007e78f87aa1af791d` | `5d3762d71f8b717112b974b1b911f82649d5d56d854068c2b425c934b4421b25` | `14bc25a071eb78ba890e1fc5161cf122d40e932fba9c59c858aa4a6e3c3d0cb9` |
| ebff four-chart second position | `51f012029bef5ebb4e6c773ad2ee2989deb23ba5dde8ee7fefdc30bcb15bf310` | `d051f5d891e24fe7a97875e080c63766e0e18cc5547ae4b5f805c08ae79025e1` | `726641d72ac5983fef0aef2ad53298993391dd6c3e451de8946ea17d46b34c32` (recorded prefix) |
| R474 first registration | `7708c7c907fe97d7b897aa13424fa051dff9d8759eb1175a4dd28e87fc17a0af` | `e22a1e463c26990c8ea43d95bd2e1c0c64e53e0d2728973281bd011dc96bb846` | `ccfd97b4a50496a745a0f162861d6901ebab962a48a03c9003c5d570eae56db2` |
| R474 next three registrations | `53cce18eeebe74a0609b5fee7611797f3312dce5073e590ffa03a3d797b4c3de` | `4ed424074c453265d1a3affe230bb1801ed4102ded90df79014bafeb783f4a6b` | `31d9ba2e70e3bd82d40bae738b7ca4f5f8f9eb37aa34c06b3973d20ef35f7ee7` |
| New native overlay under 53cc | `6a0ab2542b965be95047f00a3e904c82848722526201e91272c6eab8fc3924ec` | `c95d4ab0c3ddf34898030834c385a2b019c22f62ee436e2df5c83701432763e4` | `8c7d2e21e95e6d2c8efe81f21c67769acb92f649349b7328161936e3af473435` |

The R474 search, exact warp checker, and physical composed solver sources respectively hash to `f0d41f6e47198010dfa7f85133b17a0477a458e3f452a8e7c749272ff91909be`, `62c43a8fb90b951de06cedd1aa7fd80084467ad37499c7e5e17a2432ed2b0a67`, and `400715bc0f04412675b982a4e3dad505fdef846592fc72de300e1ad00fd26a42`. Original stdout uses the actual scratch labels. New local labels alter stdout text.

## Preserved producer hashes

| Committed source | SHA-256 |
|---|---|
| `fdae-fixed-flat-meridian-registration.py` | `eccd0dbbe00b5fe7e95c5b6b367edfe43d3fbbfd7141dee47359377cc51a15e3` |
| `fdae-fixed-flat-meridian-all-rays.py` | `a3d832dd708f0cb214d8b6ef99bfb11f8ec0452825ec1aee17a6b4d4bc1665f5` |
| `fdae-fixed-flat-meridian-monotonicity.py` | `cefe2bb834eb5c5d6fe19bf81b18f068cddab7725296f80fd6626a0bceb172bd` |
| `fdae-fixed-four-chart-meridian.py` | `b59185d82da50d137ddc0ce294badfef8ffb1e970f643d1c3fa946a776e4d05e` |
| `fdae-r474-marked-meridian.py` | `f0d41f6e47198010dfa7f85133b17a0477a458e3f452a8e7c749272ff91909be` |
| `fdae-r474-meridian-monotonicity.py` | `62c43a8fb90b951de06cedd1aa7fd80084467ad37499c7e5e17a2432ed2b0a67` |
| `fdae-r474-composed-cartesian.py` | `400715bc0f04412675b982a4e3dad505fdef846592fc72de300e1ad00fd26a42` |

## Subsequent same-image tube inheritance

The subsequently completed [R474 tube proof](../results/R474-repaired-R436-curved-circles-and-embedded-family.md) concerns exactly 5bf100 and proves its all-phase reach at least .36945. Since 53cc and its preceding pure markings are global material diffeomorphisms with exactly those images, that same reach now transfers to them. The new physical 4492 and R9007/1683 images require their own tube arguments. This later result updates the earlier open reach statement for 53cc only.
