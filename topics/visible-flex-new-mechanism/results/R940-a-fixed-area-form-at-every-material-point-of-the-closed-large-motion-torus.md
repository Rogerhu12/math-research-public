# A fixed material area form on the entire large-motion torus

**Proved with a finite enclosure.** In the [two-parameter physical family](R940-a-full-curved-face-parameter-on-a-closed-rolling-torus-with-the-wide-material-crossings.md) a suitable path and small changes on the actual disks give a smooth embedded torus motion with

$$
 D_0<9.996,\quad \operatorname{reach}\ge 1.0005,\quad
 \delta_{\rm mat}>3.003,\quad \delta_{\rm E}>1.046,
 \qquad dA_{F_\tau}=dA_{F_0}\ \text{everywhere}.
$$

The identity holds at **every material point and every time**. The whole previous common metric on area above $89.35$ is retained, including both signs of moving curvature and the common intrinsic distances through the transverse rectangular chart. On the remaining eight disks this gives exactly the determinant of a common metric. The two reciprocal eigenvalues relative to $F_0^*e$ there are not known to be close to one. This leaves the shear problem open.

The first step changes the shape in the eight disks so their areas agree. An area-preserving material correspondence supported inside those disks will then suffice. The moving coordinates $t,d$ and all core dimensions below are those of the linked construction.

## Counting the area before smoothing

Use the solid with the inner hole temporarily filled. Write $s=1.001$. The surface area at distance $s$ is

$$
 8I(t,d)+4\pi s^2,\qquad
 I=\int_{\text{faces}}(1+s\operatorname{div}_{\Sigma}N)\,dA+
 s\int_{\text{edges}}\theta\,d\ell, \tag{1}
$$

where only one octant of the outer core contributes to $I$, no artificial cutting faces or edges are included, and $\theta$ is the exterior normal angle. Reopening the hole adds a fixed constant independent of both parameters, since the hole, its rounds and the flat surrounding collar are unchanged. Filling the hole retains the normal inequalities for the outer boundary, as these were proved directly by the outer constraints.

Here are details justifying (1) even when the outer faces have concave parts. Take smooth surface patches, edges and vertices by subdividing at the intersections of the defining planes, quadrics and circular rises. In any fixed pair of axial branches the ordered active lines in a horizontal slice change only at finitely many heights, apart from possible persistent equalities. This follows by eliminating the square roots or by the analyticity of those branches past their closed intervals. Along a persistent triple contact the intermediate horizontal normal is a positive combination of the two extreme directions. Differentiating the equalities in height gives the same combination for the full normals, so the two extremes still describe the edge. Inserting the intermediate normal simply splits its angle. The same conclusion follows at a horizontal edge by restricting to a perpendicular plane.

Parametrize the outer parallel surface by $P+rN$ for core foot $P$ and outward unit normal $N$ in the active cone, $0<r\le s$. The two-point ball inequality in the linked proof implies
$$
 |(P+rN)-(P'+rN')|\ge (1-r/(2s))|P-P'|.
$$
Thus the charts cover with no overlapping interiors, and on each smooth face or edge their derivatives cannot kill a direction moving the foot. Edge directions with fixed foot run along circular arcs of normals. On a face the area element has constant and first order terms $1+r\operatorname{div}_{\Sigma}N$. On an edge the first term is $r\,d\ell\,d\theta$, since the edge tangent is perpendicular to the normal arc. Vertices have only a quadratic term. In each chart the remaining term is $r^2$ times the **signed** spherical area element of $N$, by expanding the oriented cross product and taking its dot product with $N$. The orientation from small $r>0$ cannot change by the derivative bounds just given.

At $r=s$ the integral of this signed spherical area is $4\pi$. Indeed $N$ is homotopic by normalized linear interpolation to the radial map of the outer parallel surface about zero. Its horizontal components have compatible signs with those of the position, by the reflected inequalities. On the vertical axis the normal points away from zero. Antipodes are therefore excluded. The integrals agree by applying Stokes to the interpolation on the finite smooth patches, with cancellation on their boundaries. The radial map has integral $4\pi$ by the flux of $x/|x|^3$ about the interior origin. This proves (1).

## The integral on each height interval

Set $H=2.12$, $A=2.0142$, $C=2.012$ and
$$
 X=g_x(z),\quad Y=g_y(z),\quad U=X_x+.005,\quad
 V=c+d(z-.015)_+^2,\qquad P=X',\ Q=Y',\ W=V'.
$$
Here $X_x$ denotes the core crest radius in the earlier notation, and $X,Y$ without subscripts vary with height. Name the two oblique faces $O,D$. The four outward normal representatives in cyclic order are
$$
 (1,0,-P),\quad(1,k,0),\quad(m,1,-W),\quad(0,1,-Q).
$$
The outer axial tips are present throughout by the strict extrusion tests. Put
$$
 x_o=(U-X)/k,\quad x_d=V-mX,\quad
 o_y=U-kY,\quad d_y=(V-Y)/m,\quad
 o_d=\frac{V-mU}{1-km},\qquad d_d=U-ko_d.
$$
The projected widths on the two axial faces and then $O,D$ are
$$
 l_x=\min(Y,x_o,x_d),\quad l_y=\min(X,o_y,d_y),\quad
 l_O=(\min(o_d,Y)-x_o)_+,\quad l_D=(\min(d_d,X)-d_y)_+ .
$$
Use $y$ for the transverse width variable on $O$ and $x$ on $D$. Multiply each width by its face factor. For $x,y$ the factor is $\sqrt{1+p^2}$ with $p=P,Q$, multiplied by $1-s/C$ on a circular rise. For $O$ it is $\sqrt{1+k^2}$. For $D$, set $b=\sqrt{1+m^2}$. The factor is
$$
 \sqrt{b^2+W^2}-\frac{s b^2 V''}{b^2+W^2},\quad
 V''=\begin{cases}0& z<.015,\\2d&z>.015.\end{cases}
$$
Indeed in the normal section the graph derivative is $W/b$.

For each consecutive pair of active lines, let $G$ be the norm of the cross product of their normal representatives, $J$ their dot product, and $D_h$ the positive determinant of their horizontal parts. Add
$$
 s\frac{G}{D_h}\left(\frac{\pi}{2}-\arctan\frac{J}{G}\right).
$$
The cross product divided by $D_h$ is the edge derivative with vertical component one. Integrate this sum and the four face terms over height. There are four possible lists of intermediate lines between $x,y$. Use the empty list if $Y\le x_o,x_d$, only $O$ if $x_o\le Y\le o_d$, only $D$ if $x_d\le Y$ and $X\le d_d$, and both in that order if $X\ge d_d,\ Y\ge o_d$. All choices not excluded by the interval tests are retained. At isolated switching heights only the integrals on the adjacent open intervals matter.

The remaining terms come from the top and two crest edges. At $H$ the area of the top is
$$
 (A(l_x+l_y)+Ul_O+Vl_D)/2
$$
by the four triangles from zero. Put $\phi_i=\arctan k_i$ with the slope coefficients $k_i$ of the linked proof. The actual lengths $l_x,l_y,\sqrt{1+k^2}l_O, b l_D$ on the top carry angles $\pi/2-\phi_x,\pi/2-\phi_y,\pi/2,\pi/2+\arctan(W/b)$ respectively. At each crest $Z_i$ use its axial width $l_i$ times $\beta_i+\phi_i$. All these angle products have multiplier $s$. The checker uses the other arm's actual branch for a crest width when the crest heights are separated. When they overlap in the enclosure, use its maximum radius and subtract the possible losses from the slope and the rise for the lower bound. Rise derivative is bounded by $10$ since $\beta_i<1.4$.

## A certified gap at every time

Run [the area checker](../scripts/r940_enclose_the_area_on_both_physical_edges_of_the_moving_rolling_torus.js) at commit `a126c2899bdcfbee53e2b6febbed5df09e724891` under Node with no arguments. It imports the parameter bounds from [the preceding enclosure](../scripts/r940_free_a_curved_diagonal_face_through_the_entire_closed_rolling_torus_motion.js) at `06aaf0488860ecdca1b76f0b6ffd29ab22828b03`. The V8 run gave SHA-256 `553bb37ac73ed7cf815610ba97a06e62d4e322fb410410c73ad64e4943eccd76` for the single JSON line with LF. From 1024 initial intervals on each boundary it retained 4313 time intervals with shortest length $2^{-17}$. There were 828395 height panels on these leaves, at most 1015 per leaf, with 316615 evaluated directly for multiple possible lists. The returned ranges imply
$$
 I(t,d_-(t))<31.064886<31.065<31.065146<I(t,d_+(t))\qquad(0\le t\le1). \tag{2}
$$

Here is the verification of the enclosures. Above the constant section $0\le z\le.015$ intersect each of the three axial height intervals of one arm with each of the three on the other. Take the positive part of the length and map a normalized unit interval affinely between the two endpoints. A reversed intersection contributes zero and only parameter choices with positive length need height bounds. Use the parameter enclosures on each time interval for the integrand throughout each panel. For multiple possible lists simply take the hull. With a unique list, take the interval at the normalized midpoint and add a symmetric error to the **mean** bounded by
$$
 (\Delta z)^2\sup |f''|/24,
$$
where $f$ is the complete height integrand and $\Delta z$ is the panel height. This follows by integration of Taylor's inequality. In this case all widths use fixed smooth formulas, since an active line disappearing or another one entering would allow both lists in the interval test. Subdivision choices for efficiency do not affect the validity of either bound.

For details of the derivative bound write $p,q,l$ for upper bounds on $|P|,|Q|,|W|$. Write $a,b,c$ for corresponding first derivative bounds and $e,f,0$ for second derivative bounds, local notation only. On the $x$ rise use
$$
 a=(1+p^2)^{3/2}/C,\qquad e=3p(1+p^2)^2/C^2,
$$
both zero on straight portions, and likewise for $y$. Use $c=2\sup|d|$. The checks give $.035<k<.48,\ .44<m<.84,\ |d|<.32$. All four widths are at most $5.15$ by the crest tests, with derivatives bounded by
$$
 B_1=\max(4,1/k)(p+q+l),\qquad B_2=\max(4,1/k)(a+b+c).
$$
This follows from the displayed width expressions since $1/(m(1-km))<4$. The face factors are at most $2+\max(p,q,l)$. Their first and second derivatives in the respective slope variable are at most $2.5$ in absolute value. For the rational correction on $D$ use that the first two derivatives of $1/(1+v^2)$ have absolute values at most $1,2$. Thus a bound for the sum of the four face contributions to the second derivative is
$$
 4B_2(2+\max(p,q,l))+5 B_1(a+b+c)+13(a^2+b^2+c^2+e+f).
$$

On an edge write $A_1,A_2$ for upper bounds on the norms of the first two derivatives of the cross product vector, $h_1,h_2$ for bounds on the absolute derivatives of $J$, and $R$ for a lower bound on the product of the normal lengths. The varying cross product components are linear in the two slopes. Thus each slope derivative contributes at most its bound times the other horizontal normal length. For $J$ take the ordinary product bounds on the two slopes. The checker uses $R$ from the axial factors, taking one for an oblique factor. With $\theta$ the angle and $L=A_1+h_1$ one has
$$
 |G'|\le A_1,\quad |G''|\le A_2+A_1^2/D_h,\quad
 |\theta'|\le L/\sqrt{G^2+J^2},
$$
$$
 |\theta''|\le \frac{|G''|+h_2}{\sqrt{G^2+J^2}}+\frac{2L^2}{G^2+J^2}.
$$
These follow by differentiating the norm and the argument of $J+iG$. Therefore use
$$
 \frac{s}{D_h}\left[(\pi+1)(A_2+A_1^2/D_h)+h_2+4L^2/R\right]
$$
for the absolute second derivative of this edge term.

The imported root and parameter enclosures use the earlier guards. For the new arithmetic the checker expands each elementary interval result by $10^{-13}$ times one plus the larger absolute endpoint. This covers binary64 arithmetic, square roots and the constants used as scalars, including $1-s/C$ and $(H-.015)^2$. Products, reciprocals and sums have separate expansions. The initial axial data and crest height comparisons use the original outward pads or a fresh expansion. In the overlapping-crest subtraction the separate losses are below $50H,10H$, and their differences are evaluated on overlapping intervals. Even bounding the rounding of the two input differences by $10^{-15}$ before multiplying gives less than $10^{-13}$ additional error, covered by the expansion. For arctangent first invert arguments above one in magnitude, then if necessary subtract $\pi/4$ in angle. The series argument has absolute value below $.415$. The omitted tail after degree 37 is below $.415^{39}/39$, and the degree 37 recurrence, argument reductions and final angle arithmetic cost less than $3\cdot10^{-14}$ by summing the errors of fewer than 100 elementary operations on magnitudes at most two after inversion. The returned angle interval has the same outward expansion. The list comparisons have additional slack $10^{-8}$. In the midpoint error the scalar upper bounds use nonnegative sums and products with denominators above $.03$ and $R\ge1$ for the exact axial lengths. For the computed lower axial lengths the small negative padding on a squared slope can only decrease those lengths, with the argument of the square root still greater than $.99$. The relative allowance $10^{-6}$ and additive $10^{-12}$ on the final midpoint error cover fewer than 500 operations of relative error below $2\cdot10^{-16}$, including the scalar products for the derivatives. All panel lengths and accumulation operations again use expanded intervals.

## From a crossing to exact area

Use parameters $(t,v)\in[0,1]^2$, where $v$ interpolates from the lower to the upper choice of $d$. Smooth the closed family and insert the moving curvature patches as in the linked result, preserving the three coordinate reflections. The local chart prescriptions are equivariant, so averaging the partitions over reflections suffices. In the transverse bending the primitive $I_t$ is odd and the normal correction even. Surface areas converge uniformly to the original areas under these choices by uniform $C^1$ convergence in the finitely many local graphs. Fix a sufficiently small smoothing width and sufficiently large frequency so that the two strict inequalities about the middle value in (2) persist for the resulting total areas, after adding the fixed terms and multiplying $I$ by eight. All geometric bounds hold strictly, taking a slightly larger rolling radius than $1.0005$ in the strict-margin smoothing argument.

We need a continuous adjustment of total area in both directions in the free interior. At the $x$ crest take an outward normal angle near $.30$ above the horizontal and positive transverse coordinate near $.0093$. This is strictly between the two end normals, by the slope bound in the [moving curvature construction](R940-positive-and-negative-moving-Gaussian-curvature-on-the-wide-shoulders-of-the-smooth-closed-rolling-torus.md). The longitudinal distance from the shoulder is
$$
 j=L_x-h_x-C\beta_x+s(\pi/2-.30)>1.8
$$
using $\beta_x<1.4$ and $h_x\le.635$. Here the prescribed width is just $.009$. The two strict extrusion clearances on $x$ exceed $.001196$ before this slight transverse increase, which costs at most the increase in each test. Thus the circular cylindrical patch extends beyond the desired small neighborhood, clear of the waist, shoulder and bending zones. We may use the prescribed smooth meridian throughout the neighborhood. Its tangent angle has constant derivative of magnitude $1/s$ inside this rounded arc away from the ends under symmetric convolution, and the small endpoint corrections may be kept off this patch. Equivalently the curvature there converges uniformly to that of the cylinder.

Apply a normal graph of amplitude $a$ times a smooth nonnegative nonzero bump on this neighborhood and on all seven reflected copies, away from every prescribed chart that is to remain exact. The first variation of area at zero is strictly positive by the outward curvature $1/s$ on the limiting cylinder, uniformly in both parameters. This follows directly by differentiating the first fundamental form in the normal direction. With the smoothed family fixed, compactness gives a common amplitude interval where the area varies strictly increasingly, continuously, with derivative bounded below by a positive constant. Shrink the interval to preserve all strict geometric inequalities by the same nearby-foot and separated-foot argument. There is a uniform $\eta>0$ such that all area changes in $[-\eta,\eta]$ are available continuously in the desired change and the two parameters.

Let $A_*$ be the middle total area specified by $I=31.065$ before smoothing. Approximate the continuous smoothed area function by a piecewise affine interpolant on a sufficiently fine triangulation of the parameter square, within $\eta/3$. Choose a level within $\eta/3$ of $A_*$ avoiding vertex values and retaining the strict lower and upper boundary signs. Its polygonal paths meet neither the bottom nor the top of the square. Each vertical side has an odd number of crossings since the endpoint signs differ. Every interior intersection continues through a pair of incident triangles. Consequently some path joins the left and right sides. Along this path the true area is within $\eta$ of $A_*$. Correct to $A_*$ by the common bump amplitude just constructed. Parametrize the path from left to right by $\tau\in[0,1]$, permitting reversals of $t$. The new family still has one material domain, and its actual total area is now constant.

## Exact area at each material point

Use equivariant material identifications along this path as in the linked construction. The fixed metric charts may be chosen with a small extra collar inside their buffers. In the bending transition strips one can shorten the retained transverse width there by an arbitrarily small amount, and slightly inset the ends of the exact zones if needed, so that the metric is exact on an open neighborhood of the retained region. The strict area and curvature inequalities persist. Each of the eight remaining open disks thus has equal area to each other one by reflection, and constant area in time by subtracting the common part from $A_*$. The difference between the initial and current area forms has compact support in those disks, uniformly in time.

For clarity, on a disk write $\omega_0,\omega_\tau$ for these forms. There exists a smooth one-form $\alpha_\tau$ with compact support there, continuous in $\tau$ in all needed spatial derivatives, such that
$$
 d\alpha_\tau=\omega_0-\omega_\tau .
$$
To see this use a plane chart for the open disk. Write the difference as $h(x,y)\,dx\wedge dy$ extended by zero and choose a compactly supported smooth $\rho(x)$ of integral one. Set $b(y)=\int h(x,y)\,dx$ and
$$
 \alpha_\tau=\left(\int_{-\infty}^x[h(u,y)-\rho(u)b(y)]\,du\right)dy
 -\rho(x)\left(\int_{-\infty}^y b(v)\,dv\right)dx .
$$
Compact support follows from $\int b=0$. One may take a smooth closed subdisk containing the supports in its interior by slightly rounding and insetting the polygonal disk boundary within the collar. The same formula applies on the interior of that subdisk in coordinates onto the plane.

For $0\le q\le1$ integrate the vector field specified by
$$
 \iota_{V_q}((1-q)\omega_0+q\omega_\tau)=\alpha_\tau
$$
from the identity. Extend by zero off the disks. The derivative of the pulled-back interpolated form is zero, by the displayed exterior derivative identity. The time-one diffeomorphism pulls the current area form to the initial one, is the identity at $\tau=0$, fixes the entire retained metric region, and depends continuously on $\tau$ in $C^2$. Composing the embeddings with it proves the stated result. The two axial labels giving the marked lower bound are unchanged. This correction removes no part of the remaining obligation to control the eigenvalue ratio in the disks.
