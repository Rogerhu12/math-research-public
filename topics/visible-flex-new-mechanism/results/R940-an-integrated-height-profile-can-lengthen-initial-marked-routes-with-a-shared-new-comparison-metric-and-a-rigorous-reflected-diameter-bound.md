# An initial cap may change its intrinsic route lengths while its reflected global diameter stays bounded

Let a closed world be symmetric about $z=0$, and use on its upper half an odd increasing height map $h(z)=\int_0^z\sqrt{v(s)}\,ds$, exactly the identity through the waist interval. Each time may have its own positive $C^1$ profile. At material position $p$ put $P_t=dz_t\otimes dz_t$ and denote the horizontal pullback by $G_{t,h}$. Defining the new comparison as the entire new initial pullback gives
$$
G'_t=G_{t,h}+v_t(z_t)P_t,\qquad
g'=G_{0,h}+v_0(z_0)P_0.
$$
Both Loewner windows are affine at fixed relative tolerance. The same initial profile is used in every comparison. This construction changes the candidate metric, after which a chosen profile and the entire metric must remain fixed during refinement.

A sufficient global initial-diameter window is
$$
 \int_0^z(v_0(s)-1)\,ds\le0\quad(z\ge0).
$$
It implies $0\le h_0(z)\le z$ from $2\sqrt v\le1+v$. For any two initial points, their new vertical separation is at most $|z_p|+|z_q|$. Reflection supplies an original point pair with the same horizontal chord and exactly that vertical separation. Hence $D'_0\le D_0$ on the entire closed surface. Positive values of $v_0-1$ on a height band are allowed. If $v_0-1$ is a degree $k$ spline with coefficients $c_i$, knots $t_i$, and a zero primitive at the first knot, its primitive coefficients are the cumulative sums of $c_i(t_{i+k+1}-t_i)/(k+1)$. Requiring every sum nonpositive gives a finite sufficient certificate. The first and last two controls may vanish to splice a $C^1$ profile into the identity. Terminal widths measured on the untouched waist, initial waist marks, and the original upper bound for initial diameter can all be retained. The new first form and local and remote tube conditions require their own evaluation.

On an initial material path with horizontal and vertical squared speeds $a,b$, its new length is the concave function $\int\sqrt{a+bv_0(z)}$. A terminal waist chord shorter than this route is a convex condition on the initial profile. A lower supporting interpolation on any $[v_-,v_+]$ is the secant with slope $b/(\sqrt{a+bv_-}+\sqrt{a+bv_+})$. Satisfying a route window removes that particular route as an obstruction. It does not control shorter paths elsewhere. For two specified initial points one can alternatively bound their true vertical separation by $\int(v_0+v_{\rm ref})/(2\sqrt{v_{\rm ref}})$ between their heights, which is affine in $v_0$ and exact at the positive reference profile. A finite set of such point-pair windows needs whole-body enclosure before it can yield a diameter bound.

A changed physical height leaves the planar normal ordering and the waist fixed. Its normalized second spatial jets in any chart obey $\partial_{ij}h=\sqrt v\,\partial_{ij}z + (v'/(2\sqrt v))\partial_i z\partial_j z$. The positive initial-diameter certificate above has no implication for the focal or far-foot margins of these new jets.

There is a test for the part that even completely independent height slopes cannot change. At a labelled point choose material vectors $a\in\ker dz_0$ and $b\in\ker dz_t$. The cross difference $c=(G_{t,h}-G_{0,h})(a,b)$ is invariant. With $\xi=|c|/\sqrt{G_{0,h}(a,a)G_{t,h}(b,b)}$, any ordinary relative error bound $\varepsilon<1$ for the two actual full tensors requires
$$
\varepsilon\ge\frac{2\xi}{\sqrt{4+\xi^2}+\xi}.
$$
Indeed, the singular values of $(g')^{-1/2}(G'_t-g')(G'_t)^{-1/2}$ in their respective normalized frames are $|\lambda_i-1|/\sqrt{\lambda_i}$ for generalized eigenvalues $\lambda_i$. Their maximum is at most $\varepsilon/\sqrt{1-\varepsilon}$. The two lengths used in $\xi$ are unchanged for the chosen test vectors. A large invariant at a real site identifies a horizontal world or material direction that still has to move.

The [physical profile and full-world comparison](../scripts/r940_change_the_initial_induced_metric_and_all_fifth_sphere_caps_with_positive_vertical_profiles_and_an_integrated_global_diameter_constraint.py) retain the initial material first derivatives and include the separate whole-cap contact and path checks.

### Horizontal changes that preserve the same whole-body diameter

No horizontal symmetry of the initial world is required. Choose a genuine point $(a,Z)$ of its upper sheet. Its reflected partner $(a,-Z)$ gives the complete segment $(a,s)$, $|s|\le Z$, inside the initial convex hull. After an odd vertical compression $|h(z)|\le |z|$, the point $(x,h(z))$ belongs to the same convex hull, by the original pair $(x,z),(x,-z)$. Thus
$$
Y_0=(a+b(x-a),h(z)),\qquad 0\le b\le1,
$$
belongs to the original convex hull wherever $|h(z)|\le Z$. Set $b=1$ above the certified anchor height, or choose an actual maximum-height point as the anchor. Several such reflected pairs permit the choice of any center in the convex hull of the available anchors at that height. The resulting diameter is no greater than the old initial diameter. This statement applies directly to the actual initial mirror pair after its bounded physical changes. It does not require transferring half-turn symmetry from a precursor.

For a smooth radial coefficient $b(z)>0$ and constant horizontal anchor $a$, positive vertical derivative makes this an ambient diffeomorphism when the profiles are the identity off a bounded height interval. Writing $P=b^2$, $u=x-a$ and $v=(h')^2$, the exact new first form is
$$
P\,dx\cdot dx+\tfrac12P'[(u\cdot dx)\otimes dz+dz\otimes(u\cdot dx)]
+\left(v+\frac{(P')^2}{4P}|u|^2\right)dz^2.
$$
The last coefficient has an exact convex quadratic-over-linear epigraph when $P>0$. For a fixed reference ratio $c=P'_{\rm ref}/(2P_{\rm ref})$, replacing $(P')^2/(4P)$ by $cP'-c^2P$ gives an affine Loewner lower tangent. Upper epigraph and lower tangent can be used on both the new initial form and each new moving form. Full finite geometry, embedding, and both material witnesses are assessed on each chosen world.

### Eliminating both positive vertical slopes at an individual material point

Suppose $dz_0,dz_t$ are independent. Choose nonzero $a\in\ker dz_0$, $b\in\ker dz_t$ as a material basis. In this basis the initial Gram is $\begin{pmatrix}A&C\\C&y\end{pmatrix}$ and the moving Gram is $\begin{pmatrix}x&D\\D&E\end{pmatrix}$. The four entries $A,C,D,E$ depend only on the fixed horizontal configurations. The allowed height slopes give independent intervals $x\in[x_l,x_u]$, $y\in[y_l,y_u]$ by $x=G_{t,h}(a,a)+v_t dz_t(a)^2$ and $y=G_{0,h}(b,b)+v_0dz_0(b)^2$.

At $0<\varepsilon<1$, set $l=1-\varepsilon$, $u=1+\varepsilon$, $p=D-lC$, $q=D-uC$. Require $d_l=x_u-lA\ge0$ and $d_u=uA-x_l\ge0$. Restrict $y$ to
$$
 [y_l,y_u]\cap\left[(E+q^2/d_u)/u,\ (E-p^2/d_l)/l\right].
$$
At a zero pivot, zero numerator contributes zero and nonzero numerator forbids that endpoint. On this interval feasibility is equivalent to
$$
 \min_y\left(\frac{p^2}{E-ly}+\frac{q^2}{uy-E}\right)\le 2\varepsilon A.
$$
Indeed Schur complementation of the two Loewner pencils gives
$lA+p^2/(E-ly)\le x\le uA-q^2/(uy-E)$. Intersecting these endpoints with the permitted $x$ interval gives precisely the preceding tests. The objective is convex. With $s=|p|\sqrt l$ and $t=|q|\sqrt u$, its minimizer is the projection of $E(s+t)/(us+lt)$ onto the allowed interval. When $s=t=0$ any point of the interval minimizes. At zero tolerance it is enough and necessary that $C=D$, $A\in[x_l,x_u]$ and $E\in[y_l,y_u]$. The implementation reports the independently adjustable pointwise slope test separately from the physical single functions, diameter, and focal constraints. Nearly parallel numerical covectors are excluded from this calculation.


## Every pair of initial waist arcs and every final arclength registration

Use upper lengths of actual material cap paths as graph edges. Include the successive arcs of the initial waist itself. Write $D_{ij}$ for shortest-path lengths in this graph. For two boundary intervals of lengths $h,k$, each between consecutive vertices, let $D_{00},D_{01},D_{10},D_{11}$ denote the four corner-to-corner graph distances. The largest possible upper estimate for an initial intrinsic distance obtained by passing through these four corners is exactly
$$
\frac{h+k+\min(D_{00}+D_{11},D_{10}+D_{01})}{2}.
$$
Indeed, from offsets $x,y$ in the two intervals take the minimum of the four corner routes. Equality in the opposing pairs occurs at
$$
x=h/2+(D_{11}-D_{01}+D_{10}-D_{00})/4,\qquad
y=k/2+(D_{11}-D_{10}+D_{01}-D_{00})/4.
$$
The triangle inequalities for the graph edges of lengths $h,k$ put this point inside the rectangle. Maximizing the displayed bound over the two intervals gives an upper estimate $U$ for the intrinsic diameter of the entire initial waist measured through the cap. Every physical terminal waist chord has length at most $KU$ under any onto waist registration of intrinsic distortion at most $K$. With the initial induced metric as exact target, $K=\sqrt{1+\varepsilon}$. If both true metrics fit an arbitrary common comparison with relative error $\varepsilon$, take $K=\sqrt{(1+\varepsilon)/(1-\varepsilon)}$.

Equal true perimeters $P$ give a stronger joint test. In common arclength, the inverse registration of either degree has the form $\pm s+\alpha+e(s)$ with $2\|e\|_\infty\le P(K-1)/(K+1)$ after centering its lift. Indeed its signed derivative lies between $1/K$ and $K$ after orienting the target, and the oscillation of a periodic function with derivative in $[-(1-1/K),K-1]$ is at most the displayed quantity. For each terminal marked pair, divide its spatial chord by $K$ and subtract the minimum of its four initial corner routes at positions $\pm s_i+\alpha,\pm s_j+\alpha$. Include the shorter boundary arc as another route. Between successive boundary-vertex crossings, the largest deficit of the whole list is the maximum of three affine functions with slopes $-2,0,2$. Its minimum is attained at the intersection of the two sloped lines clamped to the interval, or anywhere the constant dominates. Minimize over all crossing intervals and both signs and deduct $P(K-1)/(K+1)$ for the two endpoint errors. A strictly positive result with outward path-length bounds excludes every such waist clock. Exact arclength slopes here follow from the actual boundary first forms. If a registration can carry the waist to a different curve, this boundary argument does not apply.

For directed verification of the phase test, use a common unit circumference and bracket the true normalized vertex positions within $\eta$ of the chosen vertex positions. Compute the graph distances with true upper edge lengths. Price the nominal arc legs with an upper perimeter $P_+$ and add $4P_+\eta$ to the two-foot allowance. Each terminal mark and each chosen initial vertex can move by $P_+\eta$ on its circle. The triangle inequality gives this bound even if a true vertex crossing falls into a neighboring nominal interval.

The implementation uses the actual initial cap paths and the changed terminal waist positions. Its current Gauss path lengths give a floating-point diagnostic until independently enclosed lengths replace them. The same formulas then apply without changing the physical world or the test marks.


The two short-axis terminal marks also test material visibility if their arclength phase is allowed to move. Write $r_c=\min_u|\Gamma_0(u)|$ about the half-turn center of the actual initial waist. Its squared radius is a real cosine polynomial on a quadrant, obtained by convolving the frozen odd horizontal Fourier coefficients with their conjugates. Direct interval evaluation therefore bounds $r_c$ uniformly and encloses the initial marked half-width $b_0$. If $m_0$ is a lower bound for the marked margin $\delta_{\rm mat}-.3D_0$ at the original short-axis marks, the margin for every common arclength phase is at least $m_0+r_c-b_0$. For any degree-one or degree-minus-one waist registration of intrinsic distortion $K$ and equal perimeters it is at least
$$
m_0+r_c-b_0-\frac{P(K-1)}{2(K+1)}.
$$
The inverse images of the two short-axis terminal marks differ from an antipodal initial pair by at most $P(K-1)/(K+1)$ in one foot's arclength. Half the change of their actual chord supplies the stated bound against all ambient rigid motions. The numerical test records the two signed margins separately from the existence of any admissible clock.


The reach required of the initial closed surface gives a second upper-distance graph with no differentiated material route. Suppose that each initial material point lies within Euclidean distance $\eta$ of its stated dyadic point $X_i$. A measured initial chord $d_0^-$ gives the necessary initial reach $r_0\ge d_0^-/10$. Choose $R\le d_0^-/10$. Each edge with $c=|X_i-X_j|+2\eta<2R$ gives an initial intrinsic distance at most $2R\arcsin(c/(2R))$ by the reach–chord distance theorem. This implication also applies to spatial neighbors which are distant in the original material mesh. A failure for this necessary reach or for the metric comparison excludes the combined requirements.

The point set includes true upper-cap parameters, their reflected points, and points halfway down the genuine cylindrical generators. Edge lengths are rounded up to integers in units $2^{-28}$. For $x=c/(2R)$ the first sixteen terms of the arcsine series plus $a_{16}x^{33}/(1-x^2)$ give a rational upper bound, where $a_k=\binom{2k}{k}/(4^k(2k+1))$ is decreasing. Each finite predecessor chain is checked against the positive integer edge weights. The initial waist speed has an independent interval upper bound from its frozen Fourier coefficients. These data give the four-corner upper bound for every pair of initial waist feet. They can also give a smaller certificate: for one actual interior or cylindrical point $p$ and $m$ equally spaced angular vertices, twice the largest initial distance from $p$ to the waist is at most $\max_i(D_{pi}+D_{p,i+1}+h_i)$, where $h_i$ bounds the intervening true waist arc. Only the selected $m$ chains, their material nodes, and the two measured terminal chord endpoints need their position boxes in this case. The accepted initial and terminal fields are independently priced before this diagnostic. Its rounded-point error rows remain conditional until the corresponding true position inclusions are proved.


## Several initial fibers in one finite world update

Take actual points $(a_j,Z_j)$ of the upper initial cap and their reflected partners. In the parent of this update fix a height $H$ strictly above the cylindrical seam. For $Z_j>H$ put $s_j=(|z|-H)/(Z_j-H)$ and $\chi_j(z)=64[s_j(1-s_j)]^3$ for $0<s_j<1$, zero elsewhere. The value, first derivative and second derivative vanish at each endpoint. A single complete space map at time $t$ is
$$
(x,z)\longmapsto
\left(x+\sum_j c_{tj}\chi_j(z)(a_j-x),z\right).
$$
The implemented coefficients also vary across each horizontal plane. Put $c_{tj}(x)=m_{tj}+b_{tj}\cdot v(x)$ with $v(x)=x/\sqrt{R^2+|x|^2}$ and $R=1+\max_j|a_j|$. The constant and two vector entries are interpolated linearly in material time. At each knot require
$
\sum_j\left[(m_{tj}+|b_{tj}|_1)_++\tfrac32|b_{tj}|_1\right]<1.
$
This convex condition covers the whole time interval. Indeed $|a_j-x|\|Dv(x)\|\le\sqrt{1+|a_j|^2/R^2}<3/2$. The symmetric part of the horizontal derivative is uniformly positive. Each complete plane map is proper and one-to-one, hence the whole map is a $C^2$ diffeomorphism. The terms involving $Dv$ allow changes of the relative shear along a horizontal level. At the initial time additionally require $m_{0j}\ge|b_{0j}|_1$. Every changed initial point is then a convex combination of the old point and real points $(a_j,z)$ on the vertical segments joining the two actual anchors. The initial image thus stays in the old initial convex hull. This uses only reflection through the waist plane. No horizontal reflection or antipodal symmetry of the full initial cap is needed. At an interior station with two linearly independent active vectors $a_j-x$, the unrestricted infinitesimal coefficients cover every horizontal $2\times2$ derivative while leaving that point fixed. Set $\delta m_j=-\delta b_j\cdot v(x)$ and use invertibility of $Dv(x)$ to prescribe the remaining sum of the two rank-one matrices. At the initial time this linear statement requires an interior point of its convex coefficient window. The entire central cylinder and both seam two-jets are fixed. Its two original terminal diametric marks and the previous initial diameter upper bound still apply.

All world coordinate jets are affine in these new coefficients. At a given actual material station and direction, write the old tangents as $T_0,T_t$ and their changes as $A_0d_0,A_td_t$. For $l=1-\varepsilon$, $u=1+\varepsilon$, impose both convex sufficient inequalities
$$
|T_t+A_t d_t|^2\le u\bigl(|T_0|^2+2T_0\cdot A_0d_0\bigr),\qquad
l|T_0+A_0d_0|^2\le |T_t|^2+2T_t\cdot A_t d_t .
$$
These compare every phase with the same actual new initial surface. A tangent of the convex norm also gives a lower bound on the new length of each chosen initial material route. The cap positions and their two spatial derivatives from this same map determine both signed focal curvatures and the normal-ball contacts. The cut-plane program saves its remaining finite quadratic violation, all full-field trials, and the independent geometry and three-component metric prices. Positive feasibility slacks or a finite set of tested directions carry no whole-surface certificate.
