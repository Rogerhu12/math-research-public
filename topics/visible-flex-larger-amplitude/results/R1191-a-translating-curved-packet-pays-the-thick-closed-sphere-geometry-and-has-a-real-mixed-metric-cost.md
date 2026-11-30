# R1191. Translating one curved packet fixes its transverse metric, moves a thick closed sphere by more than a fifth of its diameter, and has a genuine mixed-metric cost

2026-11-30 UTC. The fixed metric, marking, time interval, and the single actual closed sphere at each time are specified below. All lengths are in one Euclidean scale.

The earlier six- and eight-packet constructions in the sibling topic use stationary support and phase-dependent amplitudes. Their central holding strips are planar. In particular R407 uses the unequal packet source with SHA-256 69d46e4e2fed01107898f8d8c40547b06c911d81c83733b61d30fd2e83f97b41. Its sub-ppm estimate and its displacement ratio above .05 are for that input. Here one translates a whole curved packet, including its two flanks, without changing its slope distribution on any vertical material section. A curved open grip on its moving circular portion is exactly congruent at every time. This permits a finite angle .464 while fixing that grip pointwise. The top outside the packet is bounded on every side, including the long arm used to measure whole-image displacement. No source, result or field in the sibling topic is modified.

For the new sphere we prove
$$
 D_0<1.298,\qquad \inf_t\operatorname{reach}(F_t(M))\ge .133,\qquad
 d_H(F_0(M),F_1(M))>.30,\qquad \operatorname{diam}F_0(H)>.2799,
 \qquad \delta_E>0.
$$
The same full marked family has one fixed positive metric with complete relative error below .057. For these actual marked positions every time-independent positive metric has relative error above .004 somewhere. The latter is a cost of this marking and field. It does not constrain freely corrected Cartesian positions. The construction pays all geometric thresholds of the problem as amended on November 30 in commit f6dc4bfb0030c53b4450fd2dc01eb3d42aab4395, but its fixed-metric error is above the requested tolerance.

## 1. Convex carrier with a genuinely long arm

Use the convex hull $T$ of $(\pm .40,\pm .135),(0,.75)$. Its support function is $h_T$. In the horizontal plane define $\Omega$ by the support function
$$
h_\Omega(\phi)=.012+\int_{-.002}^{.002}h_T(\phi-v)\,k(v)\,dv,
\qquad k=C(1-(v/.002)^2)^6_+,\quad \int k=1 .
$$
Convolution is periodic in the angle argument. This is a genuine convex body with radius of curvature at least .012, by convolution of the positive radius measure of the polygon. Since $T\subset B_{.75}(0)$, the support discrepancy of the convolution from $h_T$ is at most $.002\cdot.75$. In particular $T+B_{.0105}\subset\Omega$. Widths average before the addition of .024, whence
$$
 \operatorname{diam}\Omega\le\operatorname{diam}T+.024<.996,\qquad
 \operatorname{diam}T=\sqrt{.40^2+.885^2}<.972 .
$$
On this domain use top plane $z=0$ and a bottom plane specified below. The ring joining them is the same *shape of meridian*, rescaled by 1.22, as the two convex normal quarters in the sibling R397 static shell. Here is the full convention. Put $L=.2196$, $\eta=1/40$. On $0\le v\le1$ let $B$ have derivative proportional to $\min(v/\eta,1,(1-v)/\eta)$, with $B(0)=0,B(1)=1$. Set $\gamma(s)=(\pi/2)B(s/L)$ and
$$
 q(s)=\int_0^s\cos\gamma,\qquad h(s)=\int_0^s\sin\gamma,\qquad h_S=h(L)=q(L).
$$
The upper side is $(p+q(s)n(p),-h(s))$ with $p\in\partial\Omega$, $n$ its exterior horizontal unit normal. Reflect that side in $z=-h_S$ for the lower side. The bottom is $z=-2h_S$ over $\Omega$. The matching position, tangent and curvature at the upper/lower plane joins are those of the same plane, since $\gamma'(0)=0$. At the reflected midpoint the meridian is vertical and $\gamma'(L)=0$. All joins give a closed $C^2$ embedding. The outward normal to the upper side is $(\sin\gamma\,n,\cos\gamma)$. Its two principal curvature magnitudes are $\gamma'$ and $\sin\gamma/(\rho_\Omega+q)$ with $\rho_\Omega$ the native radius of curvature. The second is bounded by $\max\gamma'$ since $\sin\gamma(s)=\int_0^s\gamma'(l)\cos\gamma(l)\,dl$. Thus both are below $\pi/(2L(1-\eta))<7.34$.

For clarity the scale-independent, previously proved scalar bounds for the quarter of length .18 are $.1139403461<h_S^{(.18)}<.11402823674$ and $\sup_s\sqrt{q(s)^2+(h_S-h(s))^2}<.115015$ at that scale. They come from integrating the displayed sine and cosine functions with their monotone endpoint bounds in the sibling note 2026-11-30-3f95-strong-six-packet-outer-shell-and-volume. The profile above is exactly their homothetic scaling, so
$$
 .1390<h_S<.1392,\qquad
 \sup_s\sqrt{q(s)^2+(h_S-h(s))^2}<1.22(.115015).
$$
Only the meridian constants are taken from that note. The new hull, top profile, bottom marks, global embedding of its offsets and the moving registration are addressed here.

## 2. One finite circular arc carried through the grip

Fix $c=5.8$, $w=.0425$, $\epsilon=.0005$. All subsequent mollifications other than the support convolution can use the even density $C_\epsilon\exp[-1/(1-(v/\epsilon)^2)]$ on $|v|<\epsilon$, extended by zero. On the positive half-line let $p_0=-c y$ up to $w$, $p_0=-c(2w-y)$ on $[w,2w]$, and zero beyond $2w$. Extend oddly and convolve with the even mollifier to obtain $p$. Then $p=-cy$ on $|y|\le .042$, $|p|\le .2465$, $|p'|\le5.8$, $p\le0$ for $y\ge0$, and $p=0$ for $|y|\ge .0855$. Define the real compact graph
$$
 f(y)=\int_{-\infty}^y {p(v)\over\sqrt{1-p(v)^2}}\,dv .
$$
It is even and nonnegative. Its maximum is less than $cw^2/\sqrt{1-.2465^2}<.01084$, since even convolution contracts the full $L^1$ norm of $p_0$ and the two half norms coincide. Also $|f'|<.2544$ and $|f''|<6.38$. On its central arc its signed tangent angle with the horizontal has sine $-cy$, so this is a real circular arc of radius $1/c$.

For $x>0$ use a decreasing taper, initially 1 and finally 0, whose negative derivative before smoothing is the triangular density of mass one on $[.1405,.3945]$ with its apex at the midpoint. Smoothly convolve the taper (extended by constants) with the even mollifier. Reflect in $x=0$ to obtain $a$. Thus $0\le a\le1$, $a=1$ on $|x|\le .14$, $a=0$ on $|x|\ge .395$, $|a'|<7.88$ and $|a''|<62.01$. Use $d=.04(2t-1)$, $0\le t\le1$. On the whole physical top plane replace position by the graph $z=a(x) f(Y-d)$ over the original coordinates $(x,Y)$. Its entire possible motion is inside $[-.395,.395]\times[-.1255,.1255]$, strictly inside $\Omega$. This is a statement about image sets; the material map is specified in §3.

Put three disjoint upward marks on the bottom with centers $(0,-.02),(-.18,.04),(.11,.12)$, respective radii $.004,.006,.008$ and heights $10^{-9}(1-|v-v_j|^2/r_j^2)^3_+$. They are all strictly inside the flat disk. The bottom graph stays above $-2h_S$, all first two jets at each outer mark boundary match the plane, and the entire graph Hessian has norm below .01 (the sum has disjoint supports). Its values on each original floor point outside the marks are unchanged.

## 3. The material map and its actual moving frame

Let $q_*(y)$ be a nondecreasing transition from 0 to 1 with $q_*(0)=1/2$ and $0\le q_*'<4.17$, equal to constants beyond $|y|=.128$. For instance use the cumulative distribution of a uniform law on $[-.12,.12]$ convolved with an even smooth mollifier of radius .008. With subscripts $a$ on $S,I,L_*$ here denoting the envelope *parameter*, set
$$
 S(a,u)=\sqrt{1+a^2 f'(u)^2},\quad
 I(a,u)=\int_{-\infty}^u(S(a,v)-1)\,dv,\quad L_*(a)=I(a,\infty).
$$
For every material coordinate $(x,y)$ use the unique $Y$ determined by
$$
 Y+I(a(x),Y-d)= y+L_*(a(x))q_*(y).
 \tag{1}
$$
Both sides as functions of their respective ordinates are increasing diffeomorphisms, with derivatives at least 1. The map is exactly the identity for $a=0$ or $|y|\ge .131$: insertion of $Y=y$ checks this, since $|d|\le.04$. Thus we have a global diffeomorphism of the physical top, identical through every jet in an open edge collar, with
$$
 \Gamma(x,y,t)=(x,Y,a(x)f(Y-d)),\qquad
 |\Gamma_y|=\lambda(x,y)=1+L_*(a(x))q_*'(y).
 \tag{2}
$$
The extension over both quarters and marked bottom is the fixed material parameterization from §1. This is a strongly $C^2$ continuous motion; time in the moving part is smooth. At every pole/side there is a true graph or regular product chart. No polar-coordinate singularity is used.

Take the closed material rectangle with nonempty interior $H=\{|x|\le .13999,\ |y|\le .0002\}$. On it $a=1$ and the signed arclength measured along the graph from its physical apex (over $Y=d$) to label $y$ equals
$$
 s_H=y+L_*(1)(q_*(y)-1/2)-d .
$$
Here $I(1,0)=L_*(1)/2$. Since $L_*(1)\le\tfrac12\int f'^2<.00185$, one has $|s_H|<.0403$. Every such label belongs to the same circular arc, with
$$
 Y=d+\sin(c s_H)/c,\qquad z=f(0)-(1-\cos(c s_H))/c .
$$
The difference between any two phases in this cylinder is a proper rigid motion, identical for all its material labels: the circle center translates by the change of $d$ and the arc rolls by the change in $-d$. Choose the inverse of this motion from the initial frame and apply it to the entire sphere. This fixes $H$ pointwise and makes its actual diameter at least $.27998$. The central grip point before registration has $y$-coordinate $y_d=d-\sin(cd)/c$ and height $z_d=f(0)-(1-\cos(cd))/c$. At both terminal times $|y_d|<.00037$ and the two heights are the same in $[0,.01084]$. The initial tangent at material $y=0$ has angle $cd$; the final-to-initial frame rotates the $Y,z$ plane through $-.464$.

## 4. All signed normals of the same closed image

In physical coordinates the absolute entries of the upper graph Hessian are bounded by the corresponding entries of
$$
 \begin{pmatrix}.674&2.01\\2.01&6.38\end{pmatrix}.
$$
They come respectively from $a''f,\ a'f',\ af''$. The positive spectral radius of this comparison matrix is below 7.05 (check its two positive leading minors after subtracting from $7.05I$). This bounds both signs of every normal curvature of the graph: its first form dominates the Euclidean form and its normal second derivative is the graph Hessian divided by $\sqrt{1+|\nabla z|^2}$. The bottom bound is smaller. Together with §1 these estimates make every signed normal offset at $|v|<.133$ an immersion of the whole sphere; all normals are taken outward, including the normal to the bottom.

For each of these signed parameters the top offset remains a single graph over exactly $\Omega$. Its upward normal has positive vertical component. The offset has the same oriented normal and positive Jacobian factor $\det(1-vS)$ in an oriented basis. Its horizontal projection therefore has positive Jacobian and equals the identity in a boundary collar. Extend the whole projected map as the identity to the horizontal plane outside $\Omega$. A proper local diffeomorphism equal to the identity near infinity has one sheet, proving the assertion for every interior point as well as the collar. The same argument with reversed orientation proves the assertion for the bottom. At any horizontal position their heights differ by at least $2h_S-2|v|-10^{-9}>0$ because the original upper graph is nonnegative and the original bottom is at most $-2h_S+10^{-9}$.

The upper side offset has horizontal polar distance $q+v\sin\gamma$ from $\Omega$ and height $-h+v\cos\gamma$. At $0<s<L$ the radial derivative $\cos\gamma(1+v\gamma')$ is positive and the vertical derivative $-\sin\gamma(1+v\gamma')$ negative. The horizontal projection consequently lies strictly outside both offset graphs, and each horizontal exterior normal to the convex $\Omega$ has a unique base point. The lower offset is the reflection in $z=-h_S$ of the corresponding upper offset. They meet exactly on their common equatorial cross-section and join smoothly there. This proves that each entire offset is an embedded sphere.

Distinct signed parameters also give disjoint spheres. On every compact subinterval of $(-.133,.133)$ the normal velocity along this family of embedded spheres is identically one with the same exterior orientation. The local tubular-neighborhood theorem for an embedded compact $C^1$ hypersurface with this continuous transverse family (equivalently, the local inverse theorem for the full $3$-variable map) gives a uniform interval about each parameter on which the bounded interiors are strictly nested. More explicitly, compactness and the local inverse theorem exclude paired collisions with parameters converging to the same parameter; if their base points do not converge to the same point this contradicts embedding of the individual limit sphere. The sign follows on a transverse normal segment. Subdivide any parameter segment into those ordered local intervals. Strict nesting is transitive, proving normal-product injectivity of the whole interval. A point at distance less than .133 from the surface has a nearest point, hence lies on a signed normal of that length; the nearest point is unique. This proves the reach bound. It includes pairs on different parts of the shell and both normal signs.

Every point on the upper or lower side lies within $1.22(.115015)$ of $\Omega\times\{-h_S\}$; for top and bottom the bound is $h_S+.01084$. Therefore
$$
 D_0<.972+.024+2\max(1.22(.115015),1.22(.114029)+.01084)<1.298 .
$$
This estimate includes all opposite-face and opposite-arm pairs. Registration preserves it. In the final registered surface the unregistered bottom point $(0,.75,-2h_S)$ is below the entire initial supporting floor by at least
$$
 (.75-.00037)\sin(.464)-(2h_S+.01084)(1-\cos(.464))>.30 .
$$
For example $\sin(.464)>.4474$ and $1-\cos(.464)<.106$ suffice. Its distance to the complete initial surface gives the claimed Hausdorff lower bound.

For the unrestricted Euclidean quotient it suffices to work before registration. Each of the three distinct small mark circles is intrinsic to the image as a connected component of its extrinsic non-$C^3$ locus: crossing it in its radial principal section gives a nonzero cubic jump in the normal graph height. All other pieces inside the top and bottom faces are smooth. The horizontal carrier is smoother than $C^3$ because of the support convolution and its positive radius. The only possible additional non-$C^3$ curves on the quarters are the parameter junction circles and the joins, each a full parallel curve about $\Omega$ of diameter greater than .8. Endpoints have identical such geometric characterizations. A Euclidean isometry between the two images must fix the three labeled small circle centers, since their radii differ. The centers are noncollinear. This leaves the identity or reflection through their common floor plane. Reflection sends the upper body below the common supporting floor. The identity fails, for at $x=0$ the unique maximum of the positive top packet along that section has moved from $Y=-.04$ to $Y=.04$. Thus there is no congruence, including reflections. The Hausdorff orbit distance is strictly positive: a sequence with distance tending to zero would have bounded translations and orthogonal parts in compact $O(3)$, hence would realize a congruence in the limit.

## 5. Three metric entries and a two-phase price at one material point

In the $Y,z$ plane the tangent and normal of the top section are $T=(1,af')/S$ and $N=(-af',1)/S$. Differentiate (1) in the envelope $a$ holding the material ordinate fixed. The derivative of the physical section $(Y,af(Y-d))$ is $U T+(f/S)N$ where, writing all functions at $u=Y-d$,
$$
 U=L_*'(a)q_*(y)-I_a(a,u)+a f(u)f'(u)/S(a,u).
$$
Here $I_a$ denotes the actual first partial in $a$. We have from the positions, without approximation,
$$
 E=1+(a')^2\big(U^2+f^2/S^2\big),\qquad M=a'\lambda U,\qquad G=\lambda^2.
 \tag{3}
$$
Fix $g=dx^2+\lambda^2dy^2$ on the top, and the actual static metric on the remainder. The formula gives the same flat metric in an open collar, so the choice is one complete fixed positive definite metric on this sphere. It coincides with the full moving metric where $a'=0$. Positivity and convolution give
$$
 0\le I_a\le L_*'(a)\le\int f'^2
 \le {4c^2w^3\over3(1-(cw)^2)}<.00369,\qquad |U|<.00646 .
$$
Indeed $\int p^2\le\int p_0^2$ by Jensen; the integral of the squared triangular slope is $4c^2w^3/3$. The difference $L_*'q_*-I_a$ has absolute value at most $L_*'$. Consequently $0\le E-1<.0101$, $|M|/\lambda<.051$, and the last entry of the normalized error is exactly zero. The two eigenvalues of this single symmetric matrix give the full operator bound $(.0101+\sqrt{.0101^2+4(.051)^2})/2<.057$. There is zero error on the complete remainder. The comparison metric is selected once, prior to any refinement.

There is a true marked residual. Use the midpoint of the positive taper $x=(.1405+.3945)/2$, $y=0$. By symmetry $a=1/2$ and $|a'|>2/.254-.0005(4/.254^2)>7.83$. Let
$$
 J(a,u)=I_a(a,u)-a f(u)f'(u)/S(a,u).
$$
It obeys $J(a,0)=L_*'(a)/2$ and $J_u=-a f f''/S^3$; the first identity follows by evenness, the second by differentiation. The two phase endpoints have opposite $u$ of equal magnitude $>.035$ since the intrinsic arclength from the apex is $\mp.04$ and $S<1.033$. On $0\le u\le .035$ we have $f\ge .0064$: $f(0)\ge cw^2-5.8(.0005)(.0855)>.01022$ by the Lipschitz bound before convolution and $|f'|\ge |p|$; the ensuing height loss is at most $c(.035)^2/(2\sqrt{1-(c\cdot.035)^2})$. All the way up to the terminal $|u|\le .04$ the circular arc has $f''\le -5.8$ and $f>0$. Thus on either terminal phase
$$
 |U|\ge {(.5)(.0064)(5.8)(.035)\over1.033^3}>.00056 .
$$
The signs are opposite. The two values of $E$ agree, as do the two values of $G$. Test on the same material vector $(1,1/\lambda)$ at both phases. Its two squared lengths are $E+1\pm 2|a'U|$. For any other phase-independent positive metric $g_1$, if both relative errors were at most $e<1$ these lengths would both lie in $[(1-e)g_1(v,v),(1+e)g_1(v,v)]$. Their difference divided by their sum implies
$$
 e\ \ge\ {2|a'U|\over E+1}
 > {2(7.83)(.00056)\over 2.0101}>.004 .
$$
The open curved grip isometry, closed-shell signed normal tube, shape change and transverse arclength are exact at the finite listed parameters. This last bound identifies a genuine two-direction cost of the unclamped taper. Shrinking the time step or improving the integration of the same position cannot remove it. A further fixed-problem position or material correction is required, with physical geometry to be estimated on the actual corrected image whenever that image changes.
