# R2082. Four successive orders at fixed reference and fixed marked coordinates

**Numerical evidence on four full spatial sections.** Hold the original [R2042](R2042-a-half-turn-projection-of-the-full-rational-film.md) section 3 initial immersion and its entire metric fixed. Also hold the initial time interval and the prescribed waist coordinate at the four indicated times fixed. The body here includes the original analytic seed. The finite quintic replacement of R2074 is a distinct motion.

## Exact mark elimination and objective

At a fixed time add to the old field the R2042 linear position space with coefficients $z$. Let $b$ evaluate the horizontal first component of the waist correction at angle zero. The other two components vanish there by symmetry. Choose $i$ maximizing $|b_i|$ and use
$$
                z\longmapsto z-e_i(bz)/b_i
$$
on the first coordinate block. Multiplying the field matrix by this projector is a rank-one correction and annihilates its column $i$. This preserves both opposite marks, including through a spatial lift by matching the original polynomial coefficients in the larger kernel.

For reference entries $(E,F,G)$ write $c=F/E$, $h=G-Fc$ and use the actual signed differences $d,w,f$ of the radial, mixed and angular entries. Put
$$
 B=\left(d/E,\ \sqrt2(w-cd)/\sqrt{Eh},\ (f-2cw+c^2d)/h\right).
$$
Its norm is the relative Frobenius norm in an orthonormal frame of the initial metric. Fit $B\sqrt{1+|B|^2/\eta^2}$ with the two soft principal curvature penalties in the source, starting at absolute curvature 3.012. Test the true operator norm on a separate grid. Each initial reference is evaluated directly from the original state at zero.

Use [first.py](../scripts/r2082/first.py) and [higher.py](../scripts/r2082/higher.py), each of which emits the source for the R2042 environment. Sections 0 through 3 in time order, WORD 0 and PART waist. The original state is archive 16522564566 of R2042 at update 118. Run 48792675490 at fccce0fbe696e8677c3e32fc922fc68302ac556c failed on the initial scalar coordinate readback before any step. Run 48794001692 at 61bd84385542ad805b8e1080ad97692d6fd05e5d corrected the index and performed the first two levels. Run 48794850909 at 503685ac36c2a28da3ea042b17500335c4ac86e2 lifted each saved second-level state and performed levels three and four. The scalar coordinate differed by less than $10^{-14}$ from the original in all final checks.

| $D,M,K$ | Fitted counts | $\eta$ in ppm | Update limit | Independent counts |
|---|---|---|---|---|
| 26,23,12 | 55,36,37 | 2 | 44 | 192,94,384 |
| 33,31,16 | 70,42,47 | .4 | 32 | 192,94,384 |
| 41,39,21 | 87,55,61 | .2 | 33 | 206,111,448 |
| 49,49,25 | 101,65,75 | .1 | 28 | 206,111,448 |

The first level at $.75$ stopped after 31 accepted steps on failure to decrease. All other levels used their full limits. All measured maxima below are in ppm except the first two columns and the final curvature.

| Time | Mark | Original | 23 | 31 | 39 | 49 | Final absolute curvature |
|---|---|---|---|---|---|---|---|
| .25 | 1.205323 | 18.605 | 5.926 | 3.817 | 3.269 | 2.893 | 2.9655 |
| .50 | 1.036016 | 21.612 | 6.394 | 2.849 | 2.393 | 2.273 | 2.9372 |
| .75 | .864998 | 11.980 | 4.511 | 1.493 | .664 | .540 | 2.9499 |
| 1 | .704993 | 17.267 | 7.628 | 2.024 | 1.383 | 1.035 | 3.0148 |

At order 49 the worst point in each section lies on the disk. The respective normalized radii are .83205, .80605, .79252 and .73523. At time one the three individual normalized peaks are .62521, .50298 and .98543 ppm while the full operator exceeds one ppm. At $.75$ the individual peaks are .26040, .19530 and .49335 ppm. Separate section fits do not produce a continuous solution, and neither level-to-level decreases nor the single low peak establish convergence to the solver tolerance.

Intermediate ZIPs by section with SHA256

- 16525584810  e2559a7373db2e5b87f6bd004ccd1172e4c910eed65f6e37300dc25189fae049
- 16527476260  724fbc43ebe7bdef2a91ecec655ac6ce15d1839e10faa044bb65f5201f7224c1
- 16526848953  7d6b0fe3b147cb7eb67b09e7bbdcc0cc5d6b3dd496a12445f45d2a251a2d3c76
- 16527105880  62ba4b7e9217fb6e1ce00fe73a8644e142fe5111a1e601da5c3c1473b6b2f31f

Final ZIPs in the same order

- 16528661007  5ee1399478ecc0c46de4f8015d30be17c42d5b2e3c0578e37a88478a78430efa
- 16528416648  eb50233ea36aa09f90ca2f561bf2f144c597ad9cd6902c77555887e6162df25e
- 16527098218  72bdd9ea656c554620934673138f01f3dea1e117760568c34deb1fef768a9850
- 16528385831  f4741ab6ae56329f3b7f59c745db587d44edaa69dfa73ee7ccb68c7bd0a9cba2
