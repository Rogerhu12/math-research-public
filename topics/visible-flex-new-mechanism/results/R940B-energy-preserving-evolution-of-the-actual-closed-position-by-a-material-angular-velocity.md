# Evolving the actual closed position by projected angular velocities

Let $\gamma$ be the unit round metric on the marked sphere and $X$ a $C^{2,\alpha}$ immersion, $0<\alpha<1$. Let $\Pi$ be the round $L^2$ orthogonal projection of vector-valued one-forms onto exact forms, componentwise. We evolve the *current* physical gradient by
$$
 \partial_t U=\Pi(\omega(t,x)\times U),\qquad U(0)=dX.
$$
The cross product acts on each of the two world vectors in the one-form. This defines an actual closed physical position at every time. It can also be used as a finite deformation acting on a pre-existing physical position. All pointwise metric, material displacement and reach conclusions require their own bounds below or direct verification.

## Existence and preservation of total Dirichlet energy

Suppose $\omega$ is continuous in time into $C^{1,\alpha}$. Then $\Pi=d\Delta_\gamma^{-1}\operatorname{div}_\gamma$ is bounded on $C^{1,\alpha}$ one-forms by the Schauder estimate on the sphere, with inverse taken on zero means. The exact forms are a closed subspace, since $\Pi$ is a bounded projection. The equation is a linear ODE on that Banach space with continuous bounded coefficients. The uniformly convergent iterated time-integral series on a compact time interval gives its unique $C^1$-in-time solution. Integrating $U=dY$ with $Y$'s mean fixed at that of $X$ gives $Y\in C^1_t C^{2,\alpha}_x$ and $Y(0)=X$. If $\omega$ has one continuous time derivative into $C^{1,\alpha}$, the equation gives two continuous time derivatives in the same position space.

On the closed $L^2$ exact subspace the generator is skew-adjoint: for exact $U,V$ the inner product $\langle V,\Pi(\omega\times U)\rangle$ equals $-\langle\Pi(\omega\times V),U\rangle$. Consequently $\int |dY_t|_\gamma^2dA_\gamma=\int |dX|_\gamma^2dA_\gamma$ at all times, including when different spatial generators do not commute. A constant spatial rotation is one special case. Preserving this single integrated trace does not establish preservation of the three pointwise Gram entries.

## Strong error of an actual physical path

The following also applies to an approximate velocity solve. For an actual position path $Z(0)=X$, define
$$
 A=\omega\times dZ,\quad f=*dA,\quad r=\operatorname{div}_\gamma(d\dot Z-A).
$$
In an oriented orthonormal frame $f=(D_1\omega)\times dZ(e_2)-(D_2\omega)\times dZ(e_1)$. The cancellation is $d^2 Z=0$. Hodge decomposition of $d\dot Z-A$ has divergence $r$, exterior derivative $-*f$ in the equivalent scalar notation $*d(d\dot Z-A)=-f$, and zero harmonic component on $S^2$. Using the directional Green bound from [the exact-part theorem](R940B-the-exact-part-of-a-rotated-material-differential-and-its-whole-sphere-error.md), one gets
$$
 \|(d\dot Z-A)(v)\|\le(\|r\|_\infty+\|f\|_\infty)|v|_\gamma .
$$
For the exact projected-angular-velocity equation $r=0$. At each fixed label solve $\partial_t Q=[\omega]_\times Q$, $Q(0)=I$. Variation of constants in $\partial_t dZ(v)=\omega\times dZ(v)+(d\dot Z-A)(v)$ gives
$$
 |dZ_t(v)-Q(t)dX(v)|\le |v|_\gamma\int_0^t(\|r\|_\infty+\|f\|_\infty)\,ds.
$$
With $m=\min_{|v|_\gamma=1}|dX(v)|>0$, let $\epsilon$ be this time integral divided by $m$. If $\epsilon<1$, all tangents are regular and the relative operator error from $X^*e$ is at most $2\epsilon+\epsilon^2$. Starting with a different metric $g$, use the actual initial relative error and compare the two tangent norms to $g$. A finite quadrature energy, weak load residual, or small curl at only a few times cannot supply this bound. Continuous reach and a large rigid-motion-quotiented displacement remain independent conditions.

## A finite energy-preserving physical path with a computable control gradient

Take mean-zero scalar functions $\psi_i$ whose gradients form a linearly independent family. Include the three Cartesian coordinates of $X$ (after subtracting their means), or otherwise require that the original $dX$ be represented exactly. Remove any exact linear dependencies without changing this scalar space. Put $Y=c_0+\sum_i \psi_i C_i$, with $C_i\in\mathbb R^3$ and fixed spatial mean $c_0$. Write
$$
 G_{ij}=\int\langle d\psi_i,d\psi_j\rangle_\gamma,\quad
 M=G\otimes I_3,\quad
 S_{ij}(t)=\int\langle d\psi_i,d\psi_j\rangle_\gamma[\omega(t,x)]_\times .
$$
Then $M$ is positive definite and the assembled block matrix $S$ is skew-symmetric. The genuine Galerkin ODE is $M\dot C=S(t)C$. With a common positive quadrature rule the algebra and energy preservation are exact for the correspondingly defined finite matrices whenever the measured $M$ remains positive definite. A quadrature nullspace does not certify a genuine functional dependency.

On a time step of length $h$, use a sampled midpoint $S$ and solve
$$
 (M-hS/2)C_+=(M+hS/2)C_-.
$$
The left side is invertible since its quadratic form equals that of $M$. Taking the scalar product of the difference equation with $C_++C_-$ proves $C_+^{\mathsf T} M C_+=C_-^{\mathsf T}M C_-$. Replacing $h$ by $s\in[0,h]$ on this interval yields an explicit rational, energy-preserving arc from $C_-$ to $C_+$. Its derivative is $(M-sS/2)^{-1}S(C_-+C(s))/2$. Hence the true spatial velocity, its divergence relative to any declared physical $\omega(t)$, and the three Grams can be evaluated on the same position field between knots. Piecewise arcs are continuous in time into the spatial two-jets. A recorded smooth monotone endpoint clock gives matching time derivatives if desired. To refine toward a fixed nonautonomous ODE, retain its original continuously varying control, and refine its integration; constant generators chosen independently of a fixed limit are a different input.

For a finite terminal linear objective, pull its covector $p_+$ back across one step by solving $(M-hS/2)^{\mathsf T}z=p_+$ and setting $p_-=(M+hS/2)^{\mathsf T}z$. Its exact directional derivative contributed by a change $\delta S$ is $hz^{\mathsf T}(\delta S)(C_++C_-)/2$. This follows by differentiating the same finite linear solve. For signed material anchors the finite covector has entries $(\sum_j a_j\psi_i(x_j))u$ for physical direction $u$; modifying both the initial and moving positions requires both endpoint variations. Point masses in two dimensions do not generally define bounded evaluation functionals on the full Dirichlet energy space. The finite coefficient derivative just derived is valid without asserting an $L^2$ exact-form adjoint for a continuum point mass.


## A large material displacement within a measured energy sphere while preserving specified jets

This is a finite-dimensional construction on a returned physical trajectory, with the same three physical coordinates at every label. Fix a scalar coefficient space with positive measured gradient Gram, choose an orthonormal gradient basis, and keep the orthogonal complement of the donor differential unchanged. For each of the three coordinates the residual is still an exact differential, since it is the difference between the donor differential and the differential of a scalar linear combination. The resulting genuinely defined donor at time $t$ can be written $Y_\perp(t,p)+\psi(p)C(t)$. The coefficient norm is Frobenius. Changing $C(t)$ by an orthogonal transformation of its flattened $3m$ entries preserves the defining energy at each time, including all contributions from the unchanged residual. An additive translational gauge can be chosen once at a reference label or by the initial mean. Nothing requires replacing a nonpolynomial donor by the interpolation of its endpoints.

For positions, tangent or Hessian components at specified material labels, place the desired evaluation rows of $\psi,d\psi,\nabla^2\psi$ in a matrix $L$. Use the same local coordinates or the same covariant derivative for the old and new positions. If $Z=\ker L$, the summand $C_Z$ in $Z\otimes\mathbb R^3$ is free to rotate by an arbitrary special orthogonal transformation there. All rows $LC$ then remain identical at **every** time. For an ordered sphere contact, keeping the source position and its two tangents and the target position preserves that contact and its normal whenever the source is regular. Both orders can be protected by keeping both tangents at each end. Preserving the full spatial two-jet at a label also preserves its principal curvatures. These exact statements concern the selected material labels and the defining linear constraints. A numerically truncated nullspace must report the actual leakage in the original rows.

At a target time fix material weights with $\sum w_i=0$, $\sum|w_i|=1$. Put $a=P_Z\sum_iw_i\psi(p_i)$, $c=C_Z$, and let $b$ be the signed moment contributed by the whole unchanged remainder, including $C-C_Z$. For a free rotation $U$ the final signed moment is
$$
 b+(a^\mathsf T\otimes I_3)Uc.
$$
For $a,c\ne0$ and $\dim Z\ge2$ its range is the entire closed ball with center $b$ and radius $r=|a|\,|c|$. Indeed the linear readout has three equal nonzero singular values $|a|$. Any prescribed displacement of length at most $r$ has a preimage of norm at most $|c|$ in the orthogonal complement of its kernel. Add a vector in that kernel to attain norm $|c|$, and rotate the original $c$ to it within the oriented coefficient space. For $\dim Z=1$ only the boundary sphere is attained. If $a$ or $c$ vanishes the readout is a singleton. In all cases the sharp maximum of the norm is $|b|+r$. It gives a maximum for this one finite witness on this one coefficient orbit. It is not an upper bound for the full material displacement. An actual moment at a candidate does give the lower bound $|\sum_iw_iY_t(p_i)|-|\sum_iw_iY_0(p_i)|$ for the material displacement after optimizing all translations and both components of $O(3)$.

An explicit rank-two rotation can reach a prescribed directional threshold when feasible. For a unit physical direction $u$, set $e=c/|c|$, $d=(a/|a|)\otimes u$, $k=e\cdot d$ and $v=(d-ke)/\sqrt{1-k^2}$ if $|k|<1$. The plane rotation through $0\le\theta\le\arccos k$ sends $e$ to $e\cos\theta+v\sin\theta$, with signed readout
$$
 u\cdot b+r\cos(\arccos k-\theta).
$$
To reach a target $T$ between the initial readout and the maximum, the smallest rotation angle is $\arccos k-\arccos((T-u\cdot b)/r)$. A smaller angle cannot do so by the spherical triangle inequality. For $k=-1$ choose any perpendicular $v$ in the free space and the readout is $u\cdot b-r\cos\theta$; for $k=1$ the maximum is already attained. Taking $u=b/|b|$ when possible gives the extremum of the norm. If the initial diameter is known only at sampled labels, substituting $0.3D_{\mathrm{sample}}$ is candidate design. The comparison with the actual continuous initial diameter remains necessary.

Use this same fixed plane rotation with angle $\theta\,s(t)$ throughout the original physical trajectory, where $s(0)=0$, $s(1)=1$ and the time clock is $C^2$. It reaches the chosen terminal moment, preserves the projected energy at every time and retains the chosen jets at every time. It need not be generated by a single pointwise cross product field. Give it a separate physical candidate identity and measure all three pointwise Grams, both normal-ball orders, full material amplitude and image congruence on the actual resulting trajectory.

## 5. One spatial update realizing several whole-body observations at several times

In the measured finite space of §4 let $d=3\dim Z$ and identify each coefficient array with a vector in $\mathbb R^d$. Take $k$ positive material times $t_j$, and put $C=[c(t_1),\ldots,c(t_k)]$. Evaluate the same list of real linear functionals at these times. The matrix $A$ of the list may include Cartesian positions, either tangent, any second Cartesian derivative, and signed material moments including those of §4. Known terms from the unchanged field at each time are subtracted from the desired values to give a matrix $B$. In particular each column of $B$ may differ. Rows from different patches are taken in their own registered material coordinates. Specifying the six vectors of an existing regular target jet specifies its actual two tangents, normal, metric and second fundamental form there. The existence test below also applies when only a subset of those rows is prescribed.

We seek one physically realized coefficient rotation $O$ with $AOC=B$. Let $A^\dagger$ be the Euclidean Moore–Penrose inverse, let $Z_0$ have orthonormal columns spanning $\ker A$, and set
$$
M=A^\dagger B,\qquad S=C^\mathsf{T}C-M^\mathsf{T}M .
$$
There is an orthogonal solution if and only if
$$
AA^\dagger B=B,\qquad S\succeq0,\qquad
\operatorname{rank} S\le\dim\ker A .
$$
Indeed, $Y=OC$ must have the same full Gram matrix as $C$. The solutions of $AY=B$ are precisely $Y=M+Z_0H$. Their Gram matrices are $M^\mathsf{T}M+H^\mathsf{T}H$, since the two summands in $Y$ have orthogonal ranges. The conditions displayed above are exactly those for a real factor $H^\mathsf{T}H=S$ with the available number of rows. Equal Gram matrices imply that $Cv\mapsto Yv$ is a well-defined linear isometry of column spans, which extends to an orthogonal transformation of the ambient coefficient space. If $\operatorname{rank} C<d$, an extension of positive determinant always exists by choosing its last orthogonal-complement direction. When the columns span the whole coefficient space the resulting extension for a chosen $Y$ is unique, and its determinant must be checked to obtain a rotation. Lebesgue measure, a mesh or a formal curvature linearization plays no role in the finite equivalence.

The additional off-diagonal constraints in $S$ retain the measured energy inner products between different times. Solving the $k$ one-time problems independently can violate these constraints. With $B(\lambda)=AC+\lambda E$, require $AA^\dagger E=E$. If $\dim\ker A\ge k$, the rank condition is automatic. Writing $M_\lambda=A^\dagger B(\lambda)$, the complete positive-semidefinite condition is the affine constraint
$$
\begin{pmatrix} C^\mathsf{T}C & M_\lambda^\mathsf{T}\\ M_\lambda&I_d\end{pmatrix}\succeq0.
$$
In particular its feasible scalar gains in $[0,1]$ form a closed interval containing zero. Several separate gains for designated rows and times can be used in the same matrix, together with their linear range conditions. Small singular directions, numerical compatibility and the unweighted physical row residuals must all be retained when this is implemented with floating point.

One can choose the realization closest to the true previous coefficients at these times. Factor $S=W^\mathsf{T} W$ with $W$ having full row rank $s$; for $s=0$ take $H=0$. For $s>0$ every factor is $H=QW$ with $Q^\mathsf{T} Q=I_s$. The squared distance to $C$ differs from $-2\operatorname{tr}(Q^\mathsf{T}Z_0^\mathsf{T}CW^\mathsf{T})$ by a constant. If $Z_0^\mathsf{T}CW^\mathsf{T}=U\Sigma V^\mathsf{T}$ is a thin singular value decomposition, take $Q=UV^\mathsf{T}$, completing both orthonormal systems across zero singular values. This gives the minimum by the inequality $\operatorname{tr}(Q^\mathsf{T}U\Sigma V^\mathsf{T})\le\operatorname{tr}\Sigma$.

For $\operatorname{rank}C<d$ the exact rotation can be built from at most $\operatorname{rank} C$ plane rotations. Process the independent columns in order. After earlier columns have been sent to their targets, subtract from the next current and target columns their common projection onto the span of those targets. The remaining vectors have equal length by the full Gram equality. In that orthogonal complement rotate the first remainder to the second. Antipodal remainders permit a half-turn because the remaining space has dimension at least two. Dependent columns are already determined by equal Gram matrices. The resulting product sends all columns to $Y$.

Take a smooth scalar time profile starting at zero, reaching one by $\min_j t_j$ and remaining one at all the cited times. Multiply the angle of every plane rotation by this same profile and retain the original product order. The resulting physical field starts at precisely the original body and assumes the prescribed finite Cartesian observations at every listed time. If a later return to the initial coefficients is required, the profile may decrease smoothly to zero after the last positive control time, provided that time precedes the return. The factor is orthogonal at every intermediate time, preserving the defining measured Dirichlet energy there. The original donor and known remainder still vary at their own material times. The full fixed-$g$ error, the labeled displacement modulo both hands, the new circle or sphere partners and the full time path require evaluation on this one resulting body. The finite interpolation gives no bound between prescribed material labels or at earlier times in the joining interval.

The common $O$ is a choice of physical proposal. If the different times require incompatible off-diagonal products, an unrestricted time-dependent orthogonal field can still realize any individually reachable columns. For increasing prescribed times, choose $y_j$ of norm $|c(t_j)|$ satisfying the specified rows at $t_j$. Starting with $O_0=I$, map $O_{j-1}c(t_j)$ to $y_j$ by a plane rotation $R_j$ and put $O_j=R_j O_{j-1}$. For dimension at least two this includes the antipodal case, and a zero column requires zero target. Multiply the angle of $R_j$ by a smooth step changing from zero to one only on $[t_{j-1},t_j]$, with $t_0=0$. The ordered product has value $O_j$ at $t_j$, retains $O_0$ at the initial time and preserves the measured energy for every time. A closest $y_j$ can be selected by the one-column construction above with previous column $O_{j-1}c(t_j)$ and the actual desired readout. This version incurs new material and spatial changes between knots. If each step is constant up to second order at its endpoints, the joined field is $C^2$ in time with values in the spatial two-jet space. Choosing a first step that is $O(z^3)$ in the original geometric first-segment clock $z$ preserves any already justified nonzero marked tetrahedron derivative in that clock.

The first geometric velocity can also be changed independently of all the positive-time interpolation conditions. With $z_1>0$ the first positive control in the original geometric clock, put $h(z)=z(1-z/z_1)^3$ on $[0,z_1]$ and put $h=0$ thereafter. Left-compose the entire rotation with the Cayley transform of $h(z)G$ for any real skew operator $G$, using $\operatorname{cay}(A)=(I-A/2)^{-1}(I+A/2)$. The coefficient acceleration is continuous at $z_1$, all subsequent controls are unchanged, and the added initial geometric velocity equals $Gc(0)$. When $c(0)\ne0$, every $v\perp c(0)$ occurs by taking $G=(vc(0)^\mathsf{T}-c(0)v^\mathsf{T})/|c(0)|^2$. If $c(0)=0$, any differentiable rotation gives zero added first velocity there. The effect of the free first derivative on a marked tetrahedron must be evaluated again. Only its one signed scalar condition need be protected if desired.

Finally, pointwise retention of a donor's measured energy in time can itself constrain a physical proposal. Write $E(z)$ for the donor energy in the fixed, positive defining quadrature, and $E_0=E(0)>0$ for the energy of the target first body evaluated on the same vectors with the same weights. If the target is its induced metric, the two Loewner bounds of relative error $\eta$ at every one of these labels imply $|E_Y(z)/E_0-1|\le\eta$. Thus an energy-preserving orbit of this donor can retain a Gram error wherever $E(z)\ne E_0$. The inequality is exact for the specified observations; floating-point ratios require enclosures to yield a rigorous numerical exclusion.

If the current body has orthogonal measured decomposition into the fixed complement and the coefficient vector, let $E_\perp(z)=E(z)-|c(z)|^2$. On any region where $c(z)\ne0$ and $E_0>E_\perp(z)$, put
$$
 \rho(z)=\sqrt{\frac{E_0-E_\perp(z)}{|c(z)|^2}} .
$$
Replace $Oc(z)$ by $\rho(z)Oc(z)$ in the very same physical fields. This is a different, integrable Cartesian update. Its defining energy equals $E_0$ at every time for which it is defined, and $\rho(0)=1$. At the first geometric time, $2|c(0)|^2\rho'(0)=-E'(0)$. More generally an independently variable positive scale supplies the radial coefficient velocity, in addition to all the perpendicular velocities above. For the affinely interpolated raw jets and $P$ of the positive-root B path, both $E(z)$ and $|c(z)|^2$ are cubic polynomials on each geometric segment: the corresponding tangent or coefficient matrix before multiplication by $\sqrt P$ is affine, and $\operatorname{tr}(\sqrt P\,M\,\sqrt P)=\operatorname{tr}(PM)$. Their difference and the positive scale numerator therefore admit whole-segment polynomial bounds. At positive control times use the scaled coefficient columns for the joint interpolation and evaluate the actual Cartesian remainder. Global reach, the material amplitude and all three Grams still require verification. An implementation using a nonexact numerical orthogonalization must also measure the true energy response, or solve the true quadratic in the scalar using the actual position gradients and the defining weights.


There is also a scale of the entire physical position which remains well-defined without any lower bound on the energy of a particular projected component. For a fixed center $a$, set
$$
  \widetilde Y_z=a+\sqrt{\frac{E_0+\epsilon}{E_Y(z)+\epsilon}}\,(Y_z-a),\qquad \epsilon>0 .
$$
Here $E_Y$ is the positive-weight sum of squares of the actual physical gradients of $Y$. The denominator is at least $\epsilon$ throughout the continuous time domain. The initial body is preserved and
$$
 E_{\widetilde Y}(z)-E_0
   =\frac{\epsilon(E_Y(z)-E_0)}{E_Y(z)+\epsilon}.
$$
A verified positive lower bound on $E_Y$ throughout the time domain permits $\epsilon=0$. With $\epsilon>0$ the scale is smooth wherever the original measured finite position field is smooth, even when some of its projected coefficients vanish. All spatial tangents and second derivatives are multiplied by the same positive factor at a given time. In particular both principal curvatures are divided by that factor, while signed-normal contacts, labeled displacement and actual image congruence still have to be measured on the changed body. The operation puts no restriction on a separately proposed Cartesian correction.
