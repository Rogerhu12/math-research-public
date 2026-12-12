# An equilibrium of true reach contacts at smoothness above two derivatives

**Proved.** Use the [fixed initial conformal metric, initial sphere and six axis trajectories with both displacement witnesses](./R940-only-the-tube-can-stop-uniform-descent-on-a-three-mirror-sphere-at-one-fixed-initial-metric.md) on $I=(.298826,.298830)$. Consider smooth spatial motions with strict tube $>R$ and the prescribed data. Use the [lacunary functional](./R940-almost-every-point-of-a-critical-limit-must-saturate-curvature-or-have-an-actual-distinct-contact.md) $S=\frac12+\pi^{-1}\arctan\sum_j a_j B_j$ with the **modified** coefficients $a_j=k_j^{-4/5}$, $k_j=2^{j^2}$. Use also the [heat cost](./R940-a-bounded-heat-cost-controls-spatial-curvature-oscillation-and-probes-the-true-axes.md) $Q$, with its uniform upper bound $Q_0$. Write
$$
 \lambda(X)=1/\operatorname{reach}X,\quad z=R^{-1}-\lambda(X),\quad
 W=W_0+c\left[S+\tau(Q_0-Q+\sqrt z)\right],\qquad
 e_{\tau,R}(X)=\max_m\frac{|w_X(m)-u(m)|}{W(m)}.                 \tag{1}
$$
Here $0\le\tau\le1$. For any chosen $0<\eta<1/4$ take the nested-net weight $W_0$ with parameter $\eta/2$ and $c>0$ fixed small enough that $1\le W\le1+\eta$ on the class. $Q_0$ can be chosen from the global truncated-distance Hessian bound alone. Let $E_\tau(R)$ be the infimum of the motion maximum. All these objectives have the same zero-infimum question as uniform strain at the fixed metric.

Suppose $\tau>0$, $e=E_\tau(R)>0$, and $E_\tau$ has finite upper left slope $m_*$ at $R$. For each $M>m_*$ there is an embedded conformal **individual** pose $X$ of class $C^{2,1/3}$ with the six prescribed marks at some time, $e_{\tau,R}(X)=e$, and **strict** $z>0$. There are probabilities $\alpha$ on the finite active material net and $\nu$ on the actual maximizing signed normal-chord tests of $X$, including tangent directions at coincidence. Put $b=ce$, $\Lambda=b\tau/(2\sqrt z)$. For every $C^2$ equivariant material velocity $V$ vanishing at the six marks one has
$$
 \sum_m \alpha_m\operatorname{sgn}(w_X(m)-u(m))\dot w_X(m)[V]
    - b\,DS_X[V]+b\tau\,L_Q[V]+\Lambda\int D\Gamma_X[V]\,d\nu=0,    \tag{2}
$$
$$
                  0<\Lambda\le R^2(1+\eta)M .                     \tag{3}
$$
Here $L_Q$ is a linear functional dominated by the one-sided derivative $Q'_X$ and $|L_Q[V]|\le C\|V\|_{C^1}$ uniformly. The contact measures in (2) involve the actual inverse reach of the **same** $C^{2,1/3}$ pose as the net variation. We do not assert that this individual pose belongs to an optimal motion.

## Smoothing with the two terms present

Use the [whole-band compactness argument](./R940-a-whole-band-of-near-maximal-poses-has-C2-compactness-and-six-free-axis-neighborhoods.md) with two changes. First, the bound for the inverse reach under mean curvature flow holds starting at **any** time with the then-current inverse reach. The proof there compares both signed curvatures against a rising barrier, then excludes a first equality at a distinct pair. All constants are uniform in the same window, also for small initial inverse reach by using a positive initial excess. Hence $\lambda(a')\le\lambda(a)+C(a'-a)$ for $a'\ge a$. Under the axis restoration it increases by $O(a')$. It follows that the single $z$ for the moving threshold $\rho(a)=R-L_1 a$ increases at rate at least one, and after restoration at $R_s=R-Ls$ it is at least as large as at the actual stopping time $a\le s$. Use $L>L_1$ sufficiently large as in that argument.

Second, the mean curvature velocity has bounded sup norm and spatial $1/3$ Hölder norm at most $C(1+D)$ from the heat estimate. This follows directly by choosing heat parameter $d^{4/3}$ at separation $d$ in the Hessian estimate, without taking powers of $D$. Smooth the velocity in charts at scale $1/k_j$. The remainder has sup norm at most $C k_j^{-1/3}(1+D)$ and the smoothed part has first derivative bounded by $C k_j^{2/3}(1+D)$. Apply respectively the first and second estimates (3) of the lacunary proof to obtain
$$
                 |DB_j[-HN]|\le C k_j^{2/3}(1+D).
$$
Here one can use the instantaneous normalized charts, since $B_j$ depends only on the image. The sum of $a_j k_j^{2/3}$ converges. Keeping finitely many low frequencies under the first estimate using bounded speed, for **every** $\delta>0$ this proves
$$
                          |\dot S|\le C_\delta+\delta D.            \tag{4}
$$
Under restoration $S$ changes by $O(a)$ by the second estimate. These bounds are valid in the same common log and tube window. The log window follows as before by integrating the heat inequality and the log derivative estimate. Upward changes of the cost on subintervals of length $\le s$ are uniformly $o(1)$, since $\int D\,da\le C$, $\delta$ in (4) is arbitrary, $Q$ increases at most linearly and the square root term is favorable.

Where the free-flow cost is at least $e/3$, take $\delta$ small compared with $\tau$. The denominator rate from $-\tau Q$ absorbs the tail in (4) and the logarithmic growth of the numerator rate. Thus
$$
                     \dot e_{\tau,\rho(a)}
               \le C_{\tau,e}-c_{\tau,e}(D+z^{-1/2})               \tag{5}
$$
with $c_{\tau,e}>0$. Use any sequence of motions within $o(s)$ of the infimum and the continuous flow-time cutoff of the whole-band proof, zero below $e/2$ and full time $s$ above $3e/4$. Restore and normalize. The resulting motions at $R_s$ have maximum at most $e+C_0 s$ with $C_0$ independent of the band parameter below. For each fixed $A<\infty$, their poses of cost $\ge e-As$ are sequentially precompact in $C^2$, with limits of cost $e$, regularity $C^{2,1/3}$ and $z$ uniformly strictly positive on that limiting set. Indeed they ran the full time above $e/3$, so (5) bounds $\int_0^s(D+z^{-1/2})\,da$ by $C_A s$. At some intermediate time $D$ is bounded and $z$ is bounded below. The propagation estimate (4) and supersolution of the whole-band proof for the ambient shape tensor, then the restoration estimate and conformal Christoffel formula, give precisely the asserted compactness. The constants here may depend on $\tau$.

## The contact and heat variations

For a $C^2$ immersion use the two signs of $2N(p)\cdot(X(q)-X(p))/|X(q)-X(p)|^2$ for $\Gamma$. Resolve the diagonal by the unit direction from $p$ to $q$ in the round material metric, adjoining the directional signed curvature there. This is a compact parameter space. On it the functions and their first variations are jointly continuous in the parameter, the $C^2$ embedding and $C^2$ velocity. Indeed in any small chart subtract the linear increment from the chord in the normal numerator and use Taylor's integral formula divided by squared coordinate distance. The squared denominator divided by the same quantity is bounded away from zero. Away from the diagonal use embedding. Consequently $\lambda'[V]$ is the maximum of $D\Gamma[V]$ over the tests attaining $\lambda$, with the upper derivative bound also along converging base points, converging directions and positive steps tending to zero. We use the usual characterization by the normal-chord inequality, with both signs.

For $Q$ take the integral in (4) of the heat note of the maxima of the derivatives at the active surface points and dual unit tensors at each $v$. This gives $Q'[V]$, a continuous sublinear function of $V$. In fact the derivative under the fourth derivative kernel centered at $x$ uses the factor
$$
          \varphi'(d(y))\big(V(x)-V(q(y))\big)\cdot N(q(y)),
$$
where $q(y)$ is the nearest point in the cutoff tube and $V$ is viewed as a field along the embedding. Its absolute value is at most $C\min(\|V\|_\infty,\|V\|_{C^1}|y-x|)$ by local inverse bounds and the common tube. Near $x$ the short chord controls intrinsic distance, and the log window then controls material distance. Consequently
$$
          |Q'[V]|\le C\int_0^{v_0}v^{3/4}
             \min(v^{-2}\|V\|_\infty,v^{-3/2}\|V\|_{C^1})\,dv.        \tag{6}
$$
For fixed $v>0$ the functions under the maximum have continuous first variations by the distance formula and Gaussian integration. The bound is integrable at zero even with just the second estimate. The ordinary maximum rule and dominated convergence give the assertion and the corresponding upper bound along convergent inputs, velocities and positive steps. The same bound holds for every linear functional dominated by $Q'$, using both signs. The normalized log derivatives use (2) of the [finite conformal control proof](./R940-a-failure-of-finite-conformal-control-forces-a-planar-disk-which-supplies-the-missing-second-variations.md), continuous here by $C^2$ convergence, and the derivative of $S$ has the uniform expansion in the lacunary proof.

## Selecting a single pose with a slope bound

We give the selection detail because the cost excess $C_0s$ can have a very large coefficient when $\tau$ is small. Fix $M>m_*$. For a pose in the compact limit set of the band define $P_X(V)$ to be the upper directional derivative of (1) as the embedding moves by $V$ followed by conformal normalization, **and the radius decreases at unit speed**. It equals the maximum over active labels $m$ of
$$
 \frac{\operatorname{sgn}(w_X(m)-u(m))\dot w_X(m)[V]
       -b\,DS_X[V]+b\tau Q'_X[V]+\Lambda\max_{\Gamma=\lambda}D\Gamma_X[V]
       -\Lambda/R^2}{W(m)}.                                        \tag{7}
$$
All variations are on the unnormalized image except for $\dot w$. A single finite net suffices on a neighborhood of the positive limiting level, by the uniform Lipschitz bound and $W-W_0$ constant in the label. The upper derivative bound for (7) along converging inputs holds by the preceding estimates. The axis trajectories are preserved by the prescribed zeros and the normalized mirror action.

Choose $m_*<M_0<M$. Choose a finite $B>0$ large enough that
$$
                    C_0-BM<-M_0(L+B)
$$
and then $A>M_0(L+B)+1$, enlarged if necessary to include all output maxima in the band (by the slope bound). Suppose every limit in this band admits a smooth equivariant velocity vanishing at the six marks with $P_X(V)<-M$. Take neighborhoods with this improvement, still with strictly positive $z$, and extract a finite cover. They can be chosen with the strict derivative inequalities also on their closures, by upper semicontinuity, using the same formulas at nearby radii. For small $s$ the band is covered. Use a continuous partition in physical time subordinate to the neighborhoods and the open set outside the closed band, taking zero velocity on the latter set. The finite cover can exclude all low costs near the initial pose.

Apply the combined velocity for a step $Bs$ and decrease the radius from $R_s$ to $R-(L+B)s$ everywhere. The actual maps have the required strict tube by uniform slack on the supports of nonzero changes and monotonicity elsewhere. In the band the cost change is at most $-MBs+o(s)$ by convexity of (7). Elsewhere it is at most $o(s)$ since $P_X(0)\le0$ and the radius change alone is favorable. To make these estimates uniform also just outside the band, shrink the finitely many neighborhoods so that **finite** difference quotients have the asserted upper bounds for all convex combinations on each participating overlap, allowing $o(1)$ in the quotients. Here is an explicit justification. For each chosen center and velocity, strict inequality controls all sufficiently near-active labels, all near-maximizers of $\Gamma$, and the corresponding heat variation integral with near-active maximizers. For heat, first omit $v<\delta$ using (6), then let the activity tolerance decrease to zero by dominated convergence. In these statements use the actual one-sided derivative bounds at the center with an arbitrarily small part of the strict margin reserved. These estimates persist on a small open ball about that center, with a positive activity tolerance, by the same maximum and integral argument. On a smaller ball the whole straight update of small length remains inside the larger one for each of the finitely many bounded combinations. Alternatively one can integrate the instantaneous directional bounds there. For the latter argument on nonconformal intermediate maps, express the denominator terms on the image as before and the normalized log observations in a fixed conformal chart about the center. The derivative of the chart inverse applied to metric variations is continuous in $C^{0,\alpha}$ by the implicit-function argument of the finite conformal control proof. For evaluating shifted labels, the normalized log gradients are continuous in $C^0$ by the uniform $C^{1,\beta}$ bound, uniform convergence and the common smaller tube. Thus (7) on these intermediate maps is still upper semicontinuous for each fixed velocity. On overlaps the derivative bound is convex in the combined direction, with the same unit radius decrease. In the zero branch use monotonicity. This proves the estimates, with the finite controls fixed before $s$ tends to zero.

The output motions have maximum strictly below $e-M_0(L+B)s$ by an amount bounded below by a positive multiple of $s$, contradicting the upper left slope. Thus some band limit has $P_X(V)\ge-M$ for every test $V$. We keep $M>m_*$ fixed. No compactness as $M\downarrow m_*$ is required or claimed.

Taking $V=0$ in (7) gives (3). For the identity, the possible left sides of (2) form a weak-star compact convex subset of the dual of the space of test velocities with its $C^2$ norm. For the heat term take all linear forms dominated by the continuous sublinear functional $Q'_X$. These form a weak-star closed bounded set whose support function is $Q'_X$ by Hahn–Banach. For the last term use all probability measures on the compact contact space, with continuous integrands for each velocity. If the sum set missed zero there would be a velocity with strictly negative supremum of the left sides, by separation. By $C^2$ approximation and mirror averaging it can be smooth and still vanish at the six marks (correct the finitely many values with small smooth cutoffs). Scaling that velocity would make every quotient in (7) less than $-M$, a contradiction. This proves (2) and finishes the assertion. In particular if the upper left slope vanishes the conclusion is a family with arbitrarily small $\Lambda$, subject to the fixed positive lower bound from the bounded range of $z$ at fixed positive $e,\tau$. The contradiction rules out that case.
