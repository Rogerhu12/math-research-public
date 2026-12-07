# The actual broadened Enneper analytic whole reference is available

The new radius-43/40 reference is the entire closed analytic zero surface obtained from the **actual 34,000 floating-point centers** of the broadened body. It is a different initial metric from the old narrow cap with a detected material shortcut. The continuous original donor is released except for the subsequently declared material markers; entropy smoothing does not silently retain the original hard patch.

## Original native receipt

The single trigger `6f361a99b43027dc4c093cc6d9d9336d97827d5a` produced run **47778994622**, job **146493086843**, with scientific elapsed time **9.148531598 s**. The source blob is `586cc0e6e30039574f1859f2c1f259a5cf06cb08`, configuration blob `44d120d5850ca29a5cc2b8fa2241b88904de3189`. This receipt was read from that completed original job; no repeated run was used.

Artifact **16041547252**, **3,260,158 bytes**, SHA-256 `8000e70fb2f67bcd5df8683f98e98a2af20e1e0631eda595c94a0eac3567db8f`, contains `actual-analytic-broadened-Enneper-whole-reference.npz`, the complete numerical report and its receipt. Its restored original full-body artifact is 16040236707, whose digest is pinned in the configuration. The first 541 rows of the source world array are separate labels; the source faces refer to the full array, so selecting its 32,210 physical vertices requires subtracting 541 from the face indices.

## What was actually computed

At fixed epsilon = 1e-5, the run projected 5,000 area-selected whole-surface points and eight declared markers, evaluated the analytic scalar, gradient and Hessian, and formed their true geodesic six-jets. The maximum scalar residual is 2.665e-15, maximum dual mean residual 2.989e-10, with no unconverged means. The observed minimum gradient is .9573030095. The largest selected Gaussian center set had 6,144 members; the reported omitted log-mass bound is at most -48.3493.

The actual 5,008-point reference has maximum sampled absolute principal curvature **2.0892026664**, sampled point diameter **4.2833970185**, and sampled inside-ball diameter at radius .433 of **4.2836944688**. Both orders of ordinary and opposite normal-ball deficits are at roundoff. These are finite checks; the global statement below comes from a separate integer certificate.

There are 600 local basis centers, four affine functions and one positive background function, giving 605 scalar coefficients per spatial component. The support radius is .5769328426; the actual normalized partition six-jet errors are at most 2.05e-14. The eight-marker linear system has condition number 679.7125147. All initial shape coefficients remain free.

## Whole-surface geometric certificate

The [complete positive-slab certificate](../results/R940-the-entire-positive-entropy-slab-of-the-broadened-Enneper-reference-has-a-directed-gradient-lower-bound.md), committed as `9bd4607642779bed0c6495801e323ead6830724e`, applies to these exact same original floating centers. It proves on every point with 0 <= F <= .001044 that |grad F| >= .935, including the original-center rounding error and the exterior of the search cube. Its 416,825 integer boxes have zero unresolved remainder.

For the present smaller epsilon, delta = epsilon log(34000) < .000104342. The [entropy theorem](../results/R940-entropy-smoothing-of-the-entire-unequal-radius-Wells-field-preserves-its-two-Hessian-bounds-and-has-a-global-gradient-error-budget.md) gives a uniform gradient loss below .020430. Consequently this particular entire analytic zero sphere has **reach > .45728**. The finite center diameter bound <4.285081 and the convex-hull enlargement <.000208684 give **D < 4.285290**. The complete scalar homotopy stays within the certified slab and has nonzero gradient, so it preserves the sphere component. These are conservative directed bounds; the smaller observed diameter above is not substituted for the global bound.

## Declared material motion and the next whole-family representation

The native marker angles are u_j = -.30 + j*pi/4 and the phase interval is [0,.60]. For the co-rotating Enneper formula F(q,u+t), the existing two-orthogonal-orientation argument gives a lower bound **1.305029914** for the maximum registered displacement after arbitrary Euclidean alignment. The equal-weight eight-point RMS is only **1.1976670767** and is not that stronger lower bound.

The initial marker projection displacements lie between .00013209 and .00018533. The end markers have not been projected in this reference build, so this note does not transfer the unprojected macro bound without paying both endpoint errors.

The next exact finite representation uses the [registered translations and true nearest projections](../results/R940-finite-registered-translations-and-true-nearest-projections-give-a-complete-geometrically-feasible-material-isotopy.md) to construct a material diffeomorphism Psi_t of the entire reference sphere. The numerical implementation must solve both the level equation and the normal equation for the actual nearest projection, carry the true first material differential, and check each global small-step sufficient bound. Then the whole family is F_t = B_t composed with Psi_t. Its material metric uses DB_t D(Psi_t); its curvature and normal-ball geometry use B_t on the fixed entire Eulerian sphere. The two evaluations share the same physical coefficients.

The seed image is fixed and has delta_E = 0. It is not a solution. A subsequent deformation must produce a common metric, the required all-time geometry, and a genuinely different unmarked image. The failed minimum-norm marker-lift continuation is not repeated.
