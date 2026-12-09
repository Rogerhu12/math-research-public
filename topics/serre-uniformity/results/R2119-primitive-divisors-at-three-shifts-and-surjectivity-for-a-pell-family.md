# Primitive divisors at three rational shifts and an explicit family with surjective residual representations

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。height_recover 冻结源 `70aa518782068d52babfe35afa49387f18a70f27`（10701字符）；root、auxiliary_orbits 全文独立复核。该 Pell 族已有某个有效绝对界；本结论将它加强到每个 $p>37$ 全满，并给三个新位移的全部有限本原指标。此精确改进不计作主目标“存在某个绝对界”的新覆盖范围。

Let $J=A/D$ be in lowest terms, $D>0$. In a quadratic field, or in the split case over $\mathbf Q$, put

$$
 u+u^{-1}=2-J/432,\qquad F=\mathbf Q\big(\sqrt{J(J-1728)}\big).

$$
If $F$ is quadratic then $\bar u=u^{-1}$. For $h=3,4,6$ put $c_3=1296,\ c_4=864,\ c_6=432$. Here $c_4$ is a shift, not the Weierstrass invariant. Write $\chi_F$ for the quadratic character, with value 1 in the split case.

We give a finite criterion which rules out each exceptional coefficient prime $p>37$ in an explicit infinite family. For every $m\ge1,\ j\in\mathbf Z$, take

$$
 U+V\sqrt{57}=(8+\sqrt{57})^m(151+20\sqrt{57})^j.
 \tag{1}

$$
Then every elliptic curve over $\mathbf Q$ with invariant $1728U^2/(U^2+19V^2)$ has surjective mod-$p$ representation for **every $p>37$**. An integral model with this invariant is

$$
 E_{U,V}: y^2=x^3+57U^2 x+722U^2V.
 \tag{2}

$$
The invariants are nonintegral and the family contains infinitely many distinct geometric isomorphism classes. No assertion of uniformity over all rational curves follows.

## 1. Every nontrivial divisor gives one prime in each shifted numerator

Suppose $D>1$, $u=\gamma^n$ with $\gamma\in F^\times$, and all prime divisors of $n>1$ exceed 37. For **each** divisor $e>1$ of $n$ and each $h=3,4,6$, there is a rational prime $r$ satisfying

$$
 r\mid A-c_hD,\quad r\nmid 6D,\quad
 \operatorname{ord}(\gamma\bmod\mathfrak r)=he,\quad
 he\mid r-\chi_F(r),\qquad r\ge he-1 .
 \tag{3}

$$
Here $r$ is unramified in $F$; the order has the same value at both places when $r$ splits. For fixed $\gamma,n$, all $3(\tau(n)-1)$ primes can be chosen distinct, since the orders $he$ are pairwise distinct.

Indeed $\gamma$ is not a root of unity: otherwise $u+u^{-1}$ is a rational algebraic integer and $J$ is an integer. In a quadratic field $\mathrm N\gamma=1$ follows from oddness of $n$. In either case $t=\gamma+\gamma^{-1}$ is rational. Write $B=\operatorname{den}(t)$, positive. The two roots $B\gamma,B\gamma^{-1}$ of $X^2-BtX+B^2$ are integral. Choose $\alpha^2=B\gamma$, $\beta=B/\alpha$, so $\beta^2=B\gamma^{-1}$ and $\alpha/\beta=\gamma$. Both are algebraic integers: each satisfies the monic polynomial $X^4-(Bt)X^2+B^2\in\mathbb Z[X]$. Their product $B$ and $(\alpha+\beta)^2=B(t+2)$ are coprime nonzero integers because $(Bt,B)=1$ and $\gamma\ne-1$.

These are exactly the hypotheses for a Lehmer pair. By Bilu–Hanrot–Voutier, Theorem 1.4, its term of index $he>30$ has a primitive rational prime divisor $r$, coprime to $(\alpha^2-\beta^2)^2$ and to every earlier nonzero term of positive index. At a place over $r$ both $\alpha,\beta$ are units. Indeed $r\mid B$ would force one to be zero modulo the place and the other nonzero, by coprimality of $B,B(t+2)$; in that case the Lehmer term is a unit. The odd and even Lehmer denominators $\alpha-\beta,\alpha^2-\beta^2$ are units here. Hence the first index at which $r$ divides the term is precisely the multiplicative order of $\gamma$ in the residue field. This proves the order assertion. In a ramified quadratic completion conjugation is the identity on the residue field, forcing $\gamma^2=1$ there. At a split or inert prime the norm-one property thus gives $he\mid r-1$ or $he\mid r+1$, respectively; in the rational case use $he\mid r-1$.

Since $\gcd(h,n)=1$ and $e\mid n$, the reduction of $u=\gamma^n$ has exact order $h$. Its trace is respectively $-1,0,1$, and $r\ge he-1>3$; the defining trace identity for $J$ gives (3). In particular $r\nmid D$ as $u$ and its inverse are local units. This argument uses only the finite primitive-divisor theorem. The separate quantitative shifted-numerator estimate gives larger primes and a weighted contribution when $n$ grows.

## 2. A finite test in squareclass $-19$

Take coprime integers $U,V$ with $UV\ne0$, put $S=U^2+19V^2$, and $J=1728U^2/S$. This is the invariant of (2), since $4(57U^2)^3/(4(57U^2)^3+27(722U^2V)^2)=U^2/S$. Its quadratic field is $F=\mathbf Q(\sqrt{-19})$, and one mark is

$$
 u=\frac{V\sqrt{-19}+U}{V\sqrt{-19}-U}.

$$
The primes 2 and 3 are inert, by the discriminant $-19$. The Minkowski bound $2\sqrt{19}/\pi<3$ and inertness of 2 give $h_F=1$; the only units of $F$ are $\pm1$. Here $v_2(S)=2$ if both $U,V$ are odd and $0$ otherwise, and $v_3(S)=0$. Consequently $v_2(J)\ge4,\ v_3(J)\ge3$. If $J$ were integral, $0<J<1728$ would give $J=432,864,1296$. Their respective fields $\mathbf Q(\sqrt{J(J-1728)})$ are $\mathbf Q(\sqrt{-3}),\mathbf Q(i),\mathbf Q(\sqrt{-3})$. Thus $D>1$, so these are non-CM invariants.

For a non-CM original curve and any exceptional $p>37$, the full normalizer alternative and the Tate pole condition give $p\mid v_q(D)$ for every $q\mid D$. More generally, suppose just that $n>1$ has all prime factors $>37$ and $n\mid v_q(D)$ for all $q\mid D$. We verify $u\in F^{\times n}$. Away from $2,3$, a nonpole has integral trace $2-J/432$ and hence $u$ is a unit. At $2,3$ it is a unit by the same trace computation, or by inertness and its norm. At every pole $q$ the two opposite normalized valuations of $u$ are $v_q(D)$ and $-v_q(D)$; indeed a nonsplit place would be fixed by conjugation and give value zero, whereas the trace has valuation $-v_q(D)$. Thus $(u)$ is an $n$-th power as a fractional ideal. Class number one principalizes its root, and the possible remaining sign is an $n$-th power.

For each $e>1$ dividing $n$, (3) now gives exact-order witnesses in the following three integers:

$$
 \begin{array}{c|c|c}
 h & \text{integer divisible by }r_h & he\mid r_h-\chi_{-19}(r_h)\\ \hline
 3& U^2-57V^2 & 3e\mid r_3-\chi_{-19}(r_3)\\
 4& U^2-19V^2 & 4e\mid r_4-\chi_{-19}(r_4)\\
 6& 3U^2-19V^2 & 6e\mid r_6-\chi_{-19}(r_6).
 \end{array}
 \tag{4}

$$
This follows by subtracting each of the three shifts; the extra rational constants are supported at $2,3$. Every witness is prime to $6\cdot19S$: for $r>19$ a common divisor of $U^2-d V^2$ (or $3U^2-19V^2$) and $S$ in one of these rows would divide $6\cdot19UV$, which is incompatible with primitivity. Consequently, for an exceptional $p>37$ one may intersect the three finite sets of prime divisors of $(r-\chi_{-19}(r))/h$, retaining in row $h$ only primes $r$ of the indicated integer with $h\mid r-\chi_{-19}(r)$. An empty intersection proves surjectivity for every $p>37$. In particular, if the first integer has no prime divisor exceeding $3\cdot41-2$, that row alone suffices. Formula (4) also constrains the numerical denominator exponent without assuming a normalizer. Its role for the original curves is to prove the family exclusion, not to give a separate obstruction after a particular numerical denominator has already passed this test.

## 3. Two independent parameters and comparison with earlier families

In (1) the two algebraic integers on the right have norms 7 and 1. The latter is a unit in $\mathbf Z[\sqrt{57}]$, so negative $j$ are allowed. The two reductions $\sqrt{57}\mapsto\pm1$ modulo 7 send $8+\sqrt{57}$ to 2 and 0, respectively. A rational prime common to $U,V$ would divide $7^m$, and the nonzero reduction rules out 7. Thus $U,V$ are coprime and neither is zero: $U=0$ conflicts with positive norm, and $V=0$ would give equal valuations at the two primes over 7. We have exactly $U^2-57V^2=7^m$. Row $h=3$ excludes all exceptional $p>37$. Equivalently the reduced denominator $D$ already has no common valuation divisor $p>37$. Varying $j\ge1$ at fixed $m$, the ratio of the two real embeddings is strictly increasing and tends to infinity. The quotients $U/V$, and then $J$, are distinct for all sufficiently large $j$.

For any prescribed finite set of rational primes there are infinitely many members with no pole in that set. For each such prime $r\ne7$ both elements in (1) are units in the finite ring $\mathbf Z[\sqrt{57}]/r$; take $m,j$ multiples of their respective orders for all such $r$. Then $U\equiv1,\ V\equiv0\pmod r$ and $S$ is a unit. At 7 the norm identity and primitivity give $S\equiv6V^2\not\equiv0\pmod7$. This quantifier describes the family and does not assert that an individual member passes all numerical Tate tests.

A separate infinite subfamily has $v_{11}(U)=2$. Take $m$ congruent to 2 and $j$ congruent to 0 modulo the respective orders of the two units modulo $11^3$. This retains $U\equiv121,\ V\equiv16\pmod {11^3}$, from $(8+\sqrt{57})^2=121+16\sqrt{57}$. For any integral short equation $y^2=x^3+A_0x+B_0$ with this $J$, the equation for its invariant shows $A_0=57s^2,\ B_0=\pm722s^3 V/U$ for some $s\in\mathbf Q^\times$: its $A_0$-squareclass is 57, and $27 B_0^2/(4A_0^3)=19V^2/U^2$. Thus integrality forces $v_{11}(s)\ge1$, and both $A_0,B_0$ are divisible by 11. In particular this subfamily has no primitive integral short equation and lies outside the earlier restriction that $s$ be supported on $6\cdot19$. Here the valuation of the Weierstrass invariant $c_6=-864B_0$ at 11 is $1\bmod 3$, independent of rational twisting; thus the separate Eisenstein six-line test with cubic $c_6$ does not cover these members. The denominator $S$ is also an 11-adic unit, so $v_{11}(J)=4$. The known positive cubic contact obstruction already deals with the class $p\equiv1\bmod3$ for this particular subfamily. This last observation concerns different members from the finite-pole avoidance assertion if the auxiliary congruences are incompatible.

R2100 already applied the same Bilu–Hanrot–Voutier theorem to the two endpoint orders attached to a genuine root and gave independent families of full residual image. Its class-number mechanism is reused here. What is used in (4) is the primitive **index $he$** for each of three additional rational shifts, with a finite cutoff for all $p>37$; the Pell family uses the order-$3p$ shift. The earlier effective shifted-numerator theorem at fixed $F=\mathbf Q\sqrt{-19}$, $c=1296$, already bounds the exceptional primes absolutely for (1), since $A-1296D$ is supported at $2,3,7$. The contribution here removes the finite unknown range as well: every $p>37$ is excluded. The quantitative weighted mass of shifted primes is a separate statement. Bilu, Hanrot and Voutier, *Existence of primitive divisors of Lucas and Lehmer numbers*, J. reine angew. Math. **539** (2001), 75–122, definitions (1)–(3) and Theorem 1.4. [Institutional record](https://oskar-bordeaux.fr/handle/20.500.12278/166397), [author-uploaded full text](https://www.researchgate.net/profile/Paul_Voutier/publication/2397582_Existence_of_Primitive_Divisors_of_Lucas_and_Lehmer_Numbers/links/559999c308ae99aa62cc6983/Existence-of-Primitive-Divisors-of-Lucas-and-Lehmer-Numbers.pdf).
