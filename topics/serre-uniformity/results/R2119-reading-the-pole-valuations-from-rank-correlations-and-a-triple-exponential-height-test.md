# Reading the pole valuations from rank correlations and a triple exponential height test

**Theorem (proved).** Use the notation of the [joint corank law](R2119-the-joint-two-infinity-selmer-law-over-all-actual-cartan-fields-and-simultaneous-sha-transport.md). Write $n=\prod p^{e_p}$, $m=|X|$, $B$ for the positive denominator of $j$ in lowest terms and $t$ for the number of poles whose Frobenius $v_q$ in $X^*$ is nonidentity. Define the observable signed correlations of the two-infinity Selmer coranks
$$
                C_\xi=\mathbf E_d (-1)^{b_d(1)+b_d(\xi)}
                                  \qquad(\xi\in X).
$$
All are nonzero rational numbers. For each $v\in X^*\setminus\{1\}$ the distribution determines the positive rational number
$$
                  R_v=\prod_{q:v_q=v}\frac{q-1}{q+1}.
$$
More precisely for each selected prime $p$ we have the exact identity
$$
  \sum_{q:v_q=v}\operatorname{ord}_p(q-v(\varepsilon_p))
       =-\frac{2v(\varepsilon_p)}m
                \sum_{\xi\in X}v(\xi)\operatorname{ord}_p(C_\xi).             \tag{1}
$$
In particular this detects whether each nontrivial type occurs, even when products from different types cancel in a single correlation.

There is a distinguished $\lambda_0\in X^*$ such that the slope in the joint law satisfies
$$
     \Pr(\lambda_d\ne\lambda_0)\ll
       \frac{m-1}{\sqrt n}
       +\frac{m-1}{\varphi(n)}(1+\log\log(t+3)).                            \tag{2}
$$
If $m=2$ the first denominator may be replaced by $n$. Consequently if no individual slope has mass greater than $1-\delta$, for fixed $\delta>0$ and sufficiently large $n$ depending on $\delta$, then for an absolute $c>0$,
$$
   t\ \ge\ \exp\exp(c\delta\varphi(n)/m), \qquad
   B\ \ge\ \exp\exp\exp(c\delta\varphi(n)/m).                               \tag{3}
$$
The same estimates apply when the choice of exceptional primes depends on the original curve, with the twist density taken for each original curve separately.

## Inverting the correlations

By (2) of the joint law,
$$
              |C_\xi|=\prod_{v\ne1:\ v(\xi)=-1} R_v .
$$
The local factors are nonzero since the poles are odd. Take logarithms, multiply by $v(\xi)$ and sum over $\xi$. Orthogonality gives
$$
               \log R_v=-\frac2m\sum_\xi v(\xi)\log|C_\xi| .
$$
The same calculation works with each prime valuation in place of the logarithm. For every $q$ in the indicated type,
$q\equiv v(\varepsilon_p)\bmod p^{e_p}$ by the [local calculation](R2119-selmer-intersection-at-all-true-poles-and-an-every-digit-rank-bound.md). Thus precisely one of $q-1,q+1$ is divisible by $p$. Its valuation contributes with sign $v(\varepsilon_p)$ to $\operatorname{ord}_p R_v$. This proves (1).

## Concentration

Take $\lambda_0$ to be the product of $v_q$ over the poles with unramified original Tate character. For each pole, the indicator in the joint law differs from its original value only if $q\mid d$, with probability $1/(q+1)$. By a union bound the left side of (2) is at most $\sum_{v_q\ne1}1/(q+1)$.

Fix a nonidentity type. All its primes occupy a single reduced residue class modulo $n$ by the Chinese remainder theorem, and satisfy $q^2\equiv1\bmod n$. Thus $q\ge\sqrt{n+1}$. For $m=2$ the one nonidentity type gives $q\equiv-1\bmod n$. At most two primes of the type are $\le2n$, accounting for the first term in (2).

For the larger primes of this type in increasing order $q_k$, one has $q_k\ge kn$. The Brun–Titchmarsh inequality at $q_k>2n$ gives
$$
                  k\le \frac{2q_k}{\varphi(n)\log(q_k/n)} .
$$
For $k\ge2$ this implies $q_k\ge k\varphi(n)\log k/2$. Summing the reciprocal estimate for each type and treating the first term by $q_1>2n$ proves (2). Since $m\le2^{\omega(n)}=n^{o(1)}$ and $\varphi(n)=n^{1-o(1)}$, a fixed positive lower bound $\delta$ forces the first inequality of (3), after reducing the absolute constant. Finally $n$ divides the valuation of $B$ at each pole. Indeed at each $p^{e_p}$ the two complementary Tate lines split the torsion extension, so after cancelling the quadratic twist the Tate period is a $p^{e_p}$-th power by Kummer theory. Its valuation is the pole order. Therefore $\log B\ge nt\log 2$, giving the second inequality, with the same constant after shrinking it if needed.

When all poles are split in $M$, the slope is identically trivial and this test gives no growth. Even when the slope concentrates at a nontrivial value, the joint law permits that behavior.
