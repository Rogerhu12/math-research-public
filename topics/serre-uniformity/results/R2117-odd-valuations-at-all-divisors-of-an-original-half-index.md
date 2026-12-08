# An odd valuation at every nonintegral divisor of the original half index

**Proved.** Use the original negative-square half of the [square-endpoint theorem](../notes/2026-12-08-square-endpoints-at-every-original-half-index.md), with $p>37$. For $P_-$ write $b$ for the tested endpoint and $N$ for the absolute value of its odd index. For $P_+$ switch $a,b$. On $E:y^2=x^3+3x$ take $G=(1,2)$. Write $B_d^*$ for the positive denominator square root of the abscissa of $dG$ in the model scaled by $(9,27)$, so the scaled point is $(9,54)$ on $y^2=x^3+243x$. The input from the original half is $B_N^*=b^p$, with $(b,6)=1$. Then, for **each** positive divisor $d\mid N$ other than $1,3$, there exists a prime $q\mid b$ such that
$$
  \operatorname{ord}_{E(\mathbf F_q)}(\bar G)\mid d,\qquad
            v_q(b)\not\equiv v_q(N/d)\pmod 2.                       \tag{1}
$$
In particular, when every prime in $\gcd(b,N/d)$ has even valuation in $N/d$, a prime in the actual order block $\{q\mid b:\operatorname{ord}(\bar G)\mid d\}$ has **odd** valuation in $b$. At $N=3r$ with $3\nmid r$ this excludes a square in the prime-to-three-order block $b_0$, regardless of the exponents in $b/b_0$.

Here is a simultaneous consequence that allows odd valuations in $N/d$. Put
$$
 \mathcal R=\{r\ge5:r\text{ prime},\ r\mid N\},\qquad
 \mathcal B=\{q:q\mid b,\ v_q(b)\text{ odd}\}.
$$
Let $\mathcal I$ be the subset of $\mathcal R$ consisting of primes $q$ with
$$
 q\mid b,\quad v_q(b)\text{ even},\quad v_q(N)\text{ odd},\quad
               \operatorname{ord}_{E(\mathbf F_q)}\bar G
                        \text{ a prime in }\mathcal R.               \tag{2}
$$
Then
$$
 \#\mathcal B\ \ge\ \#(\mathcal R\setminus\mathcal I).
                                                                    \tag{3}
$$
More precisely, the primes of $\mathcal R$ are partitioned into strictly increasing paths, each ending in a distinct witness in $\mathcal B$. Here the terminal witnesses are labels in a separate copy of the support of $b$, even when their rational primes also divide $N$. Each initial prime in $\mathcal R\setminus\mathcal I$ begins its own path. Every step with source $r$ and target $q$, including the last witness, satisfies $2r\le(\sqrt q+1)^2$ and $q>r$. All targets are actual primes of $b$, in particular $q\equiv(-3/q)\pmod p$, $q\ge2p-1$. Thus the count in (3) includes, for example, every prime divisor $r\ge5$ of $N$ outside the residue classes $\pm1\bmod p$, and every such divisor below $2p-1$. If $\gcd(N,b)=1$, every $r\in\mathcal R$ has its own odd-valuation prime in $b$ whose reduction order is exactly $r$.

## The curve calculation at every divisor

The [fixed-point factorization, equations (3)–(5)](../notes/2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md) supplies the needed input for **all** the divisors, without a perfect-power assumption on $B_d^*$. To see why, if a prime divides $B_d^*$, the point is in the formal group on the scaled integral model and remains there under multiplication by $N/d$. Consequently this prime divides $B_N^*=b^p$ and is at least five. In particular $(B_d^*,6)=1$. The rational two-isogeny descent on $G$ shows that the scaled abscissa is a rational square $(A/B_d^*)^2$ in lowest terms, and
$$
 C_0^2=A^4+243(B_d^*)^4,\qquad A>0 .
$$
For $B_d^*=1$ the positive factor pairs of $243$ in $(C_0-A^2)(C_0+A^2)$ give $A=3,11$. The points are precisely $\pm G$ and $\pm 3G$ on the scaled model. The point $G$ is nontorsion: for example $x(2G)=1/4$ on the integral short unscaled model, so Lutz–Nagell excludes torsion. Thus $B_d^*>1$ for all the stated $d$.

The same factorization gives positive coprime integers $x_d,y_d$ with $B_d^*=x_dy_d$ and
$$
         3^j x_d^4-y_d^4=2z_d^2,\qquad j=1\ \text{or}\ 5 .
$$
In detail, for $t=v_3(A)=0,1$ one splits $(C_0\pm A^2)/3^{2t}$; the two odd factors are coprime, and the larger one is divisible by $3$. This gives $j=5-4t$ and $z_d=A/3^t$. If $B_d^*$ were a square then $x_d=X^2,y_d=Y^2$ with $X,Y>0$ coprime. Now $2(z_d/x_d^2)^2=3^j-(Y/X)^8$. The two rational-point calculations in the square-endpoint theorem, which are statements about all rational parameters, force $Y/X=1$, and then $B_d^*=1$. We have proved that $B_d^*$ has some prime $q$ of odd valuation. This deduction does not require either individual factor to be nonsquare.

## Exact local lifting and distinct terminal primes

For this $q$, reduction of $E$ is good since $q\ge5$, and the change of scale is a $q$-adic unit. At all such primes $q\mid B_d^*$ is equivalent to $\operatorname{ord}(\bar G)\mid d$. At a point reducing to the identity, the usual formal parameter $-x/y$ has valuation $v_q(B_d^*)$. The formal logarithm is valuation preserving on $q\mathbf Z_q$: its linear coefficient is one and the integral differential giving it has higher integral terms of strictly larger valuation there. Multiplying its value by $N/d$ therefore proves the exact identity
$$
               v_q(B_d^*)=p\,v_q(b)-v_q(N/d).
$$
Taking parity, using odd $p$, proves (1). For $d=N/3$, the multiplier is prime to $b$ and the order dividing $d$ is exactly the prime-to-three condition among the orders at $q\mid b$, since each divides $N$ and $9\nmid N$ in the tripled branch. The [original tripling identities](../notes/2026-12-08-the-two-pole-products-in-the-tripling-at-an-original-half.md) already establish $B_{N/3}^*=b_0^p$ and $N/3>1$ in that branch.

For each $r\in\mathcal R$ choose one witness to (1) at $d=r$. Its order is exactly $r$, since $G$ is an affine integral point at $q$. The order of $E(\mathbf F_q)$ is divisible by $2r$ because $r$ is odd and $(0,0)$ is a rational nonidentity two-point. Hasse gives $2r\le(\sqrt q+1)^2<2q$ for $q\ge7$. Here every $q\mid b$ has $q\ge2p-1$ by the original pole congruence and the [fixed-level half calculation](../notes/2026-12-08-the-five-isogeny-and-the-fourth-power-bound-for-each-original-pole-factor.md). In particular $q>r$. A fixed prime $q$ can witness at most one prime $r$ because its reduction order is unique.

If $v_q(b)$ is odd, end the path with witness $q$. Otherwise (1) forces $v_q(N/r)$ odd. Since $q>r$, this says precisely that $q\mid N$ to odd order. Thus $q$ is a vertex in $\mathcal I$ and we continue at $q$. The strict increase makes an infinite continuation impossible in the finite set $\mathcal R$. The uniqueness of reduction order gives indegree at most one at each vertex and prevents repetition of terminal labels. The resulting paths cover $\mathcal R$; the vertices outside $\mathcal I$ have no incoming edge. Counting their distinct terminal witnesses proves (3). This argument allows the primes of $\mathcal R$ and the odd part of $b$ to vary.


## Root verification and factor orientation

The complete source was read at immutable commit `42e4e1e164a1cebe6dbff249877683469db7b9b8`, blob `00f4823eadd5492cef85b1a27b296a8be673d061`. The root checked the all-divisor quantifier, the exact formal-group valuation identity, and the injectivity of terminal labels. The two genus-two rational-point classifications used above are given with their complete certificates and primary references in [the formal square-endpoint result](R2117-no-square-endpoint-at-any-original-half-index.md).

Here is an explicit check of the orientation in the factorization. Since `B_d^*` is odd, the square equation modulo 16 forces `A` odd. At 3 it forces `v_3(A)=0` or `1`; otherwise the right side would have odd valuation 5. After dividing each factor `C_0±A²` by `3^{2t}`, where `t=v_3(A)`, their product is `3^{5−4t}(B_d^*)^4`, their difference is `2(A/3^t)²`, and they are coprime positive odd integers. Hence the factors are `3^j x^4` and `y^4`, with `j=5−4t∈{1,5}`. The former must be the larger: if the latter were larger, their difference would be `1−3^j≡14 (mod 16)`, whereas twice the square of the odd integer `A/3^t` is `2 (mod 16)`. This supplies the orientation used for every divisor, independently of any perfect-power hypothesis at that divisor.

The index set, the endpoint support and its parity pattern can all grow. The theorem bounds the number of actual odd-valuation primes using an actual increasing-path decomposition; it supplies no upper bound on that support and does not force a rational half for inputs where none has been established. These remaining quantifiers stay in [open.md](../open.md) and [GAPS.md](../GAPS.md).
