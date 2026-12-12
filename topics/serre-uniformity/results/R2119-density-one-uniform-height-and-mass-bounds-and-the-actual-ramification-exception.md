# Density-one uniform height and mass bounds and the actual ramification exception

**Theorem (proved).** There is a set $\mathcal P$ of rational primes of relative natural density one and an absolute effective constant $C$ such that for **every** actual non-CM nonsplit-normalizer point of sufficiently large level $p\in\mathcal P$ with odd integral invariant,
$$
                                    h(J)\le C p^4.                      \tag{1}
$$
The same estimate holds with arbitrary integral invariant except possibly under all four conditions
$$
 \boxed{\quad p\equiv3\bmod4,\quad v_2(J)\ne0,\quad a_0=1,\quad
                 \exists q\mid d:\ q\equiv1\bmod p .\quad}              \tag{2}
$$
Here $a_0$ is the actual real label $c^2/2^t$ from the signed comparison and $-d$ is the fundamental discriminant of the actual Cartan character field.

More generally take $J=A/B^p$ reduced, $B$ square and $p\in\mathcal P$, outside (2). For every fixed integer $r\ge1$ and all sufficiently large such $p$ there are $r$ independent split directions on a common base for the point. With $H=h(J)$, $H_v=\log^+|J|_v$ and $0<\delta\le1/4$, these give
$$
 \begin{split}
        &H\le C\delta^{-2}p^4,\quad\text{or}\\
        &\max_v H_v\le(2^{-r}+\delta)H,\qquad
                \omega(B)+1\ge(2^{-r}+\delta^2)^{-1}.                   \tag{3}
 \end{split}
$$
In particular on any such sequence with $H/p^4\to\infty$ the largest individual mass is $o(H)$ and the number of different true poles tends to infinity. The set $\mathcal P$ is independent of the curves and of $r$.

## 1. Forcing a faithful character

Write $s=(p-1)/2=Nm$, $N$ a power of two and $m$ odd. Use $G=G_2\times G_o$ of order $s$ and the parity function $h_0$ and its sum $h_N$ over $G_2$ in [the small-support lemma](R2119-a-fourth-power-bound-for-all-integral-points-in-explicit-prime-progressions.md). Suppose $m>1$. For each prime $l\mid m$ choose $b_l\in G_o$ of order $l$. Then
$$
                     P_m=\prod_{l\mid m}(1+b_l)\in\mathbf F_2[G_o]
$$
where the product is over the distinct primes. Its $2^{\omega(m)}$ terms are distinct by the direct product of the subgroups. On characters the multiplier is nonzero **exactly** for faithful characters of $G_o$. Indeed a nontrivial kernel contains some subgroup of prime order. Consequently if
$$
                   u=N2^{\omega(m)},\qquad p>(2u)^u,                    \tag{4}
$$
there exists a faithful character in the support of $h_N$. Otherwise $P_m h_N$ vanishes, whereas its expansion is a sum of $u$ distinct translates of $h_0$ and cannot even be constant by that lemma. The character also has $\widehat U_o(\psi)\ne0$ and $\psi(\bar2)\ne1$ by the projection formula there.

## 2. Producing many directions

Suppose there is a divisor $k$ of $m$ which is a product of $j$ distinct odd primes, with
$$
                               p>(4Nk)^{2Nk}.                           \tag{5}
$$
For $N\ge2$ the progression theorem in the small-support reference gives at least $b(k)-1\ge2^j-1$ independent split directions. The count uses the whole sum of the matching spaces with one order equation. This requires no ordinary hypothesis.

Let $N=1$ and $a_0\ne1$. Take a subgroup $C_0$ of the order-$k$ subgroup of $G$ with $a_0\notin C_0$, retaining at least $j-1$ prime factors in its order. In fact if $a_0$ is in the larger subgroup, remove a prime dividing its order. Put $h_*=(1+T_{a_0})h_0$, with $T_a h(x)=h(ax)$. The translates $T_b h_*$ for $b\in C_0$ are independent modulo constants. Any nonempty sum uses distinct translates of $h_0$ on two disjoint cosets, at most $2k$ terms, so this follows from (5). The regular module of $C_0$ thus occurs modulo constants. As in §2 of the progression theorem, this gives at least $2^{j-1}$ distinct Frobenius orbits on $G$ in the support of $h_*$, by distinguishing the orders of the restricted characters. Each gives a match by the one-sided calculation in §3 there and the actual-label version of [the odd quotient theorem](R2119-split-lifts-and-simultaneous-pole-balance-on-the-maximal-odd-quotient-at-every-prime.md), since its character has $\psi(a_0)\ne1$. This leaves at least $2^{j-1}-1$ split directions on the original base.

It remains to consider $N=1$ and $a_0=1$. Then $v_2(J)\ne0$ by the CM comparison and nonperiod theorem, as used in §1 of [the faithful-orbit calculation](R2119-a-faithful-character-and-a-fourth-power-bound-in-the-odd-ordinary-progressions.md): at an odd ordinary point there is always a character with $\psi(a_0)^2=\psi(7)^{\pm1}\ne1$. Use (4) and take a faithful $\psi$. Its orbit has size at least $\log_2(s+1)$ since $s$ divides $2^f-1$. If no $q\mid d$ has $\psi(q)=1$, all $f$ directions are available on [the actual oriented twist](R2119-inactive-signed-colors-split-the-real-cusp-on-the-actual-oriented-twist.md).

Otherwise a prime $q\mid d$ satisfies $q\equiv\pm1\bmod p$ by faithfulness. Necessarily $q$ is odd and $q\nmid pB$, since $p$ is unramified in the Cartan field and all poles split in the real quadratic field of discriminant $pd$. At $q$ reduce the [norm minus p identity](R2119-an-element-of-norm-minus-p-in-the-real-quadratic-field-of-the-actual-cartan-twist.md)
$$
                              dY^2-pX^2=4 B^{(p^2-1)/12}.
$$
It gives $(-p/q)=1$, or $(q/p)=1$ by quadratic reciprocity. Thus $q\equiv1\bmod p$ since $p\equiv3\bmod4$. This gives exactly the necessary exception in (2).

In each successful case the directions are on one base and the single-cover estimates have absolute constants for all linear combinations. By [the period theorem](R2119-simultaneous-vanishing-on-a-cusp-orbit-and-a-height-bound-by-the-character-period.md) or §4 of the oriented-twist theorem, outside the height bound in (3) all nonconstant Fourier coefficients of the normalized mass distribution on $\mathbf F_2^r$ have absolute value at most $\delta$. Fourier inversion bounds each label mass by $2^{-r}+\delta$, and Parseval bounds the sum of their squares by $2^{-r}+\delta^2$. Cauchy's inequality gives the support bound. Taking $r=1$, $\delta=1/4$ proves the integral assertion after increasing the constant.

## 3. The set of primes

We give details that ensure both (4) and an unbounded supply of prime factors in (5) along one density-one set. First, outside a set of relative density zero,
$$
             2^{\omega(p-1)}\le(\log p)^{0.9},\qquad
             N\le(\log p)^{0.04}.                                      \tag{6}
$$
For the second assertion bound the upper relative density for $N\ge2^b$ using $p\equiv1\bmod2^{b+1}$ and then let $b$ tend to infinity. For the first, let $z=5/4$. For each $n\le X$, at least half the total weight of $\sum_{d\mid n}\mu^2(d)(z-1)^{\omega(d)}=z^{\omega(n)}$ lies at $d\le\sqrt X$. Indeed a random divisor under these weights includes each distinct prime independently with probability $(z-1)/z<1/2$. It is stochastically bounded by a uniform squarefree divisor of the radical, for which complementary pairs give the claim. The Brun–Titchmarsh bound of H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), pp. 119–134, thus gives
$$
 \sum_{p\le X}z^{\omega(p-1)}
 \le 2\sum_{d\le\sqrt X}\mu^2(d)(z-1)^{\omega(d)}\pi(X;d,1)
 \ll \frac{X}{\log X}\prod_{l\le X}\left(1+\frac{z-1}{l-1}\right)
 \ll \frac{X}{\log X}(\log X)^{z-1}.
$$
The last product is over primes and uses the Mertens estimate for reciprocal primes. On $\sqrt X<p\le X$ a violation of the first part of (6) contributes $\gg(\log X)^{0.9\log z/\log2}$, whose exponent exceeds $z-1$. This proves (6) by the prime number theorem. In particular $u\le(\log p)^{0.94}$ there, sufficient for (4).

For each fixed $j$ the primes admitting (5) with $j$ distinct factors have relative density one. In fact among any fixed finite list of distinct odd primes $l$, the conditions $p\equiv1\bmod l$ have joint limiting law of independent events with probabilities $1/(l-1)$ by the Chinese remainder theorem and the prime number theorem in fixed arithmetic progressions. Their count has variance at most its mean, which goes to infinity as the list grows. Thus the upper density with fewer than $j$ successes can be made arbitrarily small. Products of $j$ primes in the fixed list are bounded, so (6) suffices for (5) at large $p$.

Finally let $E_j$ for $j\ge2$ be the failure set of (6), (4), $m>1$ or existence in (5) with at least $j$ factors. Each has relative density zero and these sets are increasing. Choose increasing cutoffs $X_j\to\infty$ so that for every $X\ge X_j$ the proportion of $E_j$ up to $X$ is at most $1/j$. Discard the primes in $E_j$ in each interval $[X_j,X_{j+1})$. Up to any $X$ in this interval all discarded primes beyond the first cutoff belong to $E_j$, so the retained set has relative density one. On this set the dimensions of §2 outside (2) tend uniformly to infinity. This proves the theorem.

The density assertion is about levels. In particular it cannot eliminate an isolated sequence of exceptional primes. Even on the retained levels the theorem still allows a polynomial height window, or many poles carrying individually small masses.
