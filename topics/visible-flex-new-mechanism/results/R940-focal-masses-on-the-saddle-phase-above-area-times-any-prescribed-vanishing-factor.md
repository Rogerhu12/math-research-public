# Focal masses at saddle points can be forced above area times any prescribed vanishing factor

**Proved.** Use the [fixed initial metric, three mirrors, six marks and whole-motion problem](./R940-only-the-tube-can-stop-uniform-descent-on-a-three-mirror-sphere-at-one-fixed-initial-metric.md) on $.298826<R<.298830$. Fix **in advance** any positive function $\omega(t)\to0$ as $t\downarrow0$. For a.e. such $R$, if the uniform log infimum is positive, one can select a single embedded conformal $C^{1,1}$ peak sphere $X$ with reach $R$, a finite positive focal measure $\rho$ and a finite positive measure on diameter contacts. Write $G=X^*e$, $S=dX^{-1}dN$, $k=1/R$, and let $\mu_\epsilon$ be the spatial projection of the part of $\rho$ with center $X+\epsilon RN$. Then

* $S^2=k^2 I$ almost everywhere.
* At a.e. area point $p$, for either $s=\pm1$ such that $I+sRS(p)\ne0$, one has for **every sufficiently small** $t$
$$
            \mu_{-s}(B(p,t))\ \ge\ t^2\omega(t).                       \tag{1}
$$
In particular both signs satisfy (1) on the entire saddle phase up to a set of area zero. The sum has full support. Balls may be taken in the physical image or in the smooth material metric.

The factor in (1) can go to zero arbitrarily slowly. This improves the power lower bounds in [the product test](./R940-the-product-of-the-two-focal-pressures-has-a-lower-bound-at-every-small-scale-on-the-saddle-phase.md) by changing the selection. The sphere and measures can depend on $\omega$. Neither a positive area density nor a full motion at zero error follows from (1). We only need the limiting balance on particular ambient velocities.

## Local coordinates for the scalar

We first arrange a countable disjoint open partition up to a set of area zero on **every** admissible surface. On each part use fixed smooth spatial coordinates $X=Z(x,w)$, $x\in\mathbb R^2$, and $E=Z_w$. Require
$$
                N\cdot E\ne0 \quad\text{at a.e. surface point}.        \tag{2}
$$
It suffices to work in the interior of one physical octant and reflect. The mirrors themselves have zero area by equivariance and injectivity, since their material fixed sets have zero area. Cover the octant by a countable family of sufficiently small open balls compactly inside it, deleting from each the preceding closed balls. Up to zero surface area this covers the octant. Indeed each boundary sphere has radius less than $1/k$ and agreement in positive area would give agreement of tangent spaces and second forms almost everywhere on the agreement set, by twice applying differentiation on level sets in graph charts. This exceeds the curvature bound. We choose sizes uniformly small even at the lowest allowed radius.

In Euclidean coordinates $y$ centered at each ball use the local flow of
$$
                     E(y)=(1,Ly_1,Ly_2)
$$
from the plane $y_1=0$, with $L=100$ and $w=y_1$. At the center, for a unit normal $n=(0,n_2,n_3)$ perpendicular to $E$, the projection of $(DE)^T n$ on $n^\perp$ has length $L\sqrt{n_2^2+n_3^4}$. Thus in sufficiently small balls it exceeds $k|E|$ for every $n\perp E$ by compactness. If $N\cdot E=0$ on a set of positive area, its tangential derivative vanishes a.e. on this set. The Weingarten bound on the derivative of $N$ contradicts the strict inequality. This proves (2). A single constant vertical direction in the ambient space would need an exception for vertical sheets.

Use countably many nonnegative smooth cutoffs $\chi(X,N)$ covering (2) by their positive sets, compactly inside the respective open parts, supported where $N\cdot E$ has fixed sign and magnitude bounded away from zero. Use small spatial supports such that whenever an admissible surface meets the cutoff there is only one graph sheet relevant to that cutoff, in the form
$$
                       X=Z(x,u(x)).
$$
Here and below bounds for a fixed cutoff may depend on it. We give details of this uniform choice. On a compact spatial chart with $|N\cdot E|\ge c>0$ the restricted projection to $x$ has smallest singular value bounded below. Nearby normals on a common reach window differ by $O(|\Delta X|)$ locally, by the short intrinsic path bound and the curvature bound. The projection remains regular with a uniform inverse bound on a fixed smaller neighborhood. Two sufficiently close points with equal projection would have chord direction within $O(|\Delta X|)$ of $\pm E/|E|$, violating $|N\cdot\Delta X|\le k|\Delta X|^2/2$. Lifting short straight segments gives a graph on a uniform disk, with uniform $C^{1,1}$ bounds. Take the spatial support much smaller than this neighborhood, with room for a larger smooth cutoff $\xi$ identically one on the relevant disk around each hit, still inside the single-sheet region whenever there is a hit. The disk can be decreased by a fixed factor. The same choices work with a slightly wider tube window. These choices require no information about the selected limit.

## Recenter the phase separately on each small square

An index $j$ specifies one cutoff, one sign $s$ and one ambient coordinate unit vector $d$. Repeat every choice infinitely often. Set
$$
 a_j=2^{-4^j},\qquad M_j=a_j^{-2/3},\qquad
 h_j=K_j^{-1},\qquad r_j=M_j h_j .
$$
The very large frequencies $K_j$ will be specified below. Write $h,r,K,M,a$ for the current parameters, $C_s=X+sRN$, $\phi=d\cdot C_s$. Tile the $x$ plane by squares of side $r$. On each square $Q$ use a translated dilation $\theta_Q$ of a fixed nonnegative smooth function supported strictly inside the unit square, equal to one on a smaller central square. Put $c_Q$ equal to the local average of $\phi$ with weight $\xi(X)\beta_Q(x)$ against area, where $\beta_Q$ is a dilate of a fixed smooth bump, one on $Q$ and zero outside the concentric triple square. The term is
$$
           B_j=\sum_Q\int \chi(X,N)\theta_Q(x)
                              \sin(K(\phi-c_Q))\,dA                    \tag{3}
$$
plus its reflections. No factor $1/K$ occurs. Only a fixed finite set of cells can occur for any particular index. Use $r$ small enough that any hit has the stated graph over the relevant triple square. Its denominator in $c_Q$ is at least $c_\chi r^2$. The reciprocal of the denominator can be smoothly continued below half this bound for empty cells. This does not change any term or derivative on the tube window. In particular (3) is a smooth image functional on smooth surfaces, continuous in $C^1$ for each fixed index, with continuous first variation there. The full scalar is an increasing affine rescaling of
$$
                  \arctan\Big(\sum_j a_j B_j\Big)-c_0 R .
$$
Areas are uniformly bounded on the fixed search log window. Since the variation of $d\cdot N$ across a triple square is $O_\chi(r)$, the absolute partial derivative in $R$ of (3) is at most $C_\chi M$. Thus $c_0$ can be taken constant so the scalar is decreasing in $R$, also for the finite truncations. As in [the offset selection](./R940-the-selected-thick-peak-can-be-forced-to-have-both-principal-curvatures-extremal-almost-everywhere.md), first bound the scalar into $(0,1)$ on the common larger window and use a smooth area truncation beyond that window if needed. For the latter one may cut off the series inside the arctangent at twice the area bound, leaving the linear term alone.

Two estimates on (3) will be used. All constants apart from the displayed scales may depend on the chosen cutoff. For a smooth ambient velocity $V$ one has
$$
 \begin{split}
 DB_j[V]&=-sRK^2\sum_Q\int
        \chi\theta_Q \sin(K(\phi-c_Q))\, A_s (N\cdot V)\,dA
          + O_\chi\big((K/r+K+1/r)\|V\|_{L^1(dA)}\big),\\
 A_s&=\langle(I+sRS)d_T,d_T\rangle,\qquad d_T=d-(d\cdot N)N .          \tag{4}
 \end{split}
$$
Reflected copies in this and subsequent formulas are implicit. Indeed for normal speed $f$, $\dot N=-\nabla_G f$. Integrate $-sRK\chi\theta_Q\cos(K(\phi-c_Q))d_T\cdot\nabla_G f$ by parts, using $d\phi$ represented by $(I+sRS)d_T$. Derivatives of the cutoff and of $d_T$ cost $O_\chi(1/r)$ including the derivative of $N$. Variation of $c_Q$ costs at most $C_\chi r^{-3}$ times the integral of $|V|$ on the enlarged cell by the same integration by parts and the denominator bound. Its coefficient costs at most $C_\chi K r^2$. The enlarged cells have bounded overlap. Tangential variations integrate to zero by reparametrization, including in the averaging numerator and denominator. The calculation holds for $C^{1,1}$ graphs by the weak product rule.

The other estimate is crucial. Use **only** ambient velocities $V=E f$ supported compactly inside one open part and their copies. The coordinate $x$ stays fixed to first order. No derivative of the horizontal lattice enters the vertical test. On a cell, the oscillation of $\dot\phi$ is at most $C_\chi r\|V\|_{C^2}$ by the ambient formula for the normal variation, $-(DV)^T N$ projected onto the tangent plane. In the variation of the normalized average any change in the weights integrates against $\phi-c_Q=O_\chi(r)$, and $\dot\beta_Q=0$. Thus
$$
                |DB_j[V]|\le C_\chi M\|V\|_{C^2}.                     \tag{5}
$$
This estimate includes the sum over cells. If the support meets the surface only in a ball of radius $t$ and $r\le t$, the right side gains a factor $t^2$ with another cutoff dependent constant. Indeed the charged cells lie within $O_\chi(r)$ of the support on single graphs, with total area $O_\chi(t^2)$. A fixed finite number of reflected balls is allowed. The estimate is also valid for uniformly $C^{1,1}$ ambient velocities. For a cutoff in a different open part the derivative vanishes. Allowing arbitrary transverse motion of the grid in (5) would lose a term of order $1/r$.

In (5) it suffices to use the $C^{1,1}$ norm of the restriction to the surface on uniform local charts. Only the tangential differential of $V$ enters $\dot N$ and the area derivative. The oscillation bound follows by comparing these differentials and the Lipschitz tangent frames on the short graph paths. This observation also applies to smooth ambient extensions with large derivatives off the graph.

Take the schedule slowly enough that all the fixed constants needed in (3)–(5), including those for local area and graph comparison there, are bounded by $j$ for all sufficiently large $j$ (a fixed overall factor is harmless). This is possible by delaying new charts and using earlier ones in between. In (5) the restriction norm can equivalently use physical distances and Lipschitz bounds of the tangential differential composed with orthogonal projection, so no constants of an unknown material chart are required. Take $K_j$ so large that
$$
 \sum_{i<j} i a_i K_i^2=o(a_j K_j^2),\qquad
 h_j=o(a_j),\qquad r_j\downarrow0 .
$$
Use also
$$
       \sum_{i>j} i a_i M_i=o(a_j),\qquad M_j^{-2}=o(a_j),           \tag{6}
$$
which follow directly from the weights. Let $j'$ denote the next occurrence of the exact same cutoff, sign and direction after $j$. Enlarge $K_j$ in order, using this preassigned schedule, so that
$$
              \sup_{0<t\le j r_j}\omega(t)\le a_{j'}^2.             \tag{7}
$$
All the bounds are compatible. In particular (7) does not constrain $K_{j'}$.

## A balance on vertical tests without assuming nonzero multipliers

Use the [smooth contact selection](./R940-an-equilibrium-of-true-reach-contacts-at-smoothness-above-two-derivatives.md) with the scalar just defined, truncated at index $n$ and with heat weight $1/n$. For each truncation (4) bounds its derivative along mean curvature smoothing by a finite constant depending on $n$, since the normal speed is bounded. For restoration one can use its fixed first derivative bound on $C^1$ velocities. This suffices for the compact band and separation for that truncation. The radius term in the numerator of (7) in the smooth selection is augmented by the nonpositive $b\,\partial_R(\mathrm{scalar})$. The multiplier upper bound by testing at zero, and the subsequent separation by velocity scaling, are unchanged. The nested net, strict tube condition and prescribed initial data stay the same.

The infima are nondecreasing in $R$, uniformly bounded and converge to the new infinite-series infimum, by uniform convergence of the scalar and the vanishing heat and strict-slack terms. Positivity of the uniform log infimum implies positivity for this weighted problem. As in [the bounded measure argument](./R940-vanishing-heat-weight-gives-a-nonzero-contact-stress-calibrated-by-the-limiting-immersion.md), at a.e. $R$ select a subsequence with bounded slopes by the integral bound and Fatou, then individual smooth-selection poses $Y_n$ with bounded positive measures on maximizing signed chord tests. Pass to subsequences in $C^1$, in the conformal log gradients and in the finite label and resolved contact measures. The limit $X$ is an embedded $C^{1,1}$ conformal sphere with reach at least $R$, at the limiting weighted level. If the contact measure is nonzero, the multiplier formula $\Lambda_n=b_n/(2n\sqrt{k-\lambda(Y_n)})$ forces $\lambda(Y_n)\to k$. If the measure is zero simply use zero for both contact terms below. No nonvanishing or calibration assumption is needed yet.

Use the ambient tests from (5) away from the finite observation set and mirrors. On $Y_n$ the material velocity is $V\circ Y_n$. It is uniformly $C^{1,1}$ for fixed smooth ambient $V$. The variations of the net pass by the off-net formula, and the heat derivative disappears. Finite terms of the image scalar pass by $C^1$ convergence and the tails by (5). At a collapsing active chord the derivative of a smooth ambient velocity is particularly simple. If $v$ is its limiting unit tangent, then
$$
 T[V]=\epsilon N\cdot D^2 V[v,v]+k N\cdot DV[N]-2k v\cdot DV[v].      \tag{8}
$$
Indeed in the numerator the first-order tangential term cancels against the normal variation. The normal part of the chord is exactly $\epsilon\lambda(Y_n)$ times half the squared length. The denominator variation gives the last term in (8). At a coincident test the same chain rule gives (8) with the current inverse reach. Thus passage uses only smooth ambient derivatives and the first jet of the surface. At distinct contacts use the [short-circle formula](./R940-every-short-two-point-contact-is-a-probability-of-focal-variations-on-a-real-circle.md). Along the actual circle ambient acceleration is $\epsilon k N$ in unit speed and the test is smooth along the circle, so the integrand is again (8). Retain the diameter pairs separately. We obtain
$$
             b\sum_i a_i DB_i[V]=\int T[V]\,d\rho + L[V],           \tag{9}
$$
where $b>0$ includes the affine and arctangent factors. On compact subpatches off the net, $|L[V]|\le C\int |V|\,d(A+\zeta)$ with $\zeta$ a finite diameter endpoint measure. This uses the same off-net integration by parts as in [the diameter estimate](./R940-actual-principal-curvature-saturation-almost-everywhere-with-no-exception-for-other-contacts.md). Measures can be taken invariant, so it suffices to display one copy of each test. All uses of (9) below are for smooth **ambient** fields of the allowed vertical form, even on the limiting rough sphere.

## The local graph deficit

Fix a graph chart off the finite set and mirrors as above and a point $p$ in it. Use the graph coordinates for balls for now. Assume that $p$ is a Lebesgue point of the Hessian of $u$, and that $\rho$ projected to the base and $\zeta$ have mass $O_p(t^2)$ on all small centered balls. This holds area almost everywhere by differentiation. In the following estimates take a subsequence of repetitions of **one** term whose cutoff is positive at the point. Let $t\to0$ along any sequence with $t\ge r$. All fixed multiples of $t$ in these estimates may be used by changing constants.

At a tag $v=dX(b_0)$ write $b_0$ in the graph coordinates, extending it constantly. Let $n=N\cdot E$. In the chart
$$
 P^\epsilon=kG+\epsilon B=F^\epsilon(x,u,Du)-\epsilon n D^2u,\qquad
 B_{ij}=-N\cdot X_{ij},\qquad P^\epsilon\ge0 .
$$
Indeed $F^\epsilon_{ij}=kG_{ij}-\epsilon N\cdot D^2 Z[(e_i,u_i),(e_j,u_j)]$ is smooth in its arguments. Put
$$
            d_h=\dashint_{B(x,4h)}P^\epsilon_y[b_0,b_0]\,dy .
$$
We prove
$$
           \int_{B(p,t)} d_h\,d\rho=o_p(a t^2).                     \tag{10}
$$

Here is the precise first-jet rule used for heat averaging. At the tag put
$$
         U_*=\frac{F^\epsilon[b_0,b_0]}{\epsilon n}.
$$
For an ambient vertical variation with graph speed $f$, (8) equals the formal variation of
$\epsilon n\,u_{b_0 b_0}-F^\epsilon[b_0,b_0]$ with $u_{b_0 b_0}$ set to $U_*$ in all coefficient variations. In taking the second derivative of the restricted speed itself one must also use this value if the speed depends on $w$. To verify the rule just give a smooth graph the specified position and slope and this one directional second derivative. It realizes the signed equality at the tagged vector. Differentiate $\epsilon N\cdot X_{b_0 b_0}-k|X_{b_0}|^2$ with $b_0$ fixed. The tangential part of the acceleration cancels against the normal variation, leaving (8) independently of the other second jets. This rule assigns no classical Hessian to a singular pressure point.

Use the [variable radius average](./R940-a-necessary-quadratic-scale-budget-for-focal-defects-using-a-moving-graph-average.md) with radius $l(x)=8h(\psi((x-p)/t)+\delta)$, $0<\delta<1$, where $\psi$ is smooth nonnegative with compact support and equal to one on the unit disk. With smooth, even probability kernel positive in the unit disk, set
$$
             U(x)=\langle u(x+l(x)z)\rangle .
$$
Use ambient speed $f(x,w)=U(x)-w$ multiplied by an outer nonnegative cutoff equal to one near the support of $\psi$ and vanishing outside a fixed enlargement in units of $t$. Localize in the transverse variable on a fixed neighborhood of the graph. This is a smooth ambient field for fixed positive $\delta$. The restricted value is $O(h^2)$, first derivative $O(h)$, and restricted $C^{1,1}$ norm bounded. In the outer transition the value and first derivative tend uniformly to zero for fixed $h,t$ as $\delta\downarrow0$.

Write $D=\langle P^\epsilon_{x+l z}[b_0,b_0]\rangle$. Then
$$
 \begin{split}
 DU &= \langle Du(x+lz)\rangle+O(h^2/t),\\
 U_{b_0 b_0}
   &=\langle u_{b_0 b_0}(x+lz)\rangle
         +O((h/t)(h+\sqrt D)+(h/t)^2).
 \end{split}
$$
In the second identity the mixed term uses $\langle D^2u(x+lz)[b_0,z]\rangle=O(h+\sqrt D)$ by solving for the Hessian in $P^\epsilon$, freezing the Lipschitz coefficients, using evenness and $|P^\epsilon[b_0,z]|\le C\sqrt{P^\epsilon[b_0,b_0]}$. The second derivative of $l$ is multiplied by $\langle Du(x+lz)\cdot z\rangle=O(h)$. All estimates follow by differentiation, also for Lipschitz gradients by smooth approximation at fixed $\delta$.

For clarity set $J(x,u,Du)=F^\epsilon[b_0,b_0]/(\epsilon n)$. Then in (8) the speed $U-w$ gives exactly
$$
     \epsilon n\{U_{b_0 b_0}-J-J_u(U-u)-J_{Du}\cdot(DU-Du)\}.
$$
In the average of $u_{b_0 b_0}$ substitute $J(y)-P^\epsilon_y[b_0,b_0]/(\epsilon n_y)$. The linear slope term in the Taylor expansion of $J(y)$ cancels the term containing $DU-Du$. The mean horizontal increment is zero. The signed deficit term is at most $-(1-Ch)D$. Hence by absorption
$$
                       T[V]\le -D/2+C(h/t)^2.
$$
The outer cutoff multiplies this bound and introduces an error tending uniformly to zero for fixed $h,t$ as $\delta\downarrow0$. In the central disk the kernel dominates a fixed multiple of the average defining $d_h$.

To bound the current term of (9) use a stronger **integral** estimate. On the graph
$$
               \int |dV|\,dA=o_p(h t^2)
$$
in the limit $\delta\downarrow0$ and then $j\to\infty$. In the gradient average subtract the constant Hessian at the Lebesgue point times $l z$, which has zero mean. Integrate the remaining Taylor difference of the gradient along segments. The changes $x\mapsto x+\tau l(x)z$ have bounded inverse Jacobians since $h/t\le1/M\to0$. Thus the integral is bounded by $Ch$ times the integral of the Hessian oscillation about its value at $p$ over an enlarged disk, plus $O(h^2 t)$ from the derivatives of the cutoffs and the radius. This is the claimed little-oh estimate. In differentiating (3) directly the phase costs at most $CK\int(|V|+|dV|)$, including the average term by bounded overlap, since $x$ stays fixed. Thus $DB_j[V]=o_p(t^2)$. Earlier terms of (9) cost $o(a t^2)$ by (4) and the scale choice. Later ones cost $o(a t^2)$ by the localized (5) and (6). The order-zero terms cost $O_p(h^2t^2)$, and the integrated absorption error is $O_p(t^2/M^2)$. This proves (10).

## A resonant test on all squares of a larger disk

Still use the same graph at $p$. Suppose $A_s(p)>0$. This is possible for some coordinate $d$ whenever $I+sRS(p)\ne0$ because that operator is positive semidefinite. Use precisely this repeated direction. Denote smooth convolution in the horizontal chart at scale $h$ by a subscript $h$, with nonnegative even kernel supported in the unit disk. Put
$$
             W_h=\det (P^{-s})_h .
$$
In this formula the determinant is taken **after** convolution. This nonnegative multiplier is bounded. For a sphere of this regularity the following estimates need only commutation of ordinary derivatives of the single graph function. At every tag, writing $b=b_0$ for its constant coordinate direction,
$$
 \begin{split}
 |\partial_b W_h|&\le C(1+\sqrt{d_h}/h),\\
 |\partial_{bb} W_h|&\le C(1/h+d_h/h^2),\\
 \epsilon=-s:\quad |W_h|+h|\partial W_h|&\le C d_h,\\
 \epsilon=s:\quad |\partial_b\phi_h|&\le C\sqrt{d_h},\qquad
             |\partial_{bb}\phi_h|\le C(1+d_h/h).                   \tag{11}
 \end{split}
$$
For the first two bounds express $P^{-s}$ as a Lipschitz matrix plus a Lipschitz coefficient times $D^2u$. When estimating convolutions with $m=1,2$ derivatives, freezing the coefficient costs $O(h^{1-m})$. Commute one or both $b$ derivatives onto $u$ in its Hessian. The entries $D^2u[b,e_i]$ are Lipschitz expressions plus bounded Lipschitz multiples of $P^\epsilon[b,e_i]$, with mean absolute residual $O(\sqrt{d_h})$ by positivity. For $D^2u[b,b]$ this residual is $O(d_h)$. This proves the first two bounds including the quadratic product rule term. When $\epsilon=-s$, use a constant frame with first vector $b$, of uniformly bounded condition number. The three entries of $P^{-s}$ have mean absolute sizes $O(d_h),O(\sqrt{d_h}),O(1)$. Their convolution derivatives acquire at most a factor $C/h$ each, proving the determinant bound. When $\epsilon=s$, the formula for $dC_s$ gives the first phase bound directly by positivity. For the second, $\phi$ is a smooth function of $(x,u,Du)$. In differentiating $\partial_b\phi$ once more under convolution, freeze the Lipschitz coefficients of $D^2u[b,e_i]$ at cost $O(1)$, then commute the other $b$ derivative to use $\partial_i(D^2u[b,b])$. This proves (11).

Use either $W=W_h$ or $W=1$. Let $\eta$ be a smooth nonnegative cutoff in the unit disk equal to one on the half disk. The test is vertical with restricted speed
$$
    f(x)=\eta((x-p)/t)\,W(x)\sum_Q\theta_Q(x)\sin(K(\phi_h(x)-c_Q)).
                                                                    \tag{12}
$$
Extend the scalar constantly in $w$ near the graph and cut off transversely. The convolution is performed on the actual graph at the selected limit and the constants $c_Q$ are fixed in the test. The field is smooth, has bounded value, and first and second derivatives $O(K),O(K^2)$ respectively. On $\epsilon=s$, the leading second directional derivative of this speed multiplied by $h^2$ is bounded by
$$
                    C(d_h+h+M^{-2}).
$$
Indeed each derivative on a cell or disk cutoff costs at most $C/r$, the sine has scaled first derivative $O(\sqrt{d_h})$ and scaled second derivative $O(h+d_h)$ in that direction. Use (11) for the products. In (8) the other terms cost just $O(h)$ after scaling, including the derivatives of the spatial coordinate map and of $E$. On $\epsilon=-s$, when $W=W_h$ the same bound follows using the third line of (11) for products with derivatives of the sine. Thus for $W=W_h$ the full right side of (9) multiplied by $h^2$ is $o_p(a t^2)$ by (10). For $W=1$ it is bounded in absolute value by
$$
                 o_p(a t^2)+ C\mu_{-s}(B(p,t)).                      \tag{13}
$$
Here the integration is localized to the disk and its reflected copies. Earlier frequencies on the left of (9) multiplied by $h^2$ cost $o(a t^2)$ by (4), and the later ones by (5)–(6). All estimates hold for every sequence $t\ge r$ tending to zero.

For the current term in (4), after division by $K^2$ the error is $O(t^2/M)$. The leading integral, apart from a fixed nonzero scalar, is
$$
   \int \chi\,\eta((x-p)/t)\, W A_s\, n
      \sum_Q \theta_Q^2 \sin(K(\phi-c_Q))\sin(K(\phi_h-c_Q))\,dA .   \tag{14}
$$
Replacing $\phi_h$ by $\phi$ costs $o_p(t^2)$ by even averaging. Indeed $\nabla\phi$ has a Lebesgue value at $p$, and exactly the segment integration above gives $\int|\phi_h-\phi|\,dx=o_p(h t^2)$ on this disk. Replace the graph area density, $n,\chi,A_s$ and $W$ by their values at $p$, using the appropriate unsmoothed determinant for $W_h$. This costs $o_p(t^2)$ by boundedness and differentiation on the enlarged disk. In particular only the sign of the nonzero number $n(p)$ matters.

Take $t\ge 20r$. The remaining integral of $\eta\sum\theta_Q^2$ in $dx$ is at least $c t^2$ by counting full squares in the half disk. The cosine term from $\sin^2$ has integral $o_p(t^2)$ uniformly in all the reset constants. Choose a coordinate derivative $\partial_i\phi(p)\ne0$, possible since $A_s(p)>0$. Multiply the cosine by $\partial_i\phi/\partial_i\phi(p)$ at a cost $o_p(t^2)$ by differentiation. Integrate once by parts separately in each cell. There is no boundary term and the price is $O_p(t^2/(K r))$. This argument avoids any quantitative rate of affine approximation to the phase.

With $W=W_h$, (14) therefore forces $\det P^{-s}(p)=0$. For each sign with $I+sRS(p)\ne0$ we have obtained an eigenvalue $s k$; when the operator vanishes both eigenvalues are $-s k$. Applying both implications gives $S^2=k^2 I$ almost everywhere. With $W=1$, (13)–(14) give
$$
          \mu_{-s}(B(p,t))\ge c_p a_j t^2\qquad (20r_j\le t,\ t\to0) . \tag{15}
$$
The uniform meaning of (15) is along every sequence in the designated subsequence with these inequalities and $t\to0$. Indeed the positive lower bound for the main term after division by $t^2$ is independent of that sequence.

## Intervening scales

Given a small radius $T$ in either stated metric, a graph disk of radius $t=c_p' T$ lies inside the corresponding ball, with a fixed $c_p'>0$. Select the first occurrence $j$ of the designated term with $20 r_j\le t$. At the preceding occurrence $i$ one has $T<20 r_i/c_p'\le i r_i$ eventually. By (7), $\omega(T)\le a_j^2$. Inequality (15) now proves (1). This use of all the small squares in a much larger disk is essential even when consecutive designated scales are very far apart.

At almost every point some sign has nonzero operator. Thus the focal measure is nonzero and has full spatial support after summing signs. The principal curvatures force reach at most $R$, giving equality. This finishes the proof. The result is a necessary condition under a positive infimum, with a new position-dependent oscillatory scalar. The weighted peak can lie away from the prescribed initial metric.
