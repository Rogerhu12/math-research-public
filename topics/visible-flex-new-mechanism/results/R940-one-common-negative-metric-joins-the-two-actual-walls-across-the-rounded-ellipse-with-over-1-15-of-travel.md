# A common metric on an actual wall-to-wall connector with over 1.15 of travel

**Proved.** For the [two-positive-curvature arm](R940-a-rounded-elliptical-U-with-no-active-straight-tail-and-actual-framed-geodesics-at-every-station.md) one can join the two moving cylindrical walls by a smooth strip of **positive width with a single exact metric**. Its two ends agree on open sets with the actual registered wall maps. The middle has strictly negative curvature. The connector is an embedding with ordinary normal radius greater than one throughout. This holds at any selected initial station
$$
                 P+.01\le s_0\le S-E-.01
$$
with the same strip metric and uniform positive sizes for the whole station and clock rectangle. The connectors at different stations are alternative placements. A simultaneous sewing into the full roof is not proved here.

The centerline is geodesic of the original meridian length between the marks at height $.095$. At the inner mark it starts vertically. At the outer mark it is incident at an arbitrarily small fixed nonzero angle to the downward vertical. This change of the initial metric and terminal incidence is part of the construction. At $s_0=3.69$ the endpoint distance increases by more than $1.15$. In particular there is an actual change within the connector, even after allowing overall rigid motion.

The ingredients are the true end frames, two small common collars, a control construction for a frame and position in space, and the strictly hyperbolic Gauss–Codazzi equations. A finite, possibly large, number of rotations in the control construction suffices. All parameters of the selected common metric are fixed thereafter.

## Wall data

Use the notation of the linked arm and orient space with the two planar coordinates first and the height direction $W$ last. Increase the longitudinal wall label in the direction of the axis tangent $T_\theta=(\cos\theta,\sin\theta,0)$, so $T_\theta\times W=n_\theta$. At each of the two feet let $x$ denote signed longitudinal offset arclength from the mark, $y$ height above the mark. The wall metric is $dx^2+dy^2$ on a true neighborhood on both sides of zero height. Use the normal $n_{\theta_i}$ at the inner foot and $-n_{\theta_o}$ at the outer one. The longitudinal normal curvatures, denoted $a_i,a_o$, satisfy
$$
       -.98<a_i<-c_0<0<c_0<a_o<.98                                  \tag{1}
$$
for a fixed $c_0>0$ in sufficiently short uniform wall intervals.

Here are details ensuring tangential analyticity for the small collars to follow. Smooth the axis curvature by multiplying
$$
 k+(1/B-k)\big(\eta_\epsilon*
          {\bf 1}_{[P+Lq,P+Lq+BF]}\big)(s)
$$
by a smooth cutoff positive on $(P,S-E)$, one outside the two end layers of that interval of width $\epsilon$, and zero outside the interval. Take $\eta_\epsilon$ a Gaussian of width $\epsilon$, and normalize the integral to $1.855$. This tends uniformly in clock to the earlier axis in position and tangent, with curvature upper bound $1/B+o(1)$ and the same straight germs. The strict geometric and frame estimates persist. The offset arclength derivatives $1\pm b\kappa$ stay between $.47$ and $1.53$, with the smoothed section half width in place of $b$ if needed. The selected material offsets stay at least $.01\cdot .47$ in their own arclength inside the active interval and therefore more than $.003$ inside in axis station. Use $\epsilon$ sufficiently small. The horizontal curve germs are analytic in the longitudinal label with smooth parameters and uniform local analytic bounds by the inverse function theorem and compactness. Formula (1) follows from the signed curvatures $-\kappa/(1-b\kappa)$ and $\kappa/(1+b\kappa)$.

At $s_0=3.69=P+BF$, the limiting initial separation is $2b=2.26$. At clock one the initial labels $s_0\pm bF$ give limiting planar positions
$$
        (1.98719\ldots,1.26421\ldots),\qquad(5.17674\ldots,.03780\ldots).
$$
Their distance exceeds $3.417$. These numbers follow by integration over the two constant-curvature intervals as in the linked frame check, or by using its position function at the indicated two labels. This gives the stated travel under small smoothings.

## Two collars with the same prescribed curvature law

Start the geodesic at the inner mark with tangent $T=W$, conormal $P_*=T_{\theta_i}$. At the outer mark finish with
$$
 T=-\cos\epsilon_1\,W+\sin\epsilon_1\,T_{\theta_o},\qquad
 P_*=\cos\epsilon_1\,T_{\theta_o}+\sin\epsilon_1\,W
$$
for a small positive $\epsilon_1$. Use $N=P_*\times T$ everywhere. These orientations agree with the chosen normals at the two ends. First choose the incidence angle small, then a positive $m_0$ with $m_0<c_0\sin\epsilon_1/10$, then a sufficiently small collar thickness $\sigma$.

On each wall take the metric
$$
                 dy^2+J(y)^2dx^2,\qquad
 J''=m_0^2 f(y/\sigma)^2J,\qquad J(0)=1,\quad J'(0)=0 ,
$$
where $f$ is smooth, zero for negative arguments and at zero, positive immediately afterwards and one from $1/3$ onwards. Take $0\le f\le1$. The curvature is $-m_0^2 f^2$. Solve for the first row $a,b'$ of the covariant second form in order $x,y$, with initial values $a=a_j(x), b'=0$ on $y=0$. The last entry is
$$
                   c=((b')^2-m_0^2 f^2 J^2)/a .
$$
In particular the equation is nonsingular by (1) even at zero curvature. The Codazzi equations in the $y$ direction have the form
$$
                 a_y=b'_x+\mathcal L_1,\qquad b'_y=c_x+\mathcal L_2 ,
$$
with the lower-order terms given by the metric connection. They contain no transverse derivative of $f$. Thus $a=a_j(x)+O(\sigma)$ and $b'=O(\sigma)$ uniformly through $0\le y\le\sigma$ on a shorter fixed longitudinal interval.

For clarity, the analytic-in-$x$ existence argument here needs no analytic cutoff. After subtracting the analytic data and multiplying the evolution by an auxiliary parameter $\lambda$, the unknown $U$ has zero data and satisfies $U_y=\lambda[A(x,y,U)U_x+B(x,y,U)]$. The coefficients have uniformly convergent analytic majorants in $x,U$ on a small polydisk, with $y$ only a smooth parameter. The entries of $J,J'$ are uniformly bounded and $a$ stays separated from zero on that polydisk. The power series recursion in $\lambda$ by integration from zero is majorized coefficientwise in $x$ by the scalar equation
$$
       w_t=C(1+w_x)/(1-(x+w)/R_0),\qquad w(0,x)=0.
$$
Indeed take $C$ large and $R_0$ small for the coefficient bounds and the fixed number of components. The coefficient at order $j$ of the integrated equation is bounded by $y^j$ times the coefficient of $t^j$ for $w$, since integration of $y^{j-1}$ gives $y^j/j$. The implicit solution $w=Ct/(1-(x+w)/R_0)$ is convergent and has nonnegative coefficients. This proves the assertion at $\lambda=1$ with uniform room, also for parameters by the same majorant on local analytic parameter neighborhoods. The wall data here are jointly analytic on these neighborhoods, including in the clock by integration of the Gaussian with fixed station cutoff and analytic endpoints. The equations then give smoothness in $y$. On $y\le0$ the solution is the given cylinder. Integrating the compatible frame equations from that cylinder produces both actual collar immersions, with absolute principal curvatures strictly below one and a uniform margin.

Follow the indicated centerline geodesic from either mark into its collar, backwards from the outer one. Finish this preliminary extension at $y=2\sigma/3$, reserving overlap. The two lengths and the Fermi charts along the geodesics are determined by their metrics and incidence, independent of placement. On the overlap of constant curvature $-m_0^2$ the normal curvature $\kappa$ of the geodesic is positive at **both** ends. On the inside this follows from $a<0$ and $(b')^2<m_0^2J^2$. On the outside $a>0$ and the tangent has longitudinal component $\sin\epsilon_1+O(\sigma)$ in magnitude. Its term at least $c_0\sin^2\epsilon_1+O(\sigma)$ dominates the adverse transverse term of magnitude at most $2m_0^2/c_0+O(\sigma)$. This explains the chosen oblique incidence.

## A fixed metric along the middle

Write $s$ for arclength along the connector and $z$ for its signed Fermi distance. Along the geodesic use
$$
 \gamma'=T,\qquad T'=\kappa N,\qquad P_*'=\tau N,\qquad
                       N'=-\kappa T-\tau P_* .
$$
From the two overlaps across the middle take one metric
$$
                    dz^2+\cosh^2(m(s)z)\,ds^2 .                     \tag{2}
$$
Its Gaussian curvature is $-m(s)^2$, even when $m$ varies, by the Fermi curvature formula. It agrees intrinsically with the collar germs, since in constant negative curvature the geodesic Fermi coefficient has value one, zero normal derivative and satisfies the same Jacobi equation. The positive function $m$ is $m_0$ near both overlaps and $m_*=.996$ throughout the main interval. Its two ramps occupy arbitrarily short lengths. If $\kappa>0$, the complete shape operator at the center is
$$
        \begin{pmatrix}
           \kappa&\tau\\ \tau&(\tau^2-m^2)/\kappa
        \end{pmatrix}.                                               \tag{3}
$$

First use the true collar data on smaller overlaps. On short additional intervals at constant $m_0$ continue (3) to $\operatorname{diag}(m_0,-m_0)$ keeping $\kappa>0$ and both eigenvalues strictly within $(-1,1)$. To do so extend a short piece of the known data by a smooth stopping of their parameter, then rotate the positive eigenvector to $T$ by decreasing its unsigned angle, choosing the sign with positive $T$ component. This increases or preserves the first entry. Bring the positive eigenvalue $\lambda_+$ to $m_0$ within $(m_0^2,1)$ with the other equal to $-m_0^2/\lambda_+$. All changes can be constant near their joins. On the two ramps take the diagonal pair $m,-m$. For fixed choices these operations have uniform margins and are smooth in the placements. They cost arbitrarily little in position and frame by shortening the intervals. The full arclength between the original two marks is always the original meridian length $l$.

## Exact frame and position control at the fixed negative curvature

For the first step allow the pair $(\kappa,\tau)$ to be in the triangle
$$
                    \kappa\ge0,\qquad \kappa+|\tau|<m_* .
$$
This step concerns only the curve and its frame. The reference curves from the linked frame calculation have precisely such controls, with a uniform gap at the slanted sides. Their two bends have positive curvature below $.995$ and zero $\tau$, and their two vertical rotations have $\kappa=0$, $|\tau|<.99$. The intervening horizontal part has both zero. Choose the quarter-turn pulses constant on an interior subinterval of each bend. The resulting reference endpoint pose is exact with vertical incidence, before the small collar operations.

The endpoint map of the reference controls has six independent smooth variations supported within the constant positive part of the first bend. A curvature variation at a point acts on the later frame and curve by rotation about the line through that point in direction $P_*$. A mixed variation acts about the tangent there, up to sign. These statements follow by differentiating the frame equations, or by applying a small instantaneous rotation to the moving frame and evolving the tail equivariantly. Choose the origin at the center of this circular piece. Three distinct points give three parallel axes along $P_*$ whose moments are affinely independent in the bend plane. They span rotations about $P_*$ and translations in the bend plane. The three tangent axes have directions spanning that plane and equal nonzero signed moments along $P_*$. They span the complementary three dimensions, since three distinct directions on the unit circle are affinely independent. Smooth unit-integral bumps near the three points preserve the rank. Use fixed relative locations within the first turn as the preceding leg length varies. Compactness gives a uniform inverse bound, and a common small neighborhood of the six parameters stays in the triangle.

The collars and their auxiliary intervals perturb this endpoint map arbitrarily little in value and in its derivatives with respect to the six parameters. For example retain the reference controls on the central interval at their original arclengths, replacing only very short portions at the ends by the above operations. The two short pieces have bounded frame speeds. The outer target frame changes by $\epsilon_1$, and the induced perturbations in the endpoint and its derivative follow by the linear frame evolution. These observations are uniform in both placement parameters.

We now realize the frame endpoint **exactly** using controls on the open right semicircle
$$
                        \kappa^2+\tau^2=m_*^2,\qquad \kappa>0.       \tag{4}
$$
Such controls make (3) have zero trace and eigenvalues $\pm m_*$. We detail the approximation in the endpoint map because positional convergence without differential control need not solve the six constraints.

Divide the central interval into $n$ equal cells of length $\Delta$, and put $\eta=n^{-1/2}$. In each cell use the mean reference controls with $2\eta$ added to the first coordinate. For large $n$ this point is a strict convex combination of
$$
       Q_\pm=(\eta,\ \pm\sqrt{m_*^2-\eta^2}),\qquad Q_c=(m_*,0).
$$
The coefficient of $Q_c$ is at least $\eta/(m_*-\eta)$, and the other two coefficients are bounded below by a positive constant from the uniform slanted-side gap. The coefficients are smooth in the parameters with bounded derivatives, since the vertices stay uniformly affinely independent.

Use these three proportions as times within the cell, splitting the $Q_c$ time equally between the two ends, with $Q_+,Q_-$ in between. Smooth each internal jump over a fixed time $\eta^2\Delta$ by an angular transition on (4), flat at its two ends, taking half the time from each adjoining constant part. The stage starts and finishes constantly at $Q_c$, matching the ramps. This gives smooth controls with $\kappa\ge\eta$ for fixed $n$.

In a moving frame a constant pair advances the rigid pose by right multiplication by a matrix exponential whose generator is affine in the pair. The time of each transition is independent of the parameters, as is its matrix. The resulting cell multiplier has expansion
$$
       I+\Delta\,\mathcal A(\bar\kappa,\bar\tau)
                        +O(\Delta^2+\eta\Delta),
$$
where $\mathcal A$ is that affine generator and the bar is the unshifted cell mean. This expansion holds also after one differentiation in the six correction parameters. Indeed each constant time and each of its derivatives are $O(\Delta)$, while the transition times total $O(\eta^2\Delta)$ per cell. The multiplier for the true reference controls has the same leading terms with $O(\Delta^2)$ error by direct integration. Products over the bounded interval differ by $O(\Delta+\eta)$ in value and derivative, by telescoping or applying the same product estimate to the derivative system. Partial products converge in value uniformly even inside cells, since all speeds are bounded.

Use local rigid-motion coordinates centered on each desired endpoint pose. The uniform invertibility obtained above gives a single small ball of correction parameters on which the endpoint derivative, multiplied by its reference inverse, differs from the identity by less than $1/2$. To retain this choose the incidence and collar errors sufficiently small, followed by large finite $n$. The value error at zero can be made arbitrarily small. The inverse-function contraction on this ball yields a unique nearby correcting parameter vector, smooth in the entire placement rectangle by the implicit function theorem. This locks both the position and the entire frame. It also gives uniform closeness to the reference curves in position, tangent and conormal. This argument requires no smallness of derivatives of the rapid controls in arclength.

## A genuine strip and its normal radius

Keep the selected finite $n$. With (2) fixed, use the first row from (3) as Cauchy data all along the middle, including the true collar overlaps. The [strictly hyperbolic continuation](R940-exact-full-time-attachment-on-arbitrarily-many-open-arcs-of-one-negative-annulus.md) applies. In fact for covariant first row $A_1,B_1$ in the $s,z$ coordinates the transverse system has two distinct speeds $(B_1\pm\sqrt{-K\det g})/A_1$. Its data have a positive lower bound on $A_1$ on the chosen compact interval. All data and their derivatives are bounded at the selected finite frequency. There is therefore a common positive strip width with smooth solutions and smooth dependence on the parameters. Integrate the compatible frame system aligned with the prescribed centerline. The two collar germs agree on open overlaps by uniqueness and finite propagation, with the actual positions by the endpoint construction. Shrinking the width if necessary gives one common material strip including a small open piece of each original wall.

For clarity, the normal radius can be kept strictly above one. In the reference family all long centerline chords obey the two-sided normal inequality with strict margin from the convex stadium in the linked construction. The new centerlines converge to them in first-order position and frame as the incidence, collar errors and control approximation errors go to zero. For short centerline pairs the ambient curvature is uniformly bounded below one in the sense $|\gamma''|\le c_*<1$, with $c_*$ independent of the approximating frequency. This follows from (1), the small curvature of the collars, and the eigenvalue bounds through the rotations and on (4). Along the middle a fixed margin works even on very rapid transitions. On a short centerline interval of length $d$, the normal component of its chord is therefore at most $c_*d^2/2$, and the chord is at least $d(1-O(d^2))$. This proves the strict ordinary normal chord test on the full centerline. Injectivity follows by the same local and distant split. After fixing all choices, the second forms on a sufficiently thin strip keep a uniform strict margin by continuity. Extend the two ends a little in the wall pieces and use local surface graphs for short pairs, and compactness with the centerline comparison for the remaining pairs. This proves an ordinary normal radius greater than one for the resulting positive-width strip. It does not assert rolling inequalities with every other point of the U.

The use of rapid controls is confined to solving a finite endpoint equation **before** selecting the exact metric strip. There is no limiting-width or limiting-frequency claim of a compact solution. The remaining work includes joining such a strip to the surrounding physical roof while preserving its normal margins and filling the rest of that roof with one common metric.
