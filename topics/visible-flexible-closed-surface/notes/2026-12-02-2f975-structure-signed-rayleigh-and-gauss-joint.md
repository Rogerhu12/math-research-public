# Signed Rayleigh descent and simultaneous six-jet compatibility on the b708 waist

Both runs begin at the [nested b708 field](2026-12-02-2f975-structure-nested-seven-grid-steps.md). Every physical candidate has its own rotational metric $E\,dv^2+G\,du^2$ on the active region. The four fixed marks lie on the same unmodified static collars. The seven retained Gram observers are 256×61, 293×75, 521×91, 731×123, 519×89, 559×101 and 1041×147.

The [optimizer](../scripts/2f975-structure-free-rayleigh.py) differentiates the actual signed Rayleigh eigenvalue through both physical tangents and their two moving angular means. Put $x=V/\sqrt E$, $y=U/\sqrt G$ and $T=px+qy$ at a unit extremizing direction $(p,q)$. The eigenvalue varies by $2T\cdot (p\,dx+q\,dy)$, with $dx=dV/\sqrt E-x\,dE/(2E)$ and $dE=2\langle V\cdot dV\rangle$, and the analogous formula for $dy$. The 36-channel solves act on 513 radial rows. Each accepted update lowers the combined peak checked nonlinearly over all seven meshes.

## Signed Rayleigh branch

| Step | Coefficient SHA-256 | Worst sampled Gram (ppm) | Worst sampled absolute principal curvature |
|---:|---|---:|---:|
| 0 | `b708efd7661925878f0e3076fa8c3e4c7656057493e80a72a4c139095fc567c0` | 15.479781 | 2.699271301 |
| 1 | `93aca51b50b8d1d9f94070005b90941a853cab9078b6c8329bb8bc61da03a907` | 15.477280 | 2.699335776 |
| 2 | `a450ca4fba929bcf4c1b1a9e2412f49c1bbdb689e4a32b37c7be4fa0c431b04b` | 15.161810 | 2.699286173 |
| 3 | `31df924e2200dc0356c037aa301ae98ebf1551a9b2662b08c4286429283d07e2` | 15.024238 | 2.699298629 |
| 4 | `f456a5763154ed39bb51bfb725e0734d7d805a7716095e641ef14c945daab277` | 14.461543 | 2.698977853 |

The worker was killed after step four, before an outcome for step five. The fourth archive SHA-256 is `3c0ddf51d373bf93d3f0c16ad8b991df3575a9d36d898683b088f356706ebd92`. The last seven peaks in order are 12.005487, 12.356261, 12.154119, 13.266754, 12.234371, 12.329388 and 14.461543 ppm. On the independent 1041×147 observer, the maximal error in physical Gaussian curvature relative to the curvature of the true rotational mean increased from 0.9314090504 to 1.2422190520. The positive-mean/negative-physical conflict increased from 0.0247505474 to 0.3142923223.

## Simultaneous Gaussian and signed Rayleigh branch

The [Gaussian covector](../scripts/2f975-structure-spatial-gauss-pricing.py) differentiates the physical shape determinant and the curvature of $E\,dv^2+G\,du^2$. Exact azimuth integration gives $G'=2\langle X_u\cdot X_{vu}\rangle$ and $G''=2\langle |X_{vu}|^2-X_{vv}\cdot X_{uu}\rangle$. Both curvature derivatives use six position jets. At the b708 worst site the directional derivative was −3038.45362690 and the centered physical difference was −3038.45362684.

Alongside the seven Gram grids, this run retains the maximum of each of four geometric observables over 731×123 and 1041×147. Their values are the whole sampled Gaussian discrepancy, its equatorial restriction, and the two sign defects $S_+=\max\min(K_g,-K_{\rm phys})$ and $S_-=\max\min(-K_g,K_{\rm phys})$.

| Step | Gram peak (ppm) | Gaussian discrepancy | Equator discrepancy | $S_+$ | $S_-$ |
|---:|---:|---:|---:|---:|---:|
| 0 | 15.479781 | 0.931860941 | 0.931860941 | 0.025058211 | 0.005451644 |
| 1 | 15.431161 | 0.930217607 | 0.930217607 | 0.024754518 | 0.005439965 |
| 2 | 15.417370 | 0.929671124 | 0.929671124 | 0.024697747 | 0.005436047 |

The two confirmed coefficient hashes are `f8505f2f186162dff1e58f87efecd57c72fbb82d91f7bcd32776e7c8fc1d5714` and `197520670b958fce955b41f0ebbc606530f0ac52f2455fb4ba72621b571bc322`. Their algorithmic curvature cap was 2.706. The third direction had no accepted fraction. The exact labelled triangle bound at step two is $195937522308790785837567/10^{24}$. On continuing from step two with 52 channels and a 2.708 sampled curvature cap, one accepted step reached `e08cf0af4665186937b90691060ddc9a77ba512ae7fa0a83a104e7b5cf1cd609` (archive `83300f0adee169fdca64bb0eb91b31cc7e9123672c82d63997962b3f62406a45`). Its seven-grid maximum was 15.4009142 ppm, Gaussian discrepancy 0.922386536, equatorial discrepancy 0.922386536, and the two sign conflicts 0.024056844 and 0.005367147. The worker was killed after this accepted update.

These computations concern physical input discovery and finite observers. A continuous local search on the parent, for example, reaches a principal-curvature magnitude about 2.7249883 on chart 0 at $x=0.00308013$, $u=\pi/3$, outside its seven mesh samples. A full focal bound, the fixed metric strain target and refinement convergence remain open.

## Reproduction

Use single-threaded OpenBLAS and OpenMP. With the R435 reference and the named physical coefficient fields, run:

```sh
python -u 2f975-structure-free-rayleigh.py "$field707d" "$r435_ref" "$b708" "$out1" --steps 4
python -u 2f975-structure-free-rayleigh.py "$field707d" "$r435_ref" "$b708" "$out2" --steps 8 --gauss --cap 2.706
python -u 2f975-structure-free-rayleigh.py "$field707d" "$r435_ref" "$out2/step-2.npz" "$out3" --steps 1 --gauss --cap 2.708 --nm 52 --damping .0004 --decrease .08 --constraints 14
python -u 2f975-structure-spatial-gauss-pricing.py "$field707d" "$r435_ref" "$b708" "$out1/step-4.npz"
```

The signed Rayleigh and six-jet producer SHA-256 digests are `d826b9997a17c726567f430c1583031ee21abf0866a14f2108b93cc1a21a6f34` and `a8f0807a5a1699220aa22238937215d5e9594ae9d65345cb38b434dded4630c5`.
