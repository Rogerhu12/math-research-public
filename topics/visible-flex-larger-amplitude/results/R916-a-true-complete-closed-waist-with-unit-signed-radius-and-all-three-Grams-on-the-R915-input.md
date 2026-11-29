# R916. A complete closed waist of the R915 sphere with all three Grams, actual radius one, and a compatible global transverse field

On a fixed positive-width longitudinal slab the *entire closed transverse material circle* can be solved exactly at every phase of R915. This circle passes through the two middle intervals, all four real shoulder quarters and both full cap chords. The slab has all three components of the original metric, a continuous spatial \(C^2\) time law, and every signed radius-one ball inequality among its points. The new solution can also be included in a single map of the entire R915 sphere retaining the exact slanted transverse Gram everywhere and the same prescribed cap, central and rigid-end data. Radius and the two angular Grams of the remaining shoulders are separate.

## The actual signed endpoint problem at the waist

Use R915's same fixed sphere, \(L=8.24+1.02\pi/2+10^{-6}\), \(B=.025,\ Z=9.68,\ p=p_r(L),\,d=d(L)\). Work on the original central straight guard \(|X|<.012\), where \(\theta_0=\psi=0\) and the material coordinates are truly cylindrical. Let \(A=J_t-J_0\) be the increase in the upper arm's waist depth, and \(G=G_t(0)\) the inward displacement of either complete cap there. R915 gives \(0\le A\le G<6.119,\ Z-J_t>1.22,\ p>9.246,\ d<1.101\). At the upper shoulder on the positive axial side pass to the plane with coordinates world axial \(Y\) and vertical-in-section \(Z_w\). Its original unit tangent is \(T_0(u)=(\cos\alpha,-\sin\alpha)\) for \(0\le u\le L\). Its required displacement now is
\[
 D=(Y,W)=(p-G,\ A-d).
\]
The initial and final tangent directions must be \((1,0)\) and \((0,-1)\), and both endpoint curvatures must be zero. The starting point is \((B,Z-J_t)\); the entire true cap edge is at \((B+p-G,Z-J_0-d)\). Reflection gives the other three actual shoulder problems.

We need the slightly sharper true radial estimates \(p<9.261,\ d>1\). On the quarter \(u\ge U=8.24\), the angle is bounded below by the softened reference angle \(\alpha_\rho(u-U)-.008[1-S_5(U/L)]>\alpha_\rho(u-U)-.00029\). The sine is increasing and the cosine decreasing on this quadrant, so the corresponding possible losses in inward displacement or gains in axial displacement are each less than \(.00029(L-U)\); the softened-quarter endpoints differ from those of radius 1.02 by less than \(3\cdot 10^{-6}\). The shallow part contributes at most \(U\) in axial displacement and has nonnegative inward displacement. These facts give the stated bounds.

## Paying the complete radius-one turning cost before prescribing the chord

Put \(\phi=\min(\pi/2,G/1.1)\). Choose a tangent-angle path that starts at zero, rises to \(\phi\), then decreases to \(-\pi/2\). Traversing all its turning with radius 1 costs exactly
\[
       S=\pi/2+2\phi,\qquad M=(1+2\sin\phi,\ 1-2\cos\phi)
\]
in length and displacement. This comes from integration of \((\cos\theta,\sin\theta)|d\theta|\), including both passages of \(0<\theta<\phi\). Let \(\ell=L-S,\ R=D-M\). We establish that \(R/\ell\) lies strictly inside the Euclidean convex hull of the full unit arc \(-\pi/2\le\theta\le\phi\). This hull is the closed unit disk intersected with the half-plane
\[
                        R_y\ \ge\ t(\ell+R_z),\qquad
            t=\tan((\pi/2-\phi)/2)
\]
after multiplication by \(\ell\). So both the circle inequality and the straight chord inequality must be proved.

Write \(\ell_0=L-\pi/2,\ E=\ell_0-p+1,\ z_0=1-d\). The preceding estimates give \(.009<E<.026\) and \(-.101<z_0<0\). In addition \(E+z_0<0\). For the latter strict sign, use the actual original curve: after subtracting its radius-one monotone turning measure \(\alpha'(u)\,du\), the remaining positive measure is \((1-\alpha')du\), with total \(\ell_0\). Its unit directions have \(\cos\alpha+\sin\alpha>1\) on an open interval. Its mean strictly satisfies the above straight chord condition for \(\phi=0\), which is precisely \(E+z_0<0\).

First take \(0\le G\le1.1\pi/2\), so \(G=1.1\phi\). With \(H=\ell-R_y\) one has
\[
 H=E+1.1\phi-2(\phi-\sin\phi)>E+.373\phi,\qquad
 R_z=z_0+A-2(1-\cos\phi).
\]
The first bound follows from \(\sin\phi\ge2\phi/\pi\), with the non-strict interpretation of the intermediate bound at zero. Also \(H\le E+1.1\phi<1.755\), \(\ell>5.129\), and \(2\ell-H>8.50\). On this interval \(1-\cos\phi\le 2\phi/\pi\) by convexity. Thus \(|R_z|<.101+1.274\phi\), using \(0\le A\le1.1\phi\). Squaring and using \(\phi^2\le(\pi/2)\phi\) gives \(R_z^2<.011+2.81\phi\), strictly less than \(8.50(.009+.373\phi)\). Hence \(R_z^2<H(2\ell-H)\), equivalently \(|R|<\ell\).

For the straight side, \(2\phi/\pi\le1-t\le\phi\). Indeed \(1-t\) is concave on this interval, with endpoint values 0 and 1 and derivative 1 at zero. Therefore \((1-t)\ell>3.26\phi\) when \(\phi>0\). On the other hand
\[
 H+tR_z\le E+z_0+(2.20+.101)\phi .
\]
Use the negative sign of \(z_0\), \(A\le1.1\phi\), and \((1-t)|z_0|\le.101\phi\). This proves \(R_y>t(\ell+R_z)\), including at zero by the already proved strict sign.

For the remaining \(1.1\pi/2\le G<6.119\), the path reaches \(\phi=\pi/2\). Now \(\ell=L-3\pi/2>5.129\) and \(R_y=p-G-3>.127\). The only other condition is
\[
       (p-G-3)^2+(A-d-1)^2<\ell^2.
\]
Since the squared expression is convex in \(A\), use \(A=0,G\) as its two upper test cases. Both resulting expressions are convex in \(G\), so it suffices to use the endpoints \(1.1\pi/2,6.119\). At the first, \(|R_y|<4.54,\ |R_z|<2.101\). At the second, \(|R_y|<.143,\ |R_z|<4.119\). Both squared sums are less than \(5.129^2\). This finishes the strict physical length-and-frame budget at every phase.

## A single continuously deforming unit-speed curve

For \(\phi>0\) choose \(b=\min(L/4,\sqrt{\phi})\), in the fixed length units here. On the auxiliary parameter \(v\in[0,L]\) define
\[
 \Theta(v)=
 \begin{cases}
   \phi S_5(v/b),&0\le v\le b,\\[2mm]
   \displaystyle\phi-(1+2\phi/\pi)\,
          \alpha\!\left(\frac{L(v-b)}{L-b}\right),& b\le v\le L .
 \end{cases}
\]
For \(\phi=0\) set \(\Theta=-\alpha\). The two values and first derivatives agree at \(b\), since the true \(\alpha'(0)=0\). At both physical edges the first derivative vanishes. As \(\phi\downarrow0\), the first branch shrinks to zero length and its derivative has norm \(O(\phi/b)\). On the other branch the argument and its derivative converge uniformly to the identity and 1. Since \(\alpha'\) is continuous and \(\alpha'(0)=0\), \(\Theta\to-\alpha\) in \(C^1[0,L]\). Its exact total variation and integrated unit directions are the \(S,M\) above. Put \(T(v)=(\cos\Theta(v),\sin\Theta(v))\).

Let \(w_0(v)=1-\alpha'(v)>0\); its integral is \(\ell_0\). Determine \(a\in\mathbb R^2\) by minimizing
\[
       \log\int_0^L w_0(v)e^{a\cdot T(v)}\,dv
                         -a\cdot R/\ell .
\]
The support of the pushforward includes the entire stated circular arc. For every unit \(b_1\), the maximum of \(b_1\cdot (T-R/\ell)\) is positive since the target is in the strict interior. The strict gap has a positive minimum over the compact unit circle. Along any diverging sequence of parameters a convergent subsequence of directions retains half this gap on a fixed positive-measure subinterval; the objective then diverges. Therefore a minimizer exists. Its Hessian is the covariance of \(T\) under the strictly positive tilted measure. A variance in a nonzero direction could vanish only if all support lay in an affine line, which the arc does not. This proves uniqueness and the desired two physical moment identities. Continuity in the phase, including \(\phi=0\) and the saturation of \(\phi\), follows from the same local uniform coercivity and uniqueness, or from the positive definite Hessian and continuous parameter dependence. At zero \(a=0\) exactly by the original displacement identity with weight \(w_0\).

Define actual material arclength by
\[
 U(v)=\int_0^v \left[|\Theta'(w)|
           +\ell\frac{w_0(w)e^{a\cdot T(w)}}{\int w_0 e^{a\cdot T}}\right]dw.
\]
It increases strictly from 0 to \(L\); its derivative is continuous and exceeds \(|\Theta'|\). The parameters range over a compact interval, so its extra positive density has a common positive lower bound. Its inverse, and the derivative of the inverse, are continuous in the phase and in \(U\). At zero \(U(v)=v\). Integrate \(T(v(U))\) in the physical parameter \(U\) from the prescribed starting point. This gives the true displacement \(M+R=D\), exact unit speed, the correct two end tangents and zero end curvature. Its signed curvature is \(\Theta'(v)/U'(v)\), of absolute value strictly below 1, uniformly over the compact space-time domain. The curve recovers the *actual* original shoulder, not just another curve with the same endpoint data. Uniform continuity of these first and second derivatives gives the required strong spatial \(C^2\) continuity. No differentiability in time of the chosen peak or its saturation is required.

## The closed transverse loop, signed balls and whole waist strip

Each upper side quarter is a graph in increasing signed axial coordinate: \(\cos\Theta>0\) except at isolated endpoints or the peak. Its vertical coordinate increases first and then decreases (or just decreases at the original phase). Its minimum is bounded by the smaller of the two endpoint heights. The central endpoint is \(Z-J_t>1.22\); the cap endpoint \(Z-J_0-d\) is also greater than 1. For the latter, on the long interval \(J_{P,0}\le 4.5\tan(.16)<.727\), instead of the 4.190 terminal bound. The other bounds from R915 yield \(J_0<.725+3.502+.727+.043<5.0\), so the cap height exceeds \(9.68-5.0-1.101>3.57\). Both reflected lower quarters stay below \(-1.22\). Append the actual two unchanged-width middle segments in \(Y\) and the two full vertical chord segments of the cap at signed axial levels \(B+p-G\); the open cap arch is flat throughout this longitudinal guard. Their exact first and second jets match those of the four new curves. In particular the closed planar meridian is simple and \(C^2\).

Its open signed normal tube of radius 1 is injective. At every offset \(|h|<1\) the tangential derivative has strictly positive multiplier \(1-h\kappa\) on the entire loop, with the chosen signed convention. On either full upper or lower axial graph the offset still has strictly increasing axial coordinate in the increasing direction. At fixed axial coordinate its vertical location changes strictly with \(h\), with derivative \(1/n_z\) wherever the normal's vertical component \(n_z\ne0\). This ordering also holds through an isolated vertical tangent: the axial coordinate of the offset at such a tangent is monotone in \(h\), and away from that unique depth the derivative has the same strict sign; continuity then extends the strict ordering. At the true cap chords the normal is axial, so different offsets there have distinct axial coordinates. For every depth the upper and lower graph families remain on opposite sides of the central axis, since their unshifted heights are separated from zero by more than 1. The cap chords close the actual two ends of each pair of graphs at their corresponding axial extrema. Equivalently nested offsets follow from this order: for two depths, at any shared interior axial coordinate the upper heights are strictly ordered and the lower heights oppositely ordered, and the axial extrema on the cap side move in the corresponding strict order. An offset chord can therefore meet no different level of its adjacent graph or of the other chord. This proves the stated injectivity, including through the entire straight middle and cap segments.

The product of this closed loop with the full longitudinal line has the same open normal tube and divides space into the inside and outside of the infinite cylinder over its bounded planar region. Its signed distance on a normal offset is exactly \(h\), by nearest-point normality and the established injectivity. Its two signed distance levels obey the radius-one tangent and opposite-center inequalities by the 1-Lipschitz property. Restriction to any finite waist substrip preserves these comparisons among its points. Since \(D_0<32.78\), this radius exceeds the problem's required \(.03D_0\).

## Compatibility with the rest of the R915 sphere

Use the actual R915 slanted material labels \(X=X_b+h(u)\), with \(0\le h\le.001\), \(h'=h''=0\) at both radial ends. Choose a smooth even cutoff \(c(X_b)\) equal to 1 for \(|X_b|\le.004\) and zero for \(|X_b|\ge.009\). Its entire varying part and its slanted paths lie within \(|X|<.012\), where the true original radial curve is independent of \(X\). All four reflected coordinate systems use their respective signed outward axial and upper/lower vertical directions.

In R915's positive three-dimensional moment construction keep the original longitudinal seed component \(\chi\) and rotate the original transverse two-vector \(b_0\) in that signed plane by
\[
    c(X_b)\,[\,\Theta(v(u))+\alpha(u)\,].
\]
Here \(v(u)\) is the new inverse arclength above and \(u\) is the actual original transverse material coordinate, which is ordinary radial arclength in this straight guard. At the two radial seams the extra angle and its \(u\)-derivative vanish, so the prescribed first and second boundary jets persist. The rotation leaves the seed norm unchanged. **Inside the cutoff support** \(|b_0|/\chi=1/h'(u)\). This quantity has no atoms: \(h'=\delta(u/L)^3\cos\alpha(u)\) is positive and piecewise real analytic on the open radial interval. It is nonconstant on every analytic piece. Indeed \(\alpha\) equals a polynomial there, including on the softened pieces, and an identity \(u^3\cos P(u)=C>0\) on an interval would analytically continue to \(u=0\), impossible. Thus each level set has zero length. The rotated vector \(b_0/\chi\) still has that same norm and still has no atoms. **Outside** the cutoff the original R915 strict-monotonicity argument applies.

The true endpoints and original slanted lengths are unaltered. The same strict convex minimization has its unique positive-\(\rho_s\) solution across all original labels. The rotated seed is \(C^1\) in \(u\), smooth to the required second order in \(X_b\), and varies continuously in the time phase with these derivatives. Differentiating the regular normalized moment equation twice in \(X_b\) and using its positive Hessian gives the required angular jets of the integral field; the first \(u\)-derivative of its tangent supplies the second radial jet. Thus all its spatial two-jets are jointly continuous. In the central core \(c=1\), the unrenormalized slanted derivative is exactly
\[
       (h'(u),\ \sigma\cos\Theta(v(u)),\ {\rm arm}\sin\Theta(v(u))) .
\]
It already has the original slanted speed and the correct full endpoint integral. By uniqueness the three shooting parameters are exactly \((1,0,0)\) there. Outside the support the old R915 transverse field is recovered with the same two rigid end overlaps, cap disks and closed middle.

In particular on the fixed original slab \(-.003\le X\le.003\) every fiber has \(|X_b|\le.004\). Its actual position is the translated longitudinal coordinate times the constructed full meridian, and its original metric is \(dX^2+du^2\) on each genuine shoulder. The middle and caps complete the closed product exactly. The width .006 is common to every time, to both arms and both signed shoulders. The global field retains exact slanted transverse speed elsewhere, the same whole-image longitudinal witness and the same fixed grip. The other two Gram components off this slab, normal comparisons involving the other shoulder points, and global embedding remain open. The tube of the infinite waist product is only used for the waist subdomain. The R918 terminal material-length obstruction applies to a shoulder point outside this closed waist on the prescribed R915 input. It excludes exact global completion of that input and leaves this exact closed product, its signed normal tube and the global single-Gram extension intact. Computation 113 retained its complete prepared design without a run, job or worker. R920 and R921 use different actual cap maps for their later full transverse construction.
