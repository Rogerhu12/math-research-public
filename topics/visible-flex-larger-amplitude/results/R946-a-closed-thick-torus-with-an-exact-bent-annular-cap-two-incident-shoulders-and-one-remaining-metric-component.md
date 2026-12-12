# R946. A closed thick torus with an exact bent annular cap, two incident shoulders and one remaining metric component

The surface below has two independent closed material periods. Its whole family is embedded with reach at least 1. Its fixed open grip has diameter greater than 7.9, its held-image displacement exceeds 7.32, and its initial diameter is less than 32.2. The final diameter is less than 26.4 while the initial diameter exceeds 29.2. These estimates account for the complete moving image and all ambient reflections. All transverse and mixed metric entries agree with the actual initial metric. A flat material cap bends through its complete width and around its entire annular period, with both boundary curves and both Cartesian two-jets realized by the neighboring pieces. Both incident shoulders on the two S-shaped arms have all three metric entries exactly. The remaining longitudinal metric error elsewhere on this particular closed torus is large. We give its exact expression and explain why pursuing only planar meridians in the same moving frames cannot remove it.

## A closed moving frame with actual normal disks of radius 3.2

Take the two end planes perpendicular to the horizontal unit vector $e_x$; $e_y$ is the original axis perpendicular to the $xz$-plane. A softened constant-speed turn through an angle $b>0$, with radius $R$ and overhead $e>0$, has length $Rb+e$. Its angular speed on each end interval of length $e$ is the increasing or reversed $S_5$ clock divided by $R$, and it is $1/R$ in between. Here $S_5(z)=10z^3-15z^4+6z^5$ on $[0,1]$, clamped outside. The speed reaches the stated total turn because the two easings each have half the constant-turn mass. For every nonnegative $f$ the excess of the actual integral $\int f(\theta)\,dv$ over $R\int_0^bf(\theta)\,d\theta$ is between zero and $e\sup f$. This follows by integrating $1-R|\theta'|$. The same estimate applies to a descending traversal, with positive arclength.

On one open arm take arclength $v$ in increasing horizontal direction. Its terminal angular function $\Theta$ goes $0\to1.30\to0\to-1.30\to0$, using four such turns of $R_a=3.30,\ e_a=.01$, with a straight interval of length 2.10 at each of the two signed extremes. Use the reflected clocks on the second half, so $\Theta$ is odd about the arm midpoint. Its actual length is $S=4(3.30\cdot1.30+.01)+4.20=21.40$. Initially the two arm curves in the $xz$-plane, both read in increasing $x$, have tangent $(\cos\theta,0,\sin\theta)$, $\theta=\Theta/8$. They differ by a vertical translation of size $h_e$. Turn from the upper to lower arm on the right by a clockwise softened plane semicircle of radius $R_e=4$, overhead $e_e=.001$. Its endpoints have precisely the same abscissa by the symmetry of its stop clock. Its vertical drop $h_e$ lies in $[8,8.001]$. Use the congruent opposite semicircle on the left. The arm end heights agree by the odd clock. These connections give a regular closed oriented plane curve $\gamma_0$ in its original arclength $s$, traversing the upper arm to the right. Write its positive cap frame as $T_0,U_0,N_0$, with $N_0=e_y,\ T_0\times U_0=N_0$. Then $U'_0=k T_0,\ T'_0=-kU_0$, defining signed $k(s)$. The upper and lower have opposite $k$ at corresponding $v$.

Put $\chi(t)=\arccos(1/8)S_5(t)$, $m=\tan\chi,\ A=\sec\chi$, $0\le t\le1$. Set $\lambda=m k$ on the two long arms and $\lambda=0$ on the semicircles. The real clocks make the piecewise definitions agree at their zero-curvature end jets. Transport the orthonormal frame and the actual cap reference curve by
\[
 U'=kT,\qquad N'=\lambda T,\qquad T'=-kU-\lambda N,\qquad \gamma'=T. \tag{1}
\]
Keep the entire right semicircle in its original pose. On the upper arm the increasing-$v$ tangent equals
\[
 (\cos(A\theta),\ -m\sin(A\theta)/A,\ \sin(A\theta)/A).
\]
The lower arm, read also in increasing $v$, has the opposite sign on the middle component and the same other two. To verify these identities, $N-mU$ is constant on each arm, and $T,(U+mN)/A$ rotate through its signed angle $A\theta$ with the stated starting frame at a horizontal tangent. At the other end $\theta$ returns to zero, so the full frame returns exactly. The two vertical and axial integrals of the sine vanish on each full arm. Thus both require the very same left translation $\Delta(t)e_x$, where
\[
 X_t=\int_0^S\cos(A\theta)\,dv,\qquad \Delta=X_0-X_t .
\]
The left semicircle and its frame are that translate of their original values. This explicitly closes all position and frame periods of (1). There is no angular scaling of a circular coordinate around a full turn.

At the endpoints of the phase, the softened-turn estimates give
\[
 \begin{split}
 X_0&\ge 4(3.30)8\sin(1.30/8)+4.20\cos(1.30/8)>21.22,\\
 X_1&\le4(3.30)\sin1.30+.04+4.20\cos1.30<13.891,\qquad
 \Delta(1)>7.329.                                                    \tag{2}
 \end{split}
\]
The strict last bound also follows with $\sin x\ge x-x^3/6,\cos x\ge1-x^2/2$ at $x=1.30/8$ and $\sin1.30<.964,\cos1.30<.268$.

Every $\gamma_t$ has injective open normal disks of radius 3.2. Each arm is a planar graph in its own plane through the $x$ direction, with absolute spatial curvature $A|k|\le1/3.30$. Every in-plane signed parallel at $|b|<3.2$ has positive speed multiplier, is still a graph, and starts and ends in the same true end planes since the endpoint tangent is horizontal. The parallels are strictly ordered at fixed horizontal abscissa: the derivative of their ordinate with respect to signed offset is $\pm1/\cos(A\theta)$. The direction perpendicular to the arm plane is constant and has zero $x$-component. Decomposing a normal disk into those two directions proves injectivity within the whole arm tube. In $xz$ projection the two base arms are graphs with the same ordinate function, separated vertically by $h_e$. The absolute slope is at most $\tan(1.30)/8<.46$, since $\tan(A|\theta|)/A$ increases with $A$. The distance between any points in the two projected graphs is at least $h_e/\sqrt{1+.46^2}>7.26$. Indeed for two labels the initial vertical separation at equal abscissa is at most their vertical difference in absolute value plus .46 times their horizontal difference. This prevents intersection of their 3.2 disks.

On either end, splitting its semicircle at the vertical tangent gives two graph quadrants. Their signed planar parallels have positive multipliers since $3.2<4$. In these parallels the height is monotone through the open whole semicircle, with horizontal extremum at the symmetry midpoint. At fixed height, where such parallel graphs overlap, their horizontal derivatives with respect to signed offset have the same strict sign, with magnitude $1/|\sin\theta_e|$ for semicircle angle $\theta_e$. This proves ordering throughout their common height range; each signed parallel starts and ends on the same end plane, with heights strictly nested at the corresponding endpoints. One may also close each signed semicircle by the segment in its end plane between its endpoints; the resulting convex half-ovals are nested by their monotone tangent support levels. The full normal disks add the common direction $e_y$. Their interior lies in the exterior open half-space of this end plane, whereas the arm disks have interior abscissas between the two end planes. Only the single common material disk occurs on each actual join. The two ends occupy disjoint exterior half-spaces. This proves the asserted center-curve tube for every phase.

## A closed physical section and the two incident cap shoulders

In the moving normal plane use coordinates $r,q$ for $U,N$. First specify a nearly horizontal top traversal on $-.24\le v\le .24$. Its original unit tangent is $(\cos\beta,\sin\beta)$. There is one nonpositive bump of $\beta$ on each interval $(-.20,-.10)$, $(.10,.20)$; elsewhere $\beta=0$. On either interval use $\beta=-10^{-4}\,64z^3(1-z)^3$, where $z\in(0,1)$ is the normalized local coordinate. Thus $|\beta|\le10^{-4},|\beta'|\le.012$, and the first two derivatives are zero at the ends of the bumps. The material annular cap is the entire interval $[-.10,.10]$ swept around the full $s$-period. Each of its two edges has a nonconstant incident material shoulder of width .10, with both signs of $\beta'$ on its interior.

On this entire top traversal put
\[
 \varphi=\chi-\arccos(\cos\beta/A),\qquad
 r_t(v)=\int_0^v \cos\varphi\,dw,\qquad q_t(v)=\int_0^v\sin\varphi\,dw. \tag{3}
\]
At $t=0$ set $\varphi=\beta$. On the cap itself $\varphi=0,\ r_t=v,\ q_t=0$, including at positive $\chi$. Everywhere $-|\beta|\le\varphi\le0$; this follows by comparing the cosines of $\chi$ and $\chi+|\beta|$ with $\cos\beta/A$. Differentiation at $m>0$ gives
\[
 \varphi_v=-\frac{\sin\beta}{\sqrt{m^2+\sin^2\beta}}\beta_v,
 \quad |\varphi_v|\le|\beta_v|,\qquad
     r_t+m q_t=r_0 .                                                  \tag{4}
\]
The last identity follows from $\cos\varphi+m\sin\varphi=\cos\beta$ and the common value at $v=0$. Spatial $C^2$ continuity of the integrated curve through $t=0$ includes the exact zeroes of $\beta$: on compact subsets where $\beta<0$ the derivative tends to $\beta_v$ uniformly, and on shrinking neighborhoods of the zero set $\sup|\beta_v|\to0$. In particular the thin shoulders are present in one fixed material metric and keep their actual width as time and any discretization vary.

At the positive end of the top section attach a clockwise softened semicircle of radius $R_c=1.06$ and overhead $e_c=.001$. Its tangent starts in increasing $r$, its terminal tangent points in decreasing $r$, and its displacement is precisely vertical with drop $h_c\in[2.12,2.121]$. Next traverse the negative of the entire top tangent itinerary in the same order and then the negative of the entire right semicircle tangent itinerary. The four parts have exactly cancelling position increments. They form one closed unit-speed profile in original material arclength $u\bmod P$. All tangent and curvature data agree at the four ends of the parts. This prescription also fixes the location of every point, by integrating from the common cap midpoint $(0,0)$; no recentering depending on the angular label is used.

Some quantitative facts about the complete profiles will be needed. On the top $|q_t|<.000025,\ |r_t|\le.24$. The unperturbed circle arc of the right return, starting at the same point, differs from its actual softened arc at the corresponding angle by at most .001: integrate the unit tangent against the nonnegative excess measure of total .001. The ideal circle center has coordinates of size at most .24 in $r$ and at most $1.060025$ in $q$. For the left return use the upper left endpoint and the reversed lower-to-upper arc; the same estimate applies. The opposite top path is a translation of its negative, whose ordinate differs from $-h_c$ by at most .000075. Thus throughout,
\[
 \sqrt{r_t^2+q_t^2}<2.16,\quad |r_t|<1.302,\quad
 -2.122<q_t<.001,\quad
 \sup_u|(r_t,q_t)-(r_0,q_0)|<.0004 .                                \tag{5}
\]
For the last bound the two top unit velocities differ by at most $10^{-4}$, the two semicircle velocities are unchanged, and the full top and opposite-top lengths sum to .96. Starting at their common midpoint gives the displayed conservative estimate.

The signed normal coordinates of each plane profile are injective for all offsets of absolute size below 1. On each near-horizontal traversal the signed parallels preserve their strictly monotone $r$ and are ordered by the offset at fixed $r$, with derivative of the transverse ordinate of magnitude $1/|\cos\varphi|$. Each endpoint tangent is horizontal, so the endpoint abscissas are independent of the signed offset. The upper and lower offset families do not meet, since their original vertical gap at all abscissas of overlap is at least $2.12-.0002>2$. The two return families are in the corresponding exterior $r$-half-spaces, as in the 4-radius semicircles above, now with curvature bound $1/1.06$. They are internally ordered by the same signed-parallel graph argument. Shared endpoints are the same single material point. These facts also prove simplicity of the zero-offset closed profile.

## Both periods, whole radius and all mark-independent geometry

Define on the product of the two actual material circles
\[
             F_t(s,u)=\gamma_t(s)+r_t(u)U_t(s)+q_t(u)N_t(s).          \tag{6}
\]
Its derivatives are $F_s=W_t T,\ F_u=r'_t U+q'_t N$ with $W_t=1+k r_t+\lambda q_t$. Since $\sqrt{k^2+\lambda^2}\le1/3.30$ on the arms and it is at most $1/4$ on the ends, $W_t>1-2.16/3.30>0$. This gives a genuine immersion with $g_{uu}=1,\ g_{su}=0$ globally. Both position periods and the strong spatial $C^2$ dependence follow from the two independent constructions. For the unit normal take either of the two consistent signs of $-q_t' U+r_t'N$. The signed $h$-offset therefore remains in the same center-curve disk with coordinates $(r_t-hq_t',q_t+hr_t')$. For $|h|<1$ their norms are strictly less than $3.16<3.2$, and equality of offsets first forces the same centerline label and normal coordinates, then the same profile label and $h$ by the proven normal ordering. Every point of distance below 1 from this compact regular surface has a nearest point and its shortest segment is normal to the surface. Injectivity of these normal coordinates proves embedding and reach at least 1 on the whole phase interval.

Here are explicit diameter and image bounds. Put $Z_e=h_e/2$ and use coordinates centered halfway between the current end planes, the arm endpoints being at $z=\pm Z_e,\ y=0$. Initially the additional vertical excursion of an arm above its endpoint ordinate lies between zero and 1.05. The bound follows from the two positive-angle ramps and one plateau:
\[
       2(3.30)8(1-\cos(.1625))+.02\sin(.1625)+2.10\sin(.1625)<1.05 .
\]
Hence the initial arm centers have planar distances at most $\sqrt{(X_0/2)^2+(4.001+1.05)^2}<X_0/2+4.002$. Each original semicircle also lies inside that last circle: its comparison with the ideal 4-radius semicircle at the same angle costs at most .001, and the center height differs from the ideal by at most .0005. Initially $N=e_y$; the planar displacement in (6) is consequently at most 1.302 and the full axial width is less than 2.123 by (5). Thus
\[
  29.2<X_0+8\le D_0
       \le\sqrt{(X_0+2(4.002+1.302))^2+2.123^2}<32.2.               \tag{7}
\]
The lower bound uses the two actual $u=0$ cap traces at the horizontal extrema of the end semicircles; their protrusion on each side is at least 4 by the positive excess-turn integral on the first quarter.

At terminal time the transverse excursion inside the tilted plane of an arm is below $2(3.30)(1-\cos1.30)+.02\sin1.30+2.10\sin1.30<6.90$. Its $z$ component is divided by 8, and its $y$ component is at most 6.90. The terminal arm centers have distance at most $\sqrt{(13.891/2)^2+(4.001+6.90/8)^2+6.90^2}<11$. Both end centerlines have distance at most $13.891/2+4.002<11$. Adding (5) gives $D_1<26.32$. For any ambient rigid motion, including a reflection, the Hausdorff distance is at least $(D_0-D_1)/2>1.44$.

For the held-image test keep the actual right semicircle fixed. On that end (6) over the cap material interval is literally its initial planar annulus, since $r_t=u,\ q_t=0$ there. This open grip has diameter at least 8 in the limit along interior labels near its two endpoints, hence greater than .2 times (7). On the left end the centerline and its whole frame translate by $\Delta e_x$. The abscissa of each point on this end changes by $\Delta$ up to .0004 by (5). The arm points cannot have an abscissa outside the two end planes, by the full disk argument, and the two end tubes are in opposite exterior half-spaces. Each left end contributes points strictly to the left of its end plane, for example its middle-angle point of the true $u=0$ cap. The leftmost abscissa of the *whole* compact surface is therefore its left-end minimum at both times. Its increase is more than $7.329-.0004>7.32$. Any original point realizing that old minimum has at least that distance from every terminal point by horizontal projection. This gives $\delta_{\rm hold}/D_0>7.32/32.2>.2273,\ \operatorname{reach}/D_0>1/32.2>.0310$.

## The true cap rays, incident shoulders and remaining physical cost

On the full cap (6) is $\gamma_t(s)+u U_t(s)$. The actual material coordinates are those of the initial plane annulus $\gamma_0(s)+uU_0(s)$. Its metric and its end poses follow directly from $U_t'=kT_t$; all its ruled segments are the images of the true original straight normals in the disk plane. Each such segment meets the second material rim after length .20. Over both rims and the entire intervening annulus $1+ku\ge1-(1/4)(.10)>.97$; extending across either whole .10 incident material shoulder also stays strictly below any angular focal distance. In particular on a focusing part the zero of $1+ku$ is at absolute normal distance at least 4, while the maximum absolute normal coordinate on the cap is .10. Full cap normals are $N_t$ and their angular derivative is $\lambda T_t$, including the genuinely moving portions where $\lambda\ne0$. This is a finite, generally nonplanar, developable annulus whose two real rim jets join a single closed material surface.

Relative to the actual $F_0$, the only unpaid scalar is explicitly
\[
 \left|\frac{(1+k r_t+\lambda q_t)^2}{(1+k r_0)^2}-1\right|.          \tag{8}
\]
On all arms throughout the upper material traversal (4) sets it identically to zero. In particular the two .10-wide incident shoulders, not merely the two edge curves, pay both remaining angular equations there through every finite phase. They include genuine open positive and negative Gaussian parts. In the initial metric $W_0=1+k r_0$, and $K=-W_{0,uu}/W_0=k\sin\beta\,\beta'/W_0$. The angular curvature is nonzero on the ramp interiors, and $\beta'$ changes sign inside each actual bump. On both entire semicircular angular returns (8) vanishes on the complete cap, since $r_t=r_0=u$ there. The Cauchy position and both spatial jets, including the second normal derivative from both neighbors, are those of (6) on the shared material labels. In particular the end normal is not supplied by attaching a separate plane after bending the arm.

There is a substantial finite longitudinal discrepancy at the opposite top traversal, where $q_t$ is near $-2.12$. On a terminal positive constant-rate angular ramp $k=1/(8\cdot3.30),\lambda=\sqrt{63}\,k$, and at the opposite cap midpoint $|r_t-r_0|<.0004,\ q_t<-2.119$. Hence $W_0-W_t> .63$, even though both other metric factors remain exact. Positive normal radius, large image motion and exact two-sided local gluing hold on this *same* closed field. Equation (8) is not a residual that decreases by evaluating this fixed field on a finer mesh.

There is also an exact obstruction to removing (8) merely by substituting different unit-speed closed plane profiles in these same cap frames. At one active $k\ne0$, full equality, with the orientation fixed continuously from time zero, would require $r_t+m q_t=r_0$ on the entire material circle. Its orthogonal complementary coordinate $J=-m r_t+q_t$ then obeys $(J')^2=A^2-(r_0')^2\ge m^2>0$, impossible for a periodic real function. This obstruction includes profiles allowed to vary with angular label while remaining in the same true normal disks. Write $c(s,u)=(r(s,u),q(s,u))$. The first two metric conditions are $|c_u|=1,\ c_s\cdot c_u=0$ because the additional angular derivative in (1) is parallel to $T$. Thus $c_s=Vn$ in the plane, where $n$ is the quarter turn of $c_u$. Differentiating $|c_u|^2/2$ in $s$ gives $-\kappa_c V=0$ for the signed planar curvature $\kappa_c$. Where $V\ne0$, the section is locally a straight unit-speed segment throughout a neighborhood in both variables, hence $c(s,u)=a(s)+u b(s)$ there. At fixed $s$ this makes $V$ affine in $u$ on each connected component of $\{V\ne0\}$, by local agreement of the affine functions. The component cannot be the full circle, since then the entire regular section would be straight. At its two ends $V=0$, impossible for a nonzero affine function. Therefore $c_s=0$ everywhere, and the preceding periodicity obstruction applies. This argument is due to the independent review of the closed profile.

The unpaid region consequently requires a physical change beyond planar normal sections with these fixed frames. Nonplanar cross sections or angularly varying Cartesian corrections must again pay their true mixed and longitudinal equations and normal radius. This construction supplies a single closed reference and finite moving cap with its incident curved shoulders for such a problem, without changing the initial metric with resolution.
