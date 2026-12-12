# R2203 — Geometric weight interpolation for the native slopes and removal of exterior poles before calibration

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-geometric-weight-interpolation-for-the-native-slopes-and-removal-of-exterior-poles-before-calibration.md)。以下保留全部证明正文。

# Geometric weight interpolation for the native slopes and removal of exterior poles before calibration

Keep the degree-$90$ pair $C,B$, the rational Hermite ratios $R_n=u_n(C)/u_n(B)$, and the slopes $\lambda_p$ of the [integral CM calibration](../notes/2026-12-12-the-exact-cost-of-an-integral-cm-second-difference-and-minimal-integer-representatives-for-both-native-slopes.md). Use the fixed global holomorphic reference chosen there. Let $\mathcal T$ consist of a finite set of retained study primes and the ordinary witness $19$. At split places in $\mathcal T$ take the reference unit-ball mass to be a unit. This discards at most $O(\sqrt X)$ split primes up to $X$ for that fixed reference and preserves all the inert ones. Write $v_p(p)=1$.

We give a geometric interpolation in the step index. When the local logarithm of the geometric parameter is matched to the step, the exact modulus is available at every interpolation order. A second version fixes the parameter and allows the step to absorb exterior poles without changing the interpolation coefficients. Its height estimate concerns the original unchanged test $C$.

## The geometric cardinal coefficients

Let $W$ be divisible by $6$ and by the tame lengths $p-\chi_K(p)$ at the chosen places, with $K=\mathbf Q(\delta)$, $\delta^2=-3$. Take $s\ge1$ and $k_j=s+j$ for $1\le j\le s$. Choose a non-torsion $Q\in K$ of norm one, a principal unit at $\mathcal T$. Such choices with prescribed positive values $v_p(\log_p Q)$ are obtained by $Q=(1+t\delta)/(1-t\delta)$ and ordinary divisibilities of the integer $t$. At any fixed old places one can also take $Q$ sufficiently close to one. Put $X_j=Q^{k_j}-1$. The cardinal coefficient at zero for $X_j$ is
$$
 L_j(Q)=(-1)^{j-1}Q^{-E_j}
       {s+j-1\brack j-1}_Q {2s\brack s-j}_Q,\qquad
 E_j=s(s-1)+sj-j(j+1)/2.                                             \tag{1}
$$
Indeed in the product $\prod_{i\ne j}(1-Q^{k_i})/(Q^{k_j}-Q^{k_i})$ separate $i<j$ and $i>j$ and collect the powers of $Q$. The two remaining products are the Gaussian binomials displayed. Their recurrence makes them polynomials with nonnegative integer coefficients. At any place where $Q$ is a unit, all $L_j$ are consequently integral. At the complex places they have absolute value at most the corresponding ordinary binomial products, hence $\exp(O(s))$.

The conjugate cardinal coefficient satisfies $L_j(Q^{-1})=Q^{(s-1)k_j}L_j(Q)$, since each of its $s-1$ cardinal factors acquires $Q^{k_j}$. Put
$$
 Z(Q,W)=\sum_{j=1}^s\frac{L_j(Q)}{Q^{k_j}-1}R_{Wk_j},\qquad
 Z^-(Q,W)=\frac{\delta}{2}\big(Z(Q,W)-Z(Q^{-1},W)\big)\in\mathbf Q .
                                                                         \tag{2}
$$
Thus the actual rational input coefficient is $\delta(1+Q^{sk_j})L_j(Q)/(2(Q^{k_j}-1))$. In particular the anti-invariant projection keeps the central slope.

## Exact matched precision at every order

Choose $v_p(\log_p Q)=1+v_p(W)$ for $p\in\mathcal T$. The bounded native Mellin quotient at each selected place has the model $R_n=A_p(\xi_p^n-1)$, exact at inert places and with $O(p^n)$ error at split places, as in (1) of the integral calibration. Write
$$
                 b=\frac{W\log_p\xi_p}{\log_p Q}.
$$
This belongs to $\mathbf Z_p^\times$: at an inert place both logarithms are anti-invariant in the unramified quadratic field, and at a split place use the chosen embedding. The model for $R_{Wk}/(Q^k-1)$ is the integral power series
$$
                 H(X)=A_p((1+X)^b-1)/X ,
                  \qquad H(0)=W\lambda_p/\log_p Q .
$$
The interpolation remainder for integral power series at the nodes $X_j$ is divisible by $\prod_j X_j$. Polynomial division by the monic node polynomial proves this first on monomials and convergence then gives the result on the open disk. Since $v_p(X_j)=v_p(\log_p Q)+v_p(k_j)$, the true rational reading satisfies
$$
 \begin{split}
    Z^-(Q,W)&\equiv \delta W\lambda_p/\log_p Q \pmod {p^{B_p(s)}},\\
    B_p(s)&=s(1+v_p(W))+v_p((2s)!/s!) .
 \end{split}                                                           \tag{3}
$$
At a split place the discrepancy from each actual ratio in (2) has valuation at least $Wk_j-1-v_p(W)-v_p(k_j)$, which is at least $B_p(s)$: use $W\ge18$, $q=p\ge5$, $6\mid W$, $k_j>s$, $v_p((2s)!/s!)\le2s/(p-1)$ and $v_p(Wk_j)\le Wk_j/p$. The reciprocal computation uses $-b$ and has the negative central value. The $19$-adic central value in (3) is a unit. Compared to the additive interpolation on its cofinal orders, the gain is exactly $v_p((s+1)!)-1$ digits, with the harmless shift of normalization shown in (3).

This modulus is attained by a single integral change of representative for all $s$, with order of the difference depending on $s$. Choose $g\in K^1$ with $v_p(\log_p g)=1$ at all selected places and denote dilation of the input by $g$ by $R_g^{\rm rot}$. Use the real sum of $(R_g^{\rm rot}-1)^{s+1}B$ and $(R_{g^{-1}}^{\rm rot}-1)^{s+1}B$ divided by two for odd $s$. For even $s$ use their difference times $\delta/2$. These rotations act on the same integral local test modules as in the integral calibration. The correction has double zero at weight zero, so preserves every native slope. In the coordinate $X=Q^k-1$ the two multipliers before taking their powers are $(1+X)^c-1$ and $(1+X)^{-c}-1$, with $c=W\log_p g/\log_p Q$ a unit in $\mathbf Z_p$. The chosen real correction divided by $X$ thus begins at $X^s$ with a unit coefficient $a$, namely $c^{s+1}$ or $\delta c^{s+1}$, respectively. Its interpolation has valuation exactly $B_p(s)$: the leading monomial has interpolation error $\pm\prod X_j$, and all later monomials have an extra $p$ after division by this product. Indeed the quotient at zero after monic division of $X^{s+t}$ is homogeneous of degree $t$ in the nodes. For $Q^{-1}$ the leading coefficient changes by $(-1)^{s+1}$ and the node product by $(-1)^s\prod_jQ^{-k_j}$, the last product congruent to one modulo $p$. The two normalized leading terms are negatives of one another. Therefore the rational projection in (2) still attains exactly $B_p(s)$, even when $s$ is even. In this matched version the same centered-integer and minimum-unit-class constructions of the integral calibration apply with the new exact moduli, at every $s$.

## Fixing the nodes while enlarging the positive weights

For the rest choose and fix $Q$ with $v_p(\log_p Q)=1$ at $\mathcal T$, regardless of $W$. Put $W_{\mathcal T}=\prod_{p\in\mathcal T}p^{v_p(W)}$ and use
$$
                       Y_s=Z^-(Q,W)/W_{\mathcal T}.                    \tag{4}
$$
Enlarging $W$ at exterior primes may also increase its valuations at study primes through new tame divisibilities. The following bound is uniform in all such enlargements:
$$
  Y_s\equiv
       \delta\,\frac{W}{W_{\mathcal T}}\frac{\lambda_p}{\log_p Q}
   \pmod{p^{\,s+v_p((2s)!/s!)-\lfloor\log_p(s+1)\rfloor}}
                  \qquad(p\in\mathcal T).                              \tag{5}
$$
For this assertion the native central value at $19$ is always a unit.

Here $b=W\log_p\xi_p/\log_p Q$ is integral with valuation $v_p(W)$. Write the Iwasawa series $A_p$ as the transform of its bounded measure $\mu$ on $\mathbf Z_p$, of mass zero. The coefficient at $X^k$ of $A_p((1+X)^b-1)/(W_{\mathcal T}X)$ is
$$
       \frac1{W_{\mathcal T}}\int {bt\choose k+1}\,d\mu(t).
$$
The identity $\binom{bt}{k+1}=bt\binom{bt-1}{k}/(k+1)$ gives valuation at least $-v_p(k+1)$. This bound is independent of the size of the collision in $W$. For $k=s+l$ divide the interpolation error by $\prod X_j$. Monic division as above gives a homogeneous polynomial of degree $l$ in the nodes, of valuation at least $l$. Since $v_p(s+l+1)\le\lfloor\log_p(s+1)\rfloor+l$, (5) follows. One justification of the last inequality is $s+l+1\le(s+1)p^l$. The actual split error has valuation at least $Wk_j-v_p(W)-1-v_p(k_j)$, enough for the displayed bound. The exponents of the chosen study primes in $W_{\mathcal T}$ account for the full normalization in this error estimate.

One may remove the logarithmic loss on another cofinal sequence. Take $s=(\prod_{p\in\mathcal T}p)^h$ with $h$ large. For $l+1<p^h$ one has $v_p(s+l+1)=v_p(l+1)\le l$. For $l+1\ge p^h$, the bound $\log_p(s+l+1)\le\log_p(s+1)+\log_p(l+1)$ is at most $l$ for $h$ sufficiently large, uniformly in this finite set. Thus the exponent in (5) is then $s+v_p((2s)!/s!)$ without any loss.

## Removing the geometric exterior poles from the original reading

There is a fixed finite set $\mathcal E$ containing $2,3$, the old excluded primes and any small exceptions to nonvanishing of the split reference mass. Choose $Q$ a sufficiently deep principal unit at its members outside $\mathcal T$. For given $s$ and the fixed $Q$ the geometric coefficients
$$
                H_j(Q)=L_j(Q)/(Q^{k_j}-1)
$$
have poles only at primes dividing the fractional ideal of $Q$ or factors $\Phi_d(Q)$ with $d\le2s$. This follows directly from (1): away from the fractional ideal, the only possible denominators are $Q^{k_j}-1$. These are a finite known set independent of the yet adjustable $W$. The same holds for the conjugate.

At every rational prime $\ell$ below these possible poles outside $\mathcal E\cup\mathcal T$, let $M_\ell\ge0$ bound their negative valuations at both embeddings, including those for the conjugate coefficients. Require in $W$ also $\ell-\chi_K(\ell)$ and a sufficiently large power of $\ell$ so that
$$
                    v_\ell(R_{Wk_j})\ge M_\ell\quad(1\le j\le s).
                                                                         \tag{6}
$$
This requires no nonvanishing hypothesis on the study mass at $\ell$. More precisely at an inert place the model is $\Phi_\ell(n/(\ell+1))$ with zero constant and integral coefficients. Once the tame factor divides $W$ its value is divisible by $\ell^{v_\ell(W)}$. At a split place the two-type calculation gives $b_\ell\ne0$ and $v_\ell(b_\ell)\le1$. For $n$ in the trivial tame branch with positive valuation one has $R_n/n=G_\ell(n)+O(\ell^{n-2-v_\ell(n)})$, where $G_\ell$ has integral coefficients. Hence here too $v_\ell(R_n)\ge v_\ell(W)$ for sufficiently large $n$. Taking $v_\ell(W)\ge M_\ell+1$ suffices in (6). All these requirements can be imposed simultaneously by an integer multiple. New factors in $W$ do not change the geometric coefficients in (1). Conditions (6) persist upon further multiplication. At $\mathcal T$ formula (5) allows any new collisions, and the extra denominator $W_{\mathcal T}$ is a unit at every prime in (6).

Consequently at every such exterior geometric prime **each summand** of (4) is integral at both embeddings. There is no cancellation assumption among the original positive-weight ratios. At the fixed places of $\mathcal E\setminus\mathcal T$ where $Q$ was chosen a deep principal unit, $v_\ell(Q^{k_j}-1)=v_\ell(\log_\ell Q)+v_\ell(k_j)$ with the valuation normalized by $v_\ell(\ell)=1$. The $L_j$ there are integral by (1). Thus even at these places any geometric cost in the common denominator is $O_Q(\log(s+1))$ in logarithmic height. Away from the listed geometric and old places all coefficients are integral, so the only possible denominators there come from the actual $R_{Wk_j}$.

Explicitly let $D_R$ be the least common denominator of all $R_{Wk_j}$ in lowest terms. For the enlarged $W$ the denominator of the rational $Y_s$ divides $D_R$ times an integer supported on $\mathcal E$ with logarithm $O_Q(\log(s+1))$. At $\mathcal T$ it is already integral by (5). At the complex place (1) gives $|L_j(Q)|\le \exp(O(s))$. Write $Q=\alpha/\bar\alpha$ with $\alpha$ a fixed nonzero algebraic integer of $K$ after a rational clearing. Since $Q$ is not torsion, $|\alpha^{k_j}-\bar\alpha^{k_j}|\ge1$ by its nonzero integral norm. Hence $|Q^{k_j}-1|^{-1}\le|\alpha|^{k_j}$. The two complex estimates apply to both orientations, and $W_{\mathcal T}\ge1$. For the usual logarithmic rational and projective heights we obtain
$$
             h(Y_s)\le
         h\big([1:R_{W(s+1)}:\cdots:R_{2sW}]\big)+O_Q(s+1).           \tag{7}
$$
Indeed the height on the right before its error is exactly $\log D_R+\log\max(1,\max_j|R_{Wk_j}|)$. Formula (7) applies to the original uncalibrated input and removes any quadratic-in-$s$ geometric denominator allowance. The enlarged step can be very large. The unknown projective height of the original ratio row remains, so removing the interpolation poles does not settle cross-prime nonvanishing.
