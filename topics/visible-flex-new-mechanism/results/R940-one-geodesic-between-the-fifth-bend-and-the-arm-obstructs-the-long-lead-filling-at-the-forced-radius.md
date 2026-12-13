# One geodesic between the fifth bend and the arm obstructs the long-lead filling at the forced radius

**Proved with a finite certificate.** The [longer-lead transverse strips](R940-longer-flat-leads-on-the-two-pole-meridians-close-four-diagonal-strips-past-a-direction-reversal.md) cannot occur in a closed exact common-metric motion with reach at least one tenth the diameter. The obstruction already uses just two poses and the two material frames at one pair of marks. It persists for all sufficiently small smoothings used there and for sufficiently small changes of the same marked data, including the small [ruled replacements](R940-every-bend-of-the-opening-surface-carries-a-saddle-with-independent-six-dimensional-pose-control-on-arbitrarily-many-islands.md). It does not address unrestricted changes of the strip motion. Nor does the argument apply to a pair of unrelated metrics with a small numerical difference.

A useful feature of this example is that the prescribed open motion has strong two-sided ball margins, and there are [simultaneous midpoint witnesses at seven selected contacts](R940-seven-critical-transverse-chords-admit-one-length-each-and-simultaneous-midpoint-direction-witnesses-through-the-entire-motion.md). To make a stronger comparison we keep the **same two material tangent angles** at both times and use the [quaternion endpoint forms](R940-quaternion-endpoint-forms-for-one-material-geodesic-with-fixed-chord-and-frame-in-each-pose.md). The radius used below is $.923$. The construction's larger rolling radius $.944$ on the open part is not required of a completion.

Run [the verifier](../scripts/r940_exclude_the_long_lead_oblique_strips_by_one_shared_geodesic_and_ten_quaternion_tests.js) with Node and no arguments alongside the longer-lead script. The multipliers in this verifier are witnesses. They are rational, and their method of selection is immaterial.

## The marks, the two times and the required radius

Use the inward oriented frames of the longer-lead construction. On the half-strip leaving the positive $x$ arm take the mark at fraction $19/20$ of **bend five**. On that same arm use the lower half of the middle turn, at fraction $7/20$ from the central plane going down. The first mark uses the transported material coordinates $U,V$ of the bend update. At the second, if $q=.35\pi/2$, $\lambda=\cos\beta$, $g=\lambda\sin q$, $z=(1-g^2)^{1/2}$, use $(g,0,z),(0,1,0)$. These are the directed unit meridian tangent going up and its transverse mate. Both frame pairs are images of fixed material frames by construction. In particular the test uses no derivative in time.

Take $t=0$ and $t=17/24$, both trial anchors. At the first time the center join on the diagonal has radius $4.61513014$ to within $.00001$. The other join obtained by a half-turn around the vertical axis is its antipode since their heights are zero. Therefore any closure must have diameter greater than $9.2302$, forcing reach greater than $.923$. Scale lengths by dividing by $.923$ from here on. Call the chord lengths at the two times $d_0$ and $d_1$. The trial values satisfy
$$
              |d_0-2.01031754|<10^{-7},\qquad
              |d_1-1.8962612|<3\cdot10^{-8}
$$
before the error allowances below.

Here are the budgets for transferring this calculation to the actual nonsmoothed anchor solutions. In the original contraction proof the anchor residual bound at each of these two times is below $5.1\cdot10^{-8}$ and the contraction factor is below $.117$. Thus the individual curvature corrections are bounded by the corresponding inverse row sums times the residual bound divided by $.8$. Sum their products with the projected lengths through bend five. The resulting frame rotation error is below $.37\cdot10^{-6}$. For position sum each partial rotation bound times $\ell/9$, obtaining less than $.38\cdot10^{-6}$. The full nine-bend rotation sum at the first anchor is below $10^{-6}$, sufficient for the join radius by multiplication by $\ell<4.4$. These quantities are tested directly in the verifier.

The meridian height integrals use the earlier midpoint rule, here also with $4096$ panels for the partial quadrant. For the latter the integrand has monotone decreasing derivative on $[0,.35\pi/2]$ of magnitude at most one, as follows by differentiating $\sqrt{1-\lambda^2\sin^2 q}$. Its midpoint error is below the squared panel length divided by eight, hence below $3\cdot10^{-9}$. Use $5\cdot10^{-8}$ for the full quadrant as in the contraction proof. The other frame and position arithmetic fits within $10^{-8}$ by the same trigonometric and update estimates as there. Consequently the normalized chord vectors change by less than $.60\cdot10^{-6}$ and the marked tangent frame rotations by less than $.40\cdot10^{-6}$. At the arm the latter error is below $10^{-8}$. These bounds include the stated numerical errors. All subsequent comparisons are strict, so a sufficiently small fixed rounding, including its exact control corrections, preserves the conclusion by continuity.

## Restricting the one geodesic length

Choose a shortest path between the two marks in the common metric. On a compact $C^2$ surface this gives a $C^2$ geodesic. For example, minimize length by compactness, take constant speed and use the energy first variation in a chart. The momentum has bounded weak derivative by the equation with $C^1$ coefficients and bounded speed, giving a continuous velocity, and the same equation gives a continuous second derivative. This path minimizes at both times and has a single length $L\ge d_0$.

At the second time $d_1<2$ implies $L<\pi$. Indeed the whole straight segment projects continuously to the closed surface by reach. Each projected point is at chord distance at most $d_1$ from the first end, since the projection distance is at most the segment distance to its nearer end. If the intrinsic distance along this projected path from the first end reached $\pi$, a minimizing geodesic of length $\pi$ would have chord at least $2$. This follows by projection on the middle tangent and the unit curvature bound. This proves the strict upper restriction.

In fact $L<2.073$. To see this put $h=L/2$, $V$ the unit middle tangent, $N_i$ the two endpoint normals at the later time, and $x_i=|V\cdot N_i|$. On either half parameterized from the middle, let $T,B,N$ be the directed geodesic tangent, its mate and normal as in the quaternion proof. Write $X=T\cdot V$, $Y=B\cdot V$, $Z=N\cdot V$. The angle $\arcsin|Z|$ is one-Lipschitz and starts at zero. Hence $|Z|\le\sin s$ and $|(X,Y)'|\le |Z|$ imply
$$
           2(1-X)=Z^2+(1-X)^2+Y^2\le Z^2+(1-\cos s)^2.
$$
For $a=\arcsin x_i$ on the half ending at mark $i$, one can use $|Z|\le\sin(h+a-s)$ on the second part $(h+a)/2\le s\le h$. Integrating improves the lower bound $\sin h$ on $\int X$ by
$$
 E(h,x_i)=\frac14\sin(h+a)(1-\cos(h-a))
        =\frac14(\sin h-x_i)(\sqrt{1-x_i^2}-\cos h).
$$
Use $E=0$ for $x_i\ge\sin h$. It is nondecreasing in $h$ up to $\pi/2$. At $h_*=2.073/2$ put $S=\sin h_*,C=\cos h_*$. Then
$$
                    E(h_*,x)\ge S(1-C)/4-.15x .
$$
Indeed for $x\le S$ the coefficient of $x$ subtracted from $E(h_*,0)$ is
$(1-C+x(S-x)/(1+\sqrt{1-x^2}))/4$. For $x\le .6$ bound the fraction by $.861^2/(4\cdot1.8)$, and above $.6$ bound it by $.6(.861-.6)/1.509$, using $S<.861,C>.509$. At $x\ge S$ the right side is nonpositive. For $L\ge2.073$ the normalized vector chord $v$ must consequently satisfy
$$
  2S+S(1-C)/2\le \max_{\sigma,\tau=\pm1}
                   |v+.15\sigma N_1+.15\tau N_2|.
$$
The verifier finds the opposite strict gap greater than $.00333$ at the trials. The geometric errors are less than $10^{-6}$ in this comparison.

## Restricting the two material angles

Let the directed endpoint tangents make angles
$$
                  -1.633324+x,\qquad -1.4759804+y
$$
with the respective first vectors of the two marked frames, using $x,y\in[-\pi,\pi]$. At the first time the inward normal components of the unit chord are below $.025,.099$ in absolute value. The reference tangent components exceed $.99$ and the perpendicular tangent components have magnitude below $10^{-7}$ at the trials. With the transfer budgets the latter magnitudes are less than $10^{-6}$.

First $|x|,|y|<1$. Otherwise at that end the angle from tangent to chord exceeds $.99$ by the component bounds. The unit speed bound on tangent rotation forces $L-d_0\ge .99-\sin(.99)>.15$ by integrating the projection loss over the first $.99$ of length from that end. This violates the length bounds.

Let $u,v$ be the negatives of the actual perpendicular tangent components of the initial unit chord. By the last inequality of the quaternion proof,
$$
 L-d_0\ge \frac{\tanh(L/2)}4(u+v)^2+
             \frac{\coth(L/2)}4(u-v)^2
       \ge .38(u^2+v^2)+.13(u-v)^2 .
$$
Here $\tanh(2.0103/2)>.76$ and $\coth(2.073/2)>1.28$, directly from the exponential series. The two components are of the form $u=c_1\sin x$, $v=c_2\sin y$ to within $10^{-6}$ each, with $.9949<c_i\le1$. Thus
$$
       L\ge L_*(x,y)=2.01030+.372(\sin^2x+\sin^2y)+.12(\sin x-\sin y)^2 .   \tag{6}
$$
For detail, omitting the two additive errors costs less than $3\cdot10^{-6}$ by the gradient on $[-1,1]^2$. Use $(a+b)^2\ge .96a^2-24 b^2$ for the difference term, with $a=\sin x-\sin y$ and $b^2\le2(.0051)^2(\sin^2x+\sin^2y)$. The loss is covered by the displayed weaker coefficients and the lower bound for $d_0$. Equation (6) gives $|x|,|y|<.43$ since $.372\sin^2(.43)>.0646$.

## Later frame in fixed coordinates

Use the first endpoint's later reference frame at angle $-1.633324$ as world coordinates. The reference lift at the first endpoint is $1$, and the trial lift at the second endpoint is within $10^{-8}$ of
$$
 R=(.966785842498,.214125435623,.121165916777,.069240545752).
$$
This is computed from the relative frame matrix $B$ by taking the positive scalar part $\sqrt{1+\operatorname{tr} B}/2$ and dividing the axial vector of $B-B^{\mathsf T}$ by four times that scalar part. The unit chord direction at the trials in these coordinates is within $10^{-8}$ of the exact unit vector
$$
 e=\frac{(1-a^2-b^2,2a,2b)}{1+a^2+b^2},\qquad
             a=.075423147865,\quad b=-.044898161383 .
$$
The tests on the computed numbers are tighter by at least a factor of ten. Set $d=1.8962612$ in the forms.

Rotate the whole true geodesic in these coordinates so that its chord is directed exactly along $e$. The rotation angle needed is below $10^{-6}$, since the normalized chord error is below $.60\cdot10^{-6}$ at length greater than $1.89$ and the change of world reference frame has angle below $.40\cdot10^{-6}$. The true chord length differs from $d$ by less than $10^{-6}$. At either end the reference lift differs by less than $1.1\cdot10^{-6}$ in norm from $1,R$, respectively. Indeed the lift displacement from any of these small rotations is at most half the rotation angle, and the change of relative endpoint rotation before the common rotation is below $.42\cdot10^{-6}$. Right multiplication by the tangent-angle rotations preserves these bounds. The signs shown are forced by positive endpoint scalar product. At zero offsets it exceeds $.96$, and changing both half-angles by at most $.215$ each leaves the scalar product positive, excluding the opposite choice.

## The ten finite tests

Use the notation and formulas (1)–(5) of the quaternion proof with the current reference lifts, chord direction and length. Each row in $\texttt{tables}$ gives integers in units $10^{-8}$ in the order
$$
 X,\quad w_1,w_2,w_3,\quad
  (\rho_j)_{j=1}^n,\quad(\gamma_j)_{j=1}^n,\quad
  (\lambda_j)_{j=1}^{n-1},\quad\kappa .
$$
Here $n$ equals $12$ or $24$. Repeat the nearest $\lambda_j$ at either missing end and use the average of the two adjacent values on each of the $n$ equal intervals. Split each interval in two equal halves for the estimate (4), retaining the same multipliers. The verifier checks $X<2.1$, $|w|<1.1$, $w\cdot e>.999$, $0<\kappa<4$ and all averaged $\lambda<0$. In the local lower bound for $\delta$ use $3.14159$ in place of $\pi$ and $1.1$ in place of $|w|$, which weakens the estimate. Every local $\delta$ is positive. Merge the forms by eliminating the eight intermediate variables at each joint, then use the initial zero integral and eliminate the four terminal integral variables with penalty $\kappa D_z$. This is done at the four lengths
$$
                    2.01030,\qquad 2.022,\qquad 2.044,\qquad 2.073.
$$
All pivots are strictly positive. In every resulting eight-dimensional matrix on the endpoint lifts the maximum absolute row sum is below $41$ (the verifier uses $45$). By symmetry this also bounds its operator norm. After substitution of the two nominal reference lifts the four-component argument is
$$
                  Z=(\cos(x/2),\sin(x/2),\cos(y/2),\sin(y/2)).
$$

The matrices and scalar offsets up to this point use integer interval arithmetic with centers and radii measured in units $10^{-100}$. Products cover both input radii and one unit for truncation. For division of intervals $(x\pm r)/S$ by $(y\pm t)/S$ with $y>t$ and $S=10^{100}$, take $m$ the truncation of $xS/y$ toward zero. The radius used in units $1/S$ is the truncation of $(rS+|m|t+y)/(y-t)$ plus one. This suffices since the signed integer remainder of $xS-my$ has magnitude below $y$. All converted output radii are less than $10^{-16}$ and the absolute entries below $201$.

Using the true length of the later chord instead of $d$ in (3) changes the functional on any true lift by less than $.00002$. Indeed $|\partial z/\partial d|\le .28$, $|R(X)|\le X$ for the cumulative integral, and the other two terms cost at most $(1.1X/L+4X^2/(2L))10^{-6}$. Thus it suffices to evaluate the forms at nominal $d$, including their interpolation in $L$. At each length node the endpoint error on substitution is below
$$
        45\,(2\sqrt2+2\cdot10^{-6})\,(1.1\sqrt2\cdot10^{-6})<.00020 .
$$
The same loss allowance applies to convex combinations of node values.

## Cover of the angle and length domain

On each of the three length slabs $[c,f]$, use interpolation in $z=(L-d)/(L+d)$ of the residuals of (5), with the sign chosen so a positive residual violates it. The loss allowance in the verifier is
$$
       \max(0,\kappa X^2-1.998 X)(.27(f-c))^2/4
$$
by the interpolation estimate of the quaternion proof. Here $dz/dL<.27$ on the whole interval. On a square angle box of side $w_0$ take a lower bound $l$ on (6) by the individual minima of the three squared expressions over the sine intervals. The verifier subtracts a further $10^{-10}$. Ignore the length slab if $l>f$. Otherwise the interpolation fraction is at least $\theta=\max(0,(l-c)/(f-c))$ since $z$ is concave and increasing. On all four angular corners use the same test and check both fraction $\theta$ and fraction $1$. These checks bound all larger admissible fractions in this slab, regardless of the slope of the interpolant.

For a residual with angular matrix $H$, each pure second derivative in $x$ or $y$ is at most $(1+\sqrt2)\|H\|/2$ in absolute value. This follows by differentiating $Z$ twice, with $\|Z\|=\sqrt2$, $\|Z_x\|=1/2$ and $\|Z_{xx}\|=1/4$. Thus tensor linear interpolation in the angle square costs at most $.31 w_0^2$ times the greater of the two node matrix row norms. For these scalar checks conversion to binary64 and the arithmetic after conversion cost less than $10^{-7}$ per residual including the error allowances. Indeed the entries are below $201$, the trigonometric input bounds and polynomial errors of the earlier verification apply, the angle depth is at most nine, and there are sixteen products in each quadratic sum. The sine intervals are monotone on the angular range. The extra $10^{-10}$ in the box length bound covers errors below $10^{-12}$ in those interval extrema. Slab endpoint rounding of order $10^{-15}$ affects the fraction by less than $10^{-12}$ since the widths exceed $.011$, covered in the residual allowance.

The verifier subdivides a square into four whenever the best common test on any relevant slab has insufficient margin. It uses $789$ visits, $592$ accepted squares, maximum depth nine and no unresolved cells. The least lower residual after the angular and length interpolation allowances exceeds $.0003437$. The lift, chord and scalar errors together are less than $.000221$. This leaves a strict violation at every possible common choice of the length and the two endpoint angles.

This proves the obstruction at the radius forced by the open motion itself, including the stated neighborhood of the marked data. It uses only the two indicated times and does not constrain a different design in which the two marked frames or their material identification change substantially.
