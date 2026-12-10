# R1787 — The exact quadratic common denominator of the cyclotomic inverse in the original Néron jet

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-exact-quadratic-common-denominator-of-the-cyclotomic-inverse-in-the-original-neron-jet.md)。以下保留全部证明正文。

# The exact quadratic common denominator of the cyclotomic inverse in the original Néron jet

Use the two distinct fixed split generators of norms $\ell_1,\ell_2$, the solution $f=f_m$ of $(D_1+(2+\zeta_m)D_2)f=C$, and the original parameter $w$ and frame $U$ of [the cyclotomic CM inverse](../notes/2026-12-10-one-cyclotomic-cm-inverse-for-both-study-types-and-the-denominators-of-its-original-nonzero-coefficients.md). Let $L\to\infty$ and take any primes $m=m(L)$ with $m/L\to\infty$, in $F_m=\mathbf Q(\zeta_m)$. Retain the prime ideals above $q\equiv1\bmod m$, and at each take the maximum denominator exponent among the coefficients through $w^L$ of $f(z(w))/U(w)$. The integral ideal $\mathfrak d_L$ so obtained satisfies
$
             \frac{\log N\mathfrak d_L}{[F_m:\mathbf Q]}
                =\frac{\log(\ell_1\ell_2)}{12}L^2+o(L^2).            \tag{1}
$
This sharpens the lower bound for the common denominator in [the angular second-moment calculation](../notes/2026-12-10-the-second-moment-in-every-fixed-angular-progression-and-a-common-denominator-of-the-original-cm-inverse-jet.md). It includes all original degrees and the possible coincidences of their prime ideals. The field varies as indicated.

## Two reductions on the set of degrees

First, the Taylor coefficients $c_n=[z^n]C$ at positive multiples of six are nonzero apart from finitely many exceptions. Here it suffices to use one retained inert prime $p$ in [the full inert residue-class interpolation](../notes/2026-12-10-the-exact-inert-factorial-content-of-the-original-theta-jets-and-the-collective-cost-of-the-six-step-reference.md). For $Q=p+1$ and all $0\le r<Q$ it gives
$
         c_{Qj+r}=\gamma_p^{\,j}M_{p,r}(j)/j!,
$
where each $M_{p,r}$ is a restricted power series on the closed integral disk and $\gamma_p\ne0$. The first-moment argument for fixed progressions in the angular second-moment calculation gives a nonzero original $c_n$ in **every** progression $n\equiv r\bmod Q$ with $6\mid r$. Thus each of these finitely many $M_{p,r}$ is nonzero. A nonzero restricted power series over a discretely valued field has only finitely many zeros in its valuation ring, by preparation or Strassmann's theorem. This proves the assertion. The argument also works in the native class where the value at zero itself vanishes. It uses no nonzero tangent at the varying study primes.

Second, from the positive multiples of six up to $L$ one can discard $o(L)$ indices so that the remaining fractions $A_n/B_n=d_1(n)/d_2(n)$ in lowest terms are distinct. To see this, draw an edge from $n$ to each $j>n$ having the same fraction, and discard the smaller endpoint of every such edge. The $\ell_1$-adic valuation of the fraction is $-n-v_{\ell_1}(d_2(n))$. At the fixed split prime $\ell_1$ the lifting-of-powers formula gives $0\le v_{\ell_1}(d_2(n))\le C+2v_{\ell_1}(n)$. Hence an edge $n\to n+k$ requires
$
                           1\le k\le C+2v_{\ell_1}(n).
$
For each fixed $k>0$ the fraction equality occurs on a set of density zero in the six-divisible indices. Indeed put $d(X)=2-X-X^{-1}$. The Laurent polynomial
$
      d(X)d(\beta_2^k Y)-d(Y)d(\beta_1^k X)
$
is nonzero: equality identically would force the two separated rational functions $d(\beta_i^k X)/d(X)$ to be constant, whereas their zero and pole at distinct points $X=\beta_i^{-k},1$ prevent this. Its zero locus on the real two-torus has Haar measure zero, for example by fixing the first variable and excluding the finite set where all coefficients in the second vanish. The points $(\beta_1^{6j},\beta_2^{6j})$ are equidistributed by independence. Given a fixed $V$, the discarded indices with $v_{\ell_1}(n)\le V$ therefore have density zero; the others number $O(L/\ell_1^V+1)$. Taking the limsup and then $V\to\infty$ proves the claimed $o(L)$.

## The common ideal

All retained $q$ exceed $L$ for sufficiently large $L$. The change from $f(z)$ to $f(z(w))/U(w)$ through this degree is invertible integral triangular with diagonal one. The local maximum denominator exponents can thus be computed before the change. Let $D_i(n)=\ell_i^n d_i(n)$, $g_n=(D_1(n),D_2(n))$, as in the cyclotomic inverse calculation. The equality
$
           d_1(n)+(2+\zeta_m)d_2(n)
               =\frac{g_n}{(\ell_1\ell_2)^n}
                          \{A_n+(2+\zeta_m)B_n\}
$
holds exactly. For each $n$ put $Z_n=A_n+(2+\zeta_m)B_n$. Its normalized logarithmic norm equals $\log(A_n+2B_n)+O(1/(m-1))$. Outside $m$, every rational prime of the norm is $1\bmod m$, and only one place above that rational prime divides $Z_n$. The omitted normalized logarithmic contribution of $m$ is at most $\log m/(m-1)$. Uniformly for $1\le n\le L$, $\log(A_n+2B_n)=O(L)$. The original $c_n$ at the retained primes are integral since $q>L$, by the Hurwitz-integral differential system for $C$.

For the upper bound of (1), the normalized common denominator is bounded by the sum of the normalized individual denominators. This is at most
$
        \sum_{6\mid n,\ 1\le n\le L}
                   \{\log(A_n+2B_n)+\log g_n+O(1/(m-1))\}.
$
The sum of $\log g_n$ is $O(L^{3/2})$. The cyclotomic inverse calculation gives
$\sum\log(A_n+2B_n)=L^2\log(\ell_1\ell_2)/12+o(L^2)$.

For the lower bound keep the distinct fractions with $c_n\ne0$ given above. The omitted $o(L)$ rows cost $o(L^2)$ in the sum of $\log(A_n+2B_n)$. At a retained prime $\mathfrak Q\mid Z_n$ use only the lower denominator exponent
$
                       (v_{\mathfrak Q}(Z_n)-v_q^+(c_n))_+ .
$
At this single place over $q$, cancellation by the rational $c_n\ne0$ costs at most its positive numerator valuation. The total normalized cost over the rows is $O_C(L^2\log(2L)/(m-1))$, by the original coefficient height bound. If a place divides both $Z_n$ and $Z_j$, its common multiplicity is at most $v_q(A_nB_j-A_jB_n)$, since $q\nmid B_nB_j$. The integer determinant is nonzero on the chosen set, and has logarithmic absolute value $O(L)$. Each pair therefore costs at most $O(L/(m-1))$ in the normalized common divisor. Subtract the total pairwise intersections from the sum of the lower divisors, which gives a lower bound on their maximum at each prime. The overlap costs $O(L^3/(m-1))=o(L^2)$, proving (1).

There is also a version explicitly on degrees $n=Bj$ with $90\mid B$ and $j\equiv1\bmod D$, where $D=\ell_1 o$ and $o$ is the order of $\beta_2$ at $\ell_1$. The fractions are now all distinct without deleting rows, since $v_{\ell_1}(d_2(Bj))$ is independent of such $j$. Taking $m\ge L^2$, the additive-coordinate common denominator for those rows has normalized logarithm
$
               \log(\ell_1\ell_2)
                  \sum_{\substack{1\le Bj\le L\\ j\equiv1\bmod D}}
                          Bj \ +\ O(L^{3/2}+L\log(2L)).                \tag{2}
$
For the uniform error use $\log(A_n+2B_n)=n\log(\ell_1\ell_2)+\log(d_1(n)+2d_2(n))-\log g_n$. The middle term is $O(\log(2n))$, by the two-logarithm bound for the fixed nontorsion $\beta_1$ and $-1$, or the fixed-base instance of (3) of [the growing-progression calculation](../notes/2026-12-10-finite-fock-gram-bounds-on-simultaneously-growing-native-progressions-of-the-original-theta-moments.md). The remaining height and overlap estimates apply unchanged. The finitely many zero rows contribute only a fixed constant. Thus (2) is an asymptotic for $B\le L^{1/2-\varepsilon}$, for every fixed positive $\varepsilon<1/2$. We may put any collection of study strides $p-\chi_K(p)$ dividing $B$ on these same native rows. The full algebraic Néron jet contains the common denominator lower bound in (2) by the unit triangular comparison on its entire degree window. No equality of denominator ideals is needed for an arbitrary extracted set of rows after changing coordinates. The leading quadratic mass in (1) lies at primes larger than the tested indices and does not give nonvanishing of the native tangent there.
