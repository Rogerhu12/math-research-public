# R2347 — Every multiplier class at fixed native precision for almost every moving prime and approximation to the minimum-weight rational value

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-every-multiplier-class-at-fixed-native-precision-for-almost-every-moving-prime-and-approximation-to-the-minimum-weight-rational-value.md)。以下保留全部证明正文。

# Every multiplier class at fixed native precision for almost every moving prime and approximation to the minimum-weight rational value

Let $e_p=p-\chi_{-3}(p)$, and use the original rational quotient $q_n=u_{225,n}/u_{5625,n}$ at positive six-divisible weights. Fix an integer $j\ge1$ and $A>0$. There is $K_j>0$ such that for all but $o(P/\log P)$ good primes in $P<p\le2P$, **every** $r\bmod p^j$ has both of the following samples in the same window $X<n\le2X$, $X=P^{K_j}$:
$$
 \begin{gathered}
 n_+=e_pk_+,\quad n_-=e_pk_-,\quad k_+\equiv k_-\equiv r\bmod p^j,\\
             |q_{n_+}|>(\log X)^A,\qquad |q_{n_-}|<(\log X)^{-A}.
                                                                        \tag{1}
 \end{gathered}
$$
In particular both samples for $r=1$ satisfy
$$
                     q_{n_\pm}\equiv q_{e_p}\pmod{p^{j+1}}.           \tag{2}
$$
Thus we keep the true minimum-weight value to any specified fixed absolute precision while changing the real size in either direction. The indices in (1) can be larger than the minimum itself. The choices of exceptional primes in the theorem are independent of the residue $r$.

## A sparse progression estimate

Write $D_p=e_pp^j$ and let $T(n)$ be one of the positive tests of [the quarter-level estimate](../notes/2026-12-12-a-quarter-level-progression-estimate-for-the-physical-theta-tests-and-two-almost-prime-neighbours-of-the-extreme-rational-weights.md), formed at $Y=\exp(h_1\sqrt{\log X})$. We prove for each $c=225,5625$ and sufficiently small $h_1>0$ that
$$
 \sum_{P<p\le2P}\ \max_{b\bmod D_p}
 \left|\sum_{\substack{X<n\le2X\\ n\equiv b\bmod D_p}} b_{c,n}T(n)
 - {\bf1}_{6\mid b}\frac6{D_p}\sum_{X<n\le2X}b_{c,n}T(n)\right|
               \ll_j XP^{-j}e^{-\gamma_j\sqrt{\log X}}.              \tag{3}
$$
We may first prove this over a fixed finite decomposition of the prime interval into ratio-at-most-$3/2$ intervals. If $p,q$ are different primes in one such interval, $p$ cannot divide $e_q$: an even positive multiple of $p$ is at least $2p$, which exceeds $q+1$ for large $P$. Thus a reduced denominator divisible by $p$ and dividing $D_p$ occurs for no other study prime in that interval.

Expand the residue class by additive Fourier inversion. All six CM roots give the exact displayed main term, since $6\mid e_p$ and the physical energy is supported on six-divisible weights. Fix one Fourier frequency $\eta$ of the test; its cusp height $H$ is at most $\exp(h\sqrt{\log X})$ with arbitrarily small fixed $h$ on decreasing $h_1$. It multiplies each additive angle in the resulting prefix of the physical energy. The Fourier coefficient norm of the full polynomial satisfies the same bound.

First treat non-CM additive roots whose reduced denominator $d'$ is prime to $p$. Necessarily $d'\mid e_p$, and there are $O(P/d'+1)\ll P/d'$ possible study primes for each $d'\le2P+1$, by the two residue classes $p\equiv\pm1\bmod d'$. Since $D_p\gg P^{j+1}$, summing the absolute errors from these roots costs at most
$$
  O(P^{-j})\sum_{d'\le2P+1}\frac1{d'}
   \sum_{\substack{a\bmod d',\ (a,d')=1\\ e^{2\pi i a/d'}\notin\mu_6}}
                      |E(\eta e^{2\pi i a/d'};X)| .
$$
Here $E$ is the twisted prefix of $b_{c,n}$. The absolute reduced-angle bounds in the proof of the quarter-level estimate give $O_j(XP^{-j}e^{-\gamma\sqrt{\log X}})$, also at endpoint $2X$, choosing $K_j$ sufficiently large. The bounds hold with the extra Fourier coefficient norm on taking $h$ small enough.

For the roots whose reduced denominator contains $p$, all the rational angular coordinates $x=a/d'$ in the current prime block are distinct, have denominator at most $D\ll_j P^{j+1}$, and number at most $O_j(P^{j+2})$. Their minimum spacing is $\gg_j P^{-2(j+1)}$. Each angle is counted with weight at most $P^{-j-1}$. Use the two-pole prefix majorant (5) of the quarter-level calculation. For cusp heights $Q\le q_v<2Q$, $Q\ll\sqrt X$, and angular distances at most $U$ between $e^{2\pi i x}$ and $\eta_v/\eta$, write $N(Q,U)$ for the number of pairs. As there, dyadic blocks with $X^{-1}\le U\ll1$, including the closest points in the first block, cost at most logarithms times
$$
                   \frac{N(Q,U)}{P^{j+1}Q U}.                        \tag{4}
$$
The background term is $O_j(P\sqrt X\log X)$. The two independent spacings give
$$
 N(Q,U)\ll_j Q^2(1+P^{2(j+1)}U),\qquad
 N(Q,U)\ll_j P^{j+2}(1+Q^2 U).                                      \tag{5}
$$
For $Q<P^{3/4}$ use the first estimate, and for $Q>P^{j+1+1/4}$ the second. The $U^{-1}$ part of (4) is then $O_j(XP^{-j-1/4})$, and the other terms are $O_j(P^{j+2}+P\sqrt X)$. All these bounds allow the required saving when $K_j$ is large.

## Higher degree in the two angular coordinates

It remains to treat $P^{3/4}\le Q\le P^{j+1+1/4}$. The [Cayley coordinate](../notes/2026-12-12-square-root-discrepancy-for-the-original-theta-energy-at-moving-split-prime-cusps-and-in-fixed-angular-progressions.md) in each of finitely many compact charts sends $e^{2\pi i x}$ to $f(x)=-y_*\cot(\pi x)$ or its negative reciprocal and sends the comparison cusp to a rational $y$ of height $B\ll HQ$. The angular tolerance $U$ gives $|y-f(x)|\ll U$. For fixed $j$ one can take $D,B\le P^{j+2}$ for all large $P$. Choose $m=16(j+2)$ and $R=(m+1)^2$. Use all $R$ monomials $x^i y^k$, $0\le i,k\le m$. Their evaluation at any $R$ pairs has determinant zero or modulus $\gg_m (DB)^{-mR}$ by clearing denominators row by row. On an interval of length $L$ the exact-graph determinant is $O_m(L^{R(R-1)/2})$ by divided differences. Replacing $f(x)$ by $y$ on the bounded chart changes this by $O_m(U)$, by multilinearity of the determinant and the bounded first derivatives in $y$ of the monomials. Therefore, for
$$
 L=c_m(DB)^{-2m/(R-1)},\qquad U\le P^{-C_j},
$$
the $R$-column matrix in each interval has rank less than $R$, on choosing $C_j$ sufficiently large. The number of intervals is $O_m((DB)^{2/(m+2)})\ll_j P^{1/3}$. A nonzero polynomial of bidegree at most $(m,m)$ of coefficient norm one vanishes on all pairs in each interval; here the two degrees are separate bounds, with no restriction to linear functions in either variable.

For completeness the sublevel estimate is uniform in the chosen polynomial. The analytic functions $x^i f(x)^k$ are linearly independent on any open chart: clearing the tangent or cotangent denominator turns a relation into an exponential polynomial $\sum_{v=0}^m P_v(x)e^{2\pi ivx}=0$ with $\deg P_v\le m$. The homogeneous linear-fractional coordinate change in $e^{2\pi ix}$ is invertible at the polynomial level. Exponential polynomials with distinct frequencies are independent, for example by applying powers of the distinct first-order differential operators to isolate one frequency. Compactness of the coefficient unit sphere and of the chart, together with analyticity, implies that for some finite $r_m$ one of the derivatives of orders $0,\ldots,r_m$ has absolute value bounded below at each point, uniformly over the normalized real coefficient vectors. Otherwise a convergent subsequence would give a nonzero analytic combination with vanishing full jet. Upper bounds through order $r_m+1$ give a uniform finite mesh with that lower bound on one derivative in each subinterval. As in the quartic-column determinant calculation, Rolle's theorem and divided differences show that the sublevel set with function value $O_m(U)$ lies in $O_m(1)$ intervals of length $O_m(U^{1/r_m})$. Taking $C_j$ larger if necessary, these contain only $O_m(1)$ rationals $x$ of height at most $D$ in total. Each permits only one admissible comparison point $y$ for small $U$, by rational spacing at height $B$. Thus $N(Q,U)\ll_j P^{1/3}$ in the indicated small tolerance range. In (4) this is $O_j(XP^{-j-1/2})$. For $U>P^{-C_j}$ the trivial product count costs at most $P^{C_j+O(j)}$ in (4). By choosing $K_j$ sufficiently large all these errors, including all logarithms and the Fourier coefficient norm, are negligible compared with $XP^{-j}e^{-\gamma_j\sqrt{\log X}}$. This proves (3).

## Genuine principal samples in every class

The total energy of either physical section under either tilt is between $X(\log X)^{-J_0}$ and $X(\log X)^{J_0}$, with $J_0$ fixed. By Markov's inequality in (3), all but $o(P/\log P)$ primes have error $o(XP^{-j-1}(\log X)^{-J_0})$ simultaneously in all their classes and for both sections and both fixed tilts. Use $b=e_pr$. The main terms include all these classes, and the common density $6/D_p$ cancels in their ratio. Formula (2) of the [first-layer selection](../notes/2026-12-12-extreme-rational-quotients-in-more-than-a-subpower-fraction-of-the-genuine-first-layer-directions-at-almost-every-moving-study-prime.md) gives a ratio comparable to $(\log X)^{t/2}$. The same positivity argument as there, with $|t|>4A+4$ and both signs, proves (1).

The genuine local input at integer principal weights is $q_{e_pk}=F_p(u_p^k-1)$ at inert primes in the angular normalization, with $v_p(u_p-1)=1$. At split primes there is also a multiplicative unit equal to one modulo $p^{e_pk}$, from the two connected Euler factors. Here $F_p$ is an integral power series with the unit-reference convention, as in [the positive native ratio](../notes/2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md); using the normalization with $n$ itself in the exponent merely replaces the chosen generator by its $e_p$th power, preserving valuation one. Thus if $k\equiv k_0\bmod p^j$ then $u_p^k\equiv u_p^{k_0}\bmod p^{j+1}$, and the same congruence holds for the values of $F_p$. For fixed $j$ and all the large study primes here, both Euler errors are divisible by $p^{j+1}$ whenever $k,k_0>0$. This proves (2), and the same congruence with $q_{e_pk_0}$ holds on every positive anchor class. Taking $r=p^{j-1}v$ with $p\nmid v$ also gives the true native depth $1+v_p(n)=j$ for both samples. The local order remains to be determined at a new prime.
