# R9016: Six physical crossings, two new obstructions, and the whole-time geometry of the actual 7bc trajectory

Start from the fixed 53d target, unchanged 53cc registration and the independent quadratic Bernstein-time Cartesian controls of the cbc trajectory. The two intermediate physical fields 96ae and 5878 are described in the preceding physical restoration note. On the next actual field **7bc3327d**, interval evaluation at **every Bernstein time** shows positive Gaussian curvature at each of the six material radii and body longitudes where cbc had strictly negative Gaussian curvature at every time.

| Chart | Material $v$ | Body $\theta/(2\pi)$ | Upper $K_X$ on cbc | Lower $K_X$ on 7bc |
|---:|---:|---:|---:|---:|
| 5 | $4/125$ | $43/381$ | −.02000565189 | .00076039972 |
| 0 | $1/32$ | $86/381$ | −.02084256412 | .00257111851 |
| 0 | $17/1000$ | $38/127$ | −.03074457455 | .00100854595 |
| 5 | $3/200$ | $3/127$ | −.03361883322 | .00064901989 |
| 4 | $47/100$ | $67/381$ | −.0004553032701 | .00009995523 |
| 1 | $23/50$ | $124/381$ | −.0002113352104 | .00034673380 |

For each row the material longitude at time $t$ is $u=\theta+\pi t/3$. The target's Gaussian curvature is independent of longitude, and strictly positive at all six original material radii. Both signs are certified on the actual three-slot time tensors using directed interval jets, the full mixed second form, rational evaluation of the fixed material warp and exact Bernstein convex-hull bounds. The consumer encloses the true meridian arclength with interval speed integrals and composite midpoint remainders. The finite generation solver uses a separate piecewise 32-node Gauss–Legendre arclength rule.

## Physical Cartesian correction and ray constraints

Let $Y$ be the updated field, $V=Y_x$, $U=Y_u$, $n=-V\times U$, and write $n_0,V_0,U_0$ for the input field. For a unit coordinate ray $(p,q)$, set $a=p/|V_0|$, $b=q/|U_0|$, $W=a^2Y_{xx}+2abY_{xu}+b^2Y_{uu}$ and $T=aV+bU$. The oriented shape numerator is $\sigma n\cdot W/|n_0|$. Its derivative uses
\[
 dn=-dV\times U-V\times dU,\qquad d(n\cdot W)=dn\cdot W+n\cdot dW.
\]
The two shape-operator gates are $(\kappa |n|\,|T|^2\pm n\cdot W)/|n_0|$. Their derivatives include $d|n|=n\cdot dn/|n|$ and $d|T|^2=2T\cdot(a\,dV+b\,dU)$. For the relative first-form gates use $a'=p\,\phi'/\sqrt{E_g}$, $b'=q/\sqrt{G_g}$ with the exact numerical derivative of the fixed meridian warp. The two ray values are $\epsilon\pm(|a'V+b'U|^2-1)$. This includes $V\cdot U$. The exchange prices the negative eigenray of the actual symmetric pair or branch matrix; re-evaluation on complete sampled rows uses the **nonlinear** physical position. Five centered direction tests at a nonzero probe had maximum normalized discrepancy $7.774\times10^{-12}$.

The generation mesh had 42 cyclic-sector longitudes with all six witness body directions inserted, two time endpoints, and four complete radial chart intervals with additional spacing around the previously known defects. There were 15 exchange updates. The smallest joint priced margin improved from −.01207730280 to −.000000386496. The signed branch guard subtracted a latitude-dependent positive offset, and the reported final signed minimum is the residual *after* subtracting that guard. Of the 19 cyclic scalar polarizations, frequency 0, both polarizations at frequencies 1–7, 9 and 12 were free. All three time coefficients received the same new correction, maintaining physical time dependence. The maximum scalar coefficient increment was .000104186405.

## The unsolved positive-curvature regions

An independent survey at $t=0$ used 1001 base meridian points, the rational witness radii, 129 angles per 120-degree cyclic sector and threshold $K_g>10^{-7}$. Both flat charts had the expected positive-definite orientation on every one of their 472 eligible radial samples. The minimum normalized eigenvalue across both flat charts was positive and exceeded $.00000298$. Curved charts still contained indefinite samples near $v=.015$, $.021$ through $.025$, $.032$ through $.033$ and at a **different remote edge** $v=.815$. The minimum sampled $K_X$ there was about −.00507111 on chart 0 and −.00311962 on chart 5. Angular refinement therefore prevented a false claim of a complete correct branch, including at the old central $v=.025$ circles. A successor needs variables at both remote and inner ends of the curved elliptic strip and a true-angle exchange guard before any whole-band certificate is possible. The six certified crossings do not imply curvature bounds between them or an exact realization.

At the remote end an independent **whole-time interval** evaluation provides two further strict obstructions for this same 7bc field. At material $v=163/200$, chart 5 and body angle $\theta/(2\pi)=48/387$ have $K_g>.00316863134$ and $K_X<-.00304827701$. On chart 0 at the same material radius and body angle $47/387$, $K_g>.00192581019$ and $K_X<-.00495116222$. For either chosen physical time, continuity of the Gaussian-curvature functional in immersed spatial two-jets excludes an exact fixed-53d immersion in a sufficiently small $C^2$ neighborhood of that time slice. This statement leaves other physical positions and larger deformations open.

## Whole-time geometry and the cost in principal curvature

The literal time tensor, R436 physical parent and frozen 53cc registration pass a separate rational global geometry consumer. The whole family is closed, $C^2$ in space, embedded at every time, and has $D<3.695310241$, $\delta_{\rm mat}/D>.05012299915$ and endpoint image witness $>.1578636090$. It preserves the equatorial witness controls and the positive third-harmonic shoulder polynomials. These estimates require no elliptic circle assumption.

The true observer on all nine times and all eleven retained spatial grids found a full relative Gram peak of **1607.78166200 ppm**, down from **1704.87968395 ppm** on 5878. The largest observed absolute principal curvature rose from 2.708079179 to **2.940347638**. Thus the actual price of the six signed Gaussian crossings included larger focal curvature on an omitted site; the training cap 2.685 does not hold on the retained audit grids. No reach bound for this child follows from the embeddedness transfer.

## Reproduction

Use the same $P$, $S$, and COMMON bash array as in the 96ae/5878 note. The observer and source use the literal physical parent, fixed reference and map identities.

```sh
python -u "$S/fdae-r476-allband-cartesian-pricing.py" "${COMMON[@]}" --warm r476-band03/restored.npz --allow-warm 58788677eee2d463a0822e4800e16d5e1d7d774235d60cb3594bcbd31c16a990 --out r476-band04 --times 2 --angles 42 --curved-lines 47 --flat-lines 39 --rounds 20 --cuts 160 --coefficient-cap .0006 --second-trust .7 --extra-modes 1 2 3 4 5 6 7 9 12 --target-floor .0000001 --curvature-cap 2.685 --gram-cap .0016 --gram-weight 24
F=7bc3327de6e1bf35bc4b3ec9e7370704f156f12409410f69ac869cbb51b0539f
python -u "$S/fdae-r476-temporal-signed-full.py" "${COMMON[@]}" --field r476-band04/restored.npz --allow-field "$F" --out r476-band04/six-directed.json --arc 2560 --angles 762 --test 5 4/125 43/381 --test 0 1/32 86/381 --test 0 17/1000 38/127 --test 5 3/200 3/127 --test 4 47/100 67/381 --test 1 23/50 124/381
python -u "$S/fdae-r476-temporal-signed-full.py" "${COMMON[@]}" --field r476-band04/restored.npz --allow-field "$F" --out r476-band04/far-directed.json --arc 2560 --angles 774 --test 5 163/200 48/387 --test 0 163/200 47/387
python -u "$S/fdae-r476-band-atlas.py" "${COMMON[@]}" --field r476-band04/restored.npz --allow-field "$F" --out r476-band04/atlas.json --radial 1001 --angular 129 --positive .0000001
```

The independent whole-time geometry command is

```sh
python -u "$S/fdae-r476-temporal-embedding.py" "${COMMON[@]}" --original "$P/field.npz" --release r476-band04/restored.npz --out r476-band04/geometry.json --arc 2560
python -u "$S/fdae-r476-time-audit.py" "${COMMON[@]}" --field r476-band04/restored.npz --allow-field "$F" --out r476-band04/audit.json --cache r476-grids --times 9 --new-grid 1069 211 .6289
```

The independent geometry consumer SHA-256 is 9e69e0acb1e0ebd7c8e23c3a13cae589f2d3f068f1c748de7926f005d4e8345c.

Native tensor SHA-256 is 7bc3327de6e1bf35bc4b3ec9e7370704f156f12409410f69ac869cbb51b0539f. The archive SHA-256 is dd9b36538beb82a879c0caa19fff7318500b31771dc64bfcc65f0b08c56c310f. The full Cartesian producer SHA-256 is 657909c05a5e24a10df5e155cf446855b8d1ee08e91d7b106d185c012e3cb89c. Directed and radial survey receipts are r476-band04/six-directed.json and r476-band04/atlas.json.


## Proof of the continuous-time claims

The predecessor and coefficient identities, exact target, and full material transformation are fixed by R9013. In every chart, differentiate the actual finite native spline/Fourier map before extracting its first and second forms. The fixed material radius is evaluated by exact rational de Boor arithmetic. For body angle theta the original material longitude is theta+pi t/3; the exterior rotation has no effect on Gaussian curvature. For each spatial jet the three Bernstein coefficients bound the entire time interval by their convex hull. The normal cross product, complete mixed form and Gaussian ratio are then evaluated with outward interval arithmetic. In particular K=(LN−M²)/(EG−F²), and the independently positive denominator makes each displayed strict sign an assertion about the physical immersion. The strict six positive lower bounds and two negative upper bounds are obtained on that full time box, not by interpolation between observed phases. The original 53d target has the corresponding strict positive lower bounds from the same rational material labels.

At either of the last two points a small spatial C² perturbation keeps a positive metric determinant and keeps physical K negative. An exact isometry to the positive-K fixed metric is therefore excluded in that neighborhood by Gauss's equation. This is a local exclusion around each time slice; it is not a lower bound for the C⁰ metric error and does not exclude other physical branches.

For embeddedness the separate consumer converts all three actual Bernstein controls into the native even/odd cyclic position components, verifies the shared parent and material-map identities, and computes exact rational B-spline bounds for the displacement and both first spatial derivatives relative to the previously certified parent. Let epsilon and L be its uniform position and intrinsic derivative bounds. The checked conditions are 2L<1 and 2epsilon<.370. The local tubular chord estimate of the parent then gives separation of nearby distinct points by the factor 1−2L; pairs outside that neighborhood are separated by the 2epsilon bound. The same inequalities hold for every convex combination of temporal controls. The globally matched spline charts and unchanged cylindrical seams retain C² regularity, and temporal polynomials give continuity in spatial C².

The exact zero controls touching the equator keep the original material witness curve fixed. The material witness lower bound is divided by the new actual diameter bound, not by the parent's diameter. The two preserved regularity marks and the strictly positive endpoint image witness then give delta_E>0 under all Euclidean isometries, reflections included, by the established marked-image argument. These are precisely the hypotheses checked independently of elliptic-circle or focal-curvature assumptions. None supplies a reach bound for 7bc.

The two intermediate fields, exact axial affine identity, physical ray derivatives, original-grid observations and their producer identities are preserved in [the preceding physical restoration note](../notes/2026-12-02-fdae-fixed-multiband-physical-restoration.md). New sources are in ../scripts with the fdae- prefix used in the displayed commands. The full time signed consumer is the unchanged R9013 source. Numeric generation is not substituted for either directed proof.
