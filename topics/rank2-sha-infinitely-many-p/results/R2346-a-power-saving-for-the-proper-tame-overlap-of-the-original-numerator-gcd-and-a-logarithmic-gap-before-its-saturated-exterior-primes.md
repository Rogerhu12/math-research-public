# R2346 — A power saving for the proper tame overlap of the original numerator gcd and a logarithmic gap before its saturated exterior primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-power-saving-for-the-proper-tame-overlap-of-the-original-numerator-gcd-and-a-logarithmic-gap-before-its-saturated-exterior-primes.md)。以下保留全部证明正文。

# A power saving for the proper tame overlap of the original numerator gcd and a logarithmic gap before its saturated exterior primes

Let $q_n=u_{225,n}/u_{5625,n}$ be the original rational quotient at positive six-divisible weights. Set $H=6$ and, for positive integers $L$, define
$$
        G(L)=\gcd_{a\ge1,\ q_{6La}\ {\rm defined}}
                         |\operatorname{num}(q_{6La})|_{\rm ret}.
$$
The subscript removes the fixed excluded primes, and the numerator is taken after reduction. The target does not vanish at any of these positive weights, and the reference is nonzero at every sufficiently large six-divisible weight by [the two physical rows](../notes/2026-12-12-the-physical-split-prime-eigencharacters-and-two-sided-growth-of-the-original-rational-weight-quotient-on-each-fixed-native-row.md). The gcd is finite and can be attained by finitely many entries.

There are constants $\delta,c,c'>0$ with the following property for every sufficiently large $P$. For each $\sigma=1,-1$ there are at least $c'P/(\log P)^2$ primes $p\in(P,2P]$ of type $\chi_{-3}(p)=\sigma$ such that, putting $e_p=p-\sigma$, $M=e_p/6$, one has
$$
          G(M)=p^{\nu_{p,1}}\, E_{\rm prop}\, E_{\rm sat},\qquad
          \log E_{\rm prop}\ll P^{1-\delta+o(1)}.                    \tag{1}
$$
Here $\nu_{p,1}=\min_{1\le a<p}v_p(q_{e_pa})$ is the actual first native minimum. Every prime $\ell\mid E_{\rm sat}$ satisfies simultaneously
$$
         e_p\mid e_\ell,\qquad \ell>c P\log P,\qquad
         \ell^{\,v_\ell(E_{\rm sat})}\mid
                      \operatorname{num}(q_{a e_p})\quad(a\ge1)
                                                                        \tag{2}
$$
in the last assertion whenever the quotient is defined. In particular all the weights $a e_p$ with $1\le a<c_1\log P$ are strictly smaller than every such exterior prime, for a fixed $c_1>0$. The primes dividing $M$ are included in the power-saving part of (1). This is a bound for the common factor of the true primitive numerators, without a denominator from the minimum-weight reference or a substitute moment.

## Tame and wild overlap of positive samples

For every retained $\ell$ put $b_\ell=e_\ell/6$, and
$$
                    L_\ell=\gcd(L,b_\ell)\ell^{v_\ell(L)} .
$$
The local fact used here is the same two-component closure as in [saturated adjacent denominators](../notes/2026-12-12-saturated-adjacent-denominators-strong-exterior-congruences-and-an-optimal-depth-filter-on-original-weights.md); we apply it to each primitive numerator itself. The closure of the set of positive multiples of $L$ in $\mathbf Z/b_\ell\times\mathbf Z_\ell$ equals the product of the multiples of $\gcd(L,b_\ell)$ and the ball $\ell^{v_\ell(L)}\mathbf Z_\ell$. This follows from CRT since $\ell\nmid b_\ell$. It is the same closure as for $L_\ell$. At any positive sample where both derivatives are nonzero, the local valuation of $q_{6a}$ is constant in a neighbourhood in this product. At split primes use the continuous unit-moment interpolation on each tame branch; its two connected Euler corrections on positive weights are units. At inert primes use the two [restricted Newton functions in each tame residue](../notes/2026-12-11-the-true-inert-weight-reflection-and-the-carry-free-transport-of-the-complete-mixed-angular-table.md), with the common factorial factor cancelling in the quotient. Both numerator and denominator functions are nonzero at the sampled point. Therefore their quotient has constant valuation on a neighbourhood. Arbitrarily large multiples in either of the two sets meet such a neighbourhood, including after omitting any finite exceptional reference weights. This proves
$$
                         v_\ell G(L)=v_\ell G(L_\ell).                \tag{3}
$$
It applies also at a target principal prime, where the first native minimum gives $v_p G(M)=\nu_{p,1}$.

For each $g\ge1$ choose the least positive $a_g$ with defined $q_{6g a_g}$ and write $A_g=|\operatorname{num}(q_{6g a_g})|$. Eventual nonvanishing gives $a_g=1$ except for a fixed finite set. The two full derivative rows have one fixed common Hurwitz denominator and Gaussian bounds $\log^+|u_{c,n}|\le\frac12 n\log(n+1)+O(n+1)$. In particular $A_g$ is bounded by the absolute integral target derivative after multiplying by that common denominator. Thus $\log A_g\ll g\log(2g)$. Whenever $L_\ell=g$, (3) yields $v_\ell G(L)\le v_\ell A_g$. If $M$ has all prime factors larger than $P^\delta$, every proper divisor is at most $M/P^\delta$, so
$$
 \prod_{\ell:\,M_\ell<M}\ell^{v_\ell G(M)}
                    \ \Big|\ \prod_{\substack{g\mid M\\g<M}} A_g,
 \qquad
 \log\left(\prod_{\substack{g\mid M\\g<M}} A_g\right)
                    \ll P^{1-\delta+o(1)} .                          \tag{4}
$$
Here $M_\ell=\gcd(M,b_\ell)\ell^{v_\ell M}$ divides $M$. The last bound uses $\tau(M)=P^{o(1)}$. The estimate also allows the actual primes in (4) to be identified from a finite collection of smaller-weight primitive numerators.

## Selecting the study primes

We detail the lower sieve and the two upper estimates to keep the prime $p$ itself genuine. Write $p=6m+\sigma$ and restrict $m\equiv1\bmod6$. Then $p\equiv6+\sigma\bmod36$ lies in a fixed reduced class, of the claimed split or inert type. In the prime sequence $P<p\le2P$ in this class sieve the primes $r\ge5$ dividing $m$. For a squarefree $d$ prime to six, $d\mid m$ specifies one reduced residue of the primes modulo $36d$. The model density relative to the prime sequence is $1/\varphi(d)$. The ordinary Bombieri–Vinogradov theorem gives total remainder $O_B(P/\log^B P)$ at level $P^{1/3}$, for every fixed $B$; partial summation passes from prime logarithms to prime counts. See [Gallagher's proof of Bombieri's mean value theorem](https://doi.org/10.1112/S002557930000231X). The local product $\prod_{5\le r\le P^\delta}(1-1/(r-1))$ is asymptotic to a fixed positive constant divided by $\delta\log P$. The lower fundamental lemma of the dimension-one sieve gives, with an absolute constant $c_2>0$ independent of all sufficiently small fixed $\delta$,
$$
 \#\{p: P<p\le2P,\ m\equiv1\bmod6,\ P^-(m)>P^\delta\}
                      \ge \frac{c_2P}{\delta(\log P)^2}.
$$
Indeed the sieve ratio is $1/(3\delta)$ and the relative model error tends to zero as this ratio grows. The fundamental lemma and bounded-weight conventions are as in [the two-neighbour sieve](../notes/2026-12-12-a-quarter-level-progression-estimate-for-the-physical-theta-tests-and-two-almost-prime-neighbours-of-the-extreme-rational-weights.md).

There are only $O(P/\log^2P)$ cases with $m$ itself prime, with an absolute constant. Apply an upper sieve to the two forms $m,6m+\sigma$ over the original integer interval for $m$, sifting to $P^{\delta_0}$ for a small fixed absolute $\delta_0$. Outside the fixed small primes the two roots are distinct; the discrepancy for a squarefree modulus $d$ is bounded by $O(2^{\omega(d)})$ by counting integer residue classes. At level $P^{1/3}$ the total remainder is negligible. Thus by choosing $\delta$ sufficiently small the rough composite $m$ already provide $\gg_\delta P/\log^2 P$ cases. Discard $m$ divisible by the square of a prime exceeding $P^\delta$: there are at most $O(P^{1-\delta}+\sqrt P)$ by summing $P/r^2+1$ up to $\sqrt{2P}$. For squarefree rough composite $m$, if a prime $\ell\mid m$ has $M_\ell=M$ (with $M=m$), then $s=m/\ell> P^\delta$ divides $b_\ell=(\ell-\chi_{-3}(\ell))/6$. Hence $\ell\ll P^{1-\delta}$, and there are at most $\tau(b_\ell)$ choices for $s$. Altogether these exceptions number $O(P^{1-\delta+o(1)})$. All remaining internal primes now fall under (4).

Finally exclude other primes $6km+\tau$ for $1\le k\le c_3\log P$, $\tau=\pm1$, omitting just $(k,\tau)=(1,\sigma)$ corresponding to $p$ itself. For each such pair the rough composite cases with $6km+\tau$ prime are bounded from above by a three-dimensional upper sieve on
$$
                          m,\quad 6m+\sigma,\quad 6km+\tau .
$$
Sieve to $P^\delta$. The polynomial roots modulo $r\ge5$ are three distinct classes unless $r\mid k(k\sigma-\tau)$. In these exceptional primes the correction to the three-dimensional product is at most $1+C/r$, with $C$ absolute. A fixed finite number of smaller primes is absorbed into the constant. The sieve dimension upper bound is uniform in $k$ since every local density is at most $3/r$. The total of the elementary residue-counting errors is $O(\sum_{d\le P^{1/3}}3^{\omega(d)})=O(P^{1/3}\log^2P)$. The resulting upper bound is
$$
 \ll_\delta \frac{P}{(\log P)^3}A(k)A(|k\sigma-\tau|)
                  +O(P^{1/3}\log^2P),\qquad
                         A(u)=\prod_{r\mid u}(1+C/r).
$$
For $K\ge2$, $\sum_{u\le K} A(u)^2\ll K$ by expanding prime divisors and using the convergent product $\prod_r(1+O(r^{-2}))$. Cauchy–Schwarz bounds the sum of the two displayed factors' products by $O(K)$ over each of the permitted sign choices, including the shift by one. Taking $K=c_3\log P$ with $c_3$ sufficiently small after fixing $\delta$ leaves $\gg_\delta P/\log^2P$ primes of each type. For these primes every exterior $\ell$ with $e_p\mid e_\ell$ must exceed $cP\log P$ for an absolute $c>0$ (adjusting the constant for the two endpoints). For $\ell\nmid M$ the case $M_\ell=M$ is exactly this divisibility. Equations (3)–(4) and the definition of the gcd now give (1)–(2). The saturated exterior factor is a divisor of the minimum-weight primitive numerator; its size is not bounded here by the proper-overlap estimate.
