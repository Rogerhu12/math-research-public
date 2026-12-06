# All 256 frozen elliptical apertures force a short material path at one endpoint

In all 256 initial designs, a stationary elliptical opening and a genuine moving positive-exit disk cannot belong to closed surfaces whose metrics lie within one part per million of any common metric. Both axial elevations of the upper disk are retained here. Each aperture has a larger semiaxis along the direction of the initial weak marks, independently of the transverse semiaxis that controls much of the initial diameter. The first calculation closed 252 inputs. The second covers every possible inner-ball center on the last four inputs.

## A free point at each of several physical heights

Let \(E\) be the centered convex planar aperture in the upper plane of the complete static rounded lid. Its rim normal is \(e_z\). Choose a guaranteed reach \(d\) strictly below the required initial or terminal reach. The [connected interior parallel argument](R940-the-complete-static-lid-forces-a-free-surface-point-in-a-narrow-radial-window-and-two-short-intrinsic-chords-regardless-of-the-joining-annulus.md) applies to any height \(z=d+t\) with \(|t|<d\), provided the lower transported mark is below the new cap disk and an upper transported mark is above it. To see this, replace the cap of the outward \(d\)-parallel by the vertical skirt \(\partial E\times[d,z]\) and the disk \(E\times\{z\}\). The skirt either extends the cap or indents it. The true rounded convex outer boundary remains outside this cylinder and the bottom center remains inside the resulting closed surface. On the skirt the distance to an actual exterior ball center at height \(d\) is at most \(|t|<2d\), so the inward-parallel path must meet the new disk. Its horizontal center \(c\) at that crossing obeys
\[
 c\in E\ominus B_R,\qquad R=\sqrt{4d^2-t^2}.
\]
Here \(E\ominus B_R\) denotes all centers of planar radius-\(R\) disks contained in \(E\).

For a unit ray \(v\), let \(m\) be a certified upper bound for \(|c\cdot v^\perp|\). If \(m<d\), choosing the sign of \(v\) that points toward \(c\) gives a true free point \((\rho v,z)\), up to this common sign, in the interval
\[
 \sqrt{d^2-m^2}\le\rho\le \rho_E(v)-\sqrt{d^2-t^2}.
                                                               \tag{1}
\]
The left endpoint follows from the inside \(d\)-ball at the crossing. The right endpoint follows from the outside \(d\)-ball at the boundary point \(\rho_E(v)v\). The sign selection is valid for material comparisons that exist for both antipodal choices. A centered elliptical aperture and the opposite pairs on the actual upper disk have this property even when the outer footprint is one-sided.

## Exact control of the elliptical erosion

Write the semiaxes as \(A\le B\), with the short axis \(x\). The support is \(h(v)=\sqrt{A^2v_x^2+B^2v_y^2}\), and \(\rho_E(v)=1/\sqrt{v_x^2/A^2+v_y^2/B^2}\). The support inequalities give \(|c_x|\le A-R\) and
\[
 |c_y|\le y_R=
 \begin{cases}
 \sqrt{(B^2-A^2)(A^2-R^2)}/A,& A^2\le RB,\\
 B-R,& A^2> RB.
 \end{cases}
\]
For a normal having \(y\)-component \(w\in(0,1]\), average its two constraints with opposite horizontal components. The resulting bound on \(|c_y|\) is \([\sqrt{A^2+(B^2-A^2)w^2}-R]/w\). Minimizing it gives the displayed expression, including the endpoint \(w=1\). For \(v=(\cos\theta,\sin\theta)\) the verifier can use
\[
 m=\min\{h(v^\perp)-R,\ |\sin\theta|(A-R)+|\cos\theta|y_R\}.
\]

The actual static surface is the top annulus between \(E\) and the outer convex footprint of support \(h+\delta+\eta(c_L\sin u)\), continued by its two smooth meridian rolls, a short vertical strip and the full flat bottom disk. Parameters are \(\delta=.004,\ r_s=1.002,\ \tau=.0003,\ e_L=.001\); the outer support smoothing has width .0001. The moving upper disks are the two independently scaled and placed cuts of the \(C=.4,\ d_{\rm disk}=.25\) radial development. All curves use horizontal world bearings.

## Material comparison using only genuine marks

At each frozen physical input the previous two-axis enclosures supply the weak and strong heights and radii, and the outward normal of the initial strong mark. The signed pair with the true opposite bottom point gives an initial lower bound on \(D_0/10\). The verifier rounds down to a strictly smaller \(d\) for use at **either** endpoint. It never substitutes the terminal diameter as the target radius.

In the forward test the initial weak mark is on the \(y\)-axis. In the reverse test the same construction is performed on the terminal surface, whose weak mark lies on the \(x\)-axis. In either case the same material upper label has the high, strong elevation at the other endpoint. For the true free point in (1), each of twelve overlapping interval enclosures for \(\rho\) has a concrete lower material mark at angle \(j\pi/64\) on \((A\cos u,B\sin u,0)\). The two chords to that free point have upper bounds strictly less than \(2d\); their two chord-to-intrinsic-distance bounds add. The corresponding upper-to-lower chord at the other time point supplies a lower bound. The lower hard mark may differ between interval subcases because the free radius only needs to exist in one of those cases. Every selected sign supplies the same comparison by using both opposite true marks.

Run 47662046789 tested both disk cuts with \(A=2.006,2.055,2.11,2.18\), \(B=2.56,2.70,2.82,2.96,3.12,3.30,3.52,3.72\), and two eccentricities. For each footprint the geometry search retained a leading physical scale/height and a second high-weak-point placement when the finite hard checks permitted it. Each cut supplied 128 actual candidates. Run 47662612283 certified 126 exclusions for each cut. The smallest certified lower bounds on relative common-metric error are .1014163 and .1020358 respectively. Of these certificates, 56 in the short cut and 64 in the full cut used the terminal surface for (1). Every accepted case and its twelve specific radius/mark intervals are retained in artifacts 15993666416 and 15993740125.

The four inputs left open by this calculation all have \(A=2.18,\ B=3.72,\ c_L=.16\). Their scales and pole heights are respectively \((2.4661209680031497,4.4399999999999995)\), \((2.457927016403307,4.47)\) for the shorter cut, and \((2.4505818225864915,4.4399999999999995)\), \((2.430646469540546,4.484999999999999)\) for the longer cut. They are finite hard-geometry candidates. The current proof only compares selected time endpoints, upper marks and ray directions; it gives no existence result for these four inputs. [True ellipse and disk search](../scripts/r940_open_the_stationary_lid_primarily_along_the_true_weak_axis_and_compare_all_hard_motion_chords_through_compulsory_free_points_at_multiple_heights.py) · [Directed endpoint verifier](../scripts/r940_certify_both_endpoint_orders_through_an_unknown_material_point_above_the_actual_elliptical_opening_by_sharpening_its_eroded_support.py)

## The last four complete center domains

Rather than minimizing the available radial coordinate along a prescribed ray from the axis, retain the horizontal location \(c\) of the mandatory interior-ball center. Fix any genuine material hole mark \(Q=(q,0)\), and write \(u=(q-c)/|q-c|\), \(s=\sqrt{d^2-(z-d)^2}\). In the plane of the crossing, the segment
\[
    c+du \ \longrightarrow\ q-su
\]
contains some true surface point. Its endpoints lie on the inside and outside balls respectively; open subsegments toward their corresponding centers are in the opposite complementary regions. Also \(|q-c|\ge\sqrt{4d^2-(z-d)^2}\ge d+s\). The hole mark \(q\) may be chosen after the possible cell for \(c\) has been specified.

Use the two true endpoint axial marks and the symmetric elliptical hole. All four signs of the rectangular enclosure \([-(A-R),A-R]\times[-y_R,y_R]\) supply the same corresponding comparisons, because both the needed upper pairs and the chosen elliptical rim marks have both reflections at these two times. The eccentric portion of the lower exterior does not supply any of these reflected marks. The program covers a quadrant by rational dyadic subdivisions of the actual enclosed widths. A support line can remove a cell lying outside \(E\ominus B_R\). For a surviving cell of circumradius \(\delta\), the two segment endpoint maps have differential operators \(I-d(I-uu^T)/|q-c|\) and \(s(I-uu^T)/|q-c|\). Their norms are at most one on the certified cell neighborhood. Each true segment endpoint is therefore within \(\delta\) of its computed cell-center counterpart. Convexity of distance bounds the chord from every point of the segment to the chosen upper mark by the greater of the two endpoint distances. The chord to \(Q\) has squared upper bound \(\max\{s,|q-c_{\rm mid}|-d+\delta\}^2+z^2\). Both are strictly below \((2d)^2\) on every accepting cell. A chord of the same two labels at the other endpoint then exceeds the two resulting arc bounds.

| Cut and scale | Height used on terminal surface | Final complete leaves | Certified error lower bound |
|---|---:|---:|---:|
| Short, 2.4661209680031497 | \(.85d\) | 10 | .0379560 |
| Short, 2.457927016403307 | \(d\) | 4 | .0639521 |
| Full, 2.4505818225864915 | \(.85d\) | 7 | .0485490 |
| Full, 2.430646469540546 | \(d\) | 4 | .0669790 |

Run 47663251306 stores all original material angles and arc comparisons in artifacts 15993558175 and 15993237664. Every final domain has normalized area one and zero open cells. The two earlier \(.85d\) attempts on the higher-height inputs each left one open cell and remain in the receipt. Together with the 252 earlier inputs this closes all 256 actual elliptical-lid designs against any one-ppm common metric. The prior finite tilted-lid search uses different physical placements. [Adaptive center-to-rim source](../scripts/r940_cover_the_eroded_aperture_center_itself_and_force_a_material_shortcut_along_its_actual_segment_to_an_adaptive_true_lid_mark.py)
