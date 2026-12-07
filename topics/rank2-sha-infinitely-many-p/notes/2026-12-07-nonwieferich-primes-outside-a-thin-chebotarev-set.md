# A positive-density set of first-digit Fermat quotients after removing a thin Chebotarev set

Put $q_p(2)=(2^{p-1}-1)/p\bmod p$. The following deduction uses the intermediate determinant estimates in [Bachmann's note, December 6, 2026](https://www.henrikbachmann.com/uploads/7/7/6/3/77634444/nonwolstenholmeprimes.pdf). The author lists the note as submitted. We specify the corresponding [formal proofs at commit f4299ce](https://github.com/henrik3141/NonWolstenholmeWieferichLean/tree/f4299ce9096c29d65393aec86c31cfbd94ba0ac7). The density conclusion below is a deduction from those estimates.

**Proposition.** Let $C$ be a fixed Chebotarev set of primes of density $\delta<1/27$, and $G=\{p\notin C:q_p(2)\ne0\}$. For every real $0<a<1$,
$$
\liminf_{X\to\infty}\frac{\#\{p\le X:p\in G\}}{\pi(X)}
\ \ge\
\min\{a(1-27\delta)/72,\ (1-a)(1/8-\delta)\}.
\tag{1}
$$
In particular for $C=\varnothing$, $a=9/10$ gives $1/80$.

**Proof.** An odd prime $p$ is Wieferich when $q_p(2)=0$. Write $\vartheta_H(X)=\sum_{p\le X,p\in H}\log p$. For every $m$ the rational determinant $\Delta_m=\det K_m$ of Bachmann's second matrix has the following properties.

* If $q=24m+1$ is a **Wieferich** prime then $\Delta_m\ne0$. If $6m+6<p<24m$ is Wieferich then $v_p(\Delta_m)\ge d_m(p)=2m-\lfloor p/4\rfloor+\lfloor p/6\rfloor$. See [Main1.lean, det_K1q_ne_zero and padicNorm_det_K1q_W](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich/Main1.lean).
* When $\Delta_m\ne0$ its reduced numerator has logarithmic absolute value at most $(13+o(1))m^2$. Indeed $|\Delta_m|\le(2m)^{2m}(1000m)^{2m}$, the total logarithmic denominator cost is at most $(13+o(1))m^2$, and there is no denominator contribution for $p>6m+1$. These are respectively [Bounds1.lean, abs_det_K1q_le and padicNorm_det_K1q_le](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich/Bounds1.lean), [Asymp1.lean, upper_sum1](https://github.com/henrik3141/NonWolstenholmeWieferichLean/blob/f4299ce9096c29d65393aec86c31cfbd94ba0ac7/NonWolstenholme/Wieferich/Asymp1.lean), and Main1.lean, denBound1_eq_zero.

The total weight $d_m(p)\log p$ on the interval $6m+6<p<24m$, $p\notin C$, is $((1-\delta)27/2+o(1))m^2$ by partial summation from $\vartheta_{C^c}(z)=(1-\delta)z+o(z)$. Indeed $\int_{6m}^{24m}(2m-t/12)\,dt=27m^2/2$, and the integer parts cost $O(m)$. Shifting the lower endpoint by 6 costs $O(m\log m)$, also $o(m^2)$. If $q=24m+1$ is Wieferich, the share on the Wieferich primes is at most $(13+o(1))m^2$ by the nonzero numerator bound. Each weight coefficient is at most $3m/2+1$. This gives
$$
\vartheta_G(24m)\ge ((1-27\delta)/3+o(1))m.
$$

For arbitrary large $X$, inspect $q\in[aX,X]$ with $q\equiv1\bmod24$ and $q\notin C$. If one is Wieferich, choose this $q$ and apply the preceding estimate with $m=(q-1)/24$. We get $\vartheta_G(X)/X\ge a(1-27\delta)/72-o(1)$. Otherwise every such $q$ belongs to $G$. The prime number theorem in progressions and on $C$ give $\vartheta_G(X)/X\ge(1-a)(1/8-\delta)-o(1)$ from this interval. The two alternatives exhaust every $X$. Finally $\#G(X)\log X\ge\vartheta_G(X)$ and $\pi(X)\sim X/\log X$, proving (1).

**Fixed curves and local reduction.** For $d=7,11,19,43,67$ choose the CM curve with rational $j$ corresponding to $\mathbf Q(\sqrt{-d})$ and maximal order. These are five class-number-one fields and $j\ne0,1728$ in each case. For each curve choose once and for all a rational quadratic twist of algebraic rank at least two, which exists by [Mestre's construction as proved by Rubin–Silverberg, Theorem 3.7](https://www.math.uci.edu/~asilverb/bibliography/ranksQt.pdf) and specialization. The twist has the same CM field. Prescribe in advance either ordinary or supersingular reduction for each of the five curves. At large good primes this means split or inert, respectively. The five quadratic characters are independent by the distinct prime discriminants. All five opposite prescriptions therefore hold on a Chebotarev set of density $1/32$. Applying (1) outside that set gives a positive lower density of primes with $q_p(2)\ne0$ and at least one of the five fixed rank-at-least-two curves of the prescribed reduction type. Pigeonholing gives infinitely many such primes for one fixed curve.

**A tame consequence.** Write $2^p-1=\prod_q q^{n_q}$. Every prime divisor $q$ has $\operatorname{ord}_q(2)=p$, so $q=1+pk_q$. Reduction of the factorization modulo $p^2$ gives
$$
\sum_q n_q k_q\equiv 2q_p(2)\pmod p .
$$
For the primes in (1), at least one $q$ satisfies $p\parallel(q-1)$ and the class of $2$ generates $\mathbf F_q^\times/(\mathbf F_q^\times)^p$. This does not determine the complete quadratic coefficient of a Mazur–Tate element. The bounded-depth proposition for other fixed algebraic numbers also does not put them in the first digit.

The usual primary Tate–Shafarevich group requires a further comparison with the original Selmer criterion of a fixed curve. No such comparison is assumed here.

Session Astra-rank2-Sha-405cb21f-20261207.
