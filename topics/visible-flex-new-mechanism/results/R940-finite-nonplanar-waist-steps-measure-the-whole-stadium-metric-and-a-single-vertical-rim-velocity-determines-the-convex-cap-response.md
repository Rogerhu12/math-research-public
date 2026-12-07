# Actual finite four-mark waists and the velocity boundary condition on the convex cap

The focal-constrained phase $.005$ sphere has maximum sampled absolute curvature $1.004975$, minimum sampled radial support $1.28469$, and signed rolling-ball gaps at least $-4.7\,10^{-15}$ on 125622 tested sites. Its maximum relative metric error is $.0147412$. These readings concern an actual finite nonplanar waist, return, asymmetric cap, and regular pole on the original $.18$ material sphere. They do not satisfy the common-metric tolerance.

## Finite continuation after a whole-label minimax fit

The starting span contains the new ruled-return initial velocity and six complete Cartesian velocity fields from the [initial response calculation](R940-the-complete-initial-asymmetric-stadium-cap-has-a-measured-three-component-instantaneous-strain-response-to-nine-independent-four-mark-waist-controls.md). Every field has the original prescribed natural waist speed. The nine four-mark waist controls may vary. Even the fields fitted using normal relaxation enter this fit with their actual Cartesian derivatives, before the independent normal-speed relaxation.

A cutting-plane linear program checks the eigenvectors of both signs of the actual strain on all 139699 free labels. Optimizing its peak gave $1.4619345$ after 19 iterations. An additional objective bounds the first variations of the two focal inequalities at phase $.025$ and of the positive-cap signed shape operator. It gave peak strain $2.9374610$ and predicted focal excess $.102912$ in ten iterations. The program uses coefficients in $[-2,3]$ with sum one, and normalized physical waist coefficients in $[-50,50]$. These finite spaces do not describe all permissible surface velocities.

For each trial phase the solver rebuilds the actual waist by normalizing its tangent and solving six nonlinear chord equations. The four marked material positions retain their natural stadium values including their registered phase. A fresh fourteen-variable Cauchy development supplies the entire required negative belt. Its actual spatial derivatives enter the ruled part of the return. The displacement reduces to zero with its two spatial derivatives at the static cap edge, and the globally defined free Cartesian velocity is then added at its physical amplitude. This construction evaluates the nonlinear hard motion at each successful phase. Positive lower-half and upper-half orientations use the material orientation.

| Fit | Phase | Full relative metric error | Peak absolute curvature | Minimum support | Minimum opposite-ball gap |
|---|---:|---:|---:|---:|---:|
| Metric | .005 | .00733761 | 1.093393 | 1.285627 | $-1.6014\,10^{-5}$ |
| Metric | .025 | .03727160 | 2.602119 | 1.343094 | $-.023392$ |
| Metric and focal bounds | .005 | .01474118 | 1.004974 | 1.284693 | $-4.67\,10^{-15}$ |
| Metric and focal bounds | .025 | .07533408 | 1.160717 | 1.340227 | $-.001666$ |
| Metric and focal bounds | .10 | .39325810 | 2.432248 | 1.342252 | $-.157813$ |

For the metric-only input at $.10$, the actual waist reached $|m|=125.6162$ against the Cauchy condition $|m|<.18$. That direction stops before the corresponding full surface can be computed. On the five completed frames the four-mark position error stays below $10^{-14}$. On the focal-constrained $.025$ frame, the ordinary cap, extra transition and pole metric errors are $.00091721$, $.00451428$, and $.00001313$, respectively. The return attains the full $.07533408$. Its actual negative-belt metric error is $1.82\,10^{-9}$. Thus the large whole-surface error already has a location outside the independently computed negative belt.

## A boundary datum for the actual cap at phase zero

Let $D$ be the upper convex portion above $y_*=1.34$ of the original asymmetric cap. It has a true vertical open collar
$$
X(s,t)=\Gamma(s)+t e_y
$$
in translated vertical coordinates, where $\Gamma$ is the strictly convex arclength-parametrized stadium profile in the horizontal plane. Write $T_s=k N$ with $k>0$ and inward planar $N$. For a $C^2$ infinitesimal isometry $Z=A T+B e_y+C N$, the three collar equations are
$$
B_t=0,\qquad A_t+B_s=0,\qquad A_s-kC=0 .
$$
In consequence the vertical speed is one function $B(s)$ on the whole open collar.

**Boundary uniqueness, conditional on the closed convex infinitesimal rigidity statement below.** If two $C^2$ infinitesimal isometries of this same upper cap have the same vertical speed $B(s)$ at the rim, their difference, on every nonplanar part of the cap, is a single horizontal translation plus an infinitesimal rotation about the vertical axis. In particular their entire horizontal rim velocities agree modulo these three rigid degrees of freedom.

Indeed the difference has $B=0$ throughout the open cylindrical collar, and $A,C$ there are independent of $t$. Reflect the cap and its velocity in the plane of the rim. The two copies of the velocity give a $C^2$ infinitesimal bending across the whole collar. The doubled surface is closed and convex. To check convexity directly, the upper part lies above its base disk and projects inside that disk since the original convex core is contained in the waist cylinder before offset. Every vertical segment from its base to its roof belongs to the solid by convexity. Reflection therefore gives the region $|t|\le h(x,z)$ over the convex footprint for a concave roof function $h$. Apply Pogorelov's infinitesimal rigidity of closed convex surfaces outside planar domains. Every point of the rim lies on a cylinder of positive circumferential curvature. The vertical component of the resulting rigid velocity on a planar rim is affine in $(x,z)$. Its vanishing on the full strictly convex rim removes the vertical translation and the two horizontal-axis rotations. This leaves precisely the three stated motions. The planar open face can still carry normal velocities supported inside it.

More generally, if $B(s)$ is the restriction of an affine function of $x,z$, one can subtract an ambient rigid speed with that vertical component. The response on the nonplanar part must then be rigid. For the unmodified natural planar waist carried unchanged to the cap rim, $B=0$. The two material weak-axis points have horizontal half-separation derivative of magnitude $A-b=3.068409\ldots$, where $A,b$ are the two initial stadium half-widths. The material phase contributes a tangent velocity perpendicular to this diameter at both endpoints. No horizontal rigid velocity changes that half-separation. Thus the natural rim velocity cannot extend to an infinitesimal isometry of the complete initial cap, even if the rim is only constrained to remain planar to first order. A freely moving return can instead deliver a nonaffine $B(s)$. This is a necessary boundary response for the original upper metric and does not exclude those motions.

The precise external input in this argument is that a $C^2$ bending field on the $C^2$ boundary of a compact convex body equals **one** infinitesimal Euclidean motion on the complement of the interiors of all planar faces, including at points of cylindrical patches. The application is conditional on this version of the rigidity theorem. The English monograph locates rigidity in chapter IV, §7, pp. 260–265. The bibliographic section is verified, while the precise primary theorem statement for planar faces is being checked. [Pogorelov, *Extrinsic Geometry of Convex Surfaces*](https://doi.org/10.1090/mmono/035).

## Reproduction

[Source](../scripts/r940_integrate_the_actual_finite_four_mark_verified_waist_motion_after_a_whole_material_minimax_metric_and_focal_velocity_fit.py), [exact input](../computations/r940-finite-minimax-waist-steps-on-the-complete-smooth-strongcut-material-reference.json), and [run 47723955354](https://github.com/Rogerhu12/math-research-public/actions/runs/47723955354). Job 146317781590 used source blob `ca453d4c9453e2cb6490f05a0b12cb17be1daeaa` and input commit `695a683d4658680e2723f45d894fb25ab8f6133e`. Artifact 16019400844 contains 199313864 bytes with SHA-256 `37c6d7fd7980708131ddf820f033f879f8a708c7fe1d28aa8a1a42c653a91e48`. The five `*-whole-upper.npz` fields include all physical six jets, consistently oriented normals, actual hard rims, and the retained hard-belt samples.
