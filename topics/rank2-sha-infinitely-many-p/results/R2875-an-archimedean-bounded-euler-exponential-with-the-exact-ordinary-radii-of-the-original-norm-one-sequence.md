# R2875 — An archimedean bounded Euler exponential with the exact ordinary radii of the original norm-one sequence

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-archimedean-bounded-euler-exponential-with-the-exact-ordinary-radii-of-the-original-norm-one-sequence.md)。以下保留全部证明正文。

# An archimedean bounded Euler exponential with the exact ordinary radii of the original norm-one sequence

Let $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, and let $Q_n\in K^\times$ be the original global norm-one products of [the two multiplicative differences](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md). Put
$$
 b_n=\prod_{d\mid n}Q_{n/d}^{\,2\mu(d)},\qquad
 F_D(X)=\exp\left(\sum_{n\ge1} b_n^D\,\frac{X^n}{n}\right),\qquad
 L_D(X)=X F_D'(X)/F_D(X)
$$
for a fixed nonzero integer $D$. All series have coefficients in $K$, and every coefficient of both $F_D$ and $1/F_D$ has absolute value at most one at either complex embedding. Indeed $|b_n|=1$ and majorizing the exponential coefficientwise gives $\exp(\sum X^n/n)=(1-X)^{-1}$.

Take any sufficiently large strong prime $q=\pi\bar\pi$, $\pi\equiv1\bmod720$, and the embedding at $\pi$. Let $o_q$ be the order of $Z_q^{12}$ in $\mathbf F_q^\times$ and $\tau_q=v_q(\Lambda_q^*)$ the valuation of the actual ordinary derivative with its original clearing. Use $v_q(q)=1$, and write $r_q(H)$ for the convergence radius of $H$ capped at one. Define
$$
 e=\begin{cases}
 1 & o_q\nmid D,\\
 \tau_q+v_q(D)+2 & o_q\mid D,\quad \tau_q<\infty,\\
 \infty & o_q\mid D,\quad \tau_q=\infty .
 \end{cases}
$$

**Theorem.** If $e<\infty$, the first coefficient of $F_D$ outside $\mathbf Z_q$ is at the single index $q^e$, and its valuation is exactly $-1$. The same holds for its reciprocal. Both ordinary convergence radii are exactly
$$
              q^{-1/((q-1)q^{e-1})}.
$$
If $e=\infty$, both series are integral at every index and both capped radii are one. The same statements hold at $\bar\pi$. In particular, without knowing $o_q$ in advance, $D=q-1$ reads the full derivative valuation from one member of this fixed global family.

For every fixed $D\ne0$ the series $L_D$ and its rational trace $L_D+L_{-D}$ satisfy no nonzero linear differential equation with polynomial coefficients over $K$. Thus neither $F_D$ nor $F_DF_{-D}$ is algebraic over $K(X)$.

## The first denominator from the true shells

All $b_n$ are $q$-units because every original $Q_n$ is a unit at a strong prime. For $q\nmid m$ and $r\ge1$ the exact local double difference gives
$$
             b_{q^rm}/b_{q^{r-1}m}
              \equiv Z_{q^r}^{\,12(\mu*a^*)(m)}\pmod{\pi^r}.       \tag{1}
$$
Indeed at each $m/d$ in the divisor product the local factor is the second difference of $Q^2$ in the $q$-direction. At $r=1$ its missing negative-index factor is one. Apply the native identity there and multiply with exponents $\mu(d)$. The prime-power marks $Z_{q^r}^{12}$ reduce to powers of $Z_q^{12}$ modulo $q$. For $r\ge2$ their normalized principal logarithms are $12u_B^r\Lambda_q^*$ modulo $q^{r-1}$, where $u_B$ is a unit. Here $(\mu*a^*)(1)=1$. These are the [two consecutive shell identities](../notes/2026-12-12-two-consecutive-original-shells-generate-the-entire-native-local-image-and-a-nearly-linear-index-for-global-relations.md).

Write $c_n=b_n^D$ and define Euler exponents
$$
 z_n=\frac1n\sum_{d\mid n}\mu(d)c_{n/d},
 \qquad F_D(X)=\prod_{n\ge1}(1-X^n)^{-z_n}.                      \tag{2}
$$
If $o_q\mid D$, equation (1) and the principal logarithm on $1+q\mathbf Z_q$ give
$$
 v_q(c_{q^r m}-c_{q^{r-1}m})
               \ge \min(r,1+\tau_q+v_q(D)).
$$
When $\tau_q$ is finite equality holds at $r=e$, $m=1$, since $v_q(\log_q(1+q))=1$ and the uncertainty in (1) then has strictly higher valuation. At $r=1$ the claim only requires reduction. Grouping the two terms for divisors $d,qd$ in (2) yields, for $r=v_q(n)$,
$$
 v_q(z_n)\ge-\max(0,r-e+1),\qquad v_q(z_{q^e})=-1                \tag{3}
$$
when $e<\infty$. For $e=\infty$ all $z_n$ are integral. If $o_q\nmid D$ all $c_n$ are still units, giving the bound (3) with $e=1$. Also $c_q/c_1$ reduces to $(Z_q^{12})^D\ne1$ by (1), so $v_q(z_q)=-1$.

For integral $z$ both $(1-X^n)^{\pm z}$ have coefficients in $\mathbf Z_q$ by the binomial formula and density of integers. Thus up through degree $q^e-1$ all factors contributing to (2) are integral. The coefficient at degree $q^e$ is an integral term plus $z_{q^e}$, respectively $-z_{q^e}$ for the reciprocal. This proves the denominator assertions, also at all indices in the infinite case.

## One factor determines the entire radius

If $v_q(z)=-k<0$, the coefficient of $X^{nj}$ in $(1-X^n)^{\pm z}$ has valuation $-kj-v_q(j!)$, since every numerator factor has valuation $-k$. Thus either sign has radius $q^{-(k+1/(q-1))/n}$. For (2), the quantity $(k+1/(q-1))/n$ has its unique maximum at $n=q^e$. Indeed by (3), writing $n=q^rm$, it is at most
$$
                 \frac{r-e+1+1/(q-1)}{q^r m}\qquad(r\ge e).
$$
At $r=e,m=1$ there is equality, at $r=e,m>1$ there is a factor $1/m$, and the upper bound for $m=1$ decreases strictly for $r>e$ since $q\ge3$. All other factors and their reciprocals converge as products on a disk of strictly larger radius than the exceptional one. To see this choose a radius strictly between the first and second bounds on the radii, and less than one. There the tails tend uniformly to one since $k\le v_q(n)$ and the binomial coefficient estimate above bounds every nonconstant term by a power of $q^{k+1/(q-1)}\rho^n$, which tends to zero. Multiplying by the convergent inverse of the remaining product would extend the exceptional binomial factor if either full series had larger radius. This proves the formula. Conjugating replaces $D$ by $-D$ and leaves both cases and valuations unchanged.

Under the hypothesis of finitely many successful study primes, all sufficiently large strong $q$ have $\tau_q=\infty$, and the $o_q$ are bounded in probability on that ray by the same [native image theorem](../notes/2026-12-12-two-consecutive-original-shells-generate-the-entire-native-local-image-and-a-nearly-linear-index-for-global-relations.md). Consequently, for every $\epsilon>0$ one fixed $D>0$ gives an everywhere integral $F_D$ and reciprocal at a set of strong primes of relative lower density at least $1-\epsilon$: take a common multiple of the orders up to the corresponding fixed bound. Finite ordinary valuations after their tame order has been cleared would give the intermediate radii displayed above.

## Isolating a pole in every fixed recurrence window

Use an active old unit class $y$ from the [first-possible-index elimination](../notes/2026-12-12-eliminating-exterior-prime-directions-by-genuine-multiples-up-to-a-set-smaller-than-every-logarithmic-density-bound.md). For primes $l=\beta\bar\beta$ with $\beta\bmod720=y$ the index of first possible valuation is $b_l=c l^a$, where $a,c$ depend only on $y$. Write $E(h)=E_{c,y^a}(h)$ in that result, and choose $h_0>0$ with $E(h_0)\ne0$. At any bounded offset $v$ and all sufficiently large $l$ of this type the exact counting formula gives
$$
             v_\beta Q_{b_l+v}=E(v).
$$
All smaller proper-divisor indices of $b_l+v$ are below $b_l$. Hence $v_\beta b_{b_l+v}=2E(v)$ for these large primes.

For any fixed $s$ there are infinitely many positive offsets $u>s$ such that $E(u)=2E(h_0)$ and $E(u-i)=0$ for $1\le i\le s$. Indeed take $u=h_0L$ with $L$ the norm of a strong prime generator and prime to $h_0$. Prescribe for each $i$ a different inert prime $p_i\nmid720 i h_0$ and $h_0L\equiv i+p_i\bmod p_i^2$. These are unit norm conditions at the unramified places. The ray class prime theorem gives infinitely many such $L$. Factoring out one of its two strong generators in the first-slot norm sum doubles the original value at $h_0$, and the indicated odd inert valuations exclude norms at every $u-i$.

Suppose the coefficients $c_n$ obey a recurrence
$$
             \sum_{j=0}^s A_j(n)c_{n+j}=0,\qquad A_s\ne0,
$$
with $A_j\in\mathcal O_K[n]$, after a constant clearing. Choose $u$ as above and take $n=b_l+u-s$. At one of the two primes over $l$, the last term's coefficient $c_{n+s}$ has strictly negative valuation, since $b_{n+s}$ has norm one and a fixed nonzero valuation. At that same prime all earlier $c_{n+j}$ are units. Hence that prime divides $A_s(n)$. For each fixed $u$ this holds at infinitely many distinct $l$, and $b_l$ is divisible by $l$, forcing $A_s(u-s)=0$. Infinitely many $u$ contradict $A_s\ne0$. For the trace the last coefficient $c_{n+s}+c_{n+s}^{-1}$ has strictly negative valuation at both places, and all earlier trace coefficients are integral, giving the same contradiction. The equivalence of these recurrences with differential finiteness is [Stanley, Differentiably finite power series, Theorem 1.5](https://math.mit.edu/~rstan/pubs/pubfiles/45.pdf). Algebraicity of either stated exponential would imply algebraicity of its logarithmic derivative, which is impossible.

There is a quantitative cost at the exterior places. Take a first-power class with $a=1$ in the last argument and one fixed $u$ with $E(u)\ne0$. For one orientation $v$ over every sufficiently large $l$ of this type,
$$
  -\log\min(r_v(F_D),r_v(1/F_D))
        \ \ge\ \frac{2|D E(u)|\log l}{cl+u}.
$$
Indeed $c_{cl+u}$ has absolute value $l^{2|D E(u)|}$ there. On any smaller disk of simultaneous convergence inside the unit disk the two Gauss norms of the reciprocal series both equal one by multiplicativity and their unit constant terms. Therefore $XF_D'/F_D$ also has norm at most one on that disk. The coefficient at $cl+u$ gives the bound. The first-power class occurs with positive prime density, so these exterior losses have divergent sum. In particular the complex coefficient bound and nonalgebraicity alone do not force an intermediate radius at a strong prime. Proving such intermediate radii at infinitely many different strong primes would prove the fixed-curve conclusion.
