# The terminal intrinsic diameter of the equal-area strip, with arbitrary material registration

The [equal-area compression](R938-a-thick-area-preserving-contraction-that-retains-the-labelled-Gaussian-curvature-measure.md) preserves the entire labelled signed curvature measure, the total area, both displacement margins and the thickness of the analytic mother. Its initial intrinsic diameter exceeds $.988$. Its terminal intrinsic diameter is less than $.977$. This compares the two images without fixing a material registration. It quantifies a remaining physical change required of the Cartesian solve.

## A short path between any two points

Use physical arclength $v$ on the terminal centre curve. Straightening this one curve gives the convex reference body
$$
 B=\{(v,Y,h): h^2+p_\sigma(|v|-l/2)+p_\sigma(|Y|-w)\le R^2\}.
$$
On the original straight tails $j=1$. This straightened body therefore has exactly the right terminal cap profile. Its boundary maps onto the actual terminal shell by folding $(v,Y,h)$ to $(C(v)+hN(v),Y)$. The rectangle $[-l/2,l/2]\times[-w,w]$ in the horizontal $(v,Y)$ plane has diagonal $d=\sqrt{l^2+4w^2}$. The whole straightened body lies within distance $R+\sqrt2\sigma$ of the rectangle by the two scalar hinge bounds.

Given any two points of $\partial B$, take the vertical plane through them, using any such plane if their horizontal projections coincide. If it cuts the interior, the two points lie on the boundary of its convex planar section. The section is contained in the orthogonal projection of $B$ onto the plane. That projection is contained in the sum of a segment of length at most $d$ and a disk of radius $R+\sqrt2\sigma$. Monotonicity of the perimeter of planar convex sets, obtained by integrating projected widths, bounds the complete section perimeter by $2d+2\pi(R+\sqrt2\sigma)$.

For an arbitrary absolutely continuous arc of this section the folded line element is at most its original line element plus $R|\kappa(v)||dv|$. Indeed its axial velocity changes from $v'$ to $(1+h\kappa)v'$ in an orthonormal frame and $|h|\le R$. Around an entire convex plane curve the linear coordinate $v$ has one ascending and one descending part, allowing constant intervals. The integral of $|\kappa(v)||dv|$ is at most $2\int|\kappa|\,dv$. If $v$ is constant it vanishes. The shorter of the two arcs **after folding** thus has length at most
$$
 d+\pi(R+\sqrt2\sigma)+R\int |\kappa|\,dv .
$$
If the vertical plane is supporting, the straight segment between the two points is in the support face on $\partial B$. Its length is at most $d+2(R+\sqrt2\sigma)$ and the axial coordinate is monotone along it, giving the same bound. This includes degenerate sections and needs no strict convexity. The argument applies to any embedded fold of this body with the stated line element and any finite total centre-line turn.

In the present terminal phase $l=.1005,\ 2w<.628,\ R=.105,\ \sigma=2^{-30}$ and $\int|\kappa|\,dv=.03\pi$. In particular $d<.637$, $\pi R<.330$ and $.03\pi R<.00990$, with enough margin for $\pi\sqrt2\sigma$. Thus the terminal intrinsic diameter is less than $.977$. For the particular two axial cap tips the route along $Y=0,h=R$ between the two caps gives the sharper length bound $P/2+l+.03\pi R<.442$, including one quarter of the true perimeter $P$ on each cap. The initial Euclidean distance between the tips exceeds $.988$.

## Consequences at the fixed tolerance

A registration with pulled-back metric at least $(1-\eta)g_0$ scales every intrinsic distance below by $\sqrt{1-\eta}$. Surjectivity makes the same comparison valid for the entire intrinsic diameter. Consequently the relative operator error of any registration of this terminal image exceeds $1-(.977/.988)^2>.02$. In a $g_0$-orthonormal frame, three entries bounded by $10^{-6}$ imply operator error at most $2\cdot10^{-6}$.

The original six cube faces also suffice if the test instead divides the $ij$ error by $\sqrt{g_{0,ii}g_{0,jj}}$ in those coordinates. Here are explicit uniform condition bounds to avoid assuming the face parameters are orthogonal. Write $D=\operatorname{diag}(.495,.125,.105)$ and $x=\rho Dm$ for the intersection of a ray with the material shell, where $m_i=\pm1$ on the selected face and $|m_j|\le1$. The material body is convex, contains the ball of radius $.105$ and lies in the ball of radius $\sqrt{.39^2+.02^2}+.105+\sqrt2\sigma<.496$. Its unit normal $\nu$ and radial direction $e=x/|x|$ satisfy $\nu\cdot e>.21$. Also $|e_i|\ge .105/\sqrt{.495^2+.125^2+.105^2}>.20$. Differentiating the radial constraint projects $\rho D\,dm$ along $e$ onto $\nu^\perp$. This oblique projection has norm at most $1/(\nu\cdot e)$. On a vector $z$ with $z_i=0$ its norm below is $|\operatorname{proj}_{e^\perp}z|\ge|e_i||z|$. The ratio of singular values of the physical initial face differential is therefore at most
$$
 \frac{.495}{.105\cdot.21\cdot.20}\,
 \frac{1+.03R/.212}{1-.03R/.212}<117.
$$
The last factor bounds the initial normal chart. If its two columns have correlation $c$, then $(1+|c|)/(1-|c|)\le117^2$: the condition number of a two-column matrix is minimized for fixed angle when the two lengths are equal, as follows from trace divided by square root of determinant of its Gram matrix. Dividing each tangent vector by its length, the normalized Gram has least eigenvalue $1-|c|$. The three normalized entry errors at tolerance $\epsilon$ imply relative operator error at most $2\epsilon/(1-|c|)\le(117^2+1)\epsilon$. With $\epsilon=10^{-6}$ this is also strictly below $.02$, in every face. This latter bound concerns the named analytic charts and their actual coordinate convention. A finite Cartesian primitive must be compared to its own reference.

There is a small quantitative neighborhood in image space as well. Let $\Theta$ be another embedded sphere of reach $\tau$ and Hausdorff distance $e$ from this terminal image $\Sigma$, after any one rigid motion. For $e<\min(\tau,.102)$ the nearest projections $p:\Sigma\to\Theta$ and $q:\Theta\to\Sigma$ exist. The images of $x\in\Theta$ and $p(qx)$ differ by at most $2e$. The segment between them lies within $e$ of $\Theta$ by using its closer endpoint, so projection of this segment gives a homotopy $p\circ q\simeq\mathrm{id}_\Theta$. Thus $p$ is onto by degree. The two ordered normal-ball inequalities on $\Theta$ imply that its nearest projection on the $e$-tube is $1/(1-e/\tau)$-Lipschitz: take its two foot points and take the scalar product of their difference with the difference of the original points. Projecting curves therefore gives
$$
 \operatorname{diam}_{\rm int}\Theta\le
 \operatorname{diam}_{\rm int}\Sigma/(1-e/\tau).
$$
If $\Theta$ qualifies at operator tolerance $\eta$, it follows that
$e>\tau[1-.977/(.988\sqrt{1-\eta})]$ whenever this expression is positive. The reach and intrinsic diameters in this argument concern complete smooth images. The new fitting directions release both caps and both broad faces; neither this estimate nor the sharper two-tip path bound excludes those spatial changes.
