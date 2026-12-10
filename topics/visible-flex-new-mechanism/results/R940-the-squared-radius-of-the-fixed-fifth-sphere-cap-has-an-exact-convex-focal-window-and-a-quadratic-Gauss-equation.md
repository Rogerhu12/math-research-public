# One squared-radius field on the actual fixed fifth-sphere metric

Let $g$ be the induced metric of the selected initial world. For a proposed complete realization $F$ set $H=|F|^2/2$ and choose its outward normal $N$. Work on the branch $p=F\cdot N>0$. Define $v=\nabla_gH$ and $D=\nabla_g^2H-g$. Then
$$
p^2=2H-|v|_g^2,\qquad \mathrm{II}=D/p,\qquad
\det_gD=K_g(2H-|v|_g^2).
$$
The first identity follows by tangent-normal decomposition of $F$. The second follows by differentiating $H$ twice in material coordinates. These identities use the full frozen $g$, including its mixed component. On the present planar curve cylinder the boundary function is exactly $(|\Gamma_t(u)|^2+z^2)/2$. Both end caps inherit the same moving waist data.

On a smooth patch the scalar equation implies Codazzi wherever $p>0$. In a $g$-orthonormal frame diagonalizing $D$, write its eigenvalues $b_1,b_2$. The derivatives of the support satisfy $p_i=-D_{ij}v^j/p$. The commutator of the covariant third derivatives of $H$ gives $K_g(v_2\delta_{1k}-v_1\delta_{2k})$. In the Codazzi difference for $D/p$, the two remaining terms give the opposite expression because $b_1b_2=K_gp^2$. The fundamental theorem for surfaces constructs the immersion on a simply connected smooth domain; periodic domains have their own frame and position return conditions. The vector $Z=dF(v)+pN$ has $dZ=dF$ by the Hessian and support identities. Thus one choice of origin realizes $H=|Z|^2/2$. For piecewise-smooth material charts the actual boundary frames, position, matching second jets and pole regularity must all be checked. For exact $g$, translation of an immersion supplies the scalar family $H+a\cdot F+|a|^2/2$. The waist jets fix this freedom in the present disk calculation.

In a fixed $g$-orthonormal basis, the support and both focal requirements have an exact convex form in the scalar jet. Introduce $\tau\ge r$ and impose
$$
|v|^2+\tau^2\le2H,\qquad \tau I+rD\succeq0,\qquad \tau I-rD\succeq0 .
$$
Equivalence with $p\ge r$ and $pI\pm rD\succeq0$ follows by taking $\tau=p$ in one direction and $p\ge\tau$ in the other. For a smooth closed sphere realizing the exact scalar solution with $p>r$, the signed offsets $F+sN$, $|s|<r$, all have positive support and nonsingular differential. Radial projection of each offset is a local diffeomorphism of the compact sphere, hence a one-sheeted covering of the ordinary unit sphere. On any fixed ray $m$ the derivative of the intersection radius with respect to $s$ is $1/(m\cdot N)>0$. Thus the whole normal tube is injective at every open radius $r$. This criterion is sufficient for the requested reach and can be used on a piecewise smooth $C^2$ immersion once its actual global regularity has been established.

Write the three independent entries of an increment of $D$ as $a,b,c$. For $R(H)=\det_gD-K_g(2H-|v|^2)$, its exact finite Taylor remainder is
$$
R(H+h)-R(H)-DR[h]=(a+c)^2/4-(a-c)^2/4-b^2+K_g|\nabla h|^2.
$$
Separating these signed squares gives a convex sufficient cone for both signs of a finite residual tolerance, alongside the exact focal and support cones. A small finite residual of this scalar equation alone is not an enclosure of the metric of any reconstructed world. Our physical reconstruction evolves an orthonormal frame from the actual waist and computes derivatives of one periodic position interpolant before testing all three metric components and ordinary and opposite normal feet. Every new position must pass its own curvature and global checks.

The finite scalar-jet implementation is in [the physical quadratic and conic operator](../scripts/r940_fit_the_single_squared_radius_of_the_fixed_sphere_with_true_signed_focal_cones_and_the_finite_gauss_polynomial.py). The fifth-sphere fixed-metric worlds and their independent residuals are recorded in [the full height and tensor table](R940-a-monotone-vertical-change-of-a-complete-cap-has-exact-affine-Gram-and-convex-finite-focal-constraints.md).

The [actual cap reconstruction](../scripts/r940_reconstruct_one_periodic_cartesian_cap_from_the_squared_radius_frame_and_exchange_all_new_physical_curvature_feet.py) integrates the radial $SO(3)$ frame and a single periodic Cartesian position. Direct reconstructed displacements and differences from the uncorrected radial integration are both derived from the same Fourier–spline position. The material join fixes the true waist and the original polar collar. The corrected six-jets are priced on independent materials and along a stationary physical interpolation. A construction changes the world only after these tests pass.
