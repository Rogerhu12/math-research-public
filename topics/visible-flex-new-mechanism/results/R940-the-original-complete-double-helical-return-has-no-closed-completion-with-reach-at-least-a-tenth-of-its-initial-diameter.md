# The original complete double helical return has no closed completion of the required thickness

The initial pair of finite-bending translation disks with the two full helical returns of half-length \(5.89\) cannot occur in a closed embedded surface of reach at least a tenth of its diameter. The filling may have arbitrary topology and need not respect either prescribed reflection. The calculation uses the original native disks and helical returns alone. The receiving cylinder, spherical disk, and subsequent guide curves or surface sectors can all be removed.

## The diameter constraint

Let \(D\) be the diameter of a connected, closed, embedded \(C^2\) surface \(M\) and let \(\Omega\) be its bounded complementary component. If \({\rm reach}(M)\ge r\), the open ball of radius \(r\) tangent at each \(P\in M\) on its inward side lies in \(\Omega\). Use smaller radii and take the limit at equality. Each line through an interior point reaches the boundary in both directions, so the diameter of \(\overline\Omega\) equals \(D\). Two tangent balls with inward unit normals \(n_P,n_Q\) therefore give
\[
 D\ge F(r)=2r+\left|P-Q+r(n_P-n_Q)\right|.
\]
For \(b>a\), the triangle inequality gives \(F(b)-10b\le F(a)-10a-6(b-a)\). At the native material center, the tangent frame is orthonormal and the principal curvatures in absolute value are .99 and .004 by direct differentiation. The reach is at most \(1/.99\). Thus a surface satisfying the required ratio \(r=D/10\) must satisfy \(F(b)\le10b\) at the external test parameter \(b=1.011>1/.99\). This implication only uses actual tangent balls at radii at most \(D/10\).

Choose the positive-\(z\) graph normal on the original upper native disk and its reflection on the lower native disk. The inward normal on each connected half must be one of the two signs of that canonical field. In the actual helical chart the first piece has canonical normal \(-D=c\,n_0-a e_y\), equal to the native graph normal at its attaching curve. The winding and final vertical pieces have its continuous, explicitly prescribed trigonometric continuation. Reflection across \(y=0\) carries this canonical field between the two upper branches, as follows already from the positive vertical component on both native seats. Reflection across the middle plane gives the lower branches. These sign identifications concern the given open sheets only.

| Inward normal choice | Witness | Directed lower bound for \(F(1.011)\) |
|---|---|---:|
| Canonical on either native half | Within that half, use the winding point \((v,w)=(7/15,0)\) reflected in \(y=0\) and the opposite final vertical leg at \((1,0)\) | \(>10.47368\) |
| Negative canonical on both halves | Upper native point \((-3.2,-.8)\) and the lower reflected native point \((3.2,.8)\) | \(>10.67561\) |

The first row independently eliminates the positive sign on each half. In the second row the points lie strictly inside the original material domain and before its oblique cut. Relative to the middle-plane origin they are antipodes with opposite canonical normals. These two tests cover all four possible sign pairs. Both bounds exceed \(10.11\).

## Independent geodesic test on the one-unit outward sector

The ambient tangent of a unit-speed intrinsic geodesic turns at speed at most \(1/r\). From a point with upward tangent \(T\), let \(\theta=\arccos(T\cdot e_z)\). Following the geodesic for length \(r(\pi/2-\theta)\) gives a vertical increase of at least \(r(1-\sin\theta)\), by integrating \(\cos(\theta+s/r)\). Continuous Christoffel coefficients suffice for local existence, and on the compact surface a unit-speed solution extends over this interval. The estimate applies to each solution.

Take the two outward terminal rays of the [one-unit upper and lower sectors](R940-both-entire-curved-end-rims-of-the-translation-disks-continue-into-positive-Gaussian-curvature-sectors-with-a-common-metric-and-the-original-diameter-budget.md). Their heights relative to the central mirror are \(\pm Z\). The two outgoing unit tangents point away from that plane and each has horizontal norm \(c\). Applying the estimate to both ends gives
\[
 D\ge 2Z+2(D/10)(1-c),\qquad
 D\ge\frac{2Z}{1-(1-c)/5}>10.45067 .
\]
The directed values satisfy \(|Z-4.7023|<.0000941\) and \(|c-.4993300787559809|<10^{-16}\). This contradicts \(D\le10/.99\) even for a completion that drops the winding portions and retains only the native center and these two terminal jets.

The [directed certificate](../scripts/r940_compare_the_two_possible_inward_normal_choices_of_the_original_translation_disks_and_their_complete_double_helical_return_against_the_closed_diameter.py) evaluates the original initial positions, normals, and differences of inward centers in 160-bit Arb. The supplementary meridional integration uses 1,024 directed subintervals. Source a50f827de00349a3b38d46a7a7274e81263f7510, configuration f9034cee5524163f9efd5494f850e7231d37f388, trigger b105fc4b47787549776804e58fb994c45267dc72. Run 47706670266, job 146262670262, took .545190459 seconds including imports. Artifact 16011412685 has 1,376 bytes and SHA-256 7b9fbe4f66937f415d7279aa2fb1a124cf89ef5b9e1c731f414c5b4bfe12f52d.
