# A whole time link with quadratic losses using only the jumps of positions and differentials

**Proved.** Suppose two material embeddings have reach at least $\rho$ and induced metrics between $\alpha^2g$ and $\beta^2g$. There is a joining rule whose losses in both metric and reach are **quadratic** in
$$
 u=\frac{\|X_1-X_0\|_\infty}{\rho},\qquad
 d=\|dX_1-dX_0\|_{g,\infty}.
$$
Only the first derivatives are compared. The embeddings are $C^2$ on a connected closed smooth material surface in three-space, $g$ is a single positive continuous metric, and the output is continuous in spatial $C^2$ including both prescribed endpoints. It has the same material surface and comparison metric. The position path is generally curved.

For instance the following are sufficient tests for a chain, in the units of the [sixth physical middle](./R940-seventeen-complete-thick-spheres-below-72-ppm-with-a-physical-sixth-level-middle.md), at $\rho=.298732$:

|Input Gram bound, ppm|Maximum position jump|Maximum differential jump|Whole link Gram bound, ppm|Whole link reach at least|
|---:|---:|---:|---:|---:|
|72|.0012|.0045|95|.2987280|
|.8|.000080|.000460|.96|.29873197|

Both radii exceed $2.987224/10$. A chain can preserve any displacement witnesses placed at its vertices. The second line is a budget for a one-ppm solve. Existence of the required vertices for the motion is not assumed as a result. Unlike the [straight interpolation estimate](./R940-a-quadratic-reach-budget-for-straight-interpolation-of-material-positions.md), no connection differences have to be paid. In particular no time modulus of the second derivatives of putative exact controls is needed for the bound.

## Statement with explicit constants

Put $z=d/\alpha$ and suppose $u,z\le .05$. Define
$$
 \begin{aligned}
 l&=.26 u\left(z+\frac{u}{2(1-u)}\right),&
 J&=z+\frac{u+2l}{1-u},\\
 \gamma&=\sqrt{1-J^2/4},&
 r&=\frac{\gamma}{1+u^2/(4(1-u))},\\
 L&=\frac{d z/4+\beta(u/2+l)/(1-u)}{\gamma}. &&
 \end{aligned}                                                     \tag{1}
$$
Suppose $\alpha^2-d^2/4-L^2>0$. For every $\eta>0$ the link satisfies
$$
 \begin{split}
 \operatorname{reach}(F_t)&\ge r\rho,\\
 \|F_t-((1-t)X_0+tX_1)\|_\infty&\le(l+\eta)\rho,\\
 \left(\frac{\alpha^2-d^2/4-L^2}{(1+l/r)^2}-\eta\right)g
       &\le F_t^*e\le
       \left(\frac{\beta^2}{(1-l/r)^2}+\eta\right)g .
 \end{split}                                                       \tag{2}
$$
For $C^3$ endpoint surfaces take $\eta=0$. To check the table use $\alpha^2=1-\epsilon,\ \beta^2=1+\epsilon$ for the indicated input Gram bounds. In the first row $l<.000006807,\ L<.002029,\ r>.99998681$. In the second $l<.00000004136,\ L<.00013404,\ r>.9999999158$. Substitution leaves strict room for the final approximation.

## An implicit family of closed surfaces

Scale space by $1/\rho$ and $g$ by $1/\rho^2$, so $\rho=1$. Let $S_i=X_i(M)$, $f_i$ the signed distances, positive outside, and let $n_i$ be their outward gradients in the unit tube. Use
$$
            f_t^\circ=(1-t) f_0+t f_1,\qquad \Sigma_t=\{f_t^\circ=0\}.
$$
The distances are $C^2$ in the tubes by the nearest foot coordinates, with $|\nabla^2 f_i|\le1/(1-|f_i|)$ in operator norm by the parallel surface formula. In detail, the normal parameterization at signed height $a$ has differential $I+a\,dN$ on tangents. Its eigenvalues are at least $1-|a|$ by the tangent limit of the reach inequality. The inverse gives the foot, and the distance gradient is the normal there. The open unit balls tangent on the two sides are disjoint from the surface and contained on the respective sides. These standard normal facts also follow directly by taking the radius limit from smaller tubes.

We show $\|f_0-f_1\|_\infty\le u$. The boundary Hausdorff distance is at most $u$. On either side of $S_0$, the part at distance strictly above $u$ is connected. Indeed for any two of its points one can push a path in that side out of the shorter normal fibers to a fixed distance slightly above $u$, chosen below the two endpoint distances and below 1. Here we use separation by a connected closed embedded hypersurface. The deep exterior lies outside $S_1$. The deep interior lies inside $S_1$, since otherwise the whole interior of $S_1$ lies within distance $u$ of $S_0$. That tube cannot contain an open unit ball. For any proposed center in the tube, follow its $S_0$ normal fiber toward a distance slightly above $u$ on the nearer side of the tube boundary. This takes less than unit distance. Thus at a point with opposite signs the $S_0$ fiber to the deep side of its own sign must meet $S_1$ by distance $u$ from $S_0$. This gives $|f_0|+|f_1|\le u$ there. At equal signs use the ordinary distance comparison.

For $x\in\Sigma_t$ write $a_i=f_i(x)$, $v_i=n_i(x)$. We have
$$
             a_0=t A,\quad a_1=-(1-t)A,\qquad |A|\le u .
$$
Opposite unit ball centers, one from each surface, have distance at least $2-u$ by the signed distance comparison. This holds also at radius one by continuity. Applying it in both orders gives
$$
   |(1\pm a_0)v_0+(1\mp a_1)v_1|\ge 2-u .
$$
Averaging the squares and using $|a_0 v_0-a_1 v_1|\le u$ shows $|v_0-v_1|^2\le4u$. In particular the gradient $b_t=(1-t)v_0+t v_1$ has length at least $\sqrt{1-u}$. Thus the compact zero sets are regular, depend $C^2$ jointly in local graphs on the spacetime variables and are connected. For the last fact the vector field $-(f_1-f_0)b_t/|b_t|^2$, with $b_t=\nabla f_t^\circ$ extended near the entire zero family, transports $\Sigma_0$ onto $\Sigma_t$ by uniqueness and continuation in both directions.

Here is a useful whole-surface bound if $|b_t|\ge b_*>0$ on $\Sigma_t$:
$$
        \operatorname{reach}\Sigma_t\ \ge\
           b_*\big/\left(1+\frac{u^2}{4(1-u)}\right).                \tag{3}
$$
For $y\in\Sigma_t$ put $\Delta=y-x$, $c_i=f_i(y)-f_i(x)$. The distances from $y$ to the inner and outer tangent centers at the $i$-th foot of $x$ are at least $1+f_i(y)$ and $1-f_i(y)$, respectively, by the signed distance inequality on that surface. Squaring and expanding gives
$$
 c_i-\frac{|\Delta|^2-c_i^2}{2(1+a_i)}
      \ \le\ v_i\cdot\Delta\ \le\
 c_i+\frac{|\Delta|^2-c_i^2}{2(1-a_i)} .
$$
In the convex sum both the $c_i$ and the $a_i$ have zero mean. For either choice of sign, the mean of $(1\pm a_i)^{-1}$ is at most $1+t(1-t)A^2/(1-u)$ by expanding through the linear term with exact remainder. Divide by $|b_t|$ and use the two signed normal inequalities. Every point on either normal at a distance less than the radius in (3) is strictly closer to that foot than to any other, proving (3). We already have a preliminary radius greater than .97.

## Projection of the material chord

At corresponding points $x_i=X_i(p)$ the outward normals $n_i(x_i)$ differ by at most $z$. First they make an acute angle. At $x_0$ the same opposite-center argument with $a_0=0$ and $|a_1|\le u$ gives $|n_0(x_0)-n_1(x_0)|\le2\sqrt u$. Moving the argument of $n_1$ to $x_1$ costs at most $u/(1-u)$ along the segment. For an acute angle $\theta$ take a material unit vector whose first image differential is perpendicular to the intersection line of the two tangent planes. The second image differential makes an angle at least $\theta$ with the first, and both lengths are at least $\alpha$. The squared distance of the differentials is at least $2\alpha^2(1-\cos\theta)$. This proves the bound, including coincident planes by continuity.

Set $y=(1-t)x_0+t x_1$. Taylor expansion in the two tubes now gives
$$
 \begin{split}
 |f_t^\circ(y)|&\le t(1-t) u\left(z+\frac{u}{2(1-u)}\right),\\
 |n_0(y)-n_1(y)|&\le z+u/(1-u).
 \end{split}
$$
In the first line the linear term is $t(1-t)(n_0(x_0)-n_1(x_1))\cdot(x_1-x_0)$. In particular $|\nabla f_t^\circ(y)|>.998$. Moving from $y$ by up to $l$ along either gradient direction costs less than $l/(1-2u)$ in gradient change by the Hessian bound, since $l\le u$. Thus the derivative in the initial unit gradient direction exceeds .99 throughout that segment. Since $.99\cdot.26>1/4$, there is a zero at distance at most $l$. The case $u=0$ is immediate.

By (3) the closest point $P_t(p)$ of $\Sigma_t$ to $y$ is unique. It depends at least $C^1$ on material and time by implicit normal coordinates. At this foot
$$
 |v_0-v_1|\le z+\frac{u+2l}{1-u}=J,\qquad |b_t|\ge\gamma .          \tag{4}
$$
For clarity, for a single surface and signed distances of magnitude at most $u$, the normal difference between any two arguments is bounded by their distance divided by $1-u$. Indeed normals at two surface feet differ by at most the distance of the feet, by summing the squares of the two opposite-center inequalities on that surface. The distance of the feet is at most the distance of the arguments divided by $1-u$, by projecting the latter difference on the difference of the feet and using the normal-chord inequalities. Apply this from $x_i$ to $P_t(p)$ at respective distances at most $t u+l,(1-t)u+l$. This proves (4).

For a material unit vector write $D_i=dX_i(v)$ and $D=(1-t)D_0+tD_1$. The squared length of $D$ lies between $\alpha^2-d^2/4$ and $\beta^2$ by variance. Its component along the unit normal $b_t/|b_t|$ at the foot is at most $L$ in absolute value. In fact
$$
 \begin{split}
 |b_t\cdot D|&\le
 t(1-t)|(n_0(x_0)-n_1(x_1))\cdot(D_1-D_0)|
          +\frac{\beta(2t(1-t)u+l)}{1-u}.
 \end{split}
$$
Here we first replace both normals in $b_t$ by the corresponding endpoint normals and use $n_i(x_i)\cdot D_i=0$. The replacement cost uses the two individual bounds just used for (4).

It follows that the differential of the projection has rank two. Indeed it first projects onto the tangent plane, then inverts the differential of the parallel surface at a signed height of magnitude at most $l$, invertible by the preliminary reach. Thus $P_t$ is onto by compactness, openness and connectedness. It is one-to-one as well. The map $(t,p)\mapsto(t,P_t(p))$ onto the spacetime zero family is a proper local diffeomorphism including the boundary slices, hence a covering, with one sheet at time zero. This also shows (4) holds everywhere on the interpolated surfaces. Using (3) again gives the claimed reach $r$. The inverse parallel differential has singular values between $1/(1+l/r)$ and $1/(1-l/r)$. Combining with the bounds on the tangential projection proves (2) for $P_t$ with zero slack.

## Regular material maps and reuse

For $C^3$ surfaces the normal coordinates give a jointly $C^2$ family $P_t$. For $C^2$ surfaces, approximate the jointly $C^1$ map $P$ on the compact parameter cylinder in $C^1$ by smooth maps. Enforce its two endpoint maps exactly by adding the affine interpolation of their differences with the approximants' endpoints. The resulting maps are jointly $C^2$ and still converge in $C^1$. Choose a smooth spacetime vector field uniformly close to $\nabla f_t^\circ$ near the spacetime zero set. Project each approximant to $\Sigma_t$ along straight lines in this field evaluated at the approximant. The small displacement solving the scalar equation exists uniquely in a fixed short interval by transversality and compactness, and is $C^2$ by the implicit function theorem. This operation fixes the two exact endpoints and converges in $C^1$ to $P$, since it fixes the original map identically. The maps are local diffeomorphisms onto $\Sigma_t$ for large indices and the same covering argument applies. Their images have not changed, so the reach bound is unchanged. This proves (2) with any specified positive slack. If finite rigid symmetries and compatible material actions are imposed, take equivariant approximations by finite averaging throughout.

For a chain apply this rule separately on each time interval, with a common slack and the same metric. The exact endpoint maps give continuity in spatial $C^2$ at every join. For a sequence of such chains with uniform positive reach, bounded speed factors $\beta$, $\alpha$ bounded away from zero, and both jumps at most $a$ in the displayed normalized units, the added Gram error and fractional tube loss are $O(a^2)$ by taking $\eta\le a^2$. This is a sufficient quantitative time refinement rule. It does not certify that successive outputs of a spatial solve on independently chosen metrics share a fixed input.
