# Height compatibility and true planar reconstruction on the fixed R407 metric

We use the complete 48-phase target in R407 and the finite cooriented polynomial position with slope floor $.008$ as the physical parent. The material chart includes both signs of $x$ and all eight packets. The static rim and the marked rectangle are part of this problem.

## The scalar equation and plane coframe

For a trial scalar height $Z$, set $h=g-dZ\otimes dZ$. When $h$ is positive definite, a planar coordinate pair $(X,Y)$ completing $Z$ to an isometry must induce $h$. In these material coordinates the Darboux equation is
$$
\det\!\left(Z_{ij}-\Gamma^k_{ij}Z_k\right)
=K_g\det(g)(1-g^{ij}Z_iZ_j).
$$
The metric is the first form of the direct-sum invocation of the original 48 positions, with common multiplier $48^{-1/2}$. The first- and second-derivative dot products of these actual positions give the Christoffel symbols and the intrinsic curvature. All evaluations below used the original fixed metric, even after changing the test surface.

Set $r=\sqrt{h_{xx}}$, $u=h_{xy}/r$, $v=\sqrt{h_{yy}-u^2}$. With $e=(\cos\theta,\sin\theta)$ and $Je=(-\sin\theta,\cos\theta)$ the desired planar derivatives are $r e$ and $u e+vJe$. Equality of mixed derivatives requires
$$
\theta_x=(u_x-r_y)/v,\qquad
\theta_y=(v_x+u\theta_x)/r .
$$
The implementation fits the angle differential, builds both planar vectors, and integrates them in a second clamped least-squares system. It differentiates the resulting physical B-spline positions to measure the full three-dimensional Gram residual. A small scalar PDE residual alone does not establish the existence of a planar immersion with the required rim trace.

The tensor quintic trial has zero two-jets at the full outer boundary. Initially all controls meeting the interior of the held material rectangle are omitted. Three repeated knots at each interior grip edge retain $C^2$. Independent scalar checks temporarily used a single true physical position's own metric to test the formulas. Across the three tested phases, the actual Darboux identity and the derivatives of the true tangent frame agreed within $4.17\,10^{-17}$ and $2.61\,10^{-18}$ respectively.

## First integrated positions

The actual run was 46468873624, job 142024974125, source 97da491a29c12befd7b27bbbda6ff0dd048df08d. The invocation of `3f95_short_cooriented_darboux_positions.py --n 7 --steps 2` used 649 scalar controls, a $54\times185$ fitting grid, and a separate $70\times219$ grid. Every candidate included an actual planar integration; the curvature was recomputed from all six spatial jets.

| Phase | Independent parent error in ppm | Independent accepted position in ppm | Accepted controls SHA-256 |
|---|---:|---:|---|
| $0$ | 5.601965524 | 5.423968230 | 4ac156d8aaba9726146da5b02e489dfa8f4bbf776ef0896b9b52fa848dc48ba2 |
| $.37\pi$ | 3.460471090 | 3.417367745 | e42de447e771c440ab69d06548816be04e26c17bfcec819704ba4088eab70a94 |
| $\pi$ | 6.135109247 | 6.068609531 | 12941d38c984b323854a05fa77295a7701b0582b28ebbc1e8312ebac671ee680 |

Each of these accepted directions kept $Z$ at the parent and changed $(X,Y)$. None of the scalar-height proposals improved the actual Gram peak enough to be selected. The code interpolates the three actual controls through the true continuously parameterized physical parent using the quintic smoothstep. On nine independent rendered phase charts the largest spectral error fell from $6.135110$ to $6.068610$ ppm, and the largest child curvature was below $9.013190$. At two intermediate phases the new local maxima increased. The next experiment differentiates both plane solves back to the height controls and releases the true whole-gripper translation. All recorded statements here concern numerical observations, with no whole-family reach or continuous spectral certificate asserted.

## Actual nonzero heights and a displaced maximum

Run 46470162378, job 142029546556, source 41e4516e1f2ea2945e1efec374f81064c92464cd, differentiates both linear plane integrations with respect to all 650 scalar height variables. One added scalar B-spline lift is the partition of unity on the entire held rectangle and has zero first and second derivatives there. Its three position coefficients therefore give a common physical translation of the gripper in each phase. The actual centered difference of the plane-coordinate controls gave a signal $.00051172972846$ and an absolute derivative error $1.85\,10^{-11}$.

At the five phases $0,\pi/4,\pi/2,3\pi/4,\pi$, the training rule accepted eight complete positions with nonzero height changes. At $\pi$ the last accepted control was 103ec8f0a08ef5dd9ff28208bb6da6463210c45ad41aa2559a4ee9d06083a955. The largest height control at that phase was $5.7970\,10^{-6}$. On the fitting grid the original and final peak errors were 6.139655 and 5.181561 ppm. The independent peak rose from 6.135109 to 6.199603 ppm at $(x,y)=(-.123,-.0016905714285723)$. On the full 17-phase independent observation the largest curvature was below 9.014103; the far-point support from the newly translated endpoints was $.05618617175568$. This is an observed increase of the peak on the independent grid, even though the integrator now produces genuinely different physical heights. The subsequent trial includes the true taper junctions at $.111+.04(.309)$ and all their reflected longitudinal locations.

## Signed spatial peak exchange and genuine large grip displacements

Run 46471280402, job 142033476553, solved on the original 48-phase metric with the .008 positive-slope wing of commit `379f07df`. The signed material grids include both sides of every longitudinal taper knot. At five phases the code accepted fifteen actual nonzero height and planar positions. On the third grid of $345\times322$ spatial points and 17 phases the family peak fell from 6.150554881 to 5.634039155 ppm. The largest curvature was 9.045142859 at $9\pi/16$, above $1/.1107$. The measured endpoint support was .05619349457. The largest third-grid residual moved to $7\pi/16$, between phase controls. These measurements give a fixed-metric numerical improvement. The family still needs a curvature improvement and a continuous metric bound.

| Phase | SHA-256 of final Cartesian coefficients |
| --- | --- |
| $0$ | f7bbb750edbda16b92b285cff12750bb89d829fb750d2d0a2ef2de0ed5e1e8a6 |
| $\pi/4$ | 31410987473a2f8947f7183d8610f82a69ac7e93245b549f7a351923353a9b8d |
| $\pi/2$ | 4c75838ba4614c8a3391bd85de113e16d71dac33b4c0f3dedb8230b0e97c610b |
| $3\pi/4$ | db813726100d0ffb2a08d38c64a0c15fdee7c4be6b3968c6c1b104963f15efed |
| $\pi$ | 6371085ce5cf18a49ffa1b9281078f2ec1f08e203e8d0e6975aba87261057029 |

The producer prints the true controls for each accepted position to the job log. They can be read as little-endian binary64, in row-major order, and checked against the full hashes above. Reproduce with [the signed height and plane solve](../scripts/3f95_short_cooriented_darboux_peak_exchange.py) at `50747538983e45e4aa3bda056a8f154cdecf33d4`.

A separate two-end test used the absolute positions of the nonruled gripper at material $y=.005$. In the .008 wing's own coordinates the required $(\Delta Y,\Delta Z)$ was $(8.58319314\,10^{-7},9.52772899\,10^{-5})$ initially and $(1.51713653\,10^{-6},-3.69239911\,10^{-5})$ finally. Fixing both components left the tested tangent-density projection without a positive density at the full displacements. Releasing $\Delta Y$ and retaining the full final $\Delta Z$ gave positive density and curvature 13.62661. At the initial phase the quarter-displacement test with free $\Delta Y$ already gave curvature 11.8649. These numbers concern that choice of density projection. Run 46473022999, job 142039664458, [prescribed physical gripper test](../scripts/3f95_short_cooriented_prescribed_grip.py), frozen source `f37b99a70da3f429629987c89a0a099eb8ee4167`.
