# The complete smaller-core surface gains physical thickness with all interior angular modes free

Run [47275456356](https://github.com/Rogerhu12/math-research-public/actions/runs/47275456356), job 144848006929, completed six new spatial programs and thirty new nonlinear trials. The retained complete surface has sampled absolute principal curvature below 7.482 on its two independent layouts, compared with 14.801 on the incoming smaller-core surface. Its minimum sampled ordered normal radius increased from 0.070492 to 0.141704. The maximum relative Gram error is still about 0.777. This is a new whole-surface continuation, with the exact core and both boundary two-jets retained; it is not a qualifying thick isometric carrier.

## One saved whole seed and its true hard pieces

The incoming seed was selected by its already recorded spatial score from the profile-1 entries of [the previous full-shoulder calculation](2026-12-04-47272088537-the-complete-shoulder-and-entire-core-still-need-a-thicker-isometric-outer-annulus.md). Its base polar parameters are $a=23/50$, $b=77/100$, $c=3/40$. The entire analytic noncircular core occupies $r^2\le c$. The retained pose is $H=1.14$, $h=0.95$, principal-axis angle zero and relative yaw zero. Its sleeve width is 0.566388202573 and its saved shoulder-transport settings are lower mode 12 and scale 0.44.

The original raw Bernstein position, old accepted Cartesian coefficients and the profile-1 trace transport were decoded directly. The original shoulder remains at $s=0.24$. No previous 480 core poses, old axis fit, shoulder development, trace FFT or old annulus program was repeated. The original finite shoulder still needs its transfer to the prescribed exact smooth field where that has not already been proved.

The new free position uses ten radial coefficients and all thirteen real Fourier factors through angular order six in each Cartesian component: 390 physical coefficients. Its omitted boundary spline coefficients give exact zero two-jets at both hard ends. No internal Euclidean half-turn or mirror is imposed by this free field. Reflection across the equatorial plane still closes the other hemisphere. The full positive core was compared on two different angular layouts; all six recorded differences were zero. The measured outer six-jet errors were below $6.2\,10^{-16}$. The analytic pole Gauss curvature remained 1.4168.

## Different radial targets were explicitly searched

For $x=r^2$, four clamped cubic spline coefficients were added to the original positive density $q(x)$. Each change has zero value and first two derivatives at $x=c$ and $x=1$, so the core and outer prescribed metric jets persist. The coefficient box and the rational Bernstein lower bound give strict positivity throughout the disk. These are different target metrics during search. No comparison across them is called fixed-metric convergence.

The Cartesian map at a fixed $(r,u)$ is unchanged by a pure target change. If $\alpha=q/q_0$ and $\beta=-2r\alpha(q_x-\alpha q_{0,x})$, its physical derivatives become
$$
X_s=\alpha X_{s,0},\qquad
X_{ss}=\alpha^2X_{ss,0}+\beta X_{s,0},\qquad
X_{su}=\alpha X_{su,0},
$$
with $X,X_u,X_{uu}$ unchanged. The actual check returned zero position change, principal-curvature difference below $8.9\,10^{-15}$ and normal difference below $3.4\,10^{-16}$.

At each radial node, let $l,L$ be the extreme naked tangent-metric eigenvalues over the complete angular working set. For a freely chosen positive common factor, the minimum possible maximum error is $(L-l)/(L+l)$, at $q^2=2/(L+l)$. Eleven linear feasibility programs per target stage fitted the four common coefficients to the finite-node intervals. Four fractions of each proposal were then read against the newly computed Gaussian curvature and remaining length. There were seven such stages, 77 feasibility programs and 28 target fractions.

Only the first three target stages changed the clock, with fractions $0.5,0.25,0.25$. The final four coefficients are
$$
(-0.057290867732363006,\quad 0.008948166905762809,\quad
 0.0575,\quad 0.0573721805016416).
$$
The final global density lower bound is the positive rational
$$58006363200531991/144115188075855872.$$
On the independent intrinsic probe the largest absolute Gaussian curvature was 16.4870910777 at $r=0.952627944163$. The remaining meridian length was 0.963424915997, compared with the maximum registered two-rim chord 0.915826308559. These finite guards do not transfer the old full-core meridian tests to a new target. Stronger tilted tests of this final clock are a separate continuation. All last four proposed clock updates were rejected by the intrinsic-curvature guard. Even a free common conformal factor has final working-set angular anisotropy at least 0.609607960247.

## The spatial steps and their actual geometry

Each spatial program used 900 active geometric rows and 56,088 signed constraints on the six spatial derivative variations at its trust sites. The latter control $X,X_s,X_u/p,X_{ss},X_{su}/p,X_{uu}/p^2$ componentwise. They are finite-site bounds, not a continuous whole-domain certificate. The controls also obeyed coefficient bounds. Every direction was archived before its five actual nonlinear trials. All six spatial programs completed successfully.

| New spatial step | Accepted fraction | Working merit before | Working merit after |
| ---: | ---: | ---: | ---: |
| 0 | 1 | 3.04411785 | 2.21851300 |
| 1 | 0.6 | 2.21766856 | 1.70466949 |
| 2 | 0.3 | 1.70350127 | 1.53180768 |
| 3 | 0.6 | 1.53180768 | 1.29142061 |
| 4 | 0.6 | 1.29142061 | 1.05751860 |
| 5 | 0.3 | 1.05751860 | 0.95320195 |

The merit includes metric, curvature, enclosing radius and ordered normal-ball residuals. Its decrease must not be substituted for any one of their maximum errors.

| Independent read | Incoming Gram error | Final Gram error | Incoming absolute curvature | Final absolute curvature |
| --- | ---: | ---: | ---: | ---: |
| Layout 0 | 0.757638245 | 0.775130416 | 14.7739212 | 7.48160414 |
| Layout 1 | 0.757150722 | 0.776712895 | 14.8002160 | 7.46126387 |

The final curvature maxima lie near $s=0.3794$, $u=5.045$. The finer layout's minimum relative area is 0.612975. Its largest sampled radius is 1.21880486420, which exceeds the design bound 1.21. Thus even that enclosing-ball condition is still open. The complete sampled diameter is at least 2.43175675413; the 0.242 design tube would itself be too small for ten percent of this measured diameter until the geometry or tube target changes.

The whole joined read contains 9,590 points and 91,958,510 ordered distinct pairs. Its smallest ordered normal radius is 0.141703638834, at the material pair
$$
(s,u)=(0.372401482196,5.359187467888),\quad
(0.390197067778,5.359187467888).
$$
Its full-phase generalized metric ratio is 3.47405416444, with the reported common lower error 0.552978143203. These finite samples do not certify embedding or a normal tube for the complete continuous map.

The actual shape therefore improves substantially while the common metric remains far from the requested tolerance. Further work must change the spatial field and address its radial versus angular metric, not interpret pure target scaling as curvature improvement. The complete state is preserved for that continuation.

## Reproduction and retained objects

The main trigger was 3ac36bb1bf55d3aa7cf22baef4c388f30bdc77cf. The entry, helper, config and workflow blobs are respectively 44d749041b5bf5ce71482dcaa625a5acc766f828, 04833b984bff6c1e476428066e25c540c4cbf709, ec23c14eba2f71006c7e187f77dce8bb412a003d and 38cde9b25236d9c3dd3a587b87617507756d2db0. The configuration SHA-256 is 3e056825d44699a997dcb80c1c345aa65e512b06dcc2dbac950eccaffedd632b.

| Object | Bytes | SHA-256 |
| --- | ---: | --- |
| selected-small-core-whole-map-and-its-new-target-clock.npz | 4168 | 2429fe39f0503c844dca5496f0ba91ece5315ea83f2926c0836a09325e7b92f1 |
| small-core-final-new-target-and-whole-map-layout-0.npz | 1841816 | ab201c03c1601e62a9fa3216d5bdc5ed062eed6e1a79916e21341507dfd49762 |
| small-core-final-new-target-and-whole-map-layout-1.npz | 3476180 | 63f80506c0ad9179de968894e58def2aee0af0f690b0bb82261670de65db33cd |
| summary.json | 101558 | f0d8ccfb6d17c5acd5b1ac6b6b94f508fac7c7c1e16a34ef9be5c3133ca33b16 |

Artifact 15814690350 contains 10,710,580 bytes and has ZIP SHA-256 482a5e2e16ce8b08045152b23199f0433dc11173dbce5e5b67daec5e4d59ea4c. The measured science time was 1,499,110,724,494 ns, contained in the external inclusive time 1,499,674,520,998 ns. The separate first-diagonal calculation below is not contained in those times.
