# Weighted harmonic height and angle for a prescribed physical radius

Work on the oriented marked annulus $[a,b]\times\mathbb S^1$, with coordinates $(y,p)$ and orientation $dy\wedge dp$. Keep a fixed material metric $g$ and a fixed physical cylindrical axis through $O$. Prescribe a positive periodic radius $r$ such that $k=g-dr\otimes dr$ is positive definite everywhere. The cylindrical map is $X=(O+r(\cos\theta,\sin\theta),z)$, with one turn of $\theta$ along increasing $p$. Choose the orientation of $(z,\theta)$ to agree with the actual initial collar. The opposite sign is obtained by changing the Hodge-star sign throughout. Here $*_kdy=dp$ in a positively oriented Euclidean orthonormal chart. Assume enough regularity for the primitives and boundary traces used below. For example $C^{2,\alpha}$ data and a uniformly positive $C^{1,\alpha}$ coefficient matrix give the needed classical regularity for the linear Dirichlet problem. For merely $C^2$ data the statements about a proposed $C^2$ immersion are necessary; a converse construction must establish its own two-jets.

**One height and its period.** Exact isometry says $k=dz\otimes dz+r^2d\theta\otimes d\theta$. Two covectors give this decomposition on the chosen orientation precisely when they form a positively oriented orthonormal coframe for $k$. Equivalently
$$
|dz|_k^2=1,\qquad d\theta=r^{-1}*_k dz .
$$
Thus the height of any exact solution with prescribed two boundary heights is the unique Dirichlet solution
$$
\partial_i(A^{ij}\partial_j z)=0,\qquad
 A={\sqrt{\det k}\over r}\,k^{-1}.
$$
Indeed the components of $\omega=r^{-1}*_kdz$ are $\omega_y=-(A\nabla z)^p$ and $\omega_p=(A\nabla z)^y$. Uniform ellipticity and positivity give uniqueness by testing the homogeneous problem with its solution. The closed form $\omega$ has one common period $P=\int_0^{2\pi}(A\nabla z)^y\,dp$, independent of $y$. If $P=2\pi$, its primitive modulo $2\pi$ gives a single-valued degree-one angle after one choice of additive phase. If in addition $|dz|_k^2=1$, the resulting $X$ has metric $g$ on this whole annulus, subject to the physical end matching below. These conditions do not involve integrating an initial angle ODE through the strip.

For any such $z$ let $\lambda=|dz|_k^2$. Without assuming the eikonal equation, if $P>0$ a numerical candidate can take $d\hat\theta=\gamma\omega$, $\gamma=2\pi/P$. The tensor $dz^2+r^2d\hat\theta^2$ has eigenvalues $\lambda,\gamma^2\lambda$ relative to $k$, also at zeros of $dz$ by continuity. Since $0<k\preceq g$, adding back $dr^2$ gives the pointwise full relative Gram bound
$$
\big\|g^{-1/2}(X^*e-g)g^{-1/2}\big\|_{\rm op}
 \le \max\bigl(|\lambda-1|,\ |\gamma^2\lambda-1|\bigr).
$$
Here $X$ uses this actual rescaled primitive. Rescaling can change the physical angular trace. If a finite angle is solved independently, put $h=r\,d\theta-*_kdz$. The exact residual tensor for that map is
$$
X^*e-g=(\lambda-1)k+(*_kdz)\otimes h+h\otimes(*_kdz)+h\otimes h.
$$
This identity measures both covector errors with respect to the same physical radius and material metric.

**Two fixed rims and their two rigid constants.** If both angular traces are prescribed as physical lifts of degree one, set $\theta=p+v$ with $v$ periodic. The Dirichlet solution for $\theta$ uses the distinct positive coefficient $C=r\sqrt{\det k}\,k^{-1}$. This follows by inverting $d\theta=r^{-1}*_kdz$ to $dz=-r*_kd\theta$. For arbitrary admissible smooth heights and lifts one has
$$
\int\!\left(\nabla z^T A\nabla z+\nabla\theta^T C\nabla\theta\right)\,dy\,dp
 -2\int_{\partial} z\,d\theta
 =\int r\,\big|d\theta-r^{-1}*_kdz\big|_k^2\,dA_k .
$$
The cross term is $2\,dz\wedge d\theta$, and $z\,d\theta$ is globally single-valued. The boundary integral is fixed by the two specified traces. Therefore the two independent harmonic extensions together minimize this coupling defect. Its vanishing gives weighted conjugacy; the remaining eikonal error is distinct.

If the physical problem actually permits a relative vertical displacement $t$ and a relative rotation $s$ about this chosen axis at the upper circle, solve once with the unshifted data to get $z_0,\theta_0$. Let $u_A,u_C$ be the two respective solutions with Dirichlet values zero at the lower rim and one at the upper rim. The capacities $c_A=\int\nabla u_A^T A\nabla u_A>0$ and $c_C=\int\nabla u_C^T C\nabla u_C>0$ equal their increasing-$y$ fluxes. This follows by Green's identity with the constant edge values. The new fields are $z_0+t u_A,\theta_0+s u_C$. Write $P_0,Q_0$ for the increasing-$y$ fluxes of $z_0,\theta_0$ in their own equations. Integration by parts against $u_A,u_C$ shows that the change in the left side of the last identity is
$$
2t(P_0-2\pi)+t^2c_A+2sQ_0+s^2c_C .
$$
The term $-4\pi t$ comes from the true upper degree-one angle. Thus unrestricted minimizers are $t=(2\pi-P_0)/c_A$, $s=-Q_0/c_C$. They give exactly the two required periods of the independently reconstructed conjugate forms, $2\pi$ for angle and zero for height. The residual need not vanish. For prescribed physical cap poses these constants are fixed data. Admissible intervals or a prescribed twist class restrict the two scalar minimizations accordingly. Different lifts separated by $2\pi$ may have the same physical boundary positions and different interior registrations. A rigid change of a full cap belongs to the same candidate at every time and requires remeasurement of its geometry and the initial full diameter.

**Complete matching and scope.** Prescribe both angular derivatives on each true end from $d\theta=\omega$, all three second derivatives from $\partial_j\omega_i$, and the height derivatives from that same $z$. Check the two angular traces as functions and their relative anchor by integrating $\omega$ along a transverse path with the specified lift. Boundary Dirichlet height alone only fixes its tangential trace. For $e=(\cos\theta,\sin\theta)$ and $t=(-\sin\theta,\cos\theta)$ the horizontal parts of the true spatial jets are
$$
X_i^h=r_i e+r\theta_i t,\qquad
X_{ij}^h=(r_{ij}-r\theta_i\theta_j)e+
        (r_i\theta_j+r_j\theta_i+r\theta_{ij})t .
$$
Their vertical parts are $z_i,z_{ij}$. Since $r>0$ these comparisons are equivalent to matching the full cylindrical jets, along with the physical position, at the two labelled circles. A construction retaining prescribed open collars must agree with their fields throughout. A positive tensor on a band, or weighted conjugacy with both periods, does not by itself check the remainder of the closed surface, the moving–stationary contacts, or the entire macroscopic motion.

This is a radius-dependent physical reduction of the cylindrical construction for material `800ba02b033bfbff951208eb99f47e5c8c5e250292fad1b28f4d6ddecd1e89bb`. In two dimensions $\det A=r^{-2}$, whereas the conductivity of the ordinary intrinsic unweighted capacity problem has determinant one. No new numerical value is claimed here.

**A necessary quantitative test for a fixed spatial radius.** Suppose an actual cylindrical map of the prescribed boundary data, degree and orientation has relative Gram error at most $\eta$. Set $s=|dr|_g^2<1$ and assume pointwise $\xi=\eta/(1-s)<1$ on the whole band. Since $k\succeq(1-s)g$, subtraction of the same $dr^2$ gives
$$
(1-\xi)k\preceq dz^2+r^2d\theta^2\preceq(1+\xi)k.
$$
The singular values of the matrix with rows $dz,r\,d\theta$ in a positive $k$-orthonormal frame lie between $\sqrt{1-\xi}$ and $\sqrt{1+\xi}$. The lower endpoint is positive, so the sign fixed on the actual collar cannot change on the connected band. In the positive orientation, its squared Frobenius norm minus twice its determinant equals $(\sigma_1-\sigma_2)^2=r^2|d\theta-r^{-1}*_kdz|_k^2$. Therefore the minimum energy defect $\mathcal D_{\min}$ for the two genuine boundary traces must satisfy
$$
\mathcal D_{\min}\le
\int {(\sqrt{1+\xi}-\sqrt{1-\xi})^2\over r}\,dA_k .
$$
If fixed boundary constants are released, minimize only over their actual admissible values and twist classes. The same necessary upper bound holds for the resulting minimum. It is an implication for this prescribed physical $r$ and the independent pointwise metric tolerance. Conforming finite-dimensional Ritz fields with exact hard boundary data and exact integration give an upper estimate of $\mathcal D_{\min}$. Exclusion would require a sufficiently large certified lower bound for that minimum and a rigorous upper enclosure of the right side. The floating-point Dirichlet fit and its approximate quadrature provide candidate maps and error observations.
