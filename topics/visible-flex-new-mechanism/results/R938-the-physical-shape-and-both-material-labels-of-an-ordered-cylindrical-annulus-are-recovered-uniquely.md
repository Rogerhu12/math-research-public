# Which changes of a cylindrical annulus are visible at fixed world azimuth

**Proved.** A regular annulus in the ordered cylindrical chart has one shape function and two material coordinate functions. All three are recovered uniquely from its position after fixing the angular lift. The radial shape function has strictly positive physical normal velocity. Moment-corrected cubic radial functions and angular Fourier polynomials are dense in the clamped $C^2$ class. These conclusions concern representation. They do not assert existence of a solution with the fixed metric or curvature budget.

Fix $0<\lambda\le1$ and a ball radius $L_0>0$. Use world azimuth $\phi$, horizontal radius $R>0$ and height coordinate $\eta=zR^{-\lambda}$. The ball ceiling $C(\eta)>0$ solves $C^2+\eta^2 C^{2\lambda}=L_0^2$. A parent annulus has original material coordinates $s\in[0,L]$, $u\in\mathbb R/2\pi\mathbb Z$. Its azimuth satisfies $\Phi_{0,u}>0$ and has degree one. After using $\phi$ as angular coordinate write its height and radius as $E_0(a,\phi)$ and $R_0(a,\phi)$, where $a$ is the parent's original meridian coordinate and $E_{0,a}>0$. Assume $0<R_0<C(E_0)$ everywhere and include the two boundary circles in these strict inequalities. All maps and boundaries under discussion are $C^2$.

For any other annulus with the same registered two boundary circles, require the same angular orientation and degree, increasing $\eta$ along its fixed-azimuth meridians, and $0<R<C(\eta)$. Choose its azimuth lift $\Phi(s,u)$ relative to the parent at the first boundary. The height range at every fixed $\phi$ is exactly the parent range because both endpoint circles agree. The candidate therefore determines
$$
 b(s,u)=\Phi(s,u)-\Phi_0(s,u),\qquad
 A(s,\phi)=E_0(\,\cdot\,,\phi)^{-1}\big(\eta(s,\Phi(s,\cdot)^{-1}(\phi))\big).
$$
The derivative $A_s$ is strictly positive. The angular inverse lifts satisfy $U(s,\phi+2\pi)=U(s,\phi)+2\pi$. In particular there is a unique material point at each pair $(a,\phi)$ of the parent rectangle with periodic angular sides. Call the candidate's radius there $R_1(a,\phi)$. The unique remaining scalar is
$$
 h(a,\phi)=\frac{R_1/R_0-1}{1-y_0},\qquad y_0=R_0/C(E_0).
$$
Conversely evaluate the world position with $R=R_0[1+(1-y_0)h]$ and $z=E_0R^\lambda$, at $(a,\phi)=(A(s,\Phi(s,u)),\Phi(s,u))$. These two operations invert one another. All the inverses used have nonzero derivative on compact sets and preserve $C^2$ regularity. The exact admissible shape interval is $-1/(1-y_0)<h<1/y_0$. A sufficient symmetric box is $|h|<1$. If the two positions agree through their registered two-jets at both boundaries, then $A-s$ and $h$ have zero boundary two-jets, as does $b$ after the lift is fixed in the same relative winding class. In a different winding class $b$ can instead end at an integer multiple of $2\pi$. With both labeled vertical mirrors fixed throughout, the first mirror fixes the lift continuously and removes that ambiguity.

At fixed $(a,\phi)$ both material functions disappear from the position. Normal curvature in a fixed world tangent direction, normal chords between fixed world sites, and contacts of the whole image are independent of those two functions. In contrast, varying $h$ through $h+\tau f$ gives the true world velocity
$$
 \partial_\tau X=R_0(1-y_0)R^{-1}V f,
 \qquad V=R e_r+\lambda z e_z.
$$
The outward choice $N=(X_\phi\times X_a)/|X_\phi\times X_a|$ satisfies
$$
 V\cdot(X_\phi\times X_a)=R^{2+\lambda}E_{0,a}>0 .
$$
Terms parallel to $V$ drop out of the triple product, leaving $R e_\phi$ from $X_\phi$ and $R^\lambda E_{0,a}e_z$ from $X_a$. On each compact admitted world map the normal multiplier $R_0(1-y_0)(N\cdot V)/R$ consequently has a strictly positive minimum. Its size can be used to scale a proposed physical displacement. Under the stated $C^2$ regularity this multiplier is $C^1$. Division by it does not by itself produce a $C^2$ scalar from every prescribed speed.

## Approximation without changing either boundary two-jet

Normalize the radial variable to $x=s/L$ or $a/L$. Take a scalar clamped $C^2$ field $f$ of the specified period and mirror parity. First convolve in angle with the Fejér kernel. This preserves the radial boundary two-jets and converges uniformly together with every mixed derivative of total order at most two, since those derivatives are uniformly continuous on the compact cylinder. The retained finite Fourier coefficients are $C^2$ functions of $x$. For any such real coefficient $g$, its acceleration satisfies
$$
 g''(0)=g''(1)=0,\qquad \int_0^1g''=\int_0^1xg''=0 .
$$
Interpolate $g''$ by continuous piecewise linear functions on grids of mesh tending to zero. They converge uniformly, hence both moment errors tend to zero. Fix two continuous nonnegative functions supported in disjoint ordered compact interior intervals, each with positive mass. Interpolate these two on the same meshes. The two-column matrix of their masses and first moments tends to an invertible matrix because their limiting centroids are distinct. Subtract the linear combination solving the two moment errors. Its coefficients tend to zero. The corrected interpolants still vanish at $0,1$ and converge uniformly to $g''$. Integrating twice from zero gives convergence through order two and exactly zero ending value and slope.

These corrected accelerations belong to the same nullspace spanned by the implemented nodal hats with any two interior reserves of distinct centroids: eliminating the two independent moment equations leaves all other nodal ordinates free. The two fixed-support auxiliary functions in the convergence proof avoid any assumption of a uniform inverse for a pair of shrinking individual hats. Summing over the finite angular expansion proves density in $C^2$ including the mixed derivative. Dyadic approximations to the free coefficients preserve density and the moment and boundary identities when the reserve coefficients are recovered exactly on each rational mesh.

This construction applies separately to $h$, $A-s$ and $b$. By compactness the strict monotonicity and exact open-ball inequalities persist under sufficiently close approximation. More distant admissible world shapes can be connected by linear interpolation of the radii at fixed $(a,\phi)$, and the increasing real lifts and fixed-$\phi$ meridian maps can likewise be interpolated in their matching winding class. Subdivision of this path supplies finitely many small relative shape moves with $|h|<1$. A particular finite termwise Fourier or Bernstein bound can be conservative and an optimizer can fail to find a good direction. Neither is evidence that the underlying exact fixed-metric annulus exists or fails to exist. [Accepted fixed-world and material readings](../notes/2026-12-04-47269557886-three-physical-bending-steps-at-fixed-world-azimuths-and-moving-material-labels.md) · [Finite clamped coordinate fields](../scripts/r938_separate_true_cylindrical_shape_from_its_two_material_labels_with_clamped_curvature_controls.py)
