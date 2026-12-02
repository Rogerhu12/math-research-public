# Eccentric circular collars: first actual discovery and curvature failure

**Numerical evidence / failed input.** The conditional exact closed construction is [R470](../results/R470-eccentric-cuff-exact-closure-and-reach.md). The annulus required there has not been built.

The new producer fixes two open planar collars with radii .65 and 1.2, horizontal center offset .2, and height difference .3. The position is a Cartesian reflection-symmetric Fourier series in angle and a degree-five B-spline in the radial variable. All correction two-jets vanish at the ends of the active interval [.08,.92]; outside it the stated exact planar collars remain. The three radial mean Gram entries vary with the field during discovery. The relative target suppresses all nonzero angular Gram components and the mixed term, not merely a latitude length. No result here is fixed-g refinement.

First actual space: 10 radial spans, angular degree5, 153 scalar controls, 36×40 training sites; bounds ±.5 on each control. The complete mean-metric derivative agreed with the actual central difference by relative 2.88581640456e-10. The initial dense peak was 0.554700195566, sampled maximum absolute curvature 14.0013909687.

After 65 nonlinear function evaluations the training mean-square was about 1.8167e−5. Independent observations exposed substantial unresolved error and curvature:

| Radial × angular grid | Full relative spectral peak | Max absolute principal curvature | Sampled diameter lower |
|---|---:|---:|---:|
| 101 × 111 | 0.0466490131596 | 235.187642666 | 2.56927380023 |
| 173 × 157 | 0.0655334124107 | 626.95977477 | 2.56656180969 |

The independent peak grows on refinement and the curvature spikes are fatal to the proposed thickness at this field. The radial mean E reaches about 83, so relative metric minimization has also spent excessive material speed. This field is rejected as an R470 input. Its data remain useful only as a failed search. The next solve must enforce actual curvature and radial speed while allowing real changes in the meridian and angular position. A smaller-height/wider-radial initial profile was checked for a regular low-curvature starting point before those constrained solves.

Field coefficient SHA-256 `a76e48f3bbbaa2deb9232c159bec1cdc8c03cadf3ee4455456336171c0ae3eba`; NPZ `093171324eb1966988d3b4017841beebc6fd3433a5ee5b1c04024bea8a579112`. Producer `39f5f399ad5949ea8daacc1633c47d8f85546871e853a64b30ea1b104b02ccae`; scalar log `f4143cc789400ed57bc88bffa5faffaf965ba3085fd9065b26f63b664d062a94`. Output is local `eccentric-work/pilot01/field.npz`; only producer, parameters, scalar findings and hashes enter the repository.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
python -u scripts/fdae-eccentric-annulus-discovery.py \
  --out eccentric-work/pilot01 --evaluations 65
```

The benchmark's complete diameter must include both cap extensions. R470 includes the necessary bound D≥2R+2reach for a flat collar circle; it rules out the first informal D≤2.6 choice at outer radius1.2 and 10% reach. The corrected conditional benchmark uses D≤3.2 and reach>.32. Neither benchmark supplies the missing geometric input.
