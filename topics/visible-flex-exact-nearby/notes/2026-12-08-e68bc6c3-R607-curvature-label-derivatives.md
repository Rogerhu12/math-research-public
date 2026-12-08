# Three real derivatives of the inverse curvature labels at the explicit rotation lock

Take the actual labels in [R609](../results/R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md), at the [R612 physical turning points](../results/R612-the-signed-phase-and-both-turning-symbols-at-the-explicit-rotation-lock.md). In the normalization $X=3\theta$, $\psi_e=\Phi_e\circ H_e^{-1}$, both full inverse maps are defined on the common complex strip of width .000487. The real bounds are strict.

| End | $\inf\psi'$ exceeds | $\sup\psi'$ below | $\sup\lvert\psi''\rvert$ below | $\sup\lvert\psi'''\rvert$ below |
|---|---:|---:|---:|---:|
| South | .80260728 | 1.54411498 | 40.539533 | 109703.471 |
| North | .89290419 | 1.15051389 | 25.004204 | 80208.403 |

For either endpoint let $T$ carry its material angle at the initial parameter of the explicit branch to that at the selected lock. If $\theta_{\rm new}=H^{-1}(x)$, set $z(x)=H_A(T^{-1}\theta_{\rm new})$. The transported affine label at $T\theta$ equals its initial value at $\theta$. On the actual common strip the derivative of that affine label relative to $H_A$ differs from one by less than .000025 by the complete joint-foot estimate, including the metric endpoint. The post-transport relative derivative differs from one by less than .005903 on the common inverse image, by the north and south inverse gates in R609. Hence $z'$ is the reciprocal of the product of those two derivatives there.

Differentiating the actual curvature coordinate gives
$$
\psi'(x)=\psi'_A(z(x))e^{g(x)},\qquad
e^g=z'\,\frac{Q_{\rm new}(T\theta)T'(\theta)}{Q_A(\theta)}
               \frac{q_A}{q_{\rm new}},\qquad \theta=T^{-1}\theta_{\rm new}.
$$
The old and new densities are positive on the real circle and nonvanishing on the complex endpoint comparison. On that complex domain the initial physical density ratio and the ratio of real means each have absolute log modulus below .00003 by R609. For the transport part, the [physical angular velocity calculation](2026-12-08-e68bc6c3-R607-explicit-control-and-turn-densities.md) integrates the exact derivative of $\log(Q\circ T\,T')$ on $|\Im\theta|\le.00236$. The costs are below .0000034820 south and .0000006461 north, with both endpoint displacements inside that domain. The composition into these physical charts on the common strip is the one established in the final inverse-coordinate estimate of R609. Throughout the complex strip,
$$
|\Re\log z'|\le d_z=
\frac{.005903}{1-.005903}+\frac{.000025}{1-.000025},\qquad
|\Re g|\le d_g=d_z+.0000635.
$$
Around every real label use the disk of radius $r=.0004869$ contained in the common strip. For a holomorphic function real on the real line with $|\Re f|\le D$ on the disk, its real Taylor coefficient of order $k\ge1$ has absolute value at most $4D/(\pi r^k)$, by integration of $\Re f$ against the corresponding cosine on the boundary. This applies to both local logarithms because their real values use the positive branch. Consequently $|g'|<15.759388$, $|g''|<64733.568$, and $|z''|<15.686597$ on the real axis.

The reference values of $(m,M,B,C)$ are the two actual real derivative tables of R592, transferred at the common R596 anchor. If $Z=\exp(d_z)$ and $G=\exp(d_g)$, the true lower and upper slope bounds follow from $m/G$ and $MG$. The two higher bounds follow from its differentiated product.
$$
G(BZ+M|g'|),\qquad
G\{CZ^2+B|z''|+2BZ|g'|+M(|g'|^2+|g''|)\}.
$$
The [Q160 source](2026-12-08-e68bc6c3-R607-curvature-label-derivatives.mjs) rounds each bound outward.