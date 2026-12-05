# A changing convex waist of fixed perimeter extends to a whole embedded spindle family with the exact cylindrical material metric

**已证明。** Start with the [closed spindle with shared material jets](R939-the-initial-wide-spindle-with-exactly-common-radial-jets-is-a-closed-embedded-sphere-of-diameter-below-2.967861-and-reach-at-least-point-2979.md). Its straight equatorial cylinder has a strictly convex horizontal waist, with positive curvature and the origin in its interior. The construction below replaces this entire curve along the motion. It gives the spatial derivatives on the complete sphere and preserves the metric of every material point of the straight cylinder. The bending and common-metric conditions on both adjoining shoulders and throughout the rest of the surface require their own estimates.

## Circumference and arclength registration

Write $n=(\cos\phi,\sin\phi)$, $e=(-\sin\phi,\cos\phi)$ and $\Gamma_i=h_i n+h_i'e$. Let $L$ be the original perimeter, $P=L/(2\pi)$ and $R=31/100<P$. For a one-period Fejér polynomial of mean one, let
\[
 K_m(\theta)=1+2\sum_{k=1}^{m}\left(1-\frac{k}{m+1}\right)\cos(k\theta).
\]
Choose nonnegative $w_j$ summing to one and integers $n_j\ge2$. Define the terminal radius of curvature by
\[
 \rho_1=R+(P-R)\sum_j w_jK_{m_j}\bigl(n_j(\phi-\psi_j)\bigr).
\]
The mean equals $P$ and $\rho_1\ge R$. There is no first harmonic. Let $h_1$ be the unique solution to $h_1+h_1''=\rho_1$ whose first harmonics vanish. The nonconstant coefficients of $h_1$ are obtained by dividing each coefficient of $\rho_1$ by $1-k^2$ at frequency $k$. In particular
\[
 h_1\ge P-2(P-R)\sum_{k\ge1}\frac1{4k^2-1}=R.
\]
Consequently every intermediate $h_t=(1-t)h_0+t h_1$ has positive support and positive radius of curvature $\rho_t=h_t+h_t''$. All of its strictly convex closed curves have perimeter $L$.

Let $A_i'=\rho_i$ be continuous lifts with $A_i(\phi+2\pi)=A_i(\phi)+L$. Choose the additive constants so $A_0(\phi_0)=0$ at the first native label, with the independent terminal choice $A_1(0)=0$. Use $A_t=A_0+t(A_1-A_0)$ and a smooth length shift $b$ with $b(0)=0$. For material arclength $s$ solve
\[
 A_t(\phi)=s+b(t),\qquad G(s,t)=h_t(\phi)n+h_t'(\phi)e.
\]
Thus $G(s,0)$ is the original marked waist, and $G(s,1)$ is the selected new curve marked by its own actual arclength. A native input of the opposite orientation can be reflected in a fixed planar coordinate at both ends of this construction.

Put $k=[b'(t)-\Delta A(\phi)]/\rho_t(\phi)$, where $\Delta A=A_1-A_0$ and $\Delta h=h_1-h_0$. The physical derivatives are
\[
 G_s=e,\quad G_{ss}=-n/\rho_t,\quad G_{st}=-kn,
 \qquad G_t=\Delta h\,n+(\Delta h'+b'-\Delta A)e,
 \quad G_{tt}=-\rho_t k^2n+b''e .
\]
Indeed $\phi_s=1/\rho_t$, $\phi_t=k$ and $(\Delta h'-\Delta A)'=-\Delta h$, cancelling the two tangential cross terms in $G_{tt}$. A $C^2$ support with continuous positive $\rho_t$ suffices for all these joint derivatives. On the material cylinder $(s,z)\mapsto(G(s,t),z)$ the metric equals $ds^2+dz^2$ for every $t$. Each selected nonconstant change in $\rho$ can be checked for a change of shape by testing congruence of the radius functions up to a shift and reversal of $\phi$.

## The two adjoining sides of the closed surface

Write $r_0(\beta)>0$ for the radial function of the original waist and $s_0(\beta)$ for its original material arclength. Strict convexity and $h_0>0$ give $d\beta/ds=h_0/r_0^2>0$. Choose an even $C^2$ function $w(z)$ which equals one throughout the cylinder and an open collar, vanishes before either true spherical-metric cap, and lies in $[0,1]$. For $(X_h,z)$ of the actual initial sphere, with $r=|X_h|$ and $\beta=\arg X_h$, set
\[
 F_t(X_h,z)=\left(\frac r{r_0(\beta)}G(s_0(\beta),t w(z)),\ z\right).
\]
In the polar neighborhoods the formula is the identity since $w=0$. At each fixed height its angular map has positive derivative, since $\det(G,G_s)=h_{tw(z)}>0$ and $ds_0/d\beta>0$. The radial multiplier is positive. Each horizontal plane is thereby mapped one-to-one onto itself, including its origin by continuity. The active part of the original surface avoids the vertical axis and hence has a $C^2$ nonsingular parametrization under this map. This yields a continuous family of embedded closed $C^2$ spheres, with the original disk and an open material collar fixed at each pole. The initial member is the original certified sphere point by point.

The same map has an exact three-dimensional Jacobian away from the axis. With $\phi_0$ and $\phi_{t w(z)}$ selected at the same original arclength, it equals
\[
 J_3=\frac{|G|^2}{r_0^2}\,\frac{d\arg G}{d\beta}
     =\frac{h_{t w(z)}(\phi_{t w(z)})}{h_0(\phi_0)}.
\]
The height derivative of $w$ drops out because the third output is $z$. Thus the enclosed world volume is the integral of this explicit factor over the initial body. The formula applies even when one of the initial sections fails to be a single radial graph, provided the plane transformation uses the waist as above. A verified change in this integral would certify noncongruence of the entire images.

The numerical construction evaluates the two-jets by differentiating the two arclength inverses and the displayed identities, using the material Hermite quintics of the original waist. Curvature, full relative Gram spectrum and both ordered tangent-ball signs of a selected surface can therefore be tested directly on the original material grid.

## Changed complete bodies and their necessary marked paths

**已证明两初末硬件的空间宏幅，并对两个全时实体作了两套独立完整空间读数。** The true initial perimeter was enclosed in $[6.283183512970614,6.283186204284564]$ by subdividing each native Hermite quintic twice and adding chord and control-polygon bounds. Sixteen Fejér templates and 256 positive mixtures were screened at 31 candidate registrations, for 8,432 actual curve/phase choices. Sixteen selections received true arclength inversions enclosed by dividing the interval residual by $R$, and weighted full orthogonal Procrustes lower bounds. The original waist has the same point positions on the clean and contracted initial spheres.

Take the single Fejér template with $n=2,m=6,\psi=0$ and $b=0$. The **waist alone**, against every Euclidean isometry and translation, forces displacement greater than $.89020066$. Including the two original disks fixed pointwise at the end increases the lower bound to $.89531169$. Both bounds exceed $.3D_0$ for the clean certified initial sphere, whose diameter is below $2.962799$. These are genuine curvature-radius changes. The entire material shift along the waist in this first example is zero according to the two primitive conventions above.

For the second complete body take the same $n,m$ and turn the curvature pattern by $2\pi/12$, and take $b(t)=tL/6$. Its waist lower bound exceeds $.88461089$. Together with both fixed disks, the marked displacement exceeds $.88989418$, which also meets the clean sphere's required ratio. For both examples the field equals the identity for $|z|\ge .82$ and acts uniformly for $|z|\le .018$, with the usual quintic $1-10v^3+15v^4-6v^5$ between these heights. The original material spherical disks plus collars lie above this transition or in its reflection. The upper retained disk has $z=1.44-1.10(.69)[1-\cos\eta\cos(\psi/.69)]$; its original spherical radius parameter $.83$ gives $|\eta|,|\psi|\le .83$ and $z>.86$.

The twelve- and nineteen-point per-native-cell Gauss reads evaluate the real reference and moving fields independently on the $7200$- and $16128$-point half-sphere layouts. Each was evaluated for $t=0,1/4,1/2,3/4,1$. Central material metric error stayed below $2.3\times10^{-12}$ on those grids. The independent physical map first/second difference errors were below $9\times10^{-10}$ and $2.3\times10^{-7}$. At the terminal time, the denser grid gave these full-surface values.

| Terminal waist | Range of relative metric eigenvalues | Range of signed principal curvatures | Most severe negative/positive ball penetrations at $.29628$ |
|---|---:|---:|---:|
| $\psi=0$, $b=0$ | $[.50106,3.89723]$ | $[-8.003,38.238]$ | $.29166, .05990$ |
| $\psi=2\pi/12$, $b=L/6$ | $[.23086,6.26364]$ | $[-8.883,35.257]$ | $.29161, .06913$ |

There is independently a coordinate-invariant obstruction for both **fixed-disk placements** on the certified clean sphere. The new waist nodes and unchanged two disk rims give positive directed excesses greater than $.57270$ and $1.55898$ in their squared terminal chords over $(1+10^{-6})/(1-10^{-6})$ times verified squared initial path upper bounds. The 18,336 inherited initial paths are supplemented by 10,724 eligible short edges from the earlier two native circles; integer predecessor sums supply the marked upper bounds. Thus arbitrary changes of the intervening free surface and reference tensor cannot meet the tolerance while these particular new waist and terminal disk marks are held. This test leaves different terminal disk poses and different registered curves available.

Workflow 47553724345, job 145778975242, saved the full curvature-radius search, all 16 interval marked tests and both complete layouts of the first family. Its second-family arclength inverse stopped on one of the larger simultaneous query sets. Archive 15947071650 contains 5,185,517 bytes, SHA-256 `930dcf9795bc9e54a92037e90003f778373f1e9be0dd4745407e59fe1b9bc735`. Workflow 47554290006, job 145780853275, restored the selected second coefficients, bracketed each inverse in its own native cell, and completed the eight remaining positive-time fields in 4.499 seconds. Archive 15947405897 contains 2,540,968 bytes, SHA-256 `baeb84c102eb4a6ddb87d7818367e8cde904857c265a75327e07794cc633ce79`. [Interval arclength and macro kernels](../scripts/r939_change_the_actual_terminal_waist_by_positive_curvature_radius_fields_of_equal_perimeter_and_price_its_registered_positions_on_the_contracted_spindles.py) · [Actual complete-sphere map](../scripts/r939_extend_equal_perimeter_waist_curves_to_a_complete_closed_spindle_by_their_actual_material_arcs_and_a_height_dependent_planar_deformation.py) · [Hard paths and full fields](../scripts/r939_compare_all_registered_curves_and_both_rolling_signs_of_the_entire_spindle_after_actually_changing_the_common_metric_waist_shape.py) · [Remaining layouts](../scripts/r939_resume_only_the_second_registered_waist_family_from_its_verified_curvature_radius_coefficients_and_two_initial_fields.py)

## Both complete images change at the same terminal time

For either of the two displayed waist deformations, $\delta_E>0$ at $t=1$, allowing arbitrary orthogonal transformations and translations. The [exact diameter computation for the same initial sphere](R939-the-exact-diameter-of-the-certified-initial-spindle-is-realized-by-an-antipodal-pair-on-the-retained-circular-receiver-meridian.md) identifies the only four points of maximum distance from the origin. They have coordinates $(\pm x_*,0,\pm z_*)$, with $x_*\simeq .958049$ and $z_*\simeq1.129905$. Indeed equality at fixed receiver coordinate forces the upward meridian on each half; its circular segment has a unique maximizing angle. All other patches have strict radius upper bounds below this maximum. These four points lie above or below the active waist deformation and stay fixed.

Suppose a Euclidean isometry carries the initial image to the final one. The smallest enclosing ball of the initial image is centered at the origin and has radius $D_0/2$. The same is then true of the final image: it contains the same antipodal pair at separation $D_0$, forcing the center of any enclosing ball of that radius to be their midpoint. The isometry thus fixes the origin. It permutes the four extremal points, since all four old ones are retained and the number of extremal points is invariant under congruence. The two edge lengths $2x_*,2z_*$ of this rectangle differ. Its adjacent short and long edge directions are individually preserved up to sign. In particular, the equatorial plane is preserved.

The original embedded reflection-symmetric sphere meets the equatorial plane exactly in its central waist. Any additional contact there would give two different upper and reflected-lower material points at the same position. The spatial deformation preserves every point's height, so a congruence would carry the old unmarked planar waist onto the new one. The old curve contains a nonconstant polynomial Hermite arc. The new curve is a compact regular real-analytic embedded curve: its support is a finite trigonometric polynomial with strictly positive curvature radius. Such a curve contains no nonconstant polynomial arc. To see this, extend the arc's polynomial parametrization $P$ to all real arguments. The set of parameters where a whole neighborhood has image in the analytic curve is open. It is closed as well: at any finite limit parameter the limit point belongs to the closed curve, and an analytic local defining function composed with $P$ vanishes identically by its accumulating zeros. Therefore $P(\mathbb R)$ would be bounded, which is impossible for a nonconstant polynomial. Euclidean changes of coordinates preserve the polynomial-arc property. This contradicts congruence. Finally, if the rigid-motion Hausdorff infimum were zero, translations in any approaching sequence would be bounded by compactness of both images. A convergent subsequence of rigid motions would give the forbidden congruence.
