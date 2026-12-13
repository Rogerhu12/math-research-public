# Both marked coordinate line elements, three physical moments and the annulus modulus are constant in one large thick sphere motion

A single smooth closed sphere movie has \(D_0<9.69\), reach \(>1\) at every pose, terminal marked displacement \(>3.11>.30D_0\), and a terminal image different from the initial one modulo every rigid motion. On its complete free annulus **both independent material coordinate line elements are pointwise constant in time**. The full two-dimensional material metric is constant on the remaining rigid pieces, including the two polar disks. All of the following also hold along this same motion:

* Both principal curvatures and Gaussian curvature at every marked point are constant. The entire signed Gaussian curvature measure is constant on the marked material.
* Total area, enclosed volume and total mean curvature are exactly constant. On two paired cylindrical material sheets the **sum of their area densities is identical pointwise** for every material height and angle.
* The true conformal modulus of the entire complementary annulus is constant. The distribution under area of the actual pointed local physical and intrinsic balls of any fixed radius \(0<d<.1\) is constant.
* The entire squared-metric error has an explicit static upper bound of .645 on the specified labels. Even after arbitrary re-registration within the free annulus, preserving the hard boundary marks, the opposite harmonic angular displacements force \(e>.428\). On the specified labels the missing tensor component is exactly the physical mixed entry.

The [previous closed large sphere](R940-one-closed-thick-sphere-preserves-every-meridian-line-element-during-both-large-motions.md) preserved every longitudinal line element but its actual middle circumference collapsed. Here all marked parallel circumferences and both directional speeds are preserved.

## Two material cylinders with paired axial speeds

Use \(a=2.20,\ b=1.02,\ L=3.80\). Take two cylindrical material sheets \([0,L]\times S^1\), with material angle \(\theta\) of period \(2\pi\). Choose one smooth function \(A(s)\) with \(0\le A\le .49\), identically zero near both ends, and \(A=.49\) throughout a middle interval of length 3.74. Put
\[
   \gamma=h A,\qquad
   d=\arccos(\cos A/\cos\gamma),\qquad
   \alpha_1=\gamma+d,\quad \alpha_2=\gamma-d .
\]
The time parameter increases from \(h=-1\) to a value below 1 specified shortly. Smooth time at the initial endpoint by using \(h=-\cos\tau\). Indeed
\[
 d=\arctan\!\left(\frac{A\sin\tau}{\cos A}
      \sqrt{\operatorname{sinc}((1+h)A)\operatorname{sinc}((1-h)A)}\right),
 \qquad \operatorname{sinc}(0)=1 .
\]
The construction includes the entire open end collars smoothly. On sheet \(i\) at each material \(s\) prescribe its physical height derivative and angular shift derivative to be
\[
                       Z_i'=\cos\alpha_i,\qquad
                       \Phi_i'=\sin\alpha_i/a .
\]
Integrate these on \([0,L]\). On each sheet the world radius is \(a\) and the physical angular coordinate is \(\theta+\Phi_i\) plus the constant phase accumulated below. The physical heights increase since \(\cos\alpha_i\ge2\cos(.49)-1>.764\). At every material point,
\[
          G_{ss}=1,\qquad G_{\theta\theta}=a^2,\qquad
          G_{s\theta}=a\sin\alpha_i .
\]
The true area density is \(a\cos\alpha_i\). The identity \(\cos\alpha_1+\cos\alpha_2=2\cos A\) proves the paired pointwise statement and fixes the sum \(H\) of the physical cylinder heights. It gives \(H\le2(3.74\cos(.49)+.06)<6.720\).

Separate the two cylinders by a fixed rigid surface of revolution of axial length .55, with radius \(r(z)=a+\varepsilon\chi(z)\). Here \(\chi\) is symmetric about its midpoint, nonnegative, compactly supported strictly inside the axial interval and not identically zero. Take \(\varepsilon>0\) so small that \(r<a+.01,\ |r'|<.03,\ |r''|<.5\). This rigid annulus translates to the current top of the lower cylinder and rotates by its incoming phase. At the lower and upper ends attach congruent rigid shallow caps in opposite orientations. Each cap has a flat plate of radius \(a-b\), a circular meridian turn of radius \(b\) up to the vertical rim, and the small relative smoothing described in the preceding physical construction. The cylindrical collars at every seam match on open sets, in the material maps and their spatial derivatives.

Let \(\Phi(h)\) be the sum of the two twists across the sheets. Up to the initial choice of angular marking the difference is
\[
 \Phi(h)-\Phi(-1)=\frac2a\int_0^L[\sin A+\cos A\tan(hA)]\,ds .
\]
It is strictly increasing. At \(h=.93\) the right side is less than 3.121 using the maximum \(A=.49\); at \(h=.97\) the plateau alone gives more than 3.143. For the first bound the integrand is increasing on the indicated \(A\)-interval: its derivative is at least \(\cos A-\sin A\tan(.93A)>0\), before adding the positive term from the derivative of the tangent. There is a unique terminal value \(h_*\in(.93,.97)\) giving precisely \(\pi\). Apply a common axial rotation to share the change equally between the two hard caps. Their terminal rigid angle changes are exactly \(-\pi/2,+\pi/2\). Opposite diametrically marked pairs on the two hard rims, chosen initially along a common horizontal direction, then give discrepancy at least \(\sqrt2\,a>3.11\) against every single orthogonal placement and translation.

## Global tube, image change and conserved data

The caps have absolute principal curvatures at most \(1/b\) before relative rounding. On the central rigid bulge the two absolute rates are at most \(.5\) and \(1/a\); the other portions are true round cylinders or flat plates. For every signed offset \(|\lambda|\le1.003\) the meridian height remains strictly increasing off the plates, and the offset radius remains positive off the poles. At fixed height shared by two layers, their radius increases with \(\lambda\) at rate \(\sqrt{1+(dr/dz)^2}\). Layers extend to the lower and upper plate heights shifted outwards by \(\lambda\); the endpoint-circle limit makes the comparison with points in each flat plate as well. This gives uniform global normal injectivity. Round the rigid cap joins with a monotone tangent angle within the strict clearance, retaining open cylindrical end collars.

Initially the two straight heights are equal. The body is centrally symmetric about the midpoint. The capped extreme has radius from the midpoint at most \(b+\sqrt{(a-b)^2+((H+.55)/2)^2}<4.842\). On the straight cylinders the maximum occurs at their outer ends. The bulge is within horizontal radius \(a+.01\) and vertical height .275 of the midpoint. Small relative rounding thus gives \(D_0<9.69\).

The volume and area of the two cylinders are respectively \(\pi a^2H\) and \(2\pi aH\); their semi-trace mean curvature integrates to \(\pi H\) with the outward-positive convention. The three other parts contribute rigid amounts. The same rigid parts carry the full Gaussian curvature measure, while both straight parts have zero Gaussian curvature at all labels. To verify the local ball distribution, split each cylinder at fixed physical distance .4 from its two ends; each height exceeds 2.90. The two cap neighborhoods and the central bulge neighborhood have fixed shapes with adjacent straight-cylinder collars. Centers remaining on the homogeneous cylinder have a total available axial length fixed by \(H\). For \(d<.1\), intrinsic paths between points within distance \(d\) of a center cannot use the opposite far end to change their mutual distance, since the vertical coordinate is 1-Lipschitz. For ambient balls the same vertical separation directly excludes remote pieces. Equivalently integrate the pointed events separately at every physical distance up to .4 from each join and over the homogeneous remainder. This is an area distribution, without attaching additional material labels to the local pointed balls.

At the terminal value \(h_*>0\), the lower cylinder has shortened from its initial height by
\[
 \int_0^L \sin(h_* A)\sin d\,ds
 \ \ge\ 3.74\sin(.93\cdot.49)
     \sqrt{1-[\cos(.49)/\cos(.97\cdot.49)]^2}>.20 .
\]
The two outer caps are at exactly their initial heights and the nonzero middle bulge has translated axially. To see that no rigid placement can hide this motion, take as base body the same outer caps and the full straight cylinder of radius \(a\) between them. The added volume of the annular bulge is one fixed positive-volume body translated along the axis. Initially its centroid agrees with that of the base by symmetry. After displacement \(d_z\) the total central second moment \(\int|x-\bar x|^2dx\) increases by \(V_{\rm base}V_{\rm bulge}d_z^2/(V_{\rm base}+V_{\rm bulge})\). This rigid invariant proves strict positive unmarked discrepancy at the same terminal pose as the marked inequality.

Finally the free conformal-cylinder length is
\[
 I=H/a+\int_{\rm bulge}\sqrt{1+r'^2}\,dz/r<3.305
\]
and remains exactly constant. The genuine harmonic angle on each surface of revolution is its physical azimuth up to an overall rotation. The terminal rim clocks therefore differ in their mean advances by \(\pi\) modulo \(2\pi\). The [two-rim inequality](R940-two-physical-annuli-must-match-their-boundary-harmonic-clocks-and-area-transport-at-one-ppm.md) gives \(e\ge\pi/\sqrt{4I^2+\pi^2}>.428\) for every extension of these hard boundary marks. On the present labels use the fixed diagonal metric \(ds^2+a^2d\theta^2\) on the two cylinders and the actual material metrics on all rigid parts. The exact relative error on a cylinder is \(|\sin\alpha_i|\le\sqrt{1-(2\cos(.49)-1)^2}<.645\). All other components and pieces have been priced explicitly.
