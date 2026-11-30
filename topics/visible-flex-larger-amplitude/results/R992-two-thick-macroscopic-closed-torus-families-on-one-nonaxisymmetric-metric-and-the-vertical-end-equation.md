# R992. Two thick macroscopic families on one nonaxisymmetric closed torus, complementary exact metric rows, and the true vertical end equation

We replace the perturbatively straight radial material of R985/R989. On one new fixed embedded torus, two continuous families undergo the same finite upper collar translation \(1.22\) and fix the same open lower grip. Both have entire-image displacement \(>0.2D_0\), distinct reflection-allowed endpoint images and reach \(>0.03D_0\) throughout. One preserves the complete station and mixed Gram entries exactly, the other the complete meridional and mixed entries exactly. Their initial metric, the station and transverse material labels, all physical rim data, and the displacement scale are the same. Every intrinsic route between the two rigid collars is longer than **every** corresponding moving Euclidean chord; all station pairs are included. The last section gives a necessary nonlinear condition for a single field to solve all three rows, including a quadratic-rate restriction on the true cap translation and a rigidity result for all horizontal-level solutions. The two comparison families individually leave a metric row unpaid.

## The fixed input, its two actual collars, and its length surplus

Use minor horizontal semiaxis \(b=0.4\), vertical semiaxis one, and nominal major radius \(R=0.70\). Let \(P\) be a true strictly convex smooth noncircular plane oval sufficiently close in \(C^3\) to the circle of radius \(R\); for instance take polar radius \(R+c\cos(3s)\) and then its true turning angle \(\sigma\) as parameter, with a fixed sufficiently small \(c>0\). Its outward normal, positively oriented tangent and radius of curvature are \(n(\sigma), T(\sigma)\) and \(r(\sigma)>0\), so that \(n_\sigma=T,\ T_\sigma=-n,\ P_\sigma=rT\). We fix this oval once. Its normal coordinates \(P+x n\) for \(|x|\le b\) are one-to-one with nonsingular derivative because the corresponding circular map has radius \(R+x\ge0.30\), with a strict margin on an enlarged compact band, and this property is open in \(C^1\). The ordinary compact tubular-coordinate argument is also detailed below.

Here is the precise smooth plane profile used in these coordinates. Start with the ellipse \((b\cos v,\sin v)\), take its filled convex body plus the segment \(\{0\}\times[-d,d]\), with \(d>0\) small, and follow the positively oriented boundary by arclength, extended periodically. It consists of a translated upper and a translated lower half ellipse and two vertical segments at \(x=\pm b\), joined with common unit tangent. Convolve its periodic Cartesian position, in this initial arclength, by a smooth nonnegative even unit-mass bump of support width less than \(d/4\). This gives an arbitrarily \(C^1\)-close regular closed convex smooth boundary: if \(V\) is the unit tangent, \(V'=\kappa jV\) almost everywhere with \(\kappa\ge0\), and the determinant of the mollified tangent and its derivative is the double average of \(\kappa(v)\,V(w)\cdot V(v)\), nonnegative on these sufficiently close labels. Its turning number stays one. The curve is embedded by \(C^1\) closeness or convexity, and the exact vertical straight portions persist on smaller open intervals. The two original axial reflections are preserved by the even convolution in arclength. Use true arclength \(u\) of this now fixed curve and write it \((x_0(u),z_0(u))\). Its two flat intervals are at \(x=\pm b\), with the same endpoints \(z=\pm d_*\), \(d_*>0\). The upper and lower joining arcs have equal arclength \(L\). Each is a graph with strictly monotone horizontal coordinate between its endpoints; equivalently they can be written \(z=\pm[d_*+g(x)]\) on the open interval, with \(g\) even and positive. The vertical graph slopes at the extrema are handled by the regular arclength parameter. In this construction curvature is strictly positive inside each joining arc: the averaging window there contains a positive-measure set of positive curvatures. At the flat joins it vanishes smoothly. In particular the two zeros of \(z_0'\) are simple, at the unique horizontal tangents at the top and bottom.

As \(d\) and then the convolution width are chosen sufficiently small, the arcs and their lengths converge to those of the original half ellipses, and their extrema converge too. The half ellipse has length \(>2.24\): use its four subarc chords at angles \(0,\pi/4,\pi/2,3\pi/4,\pi\), whose lengths sum to
\[
 2\sqrt{b^2(1-1/\sqrt2)^2+1/2}
 +2\sqrt{b^2/2+(1-1/\sqrt2)^2}>2.24 .
\]
We may and do keep \(L>2.24\) after smoothing. Quantities below impose finitely many strict open bounds choosing these same small constants once.

The true initial torus and its entire metric are
\[
    F_0(\sigma,u)=P(\sigma)+x_0(u)n(\sigma)+z_0(u)e_z,\qquad
           g_0=(r(\sigma)+x_0(u))^2d\sigma^2+du^2 .                  \tag{1}
\]
This is genuinely nonaxisymmetric for the noncircular centre. Both variables are complete periodic material variables. The open left flat collar is fixed and contains circles of diameter near \(2(R-b)=0.60\). The entire right flat collar will be translated by \(t h e_z\), \(h=1.22,\ 0\le t\le1\). For the limiting circular centre and ellipse profile the initial image is contained in the sphere of radius
\[
 \max_{-1\le q\le1}\sqrt{(R+bq)^2+1-q^2}
                  =\sqrt{1+R^2/(1-b^2)} .
\]
Twice this is \(<2.52\). For the actual small smooth changes arrange \(D_0<2.53\) and grip diameter \(>0.58\), so the open grip exceeds \(0.2D_0\).

For any station labels in the two actual open rigid collars and any phase, the Euclidean chord between those material points is \(<1.88\): the two horizontal radii sum to at most \(2R+o(1)\), and the vertical distance is at most \(h+2d_*\), giving \(\sqrt{1.4^2+1.22^2}<1.86\) in the small-data limit. Every material path between those same points has initial length at least \(L>2.24\), because (1) bounds its length below by the total variation of \(u\), and it must traverse a full one of the two joining arcs. This remains true when the path winds longitudinally or meridionally. Thus the near-straight endpoint mechanism in R989 has genuinely been removed at the stated macroscopic motion, with a strict margin over all cross angles.

## The two finite families on the same material

Use the constant \(\eta_t=t h/(2b)\). The first whole surface uses \(P+x_0n+[z_0+\eta_t(x_0+b)]e_z\). It matches exactly the two complete rigid collars, and
\[
            g_{\sigma\sigma}=(r+x_0)^2,\qquad g_{\sigma u}=0.
\]
The remaining entry is \(x_0'^2+(z_0'+\eta_t x_0')^2\). All functions are global and the straight collars and their two-jets are genuine.

For the second family first leave the two flat intervals vertical of their full original length; translate the right one as before and keep the left one fixed. Before physical arclength reparametrization, take the two joining arcs
\[
              \bigl(x,\ \pm[d_*+\lambda g(x)]+\eta_t(x+b)\bigr).       \tag{2}
\]
Their two lengths are equal by \(x\mapsto-x\). Call the common value \(L(\lambda,t)\), computed as a regular parametric length on an original arc. This length is even in \(\lambda\) and strictly convex as a function of \(\lambda\): the Euclidean speed of \((x',\lambda g'+\eta_tx')\) is convex; strictness follows from subintervals where \(x'g'\ne0\). For \(\lambda>0\) the entire arc remains regular including both vertical endpoints. The same symmetry gives evenness in \(\eta_t\), with strict convexity in it when \(\lambda>0\). Now \(L(0,t)=\sqrt{(2b)^2+(th)^2}<1.47<L\), \(L(1,0)=L\), and \(L(1,t)>L\) at every \(t>0\). Therefore a unique \(0<\lambda(t)\le1\) solves \(L(\lambda(t),t)=L\), smoothly through \(t=0\) by the positive \(\lambda\) derivative, with \(\lambda(t)<1\) at positive times. No length is changed after this solve.

On each actual arc use the inverse of its strictly increasing arclength from the corresponding fixed material endpoint in (2). Assign to the point previously at arclength \(u-u_{\rm end}\) the point at just this true arclength on (2), with the appropriate orientation on the lower arc. This gives a closed physical unit-speed profile \((x_t(u),z_t(u))\). Both true first jets at the attachments are the same unit vertical tangents as on the straight portions, and the second jets are zero there: the original curvature tends smoothly to zero and a nonsingular fixed affine map of each arc preserves its zero curvature there. The profiles and their first two jets are continuous through all phases and the unchanged material seams. The resulting actual closed surface \(P+x_t n+z_t e_z\) has
\[
                g_{uu}=1,\qquad g_{\sigma u}=0,\qquad
                         g_{\sigma\sigma}=(r+x_t)^2.                 \tag{3}
\]
In particular this second actual family pays the full missing meridional row of the first family at every point, on the original material \(u\), while it leaves the station row unpaid. Using the arclength already implicit in the entry (3) is essential.

Here is a uniform finite bound for \(\lambda\). Before the small smooth changes the corresponding half-ellipse length is
\[
  \int_0^\pi\sqrt{b^2\sin^2v+(\lambda\cos v-H\sin v)^2}\,dv
        \ \le\ \frac{\pi}{\sqrt2}\sqrt{b^2+H^2+\lambda^2},
     \qquad 0\le H=t h/2\le0.61 .
\]
This is Cauchy–Schwarz on the actual speed. At the length root \(L>2.24\) it gives \(\lambda^2>2(2.24)^2/\pi^2-0.16-0.61^2>0.484\). Lengths of the actual smoothed bows tend to these values uniformly for \(\lambda,t\) in compact sets by the parametrized arc construction. Alternatively evaluate the strict inequality at \(\lambda^2=0.48\) and use strict monotonicity. Thus the fixed smoothing can be chosen to give \(\lambda(t)^2>0.48\) throughout.

## Full-image geometry and the true normal tube

At the final phase before smoothing, the greatest height of (2) on the upper arc is \(h/2+\sqrt{\lambda(1)^2+(h/2)^2}>1.533\). The original greatest height is one. For the shear-only family the same formula uses \(\lambda=1\) and is still larger. The actual small rounding and short vertical sides change this bound continuously; one can use the point maximizing the expression on the pure ellipse at the same \(\lambda\), uniformly over the compact range of possible roots. The centre perturbation is horizontal. Arrange for the resulting difference of the actual vertical supports to be \(>0.52>0.2D_0\) in both fields. The extreme is measured against the *entire* initial image, in the frame of the fixed open grip.

For the first family's reflection-allowed Euclidean quotient distance, the final diameter really changes. In the circle/ellipse limit choose opposite longitudinal rays and select on the first the upper point with \(\cos v=0.55\), on the second the lower point with \(\cos v=0.10\). Their horizontal distance is \(2R+b(0.55+0.10)=1.66\); their vertical distance is
\(\sqrt{1-0.55^2}+\sqrt{1-0.10^2}+0.61(0.55-0.10)>2.10\).
The final diameter exceeds \(2.67\), strictly above the initial \(<2.52\). This strict separation persists on the actual fixed surface. For the second family the enclosed volume changes. The full solid volume in the normal coordinates of \(P\) is the integral of the positive factor \(r(\sigma)+x\) against \(d\sigma\,dx\,dz\). The initial thickness at a fixed \(x\in(-b,b)\) is \(2d_*+2g(x)\), while the final thickness is \(2d_*+2\lambda(1)g(x)\); the common vertical shear does not change it. Thus the final volume is strictly smaller. Each image is embedded, and volume and diameter both allow reflections. Noncongruence implies strictly positive quotient Hausdorff distance: a sequence of rigid motions giving zero limiting distance between fixed compact nonempty images has bounded translations and hence a convergent rigid subsequence. This proves the required strict distinction without identifying it with a displacement of parameter labels.

For the full reach, in the plane circular-centre case first consider the unsmoothed profile. Each curved piece is an affine ellipse up to translation. Its semiaxes are the singular values of
\[
                  \begin{pmatrix}b&0\\ H&\lambda\end{pmatrix},
     \quad 0\le H\le0.61,\quad 0.48\le w=\lambda^2\le1 .
\]
The smallest radius of curvature of that ellipse is \(b^2 w/\sigma_{\max}^3\). To retain a strict sufficient margin at the lower end of the true range, use
\[
 \sigma_{\max}^2\le t-b^2 w/t,\qquad t=b^2+H^2+w\le w+0.5321 .
\]
This follows since the smaller eigenvalue is the determinant divided by the larger one, which is at most the trace. On \(0.48\le w\le1\) one has \(0.16w/(w+0.5321)^2>0.067\), as seen at the two endpoints and the single interior maximum. Therefore the curvature radius is at least
\[
       \frac{0.16w}{[\,0.934(w+0.533)\,]^{3/2}}>0.083 .
\]
The lower bound on the right can be checked at \(w=0.48\), since \(w/(w+0.533)^{3/2}\) increases until \(w=1.066\). The two sides of the small flat joins have the same tangent; on the straight parts the curvature is zero. The curvature bound passes to the complete actual smoothed profiles, with lower radius \(>0.080\), uniformly in \((\lambda,H)\). To justify this at the junctions as well, use the original arclength convolution. After applying any of the compact nonsingular affine matrices to a junction neighborhood, its velocity is the average of velocities of the unrounded affine curve, and its acceleration the average of their almost-everywhere derivatives. These velocities vary by \(o(1)\) in the convolution window, have a positive uniform speed lower bound, and their derivatives are uniformly bounded. Consequently the determinant of the averaged velocity and acceleration differs by \(o(1)\) from the average of the original curvature numerators. Dividing by the cube of the averaged speed gives at most the original uniform curvature maximum plus \(o(1)\). The freeze of the straight material interval in (2) only translates the affine upper or lower junction neighborhood and then reparametrizes it by arclength; it does not change this computation. Equivalently the complete profile is the affine image of the smoothed convex curve with the appropriate additional short vertical segment between its two bows. It is convex and smooth on the arcs, with the stipulated matched flat jets.

A \(C^2\) simple convex closed plane curve of curvature at most \(1/r_*\) has normal reach at least \(r_*\). One direct proof uses its supporting normal-angle parametrization: its curvature-radius measure is bounded below by \(r_*\,d\vartheta\) (straight intervals give positive atoms). Subtracting the support function of the radius-\(r_*\) disk leaves the support function of a convex body, since its distributional support-function-plus-second-derivative is nonnegative. Equivalently integrate the remaining nonnegative curvature-radius measure against the tangent unit vector to obtain a closed convex curve, with the same translation convention. The original body is the Minkowski sum of that body and the disk. Each inward parallel inside distance \(r_*\) and each outward parallel is therefore a genuine disjoint convex boundary with its unique outward normal at corresponding points of the \(C^2\) original and its shorter offsets; local normal parametrization has strictly positive derivative before \(r_*\). This supplies the whole two-sided normal injection, including pairs distant in arclength.

For revolution around the circular centre the world normal at every station lies in the meridian plane. All normal offsets of absolute size \(\le0.079\) retain positive cylindrical radius at least \(R-b-0.079>0\). Their world azimuth therefore determines the original station uniquely, and the just proved planar normal bound determines the profile point and offset. Thus each entire torus has injective normal coordinates through that closed interval. The bound survives uniformly as a true radius \(0.077\) on the chosen small noncircular centre oval. Indeed on the compact product of the phase interval and the full normal domain through \(0.078\) the original differentials in the three spatial variables have a uniform positive minimum singular value, and pairs outside any fixed parameter neighborhood of the diagonal have a uniform positive world separation. Small \(C^2\) centre perturbations give uniform \(C^1\) changes of these normal maps. On smaller compact charts the derivative stays close to a single invertible linear map, giving local injectivity, and the off-diagonal separations persist. This proves normal injection and regularity through \(0.077\) for every phase of both real families. A closest point to a compact smooth surface has normal displacement, so this gives actual reach at least \(0.077>0.03D_0\) since \(D_0<2.53\). No meridian-only or sampled normal test is substituted for the global result.

## What the remaining joint equations require

The complete first metric has at least one genuine angular variation through \(r(\sigma)\), and both rigid flat collars have zero Gauss curvature. The new meridional material is not the straight interval of R989. Even so, merely asking one family above to tune its vertical height or its planar curves more freely cannot solve the joint problem.

In fact suppose an exact immersion of (1) with the prescribed two collars has each station circle contained in a horizontal plane, with height \(z(u)\); its horizontal shape and its horizontal parametrization at each \(u\) are free. Write \(h_0=r(\sigma)+x_0(u)>0,\ T_F=F_\sigma/h_0,\ V=F_u\). Exact metric gives \(|T_F|=|V|=1,\ T_F\cdot V=0\), and
\[
                   (T_F)_\sigma\cdot V=-\partial_u h_0=-x_0'(u).
\]
At any interior arc label with \(x_0'\ne0\), \(T_F\) is horizontal, and the horizontal component of \(V\) is a normal to it of magnitude \(\sqrt{1-z'^2}>0\). Its sign against the positive horizontal normal is constant in \(\sigma\) by continuity. Thus the angular derivative of the planar tangent angle has constant sign and absolute value \(|x_0'|/\sqrt{1-z'^2}\). Its total signed turning is \(2\pi\) up to the common orientation: the tangent is horizontal and nonzero everywhere and is homotopic through \(u\) to the tangent of the prescribed lower simple strictly convex parallel curve. Integrating around the true full station circle proves
\[
        \sqrt{1-z'(u)^2}=|x_0'(u)|,\qquad z'(u)^2=z_0'(u)^2 .
\]
On each arc its derivative must have the original sign on both components separated by the unique horizontal tangent, because the actual two rigid vertical ends have their original unit tangent. Hence \(z'=z_0'\) throughout each whole arc and the requested nonzero upper collar lift is impossible in this horizontal-level class. This argument also holds for a \(C^{1,1}\) isometric limit: use the two metric identities differentiated almost everywhere, integrate the horizontal unit tangent's absolutely continuous angle on almost every circle, then extend the identity in \(u\) by continuity.

There is consequently a genuinely positive out-of-plane tangent requirement for every exact endpoint at the specified finite lift and the stated reach. Otherwise choose a sequence of such endpoints with \(\sup|T_F\cdot e_z|\to0\). Their positions are bounded by material distances to the fixed lower collar. Their first derivatives have uniform bounds by (1); their second derivatives are uniformly bounded by the Gauss formula, since the Christoffel symbols of (1) are fixed and a true reach lower bound bounds the principal curvatures. Compactness in \(C^1\) on this fixed torus gives a \(C^{1,1}\) isometric limit, retaining both prescribed collars, with \(\partial_\sigma(F\cdot e_z)=0\). The previous proof rules it out. This gives a qualitative positive lower bound for the needed angular height slope, without assigning it an uncomputed numerical size.

A different constraint holds without any imposed direction on \(T_F\). Write an arbitrary true exact displacement \(U=F-F_0=A T+B n+C e_z\) in the original fixed turn-angle frame, and use unnormalized integrals over \(\sigma\). Then the two diagonal metric equalities give on every arc
\[
 \begin{split}
 \int B\,d\sigma &=-E(u),&
 E(u)&=\int\frac{|U_\sigma|^2}{2(r+x_0)}\,d\sigma,\\
 z_0'(u)\,\partial_u\!\int C\,d\sigma
       &=x_0'(u)E'(u)-\tfrac12\int |U_u|^2\,d\sigma .                \tag{4}
 \end{split}
\]
For the first identity \(F_{0,\sigma}\cdot U_\sigma=(r+x_0)(A_\sigma+B)\), with zero integral of \(A_\sigma\). For the second one \(F_{0,u}\cdot U_u=x_0'B_u+z_0'C_u\). Thus there is no unmeasured first-order term from the noncircular centre. For a time-differentiable isometry at the original field this already forces the mean vertical first variation constant over \(u\); a linear-speed upper lift and fixed lower collar are incompatible with such an initial time derivative. More quantitatively, for any exact field with \(\delta=\|U\|_{C^2}\) small, the right side of (4) is bounded by \(C_1\delta^2\) and \(|\partial_u\int C|\le C_2\delta\). On the complement of \(\delta\)-neighborhoods of the simple zeros of \(z_0'\), \(1/|z_0'|\) integrates to \(O(1+|\log\delta|)\). The omitted intervals contribute \(O(\delta^2)\) using the second bound. Integration between the prescribed collars therefore gives
\[
     |\text{true relative vertical lift}|
                  \le C_3\delta^2(1+|\log\delta|) .
\]
This applies to actual exact placements under those boundary prescriptions and does not assume time differentiability. It still permits a strong-\(C^2\) branch with an initially smaller lift relative to its other displacement. The comparison paths above use a finite physical lift and provide the true remaining metric rows separately. Neither provides a convergent solution of the simultaneous three-row problem. No locally executed numerical search or mesh is used.
