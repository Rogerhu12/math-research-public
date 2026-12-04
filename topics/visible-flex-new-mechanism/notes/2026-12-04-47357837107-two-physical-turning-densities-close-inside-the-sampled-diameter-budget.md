# Two continuous turning densities close the physical meridians inside the sampled diameter budget

The positive mass arrays in the [fine outer relaxation](../results/R938-every-single-positive-turn-polar-meridian-pair-at-the-registered-shoulder-has-diameter-at-least-2.46110965.md) indicated where to place new knots. We used those knots to construct two different pairs of actual plane curves at the registered shoulder. Both pairs close their two endpoint positions and their common lengths to floating-point accuracy. Both pass the two independent sampled diameter, ordered normal-ball and radial chord checks. Neither returned common radial metric fits the transverse-curvature budget of its own curves.

## The physical curves

Let $0\le y\le1$, $\psi(y)=y(3-y^2)/2$, $\theta_i(y)=\Theta_i\psi(y)$, and $\delta=.001$. Each $b_i$ is a nonnegative cubic B-spline on the recorded common knot vector. Define

$$
d\rho_i=r[(1+\delta)\theta_i'(y)+b_i(y)]\,dy,\qquad
X_i(y)=(0,H)+r(1+\delta)(\sin\theta_i,\cos\theta_i-1)
+r\int_0^y b_i(v)(\cos\theta_i(v),-\sin\theta_i(v))\,dv .
$$

The two endpoint integrals and equal-length constraint are linear in the coefficients, $H/r$ and $1/r$. The shared pole-height variable moves both actual curves. Their signed meridional curvatures are $n_i=r^{-1}\theta_i'/[(1+\delta)\theta_i'+b_i]$. The first two coefficients on each mirror coincide, giving zero first radial derivative of $n_i$ at the pole. A positive terminal coefficient and the prescribed ratio of the two terminal coefficients register the two outer limits of $K/n_i$. The endpoints come from the saved finite registered shoulder definition. The angle law and all position coefficients, including the chosen densities, are available in the two archived NPZ definitions.

| Quantity from the finer independent layout | Minimum-diameter objective | Balanced-density objective |
|---|---:|---:|
| $H$ | 1.17962684935 | 1.21350072028 |
| Common meridian length $R$ | 1.49173294004 | 1.51432851307 |
| Design radius $r$ | .24921584542 | .25493386572 |
| Largest coordinate residual of either endpoint | $1.12\,10^{-15}$ | $6.67\,10^{-16}$ |
| Difference of the two independently integrated lengths | $4.45\,10^{-16}$ | $4.45\,10^{-16}$ |
| Twice largest sampled norm | 2.491366650 | 2.547249023 |
| Largest sampled norm divided by $5r$, minus one | $-.000317718$ | $-.000819677$ |
| Largest meridional curvature | 4.008578 | 3.918668 |
| Design $1/r$ | 4.012586 | 3.922586 |
| Maximum of each ordered normal-ball residual, negative and positive signs | $-1.04\,10^{-8},-6.85\,10^{-7}$ | $-1.07\,10^{-8},-6.92\,10^{-7}$ |
| Largest one-ppm radial chord deficit among pairs with $\Delta\rho>.035$ | $-9.76\,10^{-8}$ | $-1.28\,10^{-7}$ |

The two material layouts use 157 and 293 shifted stations, plus endpoints and two extra near-end stations, independent integration orders 18 and 24 and hard-angle counts 74 and 137. They include both reflected upper meridians, the lower reflection, the saved native shoulder rim and four levels in the short ruled collar. Both ball residuals and the chord deficit were negative on both layouts. An axis antipode exists in this reflection class. Twice the largest sampled norm therefore also supplies a diameter lower witness for the symmetric completion. A continuous upper diameter and the reach of a filled surface require further estimates.

## The common metric

For each pair the run chose a new nonnegative piecewise-linear $\mu=-P''$ with both terminal moments, the pole product $K(0)=n_0(0)n_1(0)$ and the registered outer curvature slopes. The best finite linear-program slack for $r\mu\le Pn_i$ was **positive** at 5.85620089 and 2.21286952, respectively. This slack uses the row normalization in the source. On the finer layout the computed $K/n_i$ reached 32.33 and 3858.88 in the first pair, and 17.98 and 738.39 in the second pair. The largest of the four independent quarter tests was $+.15011830$ and $+15.292737$, respectively. The finer-grid true transverse failures belong to these particular returned profiles. Neither sampled LP proves exclusion of all radial clocks on a fixed pair or of any other positive density.

The computation restored the 192-cell angular proposal without repeating its relaxed LP. This run produced two distinct physical pairs. All quantities in the table are finite readings or numerical residuals of the recorded continuous models.

## Reproduction

- [Official run 47357837107](https://github.com/Rogerhu12/math-research-public/actions/runs/47357837107), job 145127028005, attempt 1. Source blob 91c2c22486bbace2d2efcf10c8697528b8a228df, configuration d68633b0c48c6b3e4720421bffe325ff0ea02f79, workflow 0fab83dc9b21248632cc4cd3a0471763aa160442. Workflow trigger b8f4b6938b3bd2d55454fb80bebf919a9cf7605e.
- Artifact 15853697497, 153960 bytes, SHA-256 7838003f62e2eda79d14c0aa89279acf952469437443a981cb89dcd7f364bdd1. The summary is 7276 bytes, SHA-256 a31db186871a6dad049581d9532e9d041cee51ad4bab210c6cc719929ba04808.
- Inner scientific time 4483894825 ns. Python wall time, including import and serialization, 5254603934 ns.

- physical-positive-turn-meridian-densities-0.npz, 3867 bytes, SHA-256 e214c9467f039810134ba523dbb11d9e62f4fecea8d8dbaca8f2630dc7a5acc0.
- real-integrated-angular-densities-0-on-layout-0.npz, 26422 bytes, SHA-256 407ea533ebb6d724bc4d11867d394c4867fd9b1632237f0aff712fce85ff7335.
- real-integrated-angular-densities-0-on-layout-1.npz, 46474 bytes, SHA-256 5819e1bf41a730e486412e45ff7b7030356b36de66666dfa77014fc9d748ba7d.
- physical-positive-turn-meridian-densities-1.npz, 4083 bytes, SHA-256 c795c6b3ceccdb50323ca87d65901c91e26764db8e9863d8ff16b5d020923ebd.
- real-integrated-angular-densities-1-on-layout-0.npz, 27190 bytes, SHA-256 bb2af2b45b7ab5421dc0846a1d450590d62d0b8b6edf5a68f3a26d9b1a3558cb.
- real-integrated-angular-densities-1-on-layout-1.npz, 47881 bytes, SHA-256 534e198517ef47d0d3cd1793d6675163680912181a246b954a785b096fb19f5b.
