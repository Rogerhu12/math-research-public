# R2218 — Primitive mixed denominator ideals and the exact loss on return to one division slot

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-primitive-mixed-denominator-ideals-and-the-exact-loss-on-return-to-one-division-slot.md)。以下保留全部证明正文。

# Primitive mixed denominator ideals and the exact loss on return to one division slot

Take the rank-two curve $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and a sufficiently large good split prime $p=\pi\bar\pi$, with compatible generators for the two prime ideals. Let $F_m=K(E[\pi^m])$, $\bar F_b=K(E[\bar\pi^b])$, $L_{m,b}=F_m\bar F_b$, and $S$ the places above $2,3,5,p,\infty$. For large $p$ the two CM division slots have full independent Cartan image, so $[L_{m,b}:F_m]=\varphi(p^b)$ when $b>0$. Fix a generator $U_m$ of $E[\pi^m]$ and the reflected generator $V_b$ of $E[\bar\pi^b]$, with the same compatible normalization as [R2155](../notes/2026-12-11-primitive-denominator-ideals-of-two-fixed-points-in-the-entire-division-tower.md). We work with the tame character $\omega$ of that result on the first slot and the trivial tame character on the other. Write $\epsilon$ for this full-field projector and $j$ for the extension of ideals $F_m\to L_{m,b}$. The ordinary point class of R2155 is denoted $z_m(P)$.

For a nontorsion rational $P$, take exactly the primes $\mathfrak l$ of $K$ outside $S$ where its reduction has CM annihilator
$$
                              (\pi^m\bar\pi^b).
$$
For $b>0$ mark the unique prime of $L_{m,b}$ at which the reduction equals $U_m+V_b$. Form an ideal $J_{m,b}(P)$ from these marked primes, with exponent the intersection multiplicity of that section with $P$. Equivalently its exponent is the denominator multiplicity of $[\pi^m\bar\pi^b]P$ at $\mathfrak l$, taking the square root of the $x$-denominator. Let $I_{m,b}(P)$ be the analogous ideal in $F_m$, retaining the marked first slot only. The case $b=0$ is the pure ideal $I_m(P)$ in R2155. Write $z_{m,b}(P)=e_\omega[I_{m,b}(P)]_p$ in the ordinary class group of $F_m$.

**Theorem.** For every $m,b\ge1$ the full marked class satisfies the following identity in the ordinary primary class group:
$$
   \epsilon[J_{m,b}(P)]_p=j z_m(P),\qquad
                  z_{m,b}(P)=p^{b-1}(p-1)\,z_m(P).                 \tag{1}
$$
In particular
$$
                       \sum_{b=0}^d z_{m,b}(P)=p^d z_m(P)          \tag{2}
$$
for every $d\ge0$, $z_{m,b}=0$ for $b>m$, and the diagonal $z_{m,m}$ has order at most $p$. The component in the opposite slot satisfies the reflected formula, with indices interchanged. In the $S$-inverted class group the full point-divisor identity precedes both projections.

If $b>0$, $z_m(P)$ has order $p^a$, and $a>b-1$, the full class $\epsilon[J_{m,b}(P)]_p$ has order at least $p^{a-b+1}$ and at most $p^a$. At $b=1$ its order is exactly $p^a$. For either of the two fixed old points in R2155 with eventual order $p^{m-c}$ this gives exact descended order $p^{\max(m-c-b+1,0)}$ for every positive $b$ at all sufficiently large $m$. The local marking distinguishes the diagonal: for rational $P$ all off-diagonal primes lie above rational primes split in $K$, while the diagonal can genuinely have inert factors.

**Horizontal support.** Fix $P$ in the construction of [R2215](../notes/2026-12-12-many-inert-primitive-divisors-of-fixed-elliptic-points-at-prime-power-indices.md), and put $T=(0,15)$. For any $H,B\ge1$ the $2H+1$ points
$$
                   P,\qquad 3^rP\pm T\quad(0\le r<H)              \tag{3}
$$
supply rationally disjoint supports for their diagonal ideals at each $1\le m\le B$. On a set of positive relative density among split $p$, every single one of these diagonal supports contains a marked prime over an inert rational prime with odd multiplicity. At a fixed $p,m$ all $2H+1$ projected classes in (1) represent the same prescribed cyclic point line, with scalars $1,3^r,3^r$ respectively. The same holds simultaneously for two independent starting rational points, with disjointness asserted within each list. When $m=b=1$, the companion extension is prime to $p$. Thus on the entire $p$-primary group the full-field extension is injective; in particular each completely marked level-one diagonal ideal recovers its original point-class order without any possible capitulation.

## The marked places and their multiplicities

At a good place away from $p$, reduction on the displayed torsion is injective. For an exact mixed annihilator the reduction of $P$ has primitive components of the two indicated orders. Residue Frobenius fixes each of these components and acts by a scalar on its CM slot. Hence it acts trivially on all $E[\pi^m]\oplus E[\bar\pi^b]$. The prime splits completely in the full field over $K$. The independent Cartan actions are free and transitive on pairs of generators, giving the unique completely marked prime. Projection to $F_m$ gives the same prime as matching the first primary component to $U_m$; this component is well-defined by the Chinese remainder theorem on the finite residue subgroup. The norm of each completely marked prime to $F_m$ is its first marked prime with multiplicity one, regardless of the total degree of the companion field. These assertions concern splitting over $K$; an inert rational prime has degree two there.

At a marked prime translate by $-(U_m+V_b)$ and apply the endomorphism $[\pi^m\bar\pi^b]$. Its derivative at a place outside $S$ is a unit, so local intersection valuations are preserved. The translated formal point maps to $[\pi^m\bar\pi^b]P$, proving the asserted equality with the denominator multiplicity. There is no ramification index in the marking since these are good unramified primes. Conjugation on a rational point at an inert rational prime would preserve its annihilator while interchanging $\pi,\bar\pi$. Therefore such a prime can only occur when $m=b$. At a diagonal inert prime the indicated endomorphism is $[p^m]$, and the multiplicity is the rational denominator valuation used in R2215.

## The integral divisor identity before taking the norm

For any torsion section $A$ rational over $L_{m,b}$ and also for $A=O$, let $D_A(P)$ denote the intersection divisor of $P$ and $A$ on the smooth elliptic curve away from $S$, viewed as an ideal. Work additively on divisor classes in this proof. For $A=U_m$, $C=V_b$ the four sections $A,C,A+C,O$ have pairwise distinct reductions at all these places, because they are distinct $p$-power torsion points. The divisor
$$
                             [A+C]+[O]-[A]-[C]
$$
is principal on the elliptic curve, by its zero image in $\operatorname{Pic}^0$. Choose the associated function over $L_{m,b}$ with leading coefficient one at $O$ in its formal parameter. At every place outside $S$ the special fiber is irreducible. The sections are distinct at $O$ and the leading coefficient is a unit, so the vertical valuation of this rational function on the smooth model is zero. Evaluating at $P$ yields in the $S$-inverted ideal-class group
$$
             [D_{A+C}(P)]+[D_O(P)]
                         =[D_A(P)]+[D_C(P)].                        \tag{3}
$$
Here $D_{A+C}=J_{m,b}$, $D_A$ is extended from the pure first-slot ideal $I_m(P)$ and $D_C$ is extended from the pure opposite-slot ideal. These identifications follow from the exact reduction equalities with the section and the same local intersection calculation. The old $O$-divisor is extended from $K$. In particular the nontrivial first tame character kills $D_O$ and $D_C$.

The same projected equality holds in the **ordinary** primary class group. Indeed R2152–R2155 show that for the sufficiently large primes under consideration the decomposition group at each finite place of $S$ in $F_m/K$ has nontrivial image under the first tame character. Equivalently the permutation modules on those primes vanish on that projector (as used for the ordinary ideal of R2155). The decomposition group in $L_{m,b}$ surjects onto the one in $F_m$ at a compatible prime. Raising a suitable element to a $p$-power extracts its tame part without changing whether the first tame value is nontrivial. The other tame character in $\epsilon$ is trivial. Thus the prime classes over $S$ in the full field also vanish on $\epsilon$. Applying $\epsilon$ to (3) gives the first equality of (1) in the specified ordinary group. Applying the ordinary ideal norm and using its compatibility with the projector gives the second, since the norm of an extended class multiplies by $\varphi(p^b)$. In particular the factor in (1) arises from the degree on the pure extended class. Each individual marked prime in the mixed divisor still has relative norm of residue degree one. The order statements and (2) follow immediately since $p^m z_m(P)=0$ by R2155.

One can see the cumulative identity directly in the single field, without introducing a full-field capitulation hypothesis. For $d\ge1$ replace $P$ by $[\bar\pi^d]P\in E(K)$ and the first marker by $[\bar\pi^d]U_m$, still a generator. The pure exact order of the resulting reduction is $\pi^m$ precisely when the original reduction has exact first length $m$ and opposite length at most $d$, with no prime-to-$p$ component. At each such place the marker and multiplicity are those in the corresponding $I_{m,b}(P)$. On both inputs of the Weil contraction of R2155 we applied the same CM scalar. The Rosati adjoint is conjugation, so the contraction scales by $\pi^d\bar\pi^d=p^d$. The function proof of R2155 works for this $K$-rational input, without using rationality over $\mathbf Q$ except when classifying its prime supports. This gives (2) again and explains why a pure denominator after the scalar change can include inert rational primes.

## Separating the supports and the ordinary information they carry

If an ideal in the diagonal support for $Q$ lies over a good rational prime $q$, then the rational reduction of $Q$ has exact order $p^m$; for split $q$ this holds at either conjugate residue place since $Q$ is rational. For the point $P$ this forces trivial 3-primary reduction. For $3^rP+\delta T$ with $\delta=\pm1$, it forces the 3-primary reduction of $P$ to have exact order $3^{r+1}$ and $3^r$ times it to equal $-\delta\bar T$. These alternatives are mutually exclusive, proving rational disjointness even at the split rational primes in the diagonal supports. Conversely the inert factors of the signed primitive quotients supplied in R2215 have $\overline Q$ of exact $p^m$ order and both slots primitive by conjugation, hence they really occur in the mixed ideal. Their odd exponents in the primitive quotient are their exact denominator multiplicities at this new prime. The class equality for every translate in (3) follows from additivity of the Kummer/ideal map of R2155 and the prime-to-$p$ order of $T$.

For example at level one in the full field each diagonal divisor in (3), including the sum of all its inert and split marked factors, pairs against every ordinary class-group character exactly as the corresponding extended old point class. Formula (1) by itself does not assert that an individual inert factor evaluates nontrivially, and the sign argument controls parity of its multiplicity rather than its valuation modulo $p$. At higher diagonal levels the descended information has order at most $p$ even if many primitive inert factors occur. Bounding the index of the actual point lines in $A_m[Z]$ in R2155, or removing possible cancellation of the inert tests with other factors, remains an arithmetic input for the original finiteness question.
