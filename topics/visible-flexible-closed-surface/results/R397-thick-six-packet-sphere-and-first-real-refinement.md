# R397. Thick six-packet spheres and a first strict refinement of the complete fixed metric

Session Astra-visible-flex-3f95e8ce-20261129, 2026-11-30 UTC.

For the exact six-packet family with $w=1/100$ and $\theta=83/2000$, put the original static shell metric on the unchanged exterior. On the moving rectangle let $g$ be the arithmetic mean of the 48 exact native first forms at $t=j\pi/48$, $0\le j<48$. The first two jets of the material patch glue to the old plane. The exact family satisfies
$$
\frac{\operatorname{reach}(X_t)}{D}>.10091083,\quad
\frac{d_H(X_0,X_\pi)}{D}>.05070413,\quad
\frac{\operatorname{diam} H}{D}>.203707,\qquad \delta_E>0.
$$
Here the same proper rigid choice of frame fixes an open strip $H$ pointwise throughout the motion. The native marked complete relative Gram error obeys
$$
8.921101490400970\,10^{-6}<\sup_{x,y,t}\|g^{-1/2}(I_t-g)g^{-1/2}\|_2<9.856368\,10^{-6}.
$$
In particular the bare field has a genuine position defect for the challenge. Its lower bound also applies to every time-independent positive definite comparison metric with this marking.

## Full positions and thickness

The horizontal convex top has support $.012$ plus the rotational convolution of the support of the hull of $(\pm.38,\pm.04),(0,.67)$ with the normalized density $(1-(u/.002)^2)^6_+$. Two reflected rounded normal quarters of arclength $.18$ attach it to its bottom. The proof of the exterior support $>.1139403454$, $D<1.060342026$ and $|\kappa|<8.950406421$ is in the [shell note](../notes/2026-11-30-3f95-strong-six-packet-outer-shell-and-volume.md).

Write $v=\theta p\,\operatorname{sgn}(y)\cos(t+2\pi j/3)$ in pair $j=0,1,2$, with pulse $p$ and envelope $a$ as in the [inlay note](../notes/2026-11-30-3f95-strong-all-phase-six-packet-inlay.md). Put $\lambda=1+bq$, $q=4p(1-p)$, with $b$ the exact ratio $\int(1-\cos(av))/\int q\cos(av)$. The longitudinal map has $\gamma_y=\lambda(\cos(av),\sin(av))$, $\gamma=(-3w,0)$ at the left edge, $U_y=\gamma_a\cdot\gamma_y$, $U(-3w)=0$, and $P=(x-a'U,\gamma)$. It is one-to-one by the horizontal determinant $>.998698$ and identity boundary. The normal has $|n_x|<.001834920$, $|n_y|<.041537472$. Directed bounds for both signs of the second form give $|\kappa|<9.345$ over every phase and material point. Every signed offset of radius $<.107$ is a transverse radial covering about $(0,0,-h)$, $h>.1139403461$. The connected sphere covers once; the offset radii strictly increase on each ray. This proves whole reach $\ge.107$. Enclosed volumes at $0,\pi$ are strictly different since the top projection is identical and the nonzero graph has opposite signs. This excludes all rigid motions including reflections. On the exact holding platform $a=p=1$, $q=0$; its frame rotates through $2\theta$. The bottom point at $y=.67$ lies below the terminal bottom supporting plane in that frame by $>.05376372415$.

## Whole exact metric

The full proof of the scalar remainder estimates and the finite interval coverage is in the [Gram note](../notes/2026-11-30-3f95-strong-six-packet-continuous-gram.md). The principal residual in $E$ has one temporal Fourier mode. With $\mathcal A=\int \theta p\,\operatorname{sgn}(y)e^{2\pi i j/3}dy$ and $\mathcal D=\int(y-s)\theta^2p(s)^2 e^{4\pi i j(s)/3}ds$, it is
$$\Re\left[e^{2it}\big((aa''+(a')^2)\mathcal D-\tfrac12aa''\mathcal A^2\big)\right].$$
The mean of this term at the 48 specified phases vanishes. On 512 by 384 boxes the exact amplitude is $<9.100905\,10^{-6}$. The remaining scalar errors in $E,F,G$ have absolute bounds $7.139755\,10^{-7},3.978313\,10^{-8},5.296559\,10^{-8}$. The frozen form is uniformly positive with least eigenvalue $>.9998271086$. At $(156/625,0)$ two physical phase values separated by $\pi/2$ have $E$ respectively below $.999991078918401$ and above $1.000008921121381$. The exact normalized difference, computed before decimal rounding, gives the stated lower bound by applying any putative relative error $\epsilon$ to the same $x$-direction at both phases.

## Reproduction

Run the exterior and inlay scripts named in the two geometric notes, then run `python 3f95_strong_packet_whole_gram.py` and `python 3f95_strong_packet_two_phase_point.py`. The sample geometry's three binary STL files were generated with `3f95_strong_six_packet_meshes.cjs`; each has 32,386 vertices, 64,768 faces and 3,238,484 bytes. Their SHA-256 digests in initial, middle and terminal order are

- `27d8757e945f1021481dd0d5946f62cc7f34545c52e30542a3088103057eb9b1`
- `833eef1070e5c728d8a048bfce0b00563c79e4a1ef97602860888016beae28a3`
- `803a2e5c0fb8e08e3c18e855a73edc4227ab0e1ab50d4fac4904ac8110237ca6`


## First actual fixed-metric position refinement

The same exact complete $g$ is retained on the entire material sphere. The actual two-step quintic XYZ correction `8be00b6c3b331b2a7b2152be92266d35b39ba730da64d0fb2f9f55f01d9f0e8b`, with coefficient tensor SHA-256 `58336dcf781ddcabae5a667ce7a8063da8bba5a9d509dbbcf5d88f46dadd3eeb`, has its own complete proof in the [successor note](../notes/2026-11-30-3f95-strong-six-packet-first-real-whole-successor.md). The original physical seed, frozen metric, time interval and material identification remain fixed. The correction is zero through its second spatial jets on each outer seam and on the original holding platform. On negative $x$ its Cartesian components extend by $(-\Delta X,\Delta Y,\Delta Z)$.

| Exact actual family | Complete relative Gram error | Own reach | Own diameter upper bound | Held whole-image lower bound | Fixed $H$ diameter |
|---|---:|---:|---:|---:|---:|
| Bare six-packet sphere | $(8.92110149,9.856368)\times10^{-6}$ | $.107$ | $1.060342026$ | $.05376372415$ | $.21599979$ |
| Actual two-step XYZ successor | $(5.61196467,8.1624600)\times10^{-6}$ | $.107$ | $1.060346368$ | $.05376372415$ | $.21599979$ |

The successor's full-domain upper bound is strictly below the bare family's achieved pointwise lower bound. Its own normal-offset proof retains $\operatorname{reach}/D>.1$, held ratio $>.05$, $\operatorname{diam}H/D>.2$ and all-time embedding. The two endpoint enclosed volumes differ by $>7.6603169\times10^{-7}$; hence $\delta_E>0$ even when reflections are allowed.

The new sharp lower bound comes from the exact rational material point $x=590587/5000000$, $y=16733/2500000$, phase $(\cos t,\sin t)=(63/65,16/65)$, and direction $(1,1/50)$. All 48 reference phases and the actual binary spline derivatives are evaluated with directed enclosures. This lower bound also documents the small peak missed by the original three finite observers; their smaller sampled maxima are not substituted for the continuous error.

The successor's own three generated STL files each contain 32,386 vertices and 64,768 faces, occupy 3,238,484 bytes, and share 207 fixed grip vertices. Their full hashes and reproduction commands appear in the successor note. Source programs are retained; reproducible arrays, meshes and numerical receipts are not Git payloads. The first strict full-domain refinement is established, but the $10^{-6}$ tolerance and continuing fixed-problem convergence remain open.
