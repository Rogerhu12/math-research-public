# A weighted support bound for the whole residual conductor operator, including repeated substitutions

Use an actual original full nonsplit-normalizer level $p$, full Cartan inertia, the actual imaginary quadratic field $K$ with absolute discriminant $D$, and $t=2$ for quartic or $t=3$ for cubic (defect three or six) as in the [repeated substitution theorem](R2119-repeated-small-hecke-operators-at-arbitrary-actual-full-inertia-conductors.md). Write the matching conductor as

$$
     a=a_0\prod_{q\in U}q,\qquad q\nmid6pDa_0

$$
for a finite set $U$ of distinct primes, with the opposite conductor arbitrary. Use the whole marked permutation module $Y$ in residue characteristic $t$. For $(j,p)=1$ write $M(j)=\prod_{r\mid j}T_r^{v_r(j)}$ in its endomorphism ring, with $M(1)=I$.

The labels are the actual non-absent ones from [the finite-product theorem §6](R2119-excluding-arbitrarily-many-split-conductor-primes-from-one-frobenius-class-at-every-full-inertia-level.md). For each label let $\chi$ be the prime-to-$t$ part of its actual toric character, a character of $\mathrm{Pic}(\mathcal O_p)$, reduced at $t$. Put $h_{\chi,q}=0$ for inert $q$ and $h_{\chi,q}=\chi(\mathfrak q)+\chi(\mathfrak q)^{-1}$ for split $q$. Suppose that for **each** such $\chi$ there is an equality on the full module over $\overline{\mathbb F}_t$

$$
   \prod_{q\in U}(T_q-h_{\chi,q})=
       B_\chi \sum_{j\in S_\chi} b_{\chi,j} M(j),                    \tag{1}

$$
where $B_\chi$ is invertible and commutes with all the good Hecke operators, $S_\chi$ is a finite **nonempty** set of positive integers prime to $p$, and all displayed coefficients are nonzero. It suffices to take $B_\chi=I$; the optional factor permits arbitrary invertible steps. Put

$$
                 Z=a_0\max_{\chi}\sum_{j\in S_\chi} j .

$$
For every fixed $0<\epsilon<1/2$ and sufficiently large $p$, the actual comparison satisfies

$$
  \boxed{\quad D^{3/2}Z>p^{1-\epsilon};
       \qquad j(E)\notin\mathbb Z\ \Longrightarrow\
                    \sqrt D\,Z>p^{1-\epsilon}.\quad}                 \tag{2}

$$
There is no requirement on prime divisors of $D$ or the part of $p+1$ prime to $t$. Constants when $D$ varies use Siegel's bound. The compression in (1) is a hypothesis on the actual Hecke algebra, not the assertion that every conductor admits a small representation.


In particular, suppose for each added $q$ one has $T_q=T_{r(q)}$ modulo $t$ on the full lattice, where $r(q)$ is a prime different from $p$, with arbitrary repetitions. Put $L=\prod_{q\in U} r(q)$. For each label the product on the left of (1) is a polynomial with leading monomial $M(L)$ of coefficient one and remaining indices dividing $L$. Thus $Z\le a_0\sigma_1(L)$, where $\sigma_1$ is the sum of the positive divisors. With a single repeated prime $r$, $Z\le a_0 r^{|U|}r/(r-1)$; the possible $q$'s may be taken from one Frobenius class fixed independently of $K,a_0$ by the repeated substitution theorem §4, and need no matching splitting or character phases. In particular for fixed $K,a_0,r$ this excludes every product with $|U|\le(1-\epsilon)\log p/\log r$ for sufficiently large $p$, by applying (2) with $\epsilon/2$. Even different finite lists of levels may use one such class as there.

## A count between unequal conductor packets

For any $d_1,d_2$ prime to $p$ of polynomial size, with $D$ of polynomial size as well, compare the unmarked oriented CM classes of the orders $\mathcal O_{d_i}$ at $p$. Count ordered pairs carrying an isomorphism of reductions with nonparallel normalized embeddings. As in the [clean minor theorem](R2119-clean-residual-hecke-columns-at-larger-initial-conductors-and-arbitrary-final-conductors.md), the count is

$$
                         \ll p^{o(1)}D d_1d_2/p.                         \tag{3}

$$
For clarity, these conductors need have no common seed nor a ratio of primes. Set $A=Dd_1d_2$. Apply the same all-maximal-orders count from [the proof of (3) for the two ramified places](../notes/2026-12-07-the-two-ramified-cubic-places-of-the-original-bare-two-division-field.md) to the two pure axes of norms $D d_1^2,D d_2^2$. Their product has trace $-2A+jp$, $0<j<4A/p$, by the common orientation and the definite norm. For fixed trace the simultaneous rational conjugacy class is determined. The maximal-order bound costs, besides $p^{o(1)}$, the sum of $e$ over

$$
      e^2\mid\gcd(4D d_1^2,4D d_2^2,4(-2A+jp)).

$$
Thus $e^2\mid4A$ by taking the geometric mean of the first two divisibilities, and $e^2\mid4j$ since $p\nmid 4A$. For each $e$ there are $O(A/(pe^2))$ such positive $j$, without an additive constant. Summation gives (3). The optimal embeddings recover the unmarked classes up to bounded ambiguity by the same adelic parametrization and bounded automorphism groups as in the cited count. Parallel embeddings have the same orientation, so recover the same order and class. Include in (3) self-comparisons via automorphisms not preserving the embedding. Only the top packet will be required to have unambiguous marked fibers.

## The cost of the lower terms

Fix one label and temporarily write $S=S_\chi,\ L=\max S,\ C=a_0L$. In either contradiction below $D,Z$ are bounded by powers of $p$. Take probe primes $R/2<s<3R/4$ away from $6pDC$, with $R$ polynomial in $p$ and at least a fixed positive power of it. Consider

$$
                     T_s \sum_{j\in S} b_{\chi,j} M(j)F_{\chi,a_0}.

$$
By §1 of the repeated substitution theorem the top packet of this column has conductor $Cs$, with coefficient nonzero up to the unit phases of its marked classes. All other oriented terms in that column have conductor strictly smaller than $Cs$. In fact **every** term has conductor dividing $a_0js$ for some $j\in S$: each step at a prime multiplies the conductor by that prime, leaves it alone, or divides it by the prime. This divisibility holds before forgetting the embeddings, even if a packet has many internal path multiplicities.


For any given probe $s$, the sum of the **distinct possible conductors** appearing is at most

$$
                 \sum_{j\in S}\sigma_1(a_0js)\le p^{o(1)}ZR.           \tag{4}

$$
The elementary divisor bound is uniform since $a_0js\le ZR$. There is no coefficient-size cost here: one must avoid a collision even with a lower packet carrying unknown multiplicity, but it suffices to discard its support once. Also, no column for a different probe $s'$ can have conductor exactly $Cs$: the divisibility $Cs\mid a_0 j s'$ would imply $Ls\mid j$ since $(s',Ls)=1$, contrary to $j\le L$. This uses only the primality of the probes and their exclusion from $C$, not their exclusion from smaller monomials.

Collect the unmarked candidates at the top conductors of all columns. There are $\gg p^{-o(1)}\sqrt D\,C R^2/\log p$, by the order class-number formula and the prime number theorem. For each top conductor remove every candidate admitting a nonparallel comparison with **any** possible conductor in any column, including its own. By (3), (4) the deletion count is at most

$$
                      p^{o(1)} D C Z R^4/p.

$$
If $\sqrt D\,Z R^2\le p^{1-\eta}$ for fixed $\eta>0$, a proportion $1-o(1)$ survives. In fact there are $\gg R/\log p$ columns with a survivor since the candidate counts $h_{Cs}$ are comparable to $h_C R$ throughout, including the bounded unit index at $C=1$. Each surviving target has only sign automorphisms, since the preserving ones lie in $\mathcal O_{Cs}^\times$ and $Cs>1$. The two free torsors of size $p+1$ of the clean minor theorem give exactly one marked term at a chosen refinement, with unit coefficient. Parallel comparisons with a different column or lower packet were excluded by conductor divisibility. This gives a diagonal minor of the asserted size modulo $t$, independently for each required character.

## Return to the genuine comparison

The new-prime distribution relation identifies $F_{\chi,a}$ with the left side of (1) applied to $F_{\chi,a_0}$, up to a unit. Since $B_\chi$ commutes with all probes and is invertible, the same rank holds on $T_s F_{\chi,a}$. This is the reduction of the actual toric column system of conductor $pa$. Lifting the minor supplies $\gg R/\log p$ distinct central nonvanishings per required label by the marked transfer in the finite-product theorem §§3,6. The probes are allowed to differ across labels: only the number and the original characters of the surviving systems enter the pole and height arguments.

If $\sqrt D\,Z\le p^{1-\epsilon}$, take $R=p^{\epsilon/4}$, giving $\eta=\epsilon/2$. The common-cusp inversion of that theorem for the physical labels forces integrality. If $D^{3/2} Z\le p^{1-\epsilon}$, take $R=p^{\epsilon/4}\sqrt D$, with the same $\eta$. This gives both integrality and the rank bound used in the last part of the clean minor theorem. Its short correspondence has log norm $O(p\log^2 p/R)$, smaller in order than $p/(\sqrt D\log^2(2p))$ for the actual integral point; its two polynomial-size reflection annihilators are available since $D\le p^2$. The first Fourier coefficient and period contradiction there exclude the point. This proves (2), with no restrictions on the number of invertible steps and no claim of unrestricted compression.
