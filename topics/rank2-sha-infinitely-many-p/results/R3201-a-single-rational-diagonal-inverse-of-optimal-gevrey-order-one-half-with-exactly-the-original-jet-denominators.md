# R3201 — A single rational diagonal inverse of optimal Gevrey order one half with exactly the original jet denominators

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-single-rational-diagonal-inverse-of-optimal-gevrey-order-one-half-with-exactly-the-original-jet-denominators.md)。以下保留全部证明正文。

# A single rational diagonal inverse of optimal Gevrey order one half with exactly the original jet denominators

Use $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, the fixed original $G(z)=\sum_{n>0}a_nz^n$, $z=\log_A(t)$ for $t=-x/y$. Thus $G/\delta$ has rational coefficients and only $6\mid n$ occur. Keep $S$ as in [the original jet class](../notes/2026-12-13-a-sharp-square-root-set-of-actual-endomorphisms-and-the-exact-exponential-growth-of-the-global-original-jet-class.md), including $2,3,5$. For each split $p\notin S$ let $g_p$ be the least positive integer generating $(\mathbf Z/p^2)^\times$. Put
$$
 w_q(n)=\sum_{j\ge1}\lfloor n/q^j\rfloor,\quad
 q_p=\begin{cases}p&p\text{ split},\\p^2&p\text{ inert},\end{cases}\qquad
 M_n=\prod_{p\notin S} p^{w_{q_p}(n)} .
$$
There is an explicit rational sequence $b_n$ for $n\ge1$ with
$$
 b_n=0\quad(6\nmid n),\qquad |b_n|\le M_n/2,\qquad
 \operatorname{den}(b_n)=\prod_{\substack{p\notin S\ {\rm split}\\p-1\mid n}}
                                 p^{4(1+v_p(n))}.                       \tag{1}
$$
It gives one rational series
$$
             F(t)=\frac1\delta\sum_{n\ge1}a_n b_n\,\log_A(t)^n .          \tag{2}
$$
For **every** $H$, the prime-to-$S$ part of the least common denominator of $F$ through degree $H$ equals the order $L_H$ of the actual class of $G$ in the cited fourth-difference jet quotient. In particular its full prime-to-$S$ denominator support is exactly the set of split $p\notin S$ with $d_p(G)<4$. Each such prime has finite entire usual primary, and
$$
       \lim_{H\to\infty}\frac{\log L_H}{H}
                =\sum_{\substack{p\notin S\ {\rm split}\\d_p(G)<4}}
                                         \frac{\log p}{p-1}.
$$
The formal series (2), in either the additive or the physical parameter, has **exact Gevrey order one half** in the coefficient convention
$$
 \inf\{s\ge0:\ |[t^n]F|\le C^{n+1}(n!)^s\ \text{for some }C\}.
$$
The infimum is attained. This reduces the order four of the [elliptic Bernoulli–Hurwitz construction](../notes/2026-12-09-an-elliptic-bernoulli-hurwitz-series-with-integral-coefficients-at-inert-primes-and-the-original-ordinary-fourth-order-test.md) while using the Néron coordinate on the original curve. We also give a lower bound allowing just **one** smoothing at each split prime. The new multipliers are defined by integral interpolation on the two different local rings, not as the moments of a meromorphic CM kernel.

## Constructing the multiplier

For $p\notin S$ let $O_p=\mathbf Z_p$ at split primes and $O_p=\mathcal O_K\otimes\mathbf Z_p$ at inert primes. At the split primes work with one connected mark. For $n>0$ prescribe the local reference
$$
 r_{p,n}=\begin{cases}(g_p^n-1)^{-4}& p\text{ split},\\0&p\text{ inert}.\end{cases}
$$
Take $r_{p,0}=b_0'=0$. We first choose $b_n'\in\mathbf Q$ at **all** degrees, so that the functional
$$
          \ell_p: U^i\longmapsto b_i'-r_{p,i}
$$
maps every polynomial over $\operatorname{Frac}O_p$ integer-valued on $O_p$ into $O_p$. This condition is imposed through the current degree. To see the recursion, enumerate $u_0,u_1,\ldots$ by writing the indices in base $q_p$ and replacing their digits by distinct residue representatives in base $p$, starting at zero. The polynomials
$$
                     p^{-w_{q_p}(n)}\prod_{j<n}(U-u_j)
$$
form a triangular $O_p$-basis for the integer-valued polynomials. In each residue class modulo $p^k$ there are at least $\lfloor n/q_p^k\rfloor$ of the first $n$ entries, with equality in the class of $u_n$. This proves integrality and a unit value at $u_n$, and successive evaluation proves the basis assertion.

Thus at step $n$ exactly one coset modulo $p^{w_{q_p}(n)}O_p$ is allowed for $b_n'$. It is invariant under local conjugation since the prior moments are rational and the integer-valued space is invariant. At inert primes taking the half trace supplies a rational local representative. For $p>n+1$ the allowed set on $\mathbf Q_p$ is $\mathbf Z_p$ because the reference is integral and $w_{q_p}(n)=0$. At $p\in S$ simply require integrality. Clearing the finite denominators and applying CRT gives one rational coset modulo $M_n\mathbf Z$. Take its representative in $[-M_n/2,M_n/2)$ and continue. This is effective with finite residues: the digits at inert primes may be chosen in $\mathcal O_K$ and the monic product evaluated by formal expansion. Since $U^n$ itself is integral, the nonintegral part at each split $p$ is exactly that of $r_{p,n}$, giving the valuation in (1) by lifting powers. Set $b_n=b'_n$ for $6\mid n$ and zero otherwise. All discarded terms had integral reference at every split prime.

## Equality of every jet denominator

For each $k$ the polynomial
$$
 Q_k(U)=[t^k]\ \delta^{-1}\sum_{n>0}a_n U^n\log_A(t)^n
$$
is integer-valued on $O_p$ outside $S$. Indeed, at global CM integers it is the coefficient of the integral pullback of $G/\delta$ by their endomorphisms. These integers are dense at either kind of place, and the displayed polynomial is continuous. Applying $\ell_p$ shows that (2) differs coefficientwise by an integral series from zero at inert primes and from
$$
                (\sigma_{g_p}-1)^{-4}(G/\delta)
$$
at split primes, with the inverse on zero-constant jets and $\sigma_c$ the pullback by $[c]$. The discarded terms affect none of these polynomials. The least power of $p$ clearing the inverse through degree $H$ is exactly the order of $G$ modulo $(\sigma_{g_p}-1)^4$ on that jet, since $\delta$ is a unit and the operator invertible in characteristic zero. The two marks give the same valuation by rationality. The local image theorem and growth formula of the original jet class now prove the denominator claims.

## The size of the interpolation lattice

One has
$$
                  \log M_n=\tfrac12 n\log n+O(n).                       \tag{3}
$$
For an elementary verification, the count of integral ideals of $K$ of norm at most $x$ is $cx+O(\sqrt x)$ with $c>0$, by the Eisenstein lattice disk count modulo the six units. Sum the logarithms of the norms of these ideals in two ways. Partial summation gives $cx\log x+O(x)$. Factoring the ideals gives
$$
       cx\sum_{N\mathfrak p^j\le x}
             \frac{\log N\mathfrak p}{N\mathfrak p^j}+O(x).
$$
Indeed the error is bounded by a constant times $\sqrt x\sum_{N\mathfrak p^j\le x}(\log N\mathfrak p)/(N\mathfrak p^j)^{1/2}=O(x)$ by the elementary Chebyshev bound on rational prime powers and partial summation. The powers $j>1$ and the inert primes have bounded reciprocal logarithmic sum. Hence $\sum_{p\le x,\ {\rm split}}(\log p)/p=\tfrac12\log x+O(1)$. In $M_n$ the inert contribution and the split terms beyond the first power cost $O(n)$, and replacing the first floor by $n/p$ costs $O(n)$ once again by Chebyshev. This proves (3). Since $G$ is a convergent complex germ, (1) and (3) give the claimed Gevrey upper bound.

## A matching obstruction under a single smoothing

More generally suppose $b_n\in\mathbf Q$ vanishes off multiples of six, has infinitely many distinct denominator primes and its common denominator through degree $N$ is at most $\exp(CN)$. Suppose that at all sufficiently large split $p$ the sequence
$$
                         s_n=(2^n-1)^4 b_n\qquad(n\ge1)
$$
is the moment sequence of an integral functional on the integer-valued polynomials on $\mathbf Z_p$. Equivalently for our argument it suffices to require integrality on such polynomials with zero constant. Then
$$
                \limsup_{6\mid n,\ n\to\infty}
                    \left(\frac{|b_n|}{\sqrt{n!}}\right)^{1/n}>0.       \tag{4}
$$
These hypotheses hold for (1). Indeed the log common denominator of $b_n$ is at most $4\sum_{p\le N+1}\log p+4\sum_{p\le\sqrt N+1}\lfloor\log_p N\rfloor\log p=O(N)$, since $p\mid n$ and $p-1\mid n$ imply $p(p-1)\le N$. For the smoothing of the integral correction use the fourth power of the difference of substitution $U\mapsto2U$ and the identity on integer-valued polynomials. For the reference, choose positive integers $j$ along which $g_p^j\to2$ in $\mathbf Z_p^\times$. Then for each $n>0$
$$
       (2^n-1)^4 r_{p,n}=\lim_j\left(\sum_{i=0}^{j-1}(g_p^i)^n\right)^4 .
$$
These are limits of moments of finite integral sums of point masses at products of four units. For the projection onto multiples of six average over $\mu_6\subset\mathbf Z_p^\times$. All these operations preserve the required integrality on each fixed test polynomial.

To prove (4), consider $D_m=\det(s_{1+i+j})_{0\le i,j<m}$. Replacing row and column monomials by monic falling factorials gives
$$
              v_p(D_m)\ge2\sum_{i<m}v_p(i!)
$$
at the indicated split primes, since $U\binom Ui\binom Uj$ is integer-valued with zero constant. By (3), with the $O(n)$ inert part omitted, this requires for nonzero $D_m$
$$
                \log|D_m|\ge \tfrac12 m^2\log m-O(m^2).                \tag{5}
$$
The denominator cost is $O(m^2)$ by hypothesis. If (4) fails, for every $B>0$ we have $|s_n|\le C_B e^{-Bn}\sqrt{n!}$. In each permutation term the sum of the indices is $m^2$ and each index is at most $2m$. Thus
$$
        \log|D_m|\le\tfrac12 m^2\log(2m)-Bm^2+m\log C_B+\log(m!).
$$
Taking $B$ large forces all sufficiently large $D_m$ to vanish.

For completeness this implies rationality of $\sum s_n T^n$. Take the largest nonsingular principal size $r$, allowing size zero, for the form $\langle U^i,U^j\rangle=s_{1+i+j}$. There is a monic degree-$r$ polynomial $Q$ orthogonal to powers of degree below $r$. If $k\ge r$ is the first index with $\langle Q,U^k\rangle\ne0$, use the basis of monomials of degree below $r$ followed by $Q,UQ,\ldots,U^{k-r}Q$. The cross block is zero, and the last block is antitriangular with nonzero antidiagonal, contrary to maximality. Hence $Q$ gives a constant recurrence.

Now $S(T)=\sum_{n>0}s_nT^n$ rational implies that
$$
               B(T)=\sum_{n>0}b_n T^n
                   =\sum_{k\ge4}\binom{k-1}3 S(T/2^k)
$$
is meromorphic on the entire plane by normal convergence of the tail. Its common denominator bound forces rationality as well. Indeed for every large $R$ subtract the finitely many complex polar parts through a circle of radius $R$ missing poles. Their coefficient Hankel matrix has fixed finite rank $r_R$, and the remaining coefficients have size at most $C_R R^{-n}$. In the size $m$ determinant of $(b_{1+i+j})$ expand multilinearly by columns. At most $r_R$ columns can come from the polar parts, whose entries are at most exponential in $m$ for fixed $R$. In a permutation term the remaining indices therefore sum to at least $m^2-2mr_R$, giving log absolute value at most $-m^2\log R+O_R(m\log m)$ for the determinant. Its log denominator is $O(m^2)$ independently of $R$. Take $R$ large and apply the same recurrence argument. A rational series over $\mathbf Q$ has only finitely many denominator primes, a contradiction. This proves (4).

Finally, on the retained multiples of six the [absolutely convergent CM sum](../notes/2026-12-13-one-positive-rational-sequence-has-every-original-ordinary-order-as-an-exact-denominator-slope-and-a-simultaneous-smooth-part-threshold.md) gives $|a_n|^{1/n}\to 90/|\Omega|>0$. Thus the same lower order holds for the actual additive coefficients of (2). Composition by a convergent germ vanishing at zero preserves every upper bound $C^{n+1}(n!)^s$ for $s\ge0$, by the geometric coefficient bound for its first $n$ powers and $j!\le n!$ for $j\le n$. Applying this also to the analytic inverse proves exact order in $t$.

The infinitely many denominator primes in (1) are those of the multiplier alone. The surviving primes in (2) after multiplication by the true source and return to the curve are the arithmetic question. The proof of (4) cannot replace the former support by the latter.
