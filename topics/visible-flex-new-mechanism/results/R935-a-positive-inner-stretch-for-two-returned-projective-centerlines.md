# A positive inner stretch for the two returned non-even projective centerlines

The [centerline continuation](R935-three-returned-centerline-and-Cartesian-trajectories-on-the-projective-material.md) returned a nine-update shape and a separate four-update shape on the same H88 fixed metric. The larger material motion had a directed material lower ratio just below $0.3$, together with a whole-radius sampled curvature ratio above $11000$. The expressions below change the actual position of the center of each affected section. They retain the material labels, the two original conjugate physical legs and their fixed target $g$. The numerical failure identifies a reason to control the inner stretch. A measured extreme principal curvature alone does not identify the unique cause of that failure.

### The exact transverse factor of the native bend

Use physical height $s=a_z y$, $-1\le y\le1$. Let $\alpha$ be the projective parameter and $0<b<1$ the original quartic profile parameter. Directly inverting its fractional linear height gives $z=(y+\alpha)/(1+\alpha y)$ and
$$
 \rho^2=(1-y^2)\left[b+(1-b)\frac{(y+\alpha)^2}{(1+\alpha y)^2}\right] .
$$
The native transverse point is $r=(a_x\rho\cos p,a_y\rho\sin p,0)$. In an original height cell let its signed horizontal axis be $e\in\{e_x,e_y,-e_x\}$ and $J=[e]_\times$. Write $a_e=a_y$ for an $x$-axis and $a_e=a_x$ for a $y$-axis. Then
$$
 |(e\times r)_z|^2\le a_e^2\rho^2\le
 D_e(y)=a_e^2(1-y^2)\left[b+(1-b)\frac{(y+\alpha)^2}{(1-|\alpha|)^2}\right].
$$
The last expression is a polynomial on each entire height cell. Its bound applies to the filled ellipse as well as to its boundary.

At fixed load use the old physical frame $Q_s=Q[\omega]_\times$, $\omega=2u_s e/(1+u^2)$, and $C_s=v Qe_z$ for its center. All derivatives in this display are with respect to the physical height $s$. For $Y=C+Qr$ its meridian derivative in the moving frame is $r_s+\lambda e_z$ with
$$
 \lambda=v+\frac{2u_s}{1+u^2}(e\times r)_z.
$$
The angular tangent is $Qr_p$. The $F,G$ rows agree with the native reference, whereas the $E$ discrepancy is $\lambda^2-1$. In particular keeping the center speed $v$ positive leaves a distinct term in the inner-side factor. The full interval for that term over the same filled latitude is $[-w,w]$ with $w=2|u_s|a_e\rho/(1+u^2)$. For any prescribed section rotation $\theta$ on a height interval with fixed $e$, $w=a_e\rho|\theta_s|$, and therefore $|\Delta\theta|\le\|w\|_\infty\int (a_e\rho)^{-1}\,ds$ on that interval. This last inequality describes where concentrating a turn costs transverse distortion; it imposes no extra input condition.

### A polynomial center primitive with a positive lower bound

Keep the same cell shape $S(w)=10w^3-15w^4+6w^5$, $P=S(1-S)$, $w=(s-s_j)/d_s$. Let $a,e_1,m$ denote the three real control amplitudes at the **current load** and set
$$
 u=aS+e_1P,\qquad g_0=1-\frac{a^2}{1+a^2}S+mP,\qquad
 \gamma=\frac1{1+a^2}-\frac{1+m^2}{8}.
$$
For $|a|\le5/4$, $|m|\le9/10$ we have $g_0\ge\gamma>0$, since $P\le1/4$ and $(1+m^2)/8\ge|m|/4$. The lower bound is uniform over the chosen load interval because the endpoint controls are multiplied by $S(t)\in[0,1]$. For a shape parameter $0\le f\le1$ put
$$
 g_f=g_0+\frac{4 f D_e(y) u_s^2}{3\gamma},\qquad v_f=(1+u^2)g_f .
$$
At $f=0$ the original center and its exact position are recovered. At $f=1$ set $A=\sqrt{D_e}|u_s|$. On every point of the whole filled section,
$$
 \lambda\ge\gamma+\frac{4A^2}{3\gamma}-2A
       =\frac{\gamma}{4}+\frac{4}{3\gamma}\left(A-\frac{3\gamma}{4}\right)^2
       \ge\frac{\gamma}{4}>0.
$$
This is a uniform lower bound on the three-dimensional Jacobian determinant of the native ambient bend on the undeformed stack of filled sections. In the boundary first form, if $r_s^\perp$ denotes the component of $r_s$ perpendicular to the nonzero transverse tangent $r_p$, the determinant ratio equals $(|r_s^\perp|^2+\lambda^2)/(|r_s^\perp|^2+1)$. Its lower bound $\min(1,\gamma^2/16)$ extends to the tips in regular material coordinates. The bound guarantees local regularity of this seed. Contacts between distant sections, and curvature of the corrected actual shapes, remain separate measurements.

The center still satisfies the original polynomial differential
$$
 C_s=Q_j\{e_z g_f(1-u^2)+Je_z\,2g_fu\}.
$$
Both scalar integrands are polynomial in the normalized height coordinate. The primitive therefore retains the end frame and updates the next cell's true initial center. At every join $u_s=u_{ss}=0$. The added term and its first derivative vanish, so the original global $C^2$ seam equations remain valid. The position and all its physical spatial derivatives use this same primitive. The implementation builds it in Bernstein form, differentiates its control differences and integrates by a cumulative sum divided by the degree plus one. This avoids evaluating a high-degree primitive with alternating large power coefficients on the numerical path. For the directed endpoint, binary controls are converted to rationals and the very same Bernstein polynomials are converted exactly to powers for the previously established whole-cell enclosure. The formula for the original floating endpoint at $f=0$ may differ by ordinary rounding from its earlier power-basis evaluation.

### Actual continuation and scope

The new continuation restores **both** complete H90 positions, including their independent Cartesian time coefficients and all four local frames. It reads each coordinate and each load on the native and conjugated physical legs. The free branch can change the twelve center controls, the new clearance coefficient $f$, and each Cartesian temporal power. A second branch retains $f=1$ and the saved shape fields, with its own finite material-amplitude objective. A third starts from the large-motion frame with $f=1$ and with the old Cartesian fields released. It uses $h(t-t^2)V$ to keep the same new center-only endpoint and give its middle derivative a nonzero multiple of the original Jacobi field. The first-order three-dimensional image witness on that branch follows from the original positive centered volume-moment test. Higher powers and the physical center can move through the true fitting. The real H90 endpoints and the new center-only endpoint are separately identifiable in the record.

The positive determinant calculation refers to $C+Qr$. Adding a free field changes the actual tangents and second form, so the same whole-image diameter enclosure, both endpoint handednesses, two ordered normal balls and principal curvatures are evaluated on the complete newly chosen position. A finite large material displacement has no effect on the common-metric and global-reach requirements. The whole source geometry is the frozen H88 material throughout. [Original center construction](R935-an-integrated-bishop-center-and-free-elliptical-sections-on-the-non-even-projective-material.md)

The actual saved curvature maximum, five metric-spectrum labels, signed source and target, physical leg, and load from each held and whole-radius observation of **all three** previous branches are read directly from the prior archive. Their union enters the optimization as an additional explicit material chart. The final output reevaluates both eigenvalues at each old metric point, both principal curvatures at each old curvature point, and both signs in both source orders of every old ball pair, with the new whole-image radius. This includes the original peaks above 31 and 11000. Only the new positions are evaluated at these archived labels. Separate held labels still test for new extrema.
