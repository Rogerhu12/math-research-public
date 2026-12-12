# A global inverse modulo smooth stresses even at many shared asymptotic directions

**Proved.** There is a whole-surface test for simultaneous linear metric correction on any finite collection of smooth two-sided immersions of one compact closed surface. It allows triple and higher common characteristics. Each oriented characteristic ray shared with any other pose must leave the set of shared rays in arbitrarily short forward time under its own Hamilton flow. One needs no prescribed order of separation. The only remaining obstruction is then a finite dimensional space of smooth stresses. This works with a freely moving common metric, including at trial positions with different induced metrics.

## Operator and test

Use the [spherical stress equations](./R940-simultaneous-asymptotic-directions-locate-the-loss-of-ellipticity-for-a-common-spherical-metric.md) and the notation of the [local bracket estimate](./R940-a-local-half-derivative-right-inverse-at-the-actual-crossing-waist-directions.md). The maps are $X_i$, the induced metrics $g_i$, and $b_i=dN_i\cdot dX_i$. The equation for vector fields, normal displacements, and a single symmetric form is
$$
       \mathcal L_{V_i}g_i+2w_i b_i-h=f_i.                     \tag{1}
$$
Choose a smooth background metric. Write $v$ for either unit vector annihilated by a nonzero covector $\xi$. On the cosphere define
$$
 p_i(x,\xi)=|\xi|b_i(v,v),\qquad
 C_i=\{p_i=0\}\cap\bigcup_{j\ne i}\{p_j=0\}.
$$
Use the displayed degree-one extension for the Hamilton field, projecting it to the cosphere by positive rescaling. Denote the resulting smooth vector field by $D_i$ and its flow by $\Phi_i^s$. Require that no interval $[0,\tau]$, $\tau>0$, of an orbit of $D_i$ be contained in $C_i$. A fixed point in $C_i$ counts as a failure. We require this for every $i$.

Then (1) admits a smooth linear solution operator on smooth data orthogonal to all smooth symmetric tensor densities satisfying
$$
      \operatorname{div}_{g_i}T_i=0,\qquad b_i:T_i=0,\qquad
                 \sum_i T_i=0.                                \tag{2}
$$
Orthogonality means $\sum_i\int T_i:f_i=0$. This space of stresses is finite dimensional. For each nonnegative integer $s$ one and the same operator satisfies
$$
  \sum_i(\|V_i\|_{H^s}+\|w_i\|_{H^{s-1}})+\|h\|_{H^{s-1}}
                   \le C_s\sum_i\|f_i\|_{H^s}.                 \tag{3}
$$

## A small multiplier on the shared set

Suppress the subscript $i$. Use the smooth nonnegative function
$$
 c=p_i^2+\prod_{j\ne i}p_j^2
$$
on the unit cosphere. Its zero set is $C_i$. For any $\delta>0$ the minimum of $\int_0^\delta c(\Phi^u z)\,du$ in $z$ is strictly positive by the orbit test and compactness. Therefore for sufficiently large finite $L$,
$$
 a(z)=-\int_0^\delta\exp\left(-L\int_0^s c(\Phi^u z)\,du\right)ds
$$
satisfies $|a|\le\delta$ and $Da\ge 1/2$ on $C_i$. Indeed the derivative is $1-\exp(-L\int_0^\delta c)+Lc(z)a(z)$. Derivatives of $a$ may increase as $\delta$ decreases. Each use below takes limits at fixed $\delta$ first.

## Compactness on the entire surface

Use a positive invertible selfadjoint elliptic operator $\Lambda$ of order one with scalar principal symbol $|\xi|$ on each bundle, for example the square root of one plus its nonnegative connection Laplacian. Replace $w_i,h$ by $\Lambda u_i,\Lambda k$ in (1) and call the resulting first order operator $A$. Set $P=A^*$ with fixed smooth $L^2$ identifications. Its zero equation is (2) by integration by parts. For the calculus used here see Michael Taylor, [*Pseudodifferential Operators*, Four Lectures at MSRI, 2008](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/msripde.pdf), Part I §§2–4, 7–8.

Suppose $T^{(n)}$ is smooth, weakly null in $L^2$ with $PT^{(n)}$ bounded there. We show strong convergence. Away from $C_i$, the $i$th component tends to zero microlocally in $L^2$. In fact, the two divergence rows of its principal symbol control the components transverse to the line spanned by $v\otimes v$. On that line the individual normal row acts by $2p_i$ and the common row sees the sum of the components with factor $-|\xi|$. If $p_i\ne0$, use the individual rows. If $p_i=0$ but all other $p_j\ne0$, recover the others first, then use the common row. Quantizing these left multipliers of order $-1$ after localization gives compact remainders and a compact map on the bounded right hand sides. A finite cover gives the assertion for any order-zero cutoff supported away from $C_i$.

Also a scalar-principal selfadjoint first order operator $Q_i$ with symbol $p_i I$ on the $i$th tensor bundle satisfies
$$
             \|Q_i T_i\|_2\le C(\|PT\|_2+\|T\|_2).
$$
Indeed at symbol level recover the transverse components multiplied by $p_i$ from the divergence rows and multiply the remaining line component by $p_i$ using the normal row after subtracting the transverse part. These operations use smooth order-zero multipliers everywhere and leave order-zero errors.

Write $u_n=T_i^{(n)}$. Quantize the preceding $a$ as a selfadjoint order-zero operator $B$ with scalar principal symbol. Then
$$
 \limsup_n\|Bu_n\|_2\le\delta\limsup_n\|u_n\|_2 .
$$
To see this, for any $\eta>0$ quantize $\sqrt{\delta^2+\eta-a^2}$ and take its square in the sense of adjoint times operator. The sum with $B^2$ differs from $(\delta^2+\eta)I$ by a compact operator. Let $\eta\downarrow0$. Similarly $i[Q_i,B]$ (here $i$ in front is the imaginary unit) has scalar principal symbol $D_i a$, by the degree-zero extension of $a$. On a neighborhood of $C_i$ it is greater than $1/3$. Localize there using a cutoff equal to one near $C_i$, and factor the localized symbol minus one quarter times the squared cutoff by a smooth square root on the support. All away terms vanish on the sequence. Thus
$$
 \tfrac14\limsup_n\|u_n\|_2^2
 \le\limsup_n (i[Q_i,B]u_n,u_n)
 \le 2\delta\sup_n\|Q_i u_n\|_2\limsup_n\|u_n\|_2 .
$$
The first order operator is independent of $\delta$. Letting $\delta$ decrease proves the desired convergence for every component.

The graph completion of smooth sections embeds compactly into $L^2$. Indeed one may approximate each element of a bounded sequence in graph norm by a smooth element with error tending to zero. If a weakly convergent subsequence were not Cauchy in $L^2$, differences along two subsequences would contradict the just proved assertion. The graph embeds injectively by distributional continuity. In particular its kernel is finite dimensional, and compactness by contradiction gives
$$
 \|U\|_2\le \epsilon\|PU\|_2+C_\epsilon\|U\|_{H^{-1}}
                                                               \tag{4}
$$
for every positive $\epsilon$, as well as $\|U\|_2\le C\|PU\|_2$ on the orthogonal complement of the kernel.

## Recovering regularity without a power gain in compactness

Solve $(PT,PU)=(f,U)$ in the graph completion perpendicular to the kernel for $f$ perpendicular to that kernel. This is coercive by the preceding estimate and the identity holds for every $U$ in the graph. We have $\|T\|_2+\|PT\|_2\le C\|f\|_2$. We also consider a kernel element with $f=0$, retaining its $L^2$ norm in the bounds.

Inductively suppose $T\in H^{s-1}$ for an integer $s\ge1$. Take $J_\tau=\Lambda^s(1+\tau\Lambda)^{-m}$ with integer $m>2s+6$ on both bundles. Treat $P$ as an off-diagonal block to interpret commutators with the two copies of $J=J_\tau$. Expansion gives
$$
 \|PJT\|_2^2=\operatorname{Re}(J f,JT)+\|[P,J]T\|_2^2-\operatorname{Re}(PT,[[P,J],J]T).
$$
The multiplier has sufficient finite smoothing for all pairings, by density. The following factor estimates avoid any assumption on the unsmoothed $H^s$ norm:
$$
 \|[P,J_\tau]T\|_2\le C_s\|J_\tau T\|_2,\qquad
 \|[[P,J_\tau],J_\tau]T\|_{H^{1-s}}\le C_s\|J_\tau T\|_2 .
$$
Indeed $J_\tau^{-1}=\sum_{l=0}^m {m\choose l}\tau^l\Lambda^{l-s}$. The single and double commutators multiplied on the right by $J_\tau^{-1}$ equal respectively $J_\tau[J_\tau^{-1},P]$ and its commutator with $J_\tau$. For each $l$, $[\Lambda^{l-s},P]$ has order $l-s$. The operators $\tau^l J_\tau$ are uniformly of order $s-l$ and their commutators with a fixed operator of order $l-s$ are uniformly of order $-1$. To justify these uniform assertions one may also avoid parameter symbol calculus: $B_\tau=(1+\tau\Lambda)^{-1}$ has norm at most one on the Sobolev scale of $\Lambda$ and $\tau B_\tau$ gains one derivative uniformly. Thus $\tau^l J_\tau=\Lambda^s(\tau B_\tau)^l B_\tau^{m-l}$. In commutations with any fixed classical $Q$ of order $d$, the identity $[B_\tau,Q]=-\tau B_\tau[\Lambda,Q]B_\tau$ gains an extra derivative relative to the product, since $[\Lambda,Q]$ has order $d$. The factor $\tau B_\tau$ also gains this extra derivative in its commutator. Apply the product rule. For the second estimate just commute $[\Lambda^{l-s},P]$ with $J_\tau$ before left multiplication by $\tau^l J_\tau$. This yields the claimed mapping orders with uniform constants.

Consequently the right side of the identity is bounded by
$$
 C_s\big(\|f\|_{H^s}\|J_\tau T\|_2+\|J_\tau T\|_2^2+
                         \|PT\|_{H^{s-1}}\|J_\tau T\|_2\big).
$$
Here the induction includes $PT\in H^{s-1}$. By (4), $\|J_\tau T\|_2\le\epsilon\|PJ_\tau T\|_2+C_{s,\epsilon}\|T\|_{H^{s-1}}$. Absorb for small fixed $\epsilon$, then use the first commutator bound to control $J_\tau PT$. Taking the limit proves the induction for both $T$ and $PT$. In particular the kernel consists of smooth stresses, so the orthogonality condition stated at the outset suffices. Returning $PT$ and applying $\Lambda$ to its normal and common components solves (1) with (3).

The local bracket condition implies immediate escape at a double ray with no other common pose, so the actual diagonal crossings at the five, nine and seventeen analytic waist germs are allowed. A global test on a given input must cover all other rays and (2). The proof uses smooth immersions on the whole surface. A piecewise spline joined only to finite order needs its own argument or a smooth replacement. The constants in (3) are for finitely many poses. The estimate does not give their growth as times coalesce.