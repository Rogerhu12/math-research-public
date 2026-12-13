# R2899 — The full discriminant of the native totally real division field and its exact excess at the original ordinary prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-full-discriminant-of-the-native-totally-real-division-field-and-its-exact-excess-at-the-original-ordinary-prime.md)。以下保留全部证明正文。

# The full discriminant of the native totally real division field and its exact excess at the original ordinary prime

Fix $h\ge1$, $r\ge h+1$, and a sufficiently large strong ordinary prime $q$ for $A:y^2=x^3+225$. Write $K=\mathbf Q(\sqrt{-3})$, $n=q^h$, and take the original norm-one angle
$$
 U=\left(\frac{Q_{q^r}Q_{q^{r-2}}}{Q_{q^{r-1}}^2}\right)^2,\qquad
 Y=U+U^{-1}=\frac ab,\qquad b>0,\quad (a,b)=1.
$$
Assume that $U$ has an exterior valuation prime to $q$. For fixed $r,h$ this holds outside $O_{B,r,h}(X/\log^B X)$ strong primes in $[X,2X]$ for every $B>0$, by the [prime-power sampling and exterior column theorem](../notes/2026-12-12-the-actual-native-kummer-extensions-at-prime-power-indices-and-their-exact-inertia-at-the-ordinary-prime.md). Let $C_n$ be the monic Dickson polynomial specified by $C_n(Z+Z^{-1})=Z^n+Z^{-n}$. Choose any $z$ with $z^n=U$ and set $F=\mathbf Q(z+z^{-1})$. Put $\tau_q=v_q(\Lambda_q^*)$, with infinity allowed, and $v=\min(h,\tau_q)$.

The field $F$ is totally real of degree $n$. Its full positive absolute discriminant is
$$
 \operatorname{disc} F
 =3^{(n-1)/2}
  q^{hn-2\sum_{j=1}^{v}q^{h-j}}
  \prod_{l\mid b} l^{\,n-\gcd(n,v_l(b))}.                             \tag{1}
$$
The denominator $b$ is prime to $3q$ and every $l\mid b$ splits in $K$. In particular the tame part uses the actual reduced denominator of one rational angular trace. Dividing the $q$-part by its value for $\tau_q\ge h$ gives exactly
$$
                 q^{\,2(q^{h-v}-1)/(q-1)}.                            \tag{2}
$$
This calculation uses the maximal rings of integers of the actual fields.

## Degree and the tame primes

The exterior valuation condition implies that $[K(z):K]=n$, since the denominator of the value of $z$ in the value group at that place is $n$. The $n$ possible images of $z$ over $K$ are $z\zeta$ for $\zeta\in\mu_n$. They give distinct values $z\zeta+(z\zeta)^{-1}$: equality for two different $\zeta$ would give $U^2=1$. All are real since $|U|=1$. Hence $C_n(X)-Y$ is irreducible over $K$ and over $\mathbf Q$, $F$ has degree $n$, and $FK=K(z)$. At any finite place of $K$ fixed by conjugation, the identity $U\bar U=1$ gives valuation zero. At a split prime the two valuations are opposite; if nonzero their absolute value equals $v_l(b)$ because the two summands in $U+U^{-1}$ then have distinct valuations. At $q$ the two valuations vanish by the native unit identity.

At $l\nmid 3q$, pass to a maximal unramified extension of $\mathbf Q_l$, which contains $K$ under a local embedding and contains $\mu_n$. In its integers all units have $n$th roots by Hensel's lemma. If the local valuation of $U$ is $t$, the tame inertia therefore acts on the $n$ distinct roots by a translation of order $n/\gcd(n,t)$. There are $\gcd(n,t)$ orbits. The tame discriminant exponent of the degree-$n$ field is the dimension minus the number of inertia orbits on its embeddings, giving the exterior product in (1), including zero exponent when $t=0$.

At $3$, $U$ is a unit and the splitting extension over $K$ is unramified locally. Rational inertia thus has order at most two on all the division data and maps onto the inertia of $K/\mathbf Q$. It fixes $\mu_n$, since $3\nmid n$, and sends $z$ to $\zeta^s z^{-1}$ for a choice of primitive $\zeta\in\mu_n$. On the real roots indexed by $j$ in $z\zeta^j+(z\zeta^j)^{-1}$ it acts by $j\mapsto-j-s$. There is one fixed index and $(n-1)/2$ transpositions. This gives the exponent at $3$ in (1).

## The complete local factorization at the ordinary prime

Choose either embedding $K\hookrightarrow\mathbf Q_q$. Over this completion the étale algebras defined by $C_n(X)-Y$ and $Z^n-U$ are isomorphic via $X=Z+Z^{-1}$, since the map is a bijection on their geometric roots and commutes with Galois. The Teichmüller part of $U$ is an $n$th power and can be removed. The genuine formula at $r\ge h+1$ gives
$$
 \frac{\log_q U}{\log_q(1+q)}
               \equiv12u_B^r\Lambda_q^*\pmod{q^h},\qquad u_B\in\mathbf Z_q^\times.
$$
Consequently the remaining principal unit is $a_0^{q^v}$ with $a_0\in1+q\mathbf Z_q$. If $v<h$, then $v_q(a_0-1)=1$. Set $k=h-v$. There is one local factor for every $j=0,\dots,v$. It is
$$
 E_j=\mathbf Q_q(\zeta_{q^j},w_j),\qquad w_j^{q^k}=a_0\zeta_{q^j},
$$
where $\zeta_1=1$. Indeed $w_j$ recovers $\zeta_{q^j}$, and the powers of primitive $\zeta_{q^j}$ account for the cyclotomic factor indexed by $j$. For $k>0$, the polynomial $(1+T)^{q^k}-a_0\zeta_{q^j}$ is Eisenstein over $\mathbf Q_q(\zeta_{q^j})$. For $j=0$ this uses $v_q(a_0-1)=1$. For $j>0$, $\zeta_{q^j}-1$ has valuation one in that field, and $a_0-1$ has valuation at least $\varphi(q^j)>1$. Every non-leading nonconstant coefficient is divisible by $q$. Thus these factors are fields of the asserted degrees and are totally ramified. For $k=0$ they are the cyclotomic fields themselves. Their degrees sum to $q^h$.

Write $e_0=1$ and $e_j=\varphi(q^j)$ for $j>0$. In the relative Eisenstein extension the uniformizer $w_j-1$ generates the ring of integers, and the derivative at $w_j$ gives relative different exponent $ke_jq^k$. The cyclotomic base has different exponent $d_0=0$ and $d_j=q^{j-1}(j(q-1)-1)$ for $j>0$, by differentiating $\Phi_{q^j}$ at its root. The absolute discriminant exponent of the product of the fields $E_j$ is consequently
$$
 \sum_{j=0}^v (ke_jq^k+q^k d_j)
       =hq^h-2\sum_{j=1}^v q^{h-j}.
$$
Here all residue degrees are one. Subtracting the value at $v=h$ gives (2).

## The square removed from the polynomial discriminant

There is an integer $c\ne0$ with $4b^2-a^2=3c^2$: use $U-U^{-1}\in\sqrt{-3}\,\mathbf Q$ and the squarefreeness of $3$. The homogeneous discriminant of the primitive equation $bC_n(X)-a$ in absolute value is
$$
 n^n b^{n-1}(4b^2-a^2)^{(n-1)/2}.
$$
Indeed the $n-1$ critical points of $C_n$ are $2\cos(\pi j/n)$ for $1\le j<n$ and the critical values $2,-2$ occur equally often. Taking the resultant with the derivative and restoring the leading coefficient gives the formula. Its ratio to (1) is the square of the following positive integer:
$$
 q^{\,\sum_{j=1}^v q^{h-j}}\,
 |c|^{(n-1)/2}
 \prod_{l\mid b} l^{\,((n-1)(v_l(b)-1)+\gcd(n,v_l(b))-1)/2}.          \tag{3}
$$
This also removes any extra apparent ramification at ordinary unit angles where $U$ is very close to $1$ or to $-1$. In the exterior product all the exponents in (3) are nonnegative integers.

The exterior discriminant itself is large for these native fields. The bounded-valuation columns in the cited sampling result have total logarithmic prime weight $\gg_r q^r/(\log q)^{5/6}$ on the same almost-all set. Every one of these places has discriminant exponent $n-1$ once $q$ exceeds the fixed valuation bound. Thus their contribution to $\log|\operatorname{disc}F|/n$ alone is $\gg_r q^r/(\log q)^{5/6}$. A lower bound on the full root discriminant of ordinary size cannot force a positive excess in (2). Infinitely many distinct strong primes with that excess at some depth would give the desired ordinary nonvanishing; formula (1) evaluates the exterior contribution without asserting that conclusion.
