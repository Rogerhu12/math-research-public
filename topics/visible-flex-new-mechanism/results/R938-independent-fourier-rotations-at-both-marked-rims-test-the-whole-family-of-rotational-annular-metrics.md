# Independent Fourier rotations at the two registered rims test every rotational annular metric

Let $I$ be the metric of an annulus with both boundary angles marked. Let $E$ be its boundary Dirichlet form on a finite real trace space. Include complete sine/cosine pairs for every retained nonzero order on both ends, and quotient the common constant. Suppose a registration of this annulus satisfies $(1-\epsilon)g\le I\le(1+\epsilon)g$ for a rotational metric, with arbitrary positive radial profiles and any allowed relative terminal phase. Let $L$ and $U$ be quadratic forms satisfying $L\preceq E\preceq U$, with $U$ positive definite.

For each Fourier order $j$ choose an independent angle $\beta_j$. On the two ends apply the same rotation $R(\beta_j)$ to the two Fourier coefficients of that order and keep the constant trace fixed. Write $S$ for this combined action. Then
$$
 \lambda_{\max}(L,S^TUS)\ \le\frac{1+\epsilon}{1-\epsilon}.
$$
Consequently a single such matrix pair with generalized eigenvalue $b>1$ gives the uniform lower bound $\epsilon\ge(b-1)/(b+1)$. The $\beta_j$ can be selected after inspecting a particular measured surface. A finite search gives a valid witness as soon as its energy bounds and its tested Rayleigh quotient have rigorous integration enclosures.

In fact, in conformal cylinder length $T$ the off-diagonal block of the reference form for order $j$ is a scalar multiple of $R(j\delta)$, where $\delta$ is the relative registration of the two ends. Its diagonal blocks are scalar. Thus $S$ preserves the reference form $D$ simultaneously for every $T$ and $\delta$. The pointwise metric comparison gives $k^{-1}D\preceq E\preceq kD$ with $k=\sqrt{(1+\epsilon)/(1-\epsilon)}$. For each trace $f$ it follows that
$$
 L(f)\le E(f)\le kD(f)=kD(Sf)\le k^2E(Sf)\le k^2U(Sf).
$$
The conclusion follows by maximizing over $f$. The proof of the Dirichlet comparison, admissible stream lower forms, and the explicit two-ended reference blocks appear in [the general marked-annulus result](R938-the-boundary-dirichlet-form-of-a-registered-world-annulus-tests-all-rotational-material-clocks-and-gives-a-physical-shape-direction.md).

As a consequence, take traces $f,h$ supported on disjoint sets of Fourier orders and with positive energies. The transformation that changes the sign of all orders of $h$ preserves every rotational reference. Applying the inequality to $f+th$ and $f-th$, using either sign, and taking $t=\sqrt{E(f)/E(h)}$ gives
$$
 \frac{|E(f,h)|}{\sqrt{E(f)E(h)}}\le\epsilon .
$$
This allows the joint work of both ends within either collection of modes. It imposes a geometric requirement on the physical position independent of any interior material reparametrization fixing the two boundary circles.

For sharp physical search directions at a fixed finite quadrature, suppose $f^T S^T U S f=1$ and $f$ attains the simple largest generalized eigenvalue $b$. Differentiation with fixed boundary traces gives
$$
 db=f^T(dL)f-b(Sf)^T(dU)(Sf).
$$
For a primal stationary energy its spatial derivative is the energy-tensor variation on its minimizing trial. For a stationary stream lower form the sign reverses on its maximizing trial. Thus one selected phase witness supplies a gradient in the actual Cartesian positions. At a multiple eigenvalue the same formula differentiates the fixed Rayleigh witness. Numerical upper and lower Galerkin matrices require a separate integration bound for rigorous inequalities on a continuous surface.

The implementation uses a shared interior stiffness factorization for all primal traces, a full stream space including the degree-one angle for the lower matrix, and the actual two registered physical boundary angles. It also records the physical area and the untransformed fixed-metric comparison. [Numerical response operator](../scripts/r938_recover_the_multimode_dirichlet_form_and_its_spatial_derivative_on_both_complete_registered_polar_rims.py)
