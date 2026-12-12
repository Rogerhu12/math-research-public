# R2406 — The height cost of complete splitting at every study prime for one point on a mixed Selmer covering

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-height-cost-of-complete-splitting-at-every-study-prime-for-one-point-on-a-mixed-selmer-covering.md)。以下保留全部证明正文。

# The height cost of complete splitting at every study prime for one point on a mixed Selmer covering

Fix $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Let $n$ be any product of powers of sufficiently large good split primes, $S=\{p:p\mid n\}$, and $t=|S|$. Write
$$
 N_p=\#E(\mathbf F_p),\qquad
 W(S)=\sum_{p\in S}\frac{\log p}{N_p(1-1/p)},\qquad
 U(d,t)=\frac{(1+t)\log(2d)}d .
$$
For any of the three actual coverings and degree choices in [the simultaneous residue degree theorem](../notes/2026-12-12-the-optimal-simultaneous-unramified-local-degree-of-one-small-point-representing-classes-at-many-study-primes.md), let $a=\deg\pi$, where $\pi:C\to E$ is the isogeny covering for a prescribed usual class. Thus for the full rational $[n]$-class one has $a=n^2$ and may choose $d=n$ or $n^2$. For the single CM slot over $K$ one has $a=d=n$. The intrinsic height of $P\in C(\bar k)$ is $H(P)=\widehat h(\pi P)/a$.

Let $h_{\rm split}(C,d)$ be the infimum of $H(P)$ for points of exact degree $d$ with $k(P)=k(Q)$, $Q=\pi P$ nontorsion, normal group $S_d$, and complete splitting at **all** places of $k$ above **every** $p\in S$. Then
$$
 \frac12 W(S)-O_E(U(d,t))\ \le\ h_{\rm split}(C,d)\
                      \le\ W(S)+O_E(U(d,t)).                      \tag{1}
$$
The lower bound holds for any degree-$d$ point on the actual covering whose field splits completely at all these places. No group assumption is needed for it. The upper bound is realized as an upper estimate for a single point with all the stated properties simultaneously; its image $Q$ represents the prescribed class over its own field $D=k(Q)$. For this point there is also a discriminant estimate
$$
                  \log\operatorname{rd}(D)
                    \ \le\ dH(P)+O_E((1+t)\log(2d)).                \tag{2}
$$
The coefficient of the height in (2) uses the actual local index arising from complete splitting.

The error in (1) tends to zero as $d$ tends to infinity, uniformly in the number and multiplicities of the study primes since $t\le\log_2 d$. The Hasse estimate shows that divergence of $W(S)$ along exhaustive finite subsets of a set of primes is equivalent to divergence of $\sum\log p/p$ on that set. In particular, for all sufficiently large split primes up to $X$ the necessary height is at least $\tfrac14\log X-O_E(1)$ and a single point exists with height at most $\tfrac12\log X+O_E(1)$. Here the prime number theorem in the fixed progression for split primes gives $W(S)=\tfrac12\log X+O_E(1)$. On the other hand, for any infinite sparse set with convergent sum, the corresponding points for all finite mixed products have bounded intrinsic height even with complete splitting at each prime of the product. The statements hold for every choice of the primary classes, whether old or of positive Weil–Châtelet order. They concern the local splitting of these finite point fields at the primes of the same level.

## Lower bound with the quadratic height identity

Choose an origin above $O$ on $C_{\bar k}$ and let $Z=\{X_1,\ldots,X_d\}$ be the coordinates in $E$ of the conjugates of $P$. Each has height $H(P)$. Their difference multiset is $k$-stable by the common-translation calculation in [the cubic inertia theorem](../notes/2026-12-12-sharp-cubic-inertia-at-five-for-small-point-fields-on-the-actual-selmer-coverings.md). In the proof of Baker and Petsche's height-discrepancy inequality one can use the exact quadratic identity
$$
 \frac1{d^2}\sum_{i,j}\widehat h(X_i-X_j)
     =2H(P)-\frac2{d^2}\widehat h\Big(\sum_i X_i\Big)\le2H(P).
$$
Combining this with their inequality between the total height of the differences and the global discrepancy gives
$$
 \sum_v\omega_v D_v(Z)\le 2H(P)+
                           \frac{\tfrac12\log d+16/5}{d}.
$$
Here the place weights may be taken in a common good Galois field, and the nonarchimedean local discrepancy at the marked primes only depends on the multiset of differences. Thus all places over a fixed $v$ give identical values. The sum of the weights of the original places above a marked rational prime is one.

[M. Baker and C. Petsche, *Global discrepancy and small points on elliptic curves*, proof of Theorem 8, equations (33)–(36).](https://arxiv.org/pdf/math/0507228)

At any such place use a local origin, so that complete splitting puts all $d$ points in $E(\mathbf Q_p)$. The order of the reduction modulo $p^{h+1}$ is $N_pp^h$. Counting off-diagonal pairs which agree at that level and summing formal intersection valuations gives
$$
           D_v(Z)\ge \log p\sum_{h\ge0}
                       \left(\frac1{N_pp^h}-\frac1d\right)_+.
$$
The difference between the full geometric sum $1/(N_p(1-1/p))$ and the sum on the right without $\log p$ is at most $(3+\log_p^+(d/N_p))/d$. Indeed the number of positive terms is at most $1+\log_p^+(d/N_p)$ and the geometric tail is at most $2/d$. This estimate also holds when the truncated sum is empty. Summing uses $\sum_{p\mid n}\log p\le\log d$ and $\sum_{p\mid n}\log^+(d/N_p)\le t\log d$, proving the lower bound of (1).

## A completely split local divisor in each required line class

Fix one marked place, identify its smooth local torsor with $E$ using a rational point, and let $A\in E(\mathbf Q_p)$ be the sum prescribed by its degree-$d$ line class. Put $N=N_p$. First assign $d$ residual points with multiplicities in $E(\mathbf F_p)$, distributing their multiplicities as evenly as possible. If the sum is not the reduction of $A$, move one copy of an occupied residue $b$ to $b+\delta$ with $\delta$ the deficit. The largest multiplicity is at most $d/N+2$. We also need at least one positive multiplicity prime to $p$. If every multiplicity is divisible by $p$, choose an occupied $b$, remove two of its copies, and add one copy at each of $b+c,b-c$ for an element $c$ of order greater than two. Such an element exists for all large marked primes since the group has order at least $(\sqrt p-1)^2$ and its geometric two-torsion has order four. This change preserves the sum and the total degree, produces two multiplicities prime to $p$, and leaves
$$
                            m_b\le d/N+3                               \tag{3}
$$
at every residue.

For a tube of positive multiplicity $m$, choose a lift $V\in E(\mathbf Q_p)$ and take points $V+T_i$, $0\le i<m$, where $\log_E(T_i)=pi$ in the formal group in an integral unit differential coordinate. The formal logarithm identifies $E_1(\mathbf Q_p)$ with $p\mathbf Z_p$ isometrically for $p>3$. The new points are distinct. The deficit between $A$ and their total sum is formal. In a tube with multiplicity prime to $p$, translate all its points by the same formal point whose multiple by this multiplicity equals the deficit. This realizes **exactly** the prescribed line class. It preserves every pair contact, within and across the tubes. After the indicated local identification there is thus a rational section of the actual local line with these exact zeros. Normalize it to be integral with minimum vertical valuation zero.

Let $L_i$ denote the sum of the formal contact orders of the $i$th root with all the other geometric roots, and $b_i$ the largest such contact or zero if its tube has only one member. Across tubes the contact is zero. The other points in its tube give contact $1+v_p(i-i')$. For every $h\ge1$ the number of other indices congruent to $i$ modulo $p^h$ is at most $\lfloor(m-1)/p^h\rfloor$. Hence
$$
                   L_i\le\frac{m}{1-1/p},\qquad
                   b_i\le 1+\log_p(\max(1,m)).                        \tag{4}
$$
Moreover the mean contact of the actual $d$ roots has the lower bound
$$
   d^{-1}\sum_i L_i \ge \frac d{N(1-1/p)}
                         -3-\log_p^+(d/N),                             \tag{5}
$$
by the same residue-counting argument as in the lower bound.

## Precision, globalization and the field different

The splitting prescription can use any integer $c_p\ge\max_i(L_i+b_i+2)$. To verify this, center an integral smooth parameter at one of the roots and substitute $z=p^{b_i+1}u$. In the local frame the primitive section is a unit times the product of the linear factors from the roots in this tube. Dividing its power series in $u$ by $p^{L_i+b_i+1}$ gives reduction a nonzero scalar times $u$. Every perturbation of the section by $p^{c_p}$ times an integral section still gives such a reduction, hence a unique root in that ball by Hensel's lemma. These balls are disjoint and the $d$ roots account for the whole divisor. The exact pair contacts, and therefore (5), persist. This estimate uses the largest individual contact in addition to the total derivative valuation, which avoids doubling the main term in the required precision.

At both places above the same marked prime the same integer $c_p$ can be used. Equations (3)–(4) allow
$$
                 c_p\le\frac{d}{N_p(1-1/p)}+
                                 O(1+\log_p(2d)).                      \tag{6}
$$
At the study primes the original global section lattice is the full smooth-model lattice after the fixed finite exclusions described in the simultaneous residue degree theorem. Impose the local sections just constructed modulo $p^{c_p}$ at all marked places. Add the fixed three auxiliary conditions forcing $S_d$, irreducibility and distinct images. The lattice covering-radius bound from [the symmetric point field theorem](../notes/2026-12-12-full-symmetric-point-fields-of-prescribed-degree-and-polynomial-root-discriminant-for-every-usual-selmer-lift.md) gives one section $s$ with
$$
          \log\max_\sigma\|s\|_{2,\sigma}\le
                dW(S)+O_E((1+t)\log(2d)).                            \tag{7}
$$
Indeed the modulus is a fixed integer times $\prod_{p\in S}p^{c_p}$, and the extra archimedean factor is $O_E(d^{3/4})$. For the irreducible divisor of this section the arithmetic intersection inequality is $dH(P)\le\log\max_\sigma\|s\|_{2,\sigma}$ in every one of the three degree choices. This proves the upper bound, with nontorsion and the other point-field assertions provided by the fixed auxiliary conditions.

For (2), over the fixed everywhere-good field $k'$ the derivative at a zero is an integral vector of the line $\mathcal L\otimes\Omega^1$, whose normalized degree is $dH(P)+O_E(1)$. Its archimedean log norm is at most $\log\max_\sigma\|s\|_{2,\sigma}+\log d+O_E(1)$. Thus the normalized finite vanishing of this derivative is bounded above by the sum of those quantities. Away from $S$ the different of the point field over $k'$ divides this finite vanishing by the local derivative argument of the symmetric point field theorem. At each place above $S$ the field different vanishes, whereas the derivative has valuation precisely the retained sum of contacts $L_i$. The marking uses a primitive section at these places. Averaging over all geometric roots gives (5). One may work in $Dk'$: for large $d$ the subgroup of $S_d$ over the fixed Galois field $k'$ contains $A_d$, hence is transitive on the $d$ roots. Subtracting the weighted local contribution at the marked primes removes at least $dW(S)-O_E((1+t)\log(2d))$ from the derivative estimate. Use (7), the fixed root discriminant of $k'$, and monotonicity of absolute root discriminant under extension to obtain (2).

In particular the growth forced by complete splitting for a dense set of marked primes is real and is uniform over input classes. The upper estimate realizes essentially the same cost for every locally soluble lift. An implication from a nonzero usual divisible class to a smaller intrinsic height under these splitting conditions would require additional global arithmetic information.