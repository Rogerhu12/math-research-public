# Two complete thick disks on the actual large oval motion have one material area form and an exact wide cylindrical waist

**Proved.** There is a smooth embedded sphere motion with
$$
 D_0<3.12943,\qquad {\rm reach}\ge .319,\qquad
 \delta_{\rm mat}>.3141D_0,\qquad \delta_{\rm E}>0 .
$$
Both displacement tests hold at one time. The equatorial annulus of axial height $.50$ has one exact metric with the marked arclength of the [positive-band ovals](R940-an-exact-positive-angular-band-at-thirty-three-percent-with-both-axial-rate-pairs-of-the-common-Jacobi-profile.md). Each of the two complete material disks has area greater than $6.4498$ and preserves the same area form pointwise after a registration fixing that open annulus and open polar disks. We use the original **planar curves and their material labels** and prescribe the **horizontal** outward normal on the new waist. The tilted normal of the positive-band solution would prescribe different disks. Full tensor control across the two returned disks remains open.

## The shoulders and their reach

Write $P_t(\theta)$ for the original centered waist, $E=(-\sin\psi,\cos\psi)$, $H=(\cos\psi,\sin\psi)$, $P_\theta=RE$ and $\psi_\theta=Q_t$. Its perimeter is $\ell=2\pi R$, $1.05894<R<1.059$, and its radius of curvature is greater than $.324$ at every phase. Put $b=.320$. Its enclosed convex set is $K_t+b\overline B^2$, where $K_t$ has smooth boundary $P_t-bH$, perimeter $\ell_K=\ell-2\pi b$, and area $A_t-b\ell+\pi b^2$ for $A_t=|\operatorname{fill}P_t|$. Each $K_t$ contains the centered disk of radius $.004$ by central symmetry and the interior $.324$-disk decomposition.

Take a unit-speed meridian from $(a,z)=(b,0)$ to $(0,b)$ satisfying
$$
 a'=-\sin\beta,\quad z'=\cos\beta,\quad 0\le\beta'\le 1/.319,\quad
 \beta(0)=0,\quad\beta(S)=\pi/2 .
$$
It can be chosen smooth and flat in turning at both joins. Start with constant turning on a unit parameter interval, taper its speed to zero on short endpoint intervals by a smooth symmetric cutoff, and normalize the angle integral to $\pi/2$. Symmetry gives equal horizontal and vertical spans, then rescale arclength to span $b$. As the tapers shrink, the speed supremum in physical arclength tends to $1/b$ and the position tends uniformly to the quarter circle. Choose the tapers so that
$$
 |S-\pi b/2|<.00005,\quad \left|\int_0^S a\,du-b^2\right|<.00005,\quad
 \sup\sqrt{a^2+z^2}<.3203.
$$
A cylindrical waist of height $h_t$ joins the two mirrored shoulder surfaces
$$
 P_t(\theta)+(a(u)-b)H_t(\theta)
             \ \pm\ (h_t/2+z(u))e_z.
$$
Cap the shoulders at their small ends with the two entire flat copies of $K_t$. The outward normal on the upper shoulder is $\cos\beta H+\sin\beta e_z$. The normal turn is flat at both ends and the joins are smooth in common spatial graph coordinates. Every horizontal section is a parallel convex body to $K_t$, and the added radius is concave in height. This gives a convex embedded sphere. Its principal rates on the shoulder are $\beta'$ and $\cos\beta/(\rho_K+a)$ for the planar core radius of curvature $\rho_K$. The latter is at most $1/.319$ because
$$
 a(u)=\int_u^S\sin\beta(v)\,dv\ \ge\ .319\int_u^S\sin\beta(v)\beta'(v)\,dv
 =.319\cos\beta(u).
$$
The flat faces and vertical cylinder obey the same bound. The inner rolling-ball theorem for a closed smooth convex hypersurface gives the interior balls of radius $.319$; outer balls follow from plane support. Thus the full two-sided reach is at least $.319$.

## The actual area and diameter

Set $h_t=.900+2(A_0-A_t)/\ell$. The [directed computation](../scripts/r940_price_two_complete_equal_area_caps_on_the_actual_constant_perimeter_waist_movie.js) integrates the actual initial quadrant. It accumulates the sine backwards for $x/R$, then integrates this envelope against $\cos\psi$ for $\int x\,dy$. Before sufficiently fine analytic approximation it gives $2.28668831<A_0<2.29136914$. Choose the original analytic approximation sufficiently fine that $2.28668<A_0<2.29138$ and retain its strict axis bounds. Isoperimetry gives $A_t\le\pi R^2$ and hence $h_t>.52829$. Each of the two disks has the same area at every time, namely
$$
 A_t-b\ell+\pi b^2+\tfrac12\ell h_t+\ell_KS+2\pi\int_0^S a(u)\,du
 \ >\ 6.4498.
$$
The [actual initial projected centers](../scripts/r940_bound_the_initial_projected_centers_and_the_mean_inverse_speed_of_the_positive_belt.js) have radius less than $1.16009$ before analytic approximation. They are $P_0-.303wH$ with $0<w\le1$. Passing to $P_0-bH$ decreases their radius because $P_0\cdot H\ge .324>b$. With the same sufficiently fine approximation the entire $K_0$ has radius less than $1.1602$. Every initial surface point lies within $.3203$ of $K_0\times[-.450,.450]$. The initial diameter is at most
$$
 \sqrt{(2\cdot1.1602)^2+.900^2}+2\cdot.3203<3.12943.
$$
The opposite original waist marks still change their half-chord by more than $.983$, hence the material bound. The volume of the solid is $A_t(h_t+2b)+C$ with $C$ independent of $t$: in each shoulder the horizontal area is $A_t-\ell(b-a)+\pi(b-a)^2$, and the shoulder heights total $2b$. This is a nonconstant quadratic polynomial in $A_t$. On the last analytic interpolation $A_t$ varies between $\pi R^2$ and $A_0$. Its volume therefore differs from the original at times arbitrarily close to the last time. By continuity the strict material bound persists at such times. Compactness modulo centered rigid motions gives a positive unmarked distance.

## What is common on the whole disks

Use the fixed material arclength angle and physical height on a neighborhood of $|z|\le.25$. On the two flat faces keep a smaller centered round open disk and its chart, translated vertically. Extend these material charts over each returned disk; the planar family of smooth cores and the explicit meridians give an isotopy, or one can use radial charts inside the centered cores. The two pulled-back area forms agree on the frozen neighborhoods. On each of the remaining annuli their difference has zero integral. A compactly supported primitive of that difference exists there by relative de Rham theory and may be taken by a fixed continuous linear primitive operator. Moser's interpolation between the two positive forms then gives a smooth spatial re-registration, continuous in time, fixing the prescribed neighborhoods pointwise. Reflect the first registration in the equator. This proves the claimed single material area form on the entire sphere.

The original separated shoulder charts also give an exact expression for their remaining distortion. Set $d=b-a$. Then
$$
 G_t=du^2+(R-dQ_t)^2d\theta^2,\qquad
 \alpha=\frac{R\theta-d\psi_t(\theta)}{R-d}.
$$
The angle $\alpha$ has degree one and positive derivative. In $(u,\alpha)$ the tensor is
$$
 G_t=du^2+\big[(R-d)d\alpha+d'(\psi_t-\alpha)du\big]^2 .
$$
Thus in each separate shoulder the angular coefficient and determinant are both fixed, with one explicit shear term. Fixing each full shoulder in this chart would mark off a flat face with variable area. The global area registration above fixes the smaller waist and polar neighborhoods and allows the intervening annuli to move.

A fixed smooth compactly supported graph can also be inserted in a smaller interior patch on each planar face, paired by reflection, giving true open saddle patches. Both area additions and volume additions are independent of phase. For sufficiently small $C^2$ norm, the full family keeps reach greater than $.318$ by the strict focal and separated-point margins, and $D_0<3.13$. The same relative registration fixes these inserted patches as well.