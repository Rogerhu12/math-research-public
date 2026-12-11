# R1885 — Bounded orders on simultaneous prime tuples and exact differences in ring class fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-bounded-orders-on-simultaneous-prime-tuples-and-exact-differences-in-ring-class-fields.md)。以下保留全部证明正文。

# Bounded orders on simultaneous prime tuples and exact differences in ring class fields

Let $E:y^2=x^3+225$, $N=24300$, $K=\mathbf Q(\sqrt{-3})$. Use the marked Heegner parametrization with origin at a cusp, multiplied once by a fixed positive integer clearing the images of all cuspidal differences. Denote its points by $Y[b]$. In particular the Hecke trace identities have no torsion error. We give a criterion using only **bounded orders** of reductions, with neither a specified study prime nor a $p$-adic logarithm as input.

## The simultaneous test

Fix $m\ge 3$ and a finite list of imaginary quadratic fields split at $2,3,5$. There are distinct fixed positive integers $d_1,\dots,d_m$ and a constant $\rho>0$ with the following property on an unbounded sequence of dyadic intervals. For $\gg X/(\log X)^k$ squarefree $n\asymp X$, where $k$ is fixed, every prime factor of $n$ exceeds or equals $X^\rho$ and
$$
                     q_i=d_i n-1
$$
are all primes, inert in $K$ and every listed field. The $d_i$ may all be required to be divisible by any given fixed integer, and their largest to smallest ratio may be required to be below $1+\epsilon$ for any fixed $\epsilon>0$.

Take any such large $n$. Allow **any** imaginary quadratic $F$ split at $2,3,5$, even one varying with $n$. For a subset $S$ of one or two of the $q_i$ inert in $F$, put $f=\prod_{q\in S}q$. Write $H_b$ for the ring class field of conductor $b$, $G_b=\operatorname{Gal}(H_b/F)$. Take any old conductor $c$ prime to $Nf$, any Heegner marking, and lifts of the full old class group. For a generator $\sigma_q$ of the cyclic relative inertia factor of order $q+1$ define
$$
 U=\sum_{\gamma\in G_c}\widetilde\gamma\,Y[cf],\qquad
 D_q=\sum_{j=0}^{q}j\sigma_q^j,\qquad
 Z=\left(\prod_{q\in S}D_q\right)U.
$$
For $w=q_j\notin S$ inert in $F$ and prime to $c$, at **every** place over $w$ form the ordinary finite group point
$$
                   B=[d_j](Z\bmod w)\in E(\mathbf F_{w^2}).       \tag{1}
$$
Then
$$
 \operatorname{ord}(B)\mid
      \prod_{\substack{p\mid n\\ \Sha(E/\mathbf Q)[p]=0}}p.       \tag{2}
$$
In particular nonidentity at unbounded $n$ implies the target for this fixed rank-two curve, with the entire usual primary group actually zero. Under failure of the target, eventually all raw reductions $Z\bmod w$ have order dividing the fixed $d_j$. These assertions concern complete sums. Old classes are never selected individually.

There is also a global assertion. Let $b$ be the product of those $p\mid n$ with $\Sha[p]\ne0$. There exists a unique $W\in E(H_{cf})$ with $[b]W=Z$. It has norm zero in each direction and satisfies simultaneously
$$
 (\sigma_q-1)W=\left[\frac{q+1}{b}\right]
                  \left(\prod_{r\in S-\{q\}} D_r\right)U .        \tag{3}
$$
Under failure of the target $b=n$ for all sufficiently large tuples. In particular the single-direction equation is then $(\sigma_q-1)W=[d_i]U$ for $q=q_i$, with **bounded** multiplier.

## Producing the prime tuples

Use J. Maynard, [Dense clusters of primes in subsets](https://arxiv.org/pdf/1405.2593), Theorem 3.1 and the positive-weight proof in Section 6, especially (6.2) through (6.7). Take the integers and ordinary primes, $B=1$, $\theta=1/3$, $\alpha=1$. Choose $k$ sufficiently large for at least $m+1$ primes with density parameter $1/2$. Take
$$
      t+1,\qquad W_0(A+i)(t+1)-1\quad(1\le i<k),
$$
where $A$ is a sufficiently large fixed integer and $W_0$ is divisible by $120$, all listed absolute discriminants, the prescribed integer and every prime at most $k$. These forms are primitive, distinct and admissible. For small primes use $t=0$, and for larger primes there are at most $k$ forbidden residues. The level-of-distribution hypothesis follows from Bombieri–Vinogradov for the fixed progression moduli multiplied by the running modulus, with the elementary interval counts for $t$. In detail, a reduced output class for a form of slope $a$ modulo $h$ in the input is one prime class modulo $ah$, and the expected denominator relative to the full form is $\varphi(ah)/\varphi(a)$. The fixed-modulus prime number theorem gives the required average at least $1/2$ for large $X$.

Keep the roughness condition in the cited proof. Positivity of the summand in (6.2) excludes small factors of **all** forms, with $\rho=c_0 k^{-3}/\log k$ as there. The lower bound for that sum and the pointwise bound (6.3) thus count $\gg X/(\log X)^k$ inputs satisfying both requirements. Put $n=t+1$. At most one counted prime comes from $n$ itself. Squares dividing $n$ cost at most
$$
                O(X^{1-\rho}+\sqrt X)
$$
by summing $O(X/h^2+1)$ for $X^\rho\le h\le\sqrt{2X+1}$. Choose $m$ successful slopes and pass to a fixed choice along a subsequence by finite pigeonholing. Congruence $-1$ modulo each imaginary discriminant gives inertness by the odd quadratic character. This proves the supply without requiring primality of the common factor.

## Descent at every factor of the common integer

We use the [strict-space proof](../notes/2026-12-11-all-squarefree-products-of-inert-logarithms-and-one-common-strict-selmer-space.md), explaining the extensions to all large $p$, arbitrary splitting at $p$, and unrestricted old $p$-part. For $p\mid n$ we have $p\parallel q+1$ for all the selected primes once $n$ is large. All the following lower bounds on $p$ can be made independent of $F,c$.

Over $K$ the residual image contains the CM Cartan for large $p$: the CM reciprocity description gives the full image away from the conductor by choosing generators congruent to $1$ at the conductor with arbitrary unit residue modulo $p$. Equivalently one may use the Hecke character on these principal ideals. This works also for the split Cartan. On $FK$ we retain its squares. Over $F$ there is an interchange of the two geometric eigenspaces since $F\ne K$. Thus the action is absolutely irreducible, generates the full matrix algebra, has order prime to $p$ and contains a nonidentity scalar. In particular $E(H_b)[p]=0$ for all ring class fields, by abelianity over $F$. Translations of independent classes on restriction to $F(E[p],\mu_{p^2})$ are still independent and fill the corresponding copies of $E[p]$, as in Section 2 of the strict-space proof. Indeed the extra cyclotomic kernel is central and admits no equivariant map to the module. This also allows simultaneous prescription for a positive and a negative class, by the projections $1\pm$ complex conjugation on the two square evaluations.

First use $c=1$. Away from $S$ the descended classes satisfy the finite conditions. The only modification needed at a split $p$ is that the local unramified degree can be divisible by $p$. For a good-reduction elliptic curve the norm from **any** finite unramified extension is surjective. On residue points this follows from Lang's theorem and the cyclic Herbrand quotient of a finite group module. On each successive formal quotient the norm is the surjective residue trace, and completeness lifts the solutions. Local Tate duality therefore makes restriction of the singular quotient injective. This works for the other splitting types too. The split bad places give zero local cohomology for all sufficiently large $p$ by local duality and the fixed rational local point groups.

The rest of the strict-space argument now applies verbatim at $c=1$. In particular the signed descent, the fresh inert comparison and simultaneous Frobenius choice use supersingularity at the **auxiliary** primes, with no supersingularity requirement at $p$. To recall the dimension argument, if $\Sha[p]\ne0$ then the rational Selmer space has dimension at least three by rank two. Two rows leave a nonzero strict vector, so the negative two-factor class vanishes by testing the singular value at a fresh prime against that vector. One row leaves at least two independent vectors. A nonzero positive one-factor class would be independent of one of them. A fresh prime detecting the class and killing that vector gives a nonzero two-factor class with a strict vector, a contradiction. This uses no parity assumption.

For arbitrary $c$, first trace from $cf$ to $f$ as in Section 1 of the same proof. The trace is a group ring combination of translates of $Y[f]$ by the integral Hecke distribution, including the upward and horizontal corrections. This uses only good reduction of the modular correspondence at primes of $c$ in characteristic zero and allows $p\mid c$. The cyclic relative norms at $q\in S$ vanish exactly since $a_q=0$. Hence changing the lifts changes $Z$ by a $p$-multiple, and after the outer full sum every translate from the trace gives the same class. We only need the image over $H_{cf}$, so no finite local assertion for a ramified extension at $p$ is needed at this step. We have proved $Z\in p E(H_{cf})$ for every factor of $b$.

Coprimality gives divisibility by $b$, and absence of $b$-torsion gives uniqueness, the norm assertions and (3) by applying $(\sigma_q-1)D_q=(q+1)-N_q$. Finally $w$ splits completely over $F$ in $H_{cf}$ since its ideal is generated by a rational integer prime to $cf$. Frobenius squared acts on the reduction as $-w$, so $E(\mathbf F_{w^2})=E[w+1]$. Thus $[n/b]B=[w+1](W\bmod w)=0$, proving (2). No nonvanishing of (1) for an unbounded sequence is asserted here.
