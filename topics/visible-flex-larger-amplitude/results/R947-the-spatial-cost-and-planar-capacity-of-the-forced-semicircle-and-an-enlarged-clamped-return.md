# R947. The full three-dimensional cost of the forced semicircle, a plane-profile capacity bound, and an enlarged finite return

Consider the terminal phase of R946. Keep its actual cap reference curve, its two 4-radius end returns, the complete cap-to-right-semicircle material and the original concentrating angular ramp. The rest of the original material plane section may be redesigned. We show that its radial budget \(|(r_0,q_0)|\le 2.16\) cannot even hold the *length* needed by an arbitrary spatial return with the required normal radius. This uses the positive semicircle side of R948. The result also applies to changes of the other return for which no full angular propagation through that other return has been shown. We then give an actual enlarged closed unit-speed section solving the three-dimensional endpoint, tangent, seam-curvature, fixed total length and full planar radius tests through the entire phase. Its larger physical envelope is an explicit cost; the old whole-torus radius and diameter do not follow for the enlarged section.

## The forced turn in its own true section plane

On the positive constant-rate angular interval write \(m=\tan\chi,\ A=\sec\chi\) as in R946 and \(\theta=\arcsin(1/A)=\pi/2-\chi\). Let \(l=1.06\pi+.001\) and \(R=1.06\). On the clockwise physical right semicircle the original plane tangent angle \(\beta\) decreases from 0 to \(-\pi\) in the actual softened \(R\)-turn. The finite true comparison has tangent angle
\[
       \varphi=\chi-\arccos(\cos\beta/A).
\]
At terminal phase any exact competitor with the designated cap equals this comparison along at least one complete right semicircle of a true fixed-\(s\) meridian. For this statement only the cap-to-right propagation in R948 is used. The attached two small bumps have their original Cauchy data, their negative intervals have the small angular costs proved there, and the right half-circle interior has \(K=k\sin\beta\,\beta'/W_0>0\). The flat intervals transmit the real radial ruling. The proof up to this first semicircle does not use the subsequent left return, its sign, or its length. The statement about redesigned profiles assumes that this physical route and its data are retained.

The stop is symmetric, so \(\beta(l-u)=-\pi-\beta(u)\) and \(\varphi(l-u)=-2\theta-\varphi(u)\). The tangent turns monotonically from 0 to \(-2\theta\); at a positive phase its derivative is \(-\sin\beta\,\beta'/\sqrt{m^2+\sin^2\beta}\). The true chord consequently has bisector direction \(-\theta\) and length
\[
 d(A)=\int_0^l\sqrt{1-\cos^2\beta(u)/A^2}\,du,\qquad
 d(A)\ge l\cos\theta,\quad 2R\le d(1)\le d(A)\le l.                 \tag{1}
\]
The second pair of inequalities uses the real softened turn: its net original vertical drop is at least \(R\int_0^\pi\sin v\,dv=2R\). At \(A=8\), \(2\theta=2\arcsin(1/8)<.251\), and \(d(8)>3.30\). Both endpoint tangents make angle \(\pi-\theta\) with the *return* chord. The fixed-\(s\) material circle is a closed unit geodesic for \(g=du^2+W_0^2ds^2\), since \(\Gamma^i_{uu}=0\). Under exact isometry and reach at least \(b\), the physical geodesic has spatial curvature at most \(1/b\).

## A lower bound for every spatial return

Let a unit-speed spatial curve of length \(S\) have prescribed nonzero chord \(d e\), endpoint tangent angles \(\theta_1,\theta_2\) relative to \(e\), and \(|T'|\le1/b\). Put \(\alpha=\min\angle(T,e)<\pi/2\); the strict inequality follows from the positive projected chord. With \(\vartheta(s)=\angle(T(s),e)\) one has \(\operatorname{Lip}(\vartheta)\le1/b\), including at the poles by the spherical distance inequality. The nonnegative integrand \(1-\cos\vartheta/\cos\alpha\) controls the two angular excursions on either side of a point attaining \(\alpha\). Integrate its primitive from \(\alpha\) to \(\theta_i\) on the two disjoint portions, by the Lipschitz chain rule. This gives
\[
 S\ge b(\theta_1+\theta_2-2\alpha)
      +\frac{d-b(\sin\theta_1+\sin\theta_2)+2b\sin\alpha}{\cos\alpha}.
\]
When \(d>b(\sin\theta_1+\sin\theta_2)\), the right side is minimized at \(\alpha=0\): its derivative on \([0,\pi/2)\) is the numerator of the fraction times \(\sin\alpha/\cos^2\alpha\). Hence
\[
                    S\ge d+b(\theta_1+\theta_2-\sin\theta_1-\sin\theta_2).
                                                                         \tag{2}
\]
In particular this bound requires no plane assumption on the new return, and no prespecified division of the material length into two boundary layers.

## How much material can fit into the original normal disk

Let \(b_{\rm req}=.03D_0\). On any redesigned **initial** R946-normal-plane sweep of a simple closed section, reach at least \(b_{\rm req}\) entails planar section reach at least \(b_{\rm req}\). At a fixed \(s\) each section normal is also a spatial surface normal. A collision of its normal coordinates for offsets of absolute size below \(b_{\rm req}\) would therefore collide two tubular coordinates of the initial surface. Limits give the interior and exterior tangent disks of radius \(b_{\rm req}\) at the cap midpoint, which is the origin of the section plane. Its tangent is the \(r\)-axis. In particular the interior tangent disk contains points of radial coordinate arbitrarily close to \(-b_{\rm req}\). At the outward horizontal extremum of either actual end semicircle the coordinate \(U\) points inward horizontally. The same initial section is swept around both ends. Consequently
\[
       D_0\ \ge X_0+8+2b_{\rm req}>29.22+2b_{\rm req},
       \qquad b_{\rm req}>.9325.                                    \tag{3}
\]
This argument also applies to the opposite choice of interior normal at the midpoint. It uses an actual pointwise initial extremum inequality, without assuming the known old diameter upper bound after a redesign.

It suffices now to use \(b=.932\). Write \(K\) for the bounded closed interior of the initial plane section and \(P\) for its boundary length. Assume \(K\subset\overline B_{2.16}(0)\), which already follows from that bound on its complete boundary. Rotate the vertical sign so the exterior tangent disk has center \(z_e=(0,b)\). Let \(E=\{z\in K:\operatorname{dist}(z,\partial K)\ge b\}\). Every such \(z\) is the center of an interior radius-\(b\) disk. Hence
\[
          |z|\le 2.16-b=1.228,\qquad |z-z_e|\ge2b .
\]
Subtracting the squared inequalities gives \(z_y\le(1.228^2-3b^2)/(2b)<-.588\). Moreover \(K\subset E+\overline B_b\). Indeed a point of \(K\) within distance \(b\) of the boundary is on an inner normal and is within \(b\) of its inner tangent-disk center, which belongs to \(E\). Deeper points already belong to \(E\). The open inner normal strip is embedded, with area \(bP-\pi b^2\) by its signed factor \(1-h\kappa\) and total oriented tangent turn \(2\pi\). Thus for the **convex circular segment** \(C=\overline B_{1.228}(0)\cap\{y\le-.588\}\),
\[
       P\ \le\ 2\pi b+\operatorname{perimeter}(C)+|C|/b.              \tag{4}
\]
Here we used the area of \(C+\overline B_b\), obtained by adding the edge strip and the exterior circular sectors of total angle \(2\pi\). The original section itself need not be convex.

For \(\omega=\arccos(.588/1.228)\) the segment's perimeter is \(2(1.228)(\omega+\sin\omega)\) and area \(1.228^2(\omega-\sin\omega\cos\omega)\). One has \(\omega<1.074\), \(\sin\omega<.879\), \(\sin\omega\cos\omega>.419\) directly by the defining cosine, so (4) gives \(P<11.75\). On the other hand (1)–(3) give for the whole exact geodesic
\[
 P\ \ge\ l+d(8)+.932\,[2\pi-2\arcsin(1/8)-2/8]\ >12.0.             \tag{5}
\]
The contradiction applies even if the new terminal return leaves every section plane. It rules out adding sufficient plane-section material inside the original 2.16 allowance while retaining the indicated forced arc and exact metric. It does not transfer the forced arc to a merely \(10^{-6}\) metric discrepancy.

## An actual enlarged, clamped return through the finite phase

For a positive comparison construct a genuinely different return of the **fixed** material length \(S=10.80\) for the two ends of the same physical softened semicircle (1), at every \(1\le A\le8\). Its original section will exceed the old plane disk. Keep the real known arc exactly. In plane axes with its chord pointing to the right, from its end to its start the incoming and outgoing tangent headings are \(-\theta\) and \(+\theta\), respectively. Use \(\epsilon=.04,\ e=.001\). First turn gently backwards from heading \(-\theta\) to \(-\theta+\epsilon\) over a length \(B\), with angle increment \(\epsilon S_5(v/B)\). Then turn clockwise from \(-\theta+\epsilon\) to \(-\pi\) by the softened radius-\(R\) clock. Follow the backward chord direction for length \(J\). Add the reflected reverse of the first two portions, across the perpendicular chord bisector. This fixes both tangents, both zero endpoint curvature vectors, and cancels the displacement perpendicular to the chord. The small initial turn has strictly nonconstant angle on its full open interval, rather than consuming a long flat material ruling at time zero.

The exact forward horizontal contribution per unit length of the first portion and the contribution of the second arc are
\[
 C_\theta=\int_0^1\cos(\theta-\epsilon S_5(v))\,dv,\qquad
 I_\theta=\int_{\text{one actual clockwise arc}}\cos(\text{heading})\,ds .
\]
The two clockwise portions have total length \(G_\theta=2[R(\pi-\theta+\epsilon)+e]\). Use the following two *actual* lengths:
\[
 B=\frac{S-d-G_\theta-2 I_\theta}{2(1+C_\theta)},\qquad
 J=d+2B C_\theta+2 I_\theta.                                         \tag{6}
\]
Indeed their total length is \(2B+G_\theta+J=S\); their joint horizontal displacement is \(2B C_\theta+2I_\theta-J=-d\). No further shooting or change in the input length occurs.

Both lengths are positive throughout the stated interval. In fact
\[
 |I_\theta+R\sin(\theta-\epsilon)|\le e,\quad
 G_\theta<6.75,\quad d<3.332,\quad B>.178 .
\]
The first bound follows from the excess measure on the actual softened turn. The others use \(0<\theta-\epsilon<\pi/2\) and (6). Also \(d\ge2R\), and
\(C_\theta\ge\int_0^1\sin(\epsilon S_5(v))dv>.0199\) since \(\theta\le\pi/2\). Thus \(J\ge 2B(.0199)-.002>.005\). The curvature of the gentle turns is at most \(1.875\,\epsilon/B<.422\); both clockwise turns have curvature at most \(1/R\). The original forced arc has \(|\varphi'|\le|\beta'|\le1/R\). Its endpoint curvatures vanish, and all other joins also have zero curvature on both sides. The resulting closed curve is \(C^2\) in one fixed unit-arclength material coordinate. Its break positions, headings and curvature values depend continuously on the phase. At \(A=1\) the convergence of the forced arc's curvature to its original value is uniform: away from \(\sin\beta=0\) this follows from its derivative formula, and near either endpoint \(\beta'\) tends to zero. This proves strong spatial \(C^2\) continuity, including at the moving internal joins.

These closed profiles themselves have reach at least \(R=1.06\). In the chord axes the right half goes from the midpoint of the known upper arc to the midpoint of the lower backward segment. On its interior the heading lies in \((-\pi,0)\) until the horizontal bottom segment. Although the small counterturn reverses curvature, it keeps its angles strictly between \(-\pi/2\) and zero, apart from a possible initial vertical tangent at \(A=1\). The right half has one change from increasing horizontal motion to decreasing horizontal motion on the clockwise arc. At \(A=1\) the first vertical tangent at the upper-to-counterturn join is a contact with zero horizontal derivative, with no change of horizontal sign there. Every signed offset at \(|h|<R\) retains the derivative sign of each tangent component, because its speed multiplier \(1-h\kappa\) is positive. The midpoints stay on the perpendicular bisector, and the whole right half stays strictly on its right except there. The left half follows by the actual reflection. On each descending side the horizontal coordinate is a graph over the height and varies strictly with \(h\) at each common height, with derivative of magnitude \(1/|\sin(\text{heading})|\). The horizontal bottom and the upper extremum have the ordered limiting offset heights and meet their respective sides at the same material endpoints. It follows that all signed levels are simple and nested; this proves the asserted reach of this complete plane curve. In particular endpoint reach is not substituted for a whole-return curvature and separation test.

The change in physical size can be seen already at \(A=1\): (6) gives \(B>3.60\) using \(C_{\pi/2}\le .02,\ d(1)\le2.121\), and \(2I_{\pi/2}\le-2R\cos(.04)+.002\). In the original section axes its first gentle tail, starting at the lower end of the forced semicircle, has horizontal displacement towards the other side of magnitude at least \(B\cos(.04)>3.59\). The original right semicircle has zero net displacement in that original horizontal coordinate. A cap marker within .24 of its upper endpoint still has distance greater than 3.35 from the end of this tail. The enlarged curve really leaves the old 2.16-radius disk. The two seam positions, tangents, second jets, material period and positive thickness for this new return are fully paid. To employ such returns in a new whole torus requires a revised spatial normal-disk comparison, true angular periods, actual complete diameter and held ratio, and compatibility of its intrinsic mixed and longitudinal equations. Neither (6) nor the planar reach of this profile grants those properties to a new closed surface.
