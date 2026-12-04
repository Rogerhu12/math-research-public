# The first negative Cauchy collar on the signed polar metric reaches its first zero of curvature

The true larger shoulder's stored terminal data were advanced onto the [signed polar metric](2026-12-04-47399163237-the-full-sign-schedule-clears-the-independent-quarter-gates-and-saves-the-joint-metric-before-the-spatial-entry-stops.md). The first nonnegative radial breakpoint is $x=0.00218197187276$, where $x=s/L$, the Gaussian curvature is zero and $P=1.1722884200918422$. On the common physical collar retained without blending, the two independent complete-world evaluations give maximum relative Gram errors $7.41\,10^{-8}$ and $8.90\,10^{-8}$ and maximum absolute principal curvature below $2.698$. Beyond the developed collar the selected join reaches curvature $84.341$ and $90.404$ on the independent grids. The original common metric and upper hard piece are fixed throughout.

## The inner physical collar

With $N=e\times T$, write $H=P\ell$, $V=P^2m$, using the projections of spatial second derivatives onto $N$. The equations in physical arclength are $H_s=m_u+P'n$, $V_s=P n_u$, $n=(K+m^2)/\ell$, $X_s=T$, $T_s=nN$, $e_s=mN$, $N_s=-nT-me$. Differentiation used the original turning-angle grid and its stored Jacobian to recover $\partial_u$. The two grids of 4,096 and 8,192 initial longitudes took 15 and 27 steps. At the terminal circle the absolute angular compatibility error $|X_u-Pe|$ fell from $1.971\,10^{-4}$ to $3.103\,10^{-6}$. The second-form principal curvature from the developed fine frame was at most $2.69747$ at that circle.

For the actual complete surface, the spatial acceleration is one continuous piecewise-linear function of $x$ with periodic cubic interpolation in original material angle. Integrating this single function twice from the original position and velocity defines all six spatial derivatives. On the fine terminal circle its reconstructed position differed from the integrated frame by $2.44\,10^{-8}$ and its arclength tangent by $1.70\,10^{-5}$. The Cauchy source is finite native data. These grid results give neither a directed error bound against the analytic shoulder nor a uniform $10^{-6}$ estimate.

## Four complete spatial continuations

Each candidate retained that primitive through $x=0.00163647890457$ and used a quintic transition to the [stored 233-coefficient annulus](2026-12-04-47404902061-joint-spatial-and-material-variation-reduces-the-whole-signed-polar-metric-error-and-resolves-the-lower-bend.md). Past the last developed circle the acceleration used by the primitive was constant in $x$. This portion is an explicit spatial continuation, without a continued Gauss–Codazzi solution. The working curvature maxima for transition ends $0.041,0.068,0.097,0.135$ were $12.771,11.860,9.578,19.052$ respectively. The third candidate was checked independently.

| Measured quantity | $106\times193$ | $128\times233$ |
| --- | ---: | ---: |
| Maximum relative Gram error | 0.442593 | 0.445778 |
| Relative Gram spectrum | $[0.660636,1.442593]$ | $[0.660256,1.445778]$ |
| Curvature maximum in the transition | 84.34090 | 90.40396 |
| Curvature maximum after the transition | 8.66584 | 6.98640 |
| Minimum $X_h\cdot N_h-.344|N_h|^2$ | 0.1283043 | 0.1283043 |
| Maximum origin radius | 1.7191814 | 1.7191814 |
| Inward penetration at radius $.344$ | 0.0561967 | 0.0557602 |
| Outward penetration at radius $.344$ | 0.0091134 | 0.0091479 |

The largest bends were at $x=0.049318239452285$ with $u=2.6393733$ and $5.7809315$, respectively. The [horizontal support criterion](../results/R938-the-signed-polar-donor-and-the-larger-shoulder-pay-the-horizontal-normal-support-of-a-height-graph-completion.md) had positive sampled margin throughout both grids. Its curvature hypothesis fails. The independent lower-rim maximum errors in $X,X_s,X_u,X_{ss},X_{su},X_{uu}$ were $2.86\,10^{-11},5.16\,10^{-9},4.48\,10^{-8},3.25\,10^{-5},2.35\,10^{-6},6.43\,10^{-4}$, rounded upward. All six upper defining-rim errors were below $2.65\,10^{-10}$.

## Artifacts and definitions

[Run 47409868952](https://github.com/Rogerhu12/math-research-public/actions/runs/47409868952), job 145310181769, attempt 1, trigger `80e972cb4a80df48e1dd7ccfb5893492bc8302e1`. The [Cauchy and integration source](../scripts/r938_continue_the_full_negative_cauchy_collar_of_the_signed_polar_metric_and_attach_one_integrated_spatial_field_to_the_whole_annulus.py) has blob `46bbb1d60c33061f7f2e0730a49b114c38fdea09`. The [complete-world evaluator](../scripts/r938_build_the_complete_signed_polar_annulus_from_the_fresh_negative_cauchy_accelerations_at_its_native_shoulder.py) has blob `b2e46badb754fffce5f9b74805d393eabb1cd60e`. [Configuration](../computations/20261204-negative-cauchy-collar-and-integrated-cartesian-annulus-on-the-signed-polar-radius.json) blob `b358bf2eed9c333f43eaef87fefd7b299696e4df`, workflow blob `8e111daa7bc456b65df6f8973966f8263098f36b`.

[Archive 15880946978](https://github.com/Rogerhu12/math-research-public/actions/runs/47409868952/artifacts/15880946978) contains 11,454,003 bytes, SHA-256 `dba6368261273e50e6807d52a6bf2b6b14f2504fba8af602e54d14415e1b5f7e`.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `new-signed-negative-cauchy-acceleration-primitive-4096.npz` | 1401817 | `cd8dadb9e32e664b81c27bcb0621557cfec069c66735ef58ba513b4508d872b5` |
| `new-signed-negative-cauchy-acceleration-primitive-8192.npz` | 2925068 | `83fcbafa5bd56cbb5f76df9863d888a78eea8c40ed4b48486014d19da26b4322` |
| `complete-integrated-signed-cauchy-polar-annulus-0.npz` | 2855390 | `234e5a00f8c61ac44984c508338670192cec70cb69d6bee6a4069627ece4d1a2` |
| `complete-integrated-signed-cauchy-polar-annulus-1.npz` | 4272251 | `4053f93a15425e82c9c7e51119402f5235b5bdb7ba7488d0145a5c9b250e8f08` |
| `summary.json` | 9217 | `50ab6912eed7d1d76d005894d1f0ecad85874f1b412e293f425155712d649049` |

The stored collars include the full material-angle grid, its Jacobian, all initial two-jets, all acceleration stations and the final 14-column state. Each complete annulus stores the actual world jets, normals, original controls, join and defining collar digest. Contained computation took 19792087411 ns. The elapsed timer recorded 20331672389 ns.
