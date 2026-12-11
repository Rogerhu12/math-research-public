# R1889 Two-sided rolling inequalities for the entire reversing belt and both polar crosses

For every \(r<1\), the smoothing and positive strip widths in R1885 can be chosen so the **same assembled moving pieces** satisfy
\[
 |(P_i-r n_i)-(P_j+r n_j)|\ge 2r                              \tag{1}
\]
for every ordered pair of points at every time, with strict inequality for distinct points. Normals here are outward. In particular \(r=.994\) is available with the initial partial diameter below 9.93. All material identities of R1885 are retained.

This addresses full normal balls across the prescribed pieces. The eight free faces still have to be built with their own two-sided bounds and common metric. No assertion about the proximal normal cones at the artificial edges of an incomplete surface is needed.

## Notation and data

Start with the limiting profiles of R1885 before the final small regularization. Keep the genuine smooth belt. We prove the weak estimate at one for the whole belt and the eight axial paths of zero transverse width. Write \(U=P-n,\ V=P+n\). We need \(|U_i-V_j|\ge2\).

Use the upper long x and short y coordinates, reflecting horizontal signs as needed. Opposite signs only increase distances, since all the centres considered on a given axial branch have nonnegative radius, and belt centres lie in their signed quadrants. Put
\[
 t=q/h,\quad Y_0=O-2h,\quad C_s=Z-2q,\qquad
 p=B+2qw,\quad k_*=2qcS .
\]
The interior centre at the short mouth is \((Y_0,C_s)\) in its own vertical section and the exterior centre is \((O,Z)\). At the long mouth the interior centre is \((A,C)\). The two mouth heights of the interior centres satisfy \(0<C_s\le C\). Throughout use the R1885 definitions, in particular \(D,a_0,A,B,C,O,Z,a,H,M,m,T,T_l,b\).

The same certificate as R1885 gives the following additional bounds. These are the fields delta, edge, zv, low and hd of its interval records:
\[
 \begin{split}
 A+2h-M&>2.82,\qquad p^2+(2-k_*)^2>4.92,\\
 2(Z-q)&>2.58,\qquad 2hw>2.048,\qquad H-C>2.36 .
 \end{split}                                                \tag{2}
\]
We use \(C<1.612,\ Z<2.002,\ A>1.554,\ O>2.328\), and \(cS<.855\). For the last inequality put \(\beta=S-.0001\), so \(cS=(\beta+.0001)/(\sqrt2\sin\beta)\), increasing for \(\pi/4\le\beta\le1.042\). Thus \(a_0>1.485\). From (1) of R1885,
\[
 Y_0=a_0-qw+q^2cS+\sqrt2 hce,\qquad
 .48<Y_0<1.56,\qquad Y_0\le a_0+.0002 .
\]
Indeed \(qw\ge q^2 cS\) and \(a_0\le2.34-\pi/4\). Also \(k_*<1.20\).

In a vertical plane abbreviate \(n_\alpha=(\sin\alpha,-\cos\alpha)\), \(T_\alpha=(\cos\alpha,\sin\alpha)\). On a positive unit turn U is fixed and \(V=U+2n_\alpha\). On a negative turn V is fixed and \(U=V-2n_\alpha\). On a straight segment the centres translate with the point.

## Comparisons among the bridges

On any portion with nondecreasing angle of range at most \(\pi\), the interior centres have the ordinary convex supporting property. Their derivatives are nonnegative multiples of \(T_\alpha\). The projection on \(n_\gamma\) is maximal where the angle is \(\gamma\), by the sign of \(\sin(\gamma-\alpha)\). This proves the ordered estimates on one long branch and also on a short branch with \(T\ge a\).

For \(T<a\) the short branch first turns about \(V_0=(O,Z)\). Against its exterior centre all subsequent U on the straight or the final turn have the form \(V_0-2n_T+s T_T\) with \(s\ge0\). On the final horizontal segment the radius decreases further, increasing the projection of \(V_0-U\) on \(n_T\). In the opposite order an initial \(U=V_0-2n_\alpha\) with \(T\le\alpha\le a\) is compared with
\[
 V=V_0-2n_T+s T_T+2n_\gamma,\qquad T\le\gamma\le\pi
\]
on the straight and final bend. The vector \(n_\alpha+n_\gamma-n_T\) has nonnegative projection on \(T_T\). Its squared length is
\[
 1+2[(1-\cos u)(1-\cos v)+\sin u\sin v]\ge1,
 \qquad u=\alpha-T,\quad v=\gamma-T .
\]
On the final horizontal segment \(V_z=H+2\) already suffices. This proves the same-branch assertions. Reflection gives the opposite branch in the same plane.

For perpendicular upper branches, an exterior centre on the long first bend has horizontal radius at least \(A+2\min(h,\sin T_l)>2\). Here \(\sin T_l=(H-C)/b_l>.52\). On either branch, on a straight of inclination \(\alpha\ge\pi/2\) or its subsequent positive turn, the exterior centre projects on \(n_\gamma\) at least two beyond **every** interior centre of the perpendicular branch. Use the current angle \(\gamma\), the fact that the other centre has zero coordinate on this horizontal axis and height at most H, and that the straight ends at the interior centre \((m,H)\) or \((M,H)\). On the short branch the first negative bend has exterior radius O. If the straight starts at \(T<\pi/2\), that radius only increases up to the vertical tangent on the final turn. For a first positive short bend the exterior radius is at least \(Y_0+2\sin T>2\), since \(\pi/2\le a\le T<1.92\).

Compare next to the reflected lower branches, treating their U as below the upper V. On the upper short branch all V heights are at least Z. Lower U heights are at most \(-C_s\), and \(Z+C_s>2\). On the upper long branch for angles at least \(\pi/2\), the vertical separation is at least \(C+C_s=2hw>2\). Before that point the exterior radius is at least \(A+2h\). Lower long branches are perpendicular. A lower short U has radius at most \(\max(Y_0,M)\), since any first negative turn ends at radius \(O-2\sin T\), at most M if \(T\le\pi/2\) and at most \(Y_0\) otherwise. Use (2) and \(A+2h-Y_0=2(qw+h)\ge2\). This completes the comparisons by the J symmetry.

## The belt and its centres

The support proof (5) of R1777 applies here. Indeed on each turn the inward centres have diagonal coordinate at least \(P_0=\sqrt2 a_0+hce\), and they are within .0004 of the ideal segment with coordinates
\[
 (a_0+tz,\ a_0-tz,\ z),\qquad |z|\le h(w+qcS).
\]
The other turns have diagonal projection below \(P_0\), since their ideal coordinates in their own quadrants differ in magnitude by at most \(2q(w+qcS)\), with \(a_0-q(w+qcS)=B>.0646\). Both endpoint supporting planes hold by the original monotonicity and quadrant arguments. The intermediate directions now follow as in (5). In particular the belt-belt case of (1) holds at one. The two panel half spaces for interior centres are
\[
 h|x|-qz\le ha_0+\sqrt2 ce,\qquad h|y|+qz\le ha_0+\sqrt2 ce.
                                                               \tag{3}
\]
Their equalities hold at the long and short mouths respectively.

Every belt U has \(z\le C+.0003\), using its ruling height as in R1861, \(z\le h(w+qcS)+.0001\). If \(z>C\), then \(|y|>.064\): on a turn this follows from the ideal segment and on a high panel from the short mouth. A low panel cannot have \(z>C\).

## Exterior bridge centres against the belt

For the long branch up to the end of its straight use the current angle \(\gamma\in[\pi-a,T_l]\). The projection of \(V-(A,C)\) on \(n_\gamma\) is two. By (3) the projection of the belt U relative to \((A,C)\) is at most
\[
 (t\sin\gamma-\cos\gamma)(z-C).
\]
The coefficient belongs to \([0,1/h]\). Thus for \(z\le C\) the bound follows. For \(z>C\) add the squared transverse gap and use
\((2-.0003/h)^2+.064^2>4\).
The last turn and plateau are above \(H+2|\cos T_l|\) or at that level, so (2) suffices.

For short-branch V only portions up to the start of a final turn with \(T\ge\pi/2\), or up to the vertical tangent on that turn otherwise, need attention. Later heights are at least H. On the portions needing attention the radial coordinate of V is at least \(Y_0\). This is clear on the initial turn. On a straight at \(T\ge\pi/2\) its final radius is \(M+2\sin T>1.87\), and for \(T<\pi/2\) it is increasing. Also \(V_z\ge Z\).

Compare first with any belt U at \(z\le C_s\). Its projection into this section satisfies \(y\le Y_0+t(C_s-z)\). If \(y\le Y_0\), the mouth interior centre \((Y_0,C_s)\) is at least as close to V, so the same-branch comparison suffices. For \(y>Y_0\), the difference \((y-Y_0,z-C_s)\) has nonpositive projections on both \(T_a\) and \(n_a\). For a first positive bend and the subsequent straight the vector from the mouth interior centre to V has both projections nonnegative, since \(a\le\gamma\le T<1.92\). For a first negative bend the V projection on \(n_a\) relative to the same mouth centre is at least two, throughout the relevant portion, by the angle bound \(\gamma\le a\).

If \(z>C_s\), the belt U has \(|x|\ge p-.001\). On a low panel this follows from equality in the first plane (3), and on a turn from the ideal segment and \(a_0+t C_s\ge p\). A high panel is impossible. Its projection here satisfies \(y\le Y_0\) and \(z-C_s\le k_*+.001\). Comparing again with the mouth centre gives squared distance at least
\((p-.001)^2+(2-k_*-.001)^2>4\)
by (2).

## Interior long-bridge centres against the belt

The interior centres are on the segment from the low panel centre \((A,C)\) to \((m,H)\), or on the remaining flat. The first point already satisfies every belt support. It suffices to treat the small top segment \(0\le x\le m,\ y=0,\ z=H\) in those supports, apart from the cases with direct transverse separation.

Use a turn in the positive quadrant, with outward normal components
\[
 n_x=(\cos\phi+ch\sin\phi)/\sqrt2,\quad
 n_y=(\cos\phi-ch\sin\phi)/\sqrt2,\quad n_z=t(n_y-n_x).
\]
Its belt U satisfies
\(n\cdot U\ge a_0(n_x+n_y)\).
Indeed the diagonal coordinate is at least \(P_0\), and the residual transverse profile component \(m(u)-\sin\phi(u)\) from R1777 has the sign of \(\sin\phi\) by integration of \((1-\phi')\cos\phi\). The supporting lower bound also holds on both panels.

For \(n_x\ge n_y/2\) the top segment satisfies the support inequality. The case \(n_z\le0\) is immediate, and the remaining cases follow by linearity in \(n_x/n_y\) from \(tH+m<3a_0\). To check the latter, for \(q\le.60\) use \(t\le.75\). Above .60 use \(a>2.21,\ A>2.65,\ C<1.612\) in (2) of R1885 to obtain \(H<4.46\), with \(t<.981\).

For \(n_x<n_y/2\) on a turn, \(\tan\phi<-1/(3ch)\), so its profile coordinate \(u<-.32\), allowing the .0001 angle error. The expression for \(n_y\) is concave in this interval and at the two ends gives h and \(4/(3\sqrt{2}\sqrt{1+1/(9c^2h^2)})\), both above .714. The actual outer centre V now has
\[
 y_V\ge a_0-qw+.32q^2c+2(.714)-.0004>2
\]
by the ideal ruling \(v=qu+Y/c\). Use that \(-qw+.32q^2 c\) decreases on the interval. The high panel itself has \(y_V\ge O>2\). These transverse separations finish the long branch.

## Interior short-bridge centres against the belt

The radial coordinate y of this U is at most \(\max(Y_0,M)<1.56\), and \(z\ge C_s>0\). Thus all supports with \(n_x\ge n_y\) hold. For \(T\ge a\), also \(hy+qz\le hY_0+qC_s\), since the first turn has fixed U and the straight moves inward in this projection. The turn comparison below keeps the small profile excess near that plane.

For the high panel V the longitudinal position at the axial mouth is \((O,Z)\) in the section. The other high panel centres project to
\((O,Z)-u T_a,\ u\ge0\).
For \(T\ge a\) the high panel inequality just proved suffices. For \(T<a\) a short U on the initial turn is \((O,Z)-2n_\alpha\) with \(T\le\alpha\le a\). Its separation from the projected panel V along \(n_\alpha\) is at least two since \(\sin(\alpha-a)\le0\). For the following straight and plateau take \(\alpha=T\) in that projection.

### A whole ruling comparison for the turns

In fact for every short U we can compare with the infinite high-end ruling of exterior centres. In space this line is
\[
 (p,O,Z)+v(q,-q,h),\qquad v\in\mathbb R.                   \tag{4}
\]
For \(T\ge a\) an even stronger comparison with the interior centres on the same line shifted normally inwards by two follows from the panel plane. We need the comparison to (4) with some margin to allow a .0001 transverse variation of the profile. In this case use that every U is obtained from the mouth interior centre by a nonnegative combination of \(T_T\) and \((-1,0)\) in the section. For \(v\le0\) the x coordinate could shrink, but the projection on \(T_a\) of the other two coordinates relative to U is at most v. Here \(T_T\cdot T_a=\cos(T-a)>0\) and \((-1,0)\cdot T_a=q\). The projection on \(n_a\) is at least two. The squared distance is therefore at least
\[
 4+(p+qv)^2+v^2\ge4+c^2p^2 .
\]
For \(v\ge0\) use the x coordinate at least p and the same normal projection.

Now suppose \(T<a\). Then \(q>.15\). Indeed if \(q\le.15\), \(1.325<Y_0,\ a<1.722,\ h/(1-q)<1.164\) give at trial \(T=a\) the height
\[
 C_s+(L-\pi+a-Y_0)h/(1-q)<1.435+(4.682-1.325)1.164<5.35.
\]
Here \(b(a)>0\). But \(A<1.83,\ C>1.434\) in this range, so the long height in R1885 exceeds 5.38. Monotonicity rules out \(T<a\).

For \(.15\le q\le.70\) one has \(1.74<p<2.34\). Indeed
\(p=2.34-S/c+qw\), and \(S/c\) is convex, as a product of nonnegative increasing convex functions. The lower bound follows at the endpoints. The upper follows from \(S/c\ge\pi/4+q^2/2>qw\).

For an initial short interior centre or one on the subsequent straight write its coordinates as
\[
 (O,Z)-2 n_\alpha+u T_\alpha,\qquad u\ge0,\quad
 T\le\alpha\le a,
\]
with \(u=0\) on the first turn. Set \(s=\sin(a-\alpha)\), \(j=\cos(a-\alpha)\). The squared distance to (4), minus four, equals
\[
 p^2+u^2-c^2(qp-2s-uj)^2.                                  \tag{5}
\]
If \(2s\le qp\), then \(j\ge0\), since \(a-\alpha<1.88\) and \(qp/2<.82\). Bound the last square by \(\max(q^2p^2,u^2)\). Otherwise minimizing the quadratic over all real u gives the lower bound
\[
 \frac{s[4qp-(4-p^2)s]}{q^2+s^2}
 > \frac{.1305(.0716)}{1.49}>.006 .
\]
Indeed \(s>qp/2>.1305\) and \(4qp-(4-p^2)s\ge4qp-\max(0,4-p^2)>.0716\).

For the horizontal plateau of short centres project (4) to the xz plane. The distance is at least \(hp+q(H-Z)>2.05\). For \(q\ge.30\) use \(H-Z>1.81\) and minimize \(1.74h+1.81q\) at an endpoint. For \(.15\le q\le.30\) use \(h>.95,\ H-Z>3\). The latter follows from \(A<2.09,\ a<1.88,\ C>1.434,\ Z<2.002\) in the long height formula. Thus all short U lie at distance more than 2.001 from the line (4).

Finally project the turn V and short U orthogonally off the ruling direction. The plane coordinates are the diagonal and transverse profile coordinates of R1777. For U they are \(y/\sqrt2\) and \(-ch y/\sqrt2-\sqrt2 qc z\). For V they are
\[
 (P_0+\epsilon_p+2\cos\phi,\ \epsilon_D+2\sin\phi),
 \qquad
 \epsilon_p\ge0,\quad |\epsilon_D|\le e,\quad
 \epsilon_D=m(u)-\sin\phi(u).
\]
The first-coordinate excess \(\epsilon_p\) can be discarded since \(P_0>y/\sqrt2\). Temporarily discard \(\epsilon_D\) as well. The squared distance in this plane is then minimized at \(\phi=-\beta\), since the cross term is a positive multiple of \(\cos\phi\) plus a nonnegative multiple of \(\sin\phi\) on \([-\beta,\beta]\). This endpoint is precisely the projection of (4) up to its own discarded transverse excess. Restoring both transverse errors costs at most .0002 in distance. This proves the actual turn comparison, including normals arbitrarily close to the high panel normal.

## Positive width, smooth profiles and the normal map

All unit comparisons have now been made for the genuine belt and the limiting axial paths. Decreasing the radius from one to r gives a strict inequality in (1) for distinct points. Indeed equality in the triangle inequality would require both unit normals equal and the centre difference equal to minus twice their common normal, forcing the positions to coincide.

This strict comparison is uniform on compact families of separated pairs. The remaining issue is the diagonal as the width and regularization tend to zero. If a sequence of failing pairs has a common limiting position, the limiting motion is embedded by R1885. At a crossing the overlap is a common plane. On the belt away from the mouths use the genuine convex support inequalities, including for a small planar extension. Elsewhere both points belong locally to a single extruded path, extended straight backwards through the corresponding open panel. For two axial parameters at distance l on this smooth path, the curvature bound one gives chord length at least \(l(1-l/2)\), and absolute normal projection of the chord at either end at most \(l^2/2\), by integration of the tangent. The transverse translation only increases the squared distance and leaves this projection unchanged.

In particular the **ordered chord** bound
\[
 2r |n_i\cdot(P_j-P_i)|<|P_j-P_i|^2
\]
holds locally for distinct points. For the stronger ball-centre version (1) locally one may use the common normal coordinates of the extruded curve. Put \(s_0=(1+r)/2\). In a sufficiently short common graph neighborhood, normal offsets through both sides up to \(s_0\) are injective. Explicitly if the axial feet differ by l, their chord projects on the first tangent by at least \(l(1-l/2)\), whereas the other offset contributes at most \(s_0 l\), and the transverse coordinate is unchanged. The same graph therefore separates the interiors of the two opposite open balls of radius r for feet sufficiently close. For detail, in coordinates with the first tangent horizontal the curve is a graph on a fixed small interval with slope tending uniformly to zero as the interval shrinks. Each ball lies on its own side there by the ordered chord inequality, which applies to every point of that interval. Any common point of the two balls would approach the limiting foot as the feet approach one another, since the limiting closed balls are externally tangent. It would thus be in this graph neighborhood. The same argument excludes an additional external tangency for distinct feet: in the neighborhood both closed balls meet the graph only at their respective feet. This argument uses the full local graph of the extrusion, regardless of how narrowly it is cut.

Consequently a single sufficiently small choice of the R1885 parameters proves (1). The signed normal product through any smaller radius is regular by curvature and injective by the ordered chord inequalities: each point on a normal segment has its foot as the unique closest point among the constructed pieces. The missing faces can create new competing feet and must be checked separately.
