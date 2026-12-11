# R1865 A thick four-turn sphere with a fixed area form, two active caps and the full moving belt

There is a continuous strong spatially \(C^2\) family of closed embedded spheres with the following simultaneous properties.

* One fixed material area form of total mass 206.400 on the entire sphere.
* One fixed full first form on the four-turn belt and two genuine active saddle disks, including open collars on both sides of the prescribed joins.
* Whole-surface reach above .995, initial diameter below 9.98, terminal material discrepancy above 2.0025 and image discrepancy above .4 modulo all Euclidean motions.


The annular first forms remain uncontrolled. A separate marked-path obstruction below shows why these particular shapes cannot be turned into a common-metric solution by changing the registration. Thus the result solves the determinant condition under the stated geometric inequalities and leaves two further metric entries open.

## Geometry to be retained

Start with R1777 and R1861. Here

\[
 d=6.855,\quad w=1.015,\quad w_*=1.018.
\]

Keep the entire motion, smooth cylindrical transitions and planar sectors. The period and polar construction have changed. Below q denotes the absolute value of the belt inclination parameter k. Use the short notation

\[
 h=\sqrt{1-q^2},\quad c=(1+q^2)^{-1/2},\quad
 \theta=\arccos q,\quad t=h/(1+q),\quad
 S=\tfrac12\arccos(-q^2)+.0001 .
\]

In particular \(t=\tan(\theta/2)\). This t is a shape parameter, and \(\tau\) will denote time.

The centre polytope of R1861 uses

\[
 a_0=d/2-c S,\quad E=qc S+w_*,
 \quad A=a_0+qE,\quad B=a_0-qE,\quad C=hE .
\]

Use long and short horizontal coordinates x and y on the upper cap. These are the usual x,y for positive k, and are interchanged for negative k. All lower modifications are J images of the upper ones. At the exchange \(k=0\) the constructions below agree.

Let \(m_0\in[0,.0001]\) be the actual smoothing excess from R1777. The upper protected centre rectangle has height \(C'=C+m_0\), with semiaxes

\[
 A'=A-.003,\qquad
 B'=B+\frac{h(2+q^2)m_0}{(1+q^2)(\sqrt2 c+q)}.
\]

Thus \(0\le B'-B<.0003\). For \(h>0\) the added term is \((\sqrt2c-q)m_0/h\). Consequently the y support plane
\(h|y|+qz=ha_0+\sqrt2 c m_0\)
contains the long edges of the new rectangle. The other panel supports hold since \(A'<A\), and \(A'+B'<2a_0\) gives all intermediate turn supports by R1861. For continuity at \(q=0\), when \(q<.2\) replace the short rectangle semiaxis by \(B'-(B'-B+.003)(1-5q)\). Both semiaxes then agree at zero. Only the horizontal portion of the cap is used during this adjustment, and its full footprint fits inside the adjusted rectangle.

Take K to be the convex hull of the true enlarged belt centres and both rectangles. Every belt centre has height of magnitude at most \(C'\), by the R1861 ruling bound. The distance from K to the ideal eight-vertex centre polytope, in the Hausdorff metric, is below .0004 as before.

## Exact upper profile

For \(q\ge.2\) the plane on the high y panel at \(Y=w_*\) has inward centres at horizontal height-coordinate

\[
 y_m=a_0+q^2cS-qw_*+\sqrt2 c m_0h,
 \quad |x|\le B+2qw_* .
\]

Thus \(y_m-B'\ge2q^2 cS=A-(B+2qw_*)\). Indeed the smoothing contribution to this difference is \(q(1-\sqrt2 c q)m_0/h\ge0\) when \(h>0\). The rectangle edge and this actual panel segment lie in the same support plane. Linear interpolation therefore supplies that face at least up to
\(|x|\le A'-(|y|-B')\)
for \(B'\le |y|\le y_m\) in centre coordinates. At \(q=1\) the same statement follows by taking the limit.

Consequently the top of \(K+\overline B_1\) has an explicit central profile. It is horizontal at \(z=C'+1\) up to \(|y|=B'\). The following circular arc with \(\lambda=1\) continues it to the adjoining sloping plane. For later use give the entire radius-changing formula, with \(0\le\alpha\le\theta\):

\[
 |y|=B'-(\lambda-1)t+\lambda\sin\alpha,\qquad
 z=C'+1-\lambda+\lambda\cos\alpha.                       \tag{1}
\]

The slope in the absolute y coordinate is \(-\tan\alpha\). Both end planes remain exactly tangent for every positive \(\lambda\). The new start moves in by \(t(\lambda-1)\), and the new end moves out by \(qt(\lambda-1)\).

We change this graph only in regions where the formulas just derived give the actual surface. At \(q=0\) the flat central disk used below has radius strictly below both rectangle semiaxes, and no radius change is made in (1).

## A controlled change of the shoulder radius

Let U be the nonnegative amplitude specified below. If \(U=0\) use \(\lambda=1\). Otherwise put

\[
 X_0=A'-\tfrac94tU,\qquad
 u(x)=\begin{cases}
 U & |x|\le X_0,\\
 U-\dfrac{(|x|-X_0)^2}{2Ut^2} & X_0\le |x|\le X_0+tU/2,\\
 (A'-|x|)/(2t) & X_0+tU/2\le|x|\le A',\\
 0 & |x|\ge A'.
 \end{cases}
 \qquad \lambda=1+u^2.                                    \tag{2}
\]

These transitions are \(C^{1,1}\) in \(\lambda\). The height change is nonpositive. Indeed the height derivative at fixed y with respect to \(\lambda\) equals \(-D/\cos\alpha\), where

\[
 D=t\sin\alpha+\cos\alpha-1,\qquad
 0\le D\le\sqrt{1+t^2}-1\le t^2/2 .
\]

Wherever there is a change, \(qtu^2\le 2tu\le A'-|x|\). The numerical bounds below ensure \(qtU^2<2q^2 cS\). Thus the entire newly required outer plane belongs to the actual face just proved, before reaching the hard mouth. The changed region stays below the physical turn diagonal, since
\(|x|+|y|\le A'+B'+h<2a_0+h\)
there. Low plates have normals with negative vertical component, while the replaced graph originally has positive upward component. This leaves the full registered belt and an extension untouched. At \(t=0\), (1) is flat and the change is zero. The heights and first derivatives of the changes tend uniformly to zero there.

### Curvature control on this whole change

Use either sign of y by reflection. Put \(W=(1+D^2\lambda'^2)^{1/2}\). The graph has gradient
\((-D\lambda'/\cos\alpha,-\tan\alpha)\).
Its negative Hessian is the sum of

\[
 \frac{(\lambda'(t-\sin\alpha),1)^{\otimes2}}
      {\lambda\cos^3\alpha},
 \qquad
 \frac{D\lambda''}{\cos\alpha}\,e_x^{\otimes2}.
\]

In the first-form normalization the corresponding two rank-one curvature terms have traces

\[
 T_1=\frac{1+\lambda'^2(t^2-2D)}{\lambda W^3},
 \qquad T_2=\frac{D\lambda''}{W^3}.
\]

The determinant of their sum is \(D\lambda''/(\lambda W^4)\). These follow by using the inverse of the graph metric and
\((t-\sin\alpha)^2+(1-\cos\alpha)^2=t^2-2D\).

We have \(|u'|\le1/(2t)\), \(t^2\lambda'^2\le u^2\), hence \(0\le T_1\le1\). If \(\lambda''\le0\), then \(\lambda''\ge-2/t^2\) by (2), so \(-1\le T_2\le0\), which suffices by the opposite signs.

When \(\lambda''>0\) we have \(\lambda''\le2u'^2\) and \(T_2\le1/4\). To show the top eigenvalue is at most one it remains to check the determinant of identity minus the form. After multiplication by \(\lambda W^3\) this is

\[
 \lambda W^3-1-\lambda'^2(t^2-2D)-D\lambda''(\lambda-1/W).
\]

Here \(\lambda-1/W\le u^2+D^2\lambda'^2/2\le(9/8)u^2\). Thus the determinant is nonnegative by
\(2\lambda'^2=8u^2u'^2\ge\lambda''(\lambda-1/W)\)
and \(t^2\lambda'^2\le\lambda-1\). This proves the two-sided unit curvature bound, including approaching the ends of the changing-radius interval.

### Support

The outward support on (1) is

\[
 \frac{1+C'\cos\alpha+B'\sin\alpha-u^2D+xD\lambda'}{W}.
\]

Since \(B\ge Ct\), the middle two positive terms sum to at least \(C+(B-Ct)\sin\alpha\). Use \(\sin\alpha\ge D/t\), \(x\lambda'\ge-|x|u/t\) and \(|x|\le A-2tu\). With \(L=1/(1+\sqrt{1+t^2})\), the sufficient support inequality is

\[
 (1+q)E\ge L[U(A-tU)-B+Ct]+\tfrac12 L^2tU^2.           \tag{3}
\]

Indeed \(u(A-tu)\) increases up to U because \(A>2tU\), and \(0\le D\le Lt^2\). The worst loss including \(W-1\le D^2U^2/(2t^2)\) occurs at an endpoint of this interval for D by convexity. The zero endpoint requires only \(C\ge0\). Thus (3) gives support at least one.

## A radial addition with variable height and area

Use the central portion \(|x|\le X_0\) of (2). There the upper foundation height \(g(y)\) is independent of x. Its circular portion has constant radius \(\rho=1+U^2\) and starts at \(y_0=B'-tU^2\). Include the horizontal and outer planar portions in g. In the unmodified phases we use just a horizontal disk.

Write r for horizontal radius, p for a small constant platform radius, \(R_i,R_o\) for two positive turn radii, and \(S_*\) for an adjustable slope parameter in \([0,1]\). Set \(\Theta=\arcsin S_*\). On the disk of radius \(R=p+(R_i+R_o)S_*\) raise the graph by a radial height f. It is zero outside, constant on \(r\le p\), and for \(s=\sin\psi\), \(0\le\psi\le\Theta\), the two arcs are

\[
 \begin{array}{lll}
 r=p+R_i s,& f=(R_i+R_o)(1-\cos\Theta)-R_i(1-\cos\psi)
   &\text{inner},\\
 r=R-R_o s,& f=R_o(1-\cos\psi)&\text{outer}.
 \end{array}                                               \tag{4}
\]

They have the same slope \(-\tan\psi\) at equal s. Once \(\Theta=\pi/2\) we may raise the inner part further by an arbitrary amount b and insert the vertical cylindrical strip \(r=p+R_i\) of height b. Its two endpoint heights include the y dependence of g. The normals agree along both joins. The construction is \(C^{1,1}\), including the vertical cases by using the arc parameter and azimuth instead of the graph variable.

We check that the entire allowed footprint is inside \(|x|<X_0\), and its y radius stays below \(B+h+2q^2cS\). Where the sloping plane is needed, \(|x|+|y|\le\sqrt2 R\) is below \(A'+B'+h\). Thus the physical face described above supplies the entire footprint. For \(U=0\) the allowed disk fits directly inside the horizontal rectangle.

In the nonflat phases \(C\ge |g'|\) over the footprint. The checks use either \(qE\ge1\), which gives \(C\ge h/q\), or \(R-B+tU^2\le \rho C/\sqrt{1+C^2}\) from the arc equation. The foundation is concave and \(g(0)=1+C'\). Hence
\(g-yg'\ge1+C\).
Since \(r\ge R_i s\), we have \(r|f'|\ge\sqrt{1+f'^2}-1\).
Together these give outward support at least one for the sum graph by
\(\sqrt{1+|\nabla g+\nabla f|^2}\le\sqrt{1+f'^2}+|g'|\).
On the vertical cylinder the support is \(p+R_i>1\).

### Principal curvature test for the sum graph

By reflection take \(u=|y|/r,\ v=\sqrt{1-u^2}\). Put
\(s=\sin\psi,\ c_*=\cos\psi\)
and
\[
 m=\min(h,\max(0,(ru-y_0)/\rho)),\quad
 P=m/\sqrt{1-m^2},\quad
 W_*=\sqrt{1+2s c_*uP+c_*^2P^2}.
\]

In radial and azimuthal horizontal directions multiply the first basis vector by \(c_*\), and write \(j=(c_*u,v)\). In this basis the first form and the upward-normal second form are

\[
 G=I+sP(e_1 j^T+j e_1^T)+P^2 jj^T,
\]
\[
 W_*\,II=\operatorname{diag}(a,-s/r)-d\,jj^T,
 \qquad
 a=\begin{cases}-1/R_i&\text{inner},\\1/R_o&\text{outer}.\end{cases}
\]

Here \(d=c_*(1+P^2)^{3/2}/\rho\) in the circular portion of the foundation and zero in the planar portions. These formulas have regular one-sided limits at the vertical tangencies. On any cylindrical strip the two curvature magnitudes are zero and \(1/(p+R_i)\).

For \(K_*=1.002\) the checks prove
\(K_*W_*G\pm W_* II\) positive definite. They use the following determinant for \(Y=K_* W_* sP\):

\[
 \det[\operatorname{diag}(b_1,b_2)+Y(e_1 j^T+j e_1^T)+Xjj^T]
 =b_1b_2+b_2(2Yc_*u+Xc_*^2u^2)+b_1 Xv^2-Y^2v^2 .       \tag{5}
\]

On the inner arc it suffices to use the negative lower bound with both diagonal entries of \(W_*II\) replaced by \(-1/R_i\), since \(s/r\le1/R_i\). On the outer arc use the displayed diagonal entries for a lower bound, and replace the angular entry and d by zero for an upper bound. In the lower bound one may increase d to its circular value whenever a box meets that portion. Before adding the terms containing j, both diagonal entries in the test matrices are positive. The quadratic form remains positive on a direction perpendicular to j, so positivity of (5) suffices. 

## Controlling the exact area

Before (1), convex monotonicity of surface area applied to the Hausdorff enclosure of R1861 gives bounds on the actual area of \(\partial(K+\overline B_1)\). Explicitly use

\[
 S_P+2M_P(1\pm.0004)+4\pi(1\pm.0004)^2,
\]

with the polytope coefficients of R1861. Monotonicity also follows by averaging the areas of orthogonal projections of convex bodies.

At fixed x, (1) replaces a circular arc of radius one by radius \(\lambda\), shortening the two planar pieces by \(t(\lambda-1)\) each. Summing over positive and negative y and both poles, the change ignoring x derivatives is
\[
 -4(2t-\theta)\int_{\mathbb R}u^2\,dx .
\]

The x derivative adds the nonnegative amount
\[
 4\int_{\mathbb R}\lambda\int_0^\theta
     [\sqrt{1+D^2\lambda'^2}-1]\,d\alpha\,dx .
\]

The upper bound on this amount is \(2J\int\lambda\lambda'^2dx\), where
\(J=\int_0^\theta D^2d\alpha=(3+t^2)\theta/2-3t\).
For the lower bound multiply this by
\(2/(1+\sqrt{1+U^2 t^2/4})\).
Both one-dimensional polynomial integrals in x follow directly from (2). The verification works with \(J/t\) and \(t\int\lambda\lambda'^2dx\), using \(0\le J/t\le t^4/2\) near the flat end.

The two radial additions (4) increase total area continuously and strictly with \(S_*\), and subsequently with the cylindrical height b. Indeed at each r the inward slope magnitude increases up to its inner-arc value and the foundation has nonnegative inward slope component. A lower bound on the gain is exactly the gain over two flat disks,

\[
 4\pi[(p R_i+R R_o)(\Theta-\sin\Theta)
       +(R_i^2-R_o^2)(1-\cos\Theta)^2/2+(p+R_i)b].        \tag{6}
\]

For the inequality compare \(\sqrt{1+f'^2+P^2+2|f'|Pu}\) with
\(\sqrt{1+f'^2}+\sqrt{1+P^2}-1\).
After squaring, it is enough that
\(P/(1+\sqrt{1+P^2})\le u\),
which follows from \(m\le (R-y_0)_+ u/\rho\) and \(R\le\rho+y_0\) when the nonflat foundation is used. The flat cases have \(P=0\). Formula (6) follows by integrating the circular arclengths with weight \(2\pi r\) and subtracting the two projected areas.


## Choosing and verifying the physical dimensions

The following phase functions are fixed. Write \([x]_0^1=\max(0,\min(1,x))\) and adopt the positive constant branch in the minimum when \(t=0\).

Use \(p=.004\), total area target 206.400 and
\[
 \begin{split}
 a_1&=[(q-.575)/.065]_0^1,\qquad
 a_2=[(q-.640)/.030]_0^1,\\
 R_i&=1.005+.360a_1,\qquad R_o=1.005+.029a_1,\\
 U^2&=a_2^2\min(3.2,\ \max(0,2qcS/t-.022)).
 \end{split}
\]
The maximum full footprint \(p+R_i+R_o\) is 2.403.

For each closed q interval the bounds for the convex and transverse area above give the base before raising the central tower. Its upper bound stays below the target by more than .005. Use its lower bound to find an *upper* sufficient tower gain, taking the target plus .010 for strict margin. If the full arcs do not suffice, take \(S_*=1\) and use the required extra shaft length from (6). Otherwise bisect the slope parameter outwards, retaining an upper endpoint whose lower bound on (6) still meets this amount. All intermediate shapes then fit within these maxima.

The proof uses
\[
 \int_0^\infty u^2\,dx=U^2\big[X_0+
 tU\{\tfrac12(1-\tfrac1{12}+\tfrac1{320})+
 \tfrac23(7/8)^3\}\big],
\]
\[
 t\int_0^\infty\lambda\lambda'^2\,dx
 = U^3\left[\tfrac12(I_2+U^2 I_4)
       +2\{(7/8)^3/3+U^2(7/8)^5/5\}\right],
 \quad I_j=\int_0^1 v^2(1-v^2/8)^j\,dv.
\]
These expressions follow by substituting each part of (2).

For the second check, the shape inequalities cover the entire crown and outer turn through vertical slope. On the inner arc \(r=p+R_i s\). On the outer arc, permitting every slope amplitude up to the upper bound \(\bar s\), use
\[
 r=p+R_i s+(R_i+R_o)(\bar s-s)v_0,\qquad 0\le v_0\le1 .
\]
Thus the determinant checks include all phases and all smaller towers, with unknown area corrections allowed. The enlarged start enclosure is \(B-tU^2+[0,.0003]\). Boxes on entirely horizontal portions need only the direct curvature bounds \(1/R_i,1/R_o\). Where the test straddles a circular-to-planar transition the semidefinite comparison uses the larger possible circular contribution for the negative-curvature side and zero for the other side.

The final native record has 2,053 q intervals after subdivision and 7,822 shape test calls. There were zero unresolved shape boxes. The least certified lower bounds for the tested determinants were \(953939\cdot10^{-11}\) on the crown and \(848284\cdot10^{-11}\) on the outer part. The following lower bounds use the integer results with downward rounding.

| quantity | strict lower bound |
|---|---:|
| target minus upper base area minus .005 | .0750 |
| \(X_0-R-.001\) | .1687 |
| unmodified phases, \(B-R-.004\) | .3622 |
| \(B-tU^2-p-.002\) | .0762 |
| \(B-Ct\) | .1878 |
| \(A' -2.440\) | .1990 |
| active phases, residual of (3) | .3541 |
| active phases, \(A-2tU\) | 2.2278 |
| active phases, \(2q^2 cS-qtU^2-.0001\) | .0034 |
| active phases, \(\rho+B-tU^2-R\) | 1.2522 |
| active phases, maximum of the two sufficient foundation-slope margins | .6124 |

For the last row these margins are \(qE-1\) and
\(\rho C/\sqrt{1+C^2}-R+B-tU^2\). The active intervals are all within \(q>.639\), where the explicit central profile is available.

There is one important detail about the raw verdict. It reads `BOUND_OK 0` because the auxiliary `cap_length` check asked for an additional .001 after subtracting R from the available y length. Its returned lower bound is \(-10954809\cdot10^{-11}\). The actual clearance is therefore already positive by more than .0008904. The full requested reserve also follows analytically. With \(\beta=S-.0001\),
\[
 hcS=(\beta+.0001)\cot\beta\le\pi/4+.0001<1
\]
by monotonicity on \([\pi/4,\pi/2]\). Therefore
\[
 B+h+2q^2 c S-R
 =d/2-q w_*+h(1-hcS)-R\ge2.4095-2.403=.0065.
\]
This resolves the sole interval overestimate against an extra margin. No geometric inequality was discarded, and the recorded automatic verdict remains unchanged.

At \(q=.7\) the separate point enclosure puts the ideal parallel diameter between 9.952440 and 9.952444, the modified base area between 202.7806 and 202.8743 and the upper sufficient radius below 1.889 with no vertical strip. At \(q=1\) the corresponding diameter lies in \([10.898939,10.898940]\) and the upper sufficient strip has height below .294. On all intervals the computed volume lower bound exceeds 127.90 and the upper bound is below 225.32. In particular the final smoothly adjusted volumes can be kept in \([127,226]\).

The check uses outward fixed-point enclosures at scale \(10^{11}\), signed 128-bit intermediates, integer checks for square roots, \(3.14159265358<\pi<3.14159265359\) and inverse cosine by bisection with alternating degree 22 and 24 cosine bounds.

## From the rounded body to smooth common-area embeddings

For the regularity argument first work with the joined \(C^{1,1}\) surfaces. The original convex unit parallel boundary is \(C^{1,1}\), and the changed graph and cylinder pieces agree to first order at all their joins. They are continuous in time in the spatial \(C^1\) topology, including when a vertical generator appears. In arc coordinates the tangents and normals agree across that event, and the new strip shrinks to zero length there. At the flat end the support formula and slope bounds in (1)-(2) give uniform convergence of the changed gradients to zero. The patched surface is an immersion of a sphere. Its positive support makes the radial projection a local diffeomorphism, hence a diffeomorphism by compactness and simple connectedness of the direction sphere. 

For an active polar disk use the flat central platform on the upper tower and its J image. In fixed horizontal coordinates put

\[
 \kappa=.0002,\quad a=.01(1+\tau),\quad b=-\kappa/a,\qquad
 I_d(x)=\int_0^x\sqrt{1-(\kappa+d^2)u^2}\,du.
\]

Relative to the platform centre the disk is

\[
 (I_a(x),I_b(y),(a x^2+b y^2)/2),\qquad
 x^2+y^2\le .0015^2 .
\]

This has the fixed Cartesian first form
\(dx^2+dy^2-\kappa(x\,dx+y\,dy)^2\)
and strictly negative Gaussian curvature, with varying centre principal curvatures. The patch has a fixed open extension. Use its physical graph and a radial cutoff equal to one up to .0016 and zero from .0036, with first derivative below 1000 and second derivative below \(1.7\cdot10^6\) in magnitude. Such a smooth cutoff follows by a small mollification of the corresponding quintic transition on a slightly shorter interval. The uncut graph has height below \(1.4\cdot10^{-7}\), gradient norm below .000074 and Hessian norm below .021. Thus the changed patch has gradient below .0003 and Hessian norm below .42 by the product rule, with support above .999. The combined area increase on both platforms is below .00001. It is independent of the tower height.

For each phase choose the parameter \(S_*\), followed if needed by b in (4), to give the target total area exactly. The small platform correction is included. The strict bracketing and monotonicity give a continuous choice over the full interval. The chosen slope parameter stays positive. The two halves have identical areas by J.

The radial functions of this compact family have uniformly bounded spatial second derivatives almost everywhere. One can see this directly from the radial graph formulas for the metric and second form on the unit sphere with metric \(\sigma\). For radial function R and positive sphere curvature convention they are

\[
 G_R=R^2\sigma+dR\otimes dR,\qquad
 H_R=\frac{R^2\sigma+2dR\otimes dR-R\nabla^2R}
                 {\sqrt{R^2+|dR|^2}}.
\]

The support lower bound and the bounded radii give a uniform first-derivative bound, and the a.e. form bounds then control the Hessians. Here the unchanged convex parallel boundary has principal curvatures between zero and one a.e. by its supporting planes and unit interior balls. The finitely many joins add no distributional derivative mass to the Hessian since the gradients agree.

Average the radial functions by smooth rotation kernels shrinking to the identity. The \(C^1\) convergence is uniform. The second form depends affinely on the Hessian once R and its gradient are fixed. In the rotated inequalities
\(-1.002G_R\le H_R\le1.002G_R\),
freezing these lower-order coefficients at the evaluation point therefore changes the bound by \(o(1)\) uniformly. Smooth cutoffs retain the true belt, its small open extension and the exact polar disks. On their transitions spatial derivatives converge through order two because they lie strictly in regions already smooth there. Use J-invariant cutoffs and zonal averaging, also preserving both vertical mirrors.

Restore the common area exactly after smoothing. On the retained extension of a turn choose a fixed nonnegative nonzero normal test function supported in \(|u|<.01,\ w+.001<Y<w+.002\), where u is the R1777 profile coordinate. Include the reflected and J copies. These small pieces have principal curvature magnitudes one and zero, with the positive sphere sign for the nonzero curvature. The derivative of area under the outward test displacement is the integral of the test function times their sum. It is uniformly positive, since the plane coordinate change has nonvanishing Jacobian throughout. For sufficiently small smoothing the exact area is restored by a unique small continuous scalar, as small in spatial \(C^2\) effect as desired. The hard collars are unchanged.

In particular we may require support above .998 and all principal curvature magnitudes below 1.003 on the final surfaces. The signed-offset radial argument of R1861 then gives a full normal product through .996. Each offset has positive differential factors and positive radial support. Its radial projection is a diffeomorphism. The radii on each fixed ray increase strictly with the offset. This proves the whole-surface reach bound, including arbitrary pairs across different patches.

### A fixed material area form

Register the belt and disk directions as in R1781. For merely continuous heights, use short time intervals on which the exact directional change of each enlarged hard piece is \(C^1\) close to the identity. Interpolate to the identity by cutoffs in the starting directions and normalize to the sphere. The resulting maps are local diffeomorphisms of degree one. Compose the finitely many maps, preserving J.

Each complementary material annulus now has the same area for every time by the exact total, J symmetry and the common metrics of the protected pieces. The area forms already agree on the end collars. For completeness write their difference from time zero in fixed cylinder coordinates as \(f(s,\phi)\,ds\wedge d\phi\). Put \(F(\phi)=\int f(s,\phi)\,ds\), take a periodic primitive G of F by the zero total and a smooth interior cutoff \(\chi(s)\) of integral one. A compactly supported primitive of the two-form difference is

\[
 \left(\int_0^s(f(v,\phi)-\chi(v)F(\phi))\,dv\right)d\phi
    -\chi(s)G(\phi)\,ds .
\]

Contract the convex interpolation of the area forms with the vector field giving minus this primitive. Its flow pulls the new area form back to the initial one by differentiation. It fixes the collars and depends continuously on the phase in all required spatial norms.

## Actual diameter and volume controls

The outer estimate for the original convex parallel body is \(D(P)+2+.0008\) by R1861. Changing the graph radius in (1) only moves the upper graph downwards and the lower one upwards. At the initial time the added parts of (4) have radii bounded by

\[
 M_*=\sqrt{R^2+(C+1.001+(R_i+R_o)(1-\cos\Theta)+b)^2}.
\]

The opposite unmodified parts have radii at most \(\sqrt{A^2+B^2+C^2}+1.002\). The initial phase box gives \(M_*<3.644\), \(D(P)+2<9.955\) and a mixed-pair sum below 8.79 by these bounds. The lowering stays within the original solid since both upper profiles remain above the high rim plane at the end of the changed region. The arbitrarily small smoothing and final area correction preserve the strict margins.

There is also a useful lower bound from actual balls. For every ideal vertex there is a true hard unit inward centre within .005. Indeed the proof of R1861 uses the enlarged endpoints, and decreasing \(|Y|\) by .003 at fixed end of the turn costs at most \(.003/c\). Passing to a .995 interior ball costs a further .005 in its centre. Opposite extremal points of two such balls show
\(D_{\rm actual}>D(P)+1.97\)
at every phase. This uses the closed-body reach just proved. The true initial diameter exceeds 9.8, and the terminal one exceeds 10.8. These diameters alone give image discrepancy greater than .4 under every rigid motion and reflection. The half distance change of the two R1777 labels exceeds
\(.277+1.7(1.015)=2.0025\).
It is independent of d and remains a full Euclidean material witness.

The initial area ceiling \(428\pi(D_0/10)^2/3\) exceeds 430. For volume start with
\(V_P+S_P+M_P+4\pi/3\)
and allow the convex enclosure error bounded by .001 times the original ideal parallel area. The change from (1) subtracts exactly
\[
 4(t-\theta/2)\int_{\mathbb R}(\lambda^2-1)\,dx .
\]
This is the difference of the two circular corner cuts at fixed x, using the same extended tangent lines. The two towers add
\[
 \begin{split}
 2\pi\big[&(R_i p^2+R_o R^2)(1-\cos\Theta)\\
  &+(R_i^2p-R_o^2R)(\Theta-\sin\Theta\cos\Theta)\\
  &+(R_i^3+R_o^3)(2/3-\cos\Theta+\cos^3\Theta/3)
       +(p+R_i)^2 b\big].
 \end{split}
\]
Integration by parts gives this from \(2\pi\int r^2|f'(r)|\,dr\) and the cylindrical increment. It is independent of the foundation. The verification bounds the subtracted integral by \(2A(\rho^2-1)\), and the positive contribution by the largest permitted tower. The small polar changes, smoothing and final area correction can all be included within the quoted convex error allowance.


## A remaining obstruction even with this determinant

The initial upper xz mirror from \((d,w)\) to \((3d,w)\) is geodesic since its normal is in that plane. At \(q=.7\) its foundation has slope magnitude at most \(h/q\), and each end has horizontal radius below 3.02 by R1869. The tower adds at most its rise per side by the triangle inequality. This rise is below 2, the central graph adds less than .001, and the symmetric smoothing errors can be arbitrarily small in \(C^1\). Thus the length is below \(2(3.02/.7+2)+.01<12.7\). For the same terminal belt the geodesic would require length above 15 by R1869. This prevents a full common metric.

## Native record

The exploratory run covered 401 phases, two constant-radius choices, five schedules and 24 separate radius probes. We selected the .640 to .670 change and raised the trial area from 206.2978144 to 206.400 for the strict check.

Sizing used c4ff5b55cb92674a462c545060ef19143b25d103, run 48755724831, job 149882539723, artifact 16508000128 (528,645 bytes, SHA256 64e60ccaee713bcc04bf8e1646da0bc8144f9b9cc8f383c6396b6e4f7be90303).

The interval check used 88df7c09d82e3ac900cba7fda2598001b1125c7e, run 48756322392, job 149884579339, artifact 16505982106 (12,705 bytes, SHA256 bc589642b83aa1cb12245aed8e097dd10a96f950cea62e9fd3abe08c2a768832). The unchanged tower_certificate.json including the extra margin has SHA256 85d7f5f24c020930e4e30a41cc00a27962b4ec47614bcb8b528f9e7815f575dd. Both pulls checked the three governing READMEs, most recently at 2026-12-11T09:40:41Z on b9c3931fb346779b09cf6115c9e4d99889a3db72.

Both exact source literals are recoverable from these triggers with scripts/r1813/restore_cpp_workflow_sources.py, using notes/r1865-native-110.json and notes/r1865-native-111.json respectively.
