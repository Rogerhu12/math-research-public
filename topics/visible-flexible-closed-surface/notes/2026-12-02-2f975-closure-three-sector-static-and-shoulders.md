# Tube estimates on the deformed inner walls, marks and exact shoulders

For the new world-fixed three-sector field e6e2a96d50810408540daacbd823e58d59bb289fd8682ae74e873e4a4b8610a5 with fixed metric 89388d37bd663644a222282a698f848093db547cdf58abd48bba89fe4a33f178, the R398 tube inequalities hold on both entire inner walls, the two stationary flat annuli with all four marks, and both exact shoulder patches up to the physical fitted cut. The tested radius .36976 exceeds one tenth of this field's own proved initial diameter upper bound 3.697545472998111. The remaining exterior shoulder transitions and wall still require complete validation.

| True region | Upper absolute principal curvature | Lower star support | Upper ordering quantity | Lower cylindrical radius |
|---|---:|---:|---:|---:|
| Both inner walls | 2.597059881 | .404341756 | .0000130270 | .430457528 |
| Both flat annuli including all marks | 2.256527555 | 1.187314133 | .0000257740 | .999932346 |
| Upper exact shoulder | .412924154 | 1.184604094 | .0000988450 | 1.019860482 |
| Lower exact shoulder | .412883506 | 1.184604378 | .0000988450 | 1.019860482 |

**Bending estimates.** Write the warp as an identity map plus a horizontal and vertical displacement in each sector. The sector uses a fixed horizontal direction e, bending coordinate t=max(e·X−.51,0), signed vertical offset d from the relevant plane, and turning angle θ=k t³, with |k| the actual binary64 .004. If u(t) is the rotating planar unit tangent, the displacement of the centerline is the integral of u(t)−u(0). The additional displacement at level d is d times the change in the rotated unit normal. Let θ₀=|k|t³, v=3|k|t², a=6|k|t. In operator norm the displacement, gradient and Hessian of the ungated displacement are bounded respectively by

$$
m=|k|t^4/4+|d|\theta_0,\quad
g=2\theta_0+|d|v,\quad
h=3v+|d|(a+v^2).
$$

These follow by differentiating in the orthogonal e and vertical coordinates: the mixed derivative has norm at most v and the second vertical derivative vanishes. An additional 10⁻⁴⁰ in each bound covers the literal finite Taylor primitive in the evaluator. On the validated pieces θ₀<.001 and v<.004. Truncated sine and cosine through powers 19 and 18 have derivative-level remainders bounded by θ₀²⁰/20!+θ₀²¹/21!, and differentiation introduces at most v times the corresponding degree-19 tail.

At radius at most 51/50 the three open half-spaces where the displacement may be nonzero are disjoint. Simultaneous equality for two half-spaces gives t=0 and vanishing second jet. Both inner walls and all marked annular points satisfy this radius condition. The height gates around the two opposite planes also have disjoint supports. The radial gate is identically one there. In a height transition use |G′|≤(15/8)/.08 and |G″|≤6/.08². Then for one active sector the gradient of the gated displacement is bounded by g+m|G′| and its Hessian by h+2g|G′|+m|G″|. Outside its true height support the displacement vanishes. The centered flat and marked patches are on the constant-one height gate. On the two fitted exact shoulders, both height and radial gates are constant one throughout. There can be at most two active sectors since the sum of the three horizontal sector projections is zero. The shoulder calculation thus doubles the ungated bounds and is uniform over every absolute world angle.

**Normal and curvature.** Write Y=Φ(X) and let Λ,H,w bound the derivative, Hessian and magnitude of Φ−Id. With A=DΦ, an old unit tangent v and its old unit normal n, the new unit normal is the normalization of A⁻ᵀn and its change has norm at most 2Λ/(1−Λ). The normal curvature in direction Av has magnitude at most

$$
\frac{(1+\Lambda)|\kappa_X(v)|+H}{(1-\Lambda)^2}.
$$

Indeed the normal component of A applied to the original second derivative is κ_X(v)/|A⁻ᵀn|, the remaining second-derivative term is bounded by H, and |Av|≥1−Λ. With W(X)=X−a eρ(X) for center radius a=69/80, the change of W has norm at most w(1+a/(ρ−w)). Consequently the new support is at least W(X)·n minus this allowance and minus |W(X)| times the normal change. The pre-warp horizontal determinant is zero on a surface of revolution. On the marked annuli it is bounded by ρ times the known slope bound .00049. In either case its increase is at most ρ times the normal change plus w. Combining this with the new radius lower bound ρ−w gives the table's bound for a|Y₁n₂−Y₂n₁|²/(ρ(Y)−.36976)³.

**Physical evaluation.** On each of the two inner walls use the exact meridian profile, its first two derivatives and 2048 outward radial panels split at v=9/200. For meridian speed s and upper-profile coordinates (ρ,z), the outward normal has radial and vertical components (z′,−ρ′)/s. Reflection gives the corresponding formula for the lower wall. The marked graphs have Hessian norm below 2.24, height perturbation below .000003, and slope below .00049 by R395. These are inputs to the new warp estimates; the resulting tube bounds are recomputed. On each exact shoulder the actual fixed metric gives f=√G and |z′|=v²√(P/G). Divide the exact fitted interval into 1024 cells, evaluate both complete first and second forms, and bound the height primitive using √(P/G)≤.1 throughout the interval. The fitted cut is 1379227385882213/2814749767106560. The numerical limits in the table are rounded outwards.

The physical input triples are the native and metric archives of R436 and the a291 overlay whose archive is f584457a436ac46902203ac8d4cb2cfdb31f4158ac65a3d151204296a3e897b6. The world warp source is e663569414fd35a58cd870b0a9d94a32492f9db0c22188a02cb4466d96f0ec06. From the topic directory:

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python scripts/2f975-closure-three-sector-static.py "$native" "$metric" "$a291" /tmp/new-static.json
python scripts/2f975-closure-three-sector-exact-shoulders.py "$native" "$metric" "$a291" /tmp/new-shoulders.json
~~~

The compact scalar outputs have SHA-256 01d26953f5743adad33bf042088d9a0a1acc0e560e674f06527cb788cda489aa and 05bec5b57bfa45c8d919b26f7807e9ee53afe37f2f5220c15ceff0c6f5a540a6. Their passed flags concern exactly the regions specified here.
