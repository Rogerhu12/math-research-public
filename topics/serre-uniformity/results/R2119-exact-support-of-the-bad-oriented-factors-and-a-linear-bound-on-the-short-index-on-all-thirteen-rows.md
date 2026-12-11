# Exact support of the bad oriented factors and a linear bound on the short index on all thirteen rows

Use [the full Pell order and small signed index](R2119-the-full-pell-order-and-a-small-signed-index-at-the-coefficient-prime-on-all-thirteen-rows.md) and [the oriented prime-power calculation](R2119-a-prime-power-order-restriction-on-all-thirteen-aligned-pell-rows-by-counting-singular-branches.md), with all their hypotheses. In particular $m=|n-n_0|$, $r\mid m$, $M=m/r$, $R=\operatorname{ord}_p\gamma$, $H=\log|J|$ and $k=\mathbf Q(\sqrt{-d})$ is the CM field of the row. For $v\mid M$ use
$$
     \alpha_v=\mathrm N_{\mathbf Q(\zeta_r)/k}(\gamma^v-\zeta_r),
                       \qquad N_v=\alpha_v\bar\alpha_v .
$$
As there call a prime of these norms bad if no prime above it in $k$ has a generator in $\mathbf Z+p\mathcal O_k$.

**Theorem.** For some absolute $c_0>0$ every divisor $t$ of $m$ with $r\mid t$ satisfies
$$
                  t\le c_0\log p \quad\Longrightarrow\quad
                  t\ll H/p.                                       \tag{1}
$$
For $H\le c p\log R$ with $c>0$ sufficiently small, take the factorization $m=B L$ in the small signed index theorem. For all $v\mid B/r,\ w\mid L$,
$$
            N_{vw}/N_v\ \text{is integral and has no bad factor}.   \tag{2}
$$
In particular every bad prime divides a norm $N_v$ with $v\mid B/r$, and none divides $L$.

Under the further bound $H\le c' p\log\log p$ for an absolute sufficiently small $c'>0$, one has
$$
              B\ll H/p,\qquad J\equiv J_{n_0\pm B}\bmod p .
                                                                    \tag{3}
$$
In (2) the full bad part of $N_{vw}$ is exactly $N_v$ with multiplicities. Equivalently, for $q\nmid r$ with $r\mid\operatorname{ord}_q\gamma\mid m$, the prime is bad if and only if $\operatorname{ord}_q\gamma\mid B$. The other primes with this order condition have $q\ge dp^2/4$ and their orders contain a prime factor at least $R/2-1$.

## 1. The norms at short divisors

We have $H\gg p$ by the integral height bound. Uniformly over the finite list of rows
$$
        \log N_v=\tfrac12\varphi(r)v\log|\gamma|+O(1)
$$
using the real embedding with $|\gamma|>1$ in formula (3) of the oriented calculation. Every $q\mid N_v$ satisfies $q\equiv1\bmod r$ and has $\operatorname{ord}_q(\gamma^v)=r$ in either split embedding. In particular
$$
        v_q(N_v)=v_q(\gamma^{rv}-1)\le v_q(J-J_0).
$$
The equality follows from the cyclotomic factorization at a primitive root, the inequality from $rv\mid m$ and the local contact in §1 of that calculation. Its bad prime bound therefore gives
$$
                 \sum_{q\ {\rm bad}}v_q(N_v)\log q\ll H/p .         \tag{4}
$$

Any nonbad prime is at least $dp^2/4$, by the imaginary coordinate of a generator of norm $q$ in $\mathbf Z+p\mathcal O_k$. Thus $N_{t/r}$ for $t\le c_0\log p$ with $c_0$ small has only bad prime factors. Its size and (4) give (1). For $H\le c'p\log\log p$ we have $R\gg\log p$ by the norm of $\gamma^R-1$. Hence the factorization $m=B L$ applies and $\log B\ll H/p$ gives $B\le(\log p)^{1/2}$ on shrinking $c'$. Taking $t=B$ proves (3), including the congruence already obtained in the small signed index theorem. All $N_v$ for $v\mid B/r$ have only bad factors in this range.

## 2. Lifting the equality of the bad parts

For each $a\mid M$ write $\alpha_a=\eta_a\xi_a$ by extracting in $\xi_a$ just the nonbad factors with their full multiplicities and generators in $\mathbf Z+p\mathcal O_k$. This is possible by conjugation and unique up to sign for large $p$ since the only units scalar modulo $p$ are signs. The integer $\eta_a$ of $k$ is primitive. Indeed the two polynomials $P$ and $\bar P$ of the oriented calculation have disjoint root sets modulo every $q\mid N_a$, since $q\nmid r$. In formula (3) there they cannot vanish simultaneously, so $\alpha_a,\bar\alpha_a$ have no common prime. This gives primitivity also for the factor $\eta_a$. We have $|\eta_a|\le\exp(O(H/p))$ by (4).

Let $h=3$ for $d=3$ and $h=1$ otherwise. Write $f$ for the function of the oriented calculation, so that
$$
         f(\gamma^a)=(\alpha_a/\bar\alpha_a)^h
                        =(\eta_a/\bar\eta_a)^h\bmod p .
$$
All entries are units at $p$. For $w\mid L$ the small signed index theorem gives $w\equiv\pm1\bmod R/\gcd(R,2)$. Therefore $\gamma^{vw}$ is one of $\pm\gamma^v,\pm\gamma^{-v}$ modulo $p$. The identities $f(-T^{-1})=f(T)$ and $f(T^{-1})=1/f(T)$ give
$$
       (\eta_{vw}/\bar\eta_{vw})^h
                       =(\eta_v/\bar\eta_v)^{\pm h}\bmod p .        \tag{5}
$$
On clearing denominators the difference is an integer of $k$ of absolute value $\le 2\exp(O(H/p))$. Since $R\le p+1$, this is less than $p$ for $H\le c p\log R$ and sufficiently small $c$. The prime $p$ is inert in $k$, so the difference vanishes.

Thus $\eta_{vw}$ has the same norm as $\eta_v$. In detail, take $z=\eta_v$ or $\bar\eta_v$ according to the sign. For $u=\eta_{vw}/z$ we have $(u/\bar u)^h=1$. If $h=3$, every cube root of unity in $k$ is the ratio of a unit and its conjugate. Thus in either case $u$ is a rational number times a unit. Since both integers are primitive that rational number is a sign. This proves equality of the norms.

Finally $N_v\mid N_{vw}$ by the cyclotomic factorization since $(w,r)=1$. Equality of the bad parts gives (2). If a bad prime $q\mid N_v$ divided $L$ then $v_q(N_{vL})=v_q(N_v)+v_q(L)$ by powering $\gamma^{rv}$ at the odd split prime $q$, against (2). Every divisor of $M$ is of the form $vw$ since $(B,L)=1$, proving the assertion about all bad primes.

For $q\nmid r$ with $b=\operatorname{ord}_q\gamma$ satisfying $r\mid b\mid m$, we have $q\mid N_{b/r}$. Conversely $q\mid N_v$ implies $r\mid b\mid rv$. This proves the asserted support under the lower height threshold by §1 and (2). If $b\nmid B$ it has a prime factor of $L$, hence at least $R/2-1$, as claimed.
