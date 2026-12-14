# R3903 — A fourth Euler primitive of the untranslated source with its exact usual-primary denominator primes and an entire correction

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-fourth-euler-primitive-of-the-untranslated-source-with-its-exact-usual-primary-denominator-primes-and-an-entire-correction.md)。以下保留全部证明正文。

# A fourth Euler primitive of the untranslated source with its exact usual-primary denominator primes and an entire correction

Let $G(z)=\sum_{n>0}J_nz^n/n!$ be the fixed rational normalization of the original function on $E:y^2=x^3+225$ in the additive coordinate $dz=dx/(2y)$. Only multiples of six occur. Write $I=(z\,d/dz)^{-1}$ with zero constant, $K=\mathbf Q(\sqrt{-3})$, and $d_p=\operatorname{ord}_X C_p(X)$ for the genuine ordinary unit-restricted trivial tame series. Given $\epsilon>0$, omit a fixed finite set $S$ including the primes below a bound depending on $\epsilon$. There is an explicit rational sequence $u_n$ such that
$$
 B(z)=\sum_{n\ge1}\frac{u_n}{n^4}\frac{z^n}{n!},
 \qquad B-I^4G\ \text{is entire of order at most }2+\epsilon.       \tag{1}
$$
The primes outside $S$ occurring in the denominators of the **Hurwitz coefficients** $u_n/n^4$ are exactly the split primes with $d_p<4$. At each such prime their negative valuations are unbounded. Consequently, if all sufficiently large ordinary primes have $d_p\ge4$, one entire correction of the stated order makes every derivative of $I^4G$ at zero integral outside a fixed finite set. The finite singularities and the monodromy of the analytic continuation are preserved. The reverse implication holds for the particular correction constructed here. A prime in these denominators has finite entire usual $p$-primary group by the [original comparison](../notes/2026-12-13-a-nonzero-first-derivative-reading-of-the-original-primary-obstruction-over-the-eisenstein-integers.md).

The [physical theta inverse](../notes/2026-12-13-a-single-rational-physical-theta-inverse-whose-denominator-primes-are-exactly-all-primes-of-finite-usual-primary-outside-a-fixed-set.md) and [optimal diagonal inverse](../notes/2026-12-13-a-single-rational-diagonal-inverse-of-optimal-gevrey-order-one-half-with-exactly-the-original-jet-denominators.md) impose ordinary power-series coefficient integrality. Here the assertion concerns the derivatives in (1). The [one-step Hecke–Witt transform](../notes/2026-12-10-integral-hecke-witt-coefficients-of-the-original-squared-hermite-sequence-and-an-entire-error.md) concerns the separate squared Hermite sequence.

## Four lower weights in one array

Set $u_n=0$ when $6\nmid n$. Otherwise put $b(n)=n/\operatorname{rad}(n)$ and
$$
 P(n)=\{q\mid n:\ q\notin S,\ q\ {\rm split},\ q-1\nmid b(n)\},
 \qquad L=n/\prod_{q\in P(n)}q .
$$
Thus $6\mid L$. At $q\in P(n)$ let $\pi_q,\bar\pi_q$ be the two CM Frobenius generators of $E$, with $\pi_q$ generating $\mathfrak q$. Take $1\le t_q<q$ inverse to $\pi_q$ in $\mathcal O_K/\bar{\mathfrak q}=\mathbf F_q$. With $M_q=\operatorname{rad}(n)/q$ take $1\le r_q<q^2$ inverse to $M_q$ modulo $q^2$, and set
$$
           \beta_q=1+r_q M_q(\pi_q^2 t_q-1).
$$
This actual endomorphism is zero modulo $\mathfrak q^2$, agrees with $\pi_q$ modulo $\bar{\mathfrak q}$, and is $1$ at every other prime of $K$ above a divisor of $n$. In the last assertion the equality is in the residue field. Its conjugate supplies the other mark.

At each $q\in P(n)$ independently choose a top label or one of $i=0,1,2,3$. The top label has $h_q=q$. The lower label has $h_q=1+i(q-1)/6$. Set $w=L\prod h_q$. For each lower label put
$$
 E_q=\frac{L(6-i)}{6}\prod_{\ell\ne q}h_\ell,\qquad
 a_i=\prod_{0\le j\le3,\ j\ne i}\frac{6-j}{i-j}.
$$
The $a_i$ are integers by Newton interpolation for evaluation at $6$ from $0,1,2,3$. Define
$$
 u_n=\sum_{\text{label choices}}J_w
         \prod_{q\ {\rm lower}}(-a_i)
              \big(\beta_q^{E_q}+\bar\beta_q^{E_q}\big).             \tag{2}
$$
The traces are rational integers. The all-top term is exactly $J_n$. Every input is a derivative of the fixed unshifted function.

## Divisibility at active primes

Fix $p\in P(n)$, let $a=v_p n\ge1$, fix the other labels and expand their traces. Their character factors have the form $V^{h_p}$ with $V\in1+p^a\mathcal O_p$. Each base is $1\bmod p$ and each exponent after removing $h_p$ is divisible by $p^{a-1}$. Write $k=L\prod_{q\ne p}h_q$, so $6p^{a-1}\mid k$. Mark the place where $\pi_p$ has positive valuation and put $b=\bar\beta_p$. Thus $b\equiv\bar\pi_p\bmod p$ is a unit.

Let $v$ be the original unit period for which $\int x^j\,d\nu=e_jv^{-j}J_j$ on the unit-restricted measure, with $v_p(e_j-1)\ge j$ at the occupied positive weights, as in the [physical moment normalization](../notes/2026-12-13-one-rational-window-converges-to-the-actual-quadratic-central-coefficient-at-every-ordinary-prime-and-has-an-explicit-real-harmonic-limit.md). Then $v^{p-1}\equiv\bar\pi_p\bmod p$. Indeed, the unit moments at $6$ and $p+5$ are congruent, while the ordinary invariant derivation satisfies $D^p=a_pD$ on the special fiber and $a_p\equiv\bar\pi_p\bmod p$. The fixed $J_6$ is a unit outside $S$ enlarged by finitely many primes.

For a lower label its positive-valuation contribution from $\beta_p$ vanishes modulo $p^{4a}$ since $2E_p=2k(1-i/6)\ge k\ge6p^{a-1}\ge4a$. We may replace $J_{kh_p}$ by $v^{kh_p}\int x^{kh_p}\,d\nu$ to this precision at all five labels. View the top as $i=6$, so $h_p=p$ and the surviving unit factor is $b^0$. After a common pointwise unit factor, the five integrands are the values at $i=6,0,1,2,3$ of
$$
 W(x)^i,\qquad
 W(x)=V^{(p-1)/6}\left(\frac{v^{p-1}x^{p-1}}{b}\right)^{k/6}
                   \in1+p^a\mathcal O_p .
$$
This holds for each $x\in\mathbf Z_p^\times$. The integer polynomial $Z^6-\sum_{i=0}^3a_i Z^i$ is divisible by $(Z-1)^4$ by interpolation on the binomial polynomials of degrees at most three. Integration against the bounded integral measure gives $v_p(u_n)\ge4a$.

## The uncorrected original branch

If a split $p\mid n$ outside $S$ is omitted, $p-1\mid b(n)\mid w$ and $v_pw\ge a$ for every term. When $d_p\ge4$, each $J_w$ is divisible by $p^{4(1+a)}$ from the original moment formula and $v_p((1+p)^w-1)=1+v_pw$. At an inert $p\mid n$ outside $S$, every $w$ is a multiple of $6p^a$. The invariant derivation satisfies $D^p=0$ on the supersingular special fiber, hence $v_p J_w\ge\lfloor w/p\rfloor\ge6p^{a-1}$. Indeed $D$ preserves the integral ring of functions away from the old poles, where $D^p$ maps into $p$ times that ring. This also gives integrality of the unnormalized $J_j$ at the allowed primes.

Conversely fix a split $p\notin S$, write $L_p=((p-1)!)^2$ and take $n=L_p p^a$, $a\ge1$. Every split $q\mid n$ has $q-1\mid b(n)$ because $(p-1)!\mid b(n)$. Thus $u_n=J_n$. For $d_p<4$ and all sufficiently large $a$ the leading term of the original series gives
$$
      v_p(u_n/n^4)=v_p([X^{d_p}]C_p)+(a+1)d_p-4a .
$$
This proves the asserted support and unboundedness.

## Entire error

Include in $S$ all primes up to $Q$. We have $\log\max(1,|\beta_q|)=O(\log n)$ with an absolute constant since $r_q<q^2$, $M_q\le n/q$ and $|\pi_q^2t_q|\le q^2$. Each lower ratio $h_q/q$ is at most $c_Q=(1+1/Q)/2$. With $j>0$ lower labels one has $w\le c_Qn$ and
$$
 \sum_{q\ {\rm lower}}E_q\log\max(1,|\beta_q|)
       \ll n\log n\,j c_Q^{j-1}/Q\ll n\log n/Q .
$$
The number of terms and fixed interpolation factors contribute $O(n)$ to the logarithmic bound. Since $G$ has positive radius at the origin, $|J_w|\le w! C^{w+1}$. Thus
$$
 \log\left|\frac{u_n-J_n}{n^4 n!}\right|
 \le -(1-c_Q-O(1/Q))n\log n+O(n).
$$
Choosing $Q$ sufficiently large proves (1). This estimate concerns convergence of the exponential generating function. The construction does not bound the ordinary order $d_p$ on an infinite set.
