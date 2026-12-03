# The true half-length negative shoulder has an injective signed normal tube up to its inlet focal distance

Take the material and the periodic Gauss--Weingarten development of [the macroscopic negative shoulder](R938-macroscopic-negative-shoulder-with-an-injective-normal-tube-and-positive-round-disk-area-transport.md). Its waist has circumference $2\pi$, $b=.30\le\kappa\le k_H=25/8$, two nonempty arcs of curvature $k_H$, and horizontal position in $1.374B_2$. The two upper and lower seams of its vertical waist are at heights $\pm h$, $h=.01$. On each shoulder take $g=dt^2+p^2du^2$, $p=1+.07t^4$, and the **whole physical outlet at $t=.50$**. For every two base points in the union of this waist and both closed shoulders, the map
$$
 (x,d)\longmapsto X(x)+dN_{\rm out}(x),\qquad |d|<8/25=.32 ,
$$
is jointly injective and regular. The waist has focal points at the endpoint of this open radius. The claimed injectivity includes different signed distances. The union with these two free boundaries is an embedded surface; its diameter is less than $2.97$. The statement is about its surface normal fibers. It does not assert a nearest-point reach theorem in the tangential cones of the artificial cuts. The fixed collar is the one used by the actual shoulder-to-spindle boundary problem. No additional part of the unspliced material below is required to belong to that mixed bridge.

## Extend only the development used to rule out intersecting fibers

On the upper side write $T=X_t$, $e=X_u/p$, $N_{\rm in}=T\times e$ and $N_{\rm out}=-N_{\rm in}$. At the waist $T$ is vertical and $N_{\rm out}$ points outside the convex oval. Relative to $(e,T)$ and the inward normal denote the shape by $S=\left(\begin{smallmatrix}l&m\\m&n\end{smallmatrix}\right)$. The continuation theorem for this actual $p,\kappa$ provides a smooth periodic development throughout every compact interval with $p'<b$. In its notation,
$$
 q=\sqrt{p''/p},\quad
 1/k_H\le r,s\le M=(b^2-p'^2)^{-1/2},\quad
 l=\frac{2}{p(r+s)},\quad m=q\frac{r-s}{r+s},\quad
 n=-\frac{2p''rs}{r+s},\quad \det S=-q^2.
$$
Its principal curvatures lie between $-p''M$ and $k_H/p$. Use this development through $T_* =13/20=.65$. On this longer interval $p<1.013$, $p'<.077$, $p''<.355$ and $q<.596$, so $l>.285$, $|m|<.596$, $|n|<1.23$ and $|S|_{\rm op}\le25/8$. In particular every signed parallel with $|d|<8/25$ has regular tangential differential $I+dS$ for our outward displacement.

Let $e_3$ be the upward vertical, and use a subscript $z$ for its scalar component. Since $T_t=nN_{\rm in}$, the angle between $T$ and $e_3$ is at most $\int_0^t p'' M\,ds=\arcsin(p'(t)/b)$. Thus $T_z\ge\sqrt{1-(p'/b)^2}>.966$, $|T_{\rm hor}|\le p'/b$ and $|(N_{\rm in})_z|\le p'/b$. The true angular tangent starts horizontal. The equation $e_t=mN_{\rm in}$ gives the more useful vertical estimate
$$
 |e_z|\le\int_0^t q(s)p'(s)/b\,ds
 \le\frac{.28\sqrt{.84}}{5b}t^5<.020
$$
on the same interval. Therefore $\alpha=e_z/T_z$ satisfies $|\alpha|<.021$. The unit horizontal tangent to the common tangent plane at any of the signed parallels is, up to sign,
$$
 v=\frac{e-\alpha T}{\sqrt{1+\alpha^2}},\qquad
 \langle Sv,v\rangle
 =\frac{l-2\alpha m+\alpha^2 n}{1+\alpha^2}
 >\frac{.285-2(.021)(.596)-(.021)^2(1.23)}{1+(.021)^2}>.258 .
$$

## All signed parallels have strictly convex horizontal sections

Let $Y=X+dN_{\rm out}=X-dN_{\rm in}$. With the same inward unit normal its shape as an operator on the common Euclidean tangent plane is $S_d=S(I+dS)^{-1}$. Cayley--Hamilton in dimension two gives the exact identity
$$
 S_d=\frac{S+d\,\det S\,I}{\det(I+dS)} .
$$
The denominator is strictly positive by the principal bounds. The numerator on $v$ is at least $.258-.32(.355)>0$. This is positivity of the **horizontal** normal curvature of the actual signed parallel; no full convexity of the negative-curvature shoulder is needed.

For its height $Z=Y\cdot e_3$ the Weingarten equation gives $Z_t=(1+dn)T_z+dm e_z$. Uniformly
$$
 Z_t\ge(1-.32(1.23))(.966)-.32(.596)(.020)>.58 .
$$
At $t=0$ each signed parallel starts at height $h$. At $t=.65$ it reaches at least $h+.65(.966)-.32(.077/.30)>h+.545$. On the required part, $t\le.50$, each signed normal reaches a height between $h$ and $h+.50+.32(.035/.30)<h+.538$. Thus for every $h\le Z\le h+.538$ and every $u,d$ with $|d|<.32$ there is exactly one time $t=t(u,Z,d)\in[0,.65)$ on the extended solution. The same common slab works for both signs of $d$ simultaneously.

At fixed $Z,d$ the horizontal position $u\mapsto Y_{\rm hor}(t(u,Z,d),u,d)$ is a regular closed plane immersion. Indeed the signed parallel has injective tangential differential, the material level direction is nonzero, and its image is horizontal. Its plane curvature is nowhere zero since the full normal has nonzero horizontal projection and the preceding horizontal second form is strictly positive. Its winding of the tangent is one in the waist orientation: at $Z=h$ the offset of the inlet oval has positive radius of curvature $1/\kappa+d$ for the entire claimed open signed-distance interval, and continuation in $Z$ preserves the turning number. The plane immersion is a simple strictly convex Jordan curve. To see this directly, its tangent angle makes one monotone turn, so its projection on each unit direction attains its maximum at a unique point, the one with that exterior normal. The resulting Gauss parameter is a global coordinate and the curve is the boundary of its convex body. These arguments use the smooth positive-time development. At the inlet the regular offset oval and continuity give the same statements.

## Compare distinct signed normal distances by their support functions

At fixed $Z$ use the **exterior planar normal angle** $\theta$ as common parameter for all $|d|<.32$. The outward unit plane normal is $(N_{\rm out})_{\rm hor}/|(N_{\rm out})_{\rm hor}|$. It has this sign at the original waist and keeps it by continuity while $T_z>0$. Let $h_d(\theta,Z)=Y_{\rm hor}\cdot(\cos\theta,\sin\theta)$ be the support function. At fixed $(\theta,Z)$ the total $d$ derivative of $Y$ is $N_{\rm out}$ plus a vector tangent to the signed parallel. Therefore $N_{\rm out}\cdot\partial_dY=1$. The height is held fixed, so
$$
 \partial_d h_d(\theta,Z)=\frac1{|(N_{\rm out})_{\rm hor}|}\ \ge 1 .
$$
Consequently for $d_2>d_1$, every support of the second section exceeds the corresponding support of the first by at least $d_2-d_1$. The convex body of the first section plus the planar disk of radius $d_2-d_1$ is contained in the second. Their two boundaries are disjoint. For equal signed distances the one-to-one angular parametrization already separates different points; heights separate all the other cases. This proves joint injectivity throughout the common slab, hence for every fiber based at $t\le.50$. The Jacobian of the unrestricted normal map is nonzero there because $\det(I+dS)>0$.

Reflection proves the lower version. The upper interior fibers have $Z>h$, the lower ones have $Z<-h$ and the vertical waist fibers keep their height. The seam values give the same normal map from either side. On the waist each convex parallel is embedded and the same support argument applies. At any waist point in a high constant-curvature arc, the parallel at $d=-8/25$ has zero tangential derivative in the circular direction and the corresponding centers coincide along that arc. Thus the open normal radius here reaches its actual focal limit.

Finally $|X_{\rm hor}-\gamma|\le\int_0^{.50}p'/b\,dt<.0146$, so the two-sided collar has horizontal radius $<1.389$ and $|Z|\le.51$. Its own diameter is at most $2\sqrt{1.389^2+.51^2}<2.97$. A full closed extension must control its own diameter, its distant caps, and every pair crossing between parts of the final surface. In particular normal rays of a newly fitted mixed bridge cannot be tested by extending the old polynomial $p$ through that bridge. Neither the all-time thickness nor the material target for a completed closed surface follows from this collar result.
