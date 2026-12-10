# The full positive pole stroke on the thick simultaneous root

The unchanged input is the R1594 closed meridian together with the two complete R1599 caps. The [pole comparison and quadratic response](../results/R1603-curvature-and-the-macroscopic-two-cap-pole-stroke.md) apply on its entire interval root box. Physical position searches use the binary64 center; their sampled curvature results have a different status from the directed scalar inequalities.

## Finite physical latitude corrections

The [position program](../scripts/r1511-explicit-outer/arclength_positive_caps.py) retains all finite terminal cap data. The lower clock is $\lambda=1.20^t$. The upper clock is $\log\lambda=(\log1.20)t+(-\log1.17-\log1.20)t^2$ and its material angular phase is $t\pi/5$. The exact cap first variations therefore agree with the single continued mode two. Set the displacement of the upper pole to $d_2t^2+(4.71-d_2)t^3$. Three physical quadratures with 40, 100 and 250 nodes per meridian piece returned $d_2=-.0390162769666,-.0390094603277,-.0390100275688$; the last number fixes this numerical clock, with a separate strict enclosure in R1603. The displacement at $t=1$ is precisely $4.71$.

The input restores the actual annulus coefficients from the R1599 positive-stroke archive and adds the true initial field to the developing shapes. On either complete cap the difference of the old and new exact cap formulas replaces the original clock. The physical position variables elsewhere combine translations, five symmetric traceless section strains and independent angular normal displacements with support away from the two cap rims. Rescale each new latitude about its center to length $2\pi r$ and introduce its true arclength angle $\theta$. With $Y$ denoting the scaled latitude, $\theta_q=|Y_q|/r$. Write $T=Y_q/|Y_q|$. The normalized mixed and radial entries in the new coordinates are
$$
 f=Y_s\cdot T-r\theta_s,\qquad e=|Y_s-(Y_s\cdot T)T|^2+f^2 .
$$
Integrate one further latitude-dependent angular origin to set the $\theta$-mean of $f$ to zero. Its derivative is supported outside the two exact caps. The terminal upper cap may thus undergo a constant material phase shift, preserving its image, all its metric entries and its pole witness. The circumferential entry equals $r^2$ for the continuous arclength map. The physical curvature audit is parametrization invariant and uses both transverse and angular derivatives, with the reference map subtracted before radial numerical differentiation.

| Physical controls and steps per nonzero time | Independent Gram at $t=.25,.50,.75,1$ | Terminal radial / mixed defects | Terminal sampled curvature | Terminal pole distance |
|---|---|---|---:|---:|
| 56, eight | .008585, .056790, .216263, .633520 | .633517 / .057357 | .719860 | 10.202193 |
| 84, twelve | .010119, .050720, .198229, .646880 | .646721 / .054154 | .719905 | 10.202193 |

The training grids used 7/9 nodes per radial piece and 20/24 angular nodes; the separate audits used 19/23 and 40/48. Test three interior times in each of the four intervals. At the first quarter the maximum interpolated Gram defects were $.02401$ and $.02339$. All four terminal arrays of the 56-control calculation were saved before a scalar JSON conversion failed. They were recovered for audit; their original accepted-step counts were not recovered. Each 84-control stage accepted twelve steps. The first launch had stopped before any shape step because an inherited diagnostic ring was absent on the odd radial grid. The scientific coordinates stayed fixed; using the true $r=1.25$ rings for those unused labels repaired the entry. [Initial diagnostic and three scalar quadratures](https://github.com/Rogerhu12/math-research-public/actions/runs/48569898290), [completed 56-direction shapes](https://github.com/Rogerhu12/math-research-public/actions/runs/48570364331), [saved-array audit and full 84-direction run](https://github.com/Rogerhu12/math-research-public/actions/runs/48571151204). The latter two artifact SHA-256 values are <code>a0a9b17701508791a0b5ee06e007d84f0e81d5bf9e47bedd463dc44fc7c04aa2</code> and <code>c8baa264612e1c88576ca7df12529a560fad4c0ca1e3953278a0d756b63a2dfe</code>.

## Independent nonlinear Cauchy development from each true polar rim

The [finite cap continuation](../scripts/r1511-explicit-outer/finite_polar_cauchy.py) starts on the actual $r=.75$ rim. With material meridian unit tangent $U$, latitude tangent $T$ and inward normal $N$, set $(l,m,n)=II(U,U),II(U,T),II(T,T)$. For the exact cap use the two Cartesian second-form entries $\gamma\lambda N_z/A^2$ and $\gamma N_z/(\lambda B^2)$ and the zero mixed entry. Integrate the two complete Codazzi rows after setting $l=(K+m^2)/n$. Simultaneously develop the periodic Cartesian frames and positions by $X_s=U$, $U_s=lN$, $T_s=mN$, $N_s=-lU-mT$. Independent angular differentiations audit $X_q/r=T$ and both frame derivatives. The independent cutoffs are the actual Fourier orders 8, 14 and 22 at 44, 68 and 104 physical angles. Each of the 15 runs continues until the waist or the first of the original guards $n=.025$, $C=2.50$.

| Fixed finite cap | Radii of last attained sections, in cutoff order | Outcomes |
|---|---|---|
| $\lambda=1$ | 5.717148, 5.717148, 5.717148 | all reach the true waist |
| $1.20^{.25}$ | 4.253412, 4.892557, 4.777158 | denominator, curvature, denominator |
| $1.20^{.60}$ | 3.095052, 3.159191, 3.117971 | all denominator |
| $1.20$ | 1.467195, 1.360866, 1.338355 | all denominator |
| $1/1.17$ at phase $\pi/5$ | 1.758842, 1.553007, 1.515083 | all denominator |

The circular reference calibrations reach their waist with whole developing Gram defect below $1.64\,10^{-12}$. The strongest lower polar input on the finest cutoff already reaches $C=.92879$ at $r=1.113889$, with actual Gram defect $5.23\,10^{-11}$ at that sampled section. Its peak reaches $1.91636$ before termination. The strongest upper cap reaches $C=1.06412$ at $r=1.159444$ and peaks at $1.47642$. These are nonlinear finite-cap diagnostics. Angular cutoff dependence becomes substantial later, so none proves that arbitrary isometric continuations violate the curvature ceiling. [Native developments and full arrays](https://github.com/Rogerhu12/math-research-public/actions/runs/48573008726).

The [earlier chord comparisons](https://github.com/Rogerhu12/math-research-public/actions/runs/48570919972) completed all eight budgets with the first ramp interval arithmetic. The published bounds use the corrected physical unit-interval endpoints in the [second full run](https://github.com/Rogerhu12/math-research-public/actions/runs/48573171372). A [source restoration script](../scripts/r1511-explicit-outer/restore_polar_budget_sources.py) checks the exact object identities of the three earlier source variants. The two directed computations of the quadratic coefficient use the unchanged R1594 fundamental-matrix input and are separately linked in the proof.