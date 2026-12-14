# R3602 — The inert denominators of the original Fermat coefficient test and a common congruence between high and low central values

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-inert-denominators-of-the-original-fermat-coefficient-test-and-a-common-congruence-between-high-and-low-central-values.md)。以下保留全部证明正文。

# The inert denominators of the original Fermat coefficient test and a common congruence between high and low central values

For the two original rank-two Fermat cubics at $19$ and $37$, there is a fixed coefficient test modulo $p^3$ at their first positive ordinary weight $p-1$. Its coefficients at complex places are $O(p^{3/2})$. For each $B>0$ there is a set of split primes of positive lower relative density on which **both** coefficients have reduced denominator greater than $\exp(Bp)$. A fixed nonempty Chebotarev condition on the split primes can also be imposed. At an auxiliary inert prime a different identity applies to the actual normalized central values. Its common binomial multiplier gives a congruence between ratios of high and low central values whenever that multiplier and the low denominator are units.

## Changing the coefficient integral

Use the complete, jointly Euler-depleted rows from the [weight-one modular curve](../notes/2026-12-14-the-complete-fermat-central-value-tables-on-one-weight-one-modular-curve-and-their-common-cuspidal-quadratic-relations.md). Put $u=P_0={}_2F_1(1/12,1/12;2/3;x)$, $v=P_1={}_2F_1(5/12,5/12;4/3;x)$ and $U=v/u$. The variable $s_0=(w/\kappa)^3=xU^3$ is the calibrated Cayley parameter. For the algebraic germs $H_\xi$ set
$$
 A_\xi=(1-x)^{-1/2}H_\xi,\qquad S_\xi=A_\xi/u,\qquad
 D_\xi(h)=\kappa^{3h} C_\xi^{[N]}(3h)/E_1(\omega).
$$
All coefficients lie in one fixed number field. The reduced denominator of an element is the least positive integer taking it into the ring of integers. We discard the fixed finite set of rational primes occurring in the denominators of the algebraic germs.

The Schwarz Wronskian gives $(1+3x\partial_x)U=(1-x)^{-1/2}u^{-2}$. Changing variables in the formal residue for $[s_0^h]uH_\xi$ gives
$$
 D_\xi(h)=[x^h]S_\xi U^{-3h-1}.                                      \tag{1}
$$
In particular $[x^i]U=[x^i]((1-x)^{-1/2}u^{-2})/(3i+1)$. Every coefficient of $u$ is integral at every split prime $\ell>3$. Compare the two upper Pochhammer factors with the lower one and $i!$ separately at each power $Q=\ell^a$. Full blocks of length $Q$ contribute zero. In the remainder the upper root in $12j+1$ occurs at $(Q-1)/12$ when $Q\equiv1\bmod12$ and at $(7Q-1)/12$ when $Q\equiv7\bmod12$. Both precede the lower root $(2Q-2)/3$ in $3j+2$. Thus $S_\xi$ and the numerator of the primitive are also split-integral outside the fixed set.

For the two targets $\xi=\nu_{19},\nu_{37}$ one has $S_\xi(0)=0$. Define
$$
 F_{\xi,h}(T)=[x^h]S_\xi U^T,\qquad
 J_{\xi}(h)=\sum_{d=0}^2(-3h-1)^d[T^d]F_{\xi,h}(T).                  \tag{2}
$$
For $p=3h+1$ large and split the coefficients of $U$ through $h-1$ are integral at $p$. The potential degree-$h$ denominator disappears since $S_\xi(0)=0$. The logarithm and exponential use only factorials of indices less than $p$. Consequently
$$
 J_{\xi}(h)\equiv D_\xi(h)\pmod {p^3}.                                \tag{3}
$$
At retained primes $v_p(D_\xi(h))$ is the valuation of the original primitive Katz value by the period calculation in the linked note. The fixed series giving $J_\xi(h)$ is the sum over $0\le d\le2$ of $(-3x\partial_x-1)^d(S_\xi(\log U)^d)/d!$. Each complex conjugate has coefficients $O((h+1)^{3/2})$. Indeed $u,v$ are nonzero in the closed unit disc by their positive-real-part Euler integrals. They and the algebraic germs are regular in $\sqrt{1-x}$ at $1$ and holomorphic elsewhere on the boundary. Before differentiation the singularity has order at most $(1-x)^{-1/2}$. After two derivatives Cauchy's integral at radius $1-1/(h+1)$ gives $O((h+1)^{3/2})$. After one differentiation and division by $h$ the same argument gives $[x^h]S_\xi=O((h+1)^{-1/2})$.

## The first inert denominator and the change of solution

Fix a sufficiently large inert $\ell$. Put $b=(\ell+1)/3$, $w_\ell=\ell[x^b]u$, and work at any place over $\ell$, normalizing $v_\ell(\ell)=1$. The first coefficient of $u$ with a denominator at $\ell$ is $u_b=[x^b]u$, and $w_\ell$ is a unit. The first root of $3j+2$ is $b-1$. The first upper roots are $(5\ell-1)/12$ and $(11\ell-1)/12$ for $\ell\equiv5,11\bmod12$ respectively, both later. For $0\le i<b$ the Pochhammer product starting at index $b$ yields
$$
 \ell u_{b+i}\equiv w_\ell [x^i]v \pmod\ell.                          \tag{4}
$$
Indeed $1/12+b\equiv5/12$, $2/3+b\equiv1$ and $1+b\equiv4/3$. The products through $i<b$ have unit denominators.

For either hypergeometric coefficient each individual power $\ell^a$ can cost at most one: in $i$ consecutive indices the complete blocks contribute two upper roots and two lower roots per block, and in the final remainder the factorial has no root while the other lower factor has at most one. In $v$ the $\ell$-level itself has no loss, since the first upper root is $(\ell-5)/12$ or $(7\ell-5)/12$, both before $(2\ell-4)/3$. If the highest power costing a denominator at degree $i$ is $\ell^a$ with $a\ge2$, then $3i+1\ge\ell^a$ and the total deficit is at most $a$. For $\ell$ large, $(\ell^a-1)/3\ge(a+1)b$ for all $a\ge2$. A coefficient of deficit $d=-v_\ell\ge2$ therefore has index at least $(d+1)b$. The same bound holds for $d=1$ in $v$, or in $u$ after index $2b-1$. The first strip of (4) accounts for all possible losses costing less than $(d+1)b$.

Write $h=rb+s$ with $0\le s<b$. For **every integer $T$**, with one multiplier on every row, we have
$$
 \ell^r F_{\xi,h}(T)\equiv
 (-w_\ell)^r \binom{T+r}{r}\,[x^s]S_\xi U^{T+r}\pmod\ell.            \tag{5}
$$
To verify it write $S_\xi U^T=A_\xi v^T u^{-T-1}$. Expand integral powers using generalized binomial coefficients, including negative exponents. Each unit of denominator costs at least $b$ in degree. To reach valuation $-r$ one must use exactly $r$ of the terms of (4). A deficit of size at least two in one coefficient or a single deficit beyond this strip would consume at least $(r+1)b$ after the other factors are included. Integral factors consume the remaining degree at most $s$, so can all be truncated at degree $b-1$. Selecting the strip $r$ times in $u^{-T-1}$ contributes $\binom{-T-1}{r}u^{-T-1-r}$ at the remaining degrees. The normalized strip contributes $w_\ell^r v^r$, and the remaining $A_\xi v^T$ gives (5). The same argument proves integrality of the left side.

At $T=-3h-1$ the exponent $T+r$ equals $-3s-1$ modulo $\ell$. Since $s<\ell$ its low coefficient can be computed at this exponent. Formula (1) gives
$$
 \ell^r D_\xi(h)\equiv
     w_\ell^r\binom{3h}{r}D_\xi(s)\pmod\ell.                          \tag{6}
$$
If $\binom{3h}{r}$ and $D_\eta(s)$ are units, then $D_\xi(h)/D_\eta(h)$ is integral and equals $D_\xi(s)/D_\eta(s)$ modulo $\ell$. The binomial condition means addition of $r$ and $3h-r$ has no carry in base $\ell$. Taking $r=\ell^j$ for large $j$ already gives infinitely many high weights with this comparison for any fixed $s$ and $\ell>3s+1$, if $D_\eta(s)$ is a unit. Formula (6) applies to the actual CM central values with the normalization of (1).

## Exact reduced denominator in the coefficient test modulo $p^3$

Fix an even $s$ at least as large as the orders of both nonzero $S_\xi$. Let $e=\operatorname{ord}_x S_\xi$. The polynomial $C_\xi(R)=[x^s]S_\xi U^R$ is nonzero of degree $s-e$. Its leading coefficient is $[x^e]S_\xi\,(23/192)^{s-e}/(s-e)!$, since $[x]U=23/192$. For all sufficiently large $\ell$, choose $r_0\bmod\ell$ avoiding all roots for both targets and with $r_0+3s+1\not\equiv0\bmod\ell$. One choice works at every place over $\ell$ by using the coefficient-field norms of the two nonzero polynomials.

Suppose that $r\equiv r_0\bmod\ell$ and, for some $a\ge1$,
$$
                  2\ell^a<r<\tfrac52\ell^a,\qquad h=rb+s .
$$
For large $\ell$ this gives $h<\ell^{a+1}$. Both sides of (5) are polynomials in $T$ of degree at most $h$. Their difference takes values divisible by $\ell$ on every nonnegative integer. Its coefficients in the Newton basis $\binom{T}{j}$ therefore lie in $\ell\mathcal O_\ell$ by taking finite differences at zero. For $j\le h$ the coefficient $[T^d]\binom{T}{j}$ has valuation at least $-da$ for $d=1,2$. Indeed for $j>0$ use
$$
 \binom{T}{j}=(-1)^{j-1}\frac Tj\prod_{i=1}^{j-1}(1-T/i).
$$
This bounds the error in the ordinary $T^d$ coefficient of (5) by valuation $1-da$. In $[T^2]\binom{T+r}{r}=[T^2]\prod_{i=1}^r(1+T/i)$ precisely one pair reaches valuation $-2a$, namely $\ell^a,2\ell^a$. It contributes $1/2$ after multiplication by $\ell^{2a}$. The low polynomial $[x^s]S_\xi U^{T+r}$ is integral in the ordinary polynomial basis since $s<\ell$. For $p=3h+1$ prime, $p\ne\ell$, the constant and linear terms in (2) disappear after scaling and this proves
$$
 \ell^{r+2a}J_\xi(h)\equiv
     (-w_\ell)^r\,\frac{p^2}{2}\, C_\xi(r_0)\pmod\ell.                \tag{7}
$$
Its valuation is exactly $-r-2a$ on both target rows. At degree zero the corresponding formula from (5) is $\ell^r[x^h]S_\xi\equiv(-w_\ell)^r C_\xi(r_0)\pmod\ell$.

## Simultaneous auxiliary primes and the size of the denominator

For any $B>0$ select a finite set $\mathcal L$ of large inert primes with
$$
 \sum_{\ell\in\mathcal L}\frac{\log\ell}{\ell+1}>B,\qquad
 (\ell+1,3s+1)=1,\qquad
 \ell\nmid(\ell'+1)\quad(\ell,\ell'\in\mathcal L,\ \ell\ne\ell').     \tag{8}
$$
Take successive intervals $[Y,2Y]$. In each use a fixed invertible congruence at $3$ and the odd prime factors of $3s+1$, choosing $\ell=2\bmod3$ and $\ell=1$ at the other primes. The integer $3s+1$ is odd. At each previously selected prime $t$ omit the class $-1\bmod t$. The prime number theorem in fixed progressions gives density a fixed positive factor times $\prod_t(1-1/(t-1))$. By taking $Y$ as large as necessary at stage $j$, the sum of $1/(t-1)$ contributed by all primes in its dyadic interval is less than $2^{-j-3}$. Thus the density stays bounded below across the stages. Partial summation then gives a fixed positive lower bound for the sum in (8) contributed by each interval. Inside one interval no prime divides another's successor: the multiplier would be divisible by $3$, whereas the ratio of the successor to the other prime is less than $3$. For successive intervals increase $Y$ beyond all earlier successors. This proves (8).

For each $\ell$ impose
$$
 p=3s+1\bmod(\ell+1),\qquad
 p=3s+1+r_0\bmod\ell .
$$
The resulting progression is invertible by (8). All its primes split and have $h=(p-1)/3=r_\ell b_\ell+s$, with $r_\ell\equiv r_0\bmod\ell$. Simultaneous intervals $2\ell^{a_\ell}<r_\ell<(5/2)\ell^{a_\ell}$ occur on a set of positive lower relative prime density in this progression. Indeed the continuous flow $t\mapsto(t\bmod\log\ell)_{\ell\in\mathcal L}$ in a compact torus has relatively dense returns to any neighborhood of zero. This follows by a finite cover of its orbit closure by translates of a smaller neighborhood. The required common phase $(\log(9/4)\bmod\log\ell)_\ell$ lies in this very orbit, being its value at $t=\log(9/4)$. At each sufficiently close return to zero take a whole fixed positive-width interval of values of $\log p$ near $t+\log(9/4)$. At every $\ell$ it puts $p/\ell^{a_\ell+1}$ close to $9/4$. Since $r_\ell=(p-3s-1)/(\ell+1)$ and all $\ell$ are large, the desired inequalities hold throughout these intervals for large $p$. Every large $X$ has a complete such multiplicative interval between $cX$ and $X$, with $c>0$ fixed for this finite set. The prime number theorem in the fixed progression gives $\gg X/\log X$ primes below $X$ satisfying all of the conditions.

One can additionally impose a fixed nonempty Chebotarev condition on split primes. Let $L/\mathbf Q$ be a Galois field realizing one of its classes, enlarged to contain $K$, and take a cyclotomic conductor for the maximal abelian subfield of $L$. In the block construction require $\ell\equiv1$ at its odd prime powers away from $3$, $\ell\equiv1\bmod4$ and $\ell\equiv2\bmod9$, avoiding its prime divisors. The overlap of the new modulus with that conductor then divides $6$. The prescribed split Frobenius and the new progression agree there. Equivalently impose a fixed invertible progression at the abelian conductor realizing the desired restriction and use the Chinese remainder theorem. Chebotarev in the compositum gives the same proportional-interval estimate. Removing a density-zero set of exceptions preserves the conclusion.

By (7) the reduced denominator is divisible by $\prod_{\ell\in\mathcal L}\ell^{r_\ell+2a_\ell}$. Its logarithm is at least $p\sum_{\ell\in\mathcal L}\log(\ell)/(\ell+1)-O_{\mathcal L,s}(1)$. This proves the assertion for both curves, for the specific fixed coefficient test (2). Common factors can cancel in ratios as (6) shows. The earlier [Kronecker diagonal of the original Gram](R2037-the-kronecker-diagonal-and-all-negative-integer-terms-of-the-original-gram.md) treats a different norm. Formula (7) gives the unpaired denominator on each genuine Fermat target. Its value at the inert places leaves the valuation at the study prime $p$ undetermined.
