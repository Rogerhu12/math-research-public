# Intrinsic curvature of the $13\times15$ comparison tensor on the endpoint-corrected torus

The single positive spatial comparison tensor from [the joint physical and harmonic response](R940-one-common-positive-harmonic-area-measure-tests-the-entire-corrected-torus-path-and-local-world-controls-act-on-both-metric-cones.md) attains a sampled relative spectral error of $0.4276982970865306$. Its intrinsic curvature at one material point rules it out as the exact metric of a completion with this initial diameter.

For any $C^2$ immersion with reach at least $r$, both principal curvatures have absolute value at most $1/r$. The Gauss equation therefore gives $r^2|K|\le1$ for its induced metric. This condition applies independently of the material coordinates, genus and choice of normal.

For the actual initial endpoint, two true surface points give an initial chord longer than $2.6334540537187867$. Hence the required radius $D_0/10$ exceeds $0.2633454053718786$. At the stored binary material point near $(0.56884348,0.61387023)$ the full tensor gives

$$
-27.369789160266404\le K\le-27.369789160200718,\qquad
(D_0/10)^2|K|>1.8981168433499263 .
$$

The calculation evaluates the fixed spatial tensor and its derivatives through order two in the actual material chart. It uses the complete tensor, including its off-diagonal component and the variation of its reference frame. The certificate uses one point and one chord. The independent grid diagnostics of the integral curvature enter neither inequality.

This excludes exact realization of this particular comparison tensor for the stated initial surface and radius requirement. A sequence of induced metrics converging only in relative $C^0$ does not carry convergence of intrinsic curvature. A different comparison tensor and a genuine change of the physical initial surface are both available in the joint problem. The [endpoint diameter and two marked motions](R940-the-complete-forward-charts-of-the-endpoint-corrected-torus-certify-its-true-initial-diameter-and-unmarked-physical-image-motion.md) belong to the measured physical family.

## Reproduction

Source [directed curvature and initial chord](../scripts/r940_enclose_the_true_intrinsic_curvatures_at_the_extreme_material_stations_of_the_corrected_torus_spatial_comparison_metric.py), blob `8735c457882afa36c441788fed702ccf00e042cd`. The frozen configuration is commit `fad02254ae5a9618c80900c285071d624b364e74`. Native run `48184622715`, job `147896263113`, artifact `16227984711`, 1622 bytes, SHA-256 `d31727f097e443ec2f6251a4a5b143997bcab5e1f7a972c1fe616792506ff640`.
