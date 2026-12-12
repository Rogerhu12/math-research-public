# R2285 — Saturated adjacent denominators, strong exterior congruences and an optimal-depth filter on original weights

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-saturated-adjacent-denominators-strong-exterior-congruences-and-an-optimal-depth-filter-on-original-weights.md)。以下保留全部证明正文。

# Saturated adjacent denominators, strong exterior congruences and an optimal-depth filter on original weights

Keep the fixed positive step $H$, the full ratios $q_n$ and the reduced denominators $D_k=\operatorname{den}(q_{H(k+1)}/q_{Hk})$ from the [true adjacent denominator calculation](../notes/2026-12-12-genuine-adjacent-denominators-their-exact-primewise-slopes-and-a-common-two-window-test.md). Enlarge the fixed excluded set as there. For a positive integer $L$ write
$$
          J(L)=\left(\gcd_{a\ge1}D_{aL}\right)_{\rm ret}.
$$
The subscript removes just the fixed excluded primes. This is a positive integer; each gcd is already determined by finitely many entries because it divides $D_L$. If $L\mid L'$ then $J(L)\mid J(L')$.

We determine how its local factors can change, optimize the size of a conductor forcing a prescribed gap in the exterior support, and give an independent filter built from three positive original weights. The filter can remove every exterior prime from a fixed finite reading without knowing its factorization.

## The exact local dependence

For a retained $t$ set $e_t=t-\chi_{-3}(t)$, $e'_t=e_t/\gcd(e_t,H)$ and $g_t(L)=\gcd(L,e'_t)$. Then
$$
       v_t J(L)=v_t J\big(g_t(L)t^{v_t L}\big)
                       \le v_t D_{g_t(L)t^{v_tL}} .                  \tag{1}
$$
In fact the closure of the positive multiples of $L$ in
$\mathbf Z/e'_t\mathbf Z\times\mathbf Z_t$ is the product of the subgroup of multiples of $g_t(L)$ and the ball $t^{v_tL}\mathbf Z_t$. This follows by CRT since $t\nmid e'_t$. At every sampled index the valuation of $D_a$ is locally constant on this two-factor space near that sample. At a split prime both positive angular moment ratios have continuous numerator and denominator on their fixed tame components, with separate Euler factors that are units on the positive samples. At an inert prime the Taylor ratios in each positive residue are the quotients of the restricted functions $T_{F,h}((n-h)/e_t)$ in the [carry-free formulas](../notes/2026-12-11-the-true-inert-weight-reflection-and-the-carry-free-transport-of-the-complete-mixed-angular-table.md). Each denominator and numerator used at the sampled point is nonzero. The upper and lower neighbors are evaluated in their own fixed components, which may differ. Hence two sets of indices with the same closure reproduce each other's sampled valuations. Their minima coincide, proving (1).

Let $S$ be the retained primes up to $m$, put $P=\prod_{p\in S}p$, and require $e'_p\mid L$ for every $p\in S$. Suppose all prime factors of $L$ are at most $m$. At each $p\in S$ the saturated shallow and deep readings have the values in the two-window test, so
$$
 v_p\frac{J(LP)}{J(L)}=\nu_{p,2+v_pL}-\nu_{p,1+v_pL}\ge d_p.       \tag{2}
$$
Indeed all the lower weights $HaL$ are in the principal component and the upper neighbors have unit ratio. The nonzero first face of degree less than $p-1$ is attained among $a=1,\ldots,p-1$. At each retained exterior prime $t>m$, an increase requires
$$
 d=g_t(LP)\mid LP,\qquad d\nmid L,\qquad
               t\equiv\chi_{-3}(t)\pmod d,\qquad t\mid D_d.          \tag{3}
$$
The first two requirements follow from (1), since $v_tL=v_t(LP)=0$ and the two gcds with $e'_t$ must differ. The last one follows from the upper bound in (1). For $E$ the exterior factor of $J(LP)/J(L)$ this gives the finite, genuine bound
$$
 E\ \mid\!
 \prod_{\substack{d\mid LP\\d\nmid L}}\ \
 \prod_{\substack{t>m\ {\rm retained}\\ \gcd(LP,e'_t)=d}}
                                  t^{v_t D_d},\qquad
 \log E\ll_H \log(2LP)\big(\sigma_1(LP)-\sigma_1(L)\big).            \tag{4}
$$
Only prime factors of the indicated actual $D_d$ enter the product. The last inequality uses $\log D_d\le h(q_{Hd})+h(q_{H(d+1)})\ll_H d\log(2d)$, from the fixed Hurwitz denominators and Gaussian bounds. The estimate is much larger than an order-$m$ bound in the relevant windows.

## Strong rays for each mixed change

For a nonempty subset $I\subset S$ define the rational number
$$
 C_I(L)=\prod_{U\subset I}J\left(L\prod_{p\in U}p\right)^{(-1)^{|I|-|U|}},
 \qquad M_I=\prod_{p\in I}p^{v_p(HL)+1}.
$$
The quotient $J(LP)/J(L)$ is the product of the $C_I(L)$ over all nonempty subsets. At $t>m$, if $p^{v_p(HL)+1}\nmid e_t$ for any $p\in I$, all valuations in the mixed change cancel in pairs indexed by $U$ and $U\cup\{p\}$, by (1). Thus every exterior prime occurring in the reduced numerator or denominator satisfies the simultaneous congruence
$$
                          t\equiv\chi_{-3}(t)\pmod {M_I}.             \tag{5}
$$
The sign in all the prime-power conditions is the same. At the target places $e'_t\mid L$, so the local valuation depends only on $v_tL$ in this family. All target contributions to $C_I$ vanish for $|I|\ge2$. Its reduced positive numerator and denominator are then each $1$ or $-1\bmod M_I$. In a singleton step $I=\{p\}$, remove the exact power of $p$ in (2); what remains is a positive integer $1$ or $-1\bmod M_I$. It is either one or at least $M_I-1$.

For any real $Y\ge m+1$ take
$$
 L=\prod_{\substack{l\le m\\l\ \mathrm{prime}}}
       l^{\max(0,\,\lfloor\log_l(Y+1)\rfloor-v_l H)} .              \tag{6}
$$
All $e'_p$ for $p\in S$ divide $L$, since $e_p\le m+1$ is even and all of its prime factors are at most $m$ for sufficiently large $m$. For each $l\le m$ the next possible exterior modulus $l^{v_l(HL)+1}$ is strictly greater than $Y+1$. These are the minimum nonnegative exponents giving these prime-power inequalities separately. In particular there is no exterior factor up to $Y$, and all candidates above $Y$ are in a union of rational prime progressions of upper relative density $O(\pi(m)/Y)$. For fixed $m,Y$ this follows by summing the two prime progression densities $1/\varphi(l^{v_l(HL)+1})$ over $l\in S$. This is a bound on candidate rays; the actual factors for a fixed pair $L,LP$ are finite and also satisfy (4).

The size of (6) satisfies $\log L\le\pi(m)\log(Y+1)$ and is at least $\pi(m)\log(Y+1)-\vartheta(m)-\log H$. At fixed $c\ge1$, choosing $Y=m^c+1$ gives $\log L=(\lfloor c\rfloor+o(1))m$. The additional prime powers beyond $\lfloor c\rfloor$ copies of each prime have bases at most $(Y+1)^{1/(\lfloor c\rfloor+1)}$, giving an $o(m)$ total. At $Y=\exp((\log m)^2)$ the prime number theorem gives $\log L=(1+o(1))m\log m$. Thus the leading logarithmic size of a factorial can protect a range extending far beyond every fixed power of $m$.

## A true denominator with opposite behavior inside and outside the target set

Fix any nonempty finite set $S$ of retained primes and $P=\prod_{p\in S}p$. For positive integers $r$ tending to infinity take
$$
 h_r=H\lfloor\log\log(r+10)\rfloor!,\qquad
      C_r=\left(h_r\Big/\prod_{p\in S}p^{v_ph_r}\right)^2.
$$
Choose the least positive solution of
$$
                  a_r\equiv0\bmod P^r,\qquad a_r\equiv-1\bmod C_r .
$$
Then $P^r\le a_r\le P^r C_r$, $\log h_r=o(r)$, and
$$
              \log(h_r(a_r+1))=r\log P+o(r),\qquad
                          v_pa_r=r+o(r)\quad(p\in S).                \tag{7}
$$
The upper bound on the excess in the second formula follows by applying the size bound to $a_r/P^r$. The first is the least possible leading size under $P^r\mid a_r$.

Using only actual positive weights define
$$
       X_r=\frac{q_{h_r(a_r+1)}}{q_{h_r}\,q_{h_ra_r}},
                         \qquad \mathcal D_r=\operatorname{den}(X_r).
 \tag{8}
$$
For every fixed retained $t$ all three weights eventually lie in the principal branch, and all go to zero $t$-adically. Let $s_t$ be the valuation of the leading Taylor coefficient of the genuine weight function $f_t(z)=F_t(\exp(z\log u_t)-1)$. At every sufficiently deep principal weight the valuation equals $s_t+d_t v_t(n)$, including the ordinary Euler unit. Thus (8) gives the exact eventual equality
$$
       v_t X_r
          =d_t\{v_t(a_r+1)-v_t(a_r)-v_t(h_r)\}-s_t .                \tag{9}
$$
For $p\in S$ this implies $v_p\mathcal D_r=d_p r+o(r)$. For $t\notin S$ fixed and retained, $v_t(a_r+1)\ge2v_t h_r$ and $v_t a_r=0$ eventually; hence $v_tX_r\to+\infty$ and $v_t\mathcal D_r=0$ eventually. The same single sequence works for every fixed exterior place. No list of factors of the input gcd enters (7)–(9).

In particular for every fixed positive integer $J$ supported on retained primes, $\gcd(J,\mathcal D_r)$ eventually equals its exact $S$-part. Apply this simultaneously to $J(LP)$ and $J(L)$: the quotient of the two filtered gcds eventually equals the positive integer supported precisely by the target contributions (2), with no exterior factor. The same operation on the retained parts of the two finite windows also isolates their target valuations.

One direct expression in the ordinary size of positive integers is
$$
 \lim_{r\to\infty}\frac{\log\gcd(\mathcal D_r,P^{2r})}{r\log P}
                 =2-\frac{\sum_{p\in S,\ d_p=1}\log p}
                                 {\sum_{p\in S}\log p}.              \tag{10}
$$
This follows by truncating each target valuation at $2r$ in (9). The denominator in the normalization is asymptotic to the logarithm of the largest original weight in (8). Equations (4)–(10) distinguish the conductor cost of excluding exterior primes from the cost of bounding the genuine target multiplicities. A uniform strict upper bound below two on the left of (10) for growing target sets would prove positive upper weighted density of finite usual primary groups. The available Gaussian bound on individual full moments does not give that estimate.
