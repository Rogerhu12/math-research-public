# R3146 — Simultaneous isolation of every usual primary group in all subfields of one cyclic field with many comparable prime factors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-simultaneous-isolation-of-every-usual-primary-group-in-all-subfields-of-one-cyclic-field-with-many-comparable-prime-factors.md)。以下保留全部证明正文。

# Simultaneous isolation of every usual primary group in all subfields of one cyclic field with many comparable prime factors

Fix a finite list $\mathscr E$ of non-CM elliptic curves over $\mathbf Q$ and $0<\epsilon<1/2$. There are arbitrarily large $Y$ and distinct primes
$$
                 Y\le p_1,\ldots,p_k\le 3Y/2,\qquad
                 k\ge c_{\mathscr E,\epsilon}\frac{\log Y}{\log\log Y}
                                                                    \tag{1}
$$
with the following properties. For each $i$ there is a prime $q_i\equiv1\bmod p_i$ of good reduction for every curve, with $q_i\ll_\epsilon p_i^{1/a}$ for a fixed $7/8<a<1$ depending on $\epsilon$. Let $K_i\subset\mathbf Q(\mu_{q_i})$ have degree $p_i$. Their compositum $F$ is cyclic of squarefree degree. Every subfield is $F_J=\prod_{i\in J}K_i$ (compositum notation). Put $H_{i,J}=K_i$ if $i\in J$ and $\mathbf Q$ otherwise.

* For every $E\in\mathscr E$, every $i$ and **every** $J$, restriction gives isomorphisms of the usual groups
$$
\begin{split}
 \operatorname{Sel}_{p_i^\infty}(E/H_{i,J})&\simeq
                       \operatorname{Sel}_{p_i^\infty}(E/F_J),\\
 \Sha(E/H_{i,J})[p_i^\infty]&\simeq\Sha(E/F_J)[p_i^\infty].
\end{split}                                                        \tag{2}
$$
* At its own $K_i$, the full trace, divisible group and every elementary divisor obey [R3142](../notes/2026-12-13-the-full-relative-tate-shafarevich-group-and-the-exact-shift-of-every-old-elementary-divisor-at-small-prime-conductors.md). In particular each old reduced divisor $p_i^e$ becomes $p_i^{e+1}$, every additional divisor has order $p_i$, and $\dim\operatorname{Sel}_{p_i}(E/K_i)\le(1/2+\epsilon)(p_i-1)$. By (2) this describes the same primary group in every subfield containing $K_i$.
* All nonidentity finite characters of $\operatorname{Gal}(F/\mathbf Q)$ have nonzero primitive central value for every $E\in\mathscr E$, including characters ramified at all $k$ primes. In fact $E(F)=E(\mathbf Q)$ as actual groups. Any given finite set of rational primes may be required inert in $F$.

The horizontal distribution input for (1) is exactly that of [R3138](../notes/2026-12-13-a-half-linear-bound-on-the-entire-original-residual-selmer-dimension-from-the-first-tame-character-at-small-prime-conductors.md), [*The Poisson–Dirichlet law for prime predecessors*, Theorem 1.1, September 2026 preprint](https://github.com/openai/math/tree/main/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026). We use the resulting large sets of small-conductor witnesses. The analytic and norm arguments below apply to given conductor families independently of this prime-distribution input.

## Primitive central values on every nonempty subset

Choose $a$ as in R3138 close enough to $1$ for (4) of R3142, and fix $a<b<1$. Each witness satisfies $(q_i-1)^a<p_i=P^+(q_i-1)<(q_i-1)^b$, has $a_{q_i}(E)\not\equiv 2\bmod p_i$ for every curve, and can satisfy the fixed inertness conditions. Different $p_i$ give different $q_i$ by the definition of largest prime factor. On a nonempty subset $T$ set
$$
      m=\prod_{j\in T}q_j,\qquad n=\prod_{j\in T}p_j,\qquad
      D=\varphi(m)/n,\qquad u=|T|.
$$
Every character nontrivial on exactly these fields is primitive at $m$, of order $n$, and all such characters form one Galois orbit. We give the uniform complex nonvanishing argument, since a prime-modulus theorem alone would not control all these subsets. We have $D\le m^{1-a}$ and $2^u=m^{o(1)}$ uniformly as $Y\to\infty$, since each conductor prime exceeds $Y$.

Let $A(v)$ be the average of the characters in this orbit at $v$. It is zero off the units. On units it factors by the Chinese remainder theorem. For the $q_j$ factor it is $1$ on the index-$p_j$ subgroup and $-1/(p_j-1)$ off that subgroup. Thus
$$
                    \sum_{v\bmod m}|A(v)|=2^uD.                     \tag{3}
$$
For a primitive character $\chi$ of the orbit write $w_\chi$ for the root number of $f_E\otimes\chi$. The average $\widetilde A(v)$ of $w_\chi\bar\chi(v)$ has supremum at most $4^uD/\sqrt m$. Indeed all characters are even and $m$ is prime to the level. Up to fixed unit signs and the unit argument $N_E$, the root number is $\chi(N_E)\tau(\chi)^2/m$. Grouping the two variables of the primitive Gauss sum square by their product expresses the average as $m^{-1}$ times a sum of $A$ at unit multiples of the argument against $S(1,c;m)$. For unit $c$ this Kloosterman sum is bounded by $2^u\sqrt m$ by the prime Weil bound and the Chinese remainder theorem. For nonunit arguments $\widetilde A$ is zero.

For completeness use the mollified first moment of [Chinta, §3](https://doi.org/10.1515/crll.2002.021). Normalize the Fourier coefficients $\lambda(d)$ to the central point $1/2$, and let $c(j)$ be the coefficients of the reciprocal $L$-series. Take a mollifier $\sum_{j\le X}c(j)\chi(j)/\sqrt j$. For its $j$th summand split the weight-two Hecke integral at the scale giving the first exponential $\exp(-C_E dj/(mV))$. The other exponential, by the functional equation of the primitive twist, is $\exp(-C_E dV/(jm))$. Here $C_E=2\pi/\sqrt{N_E}$, $X=m^B$, $V=m^A$. The procedure also follows by multiplying the two-piece approximate functional equation by the $j$th mollifier coefficient and then summing. Both use only the primitive conductor and functional equation, which apply to this squarefree $m$.

In the first sum collect terms with product $h=dj$. The coefficient $b(h)=\sum_{j\mid h,j\le X}c(j)\lambda(h/j)$ is $1$ for $h=1$, zero for $1<h\le X$, and is $O_\eta(h^\eta)$ for fixed $\eta>0$ by Deligne and the divisor bound. Averaging the characters leaves the main term tending to $1$. On $X<h\le m$ use (3) and $h^{-1/2}\le X^{-1/2}$. On the later periods of length $m$ use (3) with the decaying weight and sum $\sum_{h'\ge1}(h')^{-1/2}\exp(-C_E h'/V)\ll\sqrt V$. Adjusting $\eta$ in the divisor bound, the first error is
$$
          \ll_{E,\eta}m^\eta 2^u D
                         \left(X^{-1/2}+\sqrt{V/m}\right).
$$
In the second sum the absolute root-number average is at most $4^uD/\sqrt m$. At fixed $j\le X$ the $d^{-1/2}$ sum with its exponential is $\ll (jm/V)^{1/2}$, up to a factor $m^\eta$ absorbing all coefficients. With the $j^{-1/2}$ this gives the second error
$$
                         \ll_{E,\eta} m^\eta 4^u D X/\sqrt V .
$$
Take $1-a<\gamma<1/8$ and choose fixed $B>2\gamma$ and $2B+2\gamma<A<1-2\gamma$, possible since $8\gamma<1$. For sufficiently small $\eta$ both errors are $o(1)$ uniformly, including growing $u$. Some character in the orbit therefore has nonzero central value. Algebraicity and Galois equivariance of the primitive modular-symbol values give nonvanishing at every character in it.

For one character in the orbit let $z_{T,E}\in\mathbf Z[\zeta_n]$ be its primitive plus modular-symbol value with a fixed denominator cleared. Every conjugate is bounded by $C_E m\log(2m)$, since each individual integral at denominator $m$ has size $O_E(\log(2m))$ by the Manin-symbol decomposition in R3138. For the single positive integer
$$
          B_T=\prod_{E\in\mathscr E}
          \left|\operatorname N_{\mathbf Q(\zeta_n)/\mathbf Q}z_{T,E}\right|
$$
this proves, uniformly for primes in $[Y,3Y/2]$,
$$
                   0\le \log B_T\ll_{\mathscr E,a} |T|\,n\log Y.      \tag{4}
$$

## Selecting comparable coefficient primes by residue degrees

The good witness primes have positive lower prime logarithmic density by R3142. Hence arbitrarily large multiplicative intervals $[Y,3Y/2]$ contain a set $U$ of at least $cY/\log Y$ such primes for some $c>0$. Indeed if every sufficiently late interval of the geometric partition of ratio $3/2$ had a smaller fraction than any prescribed constant, its reciprocal-prime sum up to $Z$ would be $o(\log\log Z)$. Select one allowed witness for each element of $U$. Discard the primes with $\tau(p-1)>(\log Y)^3$. The bound $\sum_{j\le2Y}\tau(j)\ll Y\log Y$ leaves $\gg Y/\log Y$ choices. Independently sample $k=\lfloor c_0\log Y/\log\log Y\rfloor$ indices uniformly from $U$, choosing $c_0>0$ small below. Coincidences have probability $o(1)$.

Write $d_i=p_i-1$. With positive probability we have
$$
              \log\frac{\prod_i d_i}{\operatorname{lcm}_i d_i}
                                      \le \tfrac1{10}\log Y.          \tag{5}
$$
In detail, for a prime power $v$ put $P_v=|\{p\in U:v\mid p-1\}|/|U|$ and $N_v=\#\{i:v\mid d_i\}$. The expected left side is $\sum_v\Lambda(v)\mathbb E(N_v-1)_+$, at most $\sum_v\Lambda(v)\min(kP_v,k^2P_v^2/2)$. For $v\le\sqrt Y$ Brun–Titchmarsh gives $P_v\ll 1/\varphi(v)\ll1/v$ for prime powers. For $\sqrt Y<v\le2Y$ the integer count gives $P_v\ll(\log Y)/v$. Chebyshev's bound for the von Mangoldt sum, with partial summation over $v\le k$, $k<v\le\sqrt Y$ and $v>\sqrt Y$, gives
$$
      \mathbb E\log\frac{\prod_i d_i}{\operatorname{lcm}_i d_i}
               \ll k\log(2k)+k^2(\log Y)^2/\sqrt Y .
$$
The constants may depend on the lower bound for $|U|$. Taking $c_0$ sufficiently small and applying Markov gives (5) with probability at least $3/4$.

Also with probability $1-o(1)$ every ordered pair of distinct sampled indices satisfies
$$
                   \operatorname{ord}_{p_i}(p_j)\ge
                         \frac{p_i-1}{(\log Y)^9}.                    \tag{6}
$$
For a fixed $p_i$, the number of nonzero residue classes failing (6) is at most $\tau(d_i)d_i/(\log Y)^9$: sum the Euler totients of the divisors of $d_i$ below that threshold. Each class has at most one representative in the short interval. Comparing with $|U|$ and taking a union over $O(k^2)$ pairs proves the claim.

For a subset $T$ and an outside coefficient prime $r$ satisfying (5) on $T$ and (6) against each $j\in T$, the residue degree of $r$ in $\mathbf Q(\zeta_n)$ is
$$
 f=\operatorname{lcm}_{j\in T}\operatorname{ord}_{p_j}(r)
              \ge\frac{n}{Y^{1/3}}.                                  \tag{7}
$$
The loss in replacing the product of $d_j$ by the lcm on any subset is bounded by the full loss (5). Passing from each $d_j$ to its order in (6) costs at most the product of the individual indices, at most $(\log Y)^{9k}$. Finally $\prod d_j/n=\prod(1-1/p_j)=1-o(1)$. Decreasing $c_0$ gives (7).

If $r\mid B_T$, the valuation of $B_T$ at $r$ is at least $f$. Indeed a prime above $r$ dividing one of the nonzero algebraic integers contributes its residue degree to the rational norm. Conditional on the choices in $T$, (4) and (7) leave $\ll_{\mathscr E,a}kY^{1/3}$ possible bad rational primes $r$ in the interval for which (7) holds. The choices for $r$ are independent before imposing (5) and (6). Bounding the event that these conditions hold and some outside $r$ divides $B_T$, by a union over at most $k2^k$ ordered choices of index and subset, gives probability
$$
                       \ll k^2 2^kY^{1/3}/|U|=o(1).
$$
Here $2^k=Y^{o(1)}$. Intersect with (5), (6) and distinctness. The resulting choice satisfies, simultaneously for every nonempty $T$ and outside index $i$,
$$
                                  p_i\nmid B_T.                       \tag{8}
$$

## Descent at all subfields

Fix $r=p_i$ and first take a nontrivial character $\lambda$ of a product of the other blocks. Its support $T$ gives the exact field $F_T$ of this character since the degrees are distinct primes. By (8) all of its primitive central evaluations are $r$-adic units. The theorem of [Bullach–Honnor, (1.4)(b)](https://dominikbullach.github.io/MazurTate.pdf) applies at coefficient $r$ in these totally real fields for all sufficiently large $Y$. Under the inverse-character convention the unit claim still holds. On $\mathbf Z_r[\operatorname{Gal}(F_T/\mathbf Q)]$ the associated factor is unramified; the unit Fitting element forces the entire component of the dual usual Selmer group to vanish.

Next include the $K_i$ block. At conductor $q_i\prod_{j\in T}q_j$ project the integral modular symbol to $\lambda$ on $F_T$ and to the trivial character on $K_i$. The horizontal distribution relation gives the primitive old value multiplied by
$$
                a_{q_i}(E)-\lambda(q_i)-\lambda(q_i)^{-1}.            \tag{9}
$$
For a root $z$ of order dividing $n=\prod_{j\in T}p_j$, reduction at $r$ preserves the order. If $z+z^{-1}$ lies in $\mathbf F_r$, Frobenius permutes the two roots of the corresponding quadratic and the order divides either $r-1$ or $r+1$. No prime $p_j$ in the narrow interval, distinct from $r$, divides either integer for large $Y$: the only possible multiple would be $p_j$ itself, which is odd whereas $r\pm1$ is even. Thus $(9)$ could fail to be a unit only at $z=1$ and $a_{q_i}(E)\equiv2\bmod r$, already excluded for our witnesses. This applies at every prime over $r$. In the unramified coefficient ring of $\lambda$ adjoin the cyclic group of order $r$; its group ring is local, with residual augmentation. The projected modular symbol is a unit there by (8) and (9). Fitting membership now kills the **whole** $\lambda$-component over $K_iF_T$.

For every larger subset of the other fields, the passage from the exact character field to the larger one on this component is prime-to-$r$ invariant descent. Restriction and corestriction identify the invariants for the usual Selmer groups by inflation–restriction and local Kummer functoriality, equivalently by averaging since the degree is a unit. This justifies using the primitive conductor of each old character separately, without introducing Euler factors at inactive primes. Summing the idempotents proves the Selmer isomorphism in (2), with only the trivial old character surviving.

The rational Mordell–Weil group has the same rank over all these fields. For instance every nontrivial rational irreducible representation corresponds to a faithful character of its support field. The nonzero Fitting specialization there, at any sufficiently large coefficient prime coprime to the degree, excludes that rational representation from the Selmer group and hence from the Mordell–Weil group. By [Ribet's torsion theorem](https://math.berkeley.edu/~ribet/Articles/kl.pdf), the torsion over $\mathbf Q^{\rm ab}$ is finite. Its field of definition intersects $F$ trivially for large $Y$ since the degree of every nontrivial subfield of $F$ has a prime divisor at least $Y$. Thus all torsion in $F$ is rational. For any point $P\in E(F)$, the map $g\mapsto gP-P$ now takes values in this rational torsion and is a homomorphism, hence zero by the prime divisors of $[F:\mathbf Q]$. This proves actual point equality. The Kummer sequences give (2) for the usual Tate–Shafarevich groups. Finally a fixed prime inert in every $K_i$ has Frobenius generating the product since the degrees are pairwise coprime.

[R2670](../notes/2026-12-12-a-cyclic-tower-of-squarefree-degrees-with-exact-primary-growth-and-simultaneous-nonvanishing-at-every-nonidentity-character.md) and [R3134](../notes/2026-12-13-exact-character-valuations-for-prescribed-finite-primary-growth-on-one-abelian-field-with-the-original-mordell-weil-group.md) adjoin primes successively with old-character conditions at the new coefficient prime. Here (8) and (9) impose all directions simultaneously in one interval, including the earlier coefficient on the later blocks and all mixed supports. The fields in (1) occur at arbitrarily large scales; the construction gives finite fields of unbounded numbers of prime factors. The original divisible coranks still enter through the individual fields $K_i$.
