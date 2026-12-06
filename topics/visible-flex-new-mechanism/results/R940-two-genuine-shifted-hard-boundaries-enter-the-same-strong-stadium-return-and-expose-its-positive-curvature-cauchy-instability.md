# Two shifted hard circles on the fixed strong stadium return

The initial surface has the $d=.18$ stadium belt, the five-piece clock ending at $v=1.34$, and the oblique high cap of [3886233e](R940-an-oblique-transverse-cylinder-closes-the-stronger-stadium-to-a-thick-asymmetric-high-cap-with-small-enough-initial-diameter.md). The common target in this calculation is exactly the initial return metric. On the previously constructed belt $0\le v\le .30$, move genuine material labels by $s\mapsto s+\eta$, with $\eta=.32\tau/.95$, before reading position, both tangents, normal, and all three second derivatives. The belt metric $dv^2+\cosh^2(.18v)ds^2$ is invariant under this shift. The fixed return beyond its edge has angle-dependent metric coefficients. Its boundary data at a later time consequently specify a new spatial continuation problem. The established all-orthogonal marked-motion estimate for this particular hard identification is in [54be32bc](https://github.com/Rogerhu12/math-research-public/commit/54be32bc543fced90ff89d83e243cebb4a1fb2b2).

## Hard data and reference recovery

The phases $.025$ and $.10$ are distinct from all five of the previous strong reference phases. Native angular counts $1024,2048$, with $180,360$ radial RK4 steps to $.30$, independently give their full spatial two-jets. Maximum difference over the six jet entries is respectively $1.421\,10^{-11}$ and $1.485\,10^{-11}$. The reference is a separate refinement at $1536,3072$ angles and $137,273$ radial stations, split at each clock knot $.30,.34,.94,.98,1.22,1.34$. It saves the true position two-jet, both partial derivatives of the initial Gram tensor, the six Christoffel symbols, the three coefficients of the second form, $K$, $K_s$, and the area density. The inputs consist of stored numerical evaluations of one underlying initial surface.

Write $b_{ss}=L,b_{sv}=M,b_{vv}=D$. For $L\ne0$, the pointwise Gauss equation gives the third difference from the first two,

$$
\Delta D=\frac{-D_0\Delta L+2M_0\Delta M+(\Delta M)^2}{L_0+\Delta L}.
$$

The two relative Codazzi equations, with the actual initial connection, evolve the two other differences. An independent rotation frame transports the spatial tangent and integrates the full spatial position. The readback differentiates the recovered position around the circle, compares its three Cartesian Gram entries with the initial target, and calculates both principal curvatures from its actual tangents and second derivatives. Relative frame/position disagreement is recorded separately. The initial hard normal is inward and is the cross product in the $(s,v)$ order throughout.

## Actual readback

At phase zero both levels reach $v=1.34$. The endpoint Gram spectral defect is $2.26\,10^{-11}$ on $128$ material rays and $1.46\,10^{-12}$ on $256$. Their final largest absolute principal curvature is within $7\,10^{-12}$ of one. On the finer grid the natural side gives the original upper weak-pair chord $2.67692308$ and its zero torsion ratio up to the measured angular differentiation error.

| Phase | Rays | Angular cutoff | Last stored $v$ | True Gram spectral defect | Largest absolute principal curvature | $\max|Y_s-RX_s|$ |
|---:|---:|---:|---:|---:|---:|---:|
| .025 | 128 | 18 | .859000 | .00084739 | 3.53842 | .018430 |
| .025 | 256 | 36 | .687833 | .00016180 | .99718 | .005276 |
| .100 | 128 | 18 | .815667 | .00136780 | 1.99035 | .021417 |
| .100 | 256 | 36 | .687833 | .00020691 | 1.02548 | .004980 |

Both moving fine evolutions lose the positive tangential-curvature/finite-field condition shortly after their last recorded station. At their common last station the reference $K$ ranges from $.02438795$ to $.03623262$. Increasing the available angular bandwidth moves the loss toward the hard edge. These pointwise finite trajectories provide no compatible upper endpoint and no obstruction to the mixed-type boundary value problem. The saved field and both spacings enable a direct global solve without reconstructing the belt.

A later flat-side test, when there is a full compatible edge, has an expression involving only its position, frame and second form. At that edge take $T=Y_s$, $B=Y_v$ and $q=-M/L$. A fixed outer material point $(x,v)$ has the implicit foot $x=s+vq(s)$ and image $c(s)+v(B(s)+q(s)T(s))$, where $1+vq'(s)>0$ on the intervening chart. Because the derivative in $s$ equals $(1+vq')T$, its variation at fixed $(x,v)$ is $\delta c+v(\delta B+q\delta T)$. A unit chord costate $e$ at each endpoint therefore gives signed position force $\pm e$ and frame torque $\pm v(B+qT)\times e$. Numerical uses must separately measure the actual edge compatibility before interpreting these derivatives. [Endpoint evaluation source](../scripts/r940_transport_the_exact_flat_side_rulings_and_their_two_outer_chord_forces_from_a_saved_full_return.py)

## Reproducibility

- [Two genuinely new hard boundaries](https://github.com/Rogerhu12/math-research-public/actions/runs/47693538203), job 146221227770, artifact 16005642940, 1508542 bytes, SHA-256 `8ff5b3fec466785c7281bb0862b3f514fb3e52407877a54fd86c7698875e21f2`.
- [Two reference and physical-return refinements](https://github.com/Rogerhu12/math-research-public/actions/runs/47693762588), jobs 146221943369 and 146221943585, trigger `26d6bb1af9e732f0daad79c6e5f72b62f537e094`. The finer reference is artifact 16005963481, 220271500 bytes, SHA-256 `375ef4fad14dd9a66f86f5a0e4abb25ed7896f2ba434f9ccce0ef03645c093a4`. The coarser reference is artifact 16005859227, 53457433 bytes, SHA-256 `c49acfb8d9d34cced3eac9da92477c6c9f5d67a99c38513b8abc601058da3c90`.
- The actual moving and zero-calibration fields are artifacts 16006281503, 3480796 bytes, SHA-256 `48a5a2069e02da3606535fdce572557ce6d187b358a99df17512c11d59b58f4d`, and 16006625332, 1888340 bytes, SHA-256 `f7eed80f9caf0a0901e1b4f6a2d3a09483d49d0bf69a5c4bff656d1c4c0a10a6`. [Physical evolution](../scripts/r940_drive_the_whole_nonradial_controlled_return_from_shifted_true_hard_materials_of_the_asymmetrically_capped_strong_stadium.py) and [reference and intrinsic fields](../scripts/r940_refine_the_strong_initial_metric_connection_and_curvature_on_the_actual_radial_mesh_of_the_nonradial_return.py).
