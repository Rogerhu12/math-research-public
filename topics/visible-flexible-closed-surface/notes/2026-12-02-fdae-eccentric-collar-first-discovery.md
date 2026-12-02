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

## Second actual input: soft curvature and speed penalties do not prevent collapse

The next field changes the input radii to .3 and 1.2, height to .08 and leaves the eccentric offset .2. It starts regularly, with independent sampled peak .7717667791 and maximum curvature 2.513982824. The producer now adds the actual signed second form in eight tangent directions, its analytic normal derivative, a curvature hinge at 2.9 with weight .3, and an upper radial-speed hinge at 2 with weight .25. The initial full directional derivative agrees with a centered difference to relative 4.05194e-10; the curvature hinge is initially inactive, so that comparison alone does not validate the active hinge derivative.

The actual 153-control solve uses 76×48 training sites, coefficient bounds ±.3, and 85 function evaluations. The mean-square objective decreases, but independent maxima worsen:

| Independent grid | Relative spectral peak | Max absolute curvature | Minimum area density |
|---|---:|---:|---:|
| 101×111 | .8213913080616262 | 4.125182398878206 | .02326524397749194 |
| 173×157 | .8215032638648937 | 4.159069889106945 | .023412609859339326 |

The first audit finds mean E between .00266030 and 9.69530. A soft upper speed bound leaves lower-speed collapse possible, and the penalized mean-square objective does not control the spectral maximum. This field is rejected; no metric is frozen from it and no proof claim is added. This is a second completed negative experiment, not an accepted successor to the first input.

Coefficient SHA-256 `99489e5002287ca8dc313573f1f161f8637529d5febb1fda1913737024d1a480`; archive SHA-256 `52457bf35f68616f49b6cddeaf031eb1cfed41e55af8432606e0da2ed5efd7c9`.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
python -u scripts/fdae-eccentric-annulus-discovery.py \
  --out eccentric-work/curved02 --inner .3 --offset .2 --height .08 \
  --spans 10 --degree 5 --radial 76 --angular 48 --evaluations 85 --bound .3 \
  --curvature-weight .3 --curvature-limit 2.9 --speed-weight .25 --speed-limit 2
```

The complete cylindrical-waist torus now supplies a separate closed input with exact seams, a fixed reference metric and real coefficient refinement. Work proceeds there in parallel while the R470 eccentric planar-cuff input remains unresolved.
