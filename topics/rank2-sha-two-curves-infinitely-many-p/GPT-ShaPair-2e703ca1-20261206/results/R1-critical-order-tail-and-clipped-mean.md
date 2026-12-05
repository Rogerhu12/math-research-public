# R1 — Critical tails and clipped first moments count the full successful prime support of the original cycle

**Proved intermediate result.** This removes the sparsity/zero-primary restriction of the previous fractional-moment endpoint. It does not prove a new successful study prime or an independent lower bound. All cycle orders below are those of the original absolute class, not a substituted random class.

## 1. Statement

Use the original $C_q$ on $X_0(32)$, for good inert auxiliary primes $q\equiv3\bmod4$, and $n_q=(q-1)/2$. Let $\mathcal Q(X)$ be these primes up to $X$. Enlarge the fixed finite exceptional set $S_0$ of 93e06dda R5 to include $p\le5$. Write $h'_q$ for the part of $\operatorname{ord}C_q$ prime to $S_0$. Thus $h'_q$ is a divisor of the original order, with no change of curve or local condition.

For an eligible prime $p\notin S_0$, put
$$
A_p=\min_{d=137,219}v_p|\Sha(E_d/\mathbf Q)[p^\infty]|,\qquad
S=\{p\notin S_0:A_p<\infty\}.
$$
As in previous R1/R2 assign $+\infty$ to an infinite primary group. In particular $S$ counts *all* successful primes, not just primes with $A_p=0$. The two curves and the usual Kummer conditions are unchanged.

For $H>1$ define the actual natural-mean tail and clipped first moment (upper/lower limits separately):
$$
T_{\pm}(H)=\limsup/\liminf_{X\to\infty}
 \frac{\#\{q\in\mathcal Q(X):h'_q>H\}}{\#\mathcal Q(X)},\quad
B_{\pm}(H)=\limsup/\liminf_{X\to\infty}
 \frac{1}{\#\mathcal Q(X)}\sum_{q\in\mathcal Q(X)}\min(h'_q,H).
$$
Here and below subscript $+$ is the upper limit, $-$ the lower limit. No existence of the exact full-cycle distribution is assumed.

Let $F$ be any nonempty finite subset of $S$, $m=|F|$, and set
$$
P_F=\prod_{p\in F}p^{-A_p},\qquad
R_F=\prod_{p\in F}r_p,\qquad
K_F=\frac{P_F}{m!\prod_{p\in F}\log p}.
$$
Here $r_p$ is the probability of the sufficient event on a fixed minimizing color supplied by previous R1, so $r_p\ge1-2/(p-1)>0$. For every such $F$,
$$
\liminf_{H\to\infty}\frac{B_-(H)}{(\log H)^m}\ \ge R_F K_F. \tag{1}
$$
If $m\ge2$, then also
$$
\liminf_{H\to\infty}\frac{H T_-(H)}{(\log H)^{m-1}}
\ \ge \frac{R_F P_F}{(m-1)!\prod_{p\in F}\log p}. \tag{2}
$$
For $m=1$ the analogous lower bound is a strictly positive lower limit of $H T_-(H)$, with possible bounded lattice oscillations.

If $S$ itself is finite and nonempty, the corresponding upper bounds with $F=S$ hold with $R_F$ replaced by $1$. In particular:
* If $|S|=m\ge1$, then $B_-(H)\asymp B_+(H)\asymp(\log H)^m$ and $T_-(H)\asymp T_+(H)\asymp H^{-1}(\log H)^{m-1}$.
* If $S=\varnothing$, $h'_q=1$ for all good auxiliaries, so the tails are zero and the clipped means are one.
* If $S$ is infinite, then for every fixed real $D\ge0$,
$$
 \lim_{H\to\infty}\frac{B_-(H)}{(1+\log H)^D}=\infty,\qquad
 \lim_{H\to\infty}\frac{H T_-(H)}{(1+\log H)^D}=\infty. \tag{3}
$$

Consequently the first original goal is equivalent to superpolynomial growth in $\log H$ of the **actual bounded, clipped first moment**. This is not the previous unbounded first moment at fixed prime or fixed fractional moment. It is insensitive to how sparse the successful primes are and how large their finite primary lengths are. Each fixed finite set is chosen before the two successive limits. The independent lower bound (3) remains unproved.

## 2. Arithmetic comparison with the actual original cycle

We use, without reproving, exactly the following registered inputs:
- [93e06dda R6](../../Astra-ShaPair-93e06dda-20261205/results/R6-fractional-moments-and-vanishing-primary-counting-exponent.md) (blob bc080acf0dc1605e69c9b636c04124497b24c571), ground usual Fitting bound, together with [93e06dda R5](../../Astra-ShaPair-93e06dda-20261205/results/R5-all-odd-study-primes-and-optimal-original-classes.md) (blob e255c58d27af167d47a7522e164e465a541b49df), at both ordinary and supersingular eligible primes;
- [Previous R1](../../GPT-ShaPair-81e3c9af-20261206/results/R1-nonsplit-optimal-original-depth.md), commit 06ed73a84ba95cc94f2d13ef7a0a67b7a8002a89, and its use of [93e06dda R7](../../Astra-ShaPair-93e06dda-20261205/results/R7-distribution-of-original-unit-classes-on-all-inert-auxiliaries.md) (blob eac6975d80974ad858916908911ae63ea5398cba): at each fixed exact depth $j>A_p$, the true sufficient event on one fixed minimizing color has conditional density $r_p$, independent of $j$; on that event the original order has exponent $j-A_p$. At finitely many distinct eligible $p$ these events are independent conditional on the fixed depths. The quoted theorem uses usual Kummer conditions at nonsplit old places too.

Precisely, for every good auxiliary, if $j=v_p n_q$ then
$$
0\le v_p h'_q\le(j-A_p)_+ \tag{4}
$$
at every eligible prime, with right side zero for infinite $A_p$. The sufficient event realizes equality at every fixed $j>A_p$. No assertion of equality outside that event is used.

For a finite set of eligible primes, the exact-depth laws on the original good inert primes are independent in the limit:
$$
\Pr(j=0)=1-\frac1{p-1},\qquad
\Pr(j=t)=p^{-t}\quad(t\ge1). \tag{5}
$$
Indeed for $t\ge1$ the progression $p^t\mid n_q$ has relative natural density $1/\varphi(p^t)$ by the prime number theorem for a fixed reduced residue class and the independent condition $q\equiv3\bmod4$. Subtract the progression for $p^{t+1}$. CRT gives the joint law. These are fixed-modulus limits, not uniform estimates over growing fields. For bounded functions of a finite vector of depths, truncation at depth $J$ costs at most the function bound times $\sum_{p\in F}1/\varphi(p^{J+1})$ in the upper limit. Thus such expectations converge to the exact discrete law (5).

For a positive exponent vector $k=(k_p)_{p\in F}$ with every $k_p\ge1$, prescribe $j_p=A_p+k_p$. The density of these exact depths and of all the actual sufficient events is
$$
R_F P_F\prod_{p\in F}p^{-k_p}. \tag{6}
$$
On this event $h'_q$ is divisible by $\prod p^{k_p}$. Events for different vectors $k$ are disjoint. Fix $H$ first, take any finite collection of vectors, and sum their natural densities to bound either $T_-(H)$ or $B_-(H)$ below. Taking the supremum over finite collections proves the lower comparisons
$$
\begin{split}
T_-(H)&\ge R_F P_F\sum_{k_p\ge1,\ \prod p^{k_p}>H}\prod p^{-k_p},\\
B_-(H)&\ge R_F P_F\sum_{k_p\ge1}\min(\prod p^{k_p},H)\prod p^{-k_p}.
\end{split} \tag{7}
$$
This argument uses no simultaneous specification at infinitely many primes or depths.

If $S$ is finite, (4) bounds the original $h'_q$ pointwise by
$G(q)=\prod_{p\in S}p^{(v_p n_q-A_p)_+}$. By (5) the limiting law of its exponent at $p$ has mass
$$
\Pr(K_p=k)=p^{-A_p-k}\ (k\ge1),\qquad
\Pr(K_p=0)=1-\frac{p^{-A_p}}{p-1}.
$$
These exponents are independent for finite $S$. This is an upper comparison law for a pointwise actual majorant, not a claimed law of $h'_q$. By bounded truncation as just proved, $T_+(H)$ and $B_+(H)$ are bounded by the corresponding tail and clipped mean of $G$. Expanding according to the subset of positive exponents reduces the upper estimate to (7) with $R_F$ omitted for the full subset $F=S$, plus terms for proper subsets with fixed nonnegative factors. The latter have lower logarithmic order, as proved next.

## 3. Lattice sums, including the exact clipped coefficient

Let $a_i=\log p_i>0$, $x=\log H$, and $s(k)=\sum_{i=1}^m a_i k_i$ for positive integral $k_i$. Define
$$
N_m(x)=\#\{k_i\ge1:s(k)\le x\},\qquad
L_m(x)=\sum_{k_i\ge1,\ s(k)>x}e^{-s(k)}.
$$
For fixed $m$ and fixed $a_i$, comparison with unit cubes gives
$$
N_m(x)=\frac{x^m}{m!\prod a_i}+O((1+x)^{m-1}),\qquad x\to\infty. \tag{8}
$$
Indeed the union of boxes $\prod_i(k_i-1,k_i]$ for the counted vectors lies in the positive simplex of radius $x$ in the weighted sum, and contains the simplex of radius $(x-\sum a_i)_+$. Their volumes differ by $O((1+x)^{m-1})$. The volume of each box is one and that of the simplex is $x^m/(m!\prod a_i)$.

For any fixed interval length $u>0$, fixing the first $m-1$ coordinates shows that the number with $y<s(k)\le y+u$ is $O_{u,a_i}((1+y)^{m-1})$ for $y\ge0$. Partitioning into intervals of length 1 therefore gives
$$
L_m(x)=O(e^{-x}(1+x)^{m-1}). \tag{9}
$$
The clipped sum in (7) is exactly
$$
\sum_{k_i\ge1}\min(e^{s(k)},e^x)e^{-s(k)}
=N_m(x)+e^xL_m(x)
=\frac{x^m}{m!\prod a_i}+O((1+x)^{m-1}). \tag{10}
$$
No independence of logs is needed for this clipped result. In the upper law, every proper subset of positive exponents contributes $O((1+x)^{m-1})$ by (10), including the empty subset which contributes a bounded constant. Equations (7), (10) and the upper comparison prove (1) and the stated finite-support bounds on the clipped mean.

## 4. Thin strips and the sharp tail constant for at least two primes

For $m\ge2$ the actual $a_i$ are logarithms of distinct primes, so in particular $a_1/a_2$ is irrational. For every fixed $u>0$ we claim
$$
\#\{k_i\ge1:y<s(k)\le y+u\}
\sim\frac{u y^{m-1}}{(m-1)!\prod a_i}\qquad(y\to\infty). \tag{11}
$$
For $m=2$, take the range $1\le k_1\le (y-a_2)/a_1$; its complement where a solution is possible has only $O_{u,a_1,a_2}(1)$ indices. In that range the number of $k_2$ is
$$
\left\lfloor (y+u-a_1k_1)/a_2\right\rfloor-
\left\lfloor (y-a_1k_1)/a_2\right\rfloor.
$$
As a function of the fractional part of $(y-a_1k_1)/a_2$ it is bounded Riemann integrable and has integral $u/a_2$. Its average along the irrational rotation by $-a_1/a_2$ converges to that integral uniformly in starting phase: for each nonzero Fourier frequency the mean exponential sum is bounded in absolute value by $2/(M|1-e^{2\pi i n a_1/a_2}|)$ for a block of length $M$; upper and lower trigonometric approximation of the step function then gives the claimed uniformity. Thus the count is $u y/(a_1 a_2)+o(y)$.

For $m>2$, sum the $(m-1)$-dimensional formula over $k_m\ge1$ with $z=y-a_m k_m\ge0$. The $O(1)$ possible indices with $-u<z<0$ contribute $O(1)$, and the sum over $0\le z<C$ for a fixed $C$ also contributes $O_C(1)$. On $z\ge C$ the induction asymptotic has relative error as small as desired when $C$ is sufficiently large. The sum of $z^{m-2}$ over these indices is $y^{m-1}/((m-1)a_m)+O_C((1+y)^{m-2})$ by integral comparison. This proves (11).

For $L_m(x)$, partition the strict tail into $(x+ju,x+(j+1)u]$, $j\ge0$. Multiply each count by the lower and upper weights $e^{-x-(j+1)u}$ and $e^{-x-ju}$ respectively. After division by $e^{-x}x^{m-1}$, the interval count estimate preceding (9) supplies a summable dominating sequence $O_{u,a_i}(e^{-ju}(1+ju)^{m-1})$ for $x\ge1$. Taking $x\to\infty$ using (11) and summing the geometric factors gives
$$
\frac{u e^{-u}}{(1-e^{-u})(m-1)!\prod a_i}
\ \le\ \liminf_{x\to\infty}\frac{L_m(x)}{e^{-x}x^{m-1}}
\ \le\ \limsup_{x\to\infty}\frac{L_m(x)}{e^{-x}x^{m-1}}
\ \le\ \frac{u}{(1-e^{-u})(m-1)!\prod a_i}.
$$
Finally $u\downarrow0$ yields
$$
 L_m(x)\sim\frac{e^{-x}x^{m-1}}{(m-1)!\prod a_i}. \tag{12}
$$
For $m=1$ we instead have the exact lattice tail
$L_1(x)=p_1^{-(\lfloor x/\log p_1\rfloor+1)}/(1-p_1^{-1})$; in particular $e^xL_1(x)$ is between $1/(p_1-1)$ and $p_1/(p_1-1)$. Every proper positive-coordinate subset has lower order than (12) for $m\ge2$ by (9). This proves (2), all the finite-support tail bounds, and the stated one-prime oscillation.

If $S$ is infinite, for the clipped moment choose $F$ with $|F|>D$, and for the tail choose $|F|>D+1$. Its $R_F P_F$ is strictly positive regardless of the sizes of the individual finite $A_p$. Equations (1),(2) prove (3). Conversely finite $S$ has a fixed logarithmic power bound. Removing the finite $S_0$ cannot change infinitude; since there are exactly two original colors, infinitude of $S$ is precisely the first completion gate (pigeonhole for a fixed color). There is no claim about the second completion gate.

## 5. Equivalent critical fractional-moment endpoint (not needed for the clipped proof)

For completeness this also resolves the previous fixed-$\alpha$ sparsity issue by varying $\alpha$. Put
$M_{\pm}(\alpha)=\limsup/\liminf_X\,\operatorname{mean}_{q\in\mathcal Q(X)}(h'_q)^\alpha$ for $0<\alpha<1$.

For finite $F\subset S$, the disjoint actual depth events (6), summed first over finite collections, give
$$
 M_-(\alpha)\ge R_F P_F\prod_{p\in F}\frac{1}{p^{1-\alpha}-1}.
$$
If $S$ is finite, its pointwise majorant gives the upper bound
$$
 M_+(\alpha)\le
 \prod_{p\in S}\left(1-\frac{p^{-A_p}}{p-1}+
                         \frac{p^{-A_p}}{p^{1-\alpha}-1}\right).
$$
To justify this last comparison for the unbounded mean, the finite-support divisor-difference function $g=G^\alpha*\mu$ on odd integers is nonnegative and has convergent Dirichlet series $\sum_n g(n)n^{-\sigma}$ for any $\alpha<\sigma<1$, by finite products of geometric series at the primes of $S$. Here $G^\alpha$ denotes the multiplicative majorant function of $n_q$. Splitting the sum over divisors of $n_q$ at $\sqrt X$ and using the fixed-class Brun–Titchmarsh bound below $\sqrt X$ and the elementary count $X/(2n)$ above $\sqrt X$ gives convergence of the majorant natural mean to $\sum g(n)/\phi(n)$, exactly as in 93e06dda R6 §2. More explicitly the latter tail is $O(\log X\,X^{-(1-\sigma)/2}\sum g(n)n^{-\sigma})$ and the former tail after a fixed cutoff $Y$ is $O(\sum_{n>Y}g(n)/\phi(n))=o_Y(1)$. The product displayed is its local geometric expectation from (5).

For $|S|=m\ge1$, multiplying both bounds by $(1-\alpha)^m$ and taking the appropriate limits as $\alpha\uparrow1$ gives a positive lower constant $R_S P_S/\prod_{p\in S}\log p$ and upper constant $P_S/\prod_{p\in S}\log p$. For infinite $S$ the same finite-subset lower bound shows growth faster than every fixed power of $(1-\alpha)^{-1}$, even if all the fixed $\alpha<1$ moments happen to be finite. No assertion about the existence of a meromorphic continuation is made.

## Scope

This is a new actual support-counting asymptotic, including bounded tests and natural prime means, conditional only on the registered fixed-prime arithmetic comparisons for the original two curves. In particular it avoids claiming an unproved uniform Chebotarev estimate or identifying the majorant distribution with the true cycle distribution. It does not supply any new bound of the form (3) independent of the unknown $S$. The main research gap remains a lower bound/nonvanishing for the original $C_q$ outside every finite prime set, not an additional fixed-depth refinement. Neither requested finiteness goal is complete.
