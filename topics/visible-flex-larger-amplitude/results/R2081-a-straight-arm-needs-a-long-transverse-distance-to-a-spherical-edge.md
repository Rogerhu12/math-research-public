# R2081 A straight arm needs a long transverse distance to a spherical edge

Take the flat rectangle
$$
 0\le s\le p,\qquad 0\le y\le B .
$$
Along $y=B$, $0<s<p$, attach an open unit-spherical strip with metric $dy^2+\cos^2(y-B)\,ds^2$. Its positive width may shrink to zero at the ends. Consider thick realizations with length distortion to this model tending to one, as in R2069. Suppose the labelled sides $y=0$ and $s=0$ tend to straight segments. If the reach stays at least $\rho$ with $.70\le\rho\le1$, necessarily
$$
                 \min(p,\pi\rho)\le \tfrac12(\rho^{-1}-\rho) B .       \tag{1}
$$
With just the side $y=0$ straight, the right hand side may be doubled. These are single-configuration tests. There is no need to control the path or to specify the limiting normals, and no finite error bound is asserted.

Use interior chart extensions or the interior distance property of R1977 and R2069. Namely, on every compact subchart, for sufficiently close points the realized distances converge to the intrinsic model distances. This holds on the interiors under length distortion by restricting to points too close to benefit from leaving an enlarged subchart.

## A boundary slope on the spherical side

As in R2069 pass locally to $C^{1,1}$ limiting isometries F with unit normal N and $\|dN\|\le M=1/\rho$. Here the limit is obtained by uniform convergence, and its asserted regularity follows by the squared-chord second difference argument there. On the flat rectangle F and its derivatives extend to the edges by the uniform bound on the second derivatives. Positions on the edges also agree with the limits of the marked labels by the length upper bound. Across the spherical seam the metric is $C^{1,1}$, so the same regularity argument works across every compact part of it.

On the spherical side the a.e. shape matrix of $dN$ relative to $dF$ has determinant one and is symmetric by the weak Gauss equation as in R2069. Its eigenvalues thus have the same sign, of magnitudes in $[\rho,M]$. Set $\eta=(M-\rho)/2$. The distance to a scalar matrix is at most $\eta$. We first check that the sign is constant almost everywhere, allowing also the smaller radius in (1).

In any small interior coordinate square near the seam, take fixed ambient axes tangent at its lower left, in the directions of increasing s and y. Project N onto them obtaining $(u,v)$. Use squares of side e with lower left arbitrarily close to the seam. For every sufficiently small such square
$$
 |u_y|,|v_s|\le \eta+o(1),\qquad
 |u_s|,|v_y|\le M+o(1),\qquad
 \det D(u,v)=1+o(1)
$$
a.e., with errors uniformly small as the squares and the distance to the seam shrink on compact s intervals. The determinant includes the area factor and the normal projection. The first bounds follow from the distance to a scalar and continuity of the tangent frame. They give directional Lipschitz bounds also on the edges. If u had equal values at the two bottom corners, subtract this value. Then on either vertical side $|u|\le(\eta+o(1))t$ at height t. On the bottom $|u|\le(M+o(1))\min(x,e-x)$ at horizontal distance x and on the top add at most $(\eta+o(1))e$. Thus Lipschitz Stokes gives
$$
 (1-o(1))e^2\le \oint u\,dv
 \le (3M\eta/2+\eta^2+o(1))e^2 .
$$
But $3M\eta/2+\eta^2<.92$. Therefore every such bottom increment is nonzero. On any compact subarc take a connected open rectangular collar of sufficiently small height. The signs of the increments there are constant by continuity in the base and side length, restricting to squares fitting in the collar. Letting the length tend to zero proves constancy of the sign of the first diagonal entry a.e. Overlapping collars agree. Reverse N if needed to take the positive sign throughout.

At $y=B$ write $T=F_s$. In the spherical interior, with $e_s=(\cos(y-B))^{-1}\partial_s$ and $e_y=\partial_y$, write the first row of the shape matrix as $(k,m)$. The eigenvalue bounds imply
$$
 \rho\le k\le M,\qquad
 m^2\le(k-\rho)(M-k),\qquad |m|\le\eta k.
$$
For the last estimate maximize the quotient by $k^2$ and use $M\rho=1$. These inequalities pass in the form $\rho\le k\le M$, $|m|\le\eta k$ to boundary coefficients giving
$$
             T'=-kN,\qquad (F_y)'=-mN .                          \tag{2}
$$
Indeed take interior horizontal slices tending to the boundary with the a.e. relations valid. Pass to weak star limits on compact intervals in the convex bounds, using uniform convergence of the first derivatives and normals. The metric factors tend to one and the connection terms to zero.

## Straight levels in the flat rectangle

Here is the needed version of the R1977 level argument. For a $C^{1,1}$ scalar f on a rectangle write $u=f_s,v=f_y$. Assume $\det D^2f=0$ a.e. On the top edge assume u strictly monotone and $v=\psi(u)$ with $\operatorname{Lip}\psi\le\eta$. For almost every c in that open range, the crossing of $u=c$ is joined to another side by a straight segment on which
$$
              u=c,\qquad v=\psi(c),\qquad s+\psi'(c)y=\text{constant}. \tag{3}
$$

Indeed a connected compact piece of the level through the crossing reaches another side by the polygonal approximation argument of R1977. The Lipschitz image $(u,v)$ has planar measure zero. Hence for a.e. c, v is constant on that connected piece. Extend $\psi$ to the line with the same Lipschitz bound. On the closed set $D=\{v=\psi(u)\}$, one has $u_y=v_s=\psi'(u)u_s$ a.e. where $\psi$ is differentiable at u, by differentiating at density points. For each rational b, project by $(s+b y,u)$. The planar measure of the image restricted to D and levels in any Borel set A of differentiability of $\psi$ is bounded by
$$
 \int_A |\psi'(c)-b|\,d\nu(c),\qquad \nu=u_\#(1_D |u_s|\,ds\,dy)
$$
by the Lipschitz area formula. It follows by slicing the compact image and comparing the absolutely continuous parts that the length of the projection $s+b y$ of $D\cap\{u=c\}$ is at most $|\psi'(c)-b|\,d\nu_{\rm ac}/dc$ for almost every c, simultaneously for all rational b. On the connected piece this length bounds the oscillation. Let b tend to $\psi'(c)$ at such levels to obtain (3). A connected set on a line contains the segment between its endpoints.

## The bound

Take $0<l<\min(p,\pi\rho)$ and let $E=N(l/2,B)$. The normal satisfies $E\cdot N(s,B)>0$ on $[0,l]$ by the angular speed bound M. Apply (3) on $[0,l]\times[0,B]$ to $f=F\cdot E$. Indeed the flat weak Gauss equation gives the zero determinant, and (2) gives the top strict monotonicity and the slope bound on v as a function of u. The bottom u is constant, excluding this edge for almost every c.

When the other marked side is straight too, the two rays from the origin meet orthogonally by the isometry. Their convex hull in the rectangle is mapped affinely since every joining segment has chord equal to length. Thus u is constant also on $s=0$ by continuity. Every segment in (3) must reach $s=l$. Letting the top crossing tend to zero gives $l\le\eta B$. With only the bottom straight, take crossings tending to $l/2$, giving $l/2\le\eta B$. This proves the claims.

In particular, for the staggered R2077 motion, retaining an initial cylindrical approach over the entire first bend and a spherical edge of the R2069 type costs (1). In the exchanged configuration the first arm is straight for length at least p, and the belt panel edge from the arm is straight on the entire width B since its planar half-width increases by $2qw$. A candidate failing (1) must already change that initial approach, even if its positive and negative bends lie on disjoint material intervals.
