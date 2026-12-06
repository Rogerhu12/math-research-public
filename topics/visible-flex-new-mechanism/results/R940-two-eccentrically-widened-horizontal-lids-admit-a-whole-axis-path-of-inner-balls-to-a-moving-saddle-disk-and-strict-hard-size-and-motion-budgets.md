# Two widened horizontal mouths leave a complete inner-ball passage to a moving saddle disk

> **Correction, 2026-12-06 08:44 UTC.** The numerical diameter and cross-clearance columns below are withdrawn as strict whole-domain certificates. Run 47629003330 found nonfinite intermediate quantities in three of four actual endpoint boxes of the old 100-by-300 cover; source 434d281c could silently omit them through unguarded float min/max. The same kernel also generated the second row. This is a certificate defect, not a geometric impossibility result. The analytic core aperture, axial-ball and marked-motion arguments remain valid. Use the separately certified [new thin eccentric hard window](R940-a-complete-thin-eccentric-hard-window-widens-the-actual-core-with-all-finite-directed-bounds.md), with every box finite and no unresolved domain.

The lower component and its open collar are stationary. The upper component is the complete scale-one Enneper disk \(0\le p\le q\), centered at \((0,0,H)\), with the actual motion \(U_{-t}P(e^{it}z)\), \(0\le t\le\pi/2\). Here \(U_t\) rotates the world about the vertical axis and \(P_h(z)=z-\bar z^3/3,\ P_z(z)=\Re z^2\), before adding the pole translation. Use the two-circle planar support, two smooth quarter rolls, vertical side and lower flat from [the core aperture argument](R940-the-connected-normal-core-forces-a-horizontal-opening-of-at-least-two-rolling-radii-between-a-closed-lower-lid-and-a-genuine-upper-lobe.md). The top plane is \(z=0\), its round hole has radius \(a\), and the bottom is \(z=-2g-e\). Thus \(r_s\le g\le r_s+\tau\), and \(\ell>a\) leaves a genuine horizontal open collar.

All parameters below denote the indicated finite decimals exactly. Both lower bodies use \(a=1.0114,\ \ell=1.0184,\ r_s=.5022,\ \tau=.0035,\ e=.028,\ \delta=.002\); the desired rolling radius is \(r=.4997\), with \(a-2r=.012\).

| Actual lower center separation \(c\) | Disk radius \(q\) | Pole height \(H\) | Closed upper bound for the prescribed convex-hull diameter | Lower bound for every hard-component clearance | Lower bound for marked distance at quarter turn |
|---:|---:|---:|---:|---:|---:|
| .11 | .865766 | 2.119942 | 4.993516104 | .0020876387 | 1.49910153351 |
| .19 | .865765 | 2.119937 | 4.996354973 | .0075335661 | 1.49909807044 |

The diameter column includes the entire filled stationary convex body, the complete upper disk and its mandatory interior radius-\(r\) balls, at time zero. The size threshold is \(10r=4.997\). The displacement exceeds \(0.3\) times the bound in both cases. The marked calculation uses physical upper pairs and the full stationary lower section. The identity motion realizes \(2q^2\) as the maximum displacement restricted to the prescribed labels at the quarter turn. The positive diameter and displacement margins survive on an open interval of phases. The finite cylinder-axis and saddle-center argument in the aperture article gives an unmarked difference at some member of that same interval for any continuous completion containing these open pieces under their prescribed motions. The first original radius-one disk normal-strip theorem already includes both cuts.

## A continuous path with room for its whole inner balls

There is a stronger geometric test than the numerical size of the aperture. Take all axial ball centers \((0,0,s)\) with
\[
 -2g-e+r\le s\le H-r.
\]
The two endpoints are the actual prescribed interior-ball centers at the lower flat and upper pole. Each center along this entire path has distance at least \(2r\) from **every** prescribed positive radius-\(r\) center, at every phase. It follows by the triangle inequality that each path center has distance at least \(r\) from every point of both prescribed pieces. The union of all these closed inner balls is contained in the convex hull of the two endpoint balls, which already enter the diameter budget.

Here is a direct proof, valid for \(q\le1,\ 0<r\le 1/2,\ a\ge2r\) whenever the lower and upper geometry is as above and the stated interval is nonempty. The stationary positive centers on the rolls, side and perforated upper flat have horizontal distance at least \(a\); the lower-flat positive centers lie at \(z=-2g-e-r\). For the upper disk, rotation of all positive centers around the vertical axis has no effect on the distance to an axial point. Put \(v=\cos(2u)\), \(x=p-p^3/3,\ A=p+p^3/3,\ h=-2rp/(1+p^2)\). A positive center has
\[
 \rho^2=(h+xv)^2+A^2(1-v^2),\qquad
 z=H+p^2v+r(1-p^2)/(1+p^2).
\]
For each fixed \(p,s\) the expression \(\rho^2+(z-s)^2\) is concave in \(v\), with quadratic coefficient \(x^2-A^2+p^4=-p^4/3\). Check only \(v=\sigma=\pm1\). At an endpoint with \(z\ge H-r\), the smallest distance to the line segment occurs at \(s=H-r\). Its squared distance minus \(4r^2\) is
\[
 p^2\left[1+\frac{p^2}{3}+\frac{p^4}{9}
     -\frac{4r^2}{1+p^2}+\frac{4\sigma rp^2}{3(1+p^2)}\right]\ge0 .
\]
Indeed, after multiplication by \(1+p^2\) the bracket is at least \(1-4r^2+2p^2/3+4p^4/9+p^6/9\). A center with \(z<H-r\) must have \(\sigma=-1\) and \(p>p_0\), where \(p_0^2(1+p_0^2)=2r\). Its horizontal distance \(p-p^3/3+2rp/(1+p^2)\) is nondecreasing up to \(p=1\). At \(p=p_0\) it equals \(p_0(1+2p_0^2/3)>p_0^2(1+p_0^2)=2r\). To see the strict inequality use \(p_0<4/5\) and \(1-p_0+p_0^2(2/3-p_0)\ge1/5-(2/15)(4/5)^2>0\). This proves the complete axial test. It gives a path compatible with the two actual components; keeping its inside or outside status after adding a free bridge still requires a closed embedded surface.

## Reproducible directed computation

Run 47618080538, job 145982709352, used [the full signed hard-piece kernel](../scripts/r940_enclose_a_full_saddle_disk_and_an_obliquely_widened_horizontal_lid_with_a_real_opening_wider_than_twice_the_tube_radius.py), source blob **434d281ca1f1fb804289a35085a2b28bacae59c3**, trigger **8cb5a0655f9fdb04dafe9729f58d1807e95f2eef**. The original parameter member from run 47616460114 was recovered with SHA256 **ff2a27d9c8e491b23ec88ecbf475a9e07ec1b716ede992c7ff36eca5fe34c29c**; the new tests used different widened lower bodies. The final artifact **15974891225**, 5,488,061 bytes, SHA256 **1d2f18d6b43f58115d4c791f5394789f825d40eb9706c703f95cd4396fd50533**, contains the parameter table and directed continuation records. The positive rows used respectively \(100\times300\) and \(240\times600\) outward-rounded parameter boxes, over the **entire** disk and all true azimuths, together with analytic phase and lower-shell elimination. The \(.27\) search row returned upper diameter \(5.004601\) at its finest cover, above its design budget; this particular sufficient enclosure did not give a positive third row.

The remaining connection is a full material annulus from the actual saddle rim to the planar open collar. Its radius-\(r\) normal tube, its contribution to the initial diameter, and its induced metric under the whole phase action remain open. An angle-independent full two-by-two Gram tensor on the bridge would turn the rotation and phase shift into an exact common-metric family. A finite approximation needs the same three-dimensional shape, one frozen target tensor, and explicit whole-material, whole-phase errors.
