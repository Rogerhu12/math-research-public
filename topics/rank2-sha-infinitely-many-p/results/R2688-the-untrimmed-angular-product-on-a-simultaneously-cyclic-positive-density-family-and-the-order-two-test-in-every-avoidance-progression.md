# R2688 — The untrimmed angular product on a simultaneously cyclic positive-density family and the order-two test in every avoidance progression

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-untrimmed-angular-product-on-a-simultaneously-cyclic-positive-density-family-and-the-order-two-test-in-every-avoidance-progression.md)。以下保留全部证明正文。

# The untrimmed angular product on a simultaneously cyclic positive-density family and the order-two test in every avoidance progression

Let $A:y^2=x^3+225$, $C:y^2=x^3+25$, and $K=\mathbf Q(\sqrt{-3})$. Use the single multiplicative angular residue $M(q)\in D_q=\mathbf F_q^\times/\mu_3$ constructed from the fixed cubic Brandt table in [the first angular coefficient theorem](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md). Take a fixed finite set $S_0$ containing $2,3,5$, the old bad primes, and all the exceptional study primes in that theorem. For a good rational prime $q$ split in $K$, call its two reductions simultaneously cyclic away from $S_0$ if both $A(\mathbf F_q)$ and $C(\mathbf F_q)$ have cyclic $\ell$-primary subgroup for every $\ell\notin S_0$.

**Theorem.** For every sufficiently large $p\notin S_0$ with finite usual $\Sha(A/\mathbf Q)[p^\infty]$, put $t_p=\log_p|\Sha(A/\mathbf Q)[p^\infty]|$. For every integer $h>t_p$ there is a positive-density set of split $q$ with both reductions simultaneously cyclic away from $S_0$ and
$$
 e=v_p(q-1)\ge h,\qquad v_p(\operatorname{ord}M(q))=e-t_p/2.                 \tag{1}
$$
More generally, impose any fixed congruence on $q$ in a cyclotomic field compatible with splitting in $K$. The same assertion holds for the successful $p$ sufficiently large in terms of that congruence, provided it forces no failure of cyclicity at its prime divisors outside $S_0$. It suffices for the latter condition to require $q\not\equiv1\bmod\ell$ at every such divisor.

For any finite set $S$ of primes $\ge5$ containing those in $S_0$ of this size, impose
$$
           q\equiv7\bmod36,\qquad q\equiv2\bmod\ell\quad(\ell\in S).          \tag{2}
$$
Then the original infinitude for $A$ is equivalent to the following assertion about the fixed table alone. **For every such $S$ there exists a good split $q$ satisfying (2), with both reductions simultaneously cyclic away from $S_0$, for which $M(q)^2\ne1$.** One may equivalently require positive density of such $q$ for each $S$. No primary projection is taken on the element tested in (2).

## A simultaneous CM cyclicity sieve with a finite governing field

Write $T_\ell=(\mathcal O_K/\ell)^\times$ for $\ell\notin S_0$. At a split $q\ne\ell$, the CM ideal character gives a Frobenius element $f_A\in T_\ell$ and $f_C=d f_A$, where $d$ comes from a fixed cubic character on $K$. The norm of either element is $q\bmod\ell$. Thus
$$
   \ell\mid q-1,\quad \ell\mid\#D(\mathbf F_q)
    \quad\Longleftrightarrow\quad f_D=1
    \quad\Longleftrightarrow\quad D[\ell]\subset D(\mathbf F_q)
                      \qquad(D=A,C).                                       \tag{3}
$$
Indeed in the split algebra a fixed eigenvector and determinant one force both coordinates to be one. In the inert field a multiplier with a nonzero fixed vector equals one. The last event in (3) is precisely failure of cyclicity at $\ell$. The characteristic-$q$ group of rational points has cyclic $q$-primary part. After fixing $d$, there are $k_d=1+\mathbf 1_{d\ne1}$ forbidden elements in $T_\ell$.

Take any finite Galois governing extension $U/K$ containing the cubic twist field and a fixed finite conjugacy condition on it. At every $\ell\notin S_0$ unramified in $U$, the full $T_\ell$ is independent of $U$ and of the other prime coordinates. In fact local units at the place or places over $\ell$ map onto $T_\ell$ by the CM character, up to the inverse Artin convention. The finite old character is trivial there. Those inertia groups act trivially on $U$ and the other division fields. This proves the direct product assertion for every finite list. Fix a Frobenius on $U$ and allowed coordinates at its finitely many ramified primes outside $S_0$. Provided these finite conditions are compatible, the remaining relative density is
$$
 \prod_{\ell\notin S_0,\ \ell\ {\rm unramified\ in}\ U}
                 (1-k_d/|T_\ell|)>0,                                      \tag{4}
$$
with any further finitely prescribed coordinates taken out of the product. Here and below a finite condition on an element of a Galois group means the union of the relevant conjugates under the desired base field.

For the passage from finite sets to (4), the upper density of the union of the events (3) for $\ell>Y$ tends to zero. Here is the CM tail calculation. For $Y<\ell\le(\log X)^2$, the condition on the CM Frobenius is a bounded number of residue classes of prime generators modulo the fixed old modulus times $\ell\mathcal O_K$. The prime ideal Siegel–Walfisz theorem for the fixed imaginary quadratic field (equivalently the degree-one Hecke case of the [ray-class prime estimate](https://www-math.nsysu.edu.tw/~pjwong/stuff/automorphic-Siegel-Walfisz.pdf), with the usual fixed-field Siegel bound) gives an upper bound
$$
 \ll_K {\rm Li}(X)\sum_{\ell>Y}(\ell-1)^{-2}
        + O_A\big(X(\log X)^{-A}\big)
$$
for arbitrary fixed $A$, after absorbing the number of moduli. The bounded-class claim follows also by fixing the residue of a generator at the old modulus and using $\psi_D((u))=\epsilon_D(u)u$ with $\epsilon_D$ of order dividing six. For larger $\ell$ such a Frobenius has the form $1+\ell z$ up to one of finitely many units, with complex modulus at most $\sqrt X$. Unless $z=0$, which cannot give prime norm, $\ell\le\sqrt X+1$. An elementary planar lattice bound gives
$$
 \sum_{(\log X)^2<\ell\le\sqrt X+1}
           O(X/\ell^2+\sqrt X/\ell+1)=o(X/\log X).
$$
These estimates are unconditional and are needed only in the unrestricted set of primes. They therefore bound the absolute upper density of the excluded tail inside any fixed Chebotarev condition. Taking $Y$ to infinity gives (4) and its natural density. This is the usual CM cyclicity sieve applied to two actual curves. For the unconditional CM cyclicity theorem and a quadratic prime-generator sieve proof see [Cojocaru, *Cyclicity of CM elliptic curves modulo $p$*](https://www.alinacarmencojocaru.com/cojocaru-TAMS-2003.pdf). Degree-two prime ideals of $K$ have zero prime density. Passing from degree-one ideals to rational split primes takes the union with the conjugate prescriptions and preserves positivity.

## Preserving the prescribed true angular order

The [governing construction for the two tame directions](../notes/2026-12-10-one-split-prime-attaining-the-full-selmer-order-in-both-tame-directions.md), with [the split study coefficient](../notes/2026-12-10-the-ordinary-coefficient-primes-and-the-simultaneous-horizontal-readings.md), and [the exact second moment](../notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md) prescribe a Frobenius on a finite field $F/K$ for depth $h$. This Frobenius acts by $-1$ on $A[p]$ and fixes $\mu_{p^h}$. Its entire extension over $K(A[p])$ has $p$-power group. Indeed the depth extension adds $p$-power roots of unity and Kummer radicals. The residual point cocycles become additive homomorphisms after fixing $A[p]$. Their governing primitives have coboundaries bilinear in these additive coordinates and, over the kernel of the coordinates, are themselves additive. Taking the joint finite quotient of these coordinates and primitives therefore adds successive elementary abelian $p$-groups. These arguments apply also to the ordinary split CM lines.

Let $U_0=K(A[p],d)$, where adjoining $d$ denotes adjoining the fixed twist field, and set $U=F U_0$. Choose an extension of the required Frobenius to $U$. At $p$ both curves are already regular because $-1$ and $-d$ differ from one. We verify compatibility at every other ramified prime $\ell\notin S_0$. For a finite list $T$ of such primes, the product $\prod_{\ell\in T} T_\ell$ is available over $U_0$ by the inertia argument just given: $U_0$ is unramified at these $\ell$. In the compositum intersected with $U$ over $U_0$, its quotient is a $p$-group. Thus each order-two scalar $-1$ supported at a single $\ell$ restricts trivially to the intersection. From any simultaneous lift of the chosen Frobenius we may independently multiply each coordinate by this scalar while preserving its restriction to $U$. The two forbidden values $1,d^{-1}$ are in $\mu_3$ and at most one of $x,-x$ is forbidden. This gives compatible good choices at all the ramified primes in $T$ at once. Now (4) applies to the rest. The first angular coefficient theorem gives (1) on the resulting set of primes.

For a fixed congruence with modulus $m$, take $p\nmid m$ large enough not to divide the degrees of the fixed cyclotomic and twist fields. The field $K(A[p])/K$ has its full Cartan generated by inertia at the places above $p$: this again follows from the CM character on local units at a good prime. Hence its intersection with $K(\mu_m)$ is $K$. Since $F/K(A[p])$ is a $p$-extension, prescribing the desired congruence on $K(\mu_m)$ is compatible with the prescribed element on $F$. Adjoin the twist field afterwards, using any compatible lift. For primes dividing $m$ where the congruence demands $q\not\equiv1\bmod\ell$, (3) already holds in its cyclic alternative. More generally the same argument applies when the congruence, together with the old twist field, permits simultaneous cyclic choices at all its prime divisors: append those finite division coordinates before choosing $p$, and take $p$ larger than the degree of their compositum. For the remaining ramified primes use the order-two adjustment over the enlarged base. The product in (4) is still positive.

Finally $q\equiv7\bmod36$ makes the two-primary part of $|D_q|=(q-1)/3$ equal to two and its three-primary part equal to one. Condition (2) removes all primes in $S$. Every other odd prime dividing $|D_q|$ is regular for both curves on the family just constructed. If there are only finitely many successful study primes, enlarge $S$ to include all of them of size at least five. The first angular coefficient theorem now implies $M(q)^2=1$ throughout (2) on this family. If there are infinitely many successful study primes, given $S$ choose one $p$ outside $S$ large enough for the congruence argument and choose $h>t_p$. Formula (1) gives a positive-density set with $p\mid\operatorname{ord}M(q)$ and hence $M(q)^2\ne1$. The outstanding arithmetic input is to force that elementary inequality in every avoidance progression independently of a prior successful prime.
