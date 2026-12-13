# Four diagonal transverse strips close exactly through the entire opening of the two-pole meridians

**Proved, with a finite verification.** We join each meridian of the [two-pole four-strip construction](R940-four-moving-meridians-with-exact-positive-and-negative-sides-and-transverse-geodesics-on-an-opening-sphere.md) to the next one by a transverse strip of fixed positive width. It runs from a lower station to an upper station, so the increasing height partly compensates for the contracting horizontal distance. The four joins use a single symmetric law of motion. Each half of a join uses nine oblique cylindrical bends whose angles solve four nonlinear endpoint equations. The common-metric part now includes a complete circuit around the poles passing through the four meridians, with the two polar disks still attached to every one of them.

The result is a connected sphere with eight open disks removed, embedded throughout a $C^2$-continuous motion with a single **exact metric**. On this object with boundary,
$$
 D<9.4,\qquad \delta_{\rm mat}>2.89>.30D,\qquad \delta_{\rm E}>.20 .
$$
The absolute principal curvatures are below $1.015$. These are local curvature and global embedding bounds. The global rolling-ball inequalities between different parts of this new surface and the completion of the eight disks are separate requirements. We make no claim that the old auxiliary spheres already contain these new strips.

## Reference profiles and the four equations

Use a parameter $\beta=.01+1.37t$ with $\lambda=\cos\beta$, $z=\sin\beta$. Take
$$
              A=.46,\qquad T=1.4,\qquad d=1.62,\qquad L=\pi/2 .
$$
Here $A$ is the distance to the edge of the cap along a marked radius. As in the preceding proof one can use its planar ports and both full polar disks. We first work with the limiting center curves. The turn of length $T$ has angle increasing linearly from zero to $\beta$. The middle part has the two straight lengths $d$ and a half-turn in the auxiliary angle varying linearly from $0$ to $\pi$ over length $\pi$. Set
$$
 w=\int_0^{\pi/2}\sqrt{1-\lambda^2\cos^2 u}\,du,\qquad
 Z=\frac{T(1-\lambda)}{\beta}+d z+w .
$$
The horizontal caps are at heights $-Z,Z$. All heights in this proof use the midplane as origin.

At distance $u_0$ into the lower straight length on the positive $x$ meridian, take a transverse line from its center to $y=.47$. At the end the framed position is
$$
 \begin{split}
 X&=(A+Tz/\beta+\lambda u_0,\ .47,\ -w-z(d-u_0)),\\
 U&=(\lambda,0,z),\qquad E=(0,1,0),\qquad N=(-z,0,\lambda).
 \end{split}
$$
The plane contains $U,E$ with inward normal $N$. The half-turn
$$
                    J(x,y,z_3)=(y,x,-z_3)
$$
carries the start to the corresponding upper station on the positive $y$ meridian and takes its normal to the same side of the material. We build one half-strip, then apply $J$ and reverse the order. The other three joins use quarter rotations. The lower lead goes to the next meridian and the upper lead comes from the previous one, on opposite transverse sides.

For reproducibility use [the verification script](../scripts/r940_close_four_diagonal_strips_through_the_entire_opening_of_the_two_pole_meridians.js), run with Node and no arguments. Its parameters are $u_0=.5767754$, $\ell=4.3180050$ and the nine pairs of angles in $\texttt{directions}$. The center polygon in the **flat material** has nine segments of length $\ell/9$. For a pair $\alpha_i,\psi_i$ the segment has angle $\alpha_i$ in the material basis $U,E$, with the direction of curvature at angle $\psi_i$. The unit direction of curvature and its perpendicular, in space at the start of this segment, are
$$
 p=\cos\psi_i\,U+\sin\psi_i\, E,\qquad q=-\sin\psi_i\,U+\cos\psi_i\,E .
$$
Write
$$
       h_i=(\ell/9)\cos(\alpha_i-\psi_i)>0,\qquad
       b_i=(\ell/9)\sin(\alpha_i-\psi_i).
$$
With signed curvature $k_i$, bend through angle $a_i=h_i k_i$. The displacement and frame update are
$$
 \begin{aligned}
 X_{\rm next}-X &=h_i\left(\frac{\sin a_i}{a_i}p+
                      \frac{1-\cos a_i}{a_i}N\right)+b_iq,\\
 p_{\rm next}&=\cos a_i\,p+\sin a_i\,N,\qquad
 N_{\rm next}=\cos a_i\,N-\sin a_i\,p ,
 \end{aligned}
$$
with continuous evaluation at zero. Keep $q$ fixed and recover the next $U,E$ by the inverse change of basis. These are precisely the position and differential of the cylindrical immersion of a neighborhood of the segment. All trigonometric parameters quoted in the script are angles in radians.

The residual $f$ at the end of the ninth step is
$$
                f=\big((X_1-X_2)/\sqrt2,\ X_3,\ (N_1-N_2)/\sqrt2,\ N_3\big) .
$$
When $f=0$ with $N_1+N_2<0$, position lies on the axis of $J$ and the tangent plane is perpendicular to it. On this plane $J$ acts by minus the identity. We will have plane neighborhoods of the end, so the half-turn attaches the other half in a full open neighborhood, with the material identification given by a plane half-turn. All transitions in the material descriptions are independent of time.

## Solving on every time interval

Here are the bounds used to check the continuation, including the choices that make adjacent intervals yield the same solution at a common endpoint.

The script defines $6145$ anchors at equally spaced $\beta$ values. At each it produces a trial nine-vector $k_j$ and a nine by four matrix $R_j$. The real constants of these trial arrays are their floating point values. The thirteen rows in $\texttt{guide}$ only give initial values to generate them. The proof uses the checked residuals and right-inverse inequalities, so it does not assume convergence of the generating Newton iterations. The anchors obey
$$
 \|f_j\|_\infty\le E_j<6\cdot10^{-8},\qquad
 \|D_k f_j R_j-I\|_{\infty\to\infty}<.001 .
$$
Use linear interpolation of both trial arrays within each interval, denoted by $k^0,R^0$. We solve for $k=k^0+R^0\xi$.

For interval length $h=1.37/6144$ and adjacent trial arrays indexed by $j,j+1$, put
$$
 \begin{aligned}
 S &= h+\sum_i h_i |k_{j+1,i}-k_{j,i}|,\\
 r_i&=\max\{\|(R_j)_{i,*}\|_1,\|(R_{j+1})_{i,*}\|_1\},\qquad B=\sum_i h_i r_i,\\
 H&=\max(E_j,E_{j+1})+(335h^2+4.4 S^2)/8,\qquad \rho=2.2 H .
 \end{aligned}
$$
Each tangent and the normal are products of rotations in the successive **material** frames. Along the linear interpolation their derivative in fractional interval parameter is bounded by $S$, and their second derivative by $S^2$. This follows by the product rule and unit generator norms, including the initial rotation by $\beta$. The same bounds apply at a fraction of any segment. Integrating unit tangents adds a factor at most $\ell<4.4$ to position bounds. The second derivative of the starting position contributes at most $335 h^2$. In fact the horizontal term $Tz/\beta=T\int_0^1\cos(a\beta)\,da$ and the straight terms together contribute less than $5h^2$. For the square root defining $w$, write $q=\sqrt{\sin^2 u+\sin^2\beta\cos^2u}$. Then $|q_\beta|\le1$ and $|q_{\beta\beta}|\le2/\sin(.01)$. This gives the claimed bound. Consequently $\|f(k^0,\beta)\|_\infty\le H$ by linear interpolation error.

For a variation $R^0\delta\xi$ with $\|\delta\xi\|_\infty\le1$ the angular bound is $B$. The mixed derivatives with the preceding interpolation direction are bounded by $4.4SB$ in the residual, and two correction directions by $4.4B^2$. For the right inverse at an interior fraction $a$, compare $D_k f$ there to the left and right endpoint derivatives and use the convex combination of the two endpoint right inverses. The extra bound is $4.4SB\cdot 2a(1-a)\le2.2SB$. On the whole correction cube the map
$$
                    \xi\longmapsto \xi-f(k^0+R^0\xi,\beta)
$$
therefore has Lipschitz constant at most
$$
                    \Lambda=.001+2.2SB+4.4 B^2\rho .
$$
The run on $6144$ intervals gives the following strict upper bounds.
$$
 \begin{array}{c|ccccc}
       &\rho&\Lambda&S&B\rho&\displaystyle\max_i |k_i|\\ \hline
       &.00000613&.181&.001088&.000299&.990
 \end{array}
$$
The last entry includes $\rho\max_i r_i$. Since $H+\Lambda\rho<\rho$, contraction gives a unique solution in the cube, continuously depending on $\beta$. At a common endpoint the two trial arrays are identical on both sides. The two concentric correction cubes there are nested, so the fixed points agree. This proves full continuous closure. The endpoint sign is checked at the anchors, where $N_1+N_2<-1.4$, and persists by the angular bound $S+B\rho$.

### Error budgets for the finite verification

The recurrence at the anchors uses elementary Taylor polynomials and binary64 arithmetic. In particular it does not require library sine or cosine accuracy. The following estimates explain the slack in the tests.

* The composite midpoint rule in $w$ uses $4096$ panels. For fixed $\lambda$, $q'(u)$ is nonnegative, at most one, and first increases and then decreases on this quadrant. Indeed its square is $\lambda^4 x(1-x)/(1-\lambda^2 x)$ with $x=\cos^2 u$, with just one interior maximum by differentiation. Thus $\int |q''|\le2$. The panel error for length $\Delta$ is at most $\Delta^2\int_{\rm panel}|q''|/8$ by the integrated Taylor remainder, so the total error is below $3.68\cdot10^{-8}$.
* At the checked arrays and their single-coordinate displacements of $.001$, all trigonometric arguments have magnitude below $1.6$, and $|a_i|<.49$. The degree 25 and 26 sine and cosine polynomials have truncation errors below $10^{-21}$ there. The two divided functions use series through the denominators $13!,14!$, with truncation errors below $10^{-16}$ by the next terms. Absolute errors below $2\cdot10^{-14}$ suffice for all four scalar functions, including the decimal angle rounding and argument formation. For instance the sum of absolute terms of the first two series is at most $\cosh(1.6)$ for either series. Even $40$ successive relative errors of unit $2^{-53}$ on these terms cost less than $1.2\cdot10^{-14}$ in total. For the divided functions the arguments $h_i k_i$ inherit the rounding in $\cos(\alpha_i-\psi_i)$, multiplied by less than $.49$, and the absolute derivatives of the functions are at most $1/2$ by their integral formulas.
* In $w$ all square roots are above $.0099$; even $10^{-13}$ absolute error in their inputs costs less than $6\cdot10^{-12}$ per term. Accumulation and the final scaling then keep the arithmetic error below $2\cdot10^{-11}$. In the starting horizontal coordinate the division by $\beta\ge .01$ costs less than $5\cdot10^{-12}$ in absolute error. In the frame recurrence a bound of $10^{-12}$ per step in Euclidean matrix norm is ample. Explicitly each column of the update is the old column plus a linear combination of three columns. For $U,E$ the coefficients use $(\cos a_i-1)$ times two of $F,G$ and $\sin a_i$ times one, where $F=\cos\psi_i,G=\sin\psi_i$; for $N$ they are $\cos a_i-1,-F\sin a_i,-G\sin a_i$. Each coefficient error is below $10^{-13}$ by the preceding scalar bounds and the fewer than twenty rounded arithmetic operations per component. The same bound of $10^{-12}$ applies to one displacement update at fixed input frame by its two terms of lengths below $.49$ and $\ell/9$. Previously incurred frame error is multiplied on the right by an orthogonal matrix, and contributes to each position update with factor below $.49$. Altogether $2\cdot10^{-10}$ suffices for the arithmetic error in each residual. The script adds $5\cdot10^{-8}$ to each anchor residual norm to include both arithmetic and quadrature.
* In the centered derivative differences the quadrature value is identical on the two sides, hence its analytic error cancels. The third derivative bound in one curvature coordinate is $4.4(.49)^3$ by the same rotation product argument. The truncation plus arithmetic error in each derivative entry is below $4\cdot10^{-7}$, using step $.001$. The tested row sums of $R_j$ are below $200$, so the induced row error is below $.00072$. The maximum individual defect using the computed derivative is checked below $10^{-8}$. The dot products in this test add less than $10^{-10}$ per entry, by nine terms with factors below $200$ and $3$. This proves the $.001$ inequality.
* In the remaining scalar bounds one may allow $10^{-9}$ absolute error in every quoted result. For example the sums $S,B$ have nine nonnegative terms, the errors in their multipliers $h_i$ are below $2\cdot10^{-14}$, and the largest row sum used in the run is below $22.56$. The explicit positive margins in $S$ and the final outward rounding of the displayed bounds absorb these errors.

## Embeddedness and rounding to actual strips

The same run gives these endpoint bounds on all nine segments of the left anchors. For $V$ the unit forward tangent at either end of each individual segment,
$$
 \begin{array}{rl}
       X_1&>1.565,\qquad V_2>.099,\\
       X_1-X_2&>.282 \quad\text{through segment eight},\\
       V_2-V_1&>.556 \quad\text{on segment nine}.
 \end{array}
$$
On going from an anchor to an actual solution in its interval, the tangent error is below $.0014$ by $S+B\rho$. The position error is below $.008$ by $6h+4.4(S+B\rho)$, the first term bounding change of the starting position by the first derivative formulas. Between the endpoints of one segment, both position and unit tangent have interpolation error at most $(\ell/9)^2/8<.029$ by the curvature bound and constant cylinder bending. Thus on the whole half-path $X_1>1.52$, the second coordinate increases strictly from $.47$, and $X_1>X_2$ until the common endpoint. For the last assertion use the strict sign of $V_2-V_1$ throughout the last segment and exact equality of the two coordinates at its end.

These strict orderings separate the path from its half-turned copy, the other three joins, both poles, and the four axial center meridians. The two straight leads are on opposite sides of their respective meridians, with the lower one on the positive transverse side and the upper on the negative. They meet no other segment except at the intended endpoints. The initial and final cap turns and middle profiles themselves are disjoint off the poles by their positive radial coordinates and strictly increasing heights. As in the preceding construction choose the planar ports on the fixed polar graphs, for instance with the original half-scale disks further scaled by $.60$. Below radius $A$ use fixed flat extensions to the starts of the first turns.

For a $C^2$ construction round the reference meridian at the starts and ends of the turns by cutting off the angular speeds on short end intervals and renormalizing their integrals. Use symmetric cutoffs for the middle turn. Its speed can be kept below $1.005$, and the induced meridian curvature is no greater, as in the previous proof. For each oblique segment replace its constant signed curvature by $k_i$ times a smooth cutoff in the direction $p$, equal to one except in small intervals at the two ends of the projected length $h_i$, and zero in neighborhoods of the ends. The resulting cylinders and intervening planes are exact isometries of the flat material. They give functions of the curvature parameters converging with their first parameter derivatives to the preceding position and frame updates, uniformly on the compact parameter boxes. This follows by integrating tangents whose angles are integrals of the cut-off curvatures. Thus the same strict contraction and inward mapping estimates persist for sufficiently short fixed cutoffs. Solve with the rounded maps, including the modified starting data, to restore exact closure on the whole time interval. Continuity at the shared anchors holds as before. All the strict geometric bounds just used persist as well.

At a corner of the center polygon the incoming and outgoing maps now have overlapping planar ends in the same material coordinates. They agree there by the frame formulas. Use a narrow rectangle on each straight material segment and an even smaller plane neighborhood of each vertex. A positive width exists since all $h_i>0$, the end cutoffs leave a fixed plane margin, and incident rays do not retrace one another. The same procedure works at the two leads and at the midpoint using $J$. At the lead departure from a meridian the station is interior to a flat rectangle, and the two strips have a planar overlap. Choose the widths small enough also at these junctions. The separated compact parts of the center paths remain separated uniformly in time, and local injectivity at the joined regions follows from the common planes or ordinary immersion charts. More formally, intersections for widths tending to zero would have limiting points on the center paths at one time. The separation just proved leaves only a common local chart at that limit, where injectivity persists by the full-rank derivative. This gives fixed positive widths for the full motion.

The saddle and elliptic extensions of the preceding result may be retained on the turning part by using their exact rectangles away from the two lead stations. Keep the central widths small and use those extensions as additional side rectangles. At the lead stations keep flat material. All perturbations can be chosen small enough that the absolute principal curvatures stay below $1.015$. The connected neighborhood of the two cap disks and four meridians was a sphere with four holes. Each new strip joins two boundary intervals facing one another in a single hole. Its normal orientation matches at both ends by $J$. It splits that boundary into two, increasing the number of holes to eight with genus still zero. Rounding free edges within the available open sets does not change these properties or the metric. With the fixed planar identifications the whole motion is continuous in $C^2$.

## Quantitative displacement

At the initial anchor the nine successive positions satisfy $|X|<4.661$ and $|X_3|<.997$. The lead endpoint itself has $|X_3|<1.011$. The preceding error estimates give $|X|<4.70,\ |X_3|<1.06$ on the initial diagonal half-path. The initial meridian radii are at most $A+T+d+1=4.48$ and
$$
             Z_0\le1+(T+d+\pi/2)\sin(.01)<1.046 ,
$$
using $\sqrt{1-\lambda^2\cos^2 u}\le\sin u+\sin\beta$. Thus the initial diameter stays below $9.4$ and its vertical width below $2.12$ with small positive widths and rounding.

At the end
$$
          Z_1\ge T(1-\cos(1.38))/1.38+(d+\pi/2)\sin(1.38)>3.95 .
$$
The two poles give $\delta_{\rm mat}>2.89$ by the change in their separation. For unmarked displacement, at the end the four meridian midpoints lie in the central plane at axial radii
$$
                A+T\sin(1.38)/1.38+(d+1)\cos(1.38)>1.94 .
$$
Together with the two poles they have minimum width at least $2/\sqrt{2/1.94^2+1/3.95^2}>2.58$ in the limit of vanishing polar and rounding changes. This follows by bounding each coordinate of a unit direction by the maximum absolute support divided by the corresponding radius. These points alone give final minimum width above $2.55$ after the small changes. Minimum width differences are at most twice Hausdorff discrepancy in any alignment, so $\delta_{\rm E}>.20$.

The new strips impose exact moving data on both sides of every previous gap. A completion must still supply full metric agreement and the required global thickness.
