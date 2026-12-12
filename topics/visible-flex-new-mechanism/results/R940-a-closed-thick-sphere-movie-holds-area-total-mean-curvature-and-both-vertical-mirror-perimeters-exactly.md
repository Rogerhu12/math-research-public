# A thick closed sphere movie with four exactly constant integral quantities

Starting with the degree-eighteen physical sphere, one new continuous motion holds **area, integrated mean curvature and both complete vertical mirror perimeters exactly constant at every time**. Its initial diameter is below 2.989587 and its two-sided reach is above .29921598 throughout. At the terminal time both marked rigid-alignment lower bounds exceed .8970684 and the two closed images have different enclosed volumes. A conservative common full-metric bound is .032. The one-ppm full-metric requirement and constant length of the horizontal mirror are still open for this construction.

## The two actual moving meridians

At the 55 angles \(j\pi/108,\ 0\le j\le54\), the material code encloses both true Cartesian quintic meridian curves between their subdivided chords and control polygons. The two mirror lengths are exchanged on the second half of the movie. Extending evenly gives 216 physical length nodes for each individual meridian. For each, the degree-36 integrated quadratic speed on the old arclength coordinate differs from the true length by a nonnegative error bounded by \(\tfrac12(\sqrt{1.000610/.999390}-1)^2P_0\). The de la Vallée Poussin reconstruction gives these outward enclosures on the **entire time interval**:
\[
 -.000821108<\Delta P_x<.000494183,\qquad
 -.000704970<\Delta P_y<.000561034 .
\]
The original initial x-perimeter lies in \((9.1675482,9.1676518)\), the y-perimeter in \((9.1674644,9.1675356)\), and their initial difference in absolute value is below .0001873. The horizontal perimeter is not inferred from these two curves. For it the original static 610 ppm tensor and known initial waist give \(6.285<P_{z,0}<6.30001\) and \(|\Delta P_z|<.003901\). The already enclosed full-time moments give \(-.000148627<\Delta A<.000625894\), \(-.000902689<\Delta M<.000745246\), and \(18.1068482\le M_0\le18.1069518\). The slightly widened windows leave room for equivariant preparation. [Meridian enclosure, run 49026211594, job 150799205806](https://github.com/Rogerhu12/math-research-public/actions/runs/49026211594) · [Whole-time area and mean curvature](R940-two-positive-mirror-widths-and-a-degree-45-schlafli-primitive-price-both-moments-on-the-whole-degree-eighteen-sphere.md) · [Signed tube and original waist](R940-the-area-and-total-mean-curvature-on-649-physical-times-of-the-joint-cubic-sphere.md)

The same meridian enclosures also close the earlier three-quantity construction without a parallel or homothety. With initial widths .00035, .00072 and .00046 in x, y and z, the lower and upper margins for its increasing area equation exceed .0000986 and .000265 respectively. The x-width exceeds .0000261. Thus one may retain area, total mean curvature and the x-meridian along that motion, with the previous full-metric bound .00857 and terminal volume difference greater than .00144. [Three-width equation and registration](R940-two-positive-mirror-widths-and-a-degree-45-schlafli-primitive-price-both-moments-on-the-whole-degree-eighteen-sphere.md#holding-one-whole-meridian-as-well-as-the-two-surface-integrals)

## The fourth integral on one continuous motion

Write \(a_t=(M_t,P_{x,t},P_{y,t},P_{z,t})\). First take the outward signed parallel of distance \(u_0\), then insert mirror half-widths \(u_x,u_y,u_z\). In these formulas the first subscript denotes the parallel coordinate. Set
\[
 B=\begin{pmatrix}
 4\pi&2\pi&2\pi&2\pi\\
 2\pi&0&4&4\\
 2\pi&4&0&4\\
 2\pi&4&4&0
 \end{pmatrix}.
\]
The four linear integrals are \(a_t+Bu\), and the area is \(A_t+2a_t\cdot u+u^TBu\). These identities apply to the actual parallel body and the whole mirror cylinders and rectangles. Use the already established equivariant preparation along the three mirrors, preserving the endpoint quarter exchange, with arbitrarily small errors inside the displayed strict margins.

Let \(s=\Delta M/(2\pi)\) and choose
\[
 v=(0,\ \Delta P_x/4-s,\ \Delta P_y/4-s,\ s-(\Delta P_x+\Delta P_y)/4),\qquad
 n=(1,\pi/2-2,\pi/2-2,2-\pi).
\]
The first three entries of \(Bv\) are \(-\Delta M,-\Delta P_x,-\Delta P_y\) and \(Bn=(0,0,0,\beta)\), where \(\beta=6\pi-16\). The variation of controls \(\delta=v+Zn\) already fixes those three complete integral quantities. Fix the initial z-mirror width \(c_0=.00065\). The sole remaining area equation is \(eZ^2+bZ+c=0\) with
\[
\begin{split}
 e&=(2-\pi)\beta,\\
 b&=2[a_t\cdot n+\beta(c_0+v_z)],\\
 c&=\Delta A+2c_0(\Delta P_z+(Bv)_z)+2a_t\cdot v+v^TBv .
\end{split}
\]
The other initial control values may be chosen after solving this equation. Their coefficients in the area difference vanish because the first three linear outputs are already fixed.

The [outward interval calculation](../scripts/r940_enclose_the_small_signed_parallel_and_three_positive_widths_for_four_constant_integrals_on_t18.js) splits the four small input differences \(\Delta A,\Delta M,\Delta P_x,\Delta P_y\) into eight intervals each; every one of the 4096 boxes uses the full \(\Delta P_z\) interval. On every box \(b>0\) and \(b^2-4ec>0\). Hence the solution \(Z=-2c/(b+\sqrt{b^2-4ec})\) depends continuously on time. The directed ranges are

| Control variation | Lower | Upper |
|---|---:|---:|
| Signed parallel \(Z\) | −.000923998 | .000857589 |
| x-mirror half-width | −.000691968 | .000663797 |
| y-mirror half-width | −.000662933 | .000680510 |
| z-mirror half-width | −.000592338 | .000760807 |

Take the actual initial signed parallel −.00061 and the three initial widths \((.00084,.00072,.00065)\). Each width stays strictly positive. The original inward and outward radii .30075 and .302 transfer to the signed parallel; positive mirror insertions preserve the two tangent-ball inequalities. The prepared input may lose less than \(10^{-8}\) in the geometric estimates. Consequently
\[
 D_0<2.98824+2\sqrt{.00084^2+.00072^2+.00065^2}-2(.00061)+10^{-8}<2.989587,
 \qquad R>.29921598>D_0/10 .
\]
The initial diameter change \(2u_0\) uses the support-function identity for the signed parallel on its regular branch. Three prepared mirror collars give a spatially \(C^2\), time-continuous material realization. With the old induced initial metric as static reference, the normal parallel changes lengths by factors bounded by \(1+.001535/.30074\) and \((1-.001535/.30074)^{-1}\). The sum of the three actual widths is at most \(.00221+.000144+2(.000924)<.004203\). Using Fermi half-width .45 on the three mirrors gives a further symmetric length factor at most \((1+.004203/(3\cdot .45))^3\). Including the original \(\sqrt{1.000610/.999390}\) length comparison and allowing arbitrarily small smoothing slack puts the squared relative error below .032.

## Both terminal marked motions and an actual volume gap

At the exchanged endpoint \(\Delta A=\Delta M=\Delta P_z=0\), and \(p=\Delta P_x/4=-\Delta P_y/4\). In the constant term of the quadratic \(2a_t\cdot v=8p^2\) and \(v^TBv=-8p^2\). Thus the continuous small root is \(Z=0\), and the terminal controls differ from their initial values only by \((0,p,-p,0)\). The common initial and terminal parallel leaves the marked half-chord gap unchanged. The widths reduce its guaranteed value by at most \(|p|<.0001873/4\), giving the lower bound .8970684 for either rigid-alignment sign at the same terminal time.

The absolute width difference after exchange is greater than \(.00084-.00072-.0001873/4>.00007317\). On the parallel body the difference of the two vertical section areas remains greater than \(2.2569-.00061(.0001873)\), since a plane parallel contributes \(u_0P_i+\pi u_0^2\). In the three-mirror insertion formula the multiplier of this width difference is at least
\[
 2[2.2569-.00061(.0001873)]-4(3+2(.00061))(|p|+.00065)-8(.00065)|p|>4.505.
\]
Hence the absolute difference of the two true enclosed volumes exceeds **.000329** including arbitrarily small preparation error. Congruent compact closed surfaces enclose the same volume. This proves positive unmarked discrepancy at the same terminal time as both marked witnesses, on this four-quantity movie.

## One registration matches the area on the whole sphere and both entire vertical mirrors

On this four-invariant movie there is a material registration under which the area form agrees with its initial value everywhere and the **full two-dimensional metric tensor** agrees with the initial tensor at every point of both vertical mirror circles. This includes all eight of their arcs and all six marked vertices. For each prescribed positive tensor tolerance there is one open neighborhood of the two circles, of positive width independent of time, on which that same registration meets the tolerance.

Use the arbitrarily small smooth equivariant preparation of the preceding construction before imposing the four exact integrals. The strict bounds on the root, insertions, radius, diameter, terminal volume difference and both marked motions persist. Smooth spatial approximations in fixed material charts commute with the finite reflection group after averaging. The reflected second half of the input uses the same approximants as the first half. Preparing cylindrical mirror strips and planar junctions before insertion gives a spatially smooth family; it suffices that its derivatives vary continuously with time.

First use equivariant Moser transport on the closed sphere to fix the area form. The other two reflections exchange the four quarters of each vertical mirror, so on each of its four arcs the conserved full circumference fixes the arc length. Prescribe arclength matching on these two circles. At their mutual intersection, the two tangential speed corrections have reciprocal positive derivatives by equality of area and diagonality in the two mirror directions. At a vertex lying on just one prescribed circle, assign the reciprocal derivative on the unconstrained horizontal axis. A local area-preserving Hamiltonian with a cutoff realizes these two vertex derivatives at once. The residual arclength match now fixes the vertex to first order. Its odd extension has vanishing second derivative there. The edge Hamiltonians on the two prescribed circles therefore extend across each vertex and can be averaged over the reflection group. The resulting area-preserving flow realizes all eight arclength matches and fixes every vertex. Orthogonality of the two reflection eigenspaces and equality of the determinant give the full metric on each circle, including its transverse component.

Finally, continuity of the registered metrics on the product of the closed time interval and the compact material sphere gives the asserted common neighborhood, in particular at one ppm. The geometric radius, both terminal marked motions and the terminal volume separation are image properties or use the fixed axial vertices, and hence hold for this registration. The .032 whole-sphere estimate above belongs to the earlier collar registration. The overlap argument supplies no numerical width or whole-sphere strain estimate for this second registration. [Area transport and edge Hamiltonians](R940-three-equal-area-material-forms-give-the-exact-static-metric-error-for-all-times.md#exact-area-on-the-sphere-and-the-full-metric-on-all-twelve-mirror-arcs)
