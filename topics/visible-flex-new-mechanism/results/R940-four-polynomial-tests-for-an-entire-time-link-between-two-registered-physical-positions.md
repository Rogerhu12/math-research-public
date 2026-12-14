# Four polynomial tests for an entire time link between two registered physical positions

**Proved.** Let $h$ be a fixed smooth metric on the material sphere $M$. Suppose $\phi_0,\phi_1$ are $C^2$ diffeomorphisms from a common sphere of physical labels $S$ to $M$. For every $p\in S$ assume $\phi_1(p)$ is in the injectivity ball of $\phi_0(p)$ for $h$. Write $c(s)$ for the short geodesic between them with constant speed $\ell$, and $\phi_s(p)=c(s)$. Let $X_s:S\to\mathbb R^3$ be a polynomial in time of degree at most three with $C^2$ spatial coefficients. Write $G_s=(dX_s)^*dX_s$. The test below controls the **actual** family

$$
                         X_s\circ\phi_s^{-1},\qquad 0\le s\le1 .
$$

It uses four matrix comparisons in both signs. All matrices are polynomials of degree at most six in $s$. This is a two-endpoint version of the [initial-velocity comparison](./R940-four-inverse-material-jacobians-for-both-metric-signs-and-a-common-target.md), using both true inverse material charts. It allows the displacement and registration variables of different knots to be solved independently. The test has to hold at every spatial point.

## Coefficients from the two endpoint differentials

Use a parallel $h$-orthonormal frame along $c$ with first direction along its velocity. In this frame let $D_i=d\phi_i(p)$, $i=0,1$, and let $P$ project onto the second coordinate. Choose any nonnegative bounds satisfying

$$
              -b_-\le\ell^2 K_h(c(s))\le b_+,\qquad b_+<6 .
$$

When $\ell=0$ choose a constant frame and $b_-=b_+=0$. Put

$$
 L_s=(1-s)D_0+sD_1,\qquad r=s(1-s),\qquad
 I=\left\{-\frac{b_-}{6-b_+},\frac{b_+}{6-b_+}\right\}.
$$

The four tests, with repetitions allowed, use

$$
 J_s^{a,b}=L_s+rP\big[a(2-s)D_0+b(1+s)D_1\big],\qquad (a,b)\in I^2 .
$$

For $0<\epsilon<1$ require the following strict polynomial inequalities for all $s$

$$
           (1-\epsilon)(J_s^{a,b})^*J_s^{a,b}\prec G_s
           \prec(1+\epsilon)(J_s^{a,b})^*J_s^{a,b}.                 \tag{1}
$$

Then every $\phi_s$ is a diffeomorphism and the family above has strict relative spectral error below $\epsilon$ for $h$. It is continuous in spatial $C^2$. It retains the physical images of the polynomial family. Any material label fixed by both endpoint registrations is fixed throughout. Consecutive tests with matching physical and registration endpoints concatenate without changing $h$.

## Proof of the four tests

Vary $p$ in a fixed tangent direction. The resulting field along $c$ is a Jacobi field. Its component parallel to the velocity is affine, while the other component solves

$$
                         y''+k(s)y=0,\qquad k(s)=\ell^2 K_h(c(s)).
$$

Let $\alpha,\beta$ be the fundamental solutions with boundary data $(1,0),(0,1)$ at the two ends. For existence, uniqueness and positivity on the open interval it suffices to exclude a nonzero solution with two zeros. On any subinterval $[a,b]$ with zero ends, Cauchy–Schwarz on both sides of an interior point gives

$$
              y(s)^2\le\frac{(s-a)(b-s)}{b-a}\int_a^b (y')^2 .
$$

Integration and the equation would give $\int(y')^2\le b_+(b-a)^2\int(y')^2/6$, impossible. In particular the initial slope is free to set any final value.

Let $\mathcal G$ be the positive inverse of $-d^2/ds^2$ with zero boundary conditions. Direct differentiation gives

$$
 \mathcal G(1-s)=r(2-s)/6,\qquad\mathcal G(s)=r(1+s)/6 .
$$

The function $\alpha$ satisfies $\alpha=(1-s)+\mathcal G(k\alpha)$. The supremum $C=\sup\alpha(s)/(1-s)$ is finite by smoothness at the final endpoint. It satisfies $C\le 1+b_+ C/6$ since $s(2-s)\le1$. Therefore

$$
 -\frac{b_-}{6-b_+}r(2-s)\ \le\ \alpha(s)-(1-s)\
              \le\frac{b_+}{6-b_+}r(2-s).
$$

Reverse the endpoints for $\beta$. These bounds put $d\phi_s$ in the convex hull of the four test matrices. At a zero-length geodesic the Jacobi field is affine in the constant frame, giving the same assertion.

The left inequality in (1) passes to convex combinations by convexity of the squared norm. For the right one, (1) makes every corner invertible and the determinant signs agree by continuity from $s=0$. The first rows coincide, hence the determinant of the convex combination is the combination of determinants. The adjugate is linear in dimension two. Thus the inverse is the combination of the four inverses with weights proportional to the original weights times the absolute determinants. Apply convexity of the squared norm to $dX_s(J_s^{a,b})^{-1}$. This proves the right inequality for the true differential and also its invertibility. The local diffeomorphism $\phi_s$ is a covering by compactness, of absolute degree one by homotopy. Smoothness of $h$ gives smooth dependence of the short geodesics on both endpoints, hence the claimed spatial and temporal regularity. No regularity of second derivatives is being deduced from a curvature bound alone.

## Numerical allowance on affine physical links

Suppose $X_s=(1-s)X_0+sX_1$. Use the notation

$$
 H_i=D_i^*D_i,\quad A_s=(1-s)H_0+sH_1,\qquad
 U=dX_1-dX_0,\quad V=D_1-D_0 .
$$

The two quadratic variances are given by

$$
 G_s=(1-s)G_0+sG_1-r U^*U,\qquad L_s^*L_s=A_s-r V^* V.
$$

If the endpoint relative errors are at most $e$ and both $U^*U,V^*V\preceq d^2 A_s$, put

$$
 f=\frac{3(1+d)\max(b_-,b_+)}{6-b_+},\qquad m=2f+f^2/4 .
$$

On any vector of unit $A_s$ length, $L_s$ has length at most one and $D_i$ has length at most $1+d$. Thus $J_s^{a,b}-L_s$ has norm at most $rf$, giving a two-sided error at most $rmA_s$ in the squared length. By the variance formulas a sufficient test of (1) is

$$
                    4(\epsilon-e)>d^2+(1+\epsilon)m .
$$

For example $|K_h|\le11.21$, $\ell\le.0001$, $d\le.001$ and endpoint error at most $.72$ ppm give a strict one ppm bound over the entire link. Indeed one can take both $b_\pm=1.121\cdot10^{-7}$ and the right side is below $1.113\cdot10^{-6}$, while the left is $1.12\cdot10^{-6}$. For the bound on $U,V$ it suffices to check $s=0,1$. Large endpoint differences need not force a large error, because the two variances occur with opposite signs in $G_s-L_s^*L_s$. Using (1) retains that cancellation.

## Whole-time curvature on the physical side

For a positive radius $R$, use an arbitrary fixed spatial coordinate frame. Put $n_s=X_{s,1}\times X_{s,2}$, $D(s)=|n_s|^2$ and $C_{ij}(s)=n_s\cdot X_{s,ij}$, where the comma denotes spatial derivatives. If $a^2\le D(s)\le b^2$ with $0<a\le b$, require

$$
                    (D(s)+ab)G_s\pm(a+b)R C(s)\succeq0.             \tag{2}
$$

Indeed $(D+ab)/(a+b)\le\sqrt D$ throughout this interval. It follows that both principal curvatures have absolute values at most $1/R$. The matrices in (2) have degree at most six on affine physical links and at most eighteen on cubic links. The tests (1) and (2) can use time Bernstein coefficient matrices with interval enclosures on fixed spatial boxes. For a strict curvature margin one can refine the time and space boxes to make the secant error arbitrarily small.

## Application to every link of the 40-span input

At knots containing all link ends take the physical positions $B_i$ of the [four-correction construction](./R940-opening-the-three-mirrors-with-four-quadratic-physical-corrections-and-the-entire-thickness-budget.md) under its displacement, derivative and calibration hypotheses. The corrections at the knots can be chosen independently. Let $O_s$ be the unregistered [40-span physical path](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) in the original labels on one interval, before any of the calibrations. Use

$$
         X_s=O_s+(1-s)(B_0-O_0)+s(B_1-O_1).
$$

This is the actual affine interpolant on the first 43 links and their reversals, including the two links with the narrow curvature exceptions. On the other 56 links it retains the original cubic term. The new path need not have constant arc lengths or area between knots.

Everywhere on this family suppose (1) holds and (2) is verified with $R=.298684$. Take all endpoint registrations to fix the axis labels. Then the new registered motion has reach at least $R$ at every time, initial diameter below $2.986806$ and simultaneous $\delta_{\rm mat}>.300075D_0,\ \delta_{\rm E}>0$ as well as the spectral bound.

To prove the global tube assertion, the source calibrations from $O_i$ to $Z_i$ cost less than $.000101$ in position and $.000129$ in differential on the original tangent plane. From $Z_i$ to $B_i$ the corresponding bounds are $.0000914,.001547$ in the four-correction proof. Hence $B_i-O_i$ has position norm below $.000193$ and differential norm below $.001677$ in the $O_i$ metric. The old family has error below 79 ppm for one comparison metric. In the $O_s$ metric each endpoint differential therefore has norm at most

$$
             .001677\sqrt{\frac{1+79\cdot10^{-6}}{1-79\cdot10^{-6}}}<.001678 .
$$

Here the differentials being transferred are those of the increments alone. The convex combination preserves this bound and the position bound.

The angle between normals is acute by differential interpolation and its sine is at most $.001678$, so the normal difference is below $.001679$. By the [whole initial calibration argument](./R940-a-whole-sphere-with-exact-area-everywhere-and-the-entire-metric-on-three-closed-mirrors.md#curvature-and-the-full-tube), $O_s$ itself matches the original 142-link reference within $.00014$ in position and $.0434$ in oriented normal. The combined bounds fit the $.0054,.054$ [flow criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md). It gives the global tube by (2). The initial diameter and the endpoint half-chord gain are exactly covered by the four-correction argument. Reflection symmetry of the physical polynomial holds throughout the interval, so each intermediate axis point remains critical for radial distance. Continuity through the final gain interval and Sard's theorem give the two displacements at one time, regardless of the interior changes of registration.

The short-geodesic test requires a smooth target and actual endpoint pullbacks in its parallel frames. Interpolating the **coefficients** of two chart formulas, as in the [critical-link sampling experiment](../scripts/r940_both_curvature_critical_links_on_one_fixed_hermite_metric_with_graph_and_material_continuation.py), is a different material path. The numerical allowances here are sufficient conditions. They do not assert that the computed positions pass (1) or (2) at any untested spatial labels.

## Direct interpolation on a fixed continuous comparison

Here is an alternative when a numerical comparison is only continuous at the poles. Realize $M$ as the unit sphere and write $n_i=\phi_i(p)$ in these coordinates. Assume the two images are never antipodal. Let $A(n)$ be the unique ambient symmetric three by three matrix representing $h_n$ on the tangent plane and annihilating $n$. Extend $A$ radially by degree zero. Define

$$
 u=(1-s)n_0+s n_1,\quad q=u^\top u,\quad
 L=(1-s)dn_0+s\,dn_1,\qquad \phi_s=u/\sqrt q .
$$

For this material path one has the exact identity

$$
                      q\,\phi_s^*h=L^\top A(u)L .
$$

Indeed $d\phi_s=q^{-1/2}(I-uu^\top/q)L$. Thus given any polynomial matrix enclosures $A_-(s)\preceq A(u)\preceq A_+(s)$, it suffices to check

$$
 (1-\epsilon)L^\top A_+(s)L\prec qG_s
            \prec (1+\epsilon)L^\top A_-(s)L .                     \tag{3}
$$

The right inequality gives nonsingularity of $d\phi_s$, so the same covering and concatenation conclusions apply. The path of charts is spatially $C^2$ without requiring a single derivative of $h$. One may use different polynomial enclosures on different subintervals. Constant box enclosures already give a test of degree at most four on affine links and eight on cubic links. These tests are complete under arbitrary refinement for a fixed strict comparison along this path, assuming convergent interval enclosures for the inputs. Indeed on sufficiently small space-time boxes the matrix coefficients of each Bernstein polynomial are arbitrarily close to its value at one point of that box, by continuity of the fixed-degree coefficients in a nonsingular local frame and affine rescaling in time. The margins are uniform in a finite family of such charts.

For a tighter enclosure on a segment where $A(u)$ has absolutely continuous first derivative and $\pm A(u)''\preceq 2E$, use

$$
 A_\pm=(1-s)A(n_0)+sA(n_1)\pm s(1-s)E
$$

by the same positive Dirichlet kernel. This keeps the same degree bounds and is exact at the two ends. No second derivative estimate is needed on a box straddling a singular chart point.

For the [Hermite representation](../scripts/r940_a_fixed_hermite_reference_for_both_material_coordinates_including_the_last_polar_span.py) the relevant polar condition is simple. In the coframe $(L_0\,dv,C_0(1-v)\,d\theta)$ with positive constants $L_0,C_0$, continuous coefficient limits $(a,0,aL_0^2/C_0^2)$ independent of angle give an isotropic continuous tensor at $v=1$. In disk coordinates $(1-v)(\cos\theta,\sin\theta)$ the limiting expression is $aL_0^2$ times the Euclidean metric. A continuous scalar center factor with vanishing traceless part there preserves the condition. For extension by reflections enforce a zero mixed entry along each regular mirror and check positivity. In exact interpolation this can be implemented by imposing the endpoint constraints on the data before the solve. Floating values close to zero are not a proof of these constraints. This observation concerns representation at the pole only. No spatial or temporal inequality on the numerical Hermite data is assumed here.

## Both spectral signs on a closed octant

The following version of (3) keeps the cancellations of the endpoint pullbacks before bounding any spatial coefficient. Suppose both maps preserve each closed octant. Then $n_0\cdot n_1\ge0$. Put
$$
 \lambda=s(1-s),\qquad d^2=|n_1-n_0|^2,\qquad
 q=1-\lambda d^2\ \ge q_*:=1-d^2/4\ \ge 1/2.
$$
Write $D_i=dn_i$, $B=D_1-D_0$, $L=D_0+sB$ and $a=B^\top(n_1-n_0)$. Use the notation $[f]=(1-s)f_0+sf_1$. Choose any fixed $\alpha\ge0$ and set
$$
 T(n)=A(n)+\alpha n n^\top,\qquad T_i=T(n_i),\qquad
 H_i=D_i^\top T_iD_i.
$$
In computing derivatives of $T$ along the link evaluate at the normalized point $n=u/\sqrt q$. The normal extension is optional. For the round comparison times $\alpha$, it gives the constant matrix $\alpha I$.

Here is a test on one full time interval at each material point. Denote the physical Gram matrix by $G_s$ and factor
$$
 G_s=[G]+\lambda P_s,\qquad
 Z_s=B^\top\big((1-s)T_1+sT_0\big)B
            +B^\top(T_1-T_0)L+L^\top(T_1-T_0)B.
$$
For affine physical positions $P_s$ equals minus the Gram matrix of the physical derivative difference. More generally, for degree $m\ge2$ Bernstein controls $g_j$ of $G_s$, the degree $m-2$ controls of $P_s$ are
$$
 \frac{m(m-1)}{(j+1)(m-j-1)}
 \left(g_{j+1}-\frac{m-j-1}{m}g_0-\frac{j+1}{m}g_m\right),
 \qquad 0\le j\le m-2 .
$$
This follows by multiplication by $\lambda$. Suppose $\pm(T(n)-[T])\preceq\lambda E$ for a fixed positive semidefinite matrix $E$. Put
$$
 U_\beta=[G]-\beta[H]+\lambda(P_s-d^2G_s+\beta Z_s).
$$
The two sufficient tests are
$$
 \begin{aligned}
 U_{1-\epsilon}-(1-\epsilon)\lambda L^\top E L &\succ0,\\
 U_{1+\epsilon}+(1+\epsilon)\lambda L^\top E L
   +(1+\epsilon)\alpha\frac{\lambda^2}{q_*}aa^\top &\prec0.
 \end{aligned}                                                     \tag{4}
$$
They retain degrees four and eight on the respective physical links. To prove them expand $D_i=L+(i-s)B$. This gives $[H]-L^\top[T]L=\lambda Z_s$. Also $L^\top u=-\lambda a$ by differentiating $q$. Hence
$$
 q(G_s-\beta\phi_s^*h)
 = U_\beta-\beta L^\top(T(n)-[T])L
                +\beta\alpha\frac{\lambda^2}{q}aa^\top.
$$
The last term is positive semidefinite and bounded above by the version with $q_*$. Using opposite bounds for the two signs proves the assertion.

### Bounding the interpolation remainder at the poles

Use latitude $\pi v/2$, longitude $p$ in the first octant, and the unit north and east vectors $e_v,e_p$. A comparison with entries $h_{11},h_{12},h_{22}$ in the coframe above gives
$$
 \begin{aligned}
 R&=\frac{2L_0}{\pi} e_v,\qquad
 S=\frac{2C_0}{\pi\,\mathrm{sinc}(\pi(1-v)/2)}e_p,\\
 T&=h_{11}RR^\top+h_{12}(RS^\top+SR^\top)
       +h_{22}SS^\top+\alpha nn^\top ,
 \end{aligned}
$$
where $\mathrm{sinc}(x)=\sin(x)/x$ with value one at zero. Thus piecewise $C^{1,1}$ data with matching first derivatives in the closed rectangle have bounded first and second partials of $T$ on the same rectangle, with the second partials interpreted almost everywhere. The pole condition above makes the value independent of $p$ there.

Write $u=(r,z)$ with $r$ a planar vector, $\rho=|r|$. For nonpolar points set $b=|r_0|+|r_1|>0$, $\widehat r=r/b$, $\widehat\rho=|\widehat r|$. If $|r_i|/b\ge c>0$, the planar scalar product is nonnegative, giving $\widehat\rho\ge c/\sqrt2$ on the whole link. Such $c$ exists for a fixed pair of octant-preserving diffeomorphisms fixing the poles. Near the pole each horizontal projection in local disk coordinates has an invertible derivative and is comparable in norm to the common radial coordinate. Elsewhere compactness applies. For certification one needs bounds from the actual charts. For example if $m t\le|r_i|\le M t$ for a common positive radial parameter $t$, take $c=m/(m+M)$.

Let primes mean derivatives with respect to $s$. With $w=\det(\widehat r_0,\widehat r_1)$ the needed scalar formulas are
$$
 \widehat\rho'=\frac{\widehat r\cdot\widehat r'}{\widehat\rho},
 \quad \widehat\rho''=\frac{w^2}{\widehat\rho^3},\quad
 p'=\frac{w}{\widehat\rho^2},\quad
 p''=-2p'\frac{\widehat\rho'}{\widehat\rho},
$$
$$
 v'=\frac{2b}{\pi q}(\widehat\rho z'-z\widehat\rho'),
 \qquad
 v''=-\frac{2b}{\pi q}z\widehat\rho''-\frac{q'}qv'.
$$
These follow directly by differentiating the planar argument and $\operatorname{atan2}(z,\rho)$. Bound both signs of
$$
 T_{vv}(v')^2+2T_{vp}v'p'+T_{pp}(p')^2+T_v\,v''+T_p\,p''
$$
above by $2E$. The positive Dirichlet kernel gives the desired bound for (4). For a path along a knot line, use the second derivative of the restriction or its one-sided cell limit. For the piecewise smooth Hermite and spline data each knot is met only finitely many times unless the link follows it, since the coordinate functions are analytic in $s$ off the pole. Matching first derivatives removes any boundary term at crossings. At the pole itself the images coincide and one may take $E=0$. None of these bounds requires division by the vanishing physical radius. If a center interpolant has a jump of first derivatives across a knot, use (3) with separate interval enclosures there or subdivide the link and reapply the Dirichlet estimate between the crossing times.

### Six scalar derivative bounds suffice in the actual polynomial test

The [fourth-degree implementation](../scripts/r940_two_degree_four_material_signs_on_each_normalized_registration_chord_of_the_five_real_knots.py) uses a comparison given directly by the two by two matrix $J$ in the orthonormal north and east frame. This is a new choice of the continuous metric. It takes the framed values and first derivatives at the old Hermite knots, with a single shared mixed derivative per knot. A bicubic tensor Hermite polynomial on each rectangle then gives $J$. The pole and mirror data are imposed on $J$. In particular the mixed entry and its derivatives along each mirror vanish at every knot of that mirror. The final row is scalar independent of angle, with zero angular derivatives. Cubic interpolation on each edge proves these identities on the whole edge.

Let $\rho_*$ be the distance to zero of the segment joining $r_0,r_1$ off the pole, and $d=|n_1-n_0|$. Along the link use
$$
 \begin{aligned}
 v_1&=2d/(\pi\sqrt{q_*}),&
 p_1&=|\det(r_0,r_1)|/\rho_*^2,\\
 v_2&=(2p_1^2\rho_*/\pi+v_1d^2)/q_*,&
 p_2&=2p_1|r_1-r_0|/\rho_* .
 \end{aligned}
$$
They bound $|v'|,|p'|,|v''|,|p''|$ respectively. Indeed $|n'|\le d/\sqrt{q_*}$, $\rho''=\det(r_0,r_1)^2/\rho^3\le p_1^2\rho_*$ and $|q'|\le d^2$. The preceding formulas now apply. The path stays between the two endpoint longitudes since $p'$ has constant sign. Its latitude parameter stays within $v_1$ of its initial value.

Over the visited rectangles bound the six operator norms of
$$
 J-\alpha I,\quad J_v,\quad J_p,\quad J_{vv},\quad J_{vp},\quad J_{pp}
$$
by $M_0,M_v,M_p,M_{vv},M_{vp},M_{pp}$. The maxima of the corresponding Bernstein control norms suffice. On a rectangle of width $h$ for one variable, use three times the adjacent differences divided by $h$ for its first derivative and six times the second differences divided by $h^2$ for its second derivative. The mixed derivative uses nine times the rectangular difference divided by the product of the widths. These formulas follow by differentiating the cubic Bernstein basis. Define
$$
 \begin{aligned}
 B_1 &= M_v v_1+M_p p_1,\\
 B_2 &= M_v v_2+M_p p_2+M_{vv}v_1^2+2M_{vp}v_1p_1+M_{pp}p_1^2,\\
 W_1 &= \sqrt{(\pi v_1/2)^2+p_1^2},\\
 W_2 &= \sqrt{(\pi v_2/2)^2+p_2^2}+\pi v_1p_1/2 .
 \end{aligned}
$$
One may take
$$
 E=\left(B_2/2+2W_1 B_1+(W_2+2W_1^2)M_0\right)I.
$$
In fact, for the frame matrix $O=(e_v,e_p)$ the ambient angular velocity is $p'e_z-(\pi/2)v'e_p$. Its norm is bounded by $W_1$ and that of its derivative by $W_2$. Therefore $\|O'\|\le W_1$, $\|O''\|\le W_2+W_1^2$. Twice differentiating
$$
 T=\alpha I+O(J-\alpha I)O^\top
$$
bounds the resulting norm by $B_2+4W_1 B_1+2(W_2+2W_1^2)M_0$, proving the claim.

For an affine physical link set
$$
 D_-=[H]-\lambda Z_s-\lambda L^\top E L-\alpha\lambda^2aa^\top/q_*,
 \qquad D_+=[H]-\lambda Z_s+\lambda L^\top E L.
$$
These quantities bound $q\phi_s^*h$ from below and above. Thus (4) is precisely
$$
               (1-\epsilon)D_+\prec qG_s\prec(1+\epsilon)D_- .
$$
All three polynomials are of degree at most four, so one may apply both signs to their matched five Bernstein controls. If each lower and upper comparison control is positive definite, the required tolerance at a control is the maximum of the upper relative excess against the lower control and the lower relative deficit against the upper control. This use of a generalized eigenvalue on each **coefficient** tests the full interval by positivity of the Bernstein weights. The implementation evaluates these quantities in floating point on spatial grids. A rigorous global conclusion still requires enclosures on the entire spatial domain and for the numerical data.

## Transferring the larger integral-slope budget

The preceding physical transfer also works with the [integral slope and larger pointwise motion bounds](./R940-opening-the-three-mirrors-with-four-quadratic-physical-corrections-and-the-entire-thickness-budget.md#larger-pointwise-motion-with-integral-slope-bounds) at the knots. Use (1) for a smooth material target or (3) for the normalized interpolation on a continuous target. Keep (2) with $R=.298684$. At any knot the increment from $O_i$ now has position norm below $.000101+.000142=.000243$ and differential norm below

$$
                     (1+.000129)(1+.009549)-1<.009680 .
$$

The common 79 ppm bound transfers the latter to a norm below $.009681$ in the $O_s$ metric. The interpolated increment satisfies the same bounds, hence the added normal difference is below $.009682$. Adding the original $.00014,.0434$ costs still fits the full flow window. The endpoint calculation for these larger hypotheses gives $D_0<2.986807$ with the same marked ratio and simultaneous strict image displacement.