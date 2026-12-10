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

## The scalar curvature defect controls a true angular Gram component through two integrals

On a smooth material patch use the metric connection $\mathcal D$ on $TM\oplus\mathbb R$ determined by $g$ and $h=D/p$. With $S=g^{-1}h$ it acts by
$$
\mathcal D_X(Y,a)=(\nabla_XY-aSX,\,X(a)+h(X,Y)).
$$
For every scalar input on the positive-support branch, including an approximate solution, $Z=(v,p)$ obeys $\mathcal D_X Z=(X,0)$. Torsion-freeness and symmetry give $\mathcal R^\mathcal D(X,Y)Z=0$. Thus the skew curvature operator for a $g$-orthonormal material pair is a rotation about $Z$. Its normal-axis component has magnitude $|K_g-\det_g h|$ by the Gauss equation. The full operator norm is
$$
|\mathcal R^\mathcal D(e_1,e_2)|_{\rm op}
=|K_g-\det_g h|\frac{\sqrt{2H}}p .
$$
In particular the two Codazzi errors are determined by the same scalar error. This avoids estimating independent derivatives of $h$. The derivation applies on each smooth cell of a matched $C^2$ world, with the actual frame and one-sided bounds across its interfaces.

Use coordinates $(s,u)$ and transport an orthonormal identification $U(s,u)$ of this bundle with $\mathbb R^3$ along each $s$-curve. Define the single physical position $F=UZ$. Then $F_s=U(\partial_s,0)$. Define the ambient skew matrix $A$ by $\partial_u(UV)-U\mathcal D_u V=A UV$ for all sections $V$. Its $s$ derivative is the transported curvature, up to the orientation sign, because the corresponding $s$ error is zero. Its rotation axis at $\sigma$ lies along $F(\sigma,u)$. Consequently,
$$
|F_u-U(\partial_u,0)|\le
\|A(s_0,u)\|_{\rm op}\sqrt{2H(s,u)}
+\int_{s_0}^{s}\sqrt{\det g}\,|K_g-\det_g h|\frac{\sqrt{2H}}p(\sigma,u)\,
                \ell_g(\sigma,s;u)\,d\sigma .
$$
Here $\ell_g$ is the $g$-length along that radial curve. The second factor of radial length comes from subtracting $F(\sigma,u)$ inside the skew action on $F(s,u)$ and using the exact speed $|F_s|=\sqrt{g_{ss}}$. For reversed $s$, use the corresponding oriented interval and positive length. With this bound denoted by $E$, the relative induced-Gram operator error is at most $2a+a^2$, $a=\sqrt{g^{uu}}E$, because only the $du$ column differs. The initial angular mismatch term vanishes only for the actual matching boundary frame. A polar chart needs its own control as $g^{uu}$ diverges. Bounds on sampled nodes do not give a continuous integral enclosure. Estimating the geometry of a resulting approximate world still requires its actual second jets and tube.

### A closed graph identity constrains every straight time segment in the scalar field

Let $b$ be any $C^2$ material scalar, $U=|db|_g^2$, $Q_g(b)=\det_g(\nabla^2_g b)+K_g U$, and $a>0$. For the graph of $\sqrt a\,b$ over the actual initial surface one has
$$
g_a=g+a\,db\otimes db,\quad dA_a=\sqrt{1+aU}\,dA_g,\qquad
K_a=\frac{K_g+aQ_g(b)}{(1+aU)^2}.
$$
The ambient sectional term is $K_g/(1+aU)$ and the graph second form contributes $a\det_g\nabla^2 b/(1+aU)^2$. Gauss--Bonnet consequently gives
$$
2\pi\chi(M)=\int_M\frac{K_g+aQ_g(b)}{(1+aU)^{3/2}}\,dA_g .
$$
This holds for a $C^2$ initial immersion as well: realize the graph as $(F_0,\sqrt a\,b)$ in $\mathbb R^4$ and approximate both position and scalar in the $C^2$ topology. All coefficients appearing on the right converge uniformly on every fixed regular compact chart.

If $H_t=H_0+t b$ solves the scalar Gauss equation at every time then its quadratic coefficient $Q_g(b)$ vanishes. Taking $a\to\infty$ yields $\int_{db=0}K_g\,dA_g=2\pi\chi(M)$. More precisely the pushforward by $U$ of the signed measure $K_g\,dA_g$ is $2\pi\chi(M)\,\delta_0$. Indeed all its positive-order moments vanish by differentiating the identity at zero, and polynomial approximation on the compact range of $U$ identifies the measure. A nonconstant analytic $b$ on a closed connected sphere has an area-zero critical set and therefore cannot define an exact straight time segment. For a finite piecewise analytic $b$ the union of the cells on which $b$ is constant must carry a total signed curvature of $4\pi$. These statements concern literal affine time dependence of $H$; nonlinear scalar and Cartesian movies remain available.

There is also an immediate finite obstruction in scalar residual units. For any measurable region $D$ containing the support of $Q_g(b)$,
$$
\|Q_g(b)\|_\infty\ge
\frac{|2\pi\chi(M)-\int_M K_g(1+aU)^{-3/2}\,dA_g|}
{a\int_D(1+aU)^{-3/2}\,dA_g}.
$$
At times $0,1/2,1$ of the straight segment the second difference of $R(H_t)$ equals $Q_g(b)/2$. When both endpoint fields solve the scalar equation, the midpoint residual is exactly $-Q_g(b)/4$. An induced-metric error in $C^0$ requires a separate estimate; the display measures curvature-equation residual. On this mirror sphere the two equal cap contributions can be integrated on one hemisphere; on the unchanged cylindrical metric the actual difference of squared radii depends only on arclength, hence $K_g=Q_g(b)=0$ there.

### Signed angular transport and independent scalar tests

The unintegrated identity gives the complete angular correction with its signs. Let $d$ be the signed area density of $(\partial_s,\partial_u)$ in the chosen oriented tangent frame, so $|d|=\sqrt{\det g}$. Write $A X=a\times X$. With connection curvature $\mathcal R_{su}=[\mathcal D_s,\mathcal D_u]$ and the convention above,
$$
a_s=-d(\det_g h-K_g)F/p,\qquad F_u=U(\partial_u,0)+a\times F.
$$
Indeed differentiating $A=U_uU^{-1}-U\Omega_uU^{-1}$ gives $A_s=-U\mathcal R_{su}U^{-1}$. The normal component of the curvature rotation vector on an oriented orthonormal pair is $\det_g h-K_g$ since its action on the second tangent vector has first tangent component $K_g-\det_g h$. With $T$ along the circumferential tangent and $\partial_s=b_1T+b_2V$, one has $d=-b_2|\partial_u|$. The actual initial angular connection determines $a(s_0)$. For the flat metric and $H=p^2/2$ constant with compatible initial circle frame, $a\times F=(\cos(s/p)-1)T_0$ on the reference meridian; direct differentiation gives the same sign. This expression retains the vector cancellations of the radial curvature errors.

For compactly supported material test functions $\psi$, or on a smooth closed sphere, the scalar Gauss polynomial has a first-derivative weak form:
$$
\int\psi R(H)\,dA=\int\left[\psi(1-2K_gH)+\nabla\psi\cdot v+
 \tfrac32\psi K_g|v|^2-\tfrac12\operatorname{cof}_g(\nabla^2\psi)(v,v)\right]\,dA.
$$
The divergence of $(\Delta H)v-(\nabla^2H)v$ is $2\det_g\nabla^2H-K_g|v|^2$. Two integrations by parts give the identity. Taking $\psi=1$ yields $\int K_g(2H-\tfrac32|dH|^2)\,dA=A_g$ for an exact global solution. A cap test touching the rim requires the boundary terms; the implementation uses test fields with vanishing value and normal derivative at the waist and vanishing outside its integration region.

For a fixed $g$ the focal/support cones are convex along any affine interpolation between two complete scalar fields. Its exact scalar defect is
$$
R((1-t)H_0+tH_1)=(1-t)R(H_0)+tR(H_1)
-t(1-t)\big[\det_g\nabla^2(H_1-H_0)+K_g|d(H_1-H_0)|^2\big].
$$
This gives a continuous-time test for an explicitly fixed interpolation. The boundary values must belong to that same interpolation. Changing time meshes or the waist data constructs different fields and does not establish frozen-object refinement.

An independent variable-coefficient check used the flat chart $(s,u)$ and $H=2+0.04\sin u+0.11s\cos(2u)+0.025s^2\sin u$, with identity initial frames and their full nonzero initial angular connection mismatch. At $s=0.63$ and 19 distinct angles, the signed-integral angular tangent was compared with centered differences of the actual transported position at $u\pm1.4\times10^{-5}$. For 64, 128, 256 and 512 midpoint radial steps the largest differences were respectively $5.591\times10^{-7}$, $1.398\times10^{-7}$, $3.495\times10^{-8}$ and $8.727\times10^{-9}$. This is an independent two-dimensional consistency check, not a bound on the fifth-sphere cap.

### A finite integral correction uses the same material metric

For the fixed initial $H_0=|F_0|^2/2$, the closed weak formula eliminates both its area term and the cylindrical contribution exactly. The total scalar residual at a candidate $H$ is
$$
\int K_g\left[-2(H-H_0)+\tfrac32\bigl(|\nabla H|^2-|\nabla H_0|^2\bigr)\right]dA_g.
$$
For a waist-clamped spatial direction $\phi$, this signed integral at $H+a\phi$ is a quadratic with linear coefficient $\int K_g[-2\phi+3\langle\nabla H,\nabla\phi\rangle]dA_g$ and quadratic coefficient $\tfrac32\int K_g|\nabla\phi|^2dA_g$. On a region of strictly positive or negative curvature its quadratic coefficient takes that sign for every nonzero compact trial gradient. The driver computes roots for the actual disk fields, tests small roots in the complete pointwise support and two principal curvature constraints, and reconstructs retained candidates as actual positions. Numerical quadrature of this identity is recorded separately from the capwise strong residual and from every physical Gram entry.
