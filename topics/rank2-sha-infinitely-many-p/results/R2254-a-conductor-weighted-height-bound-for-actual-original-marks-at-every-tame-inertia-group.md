# R2254 — A conductor-weighted height bound for actual original marks at every tame inertia group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-conductor-weighted-height-bound-for-actual-original-marks-at-every-tame-inertia-group.md)。以下保留全部证明正文。

# A conductor-weighted height bound for actual original marks at every tame inertia group

Let $E:y^2=x^3+225$, and take $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$. In the [simultaneous actual orbit](../notes/2026-12-12-one-actual-orbit-at-several-study-primes-and-the-height-carried-by-genuinely-mixed-characters.md) let $S$ be its finite set of study primes, $G=\prod_{p\in S}G_p$, $G_p=C_{p^{B_p}}^2$, $M=\prod_p p^{b_p}$ and $D/F$ its ring class subfield. Suppose the integral points $Q_1,\ldots,Q_s$ each represent original Kummer marks at precision $p^{b_p}$ for every $p\in S$. Their marks can differ between points and between primes. Let $\mathcal Q$ be any set of the good tame rational conductor primes $q$ split in $F$, inert in the CM field of $E$, and satisfying
$$
                      \gcd(M,\#E(k_w))=1\qquad(w\mid q\text{ in }D).
                                                                    \tag{1}
$$
The inertia subgroup at any place above $q$ is the same subgroup $I_q\subset G$. Indeed $D/F$ is abelian, and the two primes of $F$ are interchanged by reflection, which acts by inversion on $G$. Put $e_q=|I_q|$. For every $q$ and $j$ let $k_{qj}$ be the order of the orbit of $Q_j$ modulo elliptic torsion under $I_q$.

Give the rational point space the Néron–Tate norm squared $\widehat h$. Write $Q_{j,O}$ for the orthogonal projection of $Q_j$ to a rational character orbit $O$ of $G$, including the trivial orbit. Write $O(I_q)\ne1$ if its characters are nontrivial on $I_q$. For arbitrary nonnegative real $w_q$ one has
$$
 \sum_{j,O}\left(\sum_{\substack{q\in\mathcal Q\\O(I_q)\ne1}}w_q\right)
             \widehat h(Q_{j,O})
 \ \ge\ \frac{M^2}{2}
       \sum_{q\in\mathcal Q}w_q\sum_j(1-k_{qj}^{-1})
                       \left(\frac{\log q}{e_q}-C_E\right)_+.       \tag{2}
$$
Here $C_E$ is an absolute constant for the fixed Weierstrass model of the curve. The logarithm of the conductor prime is divided by its ramification index, independently of the absolute degree of the point field.

The independent marks force a lower bound for the factor on **each primitive inertia line**, even when the chosen conductors have widely differing sizes. Suppose that at study prime $p$ the points belong to the saturated rational span of a single $G$-orbit and their original usual images generate $(\mathbf Z/p^{b_p})^s$. For every $q$ in the $p$-conductor with $I_q$ a full cyclic line of order $p^{B_p}$ in $G_p$, one has
$$
 \sum_j(b_p-\log_p k_{qj})_+\le B_p,\qquad
 \sum_j(1-k_{qj}^{-1})
                 \ge(1-p^{-b_p})(s-B_p/b_p)_+.                    \tag{3}
$$
If the single rational orbit is trace zero, it suffices that the **finite-coefficient marks** are independent of full order, including true rational Kummer directions. The one- and two-generator Heegner constructions use trace-zero rational orbits in the fields in question. Equations (2) and (3) combine without any hypothesis that the same chosen point be moved at every conductor prime.

## All places above the conductor contribute to one absolute height

Condition (1) can be arranged simultaneously throughout the finite construction by requiring $q\equiv1\bmod p$ for every $p\in S$ at each auxiliary conductor. The current study prime already satisfies this. To impose the others, add their cyclotomic fields to the fixed splitting tests. Over $F$ these have conductor on the other good study primes, unramified in the current CM division and cyclotomic base. More explicitly every nontrivial quotient of their compositum over $F$ ramifies at a study prime in their support: the cyclotomic groups are products with the inertia factors at the distinct primes generating, and $F$ is unramified and disjoint there. The old tame study fields have conductors on disjoint supports and are also unramified at these other study primes. Thus the intended initial Frobenius with determinant one in the current division field can be taken trivial on the other cyclotomic fields and on the old fields as in the mixed-conductor construction. In the first-row and mixed-block prescriptions the Frobenius corrections are commutators or iterated commutators and do not change any cyclotomic action. The radical splitting tests at the other study places merit a compatibility check when their cyclotomic degree is divisible by the current study prime. Over $F K(\mu_{p^{B_p}})$, with $K$ the CM field, the radical group has the current nontrivial scalar conjugation character, whereas an added abelian cyclotomic factor has trivial conjugation. The same disjointness of the radical quotient used for the original mutually split tests therefore applies. This leaves the row and quadratic prescriptions unchanged.

At $q$, residue degrees $f=[k_w:\mathbf F_q]$ are odd since $q$ splits in $F$ and $[D:F]$ is odd. The Frobenius trace on $E$ at a good inert $q$ is zero. Its odd-power trace is also zero, so $\#E(k_w)=q^f+1$, prime to every $p\in S$ under the added congruences. Alternatively the inequalities apply directly to the subset where (1) is already known, requiring no extra prime prescriptions.

For any $g\in G$ and any $j$, $(g-1)Q_j\in ME(D)$ by invariance of each marked Kummer class and the coprime product identity for multiples of an abelian group. Fix an integral point $Z$ with $MZ=(g-1)Q_j$. If $g\in I_q$, reduction of the difference is zero at every $w\mid q$ because all these inertia groups coincide. Multiplication by $M$ is bijective on the reduced point group by (1), so $Z$ reduces to the origin at every such $w$. If the difference is nontorsion, so is $Z$. For the integral good model its $x$-coordinate then has valuation at most $-2$ in a uniformizer of $D_w$, by the formal parameter $-x/y$. With the absolute logarithmic height this gives
$$
             \tfrac12\,h(x(Z))\ \ge\
                \sum_{\substack{q\in\mathcal Q\\g\in I_q}}
                                     \frac{\log q}{e_q}.            \tag{4}
$$
Indeed for each indicated rational prime all places above it contribute at least $\log(q)/e_q$, after using the local weights summing to one. All terms at the remaining places are nonnegative.

There is a constant $C_E$ independent of $Z,D$ with
$\widehat h(Z)\ge\tfrac12 h(x(Z))-C_E$. This is the canonical and naive height comparison, or follows by telescoping the fixed degree-four duplication map on the $x$-line and its uniform height error. Therefore for **one** $g$ moving $Q_j$ modulo torsion we already have
$$
        \widehat h((g-1)Q_j)
          \ge M^2\left(\sum_{q:g\in I_q}\frac{\log q}{e_q}
                                           -C_E\right)_+,           \tag{5}
$$
with just one constant for the sum. Fix $q$ and average its individual term over $I_q$. The fraction moving $Q_j$ modulo torsion is $1-k_{qj}^{-1}$. The mean of $\widehat h((g-1)Q_j)/2$ is $\sum_{O(I_q)\ne1}\widehat h(Q_{j,O})$ by orthogonality. Summing with the weights proves (2). One may also use the positive Baker–Silverman height constant for a nontorsion point over $F^{\rm ab}$ to replace the individual positive part by the maximum of that constant and $\log(q)/e_q-C_E$.

## Taking only distinct translates before the cyclic quotient

Fix $p,q$ in (3) and put $H=I_q$. Write $V$ for the common rational $G$-orbit of a point $P$ containing all $Q_j$ in its saturated lattice at $p$. In the completed elliptic point lattice the torsion ambiguity in the stabilizer of $Q_j$ disappears since $E(D)[p]=0$. Let $H_j$ be that stabilizer inside $H$ and take
$$
                T_j=\sum_{g\in H/H_j}g Q_j
$$
in the completed lattice. The result is $H$-invariant and lies in $V^H$. Apply the norm of $\prod_{l\ne p}G_l$, of order a $p$-adic unit, and descend to $D_p^H$. Invariants of the completed point lattice equal the completion of the fixed points by flatness. The result lies in the saturated single rational orbit of the full norm of $P$ to that field because the rational norm projector has image exactly the fixed subspace. The transferred mark is $k_{qj}$ times the old mark up to the common prime-to-$p$ unit, by Kummer equivariance. This identity descends through the further extension to $D$ by $E(D)[p]=0$. The images at this field are representations of the indicated multiples of the original classes **over $F$**, without identifying their orders with orders after restriction.

The Galois group $G_p/H$ is cyclic of order $p^{B_p}$. The [cyclic orbit bound](../notes/2026-12-12-two-independent-original-classes-from-one-abelian-point-orbit-cost-the-product-of-their-orders.md) gives total length at most $B_p$ for any subgroup of original usual marks so represented. Indeed $H^1$ of the saturated multiplicity-free lattice is bounded in cardinality by the determinant of $\sigma-1$ on its rational trace-zero part, at most $p^{B_p}$. In the trace-zero situation the represented finite-coefficient subgroup itself injects into this $H^1$ by sending a point divided by its common coefficient precision to the invariant classes modulo the lattice. This works after the rational norm projection as well. Independence of the original marks now gives the first inequality of (3). For $t_j=\log_p k_{qj}$ one has
$$
 1-p^{-t_j}\ \ge\ (1-p^{-b_p})\min(t_j,b_p)/b_p
$$
by concavity on the interval $[0,b_p]$ and monotonicity thereafter. Summation proves (3).

For two independent original classes of unequal orders $p^{a_1},p^{a_2}$ one still has the always valid estimate
$$
        (a_1-\log_p k_{q1})_++(a_2-\log_p k_{q2})_+
                           \le 2B_p-\log_p e_q.                    \tag{6}
$$
In fact after the same reduced norm one can use the two-class determinant bound on $G_p/H$, whether or not this quotient is cyclic. If only one class survives, transfer bounds that class by the quotient degree too. The same finite-coefficient version works in the absence of the trivial rational point character. When the quotient is cyclic the stronger total-length estimate applies to any number of independent classes.

## Higher differences at several ramified primes

There is a sum over many conductor primes with only one absolute constant, supported on precisely the characters that see **all** those primes. Let $\mathcal U\subseteq\mathcal Q$ be nonempty and fix $Q=Q_j$. Suppose a character $\chi$ in the rational support of $Q$ is nontrivial on every $I_q$, $q\in\mathcal U$. Then
$
 \sum_{\substack{O: O(I_q)\ne1\\ \text{for all }q\in\mathcal U}}
             \widehat h(Q_O)\ \ge\
  \frac{M^2}{2^{|\mathcal U|}}
       \prod_{q\in\mathcal U}\left(1-\frac1{|\chi(I_q)|}\right)
         \left(\sum_{q\in\mathcal U}\frac{\log q}{e_q}-C_E\right)_+ .
                                                                    \tag{8}
$
For the proof choose $g_q\in I_q$ independently and uniformly and put
$Y=\prod_{q\in\mathcal U}(g_q-1)Q$. Already one difference is a multiple of $M$, so write $Y=MZ$ in $E(D)$. At each $q\in\mathcal U$ commute its factor to the outside. Inertia acts trivially on the reduction of the remaining integral point at every place over $q$. Thus $Y$ reduces to zero there, and (1) implies that $Z$ reduces to zero there as well. Whenever $\chi(g_q)\ne1$ for every $q$, the $\chi$-projection of $Y$ is nonzero; this event has the displayed product probability. Inequality (4) for $Z$ gives the lower bound for its height on that event using every $q\in\mathcal U$. On the other hand the expectation of $\widehat h(Y)$ is exactly $2^{|\mathcal U|}$ times the left side of (8). For each independent factor the average of $(g-1)^*(g-1)$ is $2(1-e_{I_q})$ for the positive height pairing, and all these orthogonal projectors commute. This proves (8), also for repeated inertia subgroups at distinct primes.

If a nonzero component involves many different study primes, one can choose a conductor prime in each of those supports to which the character restricts nontrivially. Indeed the ramified inertia groups generate each $G_p$, since their quotient would be unramified abelian over $F$ and $p$ is prime to the class number of $F$. Thus (8) applies also to genuinely mixed components forced by the simultaneous height inequality. Its support condition is necessary: higher differences can vanish on the entire sum of pure-coordinate spaces.

## Conductor sums and the size needed of an upper bound

For a single study prime write $p,b,B$ for its data. Let $\mathcal Q_0$ be a nonempty family of primitive inertia primes, of size $n$. Put $\bar Q_j=|G|^{-1}N_G Q_j$. Taking unit weights there and bounding each nontrivial spectral multiplicity by $n$, equations (2) and (3) give
$$
 \sum_j\widehat h(Q_j-\bar Q_j)
  \ \ge\ \frac{p^{2b}}{2n}(1-p^{-b})(s-B/b)_+
       \sum_{q\in\mathcal Q_0}
                       \left(\frac{\log q}{p^B}-C_E\right)_+.      \tag{7}
$$
The common use of primitive inertia here makes $e_q=p^B$. Arbitrary nonnegative weights and the actual appearing characters in (2) can give a sharper bound. For example a single very large primitive prime also has its own inequality with $n=1$, irrespective of the other conductors. If $s\ge2$, $B=b+O_p(1)$, and all the chosen logarithms exceed $2C_Ep^B$, (7) is at least a constant depending on $p,s$ times
$$
             \frac{p^{\,b}}{n}\log\prod_{q\in\mathcal Q_0}q
$$
for sufficiently large $b$. In the mixed case replace the numerator $p^{2b}$ in (7) by the full $M^2$ when all the points represent marks at all selected primes.

For the binary construction one can take the conductor primes that actually ramify in the residual pencil to have primitive inertia. Lift its two coefficients on each input coordinate from the residual field by integers in $[0,p-1]$; a nonzero column generates a full cyclic line in $C_{p^B}^2$. A zero column can be given the zero lift and its conductor omitted from the quotient. Tracing down its Heegner factor if it was present contributes the prime-to-$p$ scalar $-2$ by the mutually split inert-CM choice. Whenever other integral requirements call for additional nonprimitive coordinates, (7) still uses the primitive subcollection and (6) applies at the others.

A hypothetical global upper bound on the height of the **marked representatives**, of size $o_p(p^b\log(\prod_{q\in\mathcal Q_0}q)/n)$ on suitable layers, would contradict (7) for the indicated independent usual classes. Estimates only for the unmarked Heegner generator need separate control of its integral representing operators. No such upper bound across infinitely many study primes is obtained here.
