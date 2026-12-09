# The periodic bending equation at the actual embedded comparison section

The fixed comparison metric is induced by physical section $\tau=0.7213541666\ldots$ (stored knot 150) of the h16 equal-area torus. Its material chart is a fixed diffeomorphism. The linearized equation can therefore be tested in the raw periodic spline coordinates of this section. This calculation evaluates candidate velocities of that particular embedding. Other embeddings of the same metric can have different bendings.

For tangent frame $T=dF$, put $E=(TT^T)^{-1/2}T$, where any orthonormalizing factor may be used. Let $D$ denote differentiation in that frame. The operator $L(V)=\operatorname{sym}(E(DV)^T)$ is one half of the relative first variation of the metric. The moving surface $F+hV+h^2Z/2$ has quadratic metric coefficient $L(Z)+(DV)(DV)^T$. Each complete periodic trial velocity is normalized to area-weighted world RMS one. Six constraints remove its inner products with the three translations and the three rotations of the actual torus. The six-row normalized constraint matrices had smallest singular values $0.92933$, $0.93640$, and $0.93911$ on the three grids.

Periodic quintic tensor spline control meshes of sizes $9\times11$, $15\times17$ and $23\times25$ were tested. The regularization adds $\alpha\,(2\pi)^{-4}$ times the integral of the squared Cartesian second derivatives in the raw parameters. Two choices $\alpha=2\times10^{-5}$ and $2\times10^{-7}$ were used. Work grids were $39\times43$, $51\times55$ and $65\times69$. The independent grid was $83\times91$, shifted in both coordinates.

| Velocity controls | Independent RMS first relative variation | Independent maximum first relative eigenvalue magnitude | Independent RMS quadratic coefficient after the work correction | Independent maximum quadratic eigenvalue magnitude |
| --- | ---: | ---: | ---: | ---: |
| $9\times11$ | 0.332786 | 0.831519 | 0.755503 | 2.616966 |
| $15\times17$ | 0.146276 | 0.483463 | 0.999032 | 5.837146 |
| $23\times25$ | 0.077098 | 0.359342 | 1.045846 | 5.320391 |

The rows describe the lowest penalized mode with $\alpha=2\times10^{-7}$. Each calculation stored four independent modes, their second-order corrections, all rigid-gauge residuals and the weak complementary tests. For a tested unit stress $w$, a forcing $f=(DV)(DV)^T$, a gauge matrix $C$ and a mass matrix $M$, the finite-dimensional second-order residual for $Cz=0$, $\lVert z\rVert_M\le B$, is at least $|w^Tf|-B\inf_\eta\lVert L^Tw-C^T\eta\rVert_{M^{-1}}$. The archive records both terms computed in floating point on the independent grid. A small penalized eigenvalue supplies no exact smooth velocity. The upper residual after a computed acceleration does not by itself give a positive lower obstruction.

The finite paths were evaluated under the actual nonlinear metric, with both weighted material-motion branches. Among the tested single-mode paths the selected trial at $h=-0.0932742022$ had a maximum fixed-metric error $0.105520$, a minimum signed-motion witness of $0.0338314$ times its tested initial diameter cap, and a focal ratio $1.249322$. The physical diameter used the cap and the measured area normalization of this *new initial section*. The previously proved dynamic tube of the three other physical updates has its own initial diameter. The single-mode finite trials provide no complete flexible path at this comparison metric.

[Three-resolution bending and compatibility run](https://github.com/Rogerhu12/math-research-public/actions/runs/48389261988), job 148608216838, [source](../scripts/r940_test_the_rigid_quotiented_bending_equation_and_second_order_compatibility_of_the_actual_fixed_embedded_torus_section.py), blob `2696da471ceb243a0f43b07e18143a5a885df372`, trigger `4ab203684f261d05ad96e2880196b92d91e63766`, artifact 16329560845, 365444 bytes, SHA-256 `e8c51faa057e779e34d4ad05c4f6a7249297c1add20f1df1cb84ed96c8b6b63e`.

## The original section fails its own initial focal budget

At the original h16 reference section the raw initial surface has a material chord longer than $2.6957586798857$. At the exact binary64 material coordinates $(0.19739451145334863,0.2502769265732646)$, directed tensor-product spline evaluation of both first derivatives and all three second derivatives gives a normal curvature whose magnitude times that chord divided by ten exceeds $1.02499771755$. The test uses the Rayleigh quotient $|N\cdot d^2F(v,v)|/|dF(v)|^2$ at the stored rational tangent direction. The normal and the squared metric norm were evaluated with Arb. Uniform scaling cancels from the diameter-curvature product. Consequently the h16 section in this physical embedding cannot serve as the initial world of a family meeting its own task thickness. Its role as an abstract fixed comparison metric, possibly realized by a different physical embedding, is a different question.

For the earlier $23\times25$ lowest mode on h16, the independent finite least-squares calculation returned stress-forcing pairing $1.04584603277$ with adjoint dual-norm leakage $2.59\times10^{-11}$. On that particular finite acceleration space an RMS bound of twenty leaves a quadratic residual above $1.0458460322$ in the floating-point complement test. The directed initial focal failure has separate, rigorous status.

The four-mode continuation therefore started from the actual $8/256$ initial surface, whose requisite reach has been independently certified. Four moment constraints preserve the coarse physical velocity patterns while finer periodic Cartesian splines resolve the bending equation. A positive semidefinite trace-one relaxation forms one unit complementary stress from all ten polarized quadratic forcings. The smallest eigenvalue of its $4\times4$ response tests every normalized real mixture. Results below are finite independent-grid diagnostics.

| Controls | First variation RMS of selected mixture | Quadratic coefficient RMS | Stress floor over all four-mode mixtures | Mass-dual leakage |
| --- | ---: | ---: | ---: | ---: |
| $25\times27$ | 0.091158 | 0.765033 | 0.664428 | $3.85\times10^{-11}$ |
| $33\times35$ | 0.060611 | 0.918371 | 0.809055 | $1.63\times10^{-10}$ |

At $h=0.03818527$ the fine mixed-mode path had a sampled metric peak $0.081557$, a focal ratio $2.500058$, and a smaller signed-motion witness of $0.016571D_0$. The finite four-mode direction fails before reaching the required motion. The remaining infinite-dimensional bending problem and other possible fixed metrics are open.

[Directed focal test and four-mode continuation](https://github.com/Rogerhu12/math-research-public/actions/runs/48390836145), job 148613899604, [source](../scripts/r940_audit_the_true_starting_focal_budget_and_continue_four_real_bending_modes_with_a_complementary_second_order_stress.py), blob `de1616567143ae647d82bece14b6992250af1a1b`, trigger `feaa615e8c42c42c82812e4fa3cfd0f69d6c897c`, artifact 16328042257, 90865 bytes, SHA-256 `22662e14f6c9e558b6645adc2784dc150fe7fc4f145a9c94a54c5da5cc6f56a2`.
