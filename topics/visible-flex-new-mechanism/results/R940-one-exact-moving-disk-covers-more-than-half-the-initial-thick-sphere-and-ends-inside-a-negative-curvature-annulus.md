# One exactly isometric moving disk covers more than half the initial closed sphere

There is a smooth motion of closed embedded spheres with \(D_0<2.002\), reach at least \(.205\) throughout, and simultaneous terminal material displacement \(>.61649\) and unmarked rigid Hausdorff displacement \(>.25\). On a material disk of area greater than \(.505\) of the whole initial area the metric is **exactly** independent of time. The same metric extends onto an open neighborhood of this disk. Its interior contains a round positive-curvature region carrying both marks. Its entire free boundary lies strictly inside a fixed-width annulus of negative Gauss curvature. The complement is a single disk. With these two marked endpoint jets its isometric filling is impossible at the required reach, as shown below.

For every two points in the paid disk and at every time, their world chord is no longer than their distance in the actual initial closed sphere. If the chord is shorter than \(2R\), \(R=.205\), that same initial distance is no greater than \(2R\arcsin(\mathrm{chord}/(2R))\). These checks include points on opposite sides of the angular cut and paths allowed through the entire initial complement.

This construction changes the original B metric. Its positive disk itself bends. The [earlier wide spindle receiver](R939-the-wide-true-spindle-disks-have-complete-moving-receivers-of-reach-greater-than-point-five-eight-eight-five-with-an-exact-round-terminal-sphere.md) gives the precursor for closing circular caps. The [original B positive-cap displacement estimate](R940-forcing-a-macroscopic-change-inside-both-positive-curvature-caps-of-the-original-B-sphere.md) concerns a different fixed material metric.

## The moving disk, its marks and the smooth receiving sphere

Use \(a\) decreasing smoothly from 1 to .74. On a longitude lift \(s\) and latitude \(v\) set
\[
 X_a(s,v)=\left(a\cos v\,e^{is/a},\
                   \int_0^v\sqrt{1-a^2\sin^2 u}\,du\right).
\]
Its exact form is \(dv^2+\cos^2v\,ds^2\). Its positive principal radii are \(d=a\cos v/\sqrt{1-a^2\sin^2v}\) and \(1/d\). Reserve the open union of the two coordinate rectangles
\[
 (|s|<1.88,\ |v|<1.02)\ \cup\ (|s|<2.055,\ |v|<.48).
\]
Choose an embedded analytic Jordan curve enclosing the closed rectangle \(|s|\le1.87,\ |v|\le1.015\) and the equatorial segment ending at \(\pm2.045\), with its closed interior compactly inside the union. For example round the corners of an intermediate union of two rectangles, then approximate its regular periodic parametrization in \(C^2\) by trigonometric polynomials within the strict margins. There is room for a true collar on each side. The interior map is injective throughout since \(4.11<2\pi(.74)\). The rectangle alone occupies more than \(.50564436\) of a unit sphere. The two opposite equatorial marks lose more than \(.61649602\) in half-chord, from \(\sin(2.045)\) to \(.74\sin(2.045/.74)\). For every registration at least one mark moves by this half-difference of the full chords.

The complete auxiliary receiver uses the full circular parallels of the spindle through \(|v|=1.35\). There \(d>.23424656\) uniformly. Attach a tangent spherical tip initially of radius \(d\) on each side. To smooth it, let \(\beta\) be the elevation of the outward normal, \(b\) the meridian radius of curvature, and \(\beta_0\) the joining elevation. Use the old spindle \(b\) near \(\beta_0\), a smooth cutoff into a constant \(c\) a small angle farther up, and choose \(c\) so
\[
 \int_{\beta_0}^{\pi/2} b(\beta)\sin\beta\,d\beta
       =a\cos(1.35).
\]
The coefficient of \(c\) tends uniformly to \(\cos\beta_0>0\) as the cutoff is narrowed; \(c\) tends uniformly to \(d\). The latitude radius divided by \(\cos\beta\) is the corresponding weighted average of \(b\) over the remaining tip. Thus both curvature radii of the resulting smooth convex closed surface exceed .22. It has a two-sided tube of radius .22: its support function minus .22 has nonnegative spherical Hessian plus value times the round metric, giving an inner convex summand and interior rolling balls; exterior rolling follows from convexity. At \(a=1\) this auxiliary sphere is exactly the unit sphere. The maximal horizontal radius is \(a\) at every time.

Choose a smooth angular diffeomorphism equal to \(s/a\) on the reserved longitudes and continue around the complementary arc with positive speed. The angular slack \(2\pi-4.11/.74>0\) is uniform. Interpolate the lift back to ordinary longitude near the spherical tips. An increasing smooth material latitude on those tips gives a common smooth parametrizing sphere, the original one at \(a=1\).

## A common metric all the way around the changing elliptic region

Use outward \(dN\) positive on the convex surface. Outside the analytic Jordan curve use outward Fermi coordinate \(u\) and boundary arclength \(l\) of the common round metric. Choose a smooth bounded \(K_w(u)\), initially 1, equal to \(-.01\) on the middle third of \([0,2w]\) and back to 1 for \(u\ge2w\), with values in \([-.01,1]\). Set \(g_w=du^2+J^2dl^2\) with \(J_{uu}=-K_wJ\), and with original round Fermi data \(J,J_u\) at zero. This is a single static material metric, including on its exact negative annulus.

Write \(L=b_{ll},M=b_{ul},P=b_{uu}\) in these coordinates for the lower-index \(dN\) form. Its boundary data are the actual data of \(X_a\). The tangential entry \(L\) is uniformly positive. The full equations are
\[
 P=(M^2+K_wJ^2)/L,\qquad
 L_u=M_l-(J_l/J)M+(J_u/J)L+JJ_uP,\quad
 M_u=P_l-(J_u/J)M .
\]
They contain no \(u\)-derivative of \(K_w\). The real analytic curve and the compact spindle family give a common complex \(l\)-strip on which the data are bounded and \(L\) stays away from zero. The analytic-in-\(l\) Cauchy theorem on decreasing strips gives one \(u_0>0\) for all sufficiently small \(w\) and all \(a\). In detail, on a fixed neighborhood of the initial analytic data the rational coefficients are uniformly bounded and analytic. One \(l\)-derivative costs at most \(C/(\sigma-\sigma')\) between complex strips; \(J,J_u\), and their \(l\)-derivatives have the corresponding uniform bounds from their scalar integral equation. The independent-variable coefficients need only be continuous in \(u\); the existence interval depends on these sup bounds. On smaller strips the solutions on \([0,2w]\) differ from the round equation's original \(L,M,J,J_u\) by \(O(w)\). On \([2w,u_0]\) reduce \(u_0\) and the strip once more. Both systems now have \(K=1\), so continuous Lipschitz dependence there, including on the two shifted initial \(J\)-data, gives \(O(w)\) differences with their needed \(l\)-derivatives. Equivalently use the convergent strip Picard expansion on that shorter interval. [Nirenberg, An abstract form of the nonlinear Cauchy–Kowalewski theorem](https://doi.org/10.4310/jdg/1214430643)

Integration of the moving orthonormal frame and position along \(u\) with the given periodic boundary frame recovers the immersion. The two integrability equations preserve its tangential frame equation, and uniqueness of the \(u\)-integrations preserves periodicity. All depend smoothly on \(a\) for each \(w>0\). On the pulse the tangential and mixed entries in an orthonormal frame are \(L/J^2,M/J\). Changing \(K\) at fixed \(L,M,J\) from 1 downwards decreases only the remaining diagonal entry. The positive eigenvalue therefore stays below the original upper bound plus \(O(w)\). When the smaller eigenvalue is negative its magnitude is at most \(.01/(L/J^2)\), using the determinant. On the reserved strip the spindle rates lie between .23 and \(1/.23\), and \(L/J^2\) stays above \(.23-O(w)\). This bounds both signs, uniformly through the pulse.

The new positions and first derivatives tend uniformly to their originals. Beyond \(2w\) they also do so in \(C^2\) by the equations. On a fixed collar between \(u_0/2\) and \(u_0\) join the two actual position maps with a fixed smooth cutoff. The loss there is \(O(w)\) in \(C^2\). The exact metric still holds in an open collar beyond the proposed free boundary \(u=w\), where its curvature is strictly negative. At \(u=0\) the metric and the solution match on a genuine open round collar.

For completeness the closed modified surfaces have reach at least .205 uniformly. Their signed principal rates stay separated from \(1/.205\). For close feet in a small tangent graph the two-point normal numerator is bounded by \((k+o(1))\) times the chord squared divided by two, where \(k<1/.205\) bounds the operator norm. The chart slopes can be taken uniformly small by the uniform curvature and \(C^1\) closeness to the compact auxiliary embedding family. Separated feet have strict normal-chord slack by the auxiliary .22 tube and compactness. The same argument gives embedding. The small \(C^1\) changes make \(D_0<2.002\) and preserve a fraction \(>.505\) of true initial area on the disk. In any direction the width of the initial surface is \(2-o(1)\), while a terminal horizontal width is at most \(1.48+o(1)\). Width changes by at most twice Hausdorff distance. All sufficiently small fixed positive \(w\) give the claimed simultaneous bounds.

## Two-point distance checks on the entire disk

Here is why changing the longitude on such a large part of one sphere does not produce the elementary short-path obstruction. First consider the original round material metric and the unsurgered \(X_a\). For any two held feet, put \(d_s=|s-s'|\le 4.11<2\pi a\). Then
\[
 \operatorname{dist}(d_s,2\pi a\,\mathbb Z)
       \le \operatorname{dist}(d_s,2\pi\mathbb Z).
\]
A shortest great-circle arc with its shorter angular lift, compressed in longitude to the left-hand separation, develops on the universal spindle to a path between the two correct world points. Its length does not increase, since the developed form is \(dv^2+\cos^2v\,ds^2\). The spindle formula to \(|v|=\pi/2\) may be used for this chord estimate regardless of the actual smooth tip. Pole crossings follow by taking limits of avoiding paths. For a noncoincident pair the chord inequality is strict: some nontrivial subarc of a minimizing developed path bends, since the immersed open spindle has positive definite second form. A meridional pole crossing still has a regular curved subarc.

For the inverse estimate, if \(d_s/a>\pi\), the squared world chord contains the term \(4a^2\cos v\cos v'\sin^2(d_s/(2a))\). Divide the feet into the narrow rectangular core and the low-latitude wings in the displayed union. For the three pair types the lower bounds on the **half** chord are
\[
 .21901701,\quad .23408011,\quad .23402668 .
\]
Indeed the sine decreases for the wrapped angles in question, and \(a\sin(b/a)\) increases with \(a\) on this range. Thus every such pair clears \(2R\).

For the remaining pairs with chord at most \(2R\), the auxiliary .22 tube gives a path of length at most \(2(.22)\arcsin[\mathrm{chord}/(2\cdot.22)]\le .527732\). Any such path reaching a replaced polar cap from the given feet would have to traverse at least \(2(1.35-1.02)=.66\) in total meridian arclength. Hence it lies on the true spindle belt. Since \(d_s/a\le\pi\), compress its lifted angular increment, if necessary, to the direct endpoint increment without increasing length. Reading that path on the unit sphere gives the same upper bound for the original round distance. For nonzero chords its value is strictly below \(2R\arcsin[\mathrm{chord}/(2R)]\).

These comparisons persist for the actual surgically joined spheres. On the paid disk and a fixed material neighborhood beyond it both immersions have the very same metric. Sufficiently close material pairs have a minimizing initial path in that neighborhood. For inverse comparison their close world points also have a short target path inside it, by the already established tube and uniform inverse continuity of the material embeddings. Transfer these paths across the common metric. For the other pairs use compactness separated from the material diagonal, the strict comparison just proved (including for limiting chord \(2R\)), and uniform convergence of the embeddings and of the initial metric. The paid disk for small \(w\) lies strictly inside the union used to establish the margins.

[Directed constants from the original formulas](../scripts/r940_measure_the_entire_round_disk_and_all_wrapped_chords_on_the_majority_area_moving_sphere.py). Revision 7d28450442f913e5f81aa92066bb56358531be17, [run 49220174193](https://github.com/Rogerhu12/math-research-public/actions/runs/49220174193), job 151419745797. The minimum unrounded tip radius is \(>.23424656836\), and the wrapped cases use the two rectangle bounds before any limit surgery.

## An additional short path excludes the same endpoint jets on a common-metric closed filling

The preceding two-point inequalities test the direct chord. The terminal tangent lines of the two equatorial marks meet outside the retained arc. With \(\beta=\pi-2.045/.74\), each tangent segment has length \(l=.74\tan\beta<.294\). Fix \(r=.199\), smaller than the required initial-diameter radius since the initial receiving sphere can be taken arbitrarily close to the unit sphere. For a hypothetical closed oriented surface of reach at least \(r\), the two open normal balls at each marked foot lie on opposite sides of the surface. At tangent distance \(t\) both centers have distance \(\sqrt{r^2+t^2}\). Whichever side contains the tangent point, its distance to the surface is consequently at most \(\sqrt{r^2+t^2}-r\). For \(0\le t\le l<\sqrt3r\) the point is in the open nearest-point tube. Project both segments onto the surface. The differential norm of the projection is at most \(r/(r-\operatorname{dist})\); this joining path has length at most
\[
 2\int_0^l\frac{r\,dt}{2r-\sqrt{r^2+t^2}} < .99 .
\]
For example, putting \(t=r\sinh u\), the integral with the factor two equals \(2r[-u+(4/\sqrt3)\operatorname{artanh}(\sqrt3\tanh(u/2))]\) at \(u=\operatorname{arsinh}(l/r)\). The initial chord of the same marks exceeds 1.77. The contradiction persists under a common one-ppm tensor tolerance. [The independent tangent-path obstruction](R940-a-short-projected-tangent-path-excludes-every-isometric-complement-of-the-majority-disk.md) gives the general result and its directed numerical check. It uses the terminal closed surface on both sides of its marked tangent lines; changing the free disk while retaining the same initial size and those hard jets cannot repair it.

The exactly isometric majority-area piece, saddle annulus, full physical receiver tube and two displacement estimates above remain valid. A candidate for a globally common metric must change the marked pair, their terminal jets, or the moving disk geometry sufficiently to evade this projected path.
