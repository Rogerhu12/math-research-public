# Transverse reaction on long contact arcs and an area pressure bound without a density assumption

**Proved.** Let $S$ have the hypotheses of [the exact arc pressure identity](./R940-an-exact-price-on-genuine-contact-arcs-at-positive-radius.md) with reach bound $r>0$. In particular $S$ is closed $C^{1,1}$, $-1+\delta\le r^2 K_S<1$ a.e. for some $\delta>0$, and the genuine contact fibers are closed arcs of angular lengths at most $d<\pi$ or singletons. Use the full identity there, with $\lambda=0$ and
$$
                  T=I_{\rm tan}\,dA_S-P,\qquad P\ge0                              \tag{1}
$$
for an **arbitrary positive semidefinite symmetric tangent matrix measure**. This is the sign of the reaction in maximizing area under an upper metric constraint. No assumption about the active set of $P$ is used.

Write $\mu=\operatorname{tr}P$, $M=\mu(S)$, and let $I$ be the union of the relative interiors of the arcs of both signs. At $x\in I$ write $v$ for the arc tangent, $e$ for its transverse unit direction, $\ell$ for the full angular length and $z$ for the angular distance to the nearer endpoint. Use $P_{ee}=e\cdot P e$. Signs of these unit directions are irrelevant. Then, with numerical constants independent of the shape and of the curvature gap,
$$
     \int_{I\cap\{\ell\ge a\}}\ell z\,dP_{ee}
         \ \le\ \frac{C M}{r^2}
                         \int_{I\cap\{\ell\ge a\}}\ell\,dA_S
                          \quad (a\ge0).                                     \tag{2}
$$
In particular singular reactions concentrated on an isolated contact line cannot contribute a transverse entry there. The argument also covers uncountably many irregularly spaced contact arcs.

Suppose in addition $S$ admits the [nonexpanding marking with area loss $\Delta$](./R940-a-power-of-the-area-loss-controls-the-whole-distribution-of-contact-lengths.md) for the fixed metric in that result. Then, with its integer $m$,
$$
    \frac{F(1)}{A_S(S)+M}
       \le C_{g,R,d}\min\left\{1,
          \left(\frac{\Delta}{r^{4m+12}}\right)^{2/(4m+23)}\right\}.              \tag{3}
$$
Here $F$ denotes pressure. In particular at radii bounded below the pressure is $O(\Delta^{2/(4m+23)})$ for small losses, with the same angular gap. The exponent is less than one. This estimate does not by itself continue a zero-loss family.

## Two row estimates

By the [vector balance](./R940-a-pointwise-nonstretching-tube-release-at-arbitrarily-small-integrated-price.md), with $H$ the normal scalar measure in the arc identity,
$$
                   \int DV:dT=\int N\cdot V\,dH .                            \tag{4}
$$
The argument giving (4) uses the separate measures of the two signs and is independent of countability of the arcs. The identity for $I_{\rm tan}dA_S$ has a normal right side with density bounded by $2/r$, by ordinary surface integration by parts in the $C^{1,1}$ charts. Subtracting gives
$$
              \int DV:dP=\int N\cdot V\,d\nu,\qquad |\nu|\le\mu/r .             \tag{5}
$$
For the bound, test the identity with $f\nabla D_\eta$, for smooth $f$ and mollified signed distance $D_\eta$. The terms involving $Df$ vanish in the limit by tangency, while the distance Hessian bound on the smoothing ball is $1/r+o(1)$.

For every site $p$ and $0<h\le r$ this gives
$$
                            \mu(B_h(p))\le C(h/r)M .                          \tag{6}
$$
Indeed use $V(x)=\phi(t)(x-p)$ with $t=|x-p|$ and $\phi$ nonnegative decreasing. The radial entry of $P$ is bounded by $\mu$, so $\int(\phi+t\phi')\,d\mu\le r^{-1}\int t\phi\,d\mu$. Taking $\phi(t)=\int_t^\infty\psi(s)\,ds$ with $\psi\ge0$ smooth, supported away from zero, gives $s\,dm(s)\ge(1-s/r)m(s)\,ds$ for the nondecreasing ball mass $m(s)$. Consequently $e^{s/r} m(s)/s$ is nondecreasing, proving (6) with either convention at the ball boundary.

On the arc interiors we also have the measure inequality
$$
                    -\sigma r H\le 2\,dA_S+P_{ee}.                           \tag{7}
$$
We give the detail needed at singular sites. At **every** interior point of a genuine contact arc the $v$ column of the mollified distance Hessian tends to $-\sigma v/r$. To see this take the blow-up
$$
           G_\eta(y)=\frac{\nabla D(x+\eta y)-N(x)}{\eta}.
$$
On each bounded set every subsequential local uniform limit is $1/r$-Lipschitz, by the parallel layer Hessian bound, and takes the values $-\sigma t v/r$ on the entire line $t v$ by the fixed circle and the radial normal. Comparing distances to all points of that line and letting $t\to\pm\infty$ forces its scalar component along $v$ to be $-\sigma(y\cdot v)/r$ everywhere. The derivative in direction $v$ is then $-\sigma v/r$ in distributions by symmetry of the weak derivative matrix. Convolution on this fixed scale gives the column convergence claimed.

In (4) take the same normal tests as in (5). The mollified Hessian paired with $T$ converges as measures to $H$, with a uniform domination by a constant times $|T|_*$. Thus the passage also holds against bounded Borel functions by approximation in $L^1(|T|_*)$. Restrict to either open-arc set. In $-\sigma rH$ the area term costs at most $2dA_S$. The longitudinal term of the reaction contributes $-P_{vv}$, the mixed entries vanish by the column convergence, and the remaining term is at most $P_{ee}$. This proves (7) without any assumption about the restriction of the reaction to a single leaf.

## A transverse label estimate

Rescale lengths by $1/r$ for (2), keeping the measure $P$ with unchanged mass. Equation (5) now has its unit-radius form. Use a dyadic interval $b\le z<2b$, and optionally restrict to $l\le\ell<2l$ and $\ell\ge a$. We show that on the resulting subset $E$ of a fixed sign,
$$
      b\,P_{ee}(E)\le C M\,A_S(E'),                                          \tag{8}
$$
where $E'$ has the same sign and full-length requirements, and $b/2\le z\le3b$. Areas in (8) are in the scaled units.

Use small tangent-plane graph boxes of diameter $c b$ centered at the sites to be covered, with $c$ a fixed sufficiently small numerical constant. Split arc directions into a fixed finite number of narrow cones, orienting them locally. The enlarged boxes have bounded overlap, by a separated choice of sites in ambient space and the fixed finite direction count. Within a box and direction cone, all the arcs in question have a common graph interval of length comparable to $b$ on either side of a vertical transversal, with the chosen sites in the middle portion. This is possible because each chosen site has at least $b$ of arc to each end. Use the smaller local interval if $b$ is comparable to one, still with a fixed comparison constant. The [crossing graph construction](./R940-all-long-contact-arcs-together-cost-cubic-area-under-a-single-short-marking.md) applies with the same sign. Distinct arcs never meet on these portions. If a given arc appears several times in the box, it gives the same local graph: on a circular arc of angular length below $\pi$, two sites at small chord distance have correspondingly small arclength separation.

For detail, in the tangent chart use coordinates $(x,y)$ with $x$ horizontal along the direction cone. Label the graphs $y=f(x,u)$ by their value $u$ at $x=0$. The crossing estimate on the enlarged interval gives
$$
 \tfrac12 |u-u'|\le |f(x,u)-f(x,u')|\le2|u-u'|,\qquad
           |f_x(x,u)-f_x(x,u')|\le C |u-u'|/b .
$$
Indeed the initial slopes differ by at most $C|u-u'|/b$ by the two-sided graph ODE comparison, and shortening the common interval by a numerical factor gives the displayed bounds. The $x$ derivatives are themselves Lipschitz in $x$ with a uniform bound. Extend across gaps by linear interpolation in $u$ and outside the extreme labels by translating the outer graphs vertically. One can first take a compact subset of the chosen sites in the box; the crossing data then extend to their closure by these estimates. For a fully measurable choice it suffices by inner regularity to work on compact subsets where the oriented arc direction is continuous, by Lusin's theorem. All the direction and length data are Borel by the arc theorem.

The inverse graph label $u$ is now Lipschitz on the patch, and the positive transverse unit field $E_0$ orthogonal to the interpolated longitudinal direction is Lipschitz with constant $C/b$. On the actual chosen arcs $E_0$ equals one of the two choices of $e$. In the patch
$$
             \nabla_S u=\alpha E_0\quad\text{a.e. in area},\qquad
                                  c_1\le\alpha\le C_1 .
$$
This follows from the graph slopes, the two-sided label estimate and the bounded tangent chart metric. We require this identity on a measure that can be singular. Mollify $u$ and $E_0$ in the two planar tangent coordinates at a scale tending to zero, obtaining $u_j,E_j$. On a fixed smaller patch
$$
        \nabla_S u_j=\alpha_j E_0+o(1),\qquad
           c_1\le\alpha_j\le C_1,\qquad E_j\to E_0,\quad |DE_j|\le C/b           \tag{9}
$$
uniformly, with $\alpha_j$ the positive averages of $\alpha$. Indeed the tangent charts and $E_0$ have uniformly continuous coefficients there. These fields can be used in ambient tests by composition with linear planar projection and cutoff to the chart.

For a smooth nonnegative scalar $\psi$ with primitive $\Psi$ taken from $-\infty$, use $V=\chi\Psi(u_j)E_j$ in (5), with $\chi$ a nonnegative cutoff equal to one on the chosen box and supported on a fixed enlargement inside the patch, $|D\chi|\le C/b$. The terms differentiating the frame or the cutoff, and the right side, are bounded by
$$
        (C/b)\,\mu(B_{C b})\int\psi\le C M\int\psi
$$
by (6), using the total mass when $C b>1$. The remaining term has a lower bound by a fixed positive constant times $\int\chi\psi(u_j)\,dP_{E_0 E_0}$ up to an error tending to zero by (9) and positivity of $P$. Therefore on the box the pushforward by $u$ of $P_{E_0 E_0}$ is bounded by $C M$ times Lebesgue measure.

The measure of the chosen label set is at most $C/b$ times the area of $E'$ in a fixed enlargement of this box. Indeed each such label has an entire subarc of length at least $c' b$ there with the same full-length restriction and $b/2\le z\le3b$. In graph coordinates the two-sided label estimate bounds the area of their union below by $c''b$ times the measure of the labels. Shrinking the original box by a numerical factor if needed ensures this common graph interval. Thus (8) follows by the bounded-overlap covering. Restoring units multiplies the right side by $1/r^2$. Multiply (8) by $2l$ and sum over dyadic $l,b$. Each enlarged $z$ interval overlaps only a bounded number of others and the full-length intervals have disjoint interiors (use half-open intervals). Since $z<2b$ and $\ell<2l$, this gives (2) with an adjusted constant.

## From reactions to pressure

The exact signed formula pairs $-\sigma r H$ with $w=\cos(\ell/2-z)/\cos(\ell/2)-1$. The weight satisfies $0\le w\le C_d\ell z$. Arcs with $\ell<\eta\le1$ contribute at most $C\eta^2(2A_S(S)+M)$ by (7). On the remaining arcs use (7), (2) and $z\le\pi$ to get the upper bound
$$
              C_d(1+M/r^2)\int_{I\cap\{\ell\ge\eta\}}\ell\,dA_S .
$$
With $p=(4m+20)/3>1$, [the contact distribution estimate](./R940-a-power-of-the-area-loss-controls-the-whole-distribution-of-contact-lengths.md) and dyadic summation yield
$$
       \int_{I\cap\{\ell\ge\eta\}}\ell\,dA_S
          \le C_{g,R}\left(\frac{\Delta}{r^{4m+6}}\right)^{1/3}\eta^{1-p}.
$$
The area is at least $c r^2$ by a local tangent graph. Divide by $A_S(S)+M$ and take $\eta=(\Delta/r^{4m+12})^{1/(4m+23)}$ when this lies in $(0,1)$, using the limit at zero and the trivial bounded weight otherwise. This gives (3). Finally dilation in the original identity gives $M=2A_S(S)+F(1)$, so at fixed positive radius and small loss (3) also bounds pressure in terms of material area alone.
