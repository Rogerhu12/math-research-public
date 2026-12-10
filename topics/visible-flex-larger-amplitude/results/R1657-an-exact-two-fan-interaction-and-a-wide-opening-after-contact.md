# R1657. Continuing both pairs of isometric folds beyond their first interaction

There is a spatial $C^2$ compact embedded disk with the asymmetric backing of [R1650](R1650-two-opposite-isometric-folds-from-one-flat-circular-collar.md) and **both** pairs of fronts past contact. Its movie is strongly continuous in spatial $C^2$, with one exact full metric, diameter below $4.15$, reach at least $.52$ and positive image discrepancy modulo the full Euclidean group. The cut has projected radius between $.846$ and $.852$ at all angles. The missing disk and the required macroscopic stroke remain open.

[R1656](R1656-opposite-fans-through-a-simultaneous-geodesic-neck-and-first-contact.md) already gives an interaction across a geodesic neck, with a two-boundary material witness and a positive tube. Here the solution has a strictly decreasing radius, a nonconstant $r^2k$, an entire prescribed interaction interval and a quantitative reach bound including the one boundary cone. For any prescribed finite angular depth $L>c=\pi/2$ we can develop through the interactions by choosing the input below. The choices are separate fixed metrics. Shrinking an aperture by changing the input would not give convergence to a pole of one surface.

## A metric with prescribed characteristic coordinate

Choose an integer $d\ge3$ with $L<\sqrt{d(d-1)}$. For sufficiently small fixed $\eta>0$ take
$$
 \nu=\eta X^d,\qquad h=\sqrt{1-\nu^2},\qquad
 r=\exp\left(-\frac{X^2}{2d}+\frac{\eta^2X^{2d+2}}{2d(d+1)}\right),
 \qquad v=\int_0^X hr\,\frac Xd\,dX .
$$
Thus $v$ is inward proper length, $p=r_v=-h$, $k=\nu X_v=d\nu/(hrX)$, $r_{vv}=rk^2$. Use $dv^2+r^2du^2$ with $2\pi$-periodic $u$ and the flat exterior $r=1-v$ on $v<0$. With $A=X(\log\nu)_X$ and $G=(X/2)(\log(r^2k))_X$ we have
$$
 A=d,\qquad G=\frac{d-1}2-\frac{h^2 X^2}{2d}+\frac{d\nu^2}{2h^2}.
$$
In particular $0<g_0\le G\le g_1<d-1$ up to slightly beyond $L$. Also $v\sim X^2/(2d)$ at zero. The three scales $\nu/r,k,rk^2/\nu$ for normal curvatures are uniformly $O(\eta)$ on the prescribed interval, tending to zero as $X\downarrow0$.

Use the regularized problem (3)–(4) of R1650 on the sector $0<u<X$, with zero center control. Extend $G$ smoothly within the strict bounds beyond the range needed, to cover a parameter square with both sides larger than $L$. Nothing above $X=L$ influences a smaller sublevel since $X$ is nondecreasing on each parameter line. The invariant box $0\le x,w\le1$ uses only $d>G>0$. The bounds
$$
   \epsilon+\max(a,b)\le X\le\epsilon+a+b,\qquad
   ((\epsilon+b)/X)^{g_1}\le B\le1
$$
and interior compactness in R1650 apply unchanged with constants depending on the fixed bounds and interval. Specifically the equations for $x_a/C,w_b/B$ there are linear with bounded integrated coefficients for $a$ or respectively $b$ bounded below. Their initial values are zero. The logarithmic integrals for $B,C$ then give the other derivative bounds on compact subsets with both parameters positive. We retain the limiting chart there.

For clarity the traces for these constants follow as well. At the center $u\ge b^{1+g_1}/((1+g_1)X^{g_1})$, $x\le C_0 b/X$. Integration of $dw/dX\le (d x-(d-g_1)w)/X$ gives $w\le((\epsilon+b)/X)^{d-g_1}+C_1 b/X$ since $d-g_1>1$. At the exterior characteristic $X-u\ge\epsilon+(a/2)\exp(-2db/a)$ and $1-w\le C_2a/(\epsilon+b)$. For $0<\gamma<\min(1,g_0)$ the inequality
$$
 \frac{d(1-x)}{du}\le-\frac{\gamma(1-x)}{\epsilon+2a+u}+
                               \frac{C_3a}{(\epsilon+u)^2}
$$
gives $1-x\le C_4((\epsilon+a)/(\epsilon+2a+u))^\gamma$ by integrating from $u=a$ and enlarging the constant below that point. These estimates follow directly by the integrations in R1650. Consequently the traces are $(0,0)$ and $(1,1)$ respectively, continuously away from $X=0$.

The edge issuing from contact on the left is $b=c$. Along it $X$ increases from $c$ with $dX=C\,da$. Parametrize by $s=X-c$. Denote its incoming $x$ by $z(s)$, so the angle is $c-\int_0^s z(w)\,dw$. We have $z(0)=1$ and $z(s)>0$ on the entire closed interval. Indeed at any interior parameter point with $x=0$ the equation $x_b=BG/X>0$ would contradict nonnegativity. Likewise $w\ge(b/X)^d$ there. Fix $0<m_0\le\min z$. The opposite incoming edge is its reflection in $u=c$.

## The interaction region

Take fresh parameters $a,b\ge0$ measured in increments $s$ on the two incoming edges. Replace $w$ by $y=1/w$, put $P=X_a$ and $Q=X_b$. The **same** equations become
$$
 \begin{split}
 u_a=-xP,\qquad &u_b=yQ,\qquad X_a=P,\qquad X_b=Q,\\
 P_b=Q_a&=\frac{d(xy-1)}X PQ,\\
 x_b&=\frac QX\{G(y-x)+d x(1-xy)\},\\
 y_a&=\frac PX\{G(x-y)+d y(1-xy)\}.
 \end{split}                                                       \tag{1}
$$
Prescribe $P=1,x=z(a)$ on $b=0$, $Q=1,y=z(b)$ on $a=0$, $X=u=c$ at the corner. Direct substitution gives $(-xP)_b=(yQ)_a$. The physical second form in the orthonormal directions $E=\partial_v,T=r^{-1}\partial_u$ is
$$
 (\mathcal N,\mathcal M,\mathcal L)=\frac{(2,x-y,-2xy)}{x+y},\qquad
 (n,m,l)=\left(\frac\nu r\mathcal N,k\mathcal M,\frac{rk^2}{\nu}\mathcal L\right).
                                                                    \tag{2}
$$
Here $n$ is the angular entry and $l$ the meridional entry. Reflection exchanges $x,y$ and thus reverses the mixed component.

The data are continuous. The two $b$ equations for $P,x$ and two $a$ equations for $Q,y$ give Volterra integral equations with $X=c+a+\int_0^b Q(a,t)\,dt$. They have a unique continuous local solution by contraction on small rectangles while all fields are bounded with $X$ separated from zero. The mixed derivative identity gives $X_a=P$. Both $P,Q$ stay positive by their multiplicative equations. The box
$$
                          m_0\le x,y\le 1/m_0
$$
is invariant. On either lower face both summands in the corresponding brace are nonnegative and on an upper face both are nonpositive. One can first clip the other variable to this interval and apply scalar comparison along the integration directions.

Continuation holds throughout $X\le L$. Indeed with $D=d(1+m_0^{-2})$,
$$
  |\log P(a,b)|\le D\log\frac{X(a,b)}{c+a},\qquad
  |\log Q(a,b)|\le D\log\frac{X(a,b)}{c+b}
$$
by $Q\,db=dX$ and $P\,da=dX$ respectively. Thus all fields stay in a compact box with $P,Q$ bounded away from zero, and $a,b\le L-c$. For a precise continuation, extend the coefficients outside this compact range by bounded locally Lipschitz cutoffs. Preserve the identical right sides of $P_b,Q_a$, making that expression zero when either of $P,Q$ touches the boundary of a larger positive interval. The modified bounded equations solve on the full square by finite subdivisions. Then $X$ increases in both directions. A first exit of the unmodified solution on any lower rectangle with $X\le L$ is impossible by the preceding bounds. No derivative of $z$ is needed.

The Jacobian has magnitude $(x+y)PQ>0$. At $c<X\le L$ the level runs from $(X-c,0)$ to $(0,X-c)$, with $du/db=(x+y)Q>0$. These are exactly the intervals between the incoming edges. The retained fan on the left uses $b\le c$ in its old chart with $du/db=B(1+xw)>0$ on its levels. Reflect on the right. Thus there is neither a gap nor repeated coverage. At $X=c$ the interaction interval is a single point.

All entries agree at each join. For example on $b=0$ the incoming $x$ agrees by prescription. Incoming $1/w$ solves the $y_a$ equation with $P=1$ when parametrized by $s$, and starts at one. This holds to $s=0$ by continuity and integration. Uniqueness gives agreement. The other edge follows by reflection. Only the displayed directional derivatives are required for Codazzi by substitution in R1650 with $w=1/y$, $C=P$, $B=yQ$. The pulled-back one-forms have continuous coefficients and the required continuous cross derivatives. Thus the identities hold weakly by integration against tests, and the matching traces cancel all boundary terms. Gauss follows from (2).

## Closing the angular period and sliding the disk

Use the solution on $0\le u\le\pi$ and repeat with opposite second form on the next half. At $u=0,\pi$ the traces are $n=l=0$, $m=-k,+k$ respectively. The resulting continuous periodic Gauss–Codazzi field vanishes uniformly at the initial circle. Integrate from the initial frame of R1650. Position and frame periods close on the prescribed planar circle and hence everywhere by flatness as in the weak frame integration there. This gives a spatial $C^2$ immersion $F$, including at the interaction edges.

Use $F_t(u,v)=R_{-t}F(u+t,v)$ for $0\le t\le\pi$ where $R_t$ rotates about the vertical. This agrees through the two spatial jets with the fixed exterior. The full metric is preserved. Angular translation on a compact domain acts continuously in spatial $C^2$. Two marked heights in earlier rotational sectors change although the entire entrance stays fixed.

## The complete signed and boundary tube

Use first $d=8,L=1.62$. The limiting planar cut radius as $\eta\downarrow0$ is $R=\exp(-L^2/(2d))$ in $(.848,.850)$. At each positive $\eta$ fix the physical input before varying time. As the design parameter decreases, the immersions converge in $C^2$ to the flat annulus, uniformly in time. Indeed identify by $X^2$ and $u$ so the radial coordinate derivative $dv/d(X^2)=hr/(2d)$ stays bounded away from zero. The metric and its first derivatives converge uniformly, and the three curvature scales are $O(\eta)$ times bounded dimensionless factors since $m_0$ can be chosen uniformly. For the latter claim $G$ has a common positive lower bound up to $L$ and bounded derivatives, so the contact-edge unit trace estimate is uniform. Away from $a=0$ on the incoming edge, $x_b\ge -d x B/X$ and on the final interval $c/2\le b\le c$ one also has $x_b\ge B(g_0-(g_0+d)x)/X$ with $B$ bounded below there. Integration gives a common positive lower bound. Thus the frame equations integrated from the fixed entrance, followed by the Gauss formula for second derivatives, give the asserted convergence. One can equivalently use $v$ on common subintervals and a smooth length correction near the free end. In these identifications the exterior matches through the fixed two jets.

Take the convex backing in R1650, its upper unit disk replaced by this annulus and the two asymmetric bumps arbitrarily small but positive. The limiting body before the bumps has the upper hole of radius $R$ and the original convex normal bound $.65$ at interior feet. At a boundary foot the unit normal cone is spanned by either sign of vertical and nonnegative inward radial components. For $Q$ on the top planar face, the inward radial contribution to $2n\cdot(Q-P)/|Q-P|^2$ is at most $1/R$. For $Q$ of horizontal radius $r\ge1.4$ that contribution is at most $2/(r+R)$ by maximizing the horizontal quotient at opposite azimuths. Combine this with the convex vertical estimate to get at most
$$
                        \sqrt{(2/(1.4+R))^2+.65^{-2}}<1/.55 .
$$
On the bottom use the chord length at least $1.30$, giving $2/1.30$. Thus the limit has reach at least $.55$ including the full boundary cone.

For small positive perturbations reach stays at least $.52$ by the compactness argument in R1650. Distinct limiting feet are excluded by the strict margin. For coincident feet in boundary-straightening charts the first Taylor term is nonpositive. The second term uses either full surface-normal curvature at most $1/.65$ or, for a positive boundary conormal component, a limiting tangent to the boundary with curvature $1/R$. The uniform $C^2$ Taylor remainder excludes a violation. Embeddedness follows from compactness and uniform local injectivity. The diameter stays strictly below $4.15$ by the limiting bound $4.13$. The projected cut radius lies between $.846$ and $.852$.

The bottom and two different bumps fix a candidate congruence as in R1650. The active region has $K<0$, the bottom is the largest planar region with the upper side distinguished, and two different bump footprints fix two independent horizontal vectors. At $X=c/2$ the label $u=c$ lies in a rotational sector and its height changes sign at the half turn with magnitude $\int_0^{v(c/2)}\nu\,dv>0$. The horizontal position there is unchanged. Projection of the upper patch is injective by $C^1$ closeness to the flat limit, for instance extending the displacement to the missing disk with Lipschitz bound below one. Thus the images differ modulo congruence. Compactness of the orthogonal group and boundedness of any minimizing translations give positive quotient Hausdorff distance.

A second choice $d=3,L=2$ gives $.513<R<.514$. The same limiting outer estimate gives reach above $.53$ for the portion of horizontal radius at least $1.4$ in the boundary test, and the flat cut costs $R$ itself. Hence one can retain $.49$ on this compact disk. This says nothing about a cap's ability to supply the remaining motion at the same metric. In both examples taking $\eta$ sufficiently small leaves all displacements on the constructed disk uniformly small.
