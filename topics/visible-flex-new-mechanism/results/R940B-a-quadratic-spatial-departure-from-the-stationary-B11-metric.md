# A quadratic spatial departure from the stationary B11 metric

Let $X$ be the complete $C^2$ B11 position field and fix $g=dX^T dX$ once on its regular material charts. The mathematical embedded-sphere interpretation assumes that $X$ is an embedding; the sampled geometric observations alone do not establish that premise. The choice $F_t=X$ realizes this metric exactly at every time and has zero material displacement. This provides a different starting family from shifting the material angle on the B11 surface. Both use the same fixed tensor. We give a finite physical ansatz, its complete time dependence, and a material displacement witness which does not lose the infinitesimal bending direction at this stationary start.

## The weighted rigid-motion gauge

Fix finitely many material points $p_i$, positive weights $w_i$ of sum one, and suppose their centered source positions $x_i=X(p_i)-\sum_j w_jX(p_j)$ span three-dimensional space. For two $C^2$ Cartesian fields $U,V$ on the whole surface impose the six linear conditions on each field $Z$,
$$
\sum_iw_i Z_i=0,\qquad \sum_iw_i Z_i x_i^T\ \text{is symmetric}.
$$
These conditions remove all infinitesimal Euclidean motions. Indeed translations give the first three conditions. The pairing of the second matrix with skew matrices is precisely the weighted scalar product of $Z_i$ with $\omega\times x_i$. The corresponding three by three moment of inertia $\sum_iw_i(|x_i|^2 I-x_ix_i^T)$ is positive definite.

Consider $F(a)=X+aU+a^2 V$ for $0\le a\le A$ and the smooth out-and-back phase $a=A(1-\cos\beta)/2$. At any given $a$ the weighted cross covariance
$$
M(a)=\sum_i w_i(x_i+aU_i+a^2V_i)x_i^T
$$
is symmetric. If $M(a)$ is positive semidefinite, the identity realizes the minimum over both orthogonal components of the weighted rigid squared error, after centering translations. To see this, diagonalize $M(a)$ and use $\operatorname{tr}(QM(a))\le\operatorname{tr}M(a)$ for every orthogonal $Q$. Expanding the squared distances then gives
$$
\delta_{\rm mat}\ \ge\ \left(\sum_i w_i|aU_i+a^2V_i|^2\right)^{1/2}.
$$
This test needs positive semidefiniteness only at its chosen phase. If desired the three matrix Bernstein coefficients of $M$ on a given interval give a sufficient whole-interval test. When a chosen $M$ is indefinite, the unrestricted weighted optimum is still given by the nuclear norm of $M$. An interval lower bound on the weighted optimum and a certified upper bound on $\operatorname{diam}X$ would give a rigorous normalized witness. A computed small lower bound alone does not decide the requested displacement. A material witness can coexist with coincident unlabelled images, so a positive image distance remains a separate question.

## The physical first and second fields

Write $T=dX,\ P=dU,\ Q=dV$ in the same material chart. The time-dependent tensor has the exact expansion
$$
dF^TdF-g=a(T^TP+P^TT)
 +a^2(P^TP+T^TQ+Q^TT)+a^3(P^TQ+Q^TP)+a^4Q^TQ.
$$
In particular a smooth isometric path with this Taylor expansion through order two has $T^TP+P^TT=0$ and $T^TQ+Q^TT=-P^TP$. The second equation includes the inhomogeneous quadratic term. In a finite space the weighted rigid gauge permits a normalized generalized eigenproblem for the first term followed by one linear fit of the second equation in the same gauge. A positive bending penalty may be used to suppress oscillations. Vanishing sampled eigenvalues would require independent verification of an actual global infinitesimal isometry and integrability.

For a genuine spatial field with the prescribed two material derivatives these identities hold before applying any sampling. At each tested point one may whiten by the fixed $g$. The spectral norm of each of the five matrix Bernstein coefficients of the whitened quartic bounds the norm of the convex combination at any phase by their maximum. Restriction to smaller time intervals gives tighter bounds without a new physical representation. At a common material pole use the actual Cartesian derivatives of the same fields.

## Curvature and ordered pairs on this time path

Set $J=F_1\times F_2$, $I=dF^T dF$ and $\widetilde H_{ij}=J\cdot F_{ij}$ in a regular chart. At a given label regularity over time requires $|J|^2>0$. For a required radius $\tau$, both principal curvatures have absolute value at most $1/\tau$ precisely when
$$
 |J|^2(v^T I v)^2-\tau^2(v^T\widetilde H v)^2\ge 0
$$
for all $v$. By homogeneity one can use $v=(1,z)$ and $v=(z,1)$ on $[-1,1]$. The displayed polynomial has degree at most 16 in $a$ and four in $z$. For a second point write $d=F(q)-F(p)$. Avoidance of both signed open normal balls at $p$ by $q$ is exactly
$$
 |J(p)|^2|d|^4-4\tau^2[J(p)\cdot d]^2\ge0.
$$
This too has degree at most 16 in $a$. Interchanging the two material points imposes the other order. Distinct points with $d=0$ must be tested separately for injectivity. Directed polynomial bounds could certify the time interval for the particular label or ordered pair. A finite list of labels and contacts supplies no covering proof for a whole surface.

A closed sphere needs regular Cartesian fields across all seams. Composing a $C^2$ function on ambient space with the complete physical $X$ gives such fields, including on both former special caps. Fields supported in interior material charts can be added with matching two-jets. These choices leave room for a nonrigid physical deformation. Exactness of the stationary starting metric does not imply the existence of a nonconstant solution meeting the amplitude and thickness requirements.

## A displacement bound for any fixed number of quadratic arcs

The one-cell exact rigidity argument is already available for an additive polynomial and a bounded analytic periodic donor. Taking the donor constant in time covers the exact stationary case here. Clamping a rim is unnecessary for displacement modulo translation. The following estimate uses the full interval of relative metric errors to control the displacement itself. [R1073, One tangent and one open cell](../../visible-flex-larger-amplitude/results/R1073-exact-phase-cells-for-a-periodic-donor-and-a-cartesian-time-spline.md)

Suppose the entire family satisfies $(1-\eta)g\le dF^T dF\le(1+\eta)g$ with $0\le\eta<1$. In one quadratic arc take any subinterval, rescale its parameter to $0\le t\le1$, and fix any material tangent $v$ of $g$-norm one. Write $D_vF(t)=A+tP+t^2Q$. The real quartic $p(t)=|A+tP+t^2Q|^2-1$ has absolute value at most $\eta$ and leading coefficient $|Q|^2$. On $[0,1]$ the polynomial $T_4(2t-1)$ has leading coefficient 128, norm one and five alternating extremal values. Subtracting a multiple from a quartic with larger leading coefficient than $128\eta$ would produce a polynomial of degree at most three changing sign four times. Thus $|Q|^2\le128\eta$.

Write $A_0=D_vF(0)$ and $A_1=D_vF(1)$. Their average equals $D_vF(1/2)+Q/4$. The parallelogram identity gives
$$
|A_1-A_0|\le
B(\eta)=2\sqrt{1+\eta-
\left(\sqrt{1-\eta}-\sqrt{128\eta}/4\right)_+^2}.
$$
This holds pointwise for every $g$-unit tangent and for every subinterval. Let $R_g=\inf_{p_*}\sup_p d_g(p,p_*)$. On a compact connected sphere this is finite. Subtract the translation $F(1,p_*)-F(0,p_*)$ and integrate the differential of $F(1)-F(0)$ along material paths starting at $p_*$. For any chain of $N$ continuous quadratic position arcs with the same fixed $g$ the triangle inequality then gives
$$
\delta_{\rm mat}\le N R_g B(\eta).
$$
A monotone change of the time coordinate on each arc leaves this estimate intact. As $\eta\downarrow0$ the bound tends to zero for fixed $N$ and fixed $g$. Obtaining a nonzero limiting displacement with these arcs requires increasing their number. A finite-amplitude startup at a relaxed error tolerance has a different purpose.

For joining true spatial keyframes there is also a direct bound. Let $Y,Z$ be consecutive maps, let $\Delta=dZ-dY$, and take $F=(1-s)Y+sZ$. Then
$$
dF^TdF=(1-s)dY^TdY+s\,dZ^TdZ-s(1-s)\Delta^T\Delta .
$$
If both endpoint relative errors are at most $\epsilon$ and $\|\Delta g^{-1/2}\|_{\rm op}\le h$ everywhere, the full arc satisfies $(1-\epsilon-h^2/4)g\le dF^TdF\le(1+\epsilon)g$. A smooth scalar clock from zero to one with two vanishing derivatives at both endpoints joins successive arcs in time while preserving all positions on each arc. A sequence with uniform $\epsilon,h\to0$ would therefore control its common metric in time. This is conditional on finding the actual keyframes, preserving their label correspondence, and verifying the complete geometric requirements along the intervening arcs.
