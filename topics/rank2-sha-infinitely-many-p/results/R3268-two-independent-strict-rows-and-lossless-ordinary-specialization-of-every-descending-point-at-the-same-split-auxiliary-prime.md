# R3268 — Two independent strict rows and lossless ordinary specialization of every descending point at the same split auxiliary prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-two-independent-strict-rows-and-lossless-ordinary-specialization-of-every-descending-point-at-the-same-split-auxiliary-prime.md)。以下保留全部证明正文。

# Two independent strict rows and lossless ordinary specialization of every descending point at the same split auxiliary prime

Let $A=E_{225}$, $K=\mathbf Q(\sqrt{-3})$, let $P_1,P_2$ be a fixed rational Mordell–Weil basis up to fixed index, and retain the original fixed quaternionic map, the strong ordinary study prime $p$ and marks through $N=p^h$. Write $Y_b$ for the original inverse-weight point, $1\le b\le h$. In point identities choose integral lifts of the weights with total zero, for example the odd representatives in $[-(p^b-1)/2,(p^b-1)/2]$ of the nonzero unit weights. They give the originally specified angular numerator modulo $p^b$. Fix also a seventh-reading inert $q$ through that depth.

Given any two rows forming a matrix in $\operatorname{GL}_2(\mathbf Z/N)$, there are infinitely many single auxiliary rational primes $\ell$ split in $K$, with the following simultaneous conclusions.

1. The connected study-coefficient Kummer readings of $P_1,P_2$ at the **two** $K$-places over $\ell$, in suitable conjugate frames, are precisely the two given rows. The original projective study fields through depth $h$ split at both places. Thus every primitive coefficient line in $(\mathbf Z/N)^2$, including the actual original strict relation, has a unit reading at one of them. If the primitive vector is specified beforehand, one can arrange that its two readings are $1,0$.
2. For the full descending conductor-$\ell^n$ orbit with the old and study marks, write $Z_{n,b}(x)$ for the original angular point on a branch. At either $\ell$-place **each individual branch** specializes to the same point as $Y_b$, including the original graph weighting. Consequently its finite local Kummer value modulo $p^b$ there is the image of that of $Y_b$, with no division by the auxiliary degree.
3. The full integral sum $S_{n,b}$ over these $(\ell-1)\ell^{n-1}$ branches has the exact form $s_nY_b$. With $s_0=1$, its normalized multiplier satisfies
$$
                \frac{s_n}{(\ell-1)\ell^{n-1}}\in1+N\mathbf Z_p
                         \qquad(n\ge1).                                      \tag{1}
$$
The arithmetic average therefore acts as the identity modulo $p^b$ on the old point despite $v_p(\ell-1)=h$. This is an identity of scalars on the specified global point modulo torsion or in the $p$-adic point module. Extraction from a bare unnormalized sum loses $h$ digits.
4. At the independently fixed supersingular $q$, on the same $\ell$-tower, all the simultaneous complete tame group-ring units and high pure wild character readings of [the simultaneous reduction theorem](../notes/2026-12-13-simultaneous-full-tame-group-ring-units-and-unbounded-pure-wild-spectrum-on-one-actual-auxiliary-heegner-tower.md) still hold. In particular a single point orbit can have primitive complete auxiliary tame readings at $q$ and, simultaneously, the reductions in assertion 2 at both $\ell$-places. The original angular coefficient multiplying the strict relation can still be zero.

## The two rational-point rows

Write $\lambda,\bar\lambda$ for the two $K$-places over $\ell$, and $\mathfrak p,\bar{\mathfrak p}$ for the two factors of the study coefficient ring. At $\lambda$ require the CM Frobenius $\beta$ to have components
$$
                       (1+N,1)\pmod {p^{h+1}}.                                \tag{2}
$$
This implies $N\mid(\beta-1)$ in both factors, $v_p(\ell-1)=h$ since $\ell=\beta\bar\beta$, and trivial projective study action at both places. The finite CM character is fixed to be trivial by imposing the old ray condition on $\beta$. The fixed old marks can all be made to split at the same time.

For the two independent rational points the full translation group at depth $h$ over the torsion field has components $(A[\mathfrak p^h])^2$ and $(A[\bar{\mathfrak p}^h])^2$ independently. The [joint Kummer proof](../notes/2026-12-13-six-actual-returns-at-one-split-prime-whose-complete-descending-trace-is-a-fixed-unit-times-the-original-moment-and-whose-frobenius-tests-the-strict-line.md) applies outside a fixed finite set of $p$: the two rational points are independent in both CM factors, residual CM characters are distinct, and a nontrivial scalar separates the translations from abelian base changes. Concretely, after the multiquadratic field $T/K$ of the simultaneous reduction construction, the square of a lift of the scalar $2$ acts by $4$, so its commutators still contain every translation. Abelian ray constraints over $T$ containing $T(A[N])$ consequently leave both rows free. Since (2) acts trivially on $A[N]$, its local unramified Kummer value is the translation itself. At $\bar\lambda$, conjugation fixes each rational $P_i$ and transports the $\bar{\mathfrak p}$ coordinate at $\lambda$ to the $\mathfrak p$ coordinate. Use the transported generator and Frobenius convention for this second row. Prescribe the two translations at $\lambda$ accordingly and mark a prime in the compositum to fix the representatives.

For the simultaneous $q$ assertion use precisely the two other split quadratic subfields of $T$ from the cited result. Over $p$ the eight components realize three arbitrary pairs of units with the same total product $d$. For pairs $(a_i,b_i)$ satisfying $a_ib_i=d$ put $b_i$ at each singleton bit and $d/(b_1b_2b_3)$ at the empty bit, with all the other bits $1$. At modulus $p^{h+1}$ take $d=1+N$. In the zero-return quadratic field take both components $\sqrt d\equiv1\bmod N$ (the unique square root near $1$); in the other field multiply a good split norm-one pair by $\sqrt d$. The good projective ratio survives, and the bad ratio remains scalar. Combine with the old ray and the two Kummer rows. Chebotarev for the finite compositum over $T$ gives degree-one primes, hence the required rational $\ell$. The six-return function, norm components and simultaneous Cornut–Vatsal argument at $q$ depend on the two prescribed ratios and the determinant congruence modulo $N$, all of which are retained. This proves assertion 4.

## Ordinary specialization without a trace denominator

At either $\ell$-place the CM source has good ordinary reduction; primes dividing the fixed quaternionic discriminant or level are excluded. In the two-dimensional Morita factor of its $\ell$-divisible group the CM idempotents give a height-one connected factor and a height-one étale factor. The roles swap at the conjugate place. A pure descending cyclic subgroup of conductor $\ell^n$ from the maximal-order source is the line generated by a vector whose coordinates in these two eigenlines are both units modulo $\ell$. This is the split-torus parametrization by $(\mathbf Z/\ell^n)^\times$.

Over a finite valuation ring where the points and generators are defined, projection of the cyclic generator to the étale factor has exact order $\ell^n$ after reduction. Thus its $\ell^n$ multiples have distinct specializations, and the special fiber of the finite flat closure of its kernel is precisely the unique étale cyclic subgroup of order $\ell^n$ over the algebraic residue field. Equivalently, the reduced cyclic kernel equals that of the pure horizontal arrow in the étale direction. Quotient formation by the integral kernel commutes with this good specialization, including the inherited prime-to-$\ell$ markings. These statements can also be seen on generators after extending the valuation ring: the sections have disjoint reductions, hence the finite flat closure is their disjoint union. Applying the Morita equivalence returns the asserted quaternionic isogeny. The same argument holds after following any of the prime-to-$\ell$ study arrows and the fixed old translations.

On the original CM source the relevant horizontal arrow is the one given by $\beta^n$ or $\bar\beta^n$. Its action is trivial on all retained old and study flags because both local study scalars are $1$ modulo $N$ and the old ray was fixed. Therefore after applying the same fixed old map and taking the same integral weighted sum, the specialized points agree individually. At $\ell\ne p$ good reduction induces the identification with the reduced group modulo $p^b$, since multiplication by $p$ is invertible on the kernel of reduction. This proves the local assertion even before taking a trace.

## The arithmetic average

At auxiliary depth one the complete Hecke sum equals $a_\ell(A)Y_b$ and the two horizontal contributions each equal $Y_b$. The total-zero integral lift removes the fixed additive parametrization constants. Thus $s_1=a_\ell(A)-2$ exactly. If $\alpha,\alpha'$ denote the two $p$-adic Frobenius scalars, $\alpha+\alpha'=a_\ell(A)$ and $\alpha\alpha'=\ell$, giving
$$
 \frac{a_\ell(A)-2}{\ell-1}
       =1-\frac{(\alpha-1)(\alpha'-1)}{\ell-1}
       \equiv1\pmod N.                                                         \tag{3}
$$
Here both numerator factors of the correction are divisible by $N$ and the denominator has valuation $h$. At depth two the predecessor has multiplicity $\ell-1$, giving $s_2=a_\ell s_1-(\ell-1)s_0$. Afterwards each predecessor has multiplicity $\ell$, so $s_{n+1}=a_\ell s_n-\ell s_{n-1}$ for $n\ge2$. Put $u_0=1$ and $u_n=s_n/((\ell-1)\ell^{n-1})$ for $n\ge1$. Both recursions give $\ell u_{n+1}=a_\ell u_n-u_{n-1}$ for $n\ge1$. Since $\ell\equiv1$ and $a_\ell\equiv2\bmod N$, (3) proves (1) at every depth. The unit tests on the two rational-point rows concern a primitive vector. Determining the scalar with which the genuine original angular point occupies that vector still requires an additional arithmetic input.
