# The angular distance reached by a first negative-curvature shoulder on the whole static sphere

Write the rotational material metric as $d\ell^2+J(\ell)^2ds^2$, where $s$ is arclength on the entire original waist circle, with period $P$. At the end of the literal flat cylinder $|y|\le1.08$ take $J=1,J'=0$. This is one static Cauchy development for all material angles. The metric is invariant under every translation of $s$. We give a quantitative limitation for the previous strong circular interval, followed by a changed periodic Cauchy curve and a complete negative-curvature collar of positive physical width.

## Curvature, diameter and the first strong circular interval

In an open constant-curvature initial subarc of plane radius $a$, the radial Cauchy solution while unaffected by either angular endpoint is a genuine surface of revolution about that subarc's own axis. Its radius is $aJ$, its vertical derivative is $\sqrt{1-a^2J'^2}$ and its two principal curvatures, with consistent joint sign, are
$$
\frac{\sqrt{1-a^2J'^2}}{aJ},\qquad -\frac{aJ''}{\sqrt{1-a^2J'^2}}.
$$
When $J''\ge0$ and $K=-J''/J$, the two characteristics in this particular solution have speeds $\pm a\sqrt{J''/J}/\sqrt{1-a^2J'^2}$ in material arclength $s$. These statements apply to a first nonpositive-curvature Cauchy interval for which the classical characteristic domain of dependence from the seam is available. In particular they apply to the nonanalytic regularized solutions with $\sqrt{-K}=cv$ used below. They do not assert a uniqueness theorem through an arbitrary subsequent elliptic or degenerate interface.

In the previous circular-seat input the central positive-$x$ station is distance $s_*=1.50026299\ldots$ from either end of its radius-one circular subarc. Its initial position on the upper hard edge is $(A,1.08,0)$, $A>4.14939$. On this circular sector put $J'=\sin\alpha$. Before an angular signal arrives,
$$
 x=A+J-1,\quad y'=\cos\alpha,\quad
 0\le\alpha'\le1/.943.
$$
The last inequality follows from the physical normal radius. Throughout the first nonpositive-curvature piece the angle therefore increases, and at any attained angle in $[0,\pi/2)$,
$$
 x\ge A+.943(1-\cos\alpha),\qquad
 y\ge1.08+.943\sin\alpha .
$$
In a centrally symmetric closed body of diameter at most $9.42$ every point has norm at most $4.71$. At $\alpha=.8$ the lower bound on that norm exceeds $4.7704$. Thus $\alpha<.8$ up to any proposed first arrival from the end of the constant subarc. If $I$ is the distance an angular signal covers across this region, Cauchy–Schwarz gives
$$
 I^2=\left(\int\sqrt{\alpha'/(J\cos\alpha)}\,d\ell\right)^2
 \le (y-1.08)\int\frac{d\alpha}{J\cos^2\alpha}
 \le \big[\sqrt{4.71^2-A^2}-1.08\big]\tan(.8)<1.184 .
$$
In fact $I<1.088<s_*$. The original strong circular subarc cannot lose its central rotational neighborhood during that first interval consistent with the stated diameter and normal radius. This concerns the prescribed initial arc and the initial sign of $K$. A later change of curvature type or a changed hard curvature profile is a separate input.

## A genuinely different Cauchy curve

The new curve keeps the two literal radius-$300$ subarcs of length $6.20$, the same period, and the same smooth transitions. On the former radius-one part, measured from its center, replace the initial normal angle $s$ by
$$
 \theta(s)=s-.08s(1-(s/s_*)^2)^6,\qquad |s|\le s_* .
$$
Integrate the unit tangent and use the two original reflections. The angle at each endpoint is unchanged; the true hard seat therefore still has the whole required circular material track. Its center curvature is $.92$ and, writing $x=s/s_*$, its strong-arc curvature is $1-.08(1-x^2)^5(1-13x^2)$. No open subset of this earlier constant strong arc now has constant curvature. The complete planar curve is strictly convex, and its minimum planar radius of curvature is
$$
 r_c=\{1+.16(10/13)^5\}^{-1}>.95868.
$$
Its width, diameter and whole rounded spatial continuation are independently priced on this changed actual curve. [Full changed-arc source](../scripts/r940_build_a_complete_thick_static_sphere_with_a_nonconstant_strong_arc_and_the_original_large_circular_clock_seat.py) · [All-angle interval source](../scripts/r940_bound_every_normal_offset_of_the_new_complete_carrier_after_removing_the_constant_strong_arc.py)

## A complete negative-curvature annulus beyond the weak circular characteristics

From both upper and lower edges of the $2.16$-wide flat cylinder put $v=|\ell|-1.08$ and $d(v)=.12v$ through $v=.43$. Use $J''=d^2J$, $J(0)=1,J'(0)=0$. The prior [weighted characteristic estimates](R940-the-wide-racetrack-strip-continues-through-two-half-unit-common-saddle-shoulders-with-an-entire-normal-tube.md) and the [strict-hyperbolic approximation at a nonanalytic waist](R940-a-single-rotational-metric-sphere-with-a-wide-moving-rigid-circular-seat-reduces-the-closed-isometry-problem-to-one-static-embedding.md) apply with the changed initial $\kappa$, $R_{\min}=r_c$, $R_{\max}=300$. The changed curvature has four continuous angular derivatives across $s_*$, sufficient for the angular compactness, classical first-order system, and a $C^2$ spatial development. With $d_*=.12(.43)$,
$$
 r_c\le R,S\le Z=\frac{300\cosh(.43d_*)}{\sqrt{1-300^2d_*^2\sinh(.43d_*)^2}}<319.52 .
$$
The complete two periodic developments thus exist through this width. Their positive principal curvature is at most $1/r_c$, the negative magnitude is at most $d_*^2Z<.851$, and each spatial point differs from the literal straight extrusion by at most $\eta=Z(.12)^2(.43)^4/12<.013109$. The two developments with their entire intervening cylinder form one periodic $C^2$ annulus. Its physical unit normal tube, including both material edges, has radius at least $.944$: if a chord is below $2r$, $r=.944$, its straight-extrusion comparison chord is below $2(r+\eta)$. The original strictly convex planar section is an outer parallel of radius $r_c$ (equivalently its support $h$ has $h+h''\ge r_c$). The shorter planar arc with that chord therefore has length at most $2r_c\arcsin((r+\eta)/r_c)$. Combining Schur on this arc and the vertical difference as in the prior annulus proof gives a full intrinsic path of length at most
$$
 2r_c\cosh(.43d_*)\arcsin((r+\eta)/r_c)<2.903<\pi r .
$$
The outer material parallels have increasing $J$; a minimizing geodesic in a complete extension remains in the permitted annulus by clamping the axial coordinate. Applying Schur to that surface geodesic and the metric characterization of reach gives the asserted result for every pair and forces injectivity. For $a=300$ the characteristic distance in the weak circular rotational solution up to $v=.43$ is at least $a\int_0^{.43}d(v)\,dv=3.3282$. The half-length of the rigid seat is $3.10$. Its constant-data domain has therefore reached its end before this proved physical width. A nonzero response of any particular spatial derivative must be evaluated on the actual solution.

## Passing to a flat cone with general angular data

Write $p=1/k$, $q=m/k$ in the oriented orthonormal angular/radial frame and $a=q+dp$, $b=q-dp$. With $\alpha=J'/J$ their full equations are
$$
 (\partial_v-bJ^{-1}\partial_s)a=-\alpha b(1+a^2)+h(a-b),\qquad
 (\partial_v-aJ^{-1}\partial_s)b=-\alpha a(1+b^2)+h(b-a),\quad h=d'/(2d).
$$
Continue the positive endpoint value of $d$ linearly to zero on a short interval of length $\Delta$. The derivative of $K$ may jump at the beginning; $K$ and both fundamental forms stay continuous. Before reaching zero this is a strictly hyperbolic problem. Throughout the decreasing interval $h\le0$. At an absolute spatial maximum of any fixed angular derivative, $h(a_j-b_j)$ or $h(b_j-a_j)$ has sign opposite to that maximum. There are no angular commutators involving $h$. Consequently the joint bounds $M_j$ at orders zero and one satisfy
$$
 M_0'\le\alpha M_0(1+M_0^2),\qquad
 M_1'\le J^{-1}M_1^2+\alpha(1+3M_0^2)M_1.
$$
At orders $j\ge2$ the highest terms are linear, with source polynomials in lower derivatives. The contact speed factors $1/J,\alpha$ stay uniformly bounded for all short $\Delta$, independently of the magnitude of $d'$. Choosing a single positive $\Delta$ from these estimates bounds the first four angular derivatives on the interval wherever $d>0$. Recovery of $p$ uses its regular transport, not division by the vanishing $d$:
$$
 (\partial_v-qJ^{-1}\partial_s)\log p=-q_s/J+\alpha(1-q^2+d^2p^2).
$$
Since $q,(dp)^2$ and their needed angular derivatives are bounded by those of $a,b$, this equation gives positive upper and lower bounds on $p$ and its angular derivatives through order three. The original $(p,q)$ equations have nonsingular time derivatives there. Thus $(p,q)$, the frame and the spatial two-jet converge as $d\downarrow0$, with $k>0$ at the exit. This gives a true positive-width return to a flat intrinsic cone. Its abstract local width is separate from the specific finite width priced by numerical refinement.

For an exit of circumference factor $J_0$ and $j=J'>0$, take $E,V$ to be the actual unit angular and longitudinal tangents and $q=m/k$. The world and developed material coordinates on the exactly flat cone are
$$
 Y(s,t)=X_0(s)+t(V_0(s)-q(s)E_0(s)),\qquad
 Z(s,t)=(J_0/j+t)e_r(js)-tq(s)e_\theta(js).
$$
Both have the same first form, since $(V-qE)_s=(j-q_s)E+qjV$. Their common signed area factor is $J_0+t[j(1+q^2)-q_s]$. The spatial normal stays constant along the ruling and its sole nonzero principal curvature equals $k(1+q^2)J_0$ divided by that area factor. Compactness and $J_0>0$ give positive width on the entire circle. The geometric margin also persists on the entire union for some positive lengths of the declining and flat pieces. Indeed the previous short-path test even holds at $r=.9452$ (its right bound is below $2.959<\pi(.9452)$). At the negative shoulder exit the maximal eigenvalue obtained by holding $k,m$ fixed and reducing $d$ all the way to zero is
$
 k+m^2/k=\frac{2+(d_*^2/2)(R-S)^2}{R+S}\le1/r_c.
$
Use $(R-S)^2\le (Z-r_c)(R+S-2r_c)$ and $d_*^2(Z-r_c)/2<.425<1/r_c$. The smallest eigenvalue throughout this reduction is bounded from below by its initial negative value. The true $k,m$ vary by $O(\Delta)$ uniformly during a sufficiently short transition, since their nonsingular Codazzi equations contain $d^2$ but no $d'$, and the angular derivatives just bounded are uniform. The drift from straight extrusion and $J$ likewise change continuously. Thus the strict curvature and short-path inequalities at $.944$ persist through this transition and a sufficiently short full conical segment. The monotone $J$ still keeps surface geodesics in the annulus as before. A subsequent full closed cap must still realize the same metric, satisfy the physical thickness bounds, and agree on the full outgoing material circle.

## One fixed sphere metric and an explicit conformal density through its poles

A fixed radial target for a whole-soft-cap computation can be specified before refining its spatial embedding. In the concrete numerical prescription use $L=7.08$, $W=.43$, $\Delta=.02$ and $b=1.08+W+\Delta$. Write $J_b,j$ for the scalar radial solution and slope at $b$, and $\sigma=2\pi/P$. They exist independently of the possible finite-width spatial representation. For two nonnegative compactly supported symmetric normalized pulses $f_i$ take the intervals $[1.83,2.18]$ and $[4.83,5.54]$, upper and lower edge widths $.03$ and $.035$, respectively. If the interval is $[a_i,b_i]$ and its edge width is $e_i$, set
$$
 f_i(\ell)=\frac{S((\ell-a_i)/e_i)S((b_i-\ell)/e_i)}{b_i-a_i-e_i},\qquad
 S(u)=35u^4-84u^5+70u^6-20u^7
$$
on $0\le u\le1$, extending the step constantly by zero and one outside. The integrals and first moments of these pulses are $1$ and $m_i=(a_i+b_i)/2$ because $S(u)+S(1-u)=1$. For $\ell>b$ take $J''=-c_1f_1-c_2f_2$ with
$$
 c_1+c_2=j+\sigma,\qquad
 c_1(L-m_1)+c_2(L-m_2)=J_b+(L-b)j.
$$
These equations force $J(\ell)=\sigma(L-\ell)$ after the last pulse; $c_1,c_2$ are both positive. For instance the scalar ODE gives $1<J_b<1.001$, $0<j<.0005$, and the two equations give $.10<c_1<.14$ and $.19<c_2<.24$. On $[b,L]$ the profile is concave with positive left value and right value zero, hence strictly positive before the pole. At the pole the linear profile gives an exact regular Euclidean disk in polar coordinates with longitude $\sigma s$. Reflect across the central band to give the other pole. This defines one fixed, sufficiently differentiable metric on the sphere.

In its round conformal coordinates put $V(\ell)=\sigma\int_0^\ell J^{-1}dt$, $z=\tanh V$ and use longitude $\sigma s$. The actual scalar target is
$$
 \lambda(z)=J(\ell)^2\cosh^2(V)/\sigma^2,\qquad
 (\log\lambda)_z=2(J'/\sigma+z)/(1-z^2).
$$
It equals $1/[\sigma^2(1-z^2)]$ on the entire hard band. On the flat polar caps it has the regular form $4\lambda(1)/(1+z)^2$ in the north and its reflection in the south. The accompanying continuum definition and sampled table provide the density, its first two log derivatives and the physical arclength coordinate. This specifies an initial candidate target for the full static spatial embedding. The terminal positive-curvature regions and pole caps have not been attached to the conical Cauchy data by a matching spatial development.

[Complete physical shoulder and scalar target source](../scripts/r940_develop_the_complete_nonconstant_strong_racetrack_beyond_its_weak_circular_characteristics_and_into_a_flat_cone.py)

## Two actual positive-curvature caps on a second full fixed metric

The same common-metric negative collar can be paired with two genuine spherical caps, including both complete physical poles. Keep $L=7.08$, choose $R=2$, and put the north pole at height $H=4.394$. From $\ell_c=5.66$ to $L$ use $J=\sigma R\sin((L-\ell)/R)$. With $x=(L-\ell)/R$ the actual cap is
$$
 (H-R)e_y+R\{\sin(x)(\cos(\sigma s),0,\sin(\sigma s))+\cos(x)e_y\}.
$$
The southern cap is its reflection. At $\ell_c$ the half-angle is $.71$; the regular Cartesian pole charts have quadratic curvature $1/R$. To join the scalar radial metric, integrate $J''=-S((\ell-5.54)/.12)J/R^2$ backwards from this stated round cap to $e=5.54$. If its value and derivative there are $J_e,j_e$, replace the two moment equations by $c_1+c_2=j-j_e$ and $c_1(e-m_1)+c_2(e-m_2)=J_b+j(e-b)-J_e$. Then the scalar metric, its curvature, and its first two spatial derivatives match through the indicated transition. On each actual spherical subcap the round conformal density takes the regular form $[2Re^c/((1+z)+e^{2c}(1-z))]^2$ in northern coordinates for a constant $c$. The generator stores both distinct fixed metrics, the north/south sphere positions and all six derivatives, and the regular jet at either pole. No spatial filling of the entire intervals between this hard shoulder and these caps is inferred from a scalar matching equation.

The original planar section has halfwidths $A<4.139$, $1.0224<b<1.0225$. Its $r=.944$ inward parallel is convex and lies in the rectangle with halfwidths $A-r,b-r$. All hard-collar positions differ from their straight comparisons by at most $.013109$. The full normal differs from the planar initial normal by less than $.134$, by integrating $|N_v|\le |m|+|n|\le .12v+319.52(.12v)^2$. In particular a hard outward center has horizontal radius at least $r_c+r-.013109-r(.134)>1.763$ and height at most $1.51+r(.134)$. The horizontal estimate uses the support of the planar outer parallel. The inward $r_c$-parallel is a centrally symmetric convex body, so it contains the origin and the original section contains the central radius-$r_c$ disk. An upper cap inward center has horizontal radius at most $(2-r)\sin(.71)<.689$ and height at least $H-2+(2-r)\cos(.71)>3.194$. Its distance from every hard outward center thus exceeds $1.891>2r$. The reverse signed order already clears $2r$ in height. The two cap centers of opposite signs on distinct hemispheres are farther apart still; within a sphere the ordinary and opposite radius-$r$ balls follow directly from $R=2>r$. All hard-to-cap point pairs have vertical distance greater than $2r$. Together these strict separations give the full product of ordinary and opposite-signed ball tests on these three compact material pieces. The union of their inner rolling balls has diameter below $9.26$, by the bound
$$
 2\{r+\sqrt{(A-r)^2+(b-r)^2+1.51^2}+.013109+r(.134)\}<9.26
$$
and the smaller cap bound $2H$. These are necessary geometric windows for filling two entire annuli. The rest of the closed surface and its normal tube still require construction. All strict inequalities persist under a sufficiently short conical extension of the shoulder.
