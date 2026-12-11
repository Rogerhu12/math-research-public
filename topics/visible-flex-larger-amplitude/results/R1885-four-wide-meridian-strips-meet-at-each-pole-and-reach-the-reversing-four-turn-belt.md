# R1885 Four wide meridian strips meet at each pole and reach the reversing four-turn belt with one exact metric

## Result

There is a smooth spatial, continuous-in-time embedded motion of the following connected part of a sphere with its full material first form fixed.

* The entire R1777 belt with new dimensions and a new symmetric range of inclinations.
* Four positive-width strips from the upper belt rim, smoothly crossing in pairs at a common flat polar neighborhood.
* The four corresponding strips and polar neighborhood below.

Each half meridian has length exactly 6.10 from the hard rim to the common pole, throughout the motion. The upper and lower poles are at distance above 9.62 from each other initially and above 13 at the middle phase. The diameter of the assembled initial part is below 9.93. All principal curvature magnitudes are at most one. A short final time interval has material displacement above two modulo every Euclidean motion. Even for a completion with uncontrolled geometry on its remaining faces, image congruence to the initial surface can be excluded at all but finitely many times of this interval by varying a circular turn.

The new pieces carry the full metric with positive width right from the belt through the crossing. Eight open faces still require filling, four at each end of the belt. The curvature test here is local. Whole-surface reach and common-metric filling are separate requirements.

## A shorter belt reversing through equal inclinations

Use R1777 with
\[
 d=4.68,\qquad Q=.70,\qquad w=1.004/Q,\qquad -Q\le k\le Q .
\]
Take k increasing linearly and put \(q=|k|\). The two signs exchange the long and short axes in the upper cap, as in R1865. The following abbreviations refer to that upper cap:
\[
 h=\sqrt{1-q^2},\quad c=(1+q^2)^{-1/2},\quad
 S=\tfrac12\arccos(-q^2)+.0001,\quad a_0=d/2-cS .
\]
Write \(e\in[0,.0001]\) for the true smoothing excess \(M-\sin B\) in (1) of R1777, reserving B and M for different quantities here. Put
\[
 \begin{split}
 D&=d/2-h^2 cS+h+\sqrt2\,hce,\qquad a=\arccos(-q),\\
 A&=D+qw-h,\qquad B=d/2-S/c-qw,\\
 C&=h(w+qcS)-\sqrt2\,qce,\qquad
 O=D-qw+h,\qquad Z=h(w-qcS)+2q+\sqrt2\,qce .
 \end{split}                                                \tag{1}
\]

The actual rim points on the two upper axes have the following coordinates in their own vertical half planes. Coordinates are horizontal radius and height, with inclination measured counterclockwise from increasing radius. The tangent is the material derivative \(F_Y\) into the new strip.
\[
\begin{array}{c|c|c|c}
 &\text{rim point}&\text{inclination}&\text{unit centre}\\ \hline
 \text{long}&(A+h,C-q)&\pi-a&(A,C)\quad\text{interior}\\
 \text{short}&(O-h,Z-q)&a&(O,Z)\quad\text{exterior}
\end{array}
\]
These are direct substitutions into panel (2) of R1777. With \(T_\alpha=(\cos\alpha,\sin\alpha)\), the outward unit normal in the section is \(n_\alpha=(\sin\alpha,-\cos\alpha)\). This is the opposite sign to the inward N in R1777.

For the new shorter period one needs another check of the flat belt itself. We have \(B>.0646\), so there are still nonoverlapping cuts and an open extension, say through \(w+.001\). Each turn's inward unit centres are within .0004 of the ideal segment in R1861. Both horizontal coordinates along that segment have the prescribed quadrant signs with magnitudes at least \(B-.001\). For the first turn the horizontal components of the outward unit normal are
\[
 (\cos\phi+ch\sin\phi,\ -\cos\phi+ch\sin\phi)/\sqrt2 .
\]
They have the same weak signs, since \(ch|\tan\phi|\le1\). Thus even the full signed offsets through one remain in that quadrant. The opposite-panel and neighboring-assembly arguments of R1777 now apply. In particular on each straight-turn-straight assembly the ruling coordinate is recovered by projection, and the offset profiles are separated by projection on the tangent of the mean profile angle. The belt is embedded, with a regular signed tube below one. This argument needs positivity of the ideal centre coordinates and does not use the larger-period sufficient estimate (4) there.

Only the panels meet the vertical mirror planes. On either horizontal ray in such a plane the rim is the highest point of the belt on that ray in vertical projection. In more detail, intersecting the vertical half plane with the belt gives a single straight panel ruling, whose height increases with Y. These facts will keep the new strips clear of the belt.

## Two paths of the same length to the same point

First construct \(C^{1,1}\) profiles with curvature in \(\{-1,0,1\}\) a.e. Then solve the same joining equations for smooth profiles. The last portion of each path is a straight segment at angle \(\pi\) to the common pole \((0,H+1)\). Use
\[
 L=6.10,\qquad m=.02 .
\]

On the long side turn positively at unit curvature to angle \(T_l\), go straight for \(b_l\), turn positively to \(\pi\), and go straight for m. The two centres of the circular arcs are \((A,C)\) and \((m,H)\), giving
\[
 b_l=L-a-m,\qquad
 H=C+\sqrt{b_l^2-(A-m)^2},\qquad
 \cos T_l=(m-A)/b_l,\qquad \pi/2<T_l<\pi.                \tag{2}
\]
In particular \(T_l>\pi-a\).

On the short side take an angle T, allowing the first turn to be either negative or positive. Turn from a to T at unit curvature magnitude. Then use a straight of length b, a positive turn to \(\pi\) and a flat segment of length M. Define
\[
 (G,X,V)=
 \begin{cases}
 (L-a-\pi+2T,\ O-2\sin T,\ Z+2\cos T),&T\le a,\\
 (L-\pi+a,\ O-2h,\ Z-2q),&T\ge a .
 \end{cases}                                               \tag{3}
\]
The formulas agree at \(T=a\). In the first case the negative bend is about the exterior centre \((O,Z)\). At its end the interior unit centre is \((X,V)\). In the second case \((X,V)\) is the original interior unit centre throughout the first bend. The remaining equations are
\[
 b=\frac{G-X}{1+\cos T},\qquad
 M=X+b\cos T,\qquad V+b\sin T=H .                            \tag{4}
\]
Indeed \(b+M=G\), and the straight portion transports its interior unit centre from \((X,V)\) to \((M,H)\).

Whenever \(0<T<\pi\) and \(b>0\), differentiation in T gives
\[
 b'=b\tan(T/2)+2\,{\bf1}_{T<a},\qquad
 M'=-b\tan(T/2),\qquad (V+b\sin T)'=b .
\]
The one-sided formulas for the last two agree at the switch. Moreover \(G-X\) is nondecreasing in T. Thus on the positive-length branch a strict bracket gives a unique continuous solution, including through \(T=a\).

## Full parameter verification

The integer intervals described below cover all \(0\le q\le.70\), even with the independent uncertainty \(0\le e\le.0001\). On each of 260 closed subintervals they certify
\[
 b_l>A-m>0,\qquad B>.0646,\qquad O>2.328,\qquad C-q>.750,\qquad Z-q>1.293 .
\]
Two rational trial angles \(T_-<T_+\) are certified with
\[
 b(T_-)>0,\qquad
 V(T_-)+b(T_-)\sin T_-<H<V(T_+)+b(T_+)\sin T_+,
 \qquad M(T_+)>0 .
\]
The union bounds, using monotonicity in the bracket, give
\[
 \begin{array}{c|c}
 H &(3.8138,5.6762)\\
 T &(.4718,1.9199)\\
 b &(.0704,4.532)\\
 M &(.00458,1.5023)\\
 b_l &(3.7338,4.5093)
 \end{array}
\]
At \(q=0\) the initial points and angles agree, and the long solution with \(M=m\) is exactly the short solution by uniqueness. Hence the profile exchange at the middle time is continuous. There \(H>5.6\) directly from (1) and (2). At \(q=.70\),
\[
 3.8162<H<3.8165,\qquad
 1.4828<M<1.4831,\qquad .5103<T<.5125.
\]

Each profile rises strictly up to its final horizontal segment. Its horizontal radius is positive until it reaches the pole. On the first negative bend it is at least \(O-1\), and on a first positive bend it is the corresponding positive centre radius plus \(\sin\alpha\). The short positive centre radius is \(O-2h>0\). The ends of each straight are at positive radii, and on the last bend the centre radius is M or m. This gives embedded paths, meeting their reflected copies only at the intended pole. Their interiors clear the belt by the vertical-section description and their strict height increase. All upper paths have positive height. Use the lower J images, where \(J(x,y,z)=(-y,x,-z)\).

## Exact smooth joining with the same arclength

Work with tangent angles on \([0,L]\) and integrate their unit tangents. For each side write \(\alpha_0\) for its given initial angle, U for the intermediate angle, W for its last horizontal length. Thus initially \((U,W)=(T_l,m)\) or \((T,M)\). The straight length between turns is determined by L. Vary U and W independently while keeping L and the endpoints' directions fixed.

For the piecewise profiles the two columns of the derivative of total displacement are
\[
 b_{\rm side}(-\sin U,\cos U),\qquad T_\pi-T_U.
\]
In fact the final positive bend starts at \(L-W-(\pi-U)\), and on it the angle is \(\pi+s-L+W\), independent of U. The first bend also has no U derivative on its interior. On the straight between the bends the U derivative of the angle is one. Differentiation in W translates the last bend. Boundary terms cancel by continuity, also in the limit as the first bend vanishes. The determinant is \(b_{\rm side}(1+\cos U)>0\), uniformly bounded away from zero by the strict bounds and compactness.

To regularize, insert a fixed small initial straight of length \(\eta>0\) at the expense of the middle straight. Allow the radius of the last bend to be \(1+\xi\), for small nonnegative \(\xi\), adjusting the middle straight by \(-\xi(\pi-U)\). Extend the angle by its two endpoint constants outside the interval, and convolve in arclength by a smooth even probability kernel of support \([-\eta/3,\eta/3]\). The result is constant near both ends and has angle derivative bounded by one in magnitude.

The integrated position map and its derivatives in U and W converge uniformly to the original ones as \(\eta,\xi\to0\) on sufficiently small fixed parameter neighborhoods. To see the derivative statement, the angle derivative in U before convolution is the indicator of the middle straight, and the derivative in W is \(1/(1+\xi)\) on the last bend and zero elsewhere. These are derivatives in \(L^1\), including at disappearance of the first bend, since the shrinking interval contributes a triangular error of second order in U. Their interval endpoints vary continuously. Translation by \(O(\eta)\) changes these indicators by \(O(\eta)\) in \(L^1\), uniformly even for vanishing first turns. Integrating the derivative of the unit tangent now gives the stated convergence.

The implicit function theorem with continuous parameters, or the uniform contraction with the inverse of the original two-column matrix, gives continuously adjusted \((U,W)\) solving both endpoint coordinates **exactly**, with H as in (2). Use the same regularization at the middle for both sides, so they still agree. All choices can be made uniformly as small as needed. For each fixed smoothing the spatial profiles are smooth with continuous dependence through two spatial derivatives. The horizontal pieces have a common positive available length, and the initial bits are the exact straight continuations of the belt rulings. Embeddedness persists by \(C^1\) closeness, with the common terminal and initial planar neighborhoods treated directly.

## Thickening the curves to actual isometric strips

Use material strip coordinates \((s,v)\), where s is the above arclength and v is the transverse signed length in the corresponding panel direction. If \(P(s)\) is the vertical-plane profile and E the constant horizontal unit perpendicular to that plane, set
\[
 F(s,v)=P(s)+vE .
\]
This has first form \(ds^2+dv^2\) and curvature magnitudes bounded by one and zero. At each mouth choose E to agree with the positive X derivative on the panel. With \(s=Y-w\) on the straight extension and \(v=X-X_{\rm mouth}\), the registration matches on an open planar region. At the pole the terminal flat portions are parts of a single horizontal plane with fixed perpendicular axes. Use ordinary planar coordinates there to identify all overlaps. The same material identifications work on both sides of \(k=0\), since the axes in space stay fixed while the long and short profiles exchange roles. At the lower end use the fixed J identification with the sign change of Y.

A single positive width works throughout. First reserve disjoint small neighborhoods of the four panel centres with a fixed positive straight continuation and a common square at the pole strictly inside the final flats. Away from those neighborhoods, disjoint closed subarcs and the belt have positive separation, uniformly by compactness in time. The individual extrusions are embeddings by orthogonal projection onto their original planes. Near the pole the overlaps are exactly the indicated planar overlaps, and near each mouth the only common portion is the actual flat continuation. Decrease the width to preserve these properties. One can take the interior of each of the eight remaining faces to start beyond a slightly thinner set of these strips. No shear correction or secondary material map is required.

## Initial diameter

Use inward unit centres for this estimate. At the initial phase the actual belt centres belong to the convex hull of the two enlarged boxes with horizontal semiaxes \(A+.001,B+.001\) and their interchange, at heights within .001 of C and \(-C\), respectively. This follows directly from R1861 and the \(O(e)\) changes in (1), with the stated increase sufficient since \(.0004+\sqrt2(.0001)<.001\). More precisely the belt centres lie within .001 of the hull of the two exact rectangles \((A,B,C)\) and their J copies.

For the limiting axial paths, the long interior centres stay on the segment from \((A,C)\) to \((m,H)\) in their plane. On the short path the first centres are
\((O-2\sin\alpha,Z+2\cos\alpha)\) over \(T\le\alpha\le a\). Their radii are positive and bounded by the maximum of the two endpoint radii. At this initial phase \(O-2h<M\) and \(T<\pi/2\), as checked at the endpoint. Hence these centres and all following ones are contained in the rectangular region
\[
 |x|\le m,\quad |y|\le M,\quad 0\le z\le H
\]
in long and short coordinates. The long segment ends there too. Use its J image below.

For explicit bounds put \(\bar A=A+.001,\ \bar B=B+.001,\ \bar C=C+.001\). The diameter of the relevant centres, also bounding their convex hull, is at most the maximum of
\[
 \begin{split}
 &2\sqrt{\bar A^2+\bar B^2},\quad
 \sqrt{2(\bar A+\bar B)^2+4\bar C^2},\\
 &\sqrt{2(M+m)^2+4H^2},\quad
 \sqrt{(\bar A+M)^2+(\bar B+m)^2+(H+\bar C)^2},\\
 &\sqrt{4M^2+4m^2+H^2}.
 \end{split}
\]
For the first term one can use the original horizontal diagonal plus .002, bounded by the displayed enlarged diagonal by squaring. This includes the possible vertical centre errors. For the mixed term the larger semiaxes can be aligned in taking an upper bound since \(\bar A>\bar B,\ M>m\). The endpoint computation bounds all five by 7.924. Every point is a unit distance from its associated centre. The strict margin allows the \(C^1\) small regularization, the eventual change of a bend radius and sufficiently thin positive-width extrusions, giving initial diameter below 9.93.

## Material and image witnesses

Take the two old R1777 labels \(X=0,2d,\ Y=w\). Their distance is \(2(D-kw)\), with D even in k. The half change between the two extreme phases is exactly
\[
 2Qw=2.008 .
\]
By the triangle inequality this lower bounds the maximal displacement for every rigid motion or reflection of any extension. There is a final interval with lower bound above two.

### Image separation by a varying cylindrical patch

There is also an image test which requires no pointwise recognition of individual meridians. Give one family of final positive turns an arbitrarily small monotone variation of its constant radius, preserving the two endpoint equations as above. An open cylindrical rectangle of area at least a fixed \(a_*>0\) then has constant \(|II|^2\), different for each time in a short terminal interval. Any congruence of the complete image with the initial image would transport that rectangle to a set of equal area and equal invariant on the initial image, also for a reversing congruence. For different values the transported sets must be disjoint. The initial compact \(C^2\) surface has finite area, so only finitely many such times can give congruent images. Thus at some time with the strict marked displacement bound the image discrepancy too must be positive. For compact images zero infimum over Euclidean motions implies congruence, by bounding the translations and taking a convergent subsequence. This conclusion applies to any closed extension retaining those actual pieces.

In the regularization one can prescribe this variation just by choosing \(\xi\) strictly increasing on that interval. There is a final positive bend of angle bounded below. On its interior away from both convolution ends the affine angle slope stays exactly \(1/(1+\xi)\). The fixed positive strip width and this lower angle bound give the required common positive area.

## Numerical scope and reproduction

The search used inclination maxima .50 through .90 at spacing .01, period parameters 4.00 through 6.80 at spacing .04, lengths 4.80 through 7.40 at spacing .01 and final long flats .02, .08, .16. It filtered by panel separation, a box size test and the positive joining conditions. Of the resulting 458 endpoint candidates with trial size below ten, the first 200 in the size ordering all returned joins at all 129 tested phases. The strict test uses just the indicated exact parameter choice and the independent full interval of smoothing excess.

The certificate uses integer intervals at scale \(10^{13}\), outward integer division and integer square root. Sine and cosine are bounded through degrees 33 and 32 respectively on \([0,3.2]\), with error below a scale unit by the alternating tail. Inverse cosines use trial brackets and verify both ends by cosine inequalities. A floating proposal for the two trial angles is accepted only by the integer tests on the whole parameter box. If a trial angle can be on either side of a, both expressions in (3) enter the interval hull. Failed boxes are subdivided with the full loop asserting coverage. The endpoint diameter test uses the same enclosures on \(q=.70\). The angle continuation and positive-width construction are analytic.

* Search run 48765301625, job 149915358533, artifact 16512571533. The ZIP has 3,556,817 bytes and SHA256 3a423bcfa39ec76edec7bff1860a3c562f42c1a808103135d560a19deee2acfe. The raw bridge_search.json SHA256 is 48d4de18339e8cc724775bcc4e61feccc57bc0c260c6a41350f5b6dc014f9721.
* Interval run 48765699894, job 149916734091, artifact 16512531937. The ZIP has 85,655 bytes and SHA256 d3a7ad2fa9152a89eec3fedf7b9882033371429bf4ef34115c670e203b3ed267. The raw bridge_certificate.json SHA256 is 9e03b0551367c225f7b714dfce3f9e46c0fb9436780823fad82d01c745fa1b3b.

Both sources are recoverable with scripts/r1839/restore_workflow_sources.py and notes/r1885-search.json or notes/r1885-certificate.json. A displacement ratio for a closed surface will require controlling the diameter of the additional faces. The same applies to the global tube.
