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

## The converse for two orbit boundaries with nonpositive geodesic curvature

Assume both boundary curves have constant signed geodesic curvature $c_i\leq0$. The sign is positive for the outer circle of a Euclidean planar annulus, with the boundary oriented so the annulus lies to its left. All statements in this section concern the complete physical annulus. They apply when each hard collar already agrees with a rotational donor up to the chosen boundary. In meridian arclength increasing from the first rim to the second, the two constants are $-p_s/p$ and $+p_s/p$ at their respective rims. This includes a shoulder with increasing radius and a cap approached with decreasing radius.

Let $C=\int|dv|_I^2dA$ and $T=2\pi/C$. Set $t=Tv$. Take the sign of the Hodge star such that $da=*dt$ has degree one. Its period is $2\pi$ by the flux identity, and its normal component vanishes at the boundary. It is the minimizing angular one-form. The coordinates $(t,a)$ give the regular flat cylinder $[0,T]\times(\mathbb R/2\pi\mathbb Z)$ up to a conformal factor. For example, in annular uniformization the capacity minimizer is the affine height by uniqueness, with its conjugate giving the polar angle. Therefore
$$
 I=e^{2h}(dt^2+da^2),\qquad -\Delta h=F=K e^{2h},\qquad
 \partial_\nu h=c_i e^h\quad\text{at }t=i.
$$
Here $i$ stands for 0 or $T$ and $\nu$ is the flat outward unit normal. These equations follow from the Gaussian and boundary geodesic curvature formulas in isothermal coordinates.

The vanishing of all the nonconstant signed moments in the first section means exactly that $F$ is a function of $t$. Indeed each nonzero Fourier coefficient in $a$ then integrates to zero against every continuous height test, and $F$ is continuous. For every angle shift $\beta$, the periodic difference $d(t,a)=h(t,a+\beta)-h(t,a)$ is harmonic. Green's formula gives
$$
 \int |\nabla d|^2\,dt\,da
   =\sum_{i=0,T}c_i\int d(i,a)\big(e^{h(i,a+\beta)}-e^{h(i,a)}\big)\,da\leq0.
$$
Each difference has zero angular mean. It follows that $h$ is independent of $a$. This proves the converse: on this class of complete annuli the vanishing moments characterize an actual rotational metric. Each boundary is traversed in arclength at constant speed. The angular origins on the two hard rings still have to be matched to their specified material phases. When the annulus and each donor share a physical open collar, the tangential generator agrees there after this registration: the two Killing fields agree on the common boundary and their covariant derivatives agree there, by the Killing equation and tangential differentiation. Uniqueness along normal geodesics continues the equality.

## A uniform metric bound using only one scalar potential

There is a quantitative sufficient test even when the target radius is unknown. An overbar denotes angular averaging in the conformal cylinder. For the same rotation difference, $-\Delta d=g=F(t,a+\beta)-F(t,a)$. Its boundary equation is $\partial_\nu d=-b_i(a)d$, with $b_i\geq0$ by the monotonicity of the exponential. Angular Poincaré and Green's formula yield
$$
 \|d\|_2\leq\|d_a\|_2\leq\|\nabla d\|_2\leq\|g\|_2.
$$
All norms in this display use $dt\,da$. The weak convexity inequality for the absolute value gives $(-\Delta+1)|d|\leq |g|+|d|$ in the interior and $\partial_\nu |d|\leq0$ at the boundary. Equivalently, test the weak equation with a nonnegative function times a smooth approximation of $\operatorname{sign}(d)$ and let its width tend to zero. The positive Neumann resolvent $(-\Delta_N+1)^{-1}$ then gives
$$
 \|d\|_\infty\leq 2C_T\|g\|_2,\qquad
 C_T^2=\frac1{2\pi T}\sum_{n\geq0,\ m\in\mathbb Z}
 \frac{2-\mathbf1_{n=0}}{(1+m^2+(n\pi/T)^2)^2}.
$$
A bound for every $T>0$ is
$
 C_T^2\leq\frac{1+\pi/2}{2\pi T}+\frac{3}{4\pi}.
$
Indeed, with $q^2=1+(n\pi/T)^2$ the sum over $m$ is at most $q^{-4}+\pi/(2q^3)$ by monotone integral comparison. Summing over both signs of $n$ bounds the respective series by $1+T/2$ and $1+2T/\pi$. To see the resolvent estimate, expand the resolvent kernel in the normalized angular exponentials and radial Neumann cosines and apply Cauchy–Schwarz at the evaluation point. Averaging over the shift uses $\operatorname{mean}_\beta\|g\|_2^2=2\|F-\bar F\|_2^2$ and proves
$$
 \|h-\bar h\|_\infty\leq 2\sqrt2\,C_T\|F-\bar F\|_2 .
$$

For any square-integrable radial comparison $G(t)$, the last residual obeys
$$
 \|F-\bar F\|_2^2\leq \int_X
 \frac{\big(K-G(t)|\nabla_I t|^2\big)^2}{|\nabla_I t|^2}\,dA.
$$
This follows from $|\nabla_I t|^2=e^{-2h}$. Thus the right side can be measured using the exact capacity potential and the shape two-jet alone. No angular inverse is required to evaluate it. If $\delta$ is $2\sqrt2 C_T$ times its square root, the actual relative Gram error against the explicit rotational reference $e^{2\bar h(t)}(dt^2+da^2)$ on the annulus is at most $e^{2\delta}-1$. For a preselected conformal profile $h_*(t)$, add $\|\bar h-h_*\|_\infty$ to $\delta$. This bound uses the true potential, a regular conformal annulus, and the stated boundary signs. Replacing the potential, its gradient, and the integrals by finite Ritz fields produces a numerical objective. A proof for a particular approximate field additionally needs their errors and the registrations at both physical hard openings.
