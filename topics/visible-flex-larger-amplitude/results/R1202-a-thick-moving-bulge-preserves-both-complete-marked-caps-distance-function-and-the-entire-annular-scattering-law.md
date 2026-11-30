# R1202. A thick moving bulge preserves the exact distance function of both complete marked caps and the whole annular scattering law

We design a different fixed initial metric. Its finite positive and negative curvature is carried by a smooth rotational bulge on a cylindrical return. Moving the bulge through a finite axial interval, without changing total cylindrical length, gives a family with all of the following properties on the *same physical images*.

* The whole signed reach is at least $1$. The original diameter is below $9.7$, the lower open grip has diameter $2.26$, the held displacement exceeds $2.00$, and the terminal image is noncongruent even allowing reflections.
* Every intrinsic distance between **arbitrary marked points in the union of the two complete outer caps** equals its original value, including different caps, different azimuths, and routes allowed to revisit either cap. The entire through-annulus angular return and length action agree for every through momentum. All integrals of functions of the rotational radius against meridian length agree. The full surface area and the entire distribution of each local curvature quantity against area agree as well.
* In one marking the pointwise area form and the mixed metric row are original everywhere. In another marking the full first form is exact on the entire curved bulge, both complete rounded caps, and all its nonzero-curvature material. In the latter marking the residual is only the axial row in two geometrically cylindrical regions. The two statements concern different marks of the same images.
* A complete exact marked isometry is still excluded for this prescribed moving image: the intrinsic distance from the fixed lower rim to the *set where Gaussian curvature is negative* changes from $.04$ to $3.09$. Equality of the full two-cap distance data is not equality of the interior metric.

No previous waist or cap reach number is used. All constants are fixed below before phase or material refinement.

## 1. Actual closed meridian and frozen initial geometry

Use a rotational surface $(r\cos\theta,r\sin\theta,Z)$ and true meridian arclength $s$. Its velocity in $(r,Z)$ is $(\sin\beta,\cos\beta)$. A unit-speed positive turn from angle zero to $A$ with allowable radius $R$ uses a fixed ease $e=.003$, length $d=RA+e$, and
$$
 \psi(0)=0,\qquad
 \psi'(u)=Q(u/e)Q((d-u)/e)/R,\quad 0\le u\le d,
$$
where $Q(t)=10t^3-15t^4+6t^5$ on $[0,1]$ extended constantly by zero and one. The two end eases cost exactly $e$ in integrated speed, hence $\psi(d)=A$. All needed angle derivatives vanish at the ends. The nonnegative measure $dE=du-R\,d\psi$ has mass $e$. Thus a turn with velocity $(\sin\psi,\cos\psi)$ has displacement
$$
 (R(1-\cos\psi),R\sin\psi)+\int_0^u(\sin\psi,\cos\psi)\,dE.       \tag{1}
$$
This is a regular integral formula, not a circular polygon substitution.

Let $a=1.13,\ R=1.03,\ A=\pi/2-.01,\ k=.20,\ D_s=3.05$. Starting on the baseline radius $a$, the lower half of the bulge is a turn $0\to A$, a straight meridian of length $k$ at angle $A$, then its time-reversed angular itinerary $A\to0$ using the same turn. It ends at the outermost radius $b$ and half-height $B$ above the start. The upper half is its reflection about that height, now moving upwards and ending at radius $a$ with vertical tangent. Write $L_b=4(RA+e)+2k$ for the true full material length. From (1),
$$
\begin{split}
 2R(1-\cos A)+k\sin A&\le b-a\le 2R(1-\cos A)+k\sin A+2e,\\
 2R\sin A+k\cos A&\le B\le2R\sin A+k\cos A+2e .
\end{split}
$$
In particular $2.238<b-a<2.247$ and $2.061<B<2.069$. The inclination stays strictly below $\pi/2$ in absolute value. The axial-to-arclength coordinate is therefore regular on every part of this genuinely outward bulge.

Use lower and upper end rounds of unequal radii $R_-=1.02,R_+=1.04$. Each bends from the vertical cylinder to a horizontal plane by a turn of magnitude $\pi/2$ using the same ease $e$. In the top round $\beta=-\psi$, so its radius is $a-R_+(1-\cos\psi)-\int\sin\psi\,dE$, and its height increase is between $R_+\sin\psi$ and $R_+\sin\psi+e$. The bottom round has the reflected construction with $R_-$. Fill the two tip planes by their true flat disks. The lower disk radius is in $[.107,.11]$ and the upper is in $[.087,.09]$. At each disk join the meridian has horizontal unit tangent and zero curvature; continuation by the plane matches all required two-jets in a Cartesian disk chart. At the cylindrical ends the inclination and curvature again vanish. The two caps comprise these filled disks and the full end rounds, and their physical positions and all their material labels will be fixed.

Use the lower cap's cylindrical rim as origin of the middle meridian coordinate $s=0$. At zero phase there is a lower cylinder of length $.04$, the complete bulge, then an upper cylinder of length $D_s+.10=3.15$, terminating at the upper cap's cylindrical rim. At phase $t$ let $p=D_st^2$. The two cylinder lengths become $.04+p$ and $3.15-p$. The same curved profile is translated by $p$ in meridian arclength and physical height. Thus the entire middle interval $[0,L_m]$, $L_m=.04+L_b+3.15$, has fixed material length, the two real cap planes stay put, and the associated moving $r_t(s)$ is $a$ off this translated bulge. This fixes the reference metric
$$
                    g_0=ds^2+r_0(s)^2d\theta^2
$$
on the middle and on the two rounds, extended in ordinary planar coordinates on the two end disks. Marking the middle by the same $s,\theta$ at all phases first gives $g_t=ds^2+r_t(s)^2d\theta^2$. The translating pieces agree to the needed orders on their joins; this is strong $C^2$ dependence through zero and through every intermediate phase. Embeddedness follows directly from the strict height increase on each nonplanar meridian and positive radii, with a single disk at either extreme height.

## 2. Global radius and image measurements

The principal meridian curvature is $|\beta'|\le1/\min(R,R_-,R_+)<1$. On the middle $r_t\ge1.13$. On a polar round $r\ge a-R_\pm-e+R_\pm\cos\psi>R_\pm\cos\psi$; hence $r>|\cos\beta|$ everywhere on the nonplanar part. For a signed normal distance $|\ell|\le1$, offset coordinates on the open rotational side are
$$
         r_\ell=r+\ell\cos\beta,\qquad Z_\ell=Z-\ell\sin\beta .
$$
They have $r_\ell>0$ and $Z_\ell'=(1-\ell\beta')\cos\beta>0$ in the interior. The two tip joins remain regular as parametrized by radius. Thus each signed offset has exactly one circular section per interior height and the corresponding two extreme disks. For a height in the overlap, $\partial_\ell r_\ell|_{Z_\ell}=1/\cos\beta\ge1$. Its admissible height interval expands by inclusion with $\ell$ (bottom shifts down and top up). Taking one-sided limits at a filled tip proves that every outside offset section is strictly outside the entire smaller disk there. Distinct offsets are disjoint, each is embedded, and the whole signed normal parametrization is regular and one-to-one. Every point of distance less than one has a nearest normal foot; these results give uniqueness and reach at least one.

For the diameter estimates place the start of the initial bulge at height zero. The lower tip is above $-1.0631$ and the upper tip below $2(2.069)+3.15+1.0431<8.332$. Points off the bulge have radius at most $a$, and bulge points have height in $[0,2B]$ and radius below $3.377$. Two off-bulge points are at distance less than $\sqrt{2.26^2+9.396^2}<9.67$. A mixed pair is at distance less than $\sqrt{(3.377+1.13)^2+8.332^2}<9.48$, and a pair on the bulge is at distance less than $\sqrt{(2\cdot3.377)^2+4.138^2}<7.93$. Hence $D_0<9.7$ and the full tube exceeds $.1D_0$. The whole lower cap including its radius-$a$ cylindrical rim is a fixed closed grip with nonempty interior and diameter at least $2a=2.26>.2D_0$.

Use as held witness a meridian point at the initial peak $(b,B)$. All terminal points off the bulge have radius at most $a$ and therefore distance at least $b-a>2.238$. On the terminal first turn compare the actual meridian to the circular turn about $(a+R,D_s)$ using (1); the entire positional error in Euclidean norm is at most $e$. The initial point relative to that center is $(C,-D)$ with $C=b-a-R>1.20$, $D=D_s-B>.98$. The new circular radius vector is $R(-\cos\psi,\sin\psi)$. Consequently the distance exceeds
$$
       \sqrt{1.20^2+.98^2+R^2+2R(.98)}-e>2.33
$$
since $C\cos\psi+D\sin\psi\ge\min(C,D)$ on $[0,A]$. For the entire rest of the terminal bulge the vertical separation alone is at least $D_s+R\sin A-B>2.00$. Revolving the point or its competitors cannot reduce below the meridian minimum because the transverse distance between circles of radii $r_1,r_2$ is at least $|r_1-r_2|$. Thus the whole held distance exceeds $2.00>.2D_0$. The only plane disks open in the image lie on the two flat ends: a nonhorizontal plane section of any other open plane would force a straight segment on a horizontal circle. The two maximal end disks have different radii, so a rigid congruence would have to preserve each individual disk and its plane. It would then preserve the axial height from the lower plane. The unique maximum-radius circle has moved by $3.05$ in that height. This rules out every congruence, even including reflection; compactness gives $\delta_E>0$.

## 3. The entire intrinsic boundary distance and through scattering

For every continuous test function $F$,
$$
 \int_0^{L_m}F(r_t(s))\,ds=3.19 F(a)+\int_0^{L_b}F(r_b(u))\,du.       \tag{2}
$$
Here $r_b$ is the same true bulge with its own arclength starting at zero. The two cylinders simply exchange a length $p$. Thus the same identity holds for all bounded measurable functions of the local meridian jet, with their legitimate arclength derivatives, by translation and finite additivity. In particular the integral with area $2\pi r\,ds$ of any function of the two principal curvatures is unchanged; the known cap terms are constant. Local spatial position itself was not included in this testing class.

A unit-speed through geodesic on the annulus has conserved signed angular momentum $q=r^2\dot\theta$, since its metric is independent of $\theta$. Taking the positive meridian orientation, all through values have $|q|<a$ because the cylinder is a nonempty open interval of radius $a$. Conversely every such $q$ has a global through geodesic from every angular starting point by direct quadrature. Its travel time, signed unwrapped angular return and reduced action are respectively
$$
 T(q)=\int_0^{L_m}\frac{ds}{\sqrt{1-q^2/r_t^2}},\qquad
 \Phi(q)=\int_0^{L_m}\frac{q\,ds}{r_t^2\sqrt{1-q^2/r_t^2}},\qquad
 I(q)=\int_0^{L_m}\sqrt{1-q^2/r_t^2}\,ds.                              \tag{3}
$$
All three are independent of $t$ by (2). These are full return data including travel time, output angle and output tangent. Both end tangent frames at the radius-$a$ cylinder are the same for all phases. The geodesics with $|q|=a$ tangent to the cylinder stay at constant cylinder height and do not traverse it. The reversed meridian return is given by the same formulas with reversed incidence. The function $\Phi$ is odd and strictly increasing, since its integrand has positive derivative in $q$, and tends to infinity at the positive endpoint and minus infinity at the negative endpoint by the positive total cylinder lengths.

We identify actual point-to-point distances in the annulus, including arbitrary competitors with backtracking, and then inside the capped sphere. In the same boundary circle the distance within the annulus equals $a$ times the least angular separation, since $r_t\ge a$ and the circle itself attains this value. For crossings of the annulus with given angular lift $\Delta$, take the unique $q$ with $\Phi(q)=\Delta$. In tangent-vector notation the inequality
$$
 \sqrt{\dot s^2+r_t(s)^2\dot\theta^2}
 \ \ge\ \sqrt{1-q^2/r_t(s)^2}\,|\dot s|+q\,\dot\theta
$$
is Cauchy--Schwarz with a unit dual vector. Integrating a crossing gives the lower bound $I(q)+q\Delta$ even with repeated values of $s$, since the nonnegative first integrand is an absolute-value primitive bound. The monotone crossing in (3) attains equality exactly. The resulting length is even and strictly increasing in $|\Delta|$ for $\Delta\ne0$: differentiation uses $I'(q)=-\Phi(q)$, leaving derivative $q$. The least unwrapped angular separation therefore gives the actual distance between arbitrary marked points on opposite rims. All pairwise distances between the annulus boundary points, as measured inside the annulus, agree exactly for every phase.

To pass to the union of both complete caps, give each actual cap its intrinsic length metric including the end round, then glue the two caps to the annulus along their respective true labelled circles. A path with finitely many transverse crossings gives a chain of lengths in fixed caps and of distances between annular boundary labels. Conversely any such finite chain is achieved to any positive error by concatenating paths in the pieces. The infimum of these chain lengths is the sphere distance for any cap endpoints. Indeed, piecewise smooth paths transverse to both smooth interior circles away from endpoints are length dense: approximate in finitely many regular charts by piecewise smooth paths, perturb each compact segment by arbitrarily small $C^1$ perturbations fixing endpoints to make crossings transverse, and choose one-sided transverse short segments at endpoints lying on a rim. Transverse intersections on these compact subsegments are finite. Alternatively a tangent segment along a circle is already measured by the matching boundary length. Thus there is no implicit restriction forbidding routes from returning to a cap or changing their angular winding. Every marked cap-to-cap and every marked same-cap distance inside the entire shell agrees exactly with the original one. In particular any obstruction based only on those marked distances, or the through angular and travel data in (3), vanishes on these images.

## 4. Three choices of marks, one remaining internal obstruction

The ordinary common arclength mark on the whole middle pays $g_{ss}=1$ and $g_{s\theta}=0$ exactly. Its angular discrepancy is macroscopic. The old bulge maximum has label $s_* = .04+L_b/2$. At terminal phase this label lies at $u=L_b/2-3.05<.38$ of the first turn. Since $\psi(u)\le u/R$, (1) gives $r_1(s_*)\le a+R(1-\cos(.38/R))+e<1.21$, whereas $r_0(s_*)=b>3.368$. Thus $g_{1,\theta\theta}/g_{0,\theta\theta}<.13$ there.

The area-preserving mark is instead
$$
 J_t(x)=\int_0^x r_t(v)\,dv,\qquad x_t(s)=J_t^{-1}(J_0(s)).
$$
It is single valued on the full fixed material interval since $r_t\ge a$ and (2) fixes the endpoint. It equals $s$ near both fixed cap rims, since both are true radius-$a$ open collars. Its material derivative is $r_0(s)/r_t(x_t(s))$. Hence the pointwise area form, the zero mixed row and both cap two-jets all agree for the whole family in this marking. The two diagonal relative factors are reciprocals; this does not make either one unity. Dependence is strongly $C^2$ by the nonvanishing density and the smoothly moving profile.

For a different mark choose nonnegative smooth densities $\rho_-$ supported inside $(0,.04)$ and $\rho_+$ supported inside $(.04+L_b,L_m)$, each with unit mass, with $\sup\rho_+<1/3.05$. Such a right density is obtained with a plateau of height one after end gaps $.01$ and two eases of width $.02$, then normalizing by its mass $3.11$. The extended quintic $Q$ suffices for the required regularity; a smooth ease with the same symmetry gives the stated smooth density. The left density can be any positive interior bump with unit mass. Set
$$
 y_t(s)=s+p\int_0^s(\rho_-(v)-\rho_+(v))\,dv .                       \tag{4}
$$
This is an increasing diffeomorphism of the complete interval with true fixed open end collars and $y_t=s+p$ throughout the bulge and adjacent interior collars. Thus the **entire bulge** as a marked material subset has exactly its original spatial two-jet translated by $p\,e_z$ (including zero phase). Both marked caps have their original two-jets unchanged; the two cylindrical leftovers have their original constant radius and zero mixed row. Therefore the angular and mixed metric rows are exact on the whole shell and the meridian row is also exact throughout all nonzero-Gaussian-curvature material, including both signs. The only discrepancy is
$$
  g_{ss}=[1+p(\rho_- -\rho_+)]^2
$$
inside two open originally flat strips. This is a precise fixed-input localization on the same physical body. It cannot be combined with the area equality of the preceding marking. Indeed, with both rigid pieces in (4) prescribed, the chord from the lower radius-$a$ rim at azimuth zero to the lower bulge boundary mark at the same azimuth increases from $.04$ to $3.09$. A near-isometry with those specific internal marks would require a metric expansion factor at least $(3.09/.04)^2$. The constraints using only the two outer cap labels in Section 3 place no such artificial mark at the bulge.

There is a separate obstruction for **every** exact material marking with these prescribed cap labels, even if the whole bulge is free to slide and bend as a marked part of that prescribed image. For the intrinsic curvature $K=-r_t''/r_t$ the first bulge turn has $r_t''=\cos\psi\,\psi'>0$ immediately after entry, while on the cylinders $K=0$. The end rounds have $K\ge0$ and their plane disks have zero curvature. The set $\{K<0\}$ is nonempty and separated from the lower marked rim by the precise intrinsic distance $.04+p$. The lower bound follows by extending the middle arclength coordinate as a constant on each cap. This is a globally $1$-Lipschitz scalar for the intrinsic length metric, and all points with $K<0$ have middle coordinate greater than or equal to $.04+p$. A fixed-azimuth straight meridian from the lower rim approaches the entry from inside the first negative-curvature component and attains the infimum. Every exact isometry preserves the negative-curvature set. This last fact can be seen intrinsically from the small geodesic-circle area expansion in the smooth interiors, or from the regularity of distance isometries of these smooth Riemannian patches. It is incompatible with a fixed lower rim as soon as $p>0$, whatever the remaining marks. The same conclusion even follows if only an open subset of the lower flat end disk is fixed pointwise: the actual distance from that subset to $\{K<0\}$ requires the additional lower cylinder length for every path, while the fixed cap-to-rim route of least length is unchanged and a radial meridian attains the lower infimum from the nearest rim.

There is also an explicit finite tolerance obstruction at the terminal phase for **every re-marking fixing the two caps**. For $0<x<L_m$, the part of the middle within true distance $x$ of the lower rim is exactly the arclength subannulus $0\le s\le x$. The extended arclength scalar gives the lower bound, and the constant-azimuth meridian gives equality. If every relative principal metric error were at most $\epsilon=.10$, a competitor would send the original subannulus up to $x$ into the target subannulus up to $\sqrt{1.10}\,x$. Its area would be at least $.90$ times the original area, since both relative eigenvalues are at least $.90$. The fixed lower cap and the chosen component of the complement of the lower rim ensure the image lies on the middle side; no part of the opposite cap can be reached at these lengths.

Take $x=.04+L_b/2$, so $3.45<x<3.48$. In the original shell, the last $d+k>1.80$ of this interval starts after the first turn at radius at least $a+R(1-\cos A)>a+1.018$, and all previous radii are at least $a$. Its area divided by $2\pi$ exceeds $3.45a+1.80\cdot1.018>5.73$. On the terminal shell $\sqrt{1.10}\,x<3.66$. This reaches at most $.57$ into the first turn, so its radius everywhere is at most $a+R(1-\cos(.57/R))+e<1.30$. The available target area divided by $2\pi$ is less than $3.66\cdot1.30<4.76$, while $.90\cdot5.73>5.15$. This contradiction excludes even relative error $.10$ for the prescribed terminal image and fixed caps, regardless of the angular or interior labels. It also demonstrates explicitly how distance data of interior *regions*, combined with their marked areas, provide information missing from the complete two-cap distance matrix and through scattering law. The obstruction is to the specified moving images; changing the actual two-dimensional geometry can alter that interior area function.

The reconstruction source evaluates all phases from one profile and returns position and the five first or second spatial derivatives in rotational material charts and both ordinary disk charts. It also provides all three recorded markings and (3); ordinary numerical quadrature evaluates those exact definitions and does not constitute a certified continuum calculation.
