# An exact translating-strip completion must use nonplanar transverse sections

Let $-1/2<u<1/2$ in [the initially folded material](R938-a-translating-complete-turn-with-two-rigid-caps-and-exact-longitudinal-length.md). Orient its transverse stadium by arclength $p$ with period $\Lambda$, and denote the original plane curve by $(y(p),h(p))$. The fixed metric is
$$
g=A(u,p)^2du^2+dp^2,\qquad A=1+\kappa_0(u)h(p),\qquad \kappa_0(u)=\alpha'(u).
$$
Every $C^2$ isometric immersion on this whole central cylinder for which *every complete transverse section is planar* is the original immersion there up to a single ambient rigid motion. The statement includes the actual straight pieces of the stadium, and assumes neither nonzero curvature of a rival planar loop nor convexity of that loop. In particular the prescribed terminal separation change of the two inner end labels cannot occur in this class, even if both exterior caps are released. The result supplies a shape direction for the full three-dimensional solve, which permits nonplanar transverse sections.

Write $T=X_p$ and $U=X_u/A$. They are orthonormal and every transverse loop is a unit-speed geodesic by the fixed metric. Thus $T_p$ is orthogonal to $U$. Each regular closed planar loop spans a unique plane: a periodic regular map into a line would have to reverse direction through zero velocity. On a neighborhood of any chosen $u$, the oriented plane normal $v(u)$ can be selected through second order using three noncollinear labelled points. Define $j=v\times T$ and $f=X_u\cdot j$. The curvature of the planar loop is in the $j$ direction. At every point where $f\ne0$ the geodesic condition gives $T_p=0$.

There is no undetermined transverse motion on a straight subarc. Fix $u$ and take any connected component of $\{p:f(u,p)\ne0\}$. This cannot be the whole circle because a regular closed loop has a curved point. Near any point of the component $f\ne0$ on a two-dimensional neighborhood. There $X_{pp}=0$ so locally $X(u,p)=b_0(u)+p\,b_1(u)$, and $X_u$ is affine in $p$. On the component $j$ is constant in $p$. It follows that $f$ is locally and hence globally affine on that component. Both of its endpoint limits are zero. This is impossible on a nonempty component. Consequently $f=0$ throughout and one can orient $v$ so that $X_u=A v(u)$ on the whole cylinder.

Set $c(u)=\Lambda^{-1}\int X(u,p)\,dp$. Central symmetry gives $\int h\,dp=0$, so $c'=v$. In the transverse plane choose an orthonormal frame $e_1,e_2$ transported by $e_i'=-(e_i\cdot v')v$ on the axial interval. Differentiating $\Gamma_i=(X-c)\cdot e_i$ shows that $\Gamma=(\Gamma_1,\Gamma_2)$ is independent of $u$. It is a closed unit-speed planar curve with mean zero and spans the plane. With $b_i=e_i\cdot v'$ the equation for $X_u$ reads
$$
-\Gamma(p)\cdot b(u)=\kappa_0(u)h(p).
$$
Pick a single $u$ with $\kappa_0>0$. There is a fixed vector $d$ such that $\Gamma\cdot d=h$. Since the curve spans the plane, the same identity gives $b=-\kappa_0d$ for every $u$, including the open straight tails.

Put $\beta=|d|$. A planar coordinate of the section equals $h/\beta$. The original transverse curve has $\max|h'|=1$ at its two extreme $y$ points, so unit speed requires $\beta\ge1$. If $\beta>1$ the complementary coordinate has squared derivative $1-(h'/\beta)^2>0$ and cannot be periodic. Thus $\beta=1$. The complementary derivative has magnitude $|y'|$. Here $y'$ vanishes only at the two extreme $y$ points. On the other two open arcs its sign is fixed, and closure forces opposite signs on these two arcs. Hence the complementary coordinate is $y$ or $-y$ up to its additive constant. The centered curve $\Gamma$ is the original centered stadium up to a planar orthogonal transformation. The equations for $c,v,e_1,e_2$ are now the original ordinary frame equations with the original coefficient $\kappa_0$. Uniqueness with an initial rigid alignment proves the claim. Continuity gives the same limiting positions at $u=\pm1/2$.

For computations, wherever the realized unit-speed transverse curve has curvature $k>0$, the geodesic condition forces $U$ to be one of its two binormal directions, the geodesic specialization of [the spatial-latitude frame](R940B-the-second-form-forced-by-a-complete-spatial-latitude.md). With normal $n=T_p/k$ and orientation $U=T\times n$, write $U_p=\omega n$. On a sufficiently differentiable immersion the periodic compatibility equations become
$$
 k_u=A\omega_p+2A_p\omega,\qquad
 \omega_u=\partial_p\!\left[A(K+\omega^2)/k\right]-A_p k,\qquad
 K=-A_{pp}/A .
$$
Indeed $T_u=A_p U+A\omega n$ and $U_u=-A_p T+A(K+\omega^2)n/k$ by the metric and Gauss equation. Commuting the $p,u$ derivatives of $T$ and $U$ gives the two identities. The characteristic discriminant is proportional to $-K$. These equations alone give no well-posed evolution across a complete mixed-curvature sleeve. At a straight point the undivided requirements $X_p\cdot X_{pp}=0$ and $X_u\cdot X_{pp}=0$ continue to hold without choosing any binormal there. A finite corrected field must still pass its full Gram, curvature and both ordered ball tests.

## Central symmetry forces the same planar alternative

For the same fixed metric, even central symmetry of the complete transverse sections at their material half-period is enough. Suppose
$$
X(u,p)+X(u,p+\Lambda/2)=2c(u)
$$
for all $u,p$, without any planar assumption. Their unit tangents are then opposite. Both transverse axial velocities are orthogonal to this tangent, so $c'\cdot T=0$ everywhere. Wherever $c'\ne0$ the whole curve thus lies in the plane with normal $c'$. The preceding planar argument on this open set gives $|c'|=1$ there. If $c'=0$, the two opposite axial speeds have to be equal. Their difference of squares is $4\kappa_0(u)h(p)$, hence this can occur only where $\kappa_0=0$. The continuous function $|c'|$ takes values only zero or one and equals one somewhere, since the turn contains an open positive-curvature interval. It therefore equals one throughout. All transverse sections are planar and the rigidity result applies. Here the symmetry is specifically at the fixed true material half-period, as holds for any centrally symmetric simple closed unit-speed section.

For a genuinely spatial comparison dispose of that symmetry as well as planarity. In the moving orthonormal frame $e_y,N_d,T_d$ write $t_0(p)=y'(p)e_y+h'(p)N_d$, and $\zeta=2\pi p/\Lambda$. Take a scalar $f$ which changes sign under a material quarter period, and an in-plane rotation angle $g$ invariant under a half period. The unit tangent
$$
V=\cos f\,R_g t_0+\sin f\,T_d
$$
integrates to a closed loop: its first term changes sign under the half-period and its last term under the quarter-period. Its opposite midpoint derivative equals $\sin f\,T_d$. It is therefore noncentrally symmetric whenever $\sin f$ is nonzero somewhere. For example take $f=b\cos 2\zeta$, $g=0$, $b\ne0$ sufficiently small. If the resulting loop were planar, a constant plane normal would be orthogonal to both $V(p)$ and $V(p+\Lambda/2)$. Their sum shows it is perpendicular to $T_d$; their difference then requires orthogonality to the two-dimensional span of $t_0$. No such normal exists. A smooth compactly axially supported amplitude, zero at initial time, gives true closed nonplanar transverse shapes, uniform unit speed and the same cap germs. Anchoring the primitive at the designated positive transverse label keeps the independent diameter witness. No assertion of exact axial or mixed metric is made for these seeds. General corrected directions may release this quarter-period condition as well.
