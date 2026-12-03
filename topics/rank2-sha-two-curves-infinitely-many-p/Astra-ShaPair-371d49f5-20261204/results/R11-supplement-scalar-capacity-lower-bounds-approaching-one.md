# R11 supplement — Full-projection anchors with capacity lower bounds approaching one

**已证明的中间结论。** Every family member is a fixed scalar; the members vary with the cutoff. The strict product needed for the main contradiction remains unproved.

Fix an individual original numerator $J$ and one full-mark nontorsion Gaussian angle $\gamma$ from R11. Let $S$ contain the fixed exceptional primes of R11. For each integer $L$ define a single global centered scalar $U_L=\sum_{m>0}u_{L,m}t^m$ as follows. At each good $v\mid p$, $p\ge L$, require
$$
      U_L-D^{-2}\Pi_pJ\in t\mathcal O_v[[t]]
$$
for the same true full tame projector as R11. Require $U_L$ coefficientwise integral at every other finite place, including all places of $S$. For each degree there are only finitely many principal parts: $\Pi_pJ$ starts in positive $X$-degree $M_p=p-\chi_{-4}(p)$, if nonzero at that degree, and $D^{-2}$ is diagonal in $X$. Consequently if $p>m+1$ the relevant coefficient is zero after composing with $X(t)$. Prescribing principal parts and then subtracting an integer of the fixed marking field $K$ gives one representative in a fixed bounded Minkowski fundamental domain. This constructs $U_L$ with $\sup_{L,m,\sigma}|\sigma u_{L,m}|<\infty$. In particular its ordinary $t$-Taylor radius at every complex embedding is at least one. The finite-place ordinary radius at each integral place just prescribed is at least one as well.

This scalar can still be used in the same finite global differential and Gaussian equation as R11: take its nonanchor component for $(1,1)$ to be $\delta_1^{-2}(J-D^2U_L)$ and all other components zero. The series is centered and uniquely defined in the positive $X$-degrees by the multiplier $(\gamma^m-1)^{-2}$. It has positive ordinary radius at every place. The germ $J-D^2U_L$ and the change $t\leftrightarrow X$ have positive radii there (use R11 locally). At archimedean embeddings $\gamma=\alpha/\bar\alpha$ with $\alpha\in\mathbf Z[i]$ nonzero, up to simultaneous conjugation. The nonzero Gaussian integer $\alpha^m-\bar\alpha^m$ has ordinary absolute value at least one. Thus the inverse multiplier grows at most exponentially at infinity. At places with $|\gamma|\ne1$ the inverse multipliers stay bounded as $m$ increases, and at places where $\gamma$ is a unit the fixed local lifting formula gives $v(\gamma^m-1)\ll_v1+\log(m+1)$ (pass to a fixed power within the local logarithm's isometry range). This proves the claimed positive radii. No all-place integrality or small raw tail for this nonanchored component is asserted.

Under the contrary hypothesis that all sufficiently large primes are usual-bad for this original row, take $L$ beyond every exceptional, small or remaining usual-good prime. R10 and R11 apply at all $p\ge L$. The *same* $U_L$ then has $\rho(U_L)<\infty,\ \tau(U_L)=0$ and, in the number-field normalized weights,
$$
         \prod_v R_v(U_L)\ \ge\
           \exp\!\left(-4\sum_{p\ge L}\frac{\log p}{p^2}\right).
$$
Indeed at retained places the radius is at least $p^{-4/p^2}$ and the maximum coefficient denominator through $n$ has normalized logarithm at most $4n\, n_v(\log p)/p^2$. The normalized weights sum to one over each rational prime. At all omitted finite places and all complex embeddings the identity parameter gives radius at least one. These are valid lower bounds for simultaneous meromorphic uniformization radii, since ordinary convergence is a special case. Every fixed $U_L$ is unconditionally transcendental by the R11 two-logarithm argument at infinitely many retained split primes.

The displayed lower bounds tend to one as $L\to\infty$. The scalar germ, its prescribed finite local classes, and its chosen archimedean coefficients vary with $L$. The construction supplies no single transcendental scalar with a product greater than one. In particular the limit of the lower bounds is not the strict product condition in the Tang–André algebraicity theorem. The finite Gaussian equation by itself adds no archimedean continuation in this scalar construction.


For precision, take the representative of the zero principal-part coset to be zero in the bounded fundamental domain. Then $[t^m]U_L=0$ whenever $m<L-1$, without the usual-bad hypothesis: the local projected germs at retained primes all start after this degree. Under the cofinite usual-bad hypothesis and with $L$ chosen as above, the stronger statement is
$$
                 [t^m]U_L=0\qquad(0<m<L^2/4).
$$
Indeed R10 gives the lower coefficient valuation $-4m/p^2>-1$ at every retained $p$. The marking field is unramified there, so its integral-valued valuation is nonnegative. All prescribed principal parts in that degree are therefore zero. Thus this choice of the family converges coefficientwise to zero. Transcendence of each member does not pass to that limit, and the approaching lower bounds cannot be turned into a contradiction by taking a limit of the germs.

The fixed local classes and nonextension proof are in [R11](R11-a-full-tame-representative-and-genuine-scalar-transcendence.md); the coefficient norm is [R10](R10-uniform-moving-disks-for-the-same-original-anchor.md). The precise strict criterion is Tang, Definition 3.1.3 and Theorem 3.1.5 ([original paper](https://math.berkeley.edu/~ytang/p-curv.pdf)).
