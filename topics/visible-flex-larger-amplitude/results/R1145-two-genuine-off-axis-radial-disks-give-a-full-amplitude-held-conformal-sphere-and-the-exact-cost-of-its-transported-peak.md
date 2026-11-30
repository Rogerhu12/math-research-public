# R1145. Two genuine off-axis radial disks give a full-amplitude held conformal sphere, and the exact cost of its transported peak

There is a different fixed closed input on which the conformal and pointwise-grip conditions from R1139–1143 hold throughout the entire interval \(0\le t\le\pi/2\). Its isothermal registrations are local to two *different* physical axes, with literal identity germs on their planar feet. No small neighborhood of a harmonic angular map has to contain the entire motion. The moving, thick, tall protrusion is on the upper face. A second stationary marked hill is on the lower face. A single rotation of the entire sphere cannot carry both labeled geometric features between the endpoints. The whole image has held distance above 1.48, initial diameter below 5.90, two-sided reach at least .19, and a pointwise fixed open grip of diameter greater than 3.

The last scalar is expensive in this input. In the actual fixed material registration we give its exact global extremum, its location, a lower bound exceeding 300 on the relative Gram error, and a sharp meridian inequality that explains why even an optimized tall, disjoint radial bump on an otherwise flat carrier cannot make the error small. The total area is nevertheless exactly constant. This comparison solves the global conformal welding problem at macroscopic amplitude. It does not meet the original common-metric accuracy requirement. A static off-axis bump as a shape mark and harmonic coordinates of annuli already occur, for example, in the neighboring new-mechanism R930 and R937. Here the moving bump has its own spatially translating conformal axis, the entire radial germ and the exact finite-amplitude metric cost.

## 1. The closed carrier and one explicit physical meridian

Work in world units. Form a smooth convex body of revolution with a top and bottom plane disk of common radius \(R=2.5\). For an explicit initial seed, start its meridional side at \((r,z)=(R,0)\) with tangent \((1,0)\). In arclength \(0\le l\le .01\) choose tangent \((\cos(\pi S(l/.01)),-\sin(\pi S(l/.01)))\), where \(S(v)\) is the normalized primitive of the positive symmetric \(C^\infty\) bump \(\exp[-1/(v(1-v))]\) on \((0,1)\), extended by 0 and 1 on the two outer intervals. Reflection about \(v=1/2\) makes the total radial increment zero; the radial increment is nonnegative throughout the turn. Append the bottom disk. Revolution gives a smooth convex body since the meridian has monotone angle, is a simple convex profile completed at the axis by the two flat disks, and is flat where its higher jets join the planes.

Take the exterior parallel of this body at distance .25 and translate it down by .25. Its top plane is now \(z=0\), its bottom plane \(z=z_f\) with \(-.510<z_f<-.50\). Both planes retain full disks of radius 2.5. The side radius is at most \(2.5+.005+.25=2.755\). The true outward normal level at any \(|h|\le.195\) is the parallel of the original seed at the positive distance \(.25+h\), hence is regular and the entire signed normal product is injective. This follows alternatively from convex projection to the seed and the smooth normal map, with principal denominators \(1+(.25+h)\kappa_i>0\) in the nonnegative convex convention. Along the side all these parallel radii stay at least 2.5, as its generating radial increment and the radial part of the outward normal are nonnegative. This separation from the flat-face interiors will also be used after their physical replacement.

For the large upper hill let \(\ell\ge0\) be meridional arclength starting at its axis and going outward. Set \(r_*=.22,\ b=.14,\ h_v=1.05,\ \eta=.001\). Define a continuous piecewise linear angle \(\beta^0\) as follows. It is zero up to \(\ell=b\) (also on the negative half-line), rises with slope \(1/r_*\) to \(\pi/2\) over length \(r_*\pi/2\), stays \(\pi/2\) for length \(h_v\), decreases linearly with slope \(-1/r_*\) to zero and then stays zero. Convolve in this real variable with the even positive unit-mass smooth bump supported on \((-\eta,\eta)\), obtained by rescaling the preceding bump. Write \(\beta\) for this single smoothed function. Then
\[
   0\le\beta\le\pi/2,\quad |\beta'|\le1/.22,\quad
   r(\ell)=\int_0^\ell\cos\beta(v)\,dv,\qquad
   z(\ell)=\int_\ell^\infty\sin\beta(v)\,dv .                         \tag{1}
\]
The horizontal top plateau is present up to \(\ell=b-\eta\). The vertical shaft is a real interval of length at least \(1.048\). Define \(\ell_f=b+r_*\pi+h_v+\eta\), \(A=r(\ell_f)\). Beyond this foot the formula is exactly the flat plane \(z=0\). The angle and each derivative vanish at the last transition point. The profile remains regular on the vertical interval even though there it is not a height graph over radius.

For explicit bounds, \(\|\beta-\beta^0\|_{L^1}\le\eta\operatorname{Var}(\beta^0)=.001\pi\); this follows from the bounded-variation translation inequality and convolution. Thus both \(r\) and \(z\) differ from the raw two-round-turn quantities by at most .003142 when compared at the same arclength. In particular
\[
              A<.585,\qquad 1.4868<z(0)<1.4932 .
\]
In the interior vertical interval, the unsmoothed radius is \(.14+.22=.36\); its actual radius lies between .3568 and .3632. The true tangent angle is exactly vertical on the declared interval. The small constant planar top marker below does not meet it.

Set the physical axis in the upper plane at \(c_t=(1.5\cos t,1.5\sin t)\). Revolve (1) about that axis and replace the disk of radius \(A\) on the upper platform with this entire surface of revolution. The replacement lies in the horizontal cylinder of radius \(A\) about \(c_t\); the full foot is within radius \(2.085<2.5\) of the platform center at every phase. On its top plateau put the additional upward radial graph
\[
             10^{-6}(1-r^2/.06^2)_+^3 .                              \tag{2}
\]
Its height is added to \(z(0)\) on the indicated top plateau. This graph has zero value, slope and second radial derivative at its edge, a nonzero third derivative jump there, is smooth at its axis and is radially nonincreasing. When arclength is used from now on, it is the *actual* arclength of this modified segment followed by the unmodified rest of (1); the small change of the arclength origin for the downstream integrals does not move any spatial point. Write \(H=z(0)+10^{-6}\) for the actual maximum height.

On the bottom plane use the stationary axis \(c_- =(-1,0)\) and replace its disk of radius .22 by the downward graph of depth \(.001(1-r^2/.22^2)_+^3\). This is the second real hill. Its boundary is disjoint from the side and from the moving footprint; in particular its entire image is on the other side of the two plane faces. Both marks can be read from ordinary unmarked world geometry, as checked below. Even after filling the moving and stationary disks the material domain is one closed connected sphere.

## 2. Exact local isothermal material maps with a common exterior germ

Here is the same material prescription for any of the two rotational disks, with arclength \(\ell\) increasing from its pole, physical radius \(r\), and \(r'^2+z'^2=1\). Use the orientation of height separately on the two faces. In physical meridional and angular variables the first form is \(d\ell^2+r(\ell)^2d\phi^2\). Define the material radius of the disk, anchored at its true foot, by
\[
       \rho(\ell)=A\exp\left[-\int_\ell^{\ell_f}\frac{dv}{r(v)}\right],
       \qquad \rho'=\rho/r .
                                                                    \tag{3}
\]
Use the actual modified \(r,\ell_f\), and use the true bottom-foot radius in the bottom application. The integral diverges only at the true pole where \(r\sim\ell\). The positive derivative even on a vertical shaft makes the map globally invertible. The actual material disk map sends polar radius \(\rho\) and angle \(\phi\) to physical radius \(r(\ell(\rho))\), the same \(\phi\), and the specified physical height. It has metric
\[
                  \lambda(\rho)(d\rho^2+\rho^2d\phi^2),\qquad
             \lambda=(r/\rho)^2
                =\exp\left[2\int_{\ell}^{\ell_f}
                           \frac{1-r'(v)}{r(v)}\,dv\right].            \tag{4}
\]
Both circles and meridians are thus treated, including the full radial length through every non-graph region. Near a pole the radial graph is a smooth function of \(r^2\). There \(d\ell/dr=\sqrt{1+z_r^2}\) is a smooth even function with value 1. Integrating \(d\log(\rho/r)/dr=(\sqrt{1+z_r^2}-1)/r\) gives a constant plus a smooth function of \(r^2\). Its radial inverse gives a genuine smooth Cartesian disk map at the pole. At a flat foot \(\rho=r\) and the maps extend as the exact identity in the adjacent open planar region. At the \(C^2\) bump edges the matching graph derivatives give matching second derivatives of the true composed coordinate map. At the major foot all orders match the plane. These statements concern actual derivatives of (3), with no separate polar tags substituted for Cartesian jets.

Fix the material sphere once as the original carrier, including its two plane disks. On its *upper* plane use (3) about \(c_t\) on the material disk \(|x-c_t|\le A\) and the identity position outside. On its bottom use the stationary version about \(c_-\). The two formulas cover disjoint fixed faces and extend across their actual physical interfaces. Moving a disk whose position difference from the plane has compact support and a \(C^2\) zero extension yields a strong \(C^2\)-continuous family in \(t\) by ordinary translation continuity on a compact set. It is also periodic in its internal polar parameter. There is no change to the material carrier, its exterior chart or its time range in refinement. The reference \(g_*=(F_0)^*e\) includes the full first moving hill at \(c_0\) and the second stationary hill.

Extending the major \(\lambda\) by 1 outside its disk, the complete relative eigenvalues on the upper plane are both
\[
                             \frac{\lambda(|x-c_t|)}
                                  {\lambda(|x-c_0|)} .                \tag{5}
\]
On the bottom and the rest of the sphere they are identically 1. This is a global conformal registration with the original physical pointwise grip, including every value of \(0\le t\le\pi/2\). It makes no assertion that a changing sphere metric can be used as a new reference at later phases.

## 3. The entire normal product, the held frame, and the Euclidean quotient

For the major disk use the actual tangent \((\cos\beta,-\sin\beta)\) in outward radial and vertical coordinates, now including the small plateau mark angle. On the graph parts the elementary estimates \(|z_r|/r\le6a_m/R_m^2\) and \(|z_{rr}|\le30a_m/R_m^2\) for amplitude \(a_m\) and support radius \(R_m\) bound the corresponding angular and meridional curvatures. They are less than \(1/.22\) for each of the two marked graphs. The rest of (1) has \(|\beta'|\le1/.22\), where the derivative is in arclength. The whole profile satisfies \(\sin\beta\le r/.22\): this follows either on the small graph from the displayed bound, or by differentiating \(r-.22\sin\beta\) along arclength to get \(\cos\beta(1-.22\beta')\ge0\), starting at the pole. On a vertical shaft apply the same nondifferenced inequality. The independent bottom downward hill satisfies the reflected version of these statements.

At signed upward normal level \(h\) on the full upper disk extended to its surrounding plane, the actual meridian point is
\[
        (r_h,z_h)=(r+h\sin\beta,\ z+h\cos\beta),\qquad
        (r_h',z_h')=(1+h\beta')(\cos\beta,-\sin\beta).
\]
For \(|h|\le.195\) the prefactor is strictly positive and \(r_h>0\) away from the pole. The angular Jacobian is nonzero, with the proper regular polar limits from the smooth graph and its bounded curvature. We verify joint injectivity for different \(h\), including the vertical shaft. In the two coordinates \(x=(r_h-z_h)/\sqrt2,\ y=(r_h+z_h)/\sqrt2\), \(x\) strictly increases along each fixed-\(h\) meridian. At any common \(x\),
\[
                 \left.\frac{\partial y}{\partial h}\right|_x
                       =\frac{\sqrt2}{\cos\beta+\sin\beta}>0 .
\]
This follows by the two-by-two Jacobian determinant \(1+h\beta'\). For a given \(x\), the allowed \(h\)'s form an interval: at the pole \(x=-(H+h)/\sqrt2\) and the continuation of the exterior plane reaches unbounded \(x\). Thus two normal levels cannot meet. Positive \(r_h\) identifies the genuine angular ray uniquely off the axis. The only points on the axis arise at the pole, where \(z_h=H+h\) gives the unique level. Since \(r_h\) is nondecreasing throughout and is exactly \(A\) at the foot, all the deformed disk's normal levels stay in the footprint of radius \(A\) up to that junction, however far the level extends horizontally on the surrounding flat plane. Reflecting the proof gives the entire lower disk product.

For mixed pairs, the upper levels have \(z\ge-.195\), whereas the lower levels have \(z\le z_f+.195\le-.305\). On the major disk and minor disk the global horizontal distance to the original side stays positive even after all those normal offsets, by the footprint observation. At radius at least 2.5 the unchanged convex-carrier side and its adjacent flat strips have their original two-sided normal product described in §1. The outside portions of the two face planes are exactly their original normal levels. These cover every possible pair, including neighboring pairs across the two disk feet. Thus the full signed product on the closed physical sphere is an injective immersion on both normal sides through .195. Existence of a closest point and its normality give reach at least .195, in particular at least .19, for every phase.

All points lie in the cylinder of horizontal radius 2.755 and in the height range \((-.511,1.494)\), giving \(D_0<\sqrt{5.51^2+2.005^2}<5.90\). The full open lower face is fixed; for example a connected open subdisk of radius 2 has image diameter greater than 3 and is a pointwise grip. Initially the top pole at \(c_0\) has altitude \(H>1.4868\). At \(t=\pi/2\) all points of the new protrusion have horizontal distance at least \(1.5\sqrt2-.585>1.53\) from this old pole. All the other points have altitude at most zero. The horizontal projection of the old pole belongs to the exposed new upper plane. Hence its actual distance to the entire new image is exactly \(H\). The two endpoint footprints are disjoint, and for each point of either protrusion the other image contains its plane projection. For a point of the plane replaced by the other protrusion, the two-dimensional projection of that protrusion covers the full foot disk and at least one corresponding point is at height between zero and \(H\). The rest is common, giving endpoint Hausdorff distance exactly \(H\). The same vertical-fiber argument bounds the Hausdorff distance by \(H\) at any phase relative to zero (including overlapping feet). Thus the held displacement exceeds .25 times the indicated upper bound for \(D_0\). Also \(.19>.03D_0\).

To check shape change under all Euclidean maps, including reflections, the entire physical image is \(C^\infty\) except at the two circular graph edges of (2) and its bottom counterpart. At either edge the normal third-order height derivative jumps by a nonzero amount in a transverse planar direction. Since the image is a graph over its tangent plane there, the jump prevents it from being a \(C^3\) submanifold there in any parametrization. All other joins, including the foot and the shaft, use smooth flat angular clocks. Thus the singular locus for \(C^3\) consists of exactly two round circles of distinct radii .06 and .22. Their centers at a phase have horizontal coordinates \(c_t,c_-\), and constant respective heights \(z(0),z_f\). Their horizontal center distance changes from 2.5 at the initial phase to \(\sqrt{1.5^2+1}\) at the last. The spatial distance thus changes as well. No rigid map can identify the two complete endpoint images. The infimal Hausdorff distance over rigid registrations is strictly positive: translations in any sequence producing distance tending to zero are bounded by compactness of the two images, while \(O(3)\) is compact. A convergent subsequence would give a congruence.

## 4. The scalar at its actual worst material points

Let
\[
                 I=\int_0^{\ell_f}(1-r')\,d\ell/r
\]
for the true major meridian including (2). This is an explicit convergent integral of the fixed smooth convolution and the displayed compact graph. For the latter one can equivalently add \(\int_0^{.06}(\sqrt{1+z_r^2}-1)\,dr/r\) to the unmarked arclength integral. The upper flat plateau away from the small mark contributes zero. Since \(r'\le1\), (4) makes \(\lambda\) nonincreasing as a function of material radius, with center value \(e^{2I}\) and exterior value 1. The vertical shaft alone has length at least 1.048 and radius no more than \(.14+.22+.001\pi<.364\); the last inequality follows from the position comparison in §1 to the unsmoothed fixed shaft. Hence \(I>1.048/.364>2.87\). This also establishes a nonzero curvature/length cost carried at a real cohort of material points rather than at an isolated polar coordinate singularity.

At the final moved center \(x=c_{\pi/2}\) formula (5) has both eigenvalues \(e^{2I}\) because its initial value was on the unmodified plane. At the old center \(x=c_0\) both eigenvalues are \(e^{-2I}\). All ratios at every space-time point lie between these two actual values. Thus the exact supremum of the full relative error in this global conformal registration is
\[
                              e^{2I}-1>300 .                          \tag{6}
\]
It is attained at the new center at the final phase; there can also be other attaining phases after that material point is separated from the old foot. The full moving image alone is congruent to its earlier copy; (6) is a true comparison on the same material plane held by the rest of the closed body, not the best registration of one local hill by itself. Among conformal reparametrizations of the full material sphere with the same physical open grip, a change of coordinates cannot lower this error: the relative self-map would be a conformal automorphism of the connected material Riemann surface equal to the identity on an open set. Hence it is the identity by the identity theorem. This does not exclude nonconformal reparametrizations or a physical change of the input.

The entire area of the closed sphere is exactly independent of phase since the replaced disk and the installed hill have the same respective areas at every center. The active hill has excess over its planar foot
\[
  2\pi\int_0^{\ell_f}r\,d\ell-\pi A^2
        =2\pi\int_0^{\ell_f}r(1-r')\,d\ell .
\]
The vertical shaft contributes at least \(2\pi(.14+.22-.001\pi)(1.048)>2.3\) to this excess. This is the same actual area that is transported without a change of its total. The principal curvatures on the major turned parts in the upward normal convention have product \(K=\beta'\sin\beta/r\). The turn up to \(\pi/2\) covers the entire upper hemisphere in normal direction and contributes \(+2\pi\) of signed curvature, while the reverse bend returns through all these normals and contributes \(-2\pi\). Convolution preserves monotonicity on each separated turn and the exact plateau value. The vertical interval covers the horizontal normal circle while its Gaussian curvature is zero. The small graph on its plateau adds a separate positive and negative balance given by \(2\pi\int\beta'\sin\beta\,d\ell=0\) since its two endpoint slopes are zero. In the downward orientation the lower hill has the corresponding balance in the lower hemisphere. Thus the active hill needs no supply of its upward normals from a hidden zero-curvature side wall. The permanent convex carrier retains the side support for the global closed body. For the particular held direction, §3 already checked the distance to *all* points on the final surface, including the protrusion, the whole housing and the stationary hill.

## 5. Sharp meridional bound for this type of transfer

The scalar penalty has a variational lower bound that persists beyond the particular nearly vertical shaft. For any rising or falling radial graph meridian with nondecreasing physical radius, height difference \(H\ge0\) from foot to peak, total footprint radius \(A\), and permissible vertical pieces, the same \(I=\int (1-r')\,d\ell/r\) satisfies
\[
 I\ \ge\
 \begin{cases}
       \log(1+(H/A)^2),&0\le H\le A,\\[2mm]
       \log2+H/A-1,&H\ge A .
 \end{cases}                                                         \tag{7}
\]
A reversal in the sign of the height slope does not improve this bound. To prove it, take \(0\le q\le1/A\). Cauchy–Schwarz for the unit meridian tangent gives the pointwise inequality
\[
       d\ell\ \ge\ \sqrt{1-q^2r^2}\,dr+qr\,|dz|.
\]
It includes a vertical segment because \(qr\le1\); no division by \(r'\) has been performed. Subtract \(dr\), divide by positive \(r\), and integrate, using total height variation at least \(H\). One obtains
\[
 I\ge qH+\int_0^A(\sqrt{1-q^2r^2}-1)\,dr/r.                          \tag{8}
\]
Its derivative in \(q>0\) is \(H-(1-\sqrt{1-q^2A^2})/q\). In the first case the maximum occurs at \(q=2H/(A^2+H^2)\), and in the second at \(q=1/A\). Substitution yields (7); for example the integral has value \(c-1-\log((1+c)/2)\) for \(c=\sqrt{1-q^2A^2}\). At \(H=0\) use \(q=0\). The constants are sharp for the arclength variational class: use the circular meridian with \(|dz|/d\ell=qr\), and for \(H>A\) the quarter circle followed by a vertical tangent segment at \(r=A\). Fixed smooth planar-foot/reach conditions can add cost. These sharp relaxed extremizers have not been asserted to satisfy those extra conditions.

In particular, for equal-radius material feet disjoint at the two endpoints on a planar carrier, their centers are separated by at least \(2A\) and the initial carrier covers a planar span at least \(4A\), provided as here that both foot circles lie in that face and the first hill meets its rim at plane height. Thus \(D_0\ge4A\). For a bump with heights between zero and \(H\), the whole-image held change from such a transfer on the otherwise unchanged body is at most \(H\) by the fiber argument in §3. If it is at least \(.2D_0\), then \(H/A\ge.8\). Equations (6)–(7) in the conformally anchored registration force relative error at least \((1+.8^2)^2-1=1.6896\), even before the curvature and clearance costs of a smooth shaft. This last statement concerns a transported radial footprint meeting a *flat* surrounding plane with disjoint endpoint disks. It does not conclude that any surface bearing two positive-curvature hills, or any spatially changing return on an already curved metric, has the same defect.

Here the physical motion and the global held conformal coordinates genuinely reach \(\pi/2\), with all their joins and the two-sided normal tube. The isolated peak's deployment onto an initially flat material disk supplies an unavoidable large error in the remaining scalar. Achieving a common metric requires a different physical return or a mechanism that uses already available intrinsic arclength at the same material points; shrinking only the sampling scale of this field would retain (6).
