# Intrinsic curvature of the $13\times15$ comparison tensor on the endpoint-corrected torus

The single positive spatial comparison tensor from [the joint physical and harmonic response](R940-one-common-positive-harmonic-area-measure-tests-the-entire-corrected-torus-path-and-local-world-controls-act-on-both-metric-cones.md) attains a sampled relative spectral error of $0.4276982970865306$. Its intrinsic curvature at one material point rules it out as the exact metric of a completion with this initial diameter.

For any $C^2$ immersion with reach at least $r$, both principal curvatures have absolute value at most $1/r$. The Gauss equation therefore gives $r^2|K|\le1$ for its induced metric. This condition applies independently of the material coordinates, genus and choice of normal.

For the actual initial endpoint, two true surface points give an initial chord longer than $2.6334540537187867$. Hence the required radius $D_0/10$ exceeds $0.2633454053718786$. At the stored binary material point near $(0.56884348,0.61387023)$ the full tensor gives

$$
-27.369789160266404\le K\le-27.369789160200718,\qquad
(D_0/10)^2|K|>1.8981168433499263 .
$$

The calculation evaluates the fixed spatial tensor and its derivatives through order two in the actual material chart. It uses the complete tensor, including its off-diagonal component and the variation of its reference frame. The certificate uses one point and one chord. The independent grid diagnostics of the integral curvature enter neither inequality.

The pointwise test excludes exact realization of this particular comparison tensor for the stated initial surface and radius requirement. A sequence of induced metrics converging only in relative $C^0$ does not carry convergence of intrinsic curvature. A different comparison tensor and a genuine change of the physical initial surface are both available in the joint problem. The [endpoint diameter and two marked motions](R940-the-complete-forward-charts-of-the-endpoint-corrected-torus-certify-its-true-initial-diameter-and-unmarked-physical-image-motion.md) belong to the measured physical family.

## Reproduction

Source [directed curvature and initial chord](../scripts/r940_enclose_the_true_intrinsic_curvatures_at_the_extreme_material_stations_of_the_corrected_torus_spatial_comparison_metric.py), blob `8735c457882afa36c441788fed702ccf00e042cd`. The frozen configuration is commit `fad02254ae5a9618c80900c285071d624b364e74`. Native run `48184622715`, job `147896263113`, artifact `16227984711`, 1622 bytes, SHA-256 `d31727f097e443ec2f6251a4a5b143997bcab5e1f7a972c1fe616792506ff640`.

## A positive-area patch excludes one part per million

Let $P$ be a simply connected material coordinate rectangle in which $K_g\le-k<0$. Let $p$ be an interior point. A bound $(g^{-1})_{ii}\le b_i$ throughout $P$ implies that exiting the rectangle costs at least $R=\min_i h_i/\sqrt{b_i}$, where $h_i$ is the smaller coordinate distance to the two $i$-faces. The estimate applies to the part of each path before its first exit. A geodesic from $p$ before arclength $R$ has no conjugate point by scalar Jacobi comparison. Two minimizing arcs reaching an earlier cut point would bound a geodesic digon inside $P$. The bounded component lies in $P$ because the coordinate domain is a rectangle. Gauss–Bonnet on the digon requires positive enclosed total curvature. Consequently every ball of radius less than $R$ is a genuine geodesic disk at $p$, with area at least $V_{-k}(R')=2\pi(\cosh(\sqrt{k}R')-1)/k$ at radius $R'<R$.

If a complete physical metric $G$ satisfies $(1-\epsilon)g\le G\le(1+\epsilon)g$ and has Gaussian curvature at least $-1/r^2$, the same material disk lies in $B_G(p,\sqrt{1+\epsilon}R')$ and has $G$-area at least $(1-\epsilon)V_{-k}(R')$. Area comparison on the physical metric bounds that enclosed area by $V_{-1/r^2}(\sqrt{1+\epsilon}R')$. Let $R'\uparrow R$. This gives a finite-tolerance test on a positive-area patch without differentiating the error tensor. By smooth approximation of a $C^2$ embedded surface on the compact manifold in the $C^2$ topology, the smooth comparison bounds survive for the original induced $C^1$ tensor; the approximating curvatures are continuous functions of the two jets and hence converge uniformly.

Here $r_0$ is the directed lower bound on $D_0/10$ above. The two-dimensional hyperbolic model volume also follows by integrating the scalar Jacobi comparison along each minimizing ray up to its cut time. The physical upper bound remains valid if some of those rays cut early.

At the certified material point, eight rectangles with halfwidths in multiples of $1/512$ were tested. In each rectangle, $8\times8$ closed boxes give componentwise interval enclosures of all six metric jets, including the full frame. The comparison uses outward upper bounds on $K_g$ and $(g^{-1})_{ii}$ on the entire rectangle. A rational positive lower bound for the difference of the two model volumes at $\epsilon$ gives

$$
\epsilon>3.8992522\times10^{-6}.
$$

This bound applies even when the competing physical surface is identified with this prescribed target by an arbitrary diffeomorphism. It requires the same lower diameter budget $D_0\ge2.6334540537187867$. It leaves a different intrinsic target and a separately changed initial diameter open. The exact rational certificate, including each rectangle's inverse diagonal bounds and radius, is in the artifact.

Source [whole material patches and finite tolerance](../scripts/r940_test_a_finite_relative_metric_tolerance_by_hyperbolic_area_growth_on_a_certified_negative_curvature_patch_of_the_shared_torus_metric.py), blob `4aca527e337569ce0e2236330c49f93dc5c852ba`. Native run `48188324571`, job `147909185718`, original configuration `bf4348deb512a7a5829d0273f9126d09e0a92ffb`, artifact `16229099673`, 1055 bytes, SHA-256 `63608227ef3c15a47e8a1c14b464f9e340d5c182c746e4d5c1f3352b90803ccf`.
