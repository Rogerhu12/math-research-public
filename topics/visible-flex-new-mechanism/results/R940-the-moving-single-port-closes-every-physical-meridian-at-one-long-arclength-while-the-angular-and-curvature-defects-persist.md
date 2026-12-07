# An annulus with two moving circular boundaries can close every physical meridian at the same long arclength

For the rigid port and stationary oval in [the complete geometric seed](R940-one-complete-moving-tilted-port-over-an-oval-base-pays-both-congruence-amplitudes-and-the-actual-initial-diameter.md), a new three-component shooting equation produced complete world positions and their first and second derivatives. All 160 parameter choices closed at the discovery quadrature. Independent integration of the most accurate retained field placed both boundaries and their angular second derivatives within \(1.6\,10^{-12}\) and \(1.2\,10^{-14}\) respectively, with common unit-speed meridian length \(8.22\). Its measured relative angular-mean Gram error was \(1.6030\) and its largest absolute principal curvature was \(306.70\). The geometric seed's reach and common-metric requirements remain open.

## A physical path test for the preceding Cartesian field

The preceding 390-variable world field had a mean radial length above eight. We added 1,323 independent Cartesian coefficients with zero two-jets in the two real plane collars. An exchange method searched across the full periodic ring for short piecewise material paths. Each edge integral used the actual derivative \(Y_r+u'Y_u\). An independent grid had 24 radial stations, 69 angular stations and angular jumps from −7 to +7 indices. The 18 shortest selected routes were integrated again by a 12-point rule on every segment. After three rounds their minimum lengths were 3.983364, 3.984647 and 3.984869. On the third held layout the maximum relative Gram error was 1.266982, curvature magnitude 24.2292, minimum Gram eigenvalue 0.00002710, point diameter 10.023575 and required inside-ball diameter 10.023865. These are finite path integrals and physical evaluations. The new controls did not bridge the observed length deficit. The complete objective transpose agreed to \(2.01\,10^{-15}\).

## Actual equal-length shooting with both full hard frames

Write \(P(u),D(u)\) for the upper circular edge and its outward unit radial tangent, and \(Q(u),V(u)\) for the lower edge and its prescribed radial tangent. The latter is evaluated at one common angular shift \(u+\alpha\). The true open straight collars have length \(d=0.055\) at each end. Set \(M=L-2d\), \(t\in[0,1]\), and \(g(t)=16t^2(1-t)^2\). Our explicit smooth field \(v(t,u)\) starts at \(D\), ends at \(V\), and has vanishing axial derivative at each end. For each angle solve
\[
 T=\frac{v+gm}{|v+gm|},\qquad
 \int_0^1T\,dt=\frac{Q-P-d(D+V)}{M}.
\]
The vector \(m\) is the critical point of the convex function obtained by integrating \((|v+gm|-|v|)/g\) and subtracting its target linear form. The integrand has a continuous endpoint interpretation. When the right-hand side has norm less than one the potential is coercive by dominated convergence of its recession quotient, uniformly in direction by its unit Lipschitz bound. A differentiable critical point solves the displayed shooting equation. Excluding zeros of \(v+gm\) is a separate condition. Along a regular branch the Hessian is
\[
 J=\int_0^1g\frac{I-TT^\top}{|v+gm|}\,dt .
\]
It is positive definite when the unit directions on the active interval are not all parallel to one line. Differentiating the vector equation first gives \(Jm_u\); differentiating it a second time gives \(Jm_{uu}\). Both use the actual material angle. Inserting these derivatives into \(X=P+dD+M\int_0^tT\) gives \(X_u,X_{uu}\), while \(X_s=T,X_{ss}=T_t/M,X_{su}=T_u\). On both straight collars position varies linearly in real unit arclength. Thus the endpoint six-jet equalities follow on any continuous regular exact root. No shared metric is implied by \(|X_s|=1\) alone.

## Independent world-field outcomes

The three candidates were selected on 35 angular stations. Each was then shot on 137 shifted angles with 80 radial Gauss blocks of order 10, and integrated without changing \(m,m_u,m_{uu}\) on 128 different blocks of order 12. In all three held fields \(\max||X_s|^2-1|<5.6\,10^{-16}\).

| True meridian length | Endpoint position discrepancy | Endpoint angular second derivative discrepancy | Maximum tangent cosine | Peak relative Gram error | Maximum absolute principal curvature |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 8.689293324 | \(1.87\,10^{-12}\) | \(2.72\,10^{-9}\) | .994974 | 1.479403 | 999.32 |
| 8.553025335 | \(2.59\,10^{-10}\) | \(1.36\,10^{-6}\) | .997746 | 1.678637 | 607.08 |
| 8.220000000 | \(1.55\,10^{-12}\) | \(1.11\,10^{-14}\) | .999405 | 1.603015 | 306.70 |

The lowest of these three peak curvatures still corresponds to a rod curvature 3.94664, ordinary and opposite-ball deficits on both signs, a sampled initial diameter 10.266524, and required inside-ball diameter 12.148924. The two material tangents are almost parallel at some points even though each meridian reaches its exact prescribed long arclength. A material coordinate change leaves these physical principal curvatures unchanged. We have stopped the preceding Cartesian enrichment and this seven-parameter unit-tangent search.

## Reproduction

The physical short-path source is [the full rectangular path calculation](../scripts/r940_constrain_actual_short_material_paths_in_the_whole_single_port_annulus_and_release_the_complete_finer_cartesian_field.py), blob 9556e91f6dc798e016ba6121bc29f4fea1c25ffd. Run 47818107782, job 146625347377, produced artifact 16058662306, 2,868,844 bytes, SHA-256 eabe2fa8d1a7d96cdd3b816a948d4dcf1f9fba4876c5a95fb1a0a33d656df4e9.

The [full unit-tangent shooting source](../scripts/r940_close_every_actual_single_port_material_meridian_at_the_same_true_length_with_an_implicit_world_tangent_field.py) is blob 45591fe3704fffba6e9efce011c2a848fc0e9e6d. Run 47820008945, job 146631789604, produced artifact 16060360911, 7,574,474 bytes, SHA-256 0484e6749d9dc366c226cd2d5f8ca972aac472c8b157f9043d8378c36f3a953c. It includes the three held six-jet arrays and the first 160 shooting records. The earlier run 47819635386 stopped at the diagnostic's positive angular-scale precondition and published no artifact. The corrected run uses the fixed positive scale interpolating the two boundary radii. The diagnostic scale has no effect on the shooting equation.
