# Vanishing heat weight gives a nonzero contact stress calibrated by the limiting immersion

**Proved.** Use the exact setting and objectives (1) of [the true-contact equilibrium](./R940-an-equilibrium-of-true-reach-contacts-at-smoothness-above-two-derivatives.md). Almost everywhere in the allowed interval of radii, a positive $E_0(R)$ has the following consequences. Write $k=1/R$.

There are $\tau_j\downarrow0$ and actual $C^{2,1/3}$ equilibrium spheres $Y_j$ of that theorem with
$$
       c_1\tau_j^2\le k-\lambda(Y_j)\le c_2\tau_j^2.
$$
A subsequence tends to an embedded conformal $C^{1,1}$ sphere $X$ with the fixed axis data at some time, cost $E_0(R)$, reach $R$, and a nonzero finite positive contact measure $\mu$ with the following properties.

* Every open material patch has positive endpoint mass. At almost every material point there is a distinct radius-$R$ contact or one of the two principal curvatures has absolute value $k$.
* Off the resolved diagonal the measure uses only true radius-$R$ contacts. Its diagonal part has **no spatial atoms**. At almost every diagonal test with respect to this measure, if $dX$ is differentiable at its point, the signed directional curvature there equals $k$. Even at exceptional points there is the strong mean calibration (4) below.
* There is a linear balance (2) involving this very measure, the finite active net and the prescribed first variation of $S$. No heat functional remains.

These are necessary conditions at one pose. They do not say the entire limiting motion exists.

## Bounded multipliers and a local lower bound

Take the countable sequence $\tau=1/n$. The functions $E_\tau$ are nondecreasing and uniformly bounded, by the starting motion and the bounds on $W$. On this common bounded cost window they converge uniformly to $E_0$ with error $O(\tau)$ by (1) in the linked theorem. Their almost-everywhere derivatives have uniformly bounded integrals. By Fatou's lemma at almost every $R$ they are all differentiable and along a subsequence their derivatives are bounded by a common finite number. Use a fixed larger $M$ at such an $R$ with $E_0(R)>0$. The theorem supplies $Y_j$ with $\tau=\tau_j$ and bounded measures $\mu_j=\Lambda_j\nu_j$. Average the probabilities over reflections, preserving the balance on equivariant fields. Work with invariant measures henceforth.

Use compactness of bounded conformal logs with a common tube as in [the finite prescription argument](./R940-uniform-simultaneous-prescription-of-finitely-many-conformal-factors-throughout-a-moving-sphere.md). Take subsequences with $Y_j\to X$ in $C^{1,\beta}$ for each $\beta<1$, log factors converging in $C^1$, and times converging. The cost limit and axis data follow by continuity, using the uniform $O(\tau)$ estimate. The same finite net suffices throughout the tail. Pass to weak limits of the probabilities on this net and of $\mu_j$ on the compact resolved signed pair space. Denote them by $\alpha$ and $\mu$. The limiting net probability uses active points only. Write $b= c E_0(R)>0$ and $b_j=cE_{\tau_j}(R)$.

Fix a point away from the mirrors and finite net, and a chart on which the reflected copies are disjoint and avoid the net. Use the bumps $A_h$ from [the lacunary variation](./R940-almost-every-point-of-a-critical-limit-must-saturate-curvature-or-have-an-actual-distinct-contact.md) **without** any correction. For a coordinate $i$ with $|N_i|<.7$ at the point, let $h=1/k_l$ along the frequencies of this coordinate. Their supports are within distance $C h$ of the point and its copies, their amplitudes $O(h^2)$ and the first two derivative bounds $O(h),O(1)$. For sufficiently small such $h$,
$$
    DS_X[A_h]\ge c' h^{19/5},\qquad
                        |\dot w_X(m)[A_h]|\le C h^4
$$
at all net labels. Indeed the central flux term has size at least a constant times $k_l^{-4/5}h^3$. The lower frequencies cost $O(h^4\sum_{d<l}k_d^{1/5})$ and the higher ones $O(h^3\sum_{d>l}k_d^{-4/5})$, both smaller order. The log estimate uses integration by parts away from the finite net.

Take $j\to\infty$ at fixed $h$. The heat term is $O(\tau_j)$ and the other first variations on the left of the equilibrium converge by the uniform $C^{1,\beta}$ convergence and the log derivative formula. Every contact derivative is uniformly bounded by the $C^2$ bump bound and the uniform immersion, separation and $C^{1,1}$ estimates. It is zero unless an endpoint lies on the closed support. Hence the endpoint marginal $\mu_{\rm end}$ (sum of the two endpoint pushforwards) satisfies
$$
                     \mu_{\rm end}(\overline B(p,Ch))\ge c''h^{19/5} .       \tag{1}
$$
Use upper semicontinuity of mass on closed sets and reflection invariance. In particular $\mu$ is nonzero and the endpoint support is full. Convergence of total masses now bounds $\Lambda_j$ above and below by positive constants. Since $\Lambda_j=b_j\tau_j/(2\sqrt{z_j})$, this proves the asserted two-sided estimate and $\lambda(Y_j)\to k$. The limiting image has reach at least $R$ by the tube inequalities.

## Limiting first variation without a Hessian continuity assumption

For each smooth equivariant velocity $V$ with the six prescribed zeros one has
$$
    \sum_m\alpha_m\operatorname{sgn}(w_X(m)-u(m))\dot w_X(m)[V]
                      - b DS_X[V]+\int T_X[V]\,d\mu=0.             \tag{2}
$$
Off the diagonal $T_X[V]$ is the derivative of the signed normal-chord quotient with sign $\epsilon=\pm1$ at the true contact. On the diagonal let $a$ be the tagged direction normalized by $G=X^*e$. Then
$$
    T_X[V]=\epsilon N\cdot(\nabla^2_G V)(a,a)
                       -2k\,dX(a)\cdot dV(a),                     \tag{3}
$$
where the Hessian is taken componentwise using the material metric.

To justify the passage, consider any sequence of active contacts converging in the resolved space. At a distinct limiting pair, $C^1$ convergence suffices. At a shrinking pair use chart coordinate increment $d$, and write $J=Y_j(q)-Y_j(p)-dY_j(p)d$. The tangential projection at $p$ of $2J/|d|^2$ tends to $dX\,\Gamma_G(\hat d,\hat d)$, where $\hat d$ is the limiting coordinate unit direction and $\Gamma_G$ the Christoffel symbol in that chart. Indeed apply the integral Taylor formula on the segment. The normal part of each Hessian contributes $O(|d|)$ to this projection by the uniform normal Lipschitz bound, and the tangential coefficients converge uniformly by convergence of the log gradients. Differentiate the normal numerator using $J$ and $\dot N\cdot dY_j=-N\cdot dV$. Only the projected part of $J$ enters with $\dot N$. Differentiating the squared chord denominator uses the exact signed quotient $\lambda(Y_j)$. This gives (3). At already coincident tests the same formula is direct. These arguments also give continuity of the limiting formula restricted to the possible limit tests, using the weak Hessian decomposition of $X$ or the converging-sequence argument itself. Equivalently take weak limits of measures tagged also by the bounded derivative value for each fixed $V$. The preceding sequential calculation puts that limit on the graph of the asserted integrand. This proves (2).

## Strong calibration on the possibly singular diagonal measure

Write $\mu_d$ for restriction to the resolved diagonal. Take smooth approximations $X_\delta$ by ordinary positive mollification in finitely many charts, partition of unity and mirror averaging. Then
$$
   \int\left| k-\epsilon N\cdot(\nabla_G^2 X_\delta)(a,a)\right|
                        \,d\mu_d\longrightarrow0.                   \tag{4}
$$
Indeed $X_\delta\to X$ in $C^{1,\beta}$ for $\beta<1$, with bounded second derivatives. The expression inside the absolute value before taking its modulus is $\ge-o(1)$ uniformly. For the latter assertion, almost everywhere $|\mathrm{II}|\le k$ in operator norm by the limiting tube inequalities at differentiability points of $dX$. In the convolution freeze the continuous normal, metric and chart derivatives at the base. The bounded Hessians pay only $o(1)$ for this freezing, the connection term projected onto $N$ tends uniformly to zero, and partition terms involving derivatives of the partition cancel up to $o(1)$ by $C^1$ convergence. The same bound holds after averaging.

Use $V=Y_j-X_\delta$ in the equilibrium before passing to the limit, subtracting a smooth equivariant extension of its six marked values with $C^2$ norm bounded by a constant times their maximum. Such extensions use disjoint bump functions. They tend to zero in the iterated limit $j\to\infty$, then $\delta\downarrow0$. The velocity $Y_j$ itself differentiates the contact quotient to $-\lambda(Y_j)$ by scaling. The fixed $X_\delta$ term passes by (3). The net and $S$ contributions vanish in the iterated limit by $C^{1,\beta}$ smallness and the heat term vanishes by its uniform first derivative bound. At each distinct contact, $T_X[X_\delta]$ tends to $-k$ by $C^1$ convergence, and is uniformly bounded even at short chords by the Hessian bound. Thus the off-diagonal difference vanishes by dominated convergence. The remaining integral is that of $-k-T_X[X_\delta]$ on the diagonal, which by (3) is the signed difference in (4) up to $o(1)$. This proves (4). At a differentiability point of $dX$ the mollified Hessian tends to the actual derivative, by integrating the first-order remainder of $dX$ against a first derivative of the kernel. Hence the assertion on all such points up to a $\mu_d$-null set. If $\mu_d$ has positive mass, (4) and the uniform bound from mollification also rule out reach strictly greater than $R$. If it has zero mass, use any limiting distinct contact from the nonzero measure. Thus the reach is $R$.

Suppose the spatial projection of $\mu_d$ has an atom at $p$. Take a subsequential limit of the second jets of $X_\delta$ there, a bounded vector-valued symmetric form $H$ in coordinates. At the atom (4) gives $\epsilon N\cdot H(a,a)=k$ almost surely for the directional measure there, since the connection term projects to zero. Use in (2) the local velocity $\frac12H(x,x)$ in coordinates centered at $p$, cut off at a shrinking radius by a rescaled fixed bump equal to one near zero. Average over the group. The prescribed zeros hold even at an axis by the zero value at the center, taking the radius small enough. The averaging does not change the contact integral by invariance. The $C^2$ norms stay bounded and the $C^{1,\beta}$ norms go to zero. Thus both other terms vanish. Each distinct-pair derivative tends to zero and the uniform bound gives dominated convergence. For the diagonal only the atom contributes in the limit and its contribution is $k$ times its positive mass. This contradicts (2).

## Actual almost-everywhere saturation for this same sequence

For completeness, (1) alone need not imply an almost-everywhere statement. Suppose a positive-area set has strict curvature slack at differentiability points of $dX$ and no actual distinct contact in either order. Use one such point off the mirrors and the finite net. Use (4)–(9) of the lacunary proof with its Taylor polynomial $Z$, choosing the slack $d>0$ there and the approximation parameter sufficiently small. At fixed $h=1/k_l$ use the tapered velocity
$$
             V_j=A_h+C_2\chi_h(Z-Y_j)
$$
with its reflected copies. For all sufficiently large $j$ the upper contact derivative on the support of $\mu_j$ is at most $C h^8$. In fact all active tests have quotient $\lambda(Y_j)\to k$, so the near-activity argument there applies, also to diagonal tests by continuity at each $Y_j$. Only bounded second derivatives and $C^1$ closeness were used in that estimate. The velocities converge in $C^{1,\beta}$ for fixed $h$. As in the proof of (1), with the $O(\beta_0 h^4),O(\beta_0 h^3)$ integral bounds for the taper and its derivative for a small Taylor tolerance $\beta_0$, the limiting $S$ derivative is at least $c' h^{19/5}$, while the net term is $O(h^4)$. The heat term tends to zero. Equation (2) of the true-contact equilibrium before passing to the limit therefore requires
$$
                     b c' h^{19/5}\le C h^4+C h^8 ,
$$
impossible for sufficiently small chosen $h$. This proves the almost-everywhere assertion on the very sphere with (2) and (4).
