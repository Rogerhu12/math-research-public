# R1805 — The common denominator of the original CM inverse at almost all bounded translates in one fixed number field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-common-denominator-of-the-original-cm-inverse-at-almost-all-bounded-translates-in-one-fixed-number-field.md)。以下保留全部证明正文。

# The common denominator of the original CM inverse at almost all bounded translates in one fixed number field

Fix an odd prime $m_0\ge5$, $F=\mathbf Q(\zeta_{m_0})$, $f=[F:\mathbf Q]$, and the two original CM rotations of distinct split norms $\ell_1,\ell_2$ in [the cyclotomic CM inverse](../notes/2026-12-10-one-cyclotomic-cm-inverse-for-both-study-types-and-the-denominators-of-its-original-nonzero-coefficients.md). Take any fixed $\varepsilon>0$. For each $L$ let $H$ be a power of two between $L^{1+2\varepsilon}$ and $2L^{1+2\varepsilon}$, and let $Q=L^{1+\varepsilon}$. For $a=1,\dots,H$ write
$$
  \kappa_a=2+\zeta_{m_0}+a/H,\qquad
  (D_1+\kappa_a D_2)f_a=C,\qquad f_a(0)=0,
$$
where $C=\sigma^{90}P_{225}(\wp^3)$ in Néron coordinates on $E_1$. Let $\mathfrak d_{a,L}$ be the common denominator ideal of the coefficients through degree $L$ of $f_a(z(w))/U(w)$, retaining only places above $q>Q,\ q\equiv1\bmod m_0$. Then
$$
 \frac1H\sum_{a=1}^{H}
   \left|\frac{\log N\mathfrak d_{a,L}}{fL^2}
               -\frac{\log(\ell_1\ell_2)}{12}\right|
                                    \ \longrightarrow\ 0 .             \tag{1}
$$
This gives the ascribed quadratic cost outside a growing prime cutoff for a proportion tending to one of the translates, in a single fixed number field. The coefficients $\kappa_a$ have logarithmic height $O(\log L)$, archimedean real part at least one and absolute value at most four at every embedding. At every unramified study prime outside $2m_0\ell_1\ell_2$ not congruent to one modulo $m_0$, the valuation and Iwasawa unit criteria of the cyclotomic inverse calculation hold for every $\kappa_a$: its residue remains outside $\mathbf F_p$ after addition of the rational $p$-integer $a/H$. This includes both reduction types with the same original multipliers. The shifts vary in (1); that averaging does not imply (1) for one prespecified rational shift.

Use the notation $d_i(n)=2-\beta_i^n-\beta_i^{-n}$, $A_n/B_n=d_1(n)/d_2(n)>0$ in lowest terms, and $g_n=(\ell_1^nd_1(n),\ell_2^nd_2(n))$. Define the algebraic integer
$$
 Z_{n,a}=H A_n+(2H+a)B_n+H B_n\zeta_{m_0}.
$$
Then $d_1(n)+\kappa_a d_2(n)=g_n Z_{n,a}/(H(\ell_1\ell_2)^n)$. For every $a$ and $n\le L$, the archimedean bounds give
$$
       f^{-1}\log|N Z_{n,a}|
                    =\log(A_n+2B_n)+O(\log(2H)).                      \tag{2}
$$
We use the estimates $\log(A_n+B_n)\ll n$, $\sum_{n\le L}\log g_n=O(L^{3/2})$, and
$$
 \sum_{6\mid n,\ 1\le n\le L}\log(A_n+2B_n)
                   =\frac{\log(\ell_1\ell_2)}{12}L^2+o(L^2)
$$
from [the exact quadratic common-denominator calculation](../notes/2026-12-10-the-exact-quadratic-common-denominator-of-the-cyclotomic-inverse-in-the-original-neron-jet.md). That calculation also provides a subset of the six-divisible degrees, omitting $o(L)$, on which $c_n=[z^n]C\ne0$ and the $A_n/B_n$ are pairwise distinct. The sum of $\log(A_n+2B_n)$ over this subset has the same leading term. Write $\mathbb E_a$ for the uniform arithmetic average over $1\le a\le H$.

## Primes up to the cutoff

An odd prime $q\ne m_0$ dividing $Z_{n,a}$ must satisfy $q\equiv1\bmod m_0$: it cannot divide $B_n$, and otherwise the reduction of $\zeta_{m_0}$ must lie in $\mathbf F_q$. For $q=m_0$ the valuation normalized by $v_q(q)=1$ is at most $1/(m_0-1)$, since $\zeta_{m_0}-1$ has that valuation and the other coefficients are rational integers (if $q\mid B_n$, the valuation is zero). At $q=2$ the residue of $\zeta_{m_0}$ lies outside $\mathbf F_2$. Consequently $v_2(Z_{n,a})\le v_2(H)+v_2(B_n)$ at every place there. One has $v_2(B_n)\ll1+\log(2n)$, by lifting powers of the two fixed $2$-adic units $\beta_i$ in the unramified quadratic field. Explicitly their residues have odd order dividing three; after a fixed power they lie in $1+4\mathcal O$, where the valuation of the difference of a power from one increases by $v_2$ of its exponent. The bounded exceptional parity classes satisfy the same upper bound.

At an odd split-complete $q\ne m_0$, for each $\mathfrak q\mid q$ and each $k\ge1$, divisibility by $\mathfrak q^k$ is either impossible or gives one congruence modulo $q^k$ on $a$. The local ring is $\mathbf Z_q$ and $B_n$ is a unit in the possible case. Thus the proportion is at most $q^{-k}+H^{-1}$. By (2) all nonempty conditions have $k\ll_F(L+\log(2H))/\log q$. Summing over $k,q\le Q$ gives the following upper bound per row on the expected normalized logarithmic contribution of these primes to $Z_{n,a}$:
$$
       O_F\left(\log(2Q)+\frac{Q(L+\log(2H))}{H}\right).
$$
Indeed $\sum_{q\le Q}\log q/(q-1)\ll\log(2Q)$ by the elementary Chebyshev bound. Adding the two exceptional prime costs above and summing over $n\le L$ still gives $o(L^2)$, by the choices of $Q,H$.

## Large primes, numerator cancellation and repeated rows

Every retained $q>Q$ exceeds $L$, so $c_n$ is $q$-integral and the full $z$-to-$w,U$ coefficient change is invertible integral triangular. On the chosen nonzero rows, canceling a distinguished denominator prime of $Z_{n,a}$ against $c_n$ costs at most $v_q^+(c_n)$ at each place. For each such fixed place the probability it divides $Z_{n,a}$ is at most $q^{-1}+H^{-1}$. The expected total normalized cancellation cost therefore is at most
$$
       (Q^{-1}+H^{-1})\sum_{n\le L,\ c_n\ne0}\log|\operatorname{num}(c_n)|
                            \ll_C (Q^{-1}+H^{-1}) L^2\log(2L).
$$
Here the fixed polynomial differential system for the original section gives the rational numerator bound.

For two different indices of the chosen set a common place above $q>Q$ has multiplicity at most $v_q(A_nB_j-A_jB_n)$. Indeed the cross difference of the two $Z$'s, after multiplication by the opposite $B$, equals $H(A_nB_j-A_jB_n)$; all the necessary denominators are $q$-units. The integer is nonzero and its logarithmic size is $O(L)$. Once again the probability that the place divides even the first $Z$ is at most $q^{-1}+H^{-1}$. Thus the expected normalized sum of all pairwise overlap costs is $O((Q^{-1}+H^{-1}) L^3)=o(L^2)$. This controls coincidences on a common residue-field embedding of the fixed number field, including arbitrarily deep repeated divisibility.

Prime by prime, the maximum valuation is at least the sum of the nonnegative lower denominator valuations minus all pairwise minima. Starting from (2), remove the small-prime contribution, the possible numerator cancellation, and the pairwise repeated factors just estimated. The expected normalized logarithmic common denominator, divided by $L^2$, has lower limit at least $\log(\ell_1\ell_2)/12$. Conversely summing $\log g_n+f^{-1}\log|NZ_{n,a}|$ over all six-divisible rows gives $(\log(\ell_1\ell_2)/12+o(1))L^2$ as a uniform upper bound before any cancellation or repeated places. These two inequalities imply (1). In particular this argument charges genuine primes beyond the entire Taylor window and uses the same maximum denominator exponents in the original Néron frame. The size of the reference denominators in the unmodified native Hankel determinant is a separate arithmetic question.
