# Signed Gauss area in the intrinsic harmonic coordinates of a rotational annulus

Let $X$ be a smooth regular immersion of a compact annulus with two marked boundary components. Let $v$ take the constant values 0 and 1 there and minimize its intrinsic Dirichlet energy. Let $da$ minimize that energy among closed one-forms of period $2\pi$ around the annulus. A choice of additive phase defines the circle-valued angle $a$. The magnitude of the complex number below is independent of this choice.

If the induced metric is rotational and the two boundaries are its orbits, then for every nonzero integer $m$ and continuous real $P$,

$$
  \int P(v)e^{ima}\,K\,dA=0.
$$

Indeed, in orthogonal polar cylinder coordinates $ds^2+p(s)^2 du^2$, uniqueness makes $v$ a function of $s$. The closed degree-one form $du$ has zero divergence, zero normal component on both boundary circles, and is therefore the minimizer. Thus $a=u+\mathrm{constant}$. Both $K$ and the area density depend only on $s$, so integration in $u$ gives zero. This argument includes variable positive, zero and negative curvature on the same annulus. An arbitrary common rotational metric and a constant material shift between the rims are allowed. For a numerical trial pair $v,a$, the residual also includes its harmonic approximation error. A passage from nonzero moments to an exclusion at a specified positive metric tolerance requires an additional stability estimate.

## The spatial derivative from one position two-jet

Use material coordinates $(x,u)$ with $N=X_u\times X_x/A$ and $A=|X_u\times X_x|$. Write $T$ for the two-row matrix with rows $X_x,X_u$, $g=TT^\top$ and $F=g^{-1}T$. Write $L=N\cdot X_{xx}$, $M=N\cdot X_{xu}$ and $C=N\cdot X_{uu}$. The signed Gauss measure has density
$$
 G=\frac{LC-M^2}{A}=N\cdot(N_u\times N_x)
$$
with respect to the positive parameter measure $dx\,du$. For a fixed scalar weight $h$, define
$$
 S=\frac{C X_{xx}-2M X_{xu}+L X_{uu}}{A}.
$$
For a variation $V=\delta X$, the first- and second-derivative coefficients in $\delta G$ are
$$
 D_i=-(F_i\cdot S)N-G F_i,\qquad
 (D_{xx},D_{xu},D_{uu})=(C,-2M,L)N/A.
$$
Specifically $\delta G=\sum_iD_i\cdot V_i+D_{xx}\cdot V_{xx}+D_{xu}\cdot V_{xu}+D_{uu}\cdot V_{uu}$. This follows by differentiating $LC-M^2$, using $\delta N=-\sum_i(N\cdot V_i)F_i$ and $\delta A/A=\sum_i F_i\cdot V_i$. It gives the exact derivative of a finite point quadrature when its parameter nodes and weights are fixed.

There is a first-derivative formula for the continuous integral. Suppose the immersion's normal is fixed on both boundary circles. Differentiating the sphere area form gives
$$
 \delta G=\partial_u\big[N\cdot(\delta N\times N_x)\big]
          -\partial_x\big[N\cdot(\delta N\times N_u)\big].
$$
The terms with two normal derivatives are tangent triple products on the sphere and vanish. The mixed derivatives cancel. Periodicity and the fixed boundary normals therefore give
$$
 \delta\int hG\,dx\,du=
 \int\delta N\cdot\left[h_x(N_u\times N)-h_u(N_x\times N)\right]dx\,du.
$$
For $C^2$ positions and $C^2$ variations, the divergence identity holds distributionally, by smooth approximation of the $C^1$ normal map and its variation, or by Stokes' theorem for the pullback on the swept cylinder. Continuous first derivatives suffice on the right. In particular the fixed-weight total with $h=1$ is locally constant under variations fixing the boundary normals. This furnishes a quadrature comparison against the independently differentiated determinant formula.

For a varying weight $h=P(v)\cos(ma)$ or $P(v)\sin(ma)$ one adds $\int G(h_v\,\delta v+h_a\,\delta a)\,dx\,du$. In a fixed-gauge Ritz trial space each of the two resulting linear functionals is obtained by solving the transpose of its own stiffness equation with the signed right-hand side $G h_v$ or $G h_a$. The normal derivative and the resulting first variations of the two intrinsic energies use only the position two-jet. The derivative of the angular amplitude takes the cosine-sine projection on the nonzero moment pair. At a zero pair its two signed components remain available separately.

[Implementation of the signed moments, direct spatial derivative and two harmonic adjoints](../scripts/r938_measure_the_signed_gauss_area_in_intrinsic_capacity_coordinates_and_differentiate_its_complete_shape_and_trial_fields.py).
