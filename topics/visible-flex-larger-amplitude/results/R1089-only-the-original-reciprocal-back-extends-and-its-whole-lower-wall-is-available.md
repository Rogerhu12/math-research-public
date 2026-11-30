# R1089. The isometric reciprocal lower disk of R1088 has only its original shape in an exact extension; the whole original lower wall remains available

We keep the single material sphere and initial metric \(g_*=F_1^*e\) of R1088, including its marked back. In this result the back itself is prescribed to have reciprocal parameter \(\mu>0\). A common, freely chosen rigid motion of the entire back is allowed at every phase. On its unmarked part the prescribed map, before that rigid motion, is
\[
 (x,y)\longmapsto
       (f_\mu(x),h_\mu(y),\mu P(x)+P(y)/\mu-3.52).
\]
Here \(f_\mu'=\sqrt{1+(1-\mu^2)p^2},\
h_\mu'=\sqrt{1+(1-\mu^{-2})p^2}\) are both strictly positive on the disk, \(p=P'\), and the constants and the full marked disk are exactly those of R1088. An isometric \(C^2\) extension of the back into the entire original return forces \(\mu=1\). This is a constraint on the shape of this particular prescribed disk; the extension away from it can be an arbitrary spatial \(C^2\) immersion. No time derivative, symmetry of that immersion, thickness bound or choice of its other boundary is assumed. The original lower half of the entire closed wall, moving by the same rigid motion as this back, gives a genuine all-phase exact choice when \(\mu=1\). We also determine the direction and the finite optical width of its remaining negative-curvature shoulder.

## The real lower side in its original material coordinates

Consider the side with positive \(x\) support and take any open interval compactly inside \(1.25<y<2.01\) on which \(p'(y)>0\). We can and do use a positive even smoothing kernel on the interior of the .02 support in the R1088 definition of \(J(p)\), so every such \(y\) works. Write \(B=5.95,\ \delta=.01,\ r=1.75,\ z_c=-1.76\). On that side the original convex seed's lower rim and parallel boundary have the parametrization
\[
 z_s(\xi)=z_c-\delta\sqrt{1-[(\xi-B)/\delta]^6},\qquad
 x=\xi+\frac{r z_s'(\xi)}{\sqrt{1+z_s'(\xi)^2}},\qquad
 z_b=z_s(\xi)-\frac{r}{\sqrt{1+z_s'(\xi)^2}},
 \quad B<\xi<B+\delta .
\]
The original \(y\) is the actual horizontal coordinate also after taking the parallel. No diagonal seed constraint is active: even at the largest \(\xi\) the sum with \(y\) is at most \(5.96+2.01<\sqrt2 B\). Moving to the outer parallel does not switch the supporting point of the convex seed. In particular these formulas describe the given physical material all the way from the lower flat octagon to the equatorial vertical tangent. The true derivative \(dx/d\xi=1+r z_s''/(1+z_s'^2)^{3/2}>0\) and \(dz_b/dx=z_s'\). On subtracting an irrelevant positional constant, the actual original face is the graph
\[
 (x,y,W(x)+P(y)),\qquad W=P(x)+z_b(x),\qquad
  W'=k+z_s',\quad k=.28 .
\]
On \(x\le B\) near the seam \(z_b=-3.52\) is constant and \(P'=k\). On the advancing side \(W'\) increases strictly from \(k\) to \(+\infty\) as \(x\uparrow B+\delta+r\). Moreover \(W''=(x-B)^4 c(x)\), where \(c\) is smooth one-sided and positive at the seam. Indeed \(z_s+\!3.52-r\) differs from a constant by a positive multiple of \((\xi-B)^6+O((\xi-B)^{12})\), and \(x-B=\xi-B+O((\xi-B)^5)\). The inverse near the seam is smooth on this side. Thus
\[
 g_*=dx^2+dy^2+(W'(x)dx+p(y)dy)^2,\qquad
 K=\frac{W''(x)p'(y)}{[1+W'(x)^2+p(y)^2]^2}.
                                                               \tag{1}
\]
In particular the open lower side has strictly positive intrinsic curvature. The incoming side is a developable cylindrical sheet, with nonzero second fundamental form on the seam tangent \(\partial_y\).

For \(\mu>1\), the marked disk admits an explicit continuation into the part of (1) where \(W'<(\mu^2-1)^{-1/2}\). Up to the actual back pose and a constant translation, it is
\[
       X_{\rm can}=(J_\mu(x),h_\mu(y),\mu W(x)+P(y)/\mu),\qquad
       J_\mu'=\sqrt{1-(\mu^2-1)W'^2}.                            \tag{2}
\]
Choose the integration and vertical constants to match the disk on \(x\le B\). Direct differentiation gives all three entries of (1), including the mixed coefficient \(W' p\). The strict positivity of \(f_\mu'\) on the back gives \(k<(\mu^2-1)^{-1/2}\), so (2) starts on a real collar. Its normal curvature in the nonflat \(\partial_y\) direction is nonzero on the initial seam. For example, the determinant of the three vectors \(X_x,X_y,X_{yy}\) is \(J_\mu'p'/(\mu h_\mu')\) there. The same expression is positive on the whole domain of (2), with the chosen coordinate orientation.

## Why competing \(C^2\) continuations agree at the fourth-order parabolic edge

The common flat side here need not be represented by a warped metric of one variable. Its developed coordinates are explicit:
\[
 U=\sqrt{1+k^2}\,x+\frac{k P(y)}{\sqrt{1+k^2}},\qquad
 V=\int^y\sqrt{1+\frac{p(v)^2}{1+k^2}}\;dv .
\]
They give (1) as \(dU^2+dV^2\) on the back face. The seam \(x=B\) is usually a curved line in this developed plane. The actual advancing metric and this flat extension have the same connection on it since \(W'(B)=k,\ W''(B)=0\). Both physical immersions agree on the flat side, giving their same two-jets by continuity. We give the details needed to apply the one-sided estimate of R944, 'A weakly hyperbolic return transmits the actual upper crest of R940 to an incompatible elliptic outer shoulder', Git aed36261d551ab6f5dbff3af8dda0b464e90ba5a. Only its elliptic energy estimate is used.

Choose a constant unit vector \(E\) in the developed plane sufficiently close to the seam tangent for its normal curvature to remain nonzero, but transverse to that seam near the base point. Launch true unit geodesics in direction \(E\) from the seam, with their arclength origin set by their actual developed \(E\)-coordinate; use the perpendicular developed coordinate \(w\) to distinguish them. A smooth one-sided extension of the known advancing metric defines this construction. At the seam the two chart columns are \(E,E^\perp\), as is seen by differentiating the starting points with their arclength offsets. The common connection there gives \(D_w\partial_v=0\) there. The first variation formula gives \(g_{vw}=0,\ g_{vv}=1\) along these true geodesics, so \(g=dv^2+H(v,w)^2dw^2\). With \(\rho=x-B\) in the old material coordinates, \(H=1,\ H_v=0\) on the seam. The exact Jacobi equation \(H_{vv}=-KH\), \(K=\rho^4 k_0,\ k_0>0\) smooth, and transversality now give \(H-1=O(\rho^6)\), first derivatives \(O(\rho^5)\) and second derivatives \(O(\rho^4)\). To obtain the differentiated bounds integrate from the smooth lower limit \(v_0(w)\), with \(\rho\) a positive smooth multiple of \(v-v_0(w)\). This step does not assume that the original Cartesian expression for the metric itself was \(O(\rho^6)\) close in the undeveloped coordinates.

For a fixed spatial unit vector \(e\) close to the common normal use the height \(z=e\cdot X\). Its Hessian is \((e\cdot N)II\) covariantly, and \(z_{vv}\ne0\) by the choice of \(E\). The \(C^2\) Gauss identity gives the height Darboux equation
\(\det \nabla_g^2z=KH^2(1-|dz|_g^2)\). Use \(p_1=z_v,\ w\) and \(Z=z-p_1v\), so \(v=-Z_{p_1},\ z_w=Z_w\). The known and competing \(C^2\) maps have a \(C^2\) partially transformed height and the same seam in these coordinates: the derivative of \(p_1\) along that seam is nonzero since \(D_{\partial_{\rm seam}}E=0\) and \(II(E,\partial_{\rm seam})\ne0\). Write its smooth graph \(w=g(p_1)\); use \(t=\pm(w-g(p_1)),\ X=p_1-p_{1,0}\). Orient \(t>0\) toward the advancing side. The material \(\rho\) in the competing chart is \(C^1,\ \rho\asymp t,\ t\rho_t/\rho=1+o(1)\), locally uniformly. No bound on a third derivative of the competing immersion is required.

Before straightening the common seam the transformed equation is
\[
 Z_{ww}+2c_1 Z_{wp_1}+(c_1^2+q)Z_{p_1p_1}=b_1,\qquad
 c_1=(H_v/H)Z_w,\quad b_1=(H_w/H)Z_w-HH_v p_1,
 \quad q=KH^2(1-p_1^2-Z_w^2/H^2).
\]
Here \(H,K\) are evaluated at \((-Z_{p_1},w)\), and \(q=\rho^4 a\) with \(a>0\) of class \(C^1\) with bounded first derivatives. Subtract the smooth known equation from the competitor, using the latter's leading coefficients, and straighten the seam. After the coefficient of the \(tt\) derivative is normalized to one, their difference \(V_0\) solves
\[
 (V_0)_{tt}+2B_1(V_0)_{tX}+C_1(V_0)_{XX}
                          =l_1(V_0)_t+l_2(V_0)_X ,
\]
where \(B_1=O(t^4),\ \nabla B_1=O(t^3),\ C_1\asymp t^4,\
\nabla C_1=O(t^3),\ t(C_1)_t/C_1=4+o(1),\
l_1=O(1),\ l_2=O(t^3)\). Indeed \(c_1,b_1\) have variation \(O(t^4)\) in their material first argument and \(q\) has variation \(O(t^3)\) there on the segment of the two first jets. Their variations in \(Z_w\) are respectively \(O(t^5)\) or better and \(O(t^4)\). The straightening is a fixed smooth change with nonzero normal derivative. These are precisely the coefficient bounds in R944, with actual exponent 4. In particular they include the tangential drift estimate.

For specificity, in divergence form with \(A=\left(\begin{smallmatrix}1&B_1\\ B_1&C_1\end{smallmatrix}\right)\), the drift bounds stay \(O(1),O(t^3)\). For the conjugating weight \(\phi=t-t^2+\eta X^2,\ 0<\eta<1\), write \(L=A\nabla\phi,\ M=\nabla\phi\cdot L\). The twice-integrated cross term of R944(3) has gradient matrix
\((\operatorname{div}L)A+(L\cdot\nabla)A-A(DL)^T-(DL)A\)
with entries \(2+O(t^3),O(t^3),(1+O(t))\partial_t C_1+O(t^4)\) respectively. The last is \(\ge c t^3\); the square of the mixed coefficient divided by \(t^3\) tends to zero. Also \(-\operatorname{div}(ML)=6+O(t)\). Thus for large conjugation parameter \(\tau\) it controls \(\tau\int(|g_t|^2+t^3|g_X|^2)+\tau^3\int g^2\) for the conjugated cutoff difference \(g\). Both the divergence correction and the displayed drifts are absorbed, in particular because \(O(t^3)^2=O(t^6)\). Zero data and gradient remove the base boundary terms. Localizing on a smaller patch with the weight strictly lower than on the support of the cutoff derivatives and sending \(\tau\to\infty\) proves the height difference zero on a nonempty one-sided open set. This is the actual \(C^1\)-coefficient estimate, not strict ellipticity at a parabolic point or analyticity of a competing immersion. Repeat for three independent \(e\)'s sufficiently close to the common normal and shrink the common patch, yielding equality of spatial positions there.

## End of the real branch and the positive choice of the back

In the connected open rectangle \(B<x<x_*,\ 1.25<y<2.01\), where \(W'(x_*)=(\mu^2-1)^{-1/2}\), (1) has strictly positive \(K\) and (2) is a smooth immersion. Open-set uniqueness there for two \(C^2\) isometries of the same smooth fixed metric with matching second-form sign is the interior result of R848. To apply locally take a spatial height near the common normal, two positive definite height Hessians at an open agreement boundary, and the two-dimensional uniformly elliptic difference equation on that interior patch. The common sign persists up to every new agreement point. This gives equality on the connected rectangle. None of its compact interior neighborhoods includes the parabolic seam. But
\[
 J_\mu''(x)=-\frac{(\mu^2-1)W'W''}{\sqrt{1-(\mu^2-1)W'^2}}
                        \ \longrightarrow\ -\infty,\qquad x\uparrow x_* .
\]
Here \(W'(x_*)>0,\ W''(x_*)>0\), both finite, and \(x_*\) lies strictly before the real vertical tangent. These are regular initial material coordinates through \(x_*\). The spatial second derivative diverges in norm even after any single rigid motion of the back, contradicting a \(C^2\) extension. Interchange \(x,y\) and replace \(\mu\) by \(1/\mu\) to obtain the same contradiction for \(0<\mu<1\) on the true positive \(y\) side. Static floor marks do not enter either rectangle.

At \(\mu=1\) extend the moving back by sending **every label of the entire original lower half** (through the true pre-shear equator, including all eight side sectors and joins) by the actual chosen rigid motion. This is a joint \(C^2\) realization of all three coefficients with the true closed angular period and the entire equatorial two-jet. Phase dependence is strong \(C^2\) whenever the rigid pose is continuous. The full moving upper disk of R1088 is compatible with the same original \(g_*\) on its own distinct material disk. One may select a vertical back translation depending on phase without changing any of these exact identities. This leaves a genuine annular upper-wall problem between known marked maps; the whole-image tube of the new completed shell must be computed after such a closure.

The character of this remaining problem can be read off from the same exact physical side. In the upper open \(x\)-face strip replace \(z_s\) in the parallel graph by the upper seed \(z_c+\delta\sqrt{1-[(\xi-B)/\delta]^6}\), with the upper instead of the lower outward normal. There \(W''<0\) and \(p'>0\) throughout the open transition strip. In the genuine graph coordinates, the original second form has zero mixed entry, so asymptotic lines obey \(p'(y)dy^2=-W''(x)dx^2\). The angular optical width
\[
            \int_{1.25}^{2.01}\sqrt{p'}\,dy\le \sqrt{.76\,k}<.462
\]
uses the finite donor variation. In contrast the transverse optical width across the complete upper quadrant is at least \(\sqrt{r}\int_0^{\pi/2}(\cos\theta)^{-1/2}d\theta>\sqrt{1.75}\,\pi/2>2.07\). Indeed the outward parallel of the convex seed's planar section has radius of curvature \(R(\theta)\ge r\), where its horizontal tangent angle is \(-\theta\); \(dx=R(\theta)\cos\theta\,d\theta,\ -W''=1/[R(\theta)\cos^3\theta]\). The closed finite shoulder therefore contains a substantial region reached from the two angular flanks, even in the original asymptotic net. This calculation concerns the original field and prescribes no characteristics of an as-yet unknown solution.

The exact reciprocal-back obstruction does not set a \(10^{-6}\) numerical lower bound, and the construction with the rigid lower half does not yet solve the moving upper return. Opposite normal pairs of a replaced upper wall, its three Gram coefficients and both real traces remain conditions on that same completed surface.

## Endpoint reserve that must change for these two prescribed disks

There is a further obstruction when the reference return is kept exactly as in R1088, the upper disk is its terminal \(\lambda=2.2\) disk, the lower disk has \(\mu=1\) up to any rigid pose \(R,c\), and the *whole embedding* also has the requested reach. The preceding locally unique continuation for \(\mu=1\) agrees with that rigid motion throughout each of the two strictly convex lower \(\pm x\) strips for \(1.25<y<2.01\). This follows first near their seam by the same fourth-order estimate, then to the equator by interior positive-curvature continuation, since the original rigid comparison is smooth the whole way. Continuity in regular arclength coordinates gives the positions and first jets at their equator also at \(y=1.25\). We do not prescribe the upper wall.

In this original metric the two marked upper paths at \(y=1.25\), proceeding outwards from \(x=\pm B\) to the equator of the respective sides, are unit-speed geodesics in their arclength parameter. Indeed the generating plane section is orthogonal to the other material tangent \(e_y\) all along the reference path, since \(p(1.25)=0\), including its endpoint. Its acceleration therefore has no tangential component. Denote their common original length by \(L_0\). Write the angle of the upper convex seed's unsheared outward section tangent as \(-\theta,\ 0\le\theta\le\pi/2\). The offset contributes the circle term \(r\,d\theta\) to the arclength measure of this planar section. The remaining seed measure has total length at most \(2\delta\) by coordinate monotonicity. The physical axial shear with slope \(k=.28\) changes this length by the factor
\(\sqrt{1-2k\sin\theta\cos\theta+k^2\cos^2\theta}\). Its maximum is below the operator norm \(1.151\) of the shear bound, and the square-root tangent bound gives
\[
 L_0\le r(\pi/2-k/2+k^2\pi/8)+2\delta(1.151)<2.584 .                \tag{3}
\]
The initial diameter is at least \(2X_e=15.42,\ X_e=B+\delta+r=7.71\), by the two corresponding equatorial positions. Thus a surface satisfying the reach target has real geodesic-curvature-vector magnitude on these two unit-speed spatial curves at most \(1/r_*,\ r_* = .03(15.42)=.4626\); this is the spatial curvature of a material geodesic, bounded by the actual shape operator.

Set \(e=R e_x\). At both locked equatorial ends the terminal tangent is \(-R e_z\), perpendicular to \(e\). For either choice of sign, on the last arclength \(v\le\pi r_*/2\) before that endpoint one has \((\pm e)\cdot T\le\sin(v/r_*)\), by the angle bound for a unit tangent. The path is longer than this segment (its outward horizontal displacement alone is 1.76 in the original immersion). Every signed chord projection in the respective outward direction is therefore at most
\[
                  L_0-r_*(\pi/2-1)<2.321 .
\]
On the other hand, averaging the two outward projections cancels the translation of the back and all common height/latitude offsets. The actual difference of the rigid lower equatorial points is \(2X_e R e_x\), whereas that of the upper starting points is \(2 f_{2.2}(B)e_x\). Their required average is
\[
 X_e-f_{2.2}(B)e\cdot e_x \ge X_e-f_{2.2}(B)
 >7.71-[\,2.01+(5.95-2.01)(.837)\,]>2.402 .
\]
This strict contradiction uses exact isometry and the stated reach. It does not assert a lower bound for positive metric tolerance, and does not treat arbitrary nonreciprocal deformations of the back. It identifies the necessary modification of the original upper-to-equator reserve even when the lower disk has the only admissible reciprocal shape. R1091 changes that initial physical return, giving it a real full-circumference vertical interval and a new fixed metric shared over its phase path.
