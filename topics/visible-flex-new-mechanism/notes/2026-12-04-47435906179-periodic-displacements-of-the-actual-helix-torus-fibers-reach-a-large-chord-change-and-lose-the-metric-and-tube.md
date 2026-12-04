# Six periodic bending fields on the actual helix torus

**Numerical result.** Each field generates an explicit two-period Cartesian family of surfaces $X+tV$ from a true R1273 tube. None of the thirty nonzero candidate positions passed the fixed-metric or normal-ball tests on either independent layout. At $t=1$ all six families attained a material displacement witness above $.9999$ on two exact material points, which exceeds $.3D$ for all three initial diameters $3.18,3.19,3.20$. Some sample curvature values exceeded $170$. At the smallest amplitude $.025$ the best sampled Gram error was $.0398543$, and an actual tested ordered normal ball still had positive penetration $.0290651$ on that same layout. The calculation included both full material circles, a change of cross-section shape, and a moving spatial center. Its input was the initial helix tube itself. [Original tube and comparison](../../visible-flex-larger-amplitude/results/R1273-a-torsion-signed-thick-helix-torus-with-two-transverse-folds-and-full-negative-curvature-scattering.md) · [Earlier exclusion of the comparison endpoint](2026-12-04-47433683159-the-thick-helix-torus-comparison-requires-a-large-physical-correction-even-with-unrestricted-cross-sections.md).

## Physical field and angular modes

Use the arclength $s$ of the analytic center and its Frenet frame $(T,N,B)$. Let $e=N\cos v+B\sin v$, $d=e_v$, and $X=\gamma+\rho e$. Put $H=1-\rho\kappa\cos v>0$, $D_s=\partial_s-\tau\partial_v$. Then $D_sX=HT$, $X_v=\rho d$. For $V=aT+b e+c d$, the angular–angular component of the first variation of the metric vanishes exactly when $b=-c_v$. In that form, the other two physical strains in the unit frame $(T,d)$, the second being twice its off-diagonal entry, are
$$
 r_1=\frac{D_sa-Lc}{H},\qquad r_2=\frac{D_sc+La+a_v/\rho}{H},\qquad
 Lf=-\kappa\sin v\,f-\kappa\cos v\,f_v .
$$
Indeed $D_s e=-\kappa\cos v\,T$, $D_s d=\kappa\sin v\,T$, and $(\partial_vV)\cdot T=a_v$. Taking the components of $D_sV$ along $T,d$ gives the displayed equations, using $D_sT=\kappa(e\cos v-d\sin v)$. The area-weighted sum of the squared strain components is $r_1^2+r_2^2/2$.

A useful exact restriction follows directly. Suppose the smooth infinitesimal bend has finite angular degree $m$ in these scalar fields throughout the torus and the analytic center has $\kappa>0$ everywhere. For $m\ge2$ the outgoing coefficient at $m+1$ of $Lf$ is $i\kappa(1-m)\widehat f_m/2$. The other terms in $Hr_1,Hr_2$ have no harmonics at $m+1$. Vanishing strain therefore removes both top coefficients. Descending to $m=1$ leaves a first-order linear ordinary differential system in $s$ for six real coefficients of $a,c$. At any one circle, restrictions of the six ambient rigid velocities span these six data. Indeed they belong to this angular band, and a rigid velocity vanishing at all points of a circle is zero. Uniqueness of the ordinary differential equation identifies a finite-band exact bend with that ambient rigid velocity. This deduction concerns the two physical velocity components. The related radius pencil for an unrestricted smooth bend has additional conditions on the full angular spectrum. [R1276 radius pencil](../../visible-flex-larger-amplitude/results/R1276-the-physical-radius-pencil-on-the-whole-helix-tube-and-its-strict-second-order-volume-witness.md).

## Registered variation and actual positions

For each $\rho=.34,.345,.35$ the source fitted periodic real trigonometric coefficients of $a(q,v),c(q,v)$ on the native center parameter $q$. The pairs of orders $(8,3)$ and $(14,5)$ use 238 and 638 real coefficients. Six constraints remove the components of rigid motion at $q=0$. The seventh enforces $[c_v(0,\pi)+c_v(\pi,\pi)]/2=1$, making the diameter half-chord between these two fixed labels contract at unit first derivative. This chooses a class of directions with nonzero first-order macro displacement. The fit used the true area element, the norm above and a coefficient ridge of $2\cdot10^{-12}$. The maximum numerical error in these seven equalities was below $8\cdot10^{-16}$.

Five amplitudes $.025,.10,.24,.50,1$ per field give thirty complete periodic position functions. For each function the source differentiated its true Cartesian formula through both spatial indices to order two. It measured the full relative Gram spectrum, the two principal curvatures, the sampled spatial diameter and the two signs of the ordered normal-ball tests. The reference radius for the ball tests is $.1D=.2(1.25+\rho)$ for that initial tube. All checks were repeated on separately shifted $77\times42$ and $97\times58$ layouts. The table reports the second layout. The ball column is the larger of the two signed penetrations.

| $\rho$ | orders | working strain RMS | held strain peak | Gram at $.025$ | $|\kappa|$ at $.025$ | ball at $.025$ | Gram at $1$ | $|\kappa|$ at $1$ |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 0.34 | 8, 3 | 0.168528 | 0.814515 | 0.040300 | 3.916 | 0.036554 | 27.258 | 87.89 |
| 0.345 | 8, 3 | 0.168375 | 0.809961 | 0.040077 | 3.843 | 0.032744 | 26.438 | 83.17 |
| 0.35 | 8, 3 | 0.168218 | 0.805412 | 0.039854 | 3.772 | 0.029065 | 25.651 | 78.83 |
| 0.34 | 14, 5 | 0.112981 | 0.865317 | 0.049068 | 5.486 | 0.061096 | 78.460 | 124.10 |
| 0.345 | 14, 5 | 0.112873 | 0.860771 | 0.047620 | 5.367 | 0.058297 | 76.142 | 118.20 |
| 0.35 | 14, 5 | 0.112761 | 0.856227 | 0.046232 | 5.252 | 0.055464 | 73.919 | 112.87 |

On the first layout the largest terminal Gram error was $79.34961$ and the largest terminal curvature was $172.75805$. Across the two layouts and six representatives the observed terminal Gram range was $25.6511$ to $79.3497$. Increasing the orders reduced the working RMS for every radius and increased the maximum physical strain on both held layouts. No full family satisfied the one-ppm requirement or the normal-tube requirement. The tested amplitudes and the two finite spaces give no exclusion for an infinite-spectrum or different nonlinear motion.

## Reproduction

[Official workflow and log](https://github.com/Rogerhu12/math-research-public/actions/runs/47435906179/job/145400860665) · [Six recoverable position fields and full report](https://github.com/Rogerhu12/math-research-public/actions/runs/47435906179/artifacts/15895633991) · [Source](../scripts/r938_move_the_actual_fibers_of_the_helix_torus_with_periodic_world_bending_fields_and_a_prescribed_macro_chord.py) · [Frozen configuration](../computations/periodic-noncircular-helix-torus-macro-direction-and-actual-worlds-20261204.json).

The published trigger is `829b799d1a8d1824ed7b16b2c094502426285d08`. The source blob is `cac1a0218f3edd4e7148336e6438c30720a1ee59`. The configuration SHA-256 is `6fa81bd25a71cb167093b0612bc03c252847711a94066d02ac4a1ced8f21755c`. The 30,967-byte ZIP has SHA-256 `830d7fe0994446c9ef20e2c7fef72f389797417dde0414015760dfff7f7e60b2`. Its 40,737-byte summary has SHA-256 `5dfd29a396c66abb396c04e33cc475a1acc77e3117d2e6f4eb70dc4b2af19d86`. Each of six NPZ members contains its two complete coefficient arrays, orders and radius. The source recorded $1.858337020$ s for the scientific task and $2.195445327$ s including startup. The prior comparison-family scan and its chord certificate were not rerun.
