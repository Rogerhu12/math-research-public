# The marked curve at a whole composite Mordell index and the spacing of its divisors

Let $d$ be $19,43,67$ or $163$, let $k=\mathbf Q(\sqrt{-d})$, and put $M_d:y^2=x^3+(3d)^3$. Use the fixed integral generator $G=G_d$, the conductor-$d^2$ curve $A=A_d$, and the positive denominators $B_j=\operatorname{den}(x([j]G))^{1/2}$ of [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) and [R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md). Start with an arbitrary integer $m\ge1$ and a prime $p$ for which

$$
                         B_m=Z^p,\qquad Z>1 .

$$

There is a bound depending only on the four fixed curves such that, above it, the following assertions hold. One has $m=a$ with $(a,6)=1$, or $d=19,\ m=2a$ with $(a,6)=1$. In either case $a>1,\ B_a>1$ is a $p$-th power and there is a single non-CM rational curve satisfying

$$
 j(F_a)=(-4x([a]G)/d)^3,\qquad
 F_a[6]\simeq_{\rm symp}A[6],\qquad F_a[p]\simeq A[p].                  \tag{1}

$$
This concerns the **whole** integer $a$, of any factorization. In particular $p$ is inert in $k$. At each prime $q\mid B_a$ one has $q\nmid6dp$ and $q\equiv(q/d)\bmod p$. For every positive divisor $u\mid a$, define $D_u=B_u(B_u/d)$ using the Legendre symbol. Then

$$
                              D_u\equiv1\pmod p                             \tag{2}

$$
simultaneously, without assuming $B_u$ is a power.

Increase the fixed bound on $p$ to exclude the finitely many primes at which $G$ reduces to a point of order at most two. If $t$ is the order of $G\bmod p$, in any interval $I$ of $H\ge1$ consecutive integers the number of positive divisors of $a$ in $I$ is $O(H\min(H,t)^{-1/4})$. Four distinct positive divisors $v,v+h,v+2h,v+3h$ of $a$ give $\log p\ll_d h^2$. Consequently for **each fixed step** $h>0$ there are only finitely many nontrivial perfect-power terms among all $m$ having four positive divisors prime to six in an arithmetic progression with step $h$. The starting divisor and every prime factor of the index can vary.

## The whole index and the fixed auxiliary primes

[R1605](R1605-original-all-integral-indices-and-fixed-divisor-finiteness-for-bare-Mordell-powers.md) proves the integral-index list $B_j=1$ exactly for $j=1$ and the additional pair $d=19,j=2$. It gives perfect-power finiteness on multiples of any fixed index outside that list by applying [Reynolds, Theorem 1.4](https://arxiv.org/pdf/1101.2949#page=2) to the corresponding fixed nonintegral point on the same integral Mordell equation. Apply it to $j=3$ and to $j=2$ for $d\ne19$, or to $j=4$ for $d=19$. This gives precisely the alternatives for $m$ above, after increasing a fixed bound on $p$. If $m=2a$ with $d=19$, $a=1$ would give $B_m=1$. At 2, the generator reduces to a point of order three on the good model of [R1553 §1](R1553-original-adjacent-denominator-ratio-and-two-CM-projective-Frobenius-readouts.md). Thus $2\nmid B_a$ since $3\nmid a$. At every odd $q\mid B_a$, the formal parameter of $[a]G$ on the original integral equation has valuation $v_q B_a>0$; doubling has unit linear term and preserves this valuation, including in residue characteristics of bad reduction. Hence $v_q B_a=v_q B_{2a}\in p\mathbf Z$. The integral-index list yields $B_a>1$.

We now prove (1) from $B_a>1$ being a $p$-th power and $(a,6)=1$ alone. The marked $F_a$ with the asserted $j$ and symplectic six-torsion exists by [R1343 §1](R1343-original-small-prime-divisors-of-an-actual-Mordell-index.md). This uses the rational translate of the degree-twelve isogeny on the actual direct modular curve $X_A(6)$: select $\pm a=1\bmod6$. At $2,3,d$ respectively the good-model reductions of $G$ on $M_d$ have orders $3,2,2$ by R1553 §1. The multiple $[a]G$ is finite on each of the three good models, hence $B_a$ is prime to $6d$, and $x([a]G)/d$ is integral at $d$. The latter also follows by the explicit good change $X=x/d$ over $\mathbf Q_d(\sqrt d)$ in R1336 §2. Thus $j(F_a)$ is integral at these three places and has precisely the poles $q\mid B_a$, of depth $6v_q B_a$. Since at least one such prime exists, $F_a$ is non-CM.

The full supporting hypotheses of R1336 §§2–3 have now been met. The actual mod-three marking forces good reduction at the potentially good primes other than $3,d$ and multiplicative reduction at the poles, up to unramified quadratic twisting to split a Tate curve. The two and three markings give good reduction at 3 and tame inertia of order four at $d$. For $p>\max(163,d)$ the residual representation is absolutely irreducible by the isogeny theorem and complex conjugation. The pole depths are divisible by $p$, giving unramified residual representations there away from $p$. Even if $p\mid B_a$, the Tate parameter at $p$ has valuation divisible by $p$, so its residual class is represented by a unit and is finite flat by the explicit group scheme of R1336 §3. Consequently the lowered form $f$ has weight two, trivial character and level $d^2$.

Use the fixed finite auxiliary primes $l\nmid 6d$ in R1336 §4, chosen from the finitely many level-$d^2$ forms and rational isogeny classes to compare Hecke coefficients and the two- and three-torsion representations. Before any exclusion of forms, increase the bound on $p$ to exceed those primes and the prime factors of every nonzero integer

$$
 \left|\mathrm N_{\mathbf Q(f)/\mathbf Q}
          \big(a_l(f)^2-(l+1)^2\big)\right| ,

$$
over **all** the level forms and auxiliary primes. These integers are nonzero since every conjugate has $|a_l(f)^\sigma|\le2\sqrt l<l+1$. If a selected $l$ divided $B_a$, the trace of a Frobenius lift on $F_a[p]$ there would be $\pm(l+1)$, from the two Tate characters. Equality with the reduced representation of $f$ would contradict this choice of bound. Thus all selected auxiliary primes are simultaneously good for the actual $F_a$, independently of the prime factors of $a$. At them one can apply the fixed trace comparisons and the complete isogeny-class tables of R1336 §4 to get $F_a[p]\simeq A[p]$. If $p$ split in $k$, the split Cartan theorem would exclude this non-CM curve. The ramified coefficient prime is fixed and below the bound. This completes (1).

## Simultaneous divisors and a moving-support family

At the coefficient prime $p$, $A$ has good supersingular reduction since $p$ is inert in $k$. Its residual inertia over the unramified $\mathbf Q_p$ has irreducible level-two fundamental characters, which exclude the two ordinary Tate characters; hence $p\nmid B_a$. At every $q\mid B_a$ the residual Frobenius acts on $F_a[p]$ with eigenvalues $\epsilon,\epsilon q\in\mathbf F_p^\times$, $\epsilon=\pm1$. On $A[p]$ at $q$ split in $k$ this action belongs to the nonsplit Cartan, whose elements admitting a rational eigenvalue are scalars, so $q=1\bmod p$. At $q$ inert in $k$ it lies in the other coset, of trace zero, so $q=-1\bmod p$. Quadratic reciprocity identifies the character of $k$ with $(q/d)$. As $q$ is odd this gives $q\ge2p-1$.

For $u\mid a$, each prime of $B_u$ belongs to $B_a$: multiplication by the integer $a/u$ preserves the formal subgroup of the original integral equation. Multiplying $q\equiv(q/d)\bmod p$ over $B_u$ with its actual valuations proves (2). In particular **all** the divisors in (2) meet the signed-admission hypothesis in [the short-interval and four-term progression theorem](R2119-short-intervals-and-four-equally-spaced-original-mordell-indices.md). Its arguments apply to any admitted integers. The step of four divisors prime to six has to be divisible by six, since the four are odd and, unless $3\mid h$, the first three cover all classes modulo three. This proves the stated bounds. For fixed $h$ there remain only finitely many prime exponents; [Everest–Reynolds–Stevens, Theorem 0.1](https://arxiv.org/pdf/math/0606003) gives finitely many points with a fixed power denominator. A composite power exponent supplies a prime divisor of that exponent. Signed nonzero multiples of $G$ give distinct points up to the two signs, so this is also finiteness of the positive indices in question.

For example take arbitrarily large $z=0\bmod6$ and the indices

$$
                     m=(z+1)(z+7)(z+13)(z+19).

$$
Their least prime factor can tend to infinity. Given any $R$, at each prime $5\le l\le R$ avoid the at most four forbidden residues of $z$; the Chinese remainder theorem allows arbitrarily large positive $z$ satisfying all these requirements. The four displayed divisors force a fixed bound on the exponent, and only finitely many of all the indices of this form give perfect-power terms greater than one. Thus the assertion for the variable starting divisor is separate from finiteness for multiples of a single fixed index.

There is also a direct transfer of [R1343, (SF.1)](R1343-original-small-prime-divisors-of-an-actual-Mordell-index.md). Its proof uses precisely the actual two markings (1), the prime-to-six index $a$, its power denominator and its signed Tate primes. It therefore gives $P^-(a)\gg_{d,\eta}p^\eta$ for every $\eta<0.1738$ in the original **bare** sequence, also in the $d=19,m=2a$ case after removing that one factor of two. R1605 had already proved divergence of this least prime along infinite bare sequences. R1336 §5 gives a marked curve at the largest prime factor of $m$; the construction here retains the full prime-to-six index and yields the simultaneous divisors above. These conclusions leave single growing prime indices and many composite factorizations open.