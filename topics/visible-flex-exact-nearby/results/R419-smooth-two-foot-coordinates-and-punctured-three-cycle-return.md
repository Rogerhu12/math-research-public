# R419. Smooth true characteristic coordinates and return away from the three finite fronts

On each self-aligned three-front member of [R404](R404-three-fractional-fronts-on-their-own-genuine-orbit.md), let $\mathcal S$ be the three waist front labels modulo the half-period. In true normal angle the actual full return $F^\phi$ and its inverse are $C^\infty$ on the complement of $\mathcal S$. The same holds for $G=(F^\phi)^3-\pi$. On root arcs missing the three terminal front positions, the true negative circular and mixed rows are smooth in the angular variable. These are local assertions on open arcs. At a front itself retain the finite regularity of [R409](R409-narrow-three-cycle-and-strict-normal-angle-derivative-gap.md).

The proof works for finitely many singular waist labels with the same initial regularity, smooth elsewhere. In that case a given ray endpoint has the asserted local smoothness provided **both** its initial foot and the opposite initial foot at the same endpoint avoid the singular labels. The cycle gives this property for every nonfront label in the R404 family.

## The true two-foot equations

Use the waist material angle and the optical coordinate $x$ of [R398](R398-true-fractional-incoming-front-and-simple-root-height-operator.md). Its actual two fields satisfy
$$
 (\partial_x+Q\partial_\theta)P=f_P,\qquad
 (\partial_x-P\partial_\theta)Q=f_Q,\qquad
 \begin{cases}
 f_P=d_1(x)(Q-P)+d_2(x)P(PQ-1),\\
 f_Q=d_1(x)(P-Q)+d_2(x)Q(PQ-1).
 \end{cases}                                                     \tag{1}
$$
On a strict compact interval the coefficients are smooth, and the speed gap $P+Q$ is positive. The common initial value $f_{\rm mat}$ is the waist curvature radius composed with the inverse normal-to-material clock. It is positive, uniformly Lipschitz, $C^4$ for the stated finite-front family and smooth off its finite set. The uniform first angular bounds needed below follow from R401 and R409.

Work on the lifted waist. Let $r$ be the label of the characteristic with velocity $Q$, and $l$ the label of the characteristic with velocity $-P$. One has $r<l$ in the strict region. We allow both physical initial positions to be relabeled by the same smooth increasing diffeomorphism $\varphi$, so that their initial material angles are $\varphi(r),\varphi(l)$. The identity is the original parametrization. Set $f=f_{\rm mat}\circ\varphi$, and denote the spacetime point of intersection by $(x(r,l),\theta(r,l))$. On compact strict pieces the two characteristic flows have positive angular Jacobians and the speed gap is positive. Transversality gives $R=x_l>0$ and $L=-x_r>0$. In fact differentiating the intersection of the two one-parameter flows gives these signs directly, and their Jacobians tend to the initial label derivatives at $x=0$ since the spatial speed derivatives are bounded there. The exact equations are
$$
 \theta_l=QR,\quad \theta_r=PL,\quad
 P_l=f_P R,\quad -Q_r=f_Q L.
$$
Equality of the two mixed derivatives of $\theta$ and $R_r=-L_l$ give
$$
 L_l=-R_r=d_2(x)(1-PQ)LR,\qquad
 L(r,r)=R(r,r)=\frac{\varphi'(r)}{2f(r)}.                        \tag{2}
$$
Indeed $x_{rl}=-(f_P+f_Q)x_rx_l/(P+Q)$ and $f_P+f_Q=d_2(P+Q)(PQ-1)$. The singular coefficient $d_1$ cancels in (2). The boundary value follows from $x(r,r)=0$ and $\theta(r,r)=\varphi(r)$.

The guard is identically closed near the waist. In the R398 metric formula, with $z$ its original radial variable, $x=z^{3/2}$ times a positive analytic function of $z^3$, $dx/dz=(3/2)\sqrt{z(c-z^3)}$, and the oscillator coefficients remaining after extraction of the displayed powers are analytic near $z=0$. Consequently for $\gamma=1/6$ and every fixed $j\ge0$,
$$
 (x\partial_x)^j[xd_1(x)-\gamma]=O_j(x^2),\qquad
 (x\partial_x)^j d_2(x)=O_j(x^{5/3}).                            \tag{3}
$$
For the first formula use $B_1ds/dz=1/(4z)-3z^2/[4(c-z^3)]-B_2ds/dz$ and $B_2ds/dz=VV_z/(H^2+V^2)=O(z^3)$ from R398. Inverting $x^{2/3}$ analytically in $z$ preserves each asserted Euler order. These estimates concern the actual radial functions on the unchanged initial collar.

## The diagonal strip with weakly singular coefficients

Put $d=l-r$ and
$$
 E(r,l)=x(r,l)/d=\int_0^1 R(r,r+td)\,dt.
$$
Decompose $P=f(r)+dU,\ Q=f(l)+dV$. On the actual small strip $U,V$ are bounded. To see this without assuming a radial expansion at a front, subtract (1) at the same material angle:
$$
 (Q-P)_x=P Q_\theta+Q P_\theta+
                 [-2d_1+d_2(PQ-1)](Q-P).
$$
The bounded angular derivatives and the nonpositive singular coefficient near zero give $|Q-P|\le Cx$ by the scalar integrating factor and the equal initial trace. Both derivatives of $P,Q$ along their own characteristics are then bounded in (1). With $x\asymp d$ this gives the claimed bounds for $U,V$.

Set $k=(f(l)-f(r))/d$, $a_P=d\,d_1(dE)R$, $a_Q=d\,d_1(dE)L$. The equations become
$$
 \begin{split}
 (d\partial_l+1+\gamma)U
 &=\gamma V+a_P k+(a_P-\gamma)(V-U)+R d_2(dE)P(PQ-1),\\
 (-d\partial_r+1+\gamma)V
 &=\gamma U-a_Q k+(a_Q-\gamma)(U-V)+L d_2(dE)Q(PQ-1).           \tag{4}
 \end{split}
$$
The inverse of the first scalar left side on bounded functions integrates the right side at $(r,r+td)$ against $t^\gamma dt$ from zero to one. The second uses $(l-td,l)$ with the same weight. The only homogeneous terms are unbounded constant multiples of $d^{-1-\gamma}$.

Here are the functional estimates that keep all parameter derivatives on a common strip. Work in the bounded continuous sup norm on $0<d\le d_0$ (or on the part of that strip inside any fixed lifted label triangle). Restrict the relabelings to a small finite-dimensional parameter neighborhood where $\varphi'>c>0$, the positive diagonal function $D_0=\varphi'/(2f)$ is uniformly Lipschitz and bounded above and below, and $f$ and $k$ are bounded. Take a fixed large ball for $(U,V)$ containing the actual solutions, with radius also greater than twice the inhomogeneous forcing bound divided by $1-\gamma/(1+\gamma)$.

First solve (2) for $(L,R)$ at a given $(U,V)$. Its two integral equations have respective initial terms $D_0(r),D_0(l)$ and the integral of $d_2(dE)(1-PQ)LR$ in the increasing $l$ or decreasing $r$ direction. In a fixed small sup ball about these initial terms, $E$ is bounded below by half the lower bound for $D_0$. By (3), $d\,d_1(dE)=(\gamma+O(d^2))/E$ and $d_2(dE)=O(d^{5/3})$, with the same orders for every derivative in $E$ on this positive interval (for the first expression apply that statement to its remainder). Thus these compositions with bounded continuous functions are smooth maps in the sup norm, with bounded derivatives at each fixed order. The integrated map in (2) is a contraction in $L,R$ for sufficiently small $d_0$. Its solution differs from the initial terms by $O(d_0^{8/3})$, depends smoothly on $U,V$ and the parameters, and has derivative with respect to $U,V$ of norm $O(d_0^2)$ or smaller. The extra factor $d_0$ in this last estimate comes from $P=f(r)+dU,\ Q=f(l)+dV$. These estimates can use the upper bound $d$ in place of $d_0$ on any smaller diagonal strip.

In particular $R/E=1+O(d_0)$ and $L/E=1+O(d_0)$, by Lipschitz continuity of the two diagonal terms and $E\ge c>0$. Thus $a_P,a_Q=\gamma+O(d_0)$ and their derivatives in $(U,V)$ have norm $O(d_0^2)$. Substitute these solutions of (2) into the two bounded inverses of (4). The leading cross map has joint sup norm $\gamma/(1+\gamma)=1/7$. Every other derivative in $(U,V)$ has norm $O(d_0)$ on the chosen ball: in the $k$ terms it differentiates $a_P,a_Q$, in the difference terms it carries either $a_i-\gamma$ or its derivative, and in the polynomial terms it carries $d_2$ and the preceding bounds. After reducing $d_0$ this maps the ball to itself and has contraction constant less than one. Differentiating the fixed-point equation, equivalently using the Banach implicit function theorem with the Neumann inverse, proves smooth dependence in the sup norm on every parameter for which $f,k,D_0$ vary smoothly in that norm. The preceding boundedness argument identifies the constructed solution with the precomposed actual solution by uniqueness. All choices can be made on one small parameter neighborhood.

## Removing a front label from either argument

Choose any finite collection of smooth waist diffeomorphism parameters that are identically the identity on neighborhoods of all lifted front labels and outside a compact interval. The maps $\epsilon\mapsto f_{\rm mat}\circ\varphi_\epsilon$ are $C^\infty$ as functions to $C^1$ on the relevant compact label interval. On neighborhoods of the nonsmooth points they are exactly constant in the parameter, and elsewhere this follows from ordinary smooth composition. Since $k=\int_0^1f'(r+td)\,dt$, all the required parameter maps of (4) are smooth in the sup norm. The initial height and angle are then recovered by integration,
$$
 x(r,l)=\int_r^l R(r,s)\,ds,\qquad
 \theta(r,l)=\varphi(r)+\int_r^l Q(r,s)R(r,s)\,ds .
$$
This proves smooth parameter dependence for all six functions on the diagonal strip.

On any compact lifted triangle before the terminal root, continue these assertions by successive strips in $d$ bounded away from zero. The right sides of the first-order equations for $P,Q,L,R$ and the integrals for $x,\theta$ are smooth functions of the unknowns on this strict region; there are no derivatives in the labels on their right sides. On a strip of new width $\delta$ their integral maps have Lipschitz norm at most $C\delta$ in the new unknowns, since all earlier integrations are known. For the occurrence of $x$ use its integral in $R$, with the already known part fixed. The bounds and smooth coefficient neighborhoods follow from the actual solution on a slightly larger compact triangle. A finite number of strips and the same implicit function theorem give smooth parameter dependence through its top. Such a triangle exists around each requested strict intersection since $x_l>0,\ x_r<0$ and the corner can be enlarged while staying strictly before the root. This reasoning also covers rays that have previously crossed one of the other fronts.

At a point $r<l$ where both labels are regular, take two disjoint smooth cutoffs giving independent translations near $r$ and $l$ and supported away from all lifted front points. The precomposed solution evaluated at $(r,l)$ is exactly the original solution evaluated at $(r+\epsilon_1,l+\epsilon_2)$. The parameter statement proves ordinary joint $C^\infty$ there. This uses lifted local relabelings only. A periodic identification of distant labels imposes no restriction on these coordinate changes. If just one label is regular the argument gives smoothness with respect to that argument separately. Since the spacetime determinant of the coordinate map is, up to sign, $(P+Q)LR>0$, inversion gives smoothness on every strict spacetime patch whose two feet avoid the front set. At any such fixed strict time the foot-to-angle maps and their inverses are themselves smooth on the corresponding intervals.

## The actual terminal root and return

The terminal positions of the two characteristic families are orientation-preserving diffeomorphisms of their initial labels by R409. For the R404 member $\mathcal S$ is one orbit of the true opposite-foot map. Hence the terminal positions of the front rays in the two families coincide as sets, and every other terminal point has two regular feet. For a general finite set, simply require both feet to be regular.

Take a small compact arc of such terminal positions. The finite set of front positions, the two terminal foot maps and the nearby strict-time maps are continuous. On a sufficiently short final interval the backwards domain of a smaller arc on a strict cut therefore lies in the smooth two-foot patch just proved. More explicitly the two angular physical velocities are bounded by a common integrable function, so the maximal angular displacement on the last interval tends to zero. The front arcs stay a positive distance away after shrinking the receiving arc.

Use the late transformed R400 system there. For each finite $j$ the local differentiated maximum inequalities of R409 apply on this backwards characteristic domain: restrict to nested time sections bounded by the two exterior characteristic speeds (or a larger enclosing cone using their common speed bound). The initial data on the strict cut are smooth on its closure, $M_0,M_1$ have the true global bounds, and the adverse part of $n_t/n$ and the ordinary coefficients are integrable. Induction gives bounded derivatives through $j+1$ on each smaller arc to the root. The exact unscaled central-flow identity in the final section of R409 now gives $C^j$ terminal limits of $u,v$ there; the center velocity is between the two physical speeds and also stays in the enclosing cone. Along both physical ray families the spatial velocity has integrable $C^j$ norms in this patch from the late pair. Their maps from the last strict cut to the root are $C^j$, with positive first derivative. Composition with the smooth strict foot maps, and the arbitrary choice of $j$, prove the claims about the terminal foot maps and returned shape rows. Finally the normal-to-material waist clock and its inverse are smooth with positive derivative away from the initial front labels, which gives the stated normal-angle version.

This establishes punctured smoothness and leaves the global uniform number of derivatives at the three fronts as in R409. It does not decide the sign of the second return derivative or produce a positive-cap matching inverse.