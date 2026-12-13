# Independent opposite arcs over arbitrarily close to half the rim of a single saddle disk

**Proved.** Fix any $\delta>0$. There is a turning disk of radius $a=3.65$ with one fixed metric
$$
                g=e^{2\epsilon^2(p^2+q^2)}(dp^2+dq^2),
                      \qquad \epsilon>0,
$$
and a union of closed boundary arcs of total length more than $(1/2-\delta)$ times the circumference, with these properties.

* The arcs occur in pairs. Each pair has **identical** projections on the transverse $x$ axis of the moving cylinder coordinates $(x,y)=\operatorname{Rot}(\pi t/2)(p,q)$. Their positions on the physical coordinate circle are fixed in $(x,y)$, hence rotate on the material boundary.
* On **all** arcs independently prescribe small time-dependent changes of the starting oriented frame and position, and the two entries $L,M$ of the second form along the arc, with exactly the trace interpretation of [the separated arcs result](./R940-independent-space-motions-and-Cauchy-data-on-whole-arcs-of-a-deep-negatively-curved-disk.md). Use smooth data on slightly enlarged arcs. The remaining entry is determined by Gauss. The prescribed traces through the full spatial second jet hold simultaneously and exactly on a smooth, globally isometric disk movie. In particular each arc and a neighborhood can undergo its own small rigid motion depending on time.
* The metric, time interval and arcs remain fixed as the data vary. Smallness is in a sufficiently high finite norm. Neither the size of the neighborhood of data nor the width of the arcs is claimed uniform as $\delta$ decreases.
* The disk has the same two strong displacement properties as in the separated arcs result, including the marked bound $>3.03$ and positive unmarked change at common times for **any** isometric closure of initial diameter at most ten and reach at least one. On a genuine smooth closed geometric carrier we can simultaneously retain the [second isometric disk](./R940-a-deep-material-core-a-second-exact-disk-and-an-area-test-for-the-hairpin-return.md) of area $>87.1$, initial diameter $<9.95$, reach $>1$ at all times and simultaneous marked and unmarked changes $>3.04$ and $>0$. The sum of the two common-metric areas is now $>\pi(3.65)^2+87.1>128.95$. A common metric on the intervening annulus remains to be found.

The point is to use **two different directions of Cauchy evolution**. In a long thin region parallel to the old straight rulings one can use the former ruling itself as the line of data. Its small negative normal curvature gives all six controls to set the relative position and rotation of the two ends. The cost in transverse width can be made arbitrarily close to twice the width of one prescribed arc in projection.

## A frame control valid even at very small normal curvature

Let $P(s)$ be any regular parameter line on a smooth oriented immersion, $E_1,E_2$ an oriented orthonormal tangent frame fixed by a metric chart, and $N$ its normal. Along a subinterval where $\mathrm{II}(P',P')$ is nowhere zero, the two entries of the second form against $P'$ and the two frame vectors can be varied freely as line data, with the remaining entry found by Gauss. Then changes compactly supported in this interval give full rank six on the exiting frame and position, keeping the entering pose fixed.

In fact by the frame calculation in the separated arcs proof the available instantaneous screws are $(\Omega,P\times\Omega)$ for every tangent vector $\Omega$. A covector $(d,b_0)$ annihilating all the integrated effects must satisfy
$$
                    d+b_0\times P=cN
$$
along the interval, since the two controls can be localized arbitrarily. Differentiate and take the dot product with $P'$. The left side gives zero and the right side gives $-c\,\mathrm{II}(P',P')$. Thus $c=0$ and $b_0\times P'=0$ identically. A fixed nonzero $b_0$ would force a straight line, impossible here. Hence $b_0=d=0$. As before, if $B$ is the actual six by two screw matrix, controls $\chi B^{\mathsf T}w$ with a nonnegative interior bump $\chi$ positive on a subinterval give the positive definite Jacobian $\int\chi BB^{\mathsf T}ds$. This applies to either coordinate direction in the reference solution below, **at fixed positive** $\epsilon$.

## The two directions of evolution

Choose a small constant $0<\sigma<1/100$. Use the smooth reference of the separated arcs proof with $h=p^2+q^2$. We may decrease the rate of the central radius and use
$$
               u(t)=1.018+.001\tau t,\qquad 0<\tau\le1.
$$
The material rotation stays a quarter turn. All geometric estimates in that proof hold on this smaller range. The center trace still has derivative bounded strictly away from zero for fixed $\tau$. Write $k(x)=\kappa(x,0)>0$ for the prepared directrix curvature. By decreasing $\tau>0$ make $\kappa(x,t)/k(x)$ uniformly as close to one as needed. Use a compact subinterval $J\Subset(-a,a)$, later chosen to omit very little circular length.

For $c\in J$ set
$$
              Y=\sqrt{a^2-c^2},\qquad
              s=\frac{k(c)(x-c)}{2\epsilon}.
$$
Consider $|s|\le 5Y$ and $|y|\le 6a$. Use the polynomial potential throughout a larger fixed strip for the reference solution. All its estimates there follow by enlarging the strip in the same regular transport construction. Here $V=M/(bL), W=1/L,\ b=2\epsilon e^{\epsilon^2(x^2+y^2)}$, and the system in that proof has principal part
$$
 \partial_y U=A_c\partial_s U+\cdots,\qquad
 A_c=k(c)e^{\epsilon^2(x^2+y^2)}
  \begin{pmatrix}V&-W\\-W&V\end{pmatrix},
               \quad U=(V,W).
$$
The eigenvalues on the reference converge uniformly to $\pm k(c)/\kappa(c,t)$ as $\epsilon\to0$. Both these eigenvalues and their reciprocals have absolute values $<1+\sigma$ for small fixed $\tau,\epsilon$ and all sufficiently small perturbations. In particular $L>0$ and $H=(M^2-b^2)/L<0$. The inverse system in the $s$ direction has principal matrix $A_c^{-1}$ and the same two constant diagonalizing directions. On the line $s=0$ we can use $H,M$ as free data, taking $L=(M^2-b^2)/H$. The possibly large division is harmless for sufficiently small perturbations at fixed $\epsilon$.

We use ordinary smooth dependence and finite propagation on these compact strips, in the two directions separately. To detail the local use on truncated strips, compare along characteristics with the smooth reference on a slightly larger strip. With smooth nearby data, solutions remain close on the inward cones of slopes $1+\sigma$ by the field and derivative estimates in the separated arcs proof. Local existence continues throughout those cones. No condition is required beyond a retreating side which is faster than both speeds. Equivalently extend the perturbation smoothly by cutoff and use the enlarged reference with periodic extensions and the stated speed bound on the cones. For evolution from a graph $y=Y_0(s)$ the substitution $z=y-Y_0(s)$ changes the principal matrix to $(I+Y_0'A_c)^{-1}A_c$. On our rim graphs $Y_0(s)=\pm\sqrt{a^2-(c+2\epsilon s/k(c))^2}$ the derivative tends uniformly to zero. We can take all the preceding speed bounds strictly below $1+\sigma$, also after this graph change.

## One pair and its exact isolation

Use as the protected arcs the top and bottom graphs over
$$
                       |s|\le(1-20\sigma)Y.
$$
Take their input data over $|s|\le(1-10\sigma)Y$. They determine local solutions inward and outward by evolution in $y$, with frame and position integrated from the prescribed starting placements. Take $\epsilon$ small enough that both graphs differ from their central heights by less than $\sigma Y$. Retain these local solutions on $s=0$ for $|y\mp Y|\le(1-13\sigma)Y$. This is possible since $(1+\sigma)(1-13\sigma)<1-10\sigma$ and the flattened graph at $s=0$ is exactly at height $\pm Y$.

On $s=0$ splice the two pairs of $H,M$ data to the reference by smooth cutoffs, keeping them unchanged for $|y\mp Y|\le(1-15\sigma)Y$. Prescribe the placement on the lower such interval by the given local solution and adjust the two free vertical data on the gap about zero, say on $|y|<10\sigma Y$, to reach the prescribed upper placement. This is the six-dimensional inverse function argument above since $H<0$. Thus on both retained vertical intervals all frame, position and second-form data agree with the respective local solutions.

Evolve this new vertical line in both $s$ directions. Its data may be used up to $|y|\le6a$, with reference second form away from our changes. It reproduces the two prescribed solutions near the protected arcs. Indeed the cone from a protected point to $s=0$ lies in the retained intervals by
$$
                 \sigma+(1+\sigma)(1-20\sigma)<1-15\sigma .
$$
For precision, the first local solution from each rim graph is defined throughout that cone. At intermediate $s'$ between zero and the chosen $s$, the distance from the graph in the flattened variable is at most $(1+\sigma)|s-s'|+2\sigma Y$. To stay in the original arc of data we use
$$
 |s'|+(1+\sigma)\big((1+\sigma)|s-s'|+2\sigma Y\big)
 \le \big((1+\sigma)^2(1-20\sigma)+2\sigma(1+\sigma)\big)Y
 <(1-10\sigma)Y .
$$
Uniqueness in the $s$ direction and integration of the frame give the asserted match. The construction of an independent rigid motion of either patch is obtained by using the second forms of the reference and the independently moved placements.

Take the resulting exact solution on the horizontal line $y=0$ over $|s|\le(2+3\sigma)Y$. This line and all the cones from the protected arcs to it are in the region of the vertical solution, since their $|y|+(1+\sigma)|s|$ is less than $6a$. In fact the horizontal footprint of each protected arc lies strictly inside $|s|<2Y$ by
$$
                    1-20\sigma+(1+\sigma)^2<2.
$$
Keep the new horizontal $L,M$ on $|s|\le2Y$, blending to the reference by $|s|=(2+\sigma)Y$. Use the interval $-(2+3\sigma)Y<s<-(2+\sigma)Y$ to set the entering placement at $s=-2Y$ exactly as in the vertical solution, with the original placement on the far left. This time $L>0$ gives rank six. Use the positive gap $(2+\sigma)Y<s<(2+3\sigma)Y$ to restore the outgoing placement to the reference. Re-evolution in $y$ now gives both prescribed solutions near their protected arcs by horizontal finite propagation and frame uniqueness. The entire cost on $y=0$, including the reset of the absolute frame and position, fits inside
$$
                         |s|<(2+4\sigma)Y.                            \tag{1}
$$
No information about the signs or values of the unknown traces outside the protected arcs was used.

## Packing on the same disk

Take disjoint intervals of type (1). The horizontal corrections can all be imposed at once since each exits in the original pose. Smallness for the finitely many data sets, throughout $0\le t\le1$, ensures the full $y$-evolution on the fixed square remains close to the reference. In particular the speed bound holds in all the required boxes. Reconstruct the immersion by the compatible frame with the reference placement at the left end of the horizontal line. Uniqueness gives every protected patch. Smooth dependence follows from the transport construction and the nonsingular finite-dimensional inverses on compact time. This includes time derivatives for the center trace test.

Here is a choice that gives the coverage. Use the increasing coordinate
$$
                     Q(x)=\int_{\min J}^x\frac{k(z)}{2\sqrt{a^2-z^2}}\,dz.
$$
In $Q$ coordinates the half-width in (1) is $(2+4\sigma)\epsilon+O(\epsilon^2)$ and that of each protected arc is $(1-20\sigma)\epsilon+O(\epsilon^2)$, uniformly on $J$. Take centers at the midpoints of consecutive full cells of length $2(2+5\sigma)\epsilon$ within $Q(J)$. For small $\epsilon$ the cost intervals fit disjointly in the cells. The circumference measure in the chart on either side is the same strictly positive smooth density in $Q$ on $J$, since the Euclidean arclength element is $a\,dx/\sqrt{a^2-x^2}$ and the conformal factor is constant on the circle. Hence by Riemann sums the covered fraction **on $J$** tends to
$$
                       \frac{1-20\sigma}{2+5\sigma}.
$$
First choose $J$ so that the two omitted ends have arbitrarily small total arclength, then choose $\sigma$ and $\tau$, and finally fix a sufficiently small positive $\epsilon$. This proves the asserted fraction of the full circumference. There is no claim of a uniform right inverse over this sequence of choices.

## Putting the two disks on one closed carrier

Use the carrier construction with the two disjoint distance-chart cutoffs in the second-disk proof, enlarging the unchanged front chart through $3.663<3.67$ as in the [collar construction](./R940-a-strictly-negative-collar-through-both-generator-tangencies-of-the-deep-flat-disk.md). Its back development contains the same chosen compact disk of area $>87.1$ over the smaller $u$ range. The changes of the directrix and of the immersion are performed only on the front, through radius $3.65$ with a transition ending by $3.66$. Thus the back chart and its registration are unchanged. Smooth the carrier sufficiently little first, then take the preparation sufficiently small, choose the parameters above and finally decrease the input neighborhood. The tube and diameter bounds are open with the strict slack of the carrier. The two exterior labels used there are still free in the open annulus. The marked and unmarked arguments of the separated arcs proof apply verbatim using the fixed material radii at $3.64$ and strict curvature minimum at the center, with the center trace derivative preserved by smallness at fixed $\tau,\epsilon$.

These are simultaneous **exact** matching freedoms on one side of the remaining annulus. They give no control of the maximal metric error on that annulus. The omitted arcs also have traces fixed by the same interior solution, which cannot be discarded when solving for the exterior.
