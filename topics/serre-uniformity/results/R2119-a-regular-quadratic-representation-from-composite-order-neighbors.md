# A regular quadratic representation from all composite-order neighbors of the original curve

Let $E/\mathbf Q$ be non-CM. Let $T$ be a finite set of distinct actual nonsplit Cartan normalizer primes $p>37$ of this one curve. Use its rational discriminant $\Delta$ and $H=\operatorname{den}(J)$, $J=j(E)$. Put $P=\prod_{p\in T}p$. Write $D_p$ for the real quadratic character of its actual signed $p$-neighbor sum, $B=B_{-1728\Delta}$ and $L=\mathbf Q(\sqrt[3]{\Delta})$, with the real cube root. For a subset $S\subset T$ let
$$
  n=\prod_{p\in S}p,\qquad \epsilon_n\in\{1,-1\},\quad
  \epsilon_n\equiv n\pmod6,\qquad D_S=\prod_{p\in S}D_p.
$$
When $S$ is nonempty there is a rational point $Y_S$ on the quadratic $D_S$-twist of $B_{-1728\Delta^{\epsilon_n}}$. We construct it on the actual cyclic order-$n$ subgroups of $E$. At a pole of $J$ its first coefficient is a product of quadratic exponential sums attached to the *different* primes, up to a root of unity. For the positive rational integers $N_p$ in the [prime-neighbor theorem](R2119-a-rational-quadratic-mordell-twist-from-all-original-isogeny-neighbors.md) this gives
$$
    Y_S\text{ torsion},\ H>1
       \quad\Longrightarrow\quad
        H^{1/n}\ \mid\ \prod_{p\in S}N_p,\qquad
        N_p\le(p+1)^{(p-1)/4}.                                  \tag{1}
$$
Using the product of these individual, low-degree norms is important. Taking one norm from the compositum of their real cyclotomic fields would repeat each loss many times.

Suppose $H>1$ and $T$ is nonempty. Let $r_*=\max T$, $T'=T\setminus\{r_*\}$, and $F'=\mathbf Q(\sqrt{D_p}:p\in T')$. Then
$$
 B(LF')\otimes\mathbf Q
 \quad\text{contains the regular representation of }
                     \operatorname{Gal}(LF'/L).                  \tag{2}
$$
In particular its rank is at least $[F':\mathbf Q]$, which is at least half of $[\mathbf Q(\sqrt{D_p}:p\in T):\mathbf Q]$. By the [cross-prime ramification theorem](R2119-all-original-neighbor-characters-on-one-mordell-curve.md), the former degree is at least $2^{t'_1+\lceil\sqrt{t'_3}\rceil}$, where $t'_1,t'_3$ count the primes of $T'$ in the two odd classes modulo four. Every true pole of the original curve splits completely in $F'$. The fields, the Mordell curve and the marked points in (2) all belong to this one input.

## 1. An actual rational point indexed by the order-$n$ subgroups

Identify each $E[p]$ with $\mathbf F_{p^2}$ in a frame for its actual Cartan. For a line $L_p=\mathbf F_p z$, set $h_p(L_p)=\left(\frac{N_{\mathbf F_{p^2}/\mathbf F_p}(z)}p\right)$. This is well-defined, is $\{\pm1\}$-valued and transforms under the actual Galois action by $D_p$. Indeed a rotation multiplies the sign by the quadratic symbol of its determinant, while field conjugation fixes the norm but has determinant $-1$. The correction is precisely the Cartan quotient when $p=3\bmod4$. This uses containment in the original normalizer and does not require a product-image assertion for $T$.

There is a Galois-equivariant bijection from cyclic $U\subset E[n]$ of order $n$ to the tuples $(U[p])_{p\in S}$, by primary decomposition. Give $E_U=E/U$ the unique invariant differential pulling back to the chosen differential on $E$. The quotient discriminant is $\Delta_U$. Define on $\Gamma_0(n)$ the eta quotient
$$
 A_n(\tau)=n^2\eta(n\tau)^4\eta(\tau)^{-4\epsilon_n}.
$$
Its weight is $k=2(1-\epsilon_n)$, both exponent congruences are $4(n-\epsilon_n),4(1-\epsilon_n n)\equiv0\bmod24$, and the product in the nebentype formula is the square $n^4$. The standard eta-quotient criterion and the rational expansion at the rational cusp give a rational section of weight $k$, invertible on $Y_0(n)$. With the multiplicative quotient at this cusp the target differential is $n^{-1}dz'/z'$. Taking the sixth power therefore gives exactly $\Delta_U/\Delta^{\epsilon_n}$, first on this Tate object and then on the entire modular curve. Thus $a_U=A_n(E,U)$ is in the actual line field with the chosen differential. No selection of unrelated sixth roots over the different orbit fields is involved. These arguments use the same eta-quotient criterion as the prime-neighbor theorem, for general level as stated there.

The points $R_U=(c_{4,U}/a_U^2,c_{6,U}/a_U^3)$ lie on $C=B_{-1728\Delta^{\epsilon_n}}$. Sum them in its group law with signs:
$$
               Y_S=\sum_{U\subset E[n]\ {\rm cyclic},\ |U|=n}
                         \left(\prod_{p\in S}h_p(U[p])\right)R_U.
                                                                    \tag{3}
$$
For $\sigma\in G_{\mathbf Q}$ the signs change by $D_S(\sigma)$ and the unsigned points by $R_U\mapsto R_{\sigma U}$. Consequently $Y_S$ is a genuine rational point of $C^{(D_S)}$ under the quadratic identification. It works for all actual quotient fields $K_p$ simultaneously. A rational quadratic twist of the input or a change of the original differential gives the same Mordell targets up to rational isomorphism.

## 2. Local expansions and the first coefficient

Fix a true rational pole $q$. Let $Q$ be the Tate parameter, $v_q(Q)=v_q(H)=d$ with $v_q(q)=1$. Each $p\in T$ divides $d$ and $q\equiv\pm1\bmod p$ by the original Tate constraints. In particular $q\notin T$, $P\mid d$, $q\ge 2\max T-1$. Even if the local curve is a quadratic twist, on its Tate splitting field the differential is $\alpha\,dz/z$. Invariants acquire factors $\alpha^{-4},\alpha^{-6},\alpha^{-12}$ and $a_U$ acquires $\alpha^{-k}$. On passing to the single good Mordell curve $B_{-1728}$ choose the source sixth root $\alpha^{-2}w^n h(Q)$ with $Q=w^{6n}$ and $h(Q)=\prod(1-Q^j)^4$. The quotient sixth root is this root to the power $\epsilon_n$ times $a_U$. Its scaling is $\alpha^{-2\epsilon_n-k}=\alpha^{-2}$, so all the $\alpha$ factors cancel in the marked coordinates. Put $s=v_q(w)=d/(6n)\ge1/6$.

For the $n$ fully étale subgroups choose their labels $j\bmod n$ by a generator $\zeta_n^j Q^{1/n}$. At $j=0$, the modular substitution $\tau\mapsto-1/\tau$ yields
$$
       \tau^{-k}A_n(-1/\tau)
          =(-i)^k \eta(\tau/n)^4\eta(\tau)^{-4\epsilon_n}
          =\eta(\tau/n)^4\eta(\tau)^{-4\epsilon_n}.
$$
Thus the normalized neighbor sixth root at $j=0$ is $w h(w^6)$. Changing $w$ to $\zeta_n^a w$ fixes the source root, gives $j=6a$ and selects the sixth root $\zeta_n^{j/6} w h(\zeta_n^j w^6)$. The exponent $1/6$ in $\zeta_n^{j/6}$ is taken modulo $n$. This identity is in the universal Tate parameter before specialization; it does not require an element of the arithmetic local Galois group carrying one chosen neighbor to another.

Let $L_0(z)=\sum_{m>0,\ m=1\ (6)}c_m z^m/m$ be the formal logarithm of the good Mordell point with root $z h(z^6)$ on the Tate model. Here $c_1=1$ and the $c_m$ are integral at every $q>3$, by the integral formal differential and the Tate substitution as in the [prime calculation](R2119-one-cyclotomic-norm-for-all-rational-invariants-in-the-quadratic-neighbor-test.md). Thus the coefficient of $w$ from an étale neighbor is exactly $\zeta_n^{j/6}$. Its $p$-component has generator $\zeta_p^j Q^{1/p}$, by raising the displayed generator to $n/p$, with $\zeta_p=\zeta_n^{n/p}$. In the affine coordinate $j\bmod p$ its sign is a constant sign times $\eta_p((j-j_p)^2-b_{p,q})$, where $\eta_p=(\cdot/p)$ and $b_{p,q}$ is a nonsquare. This follows by completing the norm-form square in the two Tate basis vectors. The CRT decomposition of the additive character $\zeta_n^{j/6}$ is a product of $\zeta_p^{u_p j}$ with $u_p=(6n/p)^{-1}\bmod p$ a unit. Translating $j_p$ and scaling a fixed nonsquare to $b_{p,q}$ identifies the full étale coefficient with
$$
                      \xi\prod_{p\in S}\sigma_p(S_p),\qquad
 S_p=\sum_{x\bmod p}\eta_p(x^2-b_p)\zeta_p^x,                    \tag{4}
$$
where $\xi$ is a root of unity and the $\sigma_p$ are embeddings of the individual real cyclotomic fields. The signs multiply to a single unit in (4). The embeddings need not agree with a previously chosen global place for a different original pole.

For completeness consider a mixed subgroup. Its intersection with the multiplicative subgroup has order $a\mid n$, and $e=n/a$. First quotient by $\mu_a$ by $z\mapsto z'=z^a$ on the Tate curve, with lattice $(Q^a)^{\mathbf Z}$ and differential $a^{-1}dz'/z'$. The remaining étale subgroup of order $e$ enlarges this lattice and changes the parameter to $Q'=\zeta_e^j Q^{a/e}$ for some $j$. The output differential is still $a^{-1}dz'/z'$; after the initial differential cancellation its invariants are $a^4 c_4(Q'),a^6 c_6(Q'),a^{12}\Delta(Q')$. Any sixth root of the last expression differs from $a^2z h(z^6)$ by a sixth root of unity, with $z^6=Q'$. Such a root multiplies the good-curve formal parameter by a unit independent of the power in $L_0$ (all powers are $1\bmod6$). In particular all terms of this differential have valuations at least $a^2 m s-v_q(m)$, since $v_q(z)=a^2s$. For $a>1$ there is no linear term in $w$ since $a^2\ge41^2$. The phase for these higher terms may depend on the mixed subgroup.

All logarithms converge since $s\ge1/6>1/(q-1)$. Every term except the étale first term has valuation at least $7s$. For the étale terms this follows from $m\ge7,\ m=1\bmod6$ and $(m-7)s\ge v_q(m)$: if $v_q(m)=v\ge1$ then $m\ge q^v\ge7+6v$. For mixed terms use $(a^2m-7)s\ge v_q(m)$ also at $m=1$. Torsion forces the logarithm of the signed sum to vanish. It follows that
$$
     \frac{d}{n}=6s
         \le \sum_{p\in S}v_q(\sigma_p(S_p))
         \le \sum_{p\in S}v_q(N_p).                             \tag{5}
$$
For the last inequality each field is unramified at $q$; its integral element has nonnegative valuations, with residue degrees at least one in the norm. The nonvanishing and cap on $N_p$ are proved in the prime-neighbor theorem. No degree of a compositum multiplies the right hand side. Applying (5) at each $q\mid H$ proves (1). Also each $D_p$ is trivial on the decomposition group at $q$: that group stabilizes the original multiplicative $p$-line in the Tate model even under a quadratic twist, and $h_p$ is nonzero on that line. This proves the claimed splitting.

## 3. Every character in the indicated multiquadratic field

For every pole $q$, $P\mid(q-1)(q+1)$ since $q=\pm1\bmod p$ for every $p\in T$. Hence $\log q>\tfrac12\sum_{p\in T}\log p$. Take any nonempty $S\subseteq T'$. Since $n$ is prime to $r_*$ and $P\mid d$,
$$
  \frac1n\log H\ \ge\ r_*\log q
     >\frac{r_*}{2}\sum_{p\in T}\log p
     >\frac14\sum_{p\in S}(p-1)\log(p+1)
     \ \ge\ \log\prod_{p\in S}N_p .                             \tag{6}
$$
The penultimate strict inequality uses $p+1<p^2$. Thus (1) forces $Y_S$ to be nontorsion for every such $S$, without a comparison between the relative sizes of the primes or a lower bound on the number of pole factors. Every nontrivial quadratic character of $F'$ is $D_S$ for at least one nonempty subset. Scale $B_{-1728/\Delta}$ to $B$ over $L$ by $(x,y)\mapsto(u^2x,u^3y)$, $u=\sqrt[3]\Delta$. The fields $F'$ and $L$ are linearly disjoint (degrees a power of two and one or three, with $F'/\mathbf Q$ Galois). Thus the resulting points are in the distinct nonzero character spaces over $L$. For the trivial character use $(c_4,c_6)$, of infinite order by the cross-prime theorem. Every rational irreducible representation of the elementary abelian group $\operatorname{Gal}(LF'/L)$ is one-dimensional. Taking one vector per character proves (2).

The bound needs a genuine pole to pay (6); integrality of $J$ supplies no such local valuation. In particular (2) does not give an absolute bound on the rank of these curves over the indicated varying fields. Its assertion is the presence of *every* character in one subgroup for the same curve, beyond the occurrence of individual generator characters.


## Root verification

The source is commit `9c808b1a81fd7efb627311a66bb8d3755cc55338`, blob `3bc8127d6b1c7453d78aa7b765a6282bd9d7e38d`. Root independently read its complete 11,794 characters and checked the general-level eta section, the actual quotient differential, the mixed local subgroups, the CRT coefficient, and the exact prime-by-prime norm inequality. The eta criterion used here is the general-level criterion already checked in the prime-neighbor proof, not a prime-level-only assertion.

For a mixed subgroup with multiplicative part of order $a$ and remaining order $e=n/a$, the parameter has valuation $a/e$ times that of the source Tate parameter. Thus after $Q=w^{6n}$ its sixth root has valuation $a^2v_q(w)$. The factors $a^4,a^6$ in the quotient invariants cancel the factor $a^2$ in its sixth root. Any remaining sixth-root phase is a unit, so it cannot contribute to the coefficient of $w$. In the fully étale terms the CRT character is nontrivial at every prime factor of $n$; none of its frequencies is zero.

The norm in (1) is a product of the individual $N_p$. Each chosen embedding at a pole costs at most the valuation of its own individual norm, and all other valuations of that integral element are nonnegative. Taking a norm in the entire compositum is unnecessary and would weaken the argument. For a genuine pole, $P\mid q^2-1$ gives the strict logarithmic inequality in (6), even when different original primes select different Tate signs.

The splitting of $D_p$ at a genuine pole is read from the actual multiplicative line, which is stable even for a nonsplit Tate twist. The sign of that line is nonzero; its Galois transformation law therefore makes the full local quadratic character trivial. The regular representation conclusion uses one nontorsion vector for each distinct character, together with the original rational nontorsion point for the trivial character. It does not require independence of the $D_p$ as generators, and it supplies no uniform upper bound for the rank.
