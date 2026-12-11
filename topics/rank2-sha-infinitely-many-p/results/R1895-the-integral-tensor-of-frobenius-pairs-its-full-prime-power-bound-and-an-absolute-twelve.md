# R1895 — The integral tensor of Frobenius pairs, its full prime-power bound and an absolute twelve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-integral-tensor-of-frobenius-pairs-its-full-prime-power-bound-and-an-absolute-twelve.md)。以下保留全部证明正文。

# The integral tensor of Frobenius pairs, its full prime-power bound and an absolute twelve

Keep $N=24300$, $E:y^2=x^3+225$ of rank two, and the cusp-cleared modular parametrization $Y$ from [the simultaneous test](../notes/2026-12-11-bounded-orders-on-simultaneous-prime-tuples-and-exact-differences-in-ring-class-fields.md). Let $q,w$ be distinct large primes satisfying
$$
     w\equiv-1\bmod24,\quad (-w/5)=1,\qquad
     q\equiv 2\bmod3,\quad (-w/q)=-1 .
$$
We give an integral element in a cyclic group of order
$$
                    g=\gcd((q+1)/2,w+1)
$$
without choosing generators or discrete logarithms. For every sufficiently large $p$ dividing $g$, put $a=v_p(g)$ and let $t_p$ be the exponent in additive valuation notation of the **entire usual** $\Sha(E/\mathbf Q)[p^\infty]$, using zero for the trivial group and infinity for unbounded exponent. Our tensor satisfies
$$
              v_p(\operatorname{ord}\mathcal B_{wq})
                           \ \le\ \max(0,a-t_p).                   \tag{1}
$$
In particular, for such a $p$, a projection of order $p^e$ with $e>0$ bounds the exponent of the full primary by $p^{a-e}$ and implies finiteness. The exceptional set of study primes is independent of $w,q$. Bounded exponent implies finiteness because the subgroup killed by $p$ is finite. We also construct arbitrarily long clusters with **exactly $g=12n$ for every pair**, where $n$ is squarefree with least prime factor tending to infinity. Under failure of the target the whole tensor on these clusters must eventually have order dividing twelve, uniformly even in the choice of cluster length provided the least factor tends to infinity.

## Rational sources and the tensor

Choose one marking root $\rho\bmod60$ with $\rho^2\equiv-w\bmod120$. On the rational marked supersingular set of level $N$ over $\mathbf F_w$, retain those $x=(A,C)$ for which one sign $\pi_x$ of the $w$-Frobenius satisfies
$$
              (\pi_x-1)/2\in\operatorname{End}(A,C),\qquad
                           \nu(\pi_x)=\rho .                       \tag{2}
$$
Here $\nu$ is the scalar on the subgroup of order $60$. Only one sign can work. The first condition includes preservation of the cyclic marking after division by two. It ensures the maximal order of discriminant $-w$. Indeed $\pi_x$ has trace zero and square $-w$, and $(1+\sqrt{-w})/2$ generates that order. The choice of rational model affects the starting Frobenius only by a sign because the marked automorphisms are scalar signs. Equivalently use all degree-$w$ endomorphisms with trace zero and the stated conditions. Any such endomorphism factors as Frobenius followed by a marked isomorphism by supersingularity. The ramified lifting bijection used in [the rational projection](../notes/2026-12-11-the-common-squarefree-modulus-on-a-fixed-genus-and-the-rational-frobenius-projection.md) identifies (2) with precisely one complete old orbit, of size $h(-w)$. The three local roots on the marked order are fixed by $\rho$: at the odd primes they lift uniquely, and at two the choice distinguishes the two components of the maximal split order by the eigenvalue of $(1+\pi_x)/2$ modulo two.

Let
$$
       T=(\mathbf F_q[\sqrt{-w}])^\times/\mathbf F_q^\times,\qquad
       T'=T/\langle\sqrt{-w}\rangle .
$$
The latter quotient removes the element of order two. The action of $\sqrt{-w}$ by $\pi_x$ makes the $q$-lines at $x$ a $T$-torsor. The Frobenius pairs $\{U,\pi_x U\}$ are a $T'$-torsor, and neither line in a pair is rational. Choose any origin pair at each source and write $t_x(U)\in T'$ for the translation from it to the pair of $U$. Let $y_U$ denote the marked quotient. Define
$$
 \mathcal B_{wq}=\sum_{x\text{ in }(2)}
        \sum_{\{U,\pi_xU\}} t_x(U)\otimes
                    \big(Y(y_U)+Y(y_{\pi_xU})\big)
                   \quad\in T'\otimes_{\mathbf Z} E(\mathbf F_w).   \tag{3}
$$
The second entry is rational by Frobenius, and for each $x$ these entries sum to zero by the Hecke relation $a_q(E)=0$. Hence every origin disappears separately. The group is cyclic of the stated order since both factors are cyclic, as checked for the second in the rational projection. All computations in (3) are intrinsic over finite fields.

## The strict-space argument at arbitrary depth

We detail the needed extension of [the strict-space proof](../notes/2026-12-11-all-squarefree-products-of-inert-logarithms-and-one-common-strict-selmer-space.md). Let $p$ be large, $1\le b\le a$ with $b\le t_p$, $R=\mathbf Z/p^b$, $V_b=E[p^b]$, and $F=\mathbf Q(\sqrt{-w})$. The usual rational $p^b$-Selmer group contains a free $R$-module of rank three injecting after reduction into the residual group. Lift an element of order $p^b$ in $\Sha$ and use the rank-two rational subgroup. Freeness follows by projection to $\Sha$ and Kummer injectivity. Independence after reduction follows by multiplying by $p^{b-1}$ in the free submodule: this map on cohomology factors through reduction and inclusion of $E[p]$. The same argument works with any number of independent free generators. An infinite primary has elements of all these orders, since its subgroup killed by $p$ is finite.

For squarefree sets $S$ of primes inert in $F$ and the elliptic CM field with $p^b\mid l+1$ for $l\in S$, use the same full derivatives $k_S$ with $V_b$ in place of $E[p]$, old conductor one. Norm vanishing gives invariance modulo $p^b$ and the sign $(-1)^{1+|S|}$. Descent is unique since the abelian ring fields have no $E[p]$ by the uniform Cartan argument in the simultaneous test. At $p$ use surjectivity of unramified norms, at good places outside $S$ the unramified condition, and at split bad places local vanishing, now by filtration from the residual assertion. At $l\in S$ the rational finite local module is free of rank one since Frobenius has distinct roots $1,-1$ modulo $p^b$. We call a rational Selmer vector strict if its localizations vanish on $S$.

For clarity we verify the fresh-prime choice with nonprimitive cohomology classes. A nonzero class $k\in H^1(F,V_b)$ has the form of the image of a class in $H^1(F,V_j)$ with nonzero residual reduction for some $1\le j\le b$. This follows by the coefficient exact sequences and absence of invariants, descending in depth while the reduction vanishes. Its sign is preserved. Pair this primitive antecedent with a primitive rational strict vector $u$ of depth $b$ whose residue is independent over $F$ of the leading class. Opposite signs already imply that independence.

On $L=F(E[p^b],\mu_{p^{b+1}})$ their two translation homomorphisms fill $V_j\oplus V_b$. Indeed restriction is injective even residually because the finite image over $F$ contains a central scalar acting nontrivially modulo $p$ on torsion. One can take the lift of a scalar square in the CM Cartan over the compositum with $F$, using CM reciprocity at $p^b$ and the abelian cyclotomic coordinate. The residual action generates the full matrix algebra by the two Cartan characters and interchange. Residual independence gives both copies on restriction, and Nakayama gives the full assertion. Restriction of rational classes to $F$ preserves independence by odd $p$.

Take the torsion-field action at depth $b$ of complex conjugation and prescribe cyclotomic value $-1+p^b$ modulo $p^{b+1}$. For the compatibility, the kernel from the CM Cartan at depth $b+1$ to depth $b$ contains the scalar $1+p^b$, also after adjoining $F$ by odd order, whose determinant generates the cyclotomic kernel. Thus the prescription can be met. Squaring the lift and varying by translations changes the finite values independently by $1+$ or $1-$ conjugation according to sign. These surject onto the required eigenlines because two is a unit. This realizes a fresh $v$ with $p^b\parallel v+1$ detecting $k$ to its full order, while either killing $u$ or giving a unit value of $u$, by Chebotarev.

At such $v$ the finite-to-singular comparison preserves order. In the descent cocycle on an inertia generator the value up to sign is $[(v+1)/p^b]$ times Frobenius of the reduction of the previous orbit sum. The old field splits there and $E(\mathbf F_{v^2})=E[v+1]$, so on the quotient by $p^b$ this gives an isomorphism to $V_b$. This is the inertia computation of the strict-space proof with $p^b$-division in place of $p$-division. The sign of the new class is the opposite of the old one.

For even $|S|$, a primitive strict vector therefore forces $k_S=0$. Otherwise choose the detecting prime giving a unit value of the vector. In the positive lines at this new prime the nonzero singular value of $k_{S\cup\{v\}}$ pairs nontrivially with that unit by local Tate duality over $R$. Indeed the two signs are orthogonal and the positive finite and singular modules are free of rank one and perfectly dual. All other terms vanish by strictness or the finite conditions, contradicting reciprocity. For odd $|S|$, two residually independent strict vectors force vanishing: choose one independent of the leading class of a proposed nonzero $k_S$, detect that class and kill the vector. The even case then contradicts the comparison. For $S=\{q\}$ there are two such strict vectors by taking the kernel of one row on a free rank-three module. This follows by a basis change putting the row in the first coordinate, whether or not its content is a unit.

## Reading the order

The last vanishing means that the full one-logarithm point is divisible by $p^b$ over the ring field. Reduction at $w$ lies in $\mathbf F_{w^2}$ since the prime over $w$ has square principal with rational generator prime to $q$. With the cyclic generator at $q$ fixed, the full point modulo $p^b$ reduces to the logarithm of the first entry in (3) times the second, summed over all pairs, up to a common unit. This follows from the relative torus action with fixed embedding root. The possible inversion in the Artin convention is common to all sources. The order-two Frobenius element has logarithm zero modulo $p^b$, and the ignored origins vanish by the exact neighbor sum. A rational point divisible by $p^b$ over $\mathbf F_{w^2}$ is divisible over $\mathbf F_w$ by taking trace and using coprimality with two. Thus (3) maps to zero after reducing the tensor modulo $p^b$. On its cyclic $p$-part of order $p^a$ this means divisibility by $p^b$. Taking $b=\min(a,t_p)$ proves (1), with $b=0$ tautological.

## An absolute small-order alternative

Modify [the large-class-number construction](../notes/2026-12-11-simultaneous-large-class-numbers-in-an-ordered-cluster-with-a-common-rough-divisor.md) as follows. For the $k-1$ candidate slopes take
$$
              d_i=24(1+(A+i)B)
$$
with $B$ a multiple of every prime up to a fixed threshold larger than $k$ and the small-prime Weil threshold there. Choose $A$ large for any required closeness in ratio. The factors in parentheses are odd, prime to six and pairwise coprime: a common prime would divide $B$ or $i-j$, both impossible. Use the same progression for $n$ with $n\equiv3\bmod5$ so every output is $1\bmod5$. At two and three use units. At other primes dividing $B$ choose $n$ making $1-24n$ a nonzero square with $n\ne0$. At primes outside $B$ use the same Weil argument, omitting any constant factors equal to one. Indeed the nonconstant roots are distinct since all slope differences have prime factors in $B$. The remaining sieve, moment and class number arguments are unchanged. In particular $h(-w)/\sqrt w$ tends to infinity simultaneously. A common marking root is $13\bmod60$.

For any two successful primes exactly one ordering has $(-w/q)=-1$ by reciprocity. For this ordering
$$
                     \gcd((q+1)/2,w+1)=12n .
$$
If a transitive subfamily of prescribed length is desired, first take at least $2^{m-1}$ primes for length $m$ and induct on a vertex and its larger incoming or outgoing set. No ordering by size is required here.

Thus nonvanishing of $[12]\mathcal B_{wq}$ for unbounded such $n$ gives infinitely many different primes with zero entire primary. The pair sum uses every line once through its Frobenius pair. Neither a nonzero individual line nor the large class number alone proves this nonvanishing.
