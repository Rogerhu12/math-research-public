# Only the tube can stop uniform descent at a fixed initial metric on a full three-mirror sphere motion

**Proved.** There is a smooth-in-space starting motion obtained from the [degree-eighteen sphere motion](./R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md) with the following properties. Freeze its initial metric $g=F_0^*e$, its initial embedding, the entire time interval, and its six axis marks at all times. Take the tube threshold $R_*=.29883$. In this class the starting diameter is below $2.98825$; the marked displacement exceeds $.3D_0$ at a fixed late time and the unmarked displacement there has a **uniform strictly positive** lower bound throughout the search below.

There exists an iteration of physical deformations and three-mirror conformal registration, continuous in time at each stage, with a single fixed weighted log error decreasing to a limit. It has the alternative
$$
  \sup_{x,t}\|F_{k,t}^*e-g\|_{g,\mathrm{op}}\longrightarrow0
       \qquad\text{or}\qquad
  \min_t\operatorname{reach}F_{k,t}\longrightarrow R_* .
$$
All iterates have reach **strictly above** $R_*$. Equivalently, for every positive lower cutoff on the cost and every fixed positive excess of reach over $R_*$ there is a **uniform positive achievable decrement** whenever both lower bounds hold. There is no compactness assumption on the input family in time, on derivatives of strain, on the modulus of the second fundamental forms, or on the peak sets.

This result changes the material registration and the comparison metric once. The 610 ppm estimate belongs to the previous registration and is **not** asserted here. The theorem leaves the tube alternative open. It does not give refinement data or a $C^2$ exact limiting path.

## Starting geometry and what stays fixed

Approximate the original finite collection of $C^2$ spatial coefficients by smooth ones in the common material atlas, and average over the three reflections and the signed time exchange. Use the same temporal polynomial. Such approximation follows by convolution and a partition of unity. It is uniform in spatial $C^2$ over the whole time interval. Choose the approximation sufficiently close to have
$$
   D_0<2.98825,\qquad \operatorname{reach}>.298831,\qquad
   x(0)-x(1)>.8971 ,
$$
where $x(t)$ is the first positive axis intercept. These are strict margins in the linked result. For clarity on stability, uniform convergence and compactness control normal-chord quotients for pairs at any fixed positive material separation. For close pairs, Taylor's integral formula, uniform continuity of the original second derivatives, uniform immersion bounds and small $C^2$ difference bound twice the absolute normal displacement divided by squared chord by the old maximum absolute curvature plus an arbitrarily small error. Local projection and uniform separation give embeddings. The normal-chord inequality gives the stated tube. From now on this approximation is fixed.

Normalize the smooth family on the round sphere by [the two-pole scalar construction](./R940-one-common-conformal-class-on-the-entire-66-chord-motion-and-the-optimal-scalar-window.md). All six axis points correspond to the same signed axes by the reflections. Write $g=e^{2u}\sigma$ for the resulting **initial** first form. Since the old first-axis intercept is a nonconstant polynomial, choose once a time $t_*$ sufficiently near the end that
$$
      x(0)-x(t_*)>.89649>.3D_0
$$
and $x(t_*)$ is not an intercept of any three-mirror placement congruent to the initial image. Such placements are [finite](./R940-three-material-reflections-give-the-exact-marked-optimum-and-allow-a-sign-changing-waist.md#finitely-many-placements-within-an-unmarked-congruence-class). Take $t_*$ rational if desired. The antipodal pair proves the marked inequality even after allowing translations and reflections.

We will keep all physical axis points fixed at every time, and the initial map itself. For all output motions in a bounded log window with reach $\ge R_*$, the unmarked distance at $t_*$ is bounded below by some common positive constant. Otherwise take a sequence of the corresponding individual spheres and use [conformal compactness](./R940-uniform-simultaneous-prescription-of-finitely-many-conformal-factors-throughout-a-moving-sphere.md) to obtain an embedded limit with the same axis points and mirrors. Rigid placements with Hausdorff discrepancy tending to zero have bounded translations and hence have a convergent subsequence. This gives a forbidden congruent placement. Only the two signed material points on an axis can map onto that axis, by reflection symmetry and injectivity.

## Exact finite control while keeping the physical marks

The [uniform prescription theorem](./R940-uniform-simultaneous-prescription-of-finitely-many-conformal-factors-throughout-a-moving-sphere.md) still holds with ambient fields supported away from the union of the coordinate axes if the finitely many observation orbits avoid the material axes. Indeed the preimage of these lines is exactly the six points just discussed. The [meromorphic differential test](./R940-a-failure-of-finite-conformal-control-forces-a-planar-disk-which-supplies-the-missing-second-variations.md) can use all local ambient perturbations off those points and the observations. The almost-everywhere equation is unaffected by deletion of finitely many points. The charged pole disks and the perturbations on their spherical or planar patches can all be chosen away from the axes. Thus the full-rank tests or the quadratic tests at each limiting pose can be so chosen. The finite cover proof then uses only these fields. The forward normalizing maps fix the axis points by equivariance and continuity from the identity. In particular all six marks stay fixed in physical space. No mirror arc between them is required to stay fixed.

## A single objective on all the motions

For a motion with first forms $e^{2w_t}\sigma$, take the weighted cost
$$
                     e=\max_{x,t}|w_t(x)-u(x)|/W(x).
$$
Given any $\eta\in(0,1/4)$ use [the nested-net weight](./R940-a-fixed-arbitrarily-small-weight-on-the-two-annuli-reduces-positive-plateaux-to-loss-of-compactness-or-thickness.md) with round distance $d$ and modulus $s\mapsto s$,
$$
 W(x)=1+\sum_{j\ge1}4^j d(x,D_j),\qquad
        \mathrm{rad}(D_j)\le \eta\,2^{-j}4^{-j}.
$$
Take nested finite mirror-invariant nets of free orbits only, possible by density. Thus $1\le W\le1+\eta$. If a nonnegative $L$-Lipschitz function $q$ attains $\max q/W=e>0$ at $x$, then for any nearest $z\in D_j$
$$
        Ld(x,z)\ \ge\ q(x)-q(z)
         \ \ge\ e\big(4^j-\sum_{i<j}4^i\big)d(x,z).
$$
This uses nesting for all the terms after $j$. Thus $x\in D_j$ once the coefficient on the right exceeds $L$. The cost of a whole motion uses the same assertion at each globally active time.

For all motions of cost at most the initial cost $e_0$ we have $|w_t|\le M=\|u\|_\infty+(1+\eta)e_0$. For the slightly larger bound $M+1$ and reach at least $R_*/2$ the uniform Gauss estimate of the prescription proof gives a common Lipschitz bound $L$ on $|w_t-u|$. This estimate uses only the genuine normal tube and conformal scale.

## The uniform decrement and iteration

Fix $c>0,\ \gamma>0$. Suppose $c\le e\le e_0$ and the minimum reach is at least $R_*+\gamma$. Choose $j$ uniformly so large that every motion with the larger bounds and cost at least $c/2$ attains that cost only over $D_j$. At the finitely many representative points $a_i$ of this **one** net prescribe throughout time
$$
                d_i(t)=-\theta (w_t(a_i)-u(a_i)),\qquad
                             0<\theta<1/2 .
$$
These values agree with the symmetries, are continuous and vanish at the initial time. Their vector norm is at most $\theta\sqrt{|D_j|}(1+\eta)e_0$. The uniform theorem therefore realizes them exactly for a sufficiently small **common** $\theta$. The ambient price $O_j(\sqrt\theta)$ can be made small enough to retain reach strictly above $R_*$ by the normal-chord estimate in that proof. The uniform normalization estimates also give the larger log window $M+1$. The initial map is fixed by zero update. On the entire net the cost has been multiplied by $1-\theta$ pointwise. If the new global cost is $\ge c/2$, it occurs on that very net, hence is $\le(1-\theta)e$. If it is smaller the same inequality follows from $e\ge c$ and $\theta<1/2$. The decrement is at least $\theta c$.

For example at each stage choose an admissible next motion gaining more than half the supremum of achievable decrements by these constructions, or keep a zero cost unchanged. The minimum reach exists by the same separated-pair and short-pair argument as in the stability proof (the reciprocal is the supremum of the normal-chord quotients including the limiting curvatures). Hence each positive-cost motion has a strict improvement. If the decreasing costs have positive limit, the uniform decrement rules out any subsequence with minimum reach $\ge R_*+\gamma$ for any $\gamma>0$. Otherwise
$$
             \sup_{t,x}\|F_t^*e-g\|_{g,\mathrm{op}}
                          \le \exp(2(1+\eta)e)-1\ \longrightarrow\ 0 .
$$
This is an existence argument for descent, without a computational rate or a claim that every possible sequence of strict improvements is adequate.

In particular a sequence minimizing this cost among all the smooth motions obeying the same fixed data and tube constraint must approach the tube boundary if its infimum is positive. This statement uses no assumption that the minimizing sequence is generated by the described updates.