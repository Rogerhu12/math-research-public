# Prescribed derivative patterns in the finite-difference reconstruction

**Proved.** The improved reconstruction in [the finite-difference construction](2026-12-10-integerizing-the-first-angular-derivative-by-finite-differences-and-isolating-its-exact-denominator-primes.md) has an exact freedom which matters for its use on the original curve. Its height estimate, known-prime nonzero determinants and divided local integrality do not by themselves constrain which other first derivatives vanish. This is a statement about reconstructed sequences, not about derivative patterns that occur for elliptic curves.

Let $\mathcal P$ be any set of primes greater than three, excluding $89$, and choose any subset $\mathcal G\subseteq\mathcal P$. Retain the original rational ratios $R_n$ only at the known prime $89$, on the indices $90\mid n$. Put
$$
 \mathcal A(n)=\{p\in\mathcal P\cup\{89\}:p+1\mid n\},
 \qquad M(n)=\prod_{p\in\mathcal A(n)}p .
$$
There exists one sequence of positive integers $J_n$, $n\ge1$, with $J_0=0$, having the following properties.

1. At each $p\in\mathcal P$, the values $J_{(p+1)i}$ interpolate an analytic function $J^{[p]}(x)$ on $\mathbf Z_p$ with zero constant term, forward differences $\Delta^kJ^{[p]}(0)\in p^k\mathbf Z_p$, and
$$
 (J^{[p]})'(0)=
 \begin{cases}p,&p\in\mathcal G,\\0,&p\notin\mathcal G.\end{cases}       \tag{1}
$$
2. The original shallow congruence at $89$ holds:
$$
 J_n\equiv R_n\pmod{89^{2(1+v_{89}n)}}\qquad(90\mid n).                \tag{2}
$$
All the nonzero anti-diagonal determinants and exact $89$-Smith exponents in [the linear-window theorem](2026-12-10-a-linear-window-and-an-exact-anti-diagonal-valuation-for-the-original-divided-angular-moments.md) therefore hold for this sequence, with the original fixed constant $c$.
3. The same height estimate holds:
$$
 \sum_{n\le X}\log J_n\le
 \frac{X^2}{2}\sum_{p\in\mathcal P}\frac{\log p}{(p+1)^2}
     +O\bigl(X\log^2(2X)\bigr).                                    \tag{3}
$$
4. The union of the prime divisors of the ordinary rational denominators of
$$
                         \frac{J_n}{(nM(n))^2},\qquad n\ge1,          \tag{4}
$$
is exactly $\mathcal G\cup\{89\}$. Each such prime occurs with unbounded exponent. At every $p\in\mathcal P\setminus\mathcal G$, the function $J^{[p]}(x)/x^2$ is analytic with all its coefficients in $p^2\mathbf Z_p$ and satisfies the short forward-difference bounds used in the cited bad-primary determinant estimate.

## Proof

For $p\in\mathcal P$ let $\beta_p$ be the right side of (1). Use the target sequence $a_p(i)=\beta_p i$. Its first difference is $\beta_p\in p\mathbf Z_p$; every higher difference is zero. These are exactly the difference divisibilities required by the reconstruction, and its derivative is $\beta_p$.

For completeness, write $w_i=i-v_p(i)$, $s_i=\min_{k>i}w_k$ and $e_i=s_i-s_{i-1}$. Then $s_0=1$, $s_i\to\infty$, and $e_i>0$ implies $w_i=s_{i-1}$. At the step $n=(p+1)i$, all earlier values in this progression are already fixed. Impose $p^i\mid d_i$, where $d_i=\Delta^i(J_{(p+1)\cdot})(0)$ has coefficient one on the new integer $J_n$. If $e_i>0$, impose exactly $e_i$ further digits on $d_i/p^i$ so that
$$
 \sum_{k=1}^{i}(-1)^{k-1}d_k/k-\beta_p\in p^{s_i}\mathbf Z_p.         \tag{5}
$$
The induction starts because $\beta_p\in p\mathbf Z_p$. At a step with $e_i>0$ the coefficient of the new quotient has valuation $w_i=s_{i-1}$ and invertible unit part, so there is one residue class modulo $p^{e_i}$. If $e_i=0$, the already achieved precision suffices. Thus the local condition is one residue class for $J_n$ modulo $p^{i+e_i}$.

At $89$ impose (2) when $90\mid n$. At every prime $\ell\mid n$ outside $\mathcal A(n)$ impose $\ell^{2v_\ell n}\mid J_n$. There are finitely many pairwise coprime prime-power moduli at each index. Their least positive simultaneous solution defines $J_n$.

The Newton series $J^{[p]}(x)=\sum_{k\ge1}d_k\binom{x}{k}$ converges analytically on the closed unit disc, since $v_p(d_k)\ge k$. Its derivative is the convergent sum in (5), hence equals $\beta_p$. All its coefficients of degree at least two are in $p^2\mathbf Z_p$: the contribution from index $k\ge2$ has valuation at least $k-v_p(k!)\ge2$. This proves the divided integrality if $\beta_p=0$. If $p\in\mathcal G$, at $i=p^h$ the linear term has valuation $1+h$ and every other term has valuation at least $2+2h$. Therefore
$$
                     v_p(J_{(p+1)p^h})=1+h .
$$
Its exponent in the denominator (4) is exactly $1+h$. At a prime in $\mathcal P\setminus\mathcal G$, native denominators are cancelled by the proved integrality; nonnative denominators were cancelled explicitly. At $89$, the genuine original simple derivative and (2) give exponent $1+h-c$ at $n=90\cdot89^h$ once $1+h>c$. This proves the exact prime-support assertion.

The moduli are the same as in the cited reconstruction. The main exponent at $n=(p+1)i$ is $i$. Extra exponents telescope to $s_I-1\le I$ on a prefix. The shallow congruences at $89$ cost $O(X)$ in total, and the nonnative squares cost at most $2\log n$ at index $n$. Summing proves (3). Condition (2) proves every assertion about the $89$ determinants. The short difference bounds use only Newton divisibility and the zero first derivative, so they apply unchanged. This completes the proof.

## Consequence for the original problem

Take $\mathcal G=\varnothing$ and let $\mathcal P$ consist of every sufficiently large admitted inert prime. The sequence has the full improved height estimate, the genuine $89$ anti-diagonal nonzero certificates and every reconstructed bad-primary local bound, but the denominators (4) have only the prime $89$. Raising the lower cutoff of $\mathcal P$ makes the quadratic coefficient in (3) arbitrarily small without changing this conclusion.

A proof of infinitely many good primes must therefore retain further properties of the **original** ratios or measures. A true finite-level angular mass vector, for example, keeps information that the freely prescribed derivatives above discard. The reconstruction remains an exact method for isolating the original first derivatives; the present theorem identifies why a product-formula argument must also use additional original data.
