# A contracted material chord separates both complete near-isometric images

Let $X$ be either the analytic [strong rounded strip](R938-a-thick-area-preserving-contraction-that-retains-the-labelled-Gaussian-curvature-measure.md) in its initial mild bend or the analytic [initial helical sphere](R938-a-thick-helical-sphere-and-a-plane-turn-with-the-same-labelled-curvature-and-area-form.md). Write $g=X^*e$, $D_0=\operatorname{diam}X(M)$. Let $Y$ be any embedded $C^2$ realization on the same material sphere with $Y^*e\ge .98g$ and reach at least $.1D_0$. Suppose for two labels the Euclidean chord is at least $.58$ shorter in $Y$ than in $X$. The quotient Hausdorff distance between the two complete images is greater than $.003$ for the strong reference and greater than $.0001$ for the helical reference. Reflections and every registration of the images are allowed. The labels may be anywhere. They give a material-displacement lower bound of $.29$ in addition to the independent image separation.

## A path that uses the two sides of a whole sphere

In both bodies let $L=.78,\ R=.105,\ \sigma=2^{-30}$ and let $u$ run along the centerline, including the two straight extensions inside the caps. For the squared hinge $p_\sigma$ used in the references, let $d_0=\sigma/2+\sqrt{R^2-\sigma^2/28}>R$, so $p_\sigma(d_0)=R^2$. A fixed axial slice in the strong material body is the boundary of the centrally symmetric convex set
$$
 h^2+p_\sigma(|y|-W)\le R^2-p_\sigma(|u|-L/2),\qquad W=.02 .
$$
It is isometric in its slice plane to that planar boundary. Its two opposite side points are $(y,h)=(\pm(W+d),0)$ where $p_\sigma(d)=R^2-p_\sigma(|u|-L/2)$. Inside $|u|\le L/2$ take $d=d_0$. At a terminal slice with right hand side zero take $d=0$. For a centrally symmetric closed convex curve the two shorter boundary distances from any fixed boundary point to an antipodal pair sum to half the perimeter. This follows by arclength parametrization with the antipodal involution acting by a half-period. Here the perimeter is at most $4W+2\pi(R+\sqrt2\sigma)$, by containment in the sum of a segment of length $2W$ and that radius disk, and monotonicity of convex perimeter. At a flattened limiting slice the two straight distances to the segment endpoints sum to its length, so the same bound applies.

For two arbitrary shell points join them in two ways. Move in their slices to the positive side and follow that side axially, or use the negative side at both ends. On the middle part the side has line element $|du|$, since $h=0$. On an end the side follows one quadrant of the convex oval $p_\sigma(|x|)+p_\sigma(|d|)=R^2$ with $x=|u|-L/2$. Every quadrant has length at most $\pi(R+\sqrt2\sigma)/2$. Indeed $p_\sigma(z)\ge(z-\sigma)_+^2$ for $z\ge0$, hence the oval lies in that disk, and its four quadrants are congruent. The excess over $|du|$ on any portion is nonnegative and bounded by the excess on the whole quadrant, at most $\pi(R+\sqrt2\sigma)/2-d_0$. Taking the smaller of the two total routes gives, for intrinsic distance,
$$
 d_g\le |\Delta u|+2W+2\pi(R+\sqrt2\sigma)-2d_0
 <|\Delta u|+.491 .
$$
To relate $\Delta u$ to the spatial chord $\ell$, project onto the bisector of the centerline's initial and final tangent directions. Its tangent projects at least $\cos(.015\pi)$ everywhere. The two normal offsets have projected magnitudes at most $R\sin(.015\pi)$ each; $y$ projects to zero. Thus the bound for the initial strong surface is
$$
 d_g\le A\ell+B,\qquad A=1/.9988,\qquad B=.491+.0101/.9988 .
$$

On the helical reference the transverse slices are circles of radius at most $R$. On the cylinder follow the two opposite points whose angles satisfy $\phi'=-(12/5)k(u)$, continuing them with constant angle on the straight ends. The [actual initial metric](R938-closed-geodesic-latitudes-evolving-on-the-actual-helical-metric.md) gives their speeds as $1+Rk\sin\phi$ and $1-Rk\sin\phi$. Their average is one everywhere on the cylinder. The side profiles in the caps are quadrants of the convex symmetric oval $p_\sigma(|x|)+r^2=R^2$. Their excess is bounded as above. The transverse entry and exit arcs together contribute at most $\pi R$ to the mean of the two routes. Thus
$$
 d_g<|\Delta u|+(2\pi-2)R+\pi\sqrt2\sigma<|\Delta u|+.45001 .
$$
The unit screw axis projects each centerline tangent to $12/13$ and has perpendicular projection of length $5/13$ on each section plane. Consequently $(12/13)|\Delta u|\le \ell+2R(5/13)$, giving $A=13/12,\ B=.53751$ on this initial image. The cited helical diameter calculation gives $.90<D_0<.940$. For the strong reference $.988<D_0<.993$: the lower bound is the initial tip chord, and the folded rectangle of centerline length $.78$ and width $.04$ has diameter at most $\sqrt{.78^2+.04^2}$. The full shell is within $R+\sqrt2\sigma$ of this rectangle, by clipping each straight material tail to the centerline endpoint and each transverse coordinate to the strip. Axial clipping is entirely on straight tails, so those portions of the displacement keep their Euclidean length under folding.

## Transferring a chord comparison through Hausdorff distance

Let $L_0$ be the initial chord length of the selected labels and $\ell$ its final length. Apply any rigid alignment of the two images. If the Hausdorff distance is $e<\tau$, project the two final endpoints to any nearest points of the reference. Their reference chord is at most $\ell+2e$, so a path on the reference joining them has length at most $A(\ell+2e)+B$, up to arbitrarily small slack. Append the straight connections from its ends back to the two original final endpoints. Each has length at most $e$. The entire resulting path lies in the closed $e$-tube of the final surface, by the Hausdorff bound on the middle path and the nearer final endpoint on each appended segment. Nearest projection to the final surface fixes the two endpoints and has Lipschitz constant at most $(1-e/\tau)^{-1}$. This follows from the two ordered normal-ball inequalities at its footpoints. On the other hand every path in the final surface between these labels has length at least $\sqrt{.98}\,L_0$. We have proved
$$
 (1-e/\tau)\sqrt{.98}\,L_0\le A(\ell+2e)+B+2e .
$$
No uniqueness of nearest points on the reference is needed. For $\ell\le L_0-.58$, $L_0\le D_{\max}$ and $\sqrt{.98}>.9899$, the inequality would force
$$
 .58A-B-(A-.9899)D_{\max}
 \le e\,\bigl(.9899D_{\max}/\tau+2A+2\bigr).
$$
All comparisons at the proposed endpoints are strict rational comparisons. In the strong case the left side exceeds $.067$ (use $D_{\max}=.993$), and the coefficient of $e$ is less than $15$ (use $\tau=.0988$). In the helical case the left side exceeds $.0029$ (use $D_{\max}=.940$), and the coefficient is less than $15$ (use $\tau=.090$). Thus $e=.003$ and $e=.0001$, respectively, are already strictly too small, with uniform slack. These estimates apply to the infimum over all Euclidean motions and yield the claimed strict lower bounds.

## Checking the tolerance in the original cube faces

An operator comparison with error at most $.02$ immediately supplies the assumed lower metric. The three normalized component errors in the six original cube charts at $10^{-6}$ also suffice. For the strong reference the [initial face-condition calculation](R938-the-intrinsic-diameter-of-the-terminal-equal-area-strip-under-any-registration.md) gives an operator error at most $(117^2+1)10^{-6}$. For the helical reference the same oblique-projection calculation works on the straight caps with the diagonal face scales $(.495,.105,.105)$. The straight convex material body contains the radius $.105$ ball and lies within the radius $.496$ ball. The radial direction $e$ therefore has $e\cdot\nu>.21$ and on the chosen face $|e_i|>.20$. The differential condition number on a straight cap is at most $.495/(.105\cdot.21\cdot.20)<113$.

On the actual middle cylinder use arclength angle $p$ and the orthonormal differential components $(H\,du,\,dp+v\,du)$, where $.50<H<1.5$, $|v|<1.2$. On a transverse cubical face write $\beta$ for its free transverse coordinate. One material column is purely axial. The other has $z=u_\beta/p_\beta$ with $|z|=|u\beta|/R<3.72$ because $u$ has the factor $(1+\beta^2)^{-1/2}$ and $|p_\beta|=R/(1+\beta^2)$. For the physical angle $\gamma$ of the two columns, the determinant gives
$$
 1/|\sin\gamma|
 \le \frac{\sqrt{H^2+v^2}}H
       \bigl(1+\sqrt{H^2+v^2}|z|\bigr)<28 .
$$
In the last estimate use $\sqrt{1+(v/H)^2}\le2.6$ and $\sqrt{H^2+v^2}<1.93$. The operator error due to three length-normalized entry errors $\epsilon$ is at most $2\epsilon/(1-|\cos\gamma|)\le4\epsilon/\sin^2\gamma$. On an axial face write $(a,b)$ for the two free transverse coordinates. Then $|u|=.495/\sqrt{a^2+b^2}$ and $p=R\arg(a+ib)$ up to a constant or sign. Their gradients are perpendicular and their length ratio is $|u|/R$, between one and $3.72$ on this cylinder. The subsequent triangular differential has condition number at most $(H^2+v^2+1)/H<9.4$. The final condition number is less than $35$. For two columns of condition number $m$, $(1+|\cos\gamma|)/(1-|\cos\gamma|)\le m^2$, so the operator error is at most $(m^2+1)\epsilon$. Each of these bounds gives less than $.02$ for $\epsilon=10^{-6}$. The analytic definitions and their finite position primitives remain separate. The numerical whole-shell returns have yet to establish the continuous small-strain and reach hypotheses on the corrected surfaces.
