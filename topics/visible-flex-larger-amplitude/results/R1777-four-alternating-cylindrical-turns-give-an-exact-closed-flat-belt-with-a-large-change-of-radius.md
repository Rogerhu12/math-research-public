# R1777. Four alternating cylindrical turns give an exact closed flat belt with a large change of radius

**Proved on the whole annulus.** There is a smooth embedded family of a fixed flat cylinder with circumference $26.16$ and width $2.08$. The width is physical and the longitudinal parameter is periodic, with no frame or position error. The signed normal map is regular and injective through every radius below one. In the initial placement all unit inward tangent-ball centres have norm less than $3.98$. Two fixed labels force a material discrepancy above $2.04$ modulo the entire Euclidean group. Thus there would still be room for both geometric ratios in a closure of diameter at most ten and reach one. We also prove support inequalities needed for actual geometric caps. The two end circles of the flat belt itself are free.

Related approaches include the two local oblique folds in R774, the folded centre with prescribed cap data in R780, the rectifying flat strip in R1213 and the two-shoulder continuation of R1297. Here the exact period comes from four congruent moving turns, with alternating signs of the inclination. The entire width goes through that motion. Material first forms on the missing caps are a separate issue.

## Parameters and frames

Use the flat strip coordinates $X\bmod 4d,Y$ with $|Y|\le w$ and metric $dX^2+dY^2$. Fix
$$
 d=6.54,\quad w=1.04,\quad w_*=1.043,\quad \epsilon=.0002 .
$$
All formulas and geometric checks will include $|Y|\le w_*$ for open extension past the prescribed edges. With time parameter $\gamma$ from $-\arcsin(.7)$ through $\pi/2$ use
$$
 k=\sin\gamma,\quad h=\cos\gamma,\quad c=1/\sqrt{1+k^2},\quad s=kc,\quad
 B=\arccos(h/\sqrt2),\quad S=B+\epsilon/2 .
$$
In particular $\sin B=1/(\sqrt2 c)$, $2B$ ranges up to $\pi$, and $h\ge0$. The parameter $\gamma$ is rescaled affinely. Use a right-handed orthonormal frame $e,f,z$. At the panel $X=0$ the coordinate derivatives and a chosen unit normal are
$$
 e,\qquad E=k f+h z,\qquad N=h f-k z .
$$
Throughout this result $N$ is the negative of the oriented cross product of the two coordinate derivatives. Define
$$
 p=(e-f)/\sqrt2,\quad q=(e+f)/\sqrt2,\quad
 R=s e+c E=\sqrt2 s q+ch z,\quad D=ch q-\sqrt2 s z .
$$
Thus $p,D,R$ are orthonormal. The actual ruling direction in the first turn is $R$.

## One turn and its two complete joins

For $-S\le u\le S$ put $\phi(-S)=-B$ and
$$
 \phi'(u)=\chi((u+S)/\epsilon)\chi((S-u)/\epsilon),
$$
using the smooth R1709 cutoff. Its integral is $2B$ and $\phi$ is odd. Define
$$
 a(u)=-\int_{-S}^u\sin\phi(v)\,dv,\qquad
 m(u)=\int_0^u\cos\phi(v)\,dv,\qquad M=m(S).
$$
Thus $a(\pm S)=0$. Since $(1-\phi')du$ is nonnegative with mass $\epsilon$,
$$
 0\le a(u)-(\cos\phi(u)-\cos B)\le\epsilon,\qquad
 |m(u)-\sin\phi(u)|\le\epsilon/2,\qquad
 0\le M-\sin B\le\epsilon/2.                  \tag{1}
$$
For the first estimate use either end, with the sign of $\sin\phi$ on that half.

Use the constants
$$
 \begin{split}
 b&=d/2-S/c,\qquad
 A=b+2s k S+\sqrt2 M c h,\qquad Z=-s h S+\sqrt2 M s,\\
 P&=(b+A)/\sqrt2 .
 \end{split}
$$
The flat panel centred at $X=0$ is
$$
 F=X e-A f+Zz+Y E,\qquad -b-kY\le X\le b+kY.
 \tag{2}
$$
For the first turn define
$$
 u=c(X-d/2)-sY,\qquad v=s(X-d/2)+cY .
$$
On $|u|\le S$ set
$$
 F=(P+a(u))p+vR+m(u)D,\qquad N=-\cos\phi(u)p-\sin\phi(u)D .
 \tag{3}
$$
This is an isometry since $F_u=-\sin\phi\,p+\cos\phi\,D$ and $F_v=R$. Its only possible nonzero principal curvature has magnitude $\phi'\le1$.

At the first end $X=b+kY$, $v=-k S+Y/c$. At $Y=0$ substitution in (3) gives $b e-A f+Zz$. The derivative along the ruling written with parameter $Y$ is $R/c=k e+E$. Also $F_u=c e-sE$ there. These give exactly (2) and its full derivative. At the other end $X=d-b+kY$, $v=k S+Y/c$. Now the point at $Y=0$ is $A e-b f-Zz$, and the coordinate derivatives become
$$
 f,\qquad k e+h z
$$
since $F_u=-sk e+c f-sh z$. The normal is $-h e+k z$. This is precisely the next instance of (2) with $X$ replaced by $X-d$, frame $(f,-e,z)$ and $k$ replaced by $-k$. Its left edge is $X=d-b+kY$. The profile curvature vanishes to all orders at both ends, so these joins are smooth, including as the material cuts move.

Repeat the formula at the four panels by successive quarter turns of the horizontal frame and alternation of the sign of $k$, shifting $X$ by $d$ each time. Only $s,Z$ and expressions involving their signs change with this alternation. The fourth copy returns all data exactly. For nonoverlap of the material pieces observe that, as a function of $h$,
$$
 \frac{2B}{c}+2h=2\sqrt{2-h^2}\arccos(h/\sqrt2)+2h
$$
has derivative $-2hB/\sqrt{2-h^2}\le0$. Hence
$$
 d-2S/c-2|k|w_*-2h
 \ \ge\ d-\pi\sqrt2-\epsilon\sqrt2-2w_*>.010 .
 \tag{4}
$$
In particular $b>|k| w_*$. The entire material cylinder has been used.

## The full signed normal map

In the first turn at offset $\sigma$ the $p$ coordinate is $P+a-\sigma\cos\phi$, and the $q$ coordinate is $\sqrt2s v+ch(m-\sigma\sin\phi)$. Thus for $|\sigma|\le1$ the $p$ coordinate is at least
$$
 P-\cos B=(d-2cS)/\sqrt2+h(cM-1/\sqrt2)\ge(d-2cS)/\sqrt2>0,
$$
and the absolute $q$ coordinate is at most
$$
 \sqrt2 |s|(|k| S+w_*/c)+ch(M+\sin B)
$$
by $v=ku+Y/c$. This last upper bound is strictly less than $(d-2cS)/\sqrt2$. Indeed multiply their difference by $\sqrt2$ and use (4), $s k+c=1/c$ and (1), allowing an additional loss at most $\epsilon$. Consequently every turn, even at signed distance one, stays strictly inside its own horizontal quadrant $F_\sigma\cdot e>0,\ F_\sigma\cdot f<0$ in its own frame. Different turns are separated.

The whole first panel at these offsets has negative $f$ coordinate because
$$
 A\ge b+h>|k|w_*+h .
$$
So the opposite panel and the nonadjacent turns are separated. All remaining comparisons are within one straight, turn, straight assembly. In that assembly $v$ is recovered by projection on $R$, extending the same coordinates to the two flat panels. At fixed $v$ the profile has nondecreasing angle of total range at most $\pi$. For $|\sigma|<1$ its offset tangent has positive factor $1-\sigma\phi'$. Project differences of positions onto the tangent at the mean of their two profile angles. The same-offset projection is strictly positive for ordered distinct parameters, by integration of the positive factor against the intervening cosine. For unequal offsets take their average. The difference left over is a multiple of the sum of the two normals, with zero projection. Equal profile parameters separate the offsets directly. This proves injectivity and regularity including the joins. It is a signed tube on a surface with boundary.

## Supporting all the inward unit centres

Write $U=F+N$ and let $K$ denote the closed convex hull of all these $U$ on the enlarged belt. Then at every one of its labels $i$,
$$
 (U-U_i)\cdot N_i\ge0\qquad\text{for every }U\in K.             \tag{5}
$$
We give details since the open tube alone would not guarantee this global supporting property.

In one turn the centre curve in the $p,D$ plane has coordinates $(P+a-\cos\phi,m-\sin\phi)$ and tangent
$$
 (1-\phi')(-\sin\phi,\cos\phi).
$$
Its own supporting inequalities follow from monotonicity over an angle of at most $\pi$. Explicitly, against the outward direction $(\cos\phi_i,\sin\phi_i)$ the derivative of the scalar projection has sign given by $\sin(\phi_i-\phi)$ times a nonnegative factor. Thus the projection is maximized at $i$. Changing $v$ makes no difference. At the two endpoints these give the supporting half-spaces of the neighboring panels.

All four panel inequalities hold on every turn. For example the inequality of panel zero has inward normal $h f-k z$ and its opposite the normal $-h f-k z$ with the same scalar right-hand side. The two turns not incident to panel zero already satisfy the opposite inequality and have positive $f$ coordinate. The other cases follow by cycling. Each panel centre is a convex combination of centres at its two ends with the same $Y$ value.

It remains to check the intermediate normal directions of the first turn against centres on all other turns. By the strict $q$ bound above and the quarter rotations, their $p$ coordinates are at most $P-\cos B$. This applies also to the opposite turn by its quadrant. If $(\alpha,\delta)$ are the $p,D$ coordinates of such a centre, set $P_0=P-\cos B$, $m_0=M-\sin B\ge0$. The two panel inequalities just proved give
$$
 (\alpha-P_0)\cos B+(|\delta|-m_0)\sin B\le0 .
$$
Since $\alpha\le P_0$, this remains true with $B$ replaced by any angle in $[0,B]$, also when $B=\pi/2$. Thus its projection at any intermediate outward direction is bounded by the larger of the projections of the two end centres $(P_0,\pm m_0)$. The latter already satisfy the intermediate support inequality of their own turn. This proves (5) on all turns, and convex interpolation again gives it on all panel centres. In particular the entire belt belongs to the boundary of $K+\overline B_1$.

## The initial size and the two phase witnesses

At $k=-.7$ use the elementary enclosures
$$
 .714<h<.715,\quad .819<c<.820,\quad 1.039<B<S<1.044,\quad M<.865 .
$$
For example compare the cosines at the two endpoints with $h/\sqrt2$ using the Taylor polynomials through degree twelve. From (1) the three components of an inward unit centre in a turn, in the orthonormal directions $p,R,D$, have respective absolute upper bounds
$$
 3.424,\qquad .7(1.044)+1.043/.819<2.005,\qquad \epsilon/2 .
$$
Indeed its $p$ coordinate is bounded by $(d-2cS)/\sqrt2+h(cM-1/\sqrt2)+\epsilon$. The norm is therefore below $3.98$. Convexity extends this to the panel centres and all of $K$. Thus the body $K+\overline B_1$ has diameter below $9.96$ at the initial time.

Use the two material labels at $X=0,2d$ with $Y=w$. Each lies in a flat panel at all times. The distance between them is $2(A-kw)$ by (2). Initially
$$
 A-d/2\ge h-h^2 cS>.277,
$$
whereas at $k=1$ it is exactly zero. Thus the half difference between the two distances exceeds $.277+1.7w>2.04$. This lower bound for maximal material displacement permits translations, rotations and reflections. It remains valid in any larger surface containing those two trajectories.

There is image change even without any further markings. In the relative interior of the belt the points admitting a planar open neighborhood form precisely the four open flat panels. Their total area on $|Y|\le w$ is $16bw$ and $b$ has different values at the two endpoints. This rules out a congruence of the two belt images. To pass to a closed surface one must control the actual caps, including their geometry and common metric. The signed tube and the two-label argument by themselves address neither cap.
