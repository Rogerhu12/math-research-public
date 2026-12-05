# Two finite rotations give nonplanar closed material latitudes and reduce one complete sphere metric to six spatial velocities

**Proved.** The construction below gives closed nonplanar sections with exactly prescribed circumference, full material two-jets and a test for both remaining metric coefficients at every time. For the finite angular class the entire angular test at a fixed radius and time is a pair of trigonometric polynomials of degree at most 28. The successive latitude frames and the two pole positions are developed from the same six velocities that enter those polynomials.

## A closed unit tangent with seven harmonics

Use complex notation for the horizontal component and a real coordinate for height. Let $R_z(v)$ rotate about the vertical, and for a proper rotation $Q$ set $D_k(Q,u)=R_z(ku)Q R_z(-ku)$. On a material circle define
$$
 e(u)=D_4(Q_2,u)D_3(Q_1,u)(i e^{iu},0).
$$
The two rotations may be smooth functions of radius $s$ and family time $t$. All sections have $|e|=1$. Indeed each factor is orthogonal. For a vector $(w,z)$ the horizontal output of $D_k$ has the form $A w+B e^{2iku}\bar w+C e^{iku}z$. Its vertical output is a real combination of $e^{-iku}w$, its conjugate and $z$. With $k=3$ the horizontal frequencies are $1,5$ and the vertical frequencies are $\pm2$. The second conjugation gives horizontal frequencies in $\{1,2,3,5,6,7\}$ and vertical frequencies in $\{\pm1,\pm2,\pm3\}$. Both components have zero mean for arbitrary choices of the two rotations. Radial derivatives of the coefficients have the same frequency bounds.

Write $I_u$ for the mean-zero periodic primitive and set $q=a(s)I_u e$ for a prescribed $a>0$. This defines a closed space curve on its original material circle, with $q_u=ae$. Seventeen equal angles recover the exact trigonometric polynomials by discrete orthogonality. In fact fifteen suffice. If $Q_2=I$ and $Q_1$ is a small nonzero rotation about a horizontal axis, the section is nonplanar. Its height has a nonzero second harmonic while its horizontal components have only the first and fifth. A plane containing the curve would therefore need a horizontal normal, which the first harmonic rules out for these small rotations. The heights at $u$ and $u+\pi$ are equal and nonconstant, so these material antipodes do not have a common midpoint. The horizontal projection remains embedded for sufficiently small rotations by its positive turning and degree one. The two rotations can be exactly the identity on either open cap.

## Complete world development and common-metric test

Take six actual body velocities $p(s,t),\omega(s,t)\in\mathbb R^3$. For each $t$ integrate $R_s=R[\omega]_\times$, $C_s=Rp$ from a chosen world frame and origin. Put $X=C+Rq$. The columns of the material differential, in the moving frame, are
$$
 V=p+\omega\times q+q_s,\qquad q_u=ae .
$$
Consequently every time has angular coefficient $a^2$. For a single reference $g=L^2ds^2+(Sds+a\,du)^2$, with $L>0$ and $L,S$ allowed to depend on $(s,u)$, the two remaining equalities are
$$
 e\cdot V=S,\qquad |V|^2=L^2+S^2.
$$
The shear equation is affine in all six velocities. Pointwise the second equation has a convex norm upper bound; a prescribed unit vector $n$ gives the affine lower bound $n\cdot V\le |V|$ for use in a sufficient bound on the stretch. The actual two eigenvalues must still be computed after a finite change. Only the shape and body velocities enter the first form. Translations and rotations of the entire frame after integration leave that form invariant.

In particular give every time the same comparison tensor $g=(I_0+I_1)/2$. Put $A=(|V_0|^2+|V_1|^2)/2$, $B=(e_0\cdot V_0+e_1\cdot V_1)/2$ and at a particular time write $dE=|V|^2-A$, $dB=e\cdot V-B$. For $\epsilon>0$ the exact angular criterion for both relative eigenvalues to lie in $[1-\epsilon,1+\epsilon]$ is
$$
 h_\pm=\epsilon(\epsilon A\pm dE)-(\epsilon B\pm dB)^2\ \ge0.
$$
Indeed the second diagonal of each normalized Loewner difference is $\epsilon$. Its determinant is $h_\pm$. Each entry before this determinant has degree at most 14, hence the degree of $h_\pm$ is at most 28. Fifty-seven exact angular values suffice for its coefficients. If $h=\sum h_j e^{iju}$, the minimum over a uniform mesh of width $d$ minus $d^2\sum j^2|h_j|/8$ is a lower bound on its true angular minimum, by linear interpolation on each mesh interval. Complete radial and temporal bounds, including true polar charts, are additional requirements. The numerical implementation uses 65 source angles and 768 interpolation angles for each of its held radial and temporal stations.

For actual curvature and normal tests the transverse acceleration columns in body coordinates are
$$
 R^TX_{ss}=p_s+\omega\times p+\omega_s\times q+
 \omega\times(\omega\times q)+2\omega\times q_s+q_{ss},\quad
 R^TX_{su}=\omega\times q_u+q_{su},\quad R^TX_{uu}=q_{uu}.
$$
Thus releasing the velocities changes the true surface. If all changes vanish on the open collars of smooth circular caps, integration gives each unchanged local cap by a single rigid motion and yields the same material sphere, including its regular poles. Embeddedness, the full normal tube and the two endpoint displacements depend on this developed world.

To constrain those endpoints during a physical step, fix the initial frame at $s=0$ and choose a terminal point $X_b=C(b)+R(b)q(b)$. Differentiating the frame equation gives $\delta R=[\eta]_\times R$ and $\eta_s=R\delta\omega$. A second integration yields
$$
 \delta X_b=R(b)\delta q(b)+
 \int_0^b \big(R\delta p+(R\delta\omega)\times[X_b-C(s)]\big)\,ds.
$$
The formula uses the signed integral for the negative half. Taking the difference at the two poles and projecting on their unit chord differentiates the actual pole distance. For a regular cap $q(b)=0$ at the pole for every time. This one-dimensional integral couples the complete velocity field to the material and Hausdorff endpoint bounds before choosing a step.

Integration of the moving frame and the primitive gives an actual immersion wherever its two columns are independent. The [angular evolution criterion](R939-a-closed-unit-tangent-evolution-controls-the-complete-fixed-metric-by-one-periodic-primitive.md) can also test a prescribed reference. The earlier [space-tangent primitive on the H39 clock](../scripts/r935_closed_space_tangent_primitives_on_a_saved_angular_registration.py) balances sampled tangent directions. Here closure and all seven angular harmonics follow from the two rotations for the whole time interval. The [implemented sphere family](../scripts/r939_integrate_two_finite_rotations_of_every_latitude_tangent_and_change_the_six_spatial_frame_velocities_of_the_entire_sphere.py) releases both finite sections and the spatial frame. A common metric at the requested tolerance remains to be attained.
