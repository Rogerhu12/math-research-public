# A whole-time focal obstruction after repairing the distant elliptic witnesses

The actual two-ended Cartesian successor **a575d412** repairs both distant curvature-sign obstructions of 7bc3327d. On the complete time interval, at the same two material radii $v=163/200$ and the same body angles, its physical Gaussian curvature is above .00084644529 on chart 5 and above .00005764860 on chart 0. The fixed-target curvature is positive there. The producer added meridian spline support at $.78<v<.85$, more longitudes and a positivity buffer on both edges of the curved elliptic band. Its full-nine-time, eleven-grid Gram peak was **1612.02202232 ppm**.

It also fails the required normalized reach at **every time**. On chart 0, at material $v=1/160$ and body angle $\theta/(2\pi)=116/381$, directed evaluation throughout the actual Bernstein hull gives
\[
 |\kappa_{\rm meridian}| =
 \frac{|(Y_x\times Y_u)\cdot Y_{xx}|}{|Y_x\times Y_u|\, |Y_x|^2}
 >3.2315879958.
\]
For a $C^2$ surface, reach is at most the reciprocal of the largest principal-curvature modulus. Euler's normal curvature formula bounds that modulus below by the displayed meridian normal curvature. On the same trajectory at material $v=7/10$ on chart 5, choose the two body longitudes $0$ and $\pi$. The difference of their projections on the rotated horizontal $x$ axis equals the sum of their cylindrical radial components. The $C_3$ symmetry obtains the second component at body longitude $\pi/3$. The same interval jet consumer gives this chord **greater than 3.22476095049** for every time. Combining both actual-field bounds gives
\[
 \operatorname{reach}(Y_t)/D < .09595917105
\]
at every time. The chord bound includes time zero, so it is a lower bound on the topic's fixed $D=\operatorname{diam}(Y_0)$. The curvature bound holds at every time. The same estimate also holds if a larger diameter over all times is used. The proof does not identify the actual reach.

## An observed repair of the focal spike

The eleven retained spatial grids and nine fixed-material times located the largest sampled principal modulus 3.23386067039 near chart 0's $v=.006268$, before the elliptic region included in the earlier dense generation sample. Another peak at chart 5's $v=.00948$ exceeded 2.772. The new correction **d97e5482** added every offending radial site from the three-phase eleven-grid pricing pass, its largest offending angular directions and the failures from the separate 1501-radius, 153-longitude signed atlas. The nonlinear observer subsequently retained all nine phases and eleven grids. The local Newton exchange used the exact native second-derivative control polygon as a second $L^1$ cost, alongside the $L^1$ amplitude. This penalized small coefficient changes capable of large unsampled bends. The complete generation maximum violation dropped from .56196086474 to .0000009120. This does not certify the child's reach.

| Physical measurement | a575d412 | d97e5482 |
|---|---:|---:|
| Joint complete Gram peak, nine phases × eleven spatial grids | 1612.02202232 ppm | 1641.40648968 ppm |
| Largest sampled absolute principal curvature on the same grids/times | 3.23386067039 | 2.67526172495 |

A separate 1801-radius, 165-longitude $t=0$ audit with $K_g>10^{-7}$ found no wrongly oriented elliptic samples on either flat chart or on curved chart 5. On curved chart 0 four radial samples from $.0216667$ through $.0233334$ still had an indefinite second form, the minimum physical $K_X$ being about −.00011667. A further nonlocal defect occurs at the actual equator, where the original fixed-position mask also fixes the entire two-jet. The separate equatorial note addresses this logically independent obstruction. Neither continuous Gram control nor a reach lower bound follows from the finite d97e measurements.

## Reproduction

Use the same `COMMON` array, base, metric file and 53cc registration as in the [7bc reproduction note](2026-12-02-fdae-fixed-multiband-physical-restoration.md). Set `S` to the absolute topic `scripts/` directory. The predecessor production command and signed tests are also recorded in [R9016](../results/R9016-six-crossings-new-obstructions-and-own-temporal-geometry.md). The material, phase and spatial grid identities are unchanged.

```sh
B=7bc3327de6e1bf35bc4b3ec9e7370704f156f12409410f69ac869cbb51b0539f
F=a575d412d8822108aabc697020f70a79e24f5d024626d19bd6861cb027aee9f9
G=d97e54824b8e4010c8bf6e65495a23ac06f6043da481bca357482e50bd2a879d
python -u "$S/fdae-r476-twosided-cartesian.py" "${COMMON[@]}" --warm r476-band04/restored.npz --allow-warm "$B" --out r476-band05 --times 1 --angles 114 --curved-lines 50 --flat-lines 36 --rounds 25 --cuts 240 --coefficient-cap .0008 --second-trust .8 --extra-modes 1 2 3 4 5 6 7 9 12 --target-floor .0000001 --curvature-cap 2.684 --gram-cap .00165 --gram-weight 24
python -u "$S/fdae-r476-temporal-signed-full.py" "${COMMON[@]}" --field r476-band05/restored.npz --allow-field "$F" --out r476-band05/far-directed.json --arc 2560 --angles 774 --test 5 163/200 48/387 --test 0 163/200 47/387
python -u "$S/fdae-r476-reach-obstruction.py" "${COMMON[@]}" --field r476-band05/restored.npz --allow-field "$F" --out r476-band05/reach-obstruction.json --arc 2560 --angles 762 --test 0 1/160 116/381 --test 5 7/10 0
python -u "$S/fdae-r476-shape-sites.py" "${COMMON[@]}" --field r476-band05/restored.npz --allow-field "$F" --out r476-band05/shape-sites.json --cache r476-grids --times 3 --new-grid 1069 211 .6289 --curvature 2.665 --metric .00152
python -u "$S/fdae-r476-band-witness-atlas.py" "${COMMON[@]}" --field r476-band05/restored.npz --allow-field "$F" --out r476-band05/witness-atlas.json --radial 1501 --angular 153 --positive .0000001
python -u "$S/fdae-r476-observer-feedback.py" "${COMMON[@]}" --warm r476-band05/restored.npz --allow-warm "$F" --out r476-band06 --times 1 --angles 96 --curved-lines 43 --flat-lines 25 --rounds 22 --cuts 170 --coefficient-cap .0007 --second-trust .95 --extra-modes 1 2 3 4 5 6 7 9 12 --target-floor .0000001 --curvature-cap 2.675 --gram-cap .00164 --gram-weight 24 --bend-price .9 --sites r476-band05/shape-sites.json --atlas r476-band05/witness-atlas.json --max-extra-angles 16
python -u "$S/fdae-r476-streaming-sites.py" "${COMMON[@]}" --field r476-band06/restored.npz --allow-field "$G" --out r476-band06/observer.json --times 9 --new-grid 1069 211 .6289 --curvature 2.665 --metric .00152 --gauss .04 --pool 120
python -u "$S/fdae-r476-band-witness-atlas.py" "${COMMON[@]}" --field r476-band06/restored.npz --allow-field "$G" --out r476-band06/witness-atlas.json --radial 1801 --angular 165 --positive .0000001
```

The a575 physical archive SHA-256 is 8e25a7f5516d3780f5977cd7410fd1e981449cfa2fe524ea96b68bb0d8ffd360. The d97e physical archive SHA-256 is 28d74cbee2e48da54df5fdaa671105119aa96cae35cd77d7723e8a3d24438038. Every quantitative claim above refers to the named literal field.

| Reproduction source | SHA-256 |
|---|---|
| r476_twosided_cartesian.py | 7646653f477c4fa65e196f3b92888b05ce5fa23f927c83fb9725eb1fb9d9ba70 |
| r476_reach_obstruction.py | 4bb93300602f5e20e424749fd8539eb7e9a2ac83cd74703aebdb1c933906e066 |
| r476_shape_sites.py | 2c61e9ca8b78652dcb449599cfd3a0686d1c41e4ba0053b2d22e943730ebdccd |
| r476_band_witness_atlas.py | 2edd0dd492188e1da476ff8229861fcb84513f02fe84b19ad8572aa3a46f240c |
| r476_observer_feedback.py | 52fae9d4b2aa743c19dfbfcc91caaa4d34ae21ad2d7d656c769773712a545119 |
| r476_streaming_sites.py | 3c5899432b28efd8a7bbb9dec58a7dcf046837bdc3423217622116cc092f21d5 |

The six new sources are published under `scripts/fdae-r476-*.py` using the hyphenated version of the table names. They have the identical file digests shown above; their import shims support these published names. Generated position, atlas and observation files are regenerated and are not stored in the repository.
