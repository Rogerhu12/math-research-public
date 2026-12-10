# R1634 — One strongly divisible denominator sequence from two fixed divisors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-two-integer-fixed-divisors-and-one-strongly-divisible-denominator-sequence-for-both-study-prime-types.md)。以下保留全部证明正文。

# Two integer fixed divisors and one strongly divisible denominator sequence for both study-prime types

Let $C=s_{225}$, $U=(\sigma/w)^{90}$ on $E_1:y^2=x^3+1$, in the fixed reduced additive coordinate. Write $h_n(S)=n![z^n]S(z)$. For each positive $n$ divisible by six the following recipe uses integer polynomial values, the integer $n!$ and the two rational Hermite values $h_n(C),h_n(U)$. Its inputs are fixed before choosing a study prime.

Put $\delta^2=-3$ and form
$$
 A_n(s)=\frac{(s+\delta)^n-(s-\delta)^n}{2\delta},\qquad
 T_n(s)=(s^2+3)^nA_n(s).
$$
They belong to $\mathbf Z[s]$. For an integer polynomial $f$ use its positive fixed divisor $\operatorname{fd}(f)=\gcd\{f(k):0\le k\le\deg f\}$. Newton differences in the integral binomial basis show that this is the gcd over all $k\in\mathbf Z$. Let $I_n,B_n$ be the fixed divisors of $A_n,T_n$ respectively, with all factors in the fixed exceptional set $S$ removed. The set includes $2,3,5$ and the exceptions of [the two-type primal comparison](R1585-the-exact-second-difference-lattice-of-the-original-ordinary-logarithm.md). Define
$$
 \Lambda_n=\gcd\big(n!,\,|\operatorname{num}h_n(U)|,\, I_n^n\big),
 \qquad d_n=\frac{108h_n(C)}{\Lambda_n B_n^2},\qquad
 b_n=\operatorname{den}(d_n).                                      \tag{1}
$$
Use $\operatorname{num}(0)=0$ and $\operatorname{den}(0)=1$. The factor $108$ clears the fixed scalar in the [six-sigma formula for $C$](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). Indeed $108/(36\delta)=-\delta$ is integral, every CM argument multiplier is integral, and the $E_1$ sigma series is Hurwitz integral over $\mathbf Z$ by [Ônishi's theorem](https://arxiv.org/abs/1003.2927) with Weierstrass parameter $\mu_1=0$. The product's rational Hermite values after this multiplication are integers.

For $p\notin S$ use $r_p=p-\chi_K(p)$ and $s_p=v_p(a_p^*)$, with the value $+\infty$ allowed. Here $a_p^*$ is the genuine ordinary logarithmic moment or the marked inert derivative of the primal comparison. Then
$$
 v_p(b_n)=
 \begin{cases}
       (1+v_p(n)-s_p)_+,&r_p\mid n,\\
       0,& r_p\nmid n .
 \end{cases}                                                       \tag{2}
$$
There are no factors from $S$. In particular (1) gives a single rational sequence with its denominator at every study prime, without choosing a character lift at each window or computing any $a_p^*$ to define its terms.

## Integer fixed divisors on the norm-one torus

At $p>3$ inert in $K$ the map $s\mapsto (s+\delta)/(s-\delta)$ gives a bijection from $\mathbf P^1(\mathbf F_p)$ to the norm-one subgroup of $\mathbf F_{p^2}^\times$, with infinity mapping to one. Every finite $s$ has $s^2+3$ a unit. The group has order $p+1$. Thus if $p+1\nmid n$, some integer $s$ makes $A_n(s)$ a unit. If $p+1\mid n$, every value of $A_n$ is divisible by $p^{1+v_p(n)}$ by lifting the exponent. Equality is attained: take an $s$ giving a generator in the residue group. Under $s\mapsto s+pk$ the coefficient of $pk$ in the Cayley coordinate is $-2\delta/(s-\delta)^2$, a unit. Raising to $p+1$ also has unit derivative there, so one may choose $k$ with the first principal-unit digit nonzero. The same estimates hold for $T_n$.

At a split prime choose either root of $\delta^2=-3$ in $\mathbf Z_p$. The same map on the complement of $s=\pm\delta$ in $\mathbf P^1(\mathbf F_p)$ gives $\mathbf F_p^\times$, with infinity mapping to one. At either excluded residue $A_n(s)$ is a unit, so $I_n$ has no split prime divisor. At these residues the factor $(s^2+3)^n$ supplies at least valuation $n$ to $T_n$. At every other residue it is a unit. The preceding generation and unit-derivative argument now uses $p-1$ and $n\ge1+v_p(n)$. Therefore
$$
 v_p B_n=\mathbf1_{r_p\mid n}(1+v_p(n)),\qquad
 v_p I_n=\mathbf1_{p\ {\rm inert}}v_p B_n .                        \tag{3}
$$

## The extra factorial at inert primes

If $p$ is inert and $n=r_pj$, the exact identity is
$$
             v_p h_n(U)=v_p(n!)-j-v_p(j!).                          \tag{4}
$$
Use the integral invariant companion module [R1585, (4)](R1585-the-exact-second-difference-lattice-of-the-original-ordinary-logarithm.md) through degree $n$, with $g=(1+p\delta)/(1-p\delta)$, $x_i=g^{r_pi}-1$, and cyclic vector the tame projection of $U$. In its polynomial basis, vanishing at all preceding invariant indices is the condition that the representing polynomial of degree at most $j$ vanish at $x_0,\ldots,x_{j-1}$. Such an integral polynomial is an integral multiple of $\prod_{i<j}(T-x_i)$, by monicity. Thus the ideal of attainable $n$-th Hermite values is $h_n(U)p^{j+v_p(j!)}\mathcal O$. In the original integral frame these same invariant jets vanish through degree $n-1$, and the leading $w^n$ coefficient can be any integer locally: apply the integral tame projector to $w^n$, with diagonal one in degree $n$. Their $n$-th Hermite values generate $n!\mathcal O$. This proves (4), including $h_n(U)\ne0$ in this case. Its right side is between zero and $v_p(n!)$ by Legendre's formula, since $n=(p+1)j$. As $n v_p(I_n)\ge v_p(n!)$ at these primes, (3) gives exactly $v_p\Lambda_n=v_p h_n(U)$ there and zero at all remaining primes.

## The original logarithmic coefficient

At a split prime the measure on units in [the ordinary Euler comparison](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md) has mass zero and moments $\Omega^n E_{C,n}h_n(C)$ with $\Omega,E_{C,n}$ units for $n>0$. Put $\ell(t)=\log_p(t^{p-1})/\log_p(1+p)$ and $A_p=\int\ell\,d\nu$. At $n=(p-1)j$ expand
$$
          t^n=\exp(j\log_p(1+p)\ell(t)).
$$
With $v=1+v_p(j)$, every term of degree at least two in the exponent has valuation at least $2v$; for $k\ge2$ this is $kv-v_p(k!)\ge2v$ at $p\ge5$. This inequality holds coefficientwise under the integral. The constant term integrates to zero. The linear term has valuation $v+s_p$. If $s_p<v$, its valuation is strictly the smallest. If $s_p\ge v$, the integral is divisible by $p^{2v}$. In either case, dividing by $B_n^2$ and using (3) gives the positive denominator exponent $(v-s_p)_+$.

At an inert prime write $x_j=g^{r_pj}-1$, so $v_p(x_j)=v$. The unit-frame comparison gives the actual ratio $h_n(C)/h_n(U)=F^U_p(x_j)$ with $F^U_p\in\mathcal O[[T]]$, $F^U_p(0)=0$, $v_p((F^U_p)'(0))=s_p$. Indeed in R1585 the reference and unit-frame coordinates differ by an integral unit series of constant term one, and the oriented derivative adds the unit factor $\delta^{-1}$. This use of the unit frame concerns the derivative and the ratio to $U$ itself. Since the nonlinear terms have valuation at least $2v$, the same two cases give the same positive denominator exponent after (3) and (4). No Euler denominator is needed at a nonnative exponent: the multipliers in (1) are $p$-units there and $108h_n(C)$ is integral. This proves (2).

## Apparition, strong divisibility and a single integer for the window

For every retained $p$ with finite $s_p$ define
$$
                         \rho_p=(p-\chi_K(p))p^{s_p}.
$$
Exactly the positive multiples of $\rho_p$ are indices where $p$ occurs in $b_n$. At such an index $v_p(b_n)=1+v_p(n/\rho_p)$. A prime with $s_p=\infty$ never occurs. In particular the positive integers in (1) satisfy strong divisibility:
$$
                     \gcd(b_n,b_m)=b_{\gcd(n,m)}
                     \qquad (6\mid n,\ 6\mid m).
$$
Let $L(X)=\operatorname{lcm}_{6\mid n,\ 0<n\le X} b_n$. Then
$$
 L(X)=\prod_{\rho_p\le X}
             p^{\,1+\lfloor\log_p(X/\rho_p)\rfloor},\qquad
 \lim_{X\longrightarrow\infty}\frac{\log L(X)}{\log X}
   =\#\{p\notin S:\mathrm{Sha}(E_{225}/\mathbf Q)[p^\infty]
                                       \text{ is finite}\}.          \tag{5}
$$
The limit takes values in the extended nonnegative integers. Each individual appearing prime contributes $\log X+O_p(1)$ for large $X$. If infinitely many primes appear, applying this to each finite subset gives divergence to infinity. The equivalence of $s_p<\infty$ with finiteness of the whole usual primary group is the original ordinary and inert comparison. Formula (5) uses only the integers obtained from the fixed Hermite and fixed-divisor inputs in (1) to define its left side.

For the single rational prefix sum $\sum_{6\mid n,\ 0<n\le X}d_n$, at $X=r_pp^j$ a positive exponent $1+j-s_p$ from the final term is strictly larger than the exponent in every earlier denominator: each earlier native index has $p$-adic multiplier valuation at most $j-1$. It therefore survives in the sum. If only a finite set $T$ of study primes appears, $b_n$ divides $n\prod_{p\in T}p$ for every $n$. These arithmetic assertions leave open growth of $L(X)$ faster than all powers of $X$.


## 补证：Short CM directions and a convergent double difference

完整补证原稿见 [来源笔记](../notes/2026-12-10-short-cm-directions-for-the-entire-two-type-fixed-divisor-and-a-convergent-double-difference-expansion.md)。以下保留全部证明正文。

# Short CM directions for the entire two-type fixed divisor and a convergent double-difference expansion

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and $N\alpha=\alpha\bar\alpha$. Denote by $B_n,I_n,\Lambda_n,b_n$ the integers in [the two fixed-divisor formulas](../notes/2026-12-10-two-integer-fixed-divisors-and-one-strongly-divisible-denominator-sequence-for-both-study-prime-types.md), for $6\mid n$, $n>0$. Let $S$ be their fixed exceptional set. We use $B_n$ for the divisor supported at both prime types. The separation of the inert part in $\Lambda_n$ remains in effect.

There are absolute constants $C_0$ and $\gamma<1/4$ such that, for every $n$, the integers
$$
 d_{\alpha,n}=(N\alpha)^{l_n}\frac{\alpha^n-\bar\alpha^n}{\delta},
 \qquad l_n=1+\lceil\log_2(n+1)\rceil,\qquad
 0<|\alpha|\le C_0 n^\gamma,\quad \alpha\in\mathcal O_K               \tag{1}
$$
have gcd equal to $B_n$ away from $S$. In particular their **squares** generate the ideal $(B_n^2)$ over $\mathbf Z[S^{-1}]$, with the strict Archimedean bound
$$
                 \max_\alpha |d_{\alpha,n}|^2
                    \le \exp(2\gamma n\log n+O(n)).                    \tag{2}
$$
This bound is below the cost $\tfrac12 n\log n$ available from the Taylor coefficients of the original theta section. We give the resulting expansion for actual CM multiplication below.

## Small directions in each residue torus

At $p\notin S$ the norm-one group in $(\mathcal O_K/p)^\times$ is cyclic of order $r=p-\chi_K(p)$. We first show that for any fixed
$$
                   \frac{103}{128\sqrt{\mathrm e}}<c<\frac12
$$
and all sufficiently large $p$, the directions $\alpha/\bar\alpha$ with $(N\alpha,p)=1$, $N\alpha\le p^c$, together with the unit directions $\epsilon/\bar\epsilon$, generate the residue torus. Here $\mathrm e$ is the base of the natural logarithm.

If they generate a proper subgroup, choose a nontrivial character of its quotient. Composing with $\alpha\mapsto\alpha/\bar\alpha$ gives a nontrivial finite-order Hecke character $\xi$ of $K$, because the map is onto on residue units, all ideals are principal, and by construction the character is trivial on unit directions. The conductor divides $p\mathcal O_K$, of absolute norm $p^2$, and the infinity type is trivial. The character is one on all ideals of norm at most $p^c$ coprime to $p$.

The hybrid Hecke-character bound of [Han Wu, *Burgess-like subconvexity for GL(1)*](https://doi.org/10.1112/S0010437X19007309), with the number-field exponent $\theta=7/64$ from [Blomer and Brumley, *On the Ramanujan conjecture over number fields*](https://doi.org/10.4007/annals.2011.174.1.18), has analytic-conductor exponent $1/4-(1-2\theta)/16+\varepsilon=103/512+\varepsilon$. Thus the $p$ exponent on the critical line is at most $103/256+\varepsilon$, with polynomial growth in the imaginary part. One can use [Wu's paper, Theorem 1.1](https://arxiv.org/abs/1604.08551). For a fixed smooth $0\le w\le1$ which is one on $[0,1-\varepsilon_0]$ and zero on $[1,\infty)$, Mellin inversion and moving to $\Re s=1/2$ give
$$
 \left|\sum_{\mathfrak a}\xi(\mathfrak a)w(N\mathfrak a/X)\right|
       \ll_{w,\varepsilon}p^{103/256+\varepsilon}X^{1/2}.             \tag{3}
$$
If Euler factors above $p$ have to be deleted from a primitive series, the additional finite product is bounded on this line. There is no pole for this nontrivial finite-order character.

Take $X=p^b$ where $103/128<b<1$ and $1<b/c<\sqrt{\mathrm e}$. Such a choice is possible by the strict choice of $c$. The right side of (3) is $o(X)$. On the other hand all ideals whose prime factors have norm at most $p^c$ have character one. The number of ideals of norm at most $X$ with a prime factor above $p^c$ is at most
$$
 \sum_{p^c<N\mathfrak q\le X}
 \left(\kappa_K \frac X{N\mathfrak q}
       +O\left(\sqrt{X/N\mathfrak q}+1\right)\right)
        = \kappa_K X(\log(b/c)+o(1)).
$$
Indeed the count of ideals up to $t$ is $\kappa_K t+O(\sqrt t+1)$ by the planar lattice count and class number one, and partial summation of the prime ideal theorem gives both the reciprocal sum and a total error $O(X/\log X)$. There are no ideals divisible by a prime over $p$ in this window since $X<p$. The real part of the smoothed character sum is at least the total smoothed count minus twice the count of those ideals with a large prime factor. Choosing $\varepsilon_0<1-2\log(b/c)$ gives a positive constant times $X$, a contradiction. This proves the generation assertion. Since $103/(128\sqrt{\mathrm e})<1/2$, it supplies a strictly sub-quarter bound on the absolute values of the generators. The saving past the quarter uses the smooth-ideal count in addition to subconvexity.

## The exact gcd, including principal-unit depth and primes larger than the index

Choose $\eta>0$ sufficiently small and choose $\gamma<1/4$ such that $c(1+\eta)/2<\gamma$ and $(1+\eta/2)/6<\gamma$, with $\gamma>1/5$. For $p\le n^{1+\eta}$ the directions furnished above satisfy the height bound in (1). If $r\nmid n$ some direction among them has $n$-th power different from one modulo $p$, since $6\mid n$ already kills unit directions. It gives a $p$-unit value in (1).

When $r\mid n$, every $\alpha$ prime to $p$ gives at least valuation $1+v_p(n)$. If $p\mid N\alpha$, the prefactor $(N\alpha)^{l_n}$ provides at least this valuation itself. To attain equality it suffices to find one admissible direction whose $r$-th power is nontrivial modulo $p^2$. For each rational split prime $\ell\le p^{2/5}$ choose one prime generator above it. Triple products of three distinct such generators give $\gg p^{6/5}/(\log p)^3$ different directions globally: their principal fractional ideals divided by their conjugates recover the unordered triples. They remain distinct modulo $p^2$. Indeed coincidence for products $\beta,\beta'$ forces the rational integer $(\beta\bar\beta'-\bar\beta\beta')/\delta$ to be divisible by $p^2$. Its absolute value is $O(p^{6/5})<p^2$, and equality to zero would give the same global direction. All the primes in the products are prime to $p$. There are only $r$ tame roots in the norm-one group modulo $p^2$; its kernel of reduction has order $p$. Thus at least one individual generator has a nonzero principal digit. Its absolute value is at most $p^{1/5}$ and $p\le n+1$ when $r\mid n$. Lifting the exponent gives the exact required valuation. Finitely many smaller $p$ are handled by increasing $C_0$, choosing once for each of them a residue generator and a lift with nonzero principal digit.

Finally let $p>n^{1+\eta}$. Take the same triple-product construction with primes up to $n^{(1+\eta/2)/3}$. The number of distinct triple directions exceeds $n$ for large $n$, and this time the above integer has absolute value $O(n^{1+\eta/2})<p$. Thus the directions are distinct already modulo $p$. If every individual generator had $n$-th power one then so would all their products, impossible in a cyclic group with at most $n$ such roots. The individual generators again meet (1). These arguments use only the fixed-progression prime number theorem for the rational primes split in $K$. Increasing $C_0$ for finitely many small $n$ is legitimate: for each such $n$ the full gcd is generated by a finite subfamily of the original integer polynomial values. It has the same valuations away from $S$ by the Cayley proof, with the smaller norm prefactor $l_n$ still sufficient at split poles. This proves the gcd assertion. As $l_n=O(\log n)$, (2) follows from (1).

## Absolute convergence after the actual double CM differences

Set $H_n=108h_n(C)$, an integer, and let $Z=\mathbf Z[S^{-1}]$. On entire germs in the fixed additive uniformization put
$$
              \Delta_\alpha H(z)=H(\alpha z)-H(\bar\alpha z).
$$
There is a coefficientwise finite identity
$$
                  108 C(z)=\sum_{\alpha\in\mathcal O_K}\Delta_\alpha^2 G_\alpha(z),
 \qquad                  G_\alpha(z)=\sum_{6\mid n,\ n>0}
                               g_{\alpha,n}\frac{z^n}{n!}.             \tag{4}
$$
The functions and all three series formed from $G_\alpha(\alpha^2z)$, $G_\alpha((N\alpha)z)$ and $G_\alpha(\bar\alpha^2z)$ converge normally in $\alpha$ on every complex compact set. They may be chosen rational in their Hurwitz coefficients, supported on the pairs in (1), with
$$
        \frac{g_{\alpha,n}}{\Lambda_n (N\alpha)^{2l_n}}
                       \in b_n^{-1} Z.                               \tag{5}
$$
For zero coefficient outside (1) the condition is automatic; all $\alpha$ used are nonzero.

To construct them let $a_\alpha=d_{\alpha,n}^2$ and $g_n=\gcd_\alpha a_\alpha$. Fix $\alpha_0=2+\delta$ in the list by enlarging $C_0$: $\alpha_0/\bar\alpha_0$ is not a root of unity and $a_{\alpha_0}>0$ in all degrees. There are integers $z_{\alpha,n}$ such that $\sum z_{\alpha,n}a_\alpha=g_n$ and
$$
 \sum_{\alpha\ne\alpha_0}|z_{\alpha,n}|\le a_{\alpha_0}/g_n,\qquad
 |z_{\alpha_0,n}|\le 1+\max_\alpha a_\alpha/g_n .
$$
Indeed the other $a_\alpha/g_n$ generate the cyclic group modulo $a_{\alpha_0}/g_n$. Reach the residue of one by a path without repeated vertices using their residues and negatives; the remaining multiple of the modulus determines $z_{\alpha_0,n}$. The case where the modulus is one uses the base term alone. The gcd $g_n$ equals $B_n^2$ up to an $S$-unit. Put
$$
          g_{\alpha,n}=
         z_{\alpha,n}\frac{H_n}{g_n}\frac{(N\alpha)^{2l_n}}{\delta^2}.
$$
This proves (5) by the definition of $b_n$. The scalar identity for the $n$-th coefficient of (4) follows immediately from the Bézout relation. More precisely, the least common denominator outside $S$ of all $g_{\alpha,n}/(\Lambda_n (N\alpha)^{2l_n})$ is exactly $b_n$: the integers $z_{\alpha,n}$ have gcd one by the normalized Bézout relation, and $\delta^2=-3$ is inverted in $Z$.

The Gaussian bound for the fixed section gives $|H_n/n!|\le\exp(-\tfrac12 n\log n+O(n))$. All factors $(N\alpha)^{2l_n}$ cost at most $\exp(O((\log n)^2))$. For $\alpha\ne\alpha_0$ the total absolute Bézout weight is $\exp(O(n))$ and the three arguments in $\Delta_\alpha^2$ cost at most $\exp(2\gamma n\log n+O(n))$ on each fixed disk. For $\alpha=\alpha_0$ the arguments cost only $\exp(O(n))$, and the larger Bézout bound costs at most (2). Thus the sum of absolute coefficients on a disk of any fixed radius is degreewise bounded by
$$
            \exp\big(-(\tfrac12-2\gamma)n\log n+O_{\rm disk}(n)\big).
$$
This proves the asserted normal convergence, including before the subtraction of the three pullbacks.

For clarity, the finite-support alternative for the original usual primary groups is now equivalent to the following condition: (4) has such an expansion for which (5) holds with $b_n^{-1}Z$ replaced by one fixed ring of $S'$-integers in every degree, $S'\supset S$ finite, retaining the factors $\Lambda_n (N\alpha)^{2l_n}$. Sufficiency follows by taking the actual coefficient in (4). The square difference contributes $\delta^2 d_{\alpha,n}^2/(N\alpha)^{2l_n}$, so $H_n/(\Lambda_n B_n^2)$ is integral outside $S'$ in every degree. The fixed-divisor theorem then forces every appearing study prime into $S'$. Necessity is given by the construction. The $G_\alpha$ in this statement are entire functions of the uniformizing variable. Equivariance as sections of a fixed theta line bundle would be an additional requirement. The existence or exclusion of the fixed-integral expansion for the original curve remains open.


## 补证：Small CM directions of Gaussian order

完整补证原稿见 [来源笔记](../notes/2026-12-10-small-cm-directions-of-gaussian-order-and-the-common-denominator-of-the-original-coefficients.md)。以下保留全部证明正文。

# Small CM directions of Gaussian order and the common denominator of the original coefficients

Write $H_n=108h_n(C)$ for the integer attached to $C=s_{225}$, and retain $B_n,\Lambda_n,b_n$ and the finite exceptional set $S$ from [the two fixed divisors](../notes/2026-12-10-two-integer-fixed-divisors-and-one-strongly-divisible-denominator-sequence-for-both-study-prime-types.md). Integer divisibilities below discard the factors in $S$. Put $K=\mathbf Q(\delta)$, $\delta^2=-3$, $r_p=p-\chi_K(p)$, and take $n>0$ divisible by six. The preceding [exact short-direction construction](../notes/2026-12-10-short-cm-directions-for-the-entire-two-type-fixed-divisor-and-a-convergent-double-difference-expansion.md) realizes $B_n$ using directions of size $O(n^\gamma)$ with $\gamma<1/4$. Here a simultaneous estimate at all primes allows smaller directions and bounds the extra denominator over every initial interval of Taylor coefficients.

There is a fixed $C_1$ for which it suffices to use
$$
 {\cal A}_n=\{0\ne\alpha\in{\cal O}_K:|\alpha|\le
             C_1\exp(3\sqrt{\log(n+2)})\}.
$$
Set $l_n=1+\lceil\log_2(n+1)\rceil$ and put
$$
 \widetilde B_n=\gcd_{\alpha\in{\cal A}_n}
   (N\alpha)^{l_n}\frac{\alpha^n-\bar\alpha^n}{\delta},\quad
 D_n=\widetilde B_n/B_n,\quad
 \widetilde b_n=\operatorname{den}\frac{H_n}{\Lambda_n\widetilde B_n^2}.
$$
We take positive gcds. After removing $S$, these are positive integers. We prove
$$
 b_n\mid\widetilde b_n\mid b_nD_n^2,\quad
 (D_n,B_n)=1,\quad
 \log\operatorname{lcm}_{6\mid n\le N}D_n
     \le \exp\!\big(O(\sqrt{\log(N+2)}\log\log(N+3))\big).           \tag{1}
$$
The primes in $D_n$ have $r_p\nmid n$. The construction preserves the exact denominator of the original coefficient at every $p$ with $r_p\mid n$, including its higher principal-unit digits. Each fixed $p$ divides only finitely many $D_n$.

## Small generators for almost all residue tori

Call $p$ exceptional for this estimate if the images $\alpha/\bar\alpha$ for $N\alpha\le\exp(\sqrt{\log p})$, prime to $p$, together with the directions of units in $\mathcal O_K^\times$, do not generate $T_p$, the norm-one subgroup in $(\mathcal O_K/p)^\times$. This set $\mathcal E$ satisfies
$$
 \#\{p\le P:p\in\mathcal E\}
       \le \exp\!\big(O(\sqrt{\log(P+2)}\log\log(P+3))\big).           \tag{2}
$$

For $P<p\le2P$, a nontrivial character of $T_p$ pulls back under $\alpha\mapsto\alpha/\bar\alpha$ to a primitive multiplicative character of $\mathcal O_K/p$. In the field case this is a nontrivial multiplicative character of $\mathbf F_{p^2}$. In the split case its two components on $\mathbf F_p^\times$ are opposite nontrivial characters. This uses surjectivity onto $T_p$. With the perfect additive trace pairing, each primitive Gauss transform has magnitude $p$ on units and vanishes on nonunits. This follows from the finite-field Gauss identity, with the product of the two one-dimensional identities in the split case.

For coefficients $a_z$ supported in $|z|\ll\sqrt X$ in $\mathcal O_K$, Fourier inversion and character orthogonality on the residue units give
$$
 \sum_{\substack{P<p\le2P\\ \xi\ \mathrm{primitive}\bmod p\mathcal O_K}}
       \left|\sum_z a_z\xi(z)\right|^2
       \ll (X+P^4)\sum_z|a_z|^2 .                                    \tag{3}
$$
Indeed for each $p$ the sum of squares is bounded by the sum over additive frequencies $b\in(\mathcal O_K/p)^\times$ of
$|\sum_z a_z\exp(2\pi i\,\operatorname{Tr}(bz/\delta)/p)|^2$. The multiplier is at most $|(\mathcal O_K/p)^\times|/p^2\le1$. In a fixed integral basis the points of $(\mathbf R/\mathbf Z)^2$ have denominator exactly $p$. Distinct points for all these primes have sup-distance at least $1/(4P^2)$. The two-dimensional additive large sieve has constant $O((\sqrt X+P^2)^2)$. To see it by duality, majorize the indicator of the lattice box by a constant times the product in the two coordinates of $(\sin(\pi t/B)/(\pi t/B))^2$, where $B$ is a sufficiently large constant times $\sqrt X+P^2$. Poisson summation makes each off-diagonal entry zero by the separation and Fourier support $[-1/B,1/B]^2$. Each diagonal entry is $O(B^2)$. This proves (3).

Choose $X=P^5$, $Y=\exp(\tfrac12\sqrt{\log P})$. For each rational split prime in $(Y/2,Y]$ pick one prime above it and one generator of that ideal. The number $M$ of choices is $\gg Y/\log Y$ by the prime number theorem in this fixed progression. Take products of $k=\lfloor\log X/\log Y\rfloor$ distinct chosen generators. Unique factorization of ideals shows that these products are different lattice points. Their norm is at most $X$. There are $T=\binom Mk$ of them, with
$$
                  T\ge X\exp(-O(\sqrt{\log P}\log\log P)).
$$
Indeed $k=O(\sqrt{\log P})$ and $k\log(M/k)\ge\log X-O(\log Y+k\log\log P)$. At every exceptional $p$ in the interval, a nontrivial character kills all its small directions. Its pullback is one on every product. The corresponding term in (3), with the indicator of these products, is $T^2$, against a total bound $O(XT)$. Summation of dyadic intervals proves (2).

## Principal-unit digits at every prime

For every sufficiently large $p\le n^2$, the set $\mathcal A_n$ contains prime generators of norm at most $Y=\exp(\tfrac12\sqrt{\log p})$. Their products over $k=\lfloor(3/2)\log p/\log Y\rfloor$ distinct split primes as above have norm at most $p^{3/2}$ and number $p^{3/2-o(1)}>p+1$. The directions of the products are distinct modulo $p^2$. Equality for two products $\beta,\beta'$ would make the rational integer
$$
                  (\beta\bar\beta'-\bar\beta\beta')/\delta
$$
a multiple of $p^2$. Its absolute value is $O(p^{3/2})<p^2$, and it is nonzero for different products by the chosen prime-ideal factorizations. At most $p+1$ tame roots of unity occur in the norm-one group modulo $p^2$. Hence at least one individual small generator has a nontrivial principal digit. Bounded primes are handled by a larger fixed $C_1$.

If $r_p\mid n$, every direction prime to $p$ gives valuation at least $1+v_p n$ in the gcd. The preceding generator attains it by lifting its order-$p$ principal digit. For directions not prime to $p$ the prefactor $(N\alpha)^{l_n}$ suffices. Thus $v_p\widetilde B_n=v_p B_n$. If $r_p\nmid n$, either some available unit direction has $n$-th power different from one modulo $p$, or all are killed by $n$. In the latter case the generator with nontrivial principal digit gives valuation at most $1+v_p n$. For $p\notin\mathcal E$ a direction not killed by $n$ exists in $\mathcal A_n$ because $6\mid n$ and $p\le n^2$. Thus for $r_p\nmid n$ positive valuation occurs only at $p\in\mathcal E$ and is at most $1+v_p n$.

For $p>n^2$ take $Y=\exp(\tfrac12\sqrt{\log n})$ and $k=\lfloor(3/2)\log n/\log Y\rfloor$. There are more than $n$ product directions of norm at most $n^{3/2}$. They are distinct already modulo $p$ by the same determinant estimate. The cyclic group $T_p$ has at most $n$ elements killed by $n$. Some prime generator yields valuation zero. This covers large $n$. For each of the finitely many small $n$ enlarge $C_1$ using a finite generating subfamily of the full gcd. For each fixed prime the expanding $\mathcal A_n$ eventually contains representatives of the full torus and a lift with nontrivial principal digit. Thus it occurs in only finitely many $D_n$. The preceding support and exponent bounds, summed by (2) up to $N^2$, give (1).

## Gaussian order after all pullbacks

Put $\Delta_\alpha G(z)=G(\alpha z)-G(\bar\alpha z)$, and write $108C=\sum_\alpha\Delta_\alpha^2G_\alpha$ by the integral Bézout construction of the [short-direction expansion](../notes/2026-12-10-short-cm-directions-for-the-entire-two-type-fixed-divisor-and-a-convergent-double-difference-expansion.md), using $\mathcal A_n$ in each degree. Write $g_{\alpha,n}$ for the Hurwitz coefficients of $G_\alpha$. The joint least denominator of $g_{\alpha,n}/(\Lambda_n(N\alpha)^{2l_n})$ is precisely $\widetilde b_n$ away from $S$, by primitivity of the integer Bézout relation for $\gcd d_{\alpha,n}^2$. Consequently
$$
 \operatorname{lcm}_{6\mid n\le N} b_n
 \ \mid\ \operatorname{lcm}_{6\mid n\le N}\widetilde b_n
 \ \mid\ \left(\operatorname{lcm}_{6\mid n\le N} b_n\right)
             \left(\operatorname{lcm}_{6\mid n\le N}D_n\right)^2 .
$$
The Bézout coefficients away from the fixed base direction $2+\delta$ have sum of absolute values $\exp(O(n))$. The base coefficient has size $\exp(O(n\sqrt{\log(n+2)}))$ because each $d_{\alpha,n}^2$ satisfies this bound. The factors $(N\alpha)^{2l_n}$ cost $\exp(O((\log(n+2))^{3/2}))$. The original Gaussian estimate therefore gives
$$
 \sum_{\alpha\in\mathcal A_n}\frac{|g_{\alpha,n}|}{n!}
             \max(1,|\alpha|^{2n})
     \le \exp\!\left(-\tfrac12 n\log n+O(n\sqrt{\log(n+2)})\right).   \tag{4}
$$
The series of absolute Taylor coefficients for all three pullbacks converges everywhere and defines a majorant entire function of order at most two by the coefficient formula for the order. If only finitely many study primes have finite usual primary group, the common denominator of the normalized coefficients through $N$ has logarithm at most $N^{o(1)}$, since the original common denominator then has logarithm $O(\log N)$. Inequality (1) also retains the original contribution without this finiteness hypothesis.


## 补证：Concentrating the critical type in one fixed CM direction

完整补证原稿见 [来源笔记](../notes/2026-12-10-concentrating-the-original-integral-double-difference-in-one-cm-direction.md)。以下保留全部证明正文。

# Concentrating the original integral double difference in one CM direction

Let $C=s_{225}$, $H_n=108h_n(C)$, and use $\Lambda_n,B_n,b_n$ from [the fixed-divisor formulas](../notes/2026-12-10-two-integer-fixed-divisors-and-one-strongly-divisible-denominator-sequence-for-both-study-prime-types.md). Write $\delta^2=-3$ and $K=\mathbf Q(\delta)$. We prove that the expansion for the exact denominators $b_n$ can put all the growth of order two into one fixed direction. We also give a lower bound for the critical Gaussian mean of that component, using the period lattice of the given section.

Choose $\gamma<1/4$ and the bound $C_0n^\gamma$ as in [the exact short-direction theorem](../notes/2026-12-10-short-cm-directions-for-the-entire-two-type-fixed-divisor-and-a-convergent-double-difference-expansion.md). Enlarge $C_0$ to include the fixed direction
$$
           \alpha_0=1+2\delta,\qquad N\alpha_0=13,\qquad
           u=\alpha_0/\bar\alpha_0 .
$$
Put $l_n=1+\lceil\log_2(n+1)\rceil$. For $6\mid n$, $n>0$, there is a simultaneous expansion
$$
 108C=\sum_\alpha\Delta_\alpha^2G_\alpha,\qquad
 \Delta_\alpha H(z)=H(\alpha z)-H(\bar\alpha z),\qquad
 G_\alpha=\sum_n g_{\alpha,n}z^n/n!,                               \tag{1}
$$
in which the least denominator outside the fixed exceptional set $S$ of all $g_{\alpha,n}/(\Lambda_n(N\alpha)^{2l_n})$ is exactly $b_n$. The sum of the absolute Taylor majorants of all three pullbacks at $\alpha\ne\alpha_0$ is an entire function of order at most $(1-2\gamma)^{-1}<2$. For the fixed base component put $Z(z)=G_{\alpha_0}(13z)$ and $U_uf(z)=f(uz)$. Thus
$$
       108C=(U_u+U_u^{-1}-2)Z+E,\qquad
                        \operatorname{ord}(E)<2 .                    \tag{2}
$$
The function $Z$ has the same order two and Gaussian type as $C$. We describe its critical mean after the arithmetic construction.

## An exponential bound for the inert multiplier

If $p$ is inert and $p+1\mid n$, put $j=n/(p+1)$ and let $s_p(k)$ denote the sum of the base-$p$ digits of the integer $k$ in this paragraph. The factorial identity in the fixed-divisor formulas and Legendre's formula give
$$
 v_p\Lambda_n
  =v_p(n!)-j-v_p(j!)
  =\frac{n}{p^2-1}+\frac{s_p(j)-s_p(n)}{p-1}.
$$
At every other prime $v_p\Lambda_n=0$. The sum of $\log p/(p^2-1)$ is finite. The digit error multiplied by $\log p$ is $O(\log(n+2))$ for each $p+1\mid n$. The number of such primes is bounded by the divisor count of $n$, which is at most $2\sqrt n$. Consequently
$$
                            \log\Lambda_n=O(n).                       \tag{3}
$$
This bound is unconditional.

## Solving the residue problem for the actual target

Use the allowed $\alpha\in{\cal O}_K$ with $0<|\alpha|\le C_0n^\gamma$. Put
$$
 d_\alpha=(N\alpha)^{l_n}(\alpha^n-\bar\alpha^n)/\delta,\quad
 g=\gcd_\alpha d_\alpha^2,\quad A_\alpha=d_\alpha^2/g,\quad
 N_n=\frac{b_nH_n}{\Lambda_n g}.
$$
The positive integer $g$ agrees with $B_n^2$ away from $S$. Thus $M_n=\operatorname{den}N_n$ is supported in $S$. The base $A_0=A_{\alpha_0}$ is positive since the prime divisors of $\alpha_0$ and its conjugate are distinct. The other $A_\alpha$ generate the residue group modulo $A_0$. Choose integers $z_\alpha$ satisfying
$$
       \sum_\alpha z_\alpha A_\alpha=M_nN_n,\qquad
       \sum_{\alpha\ne\alpha_0}|z_\alpha|\le A_0.                    \tag{4}
$$
Indeed reach the prescribed residue on the cyclic group using a path with no repeated vertices and steps $\pm A_\alpha$ for $\alpha\ne\alpha_0$. Then $z_{\alpha_0}$ supplies the remaining multiple of $A_0$. The residue group of order one permits the empty path. If $H_n=0$, use the zero vector.

Set
$$
          g_{\alpha,n}=
          \frac{\Lambda_n(N\alpha)^{2l_n}z_\alpha}
                       {\delta^2\,b_nM_n}.
$$
Taking the degree-$n$ coefficient of the double differences in (1) now gives $H_n$ in Hurwitz coordinates, by (4). Away from $S$ the joint denominator of the normalized $g_{\alpha,n}$ divides $b_n$. At a prime dividing $b_n$, the valuation of $N_n$ is zero by the definition of $b_n$ and the comparison $g=B_n^2$ up to an $S$-unit. Hence the integers $z_\alpha$ cannot all be divisible by this prime. This proves the exact denominator assertion.

The absolute sum in (4) is $\exp(O(n))$ because the base direction is fixed. In the other directions (3), $M_n b_n\ge1$, $|\alpha|\le C_0n^\gamma$ and $(N\alpha)^{2l_n}\le\exp(O((\log(n+2))^2))$ give
$$
 \sum_{\alpha\ne\alpha_0}\frac{|g_{\alpha,n}|}{n!}
                 \max(1,|\alpha|^{2n})
        \le \exp\big(-(1-2\gamma)n\log n+O(n)\big).                 \tag{5}
$$
The entire majorant and $E$ have the claimed order. Keeping the arbitrary target on the right of (4) is important: the bound for its nonbase coefficients holds even when $|H_n|$ is large.

The fixed base has rotation multiplier $u^n+u^{-n}-2$, of absolute value $|1-u^n|^2$. Since $u$ is an algebraic number on the unit circle and has infinite order, the lower bound for linear forms in logarithms of [Baker and Wüstholz](https://doi.org/10.1515/crll.1993.442.19) gives $|1-u^n|\gg(n+1)^{-c}$ for a constant depending only on $u$. Apply it to $n\log u-2k\log(-1)$ with $k$ nearest to $n\arg(u)/(2\pi)$ and the indicated fixed logarithms. Coefficientwise inversion on the positive indices therefore costs at most a polynomial in $n$. Such a multiplier preserves an upper bound on the type at order two by the coefficient formula for type. Equation (2) and (5) give the upper bound $\operatorname{type}_2 Z\le\operatorname{type}_2 C$. The same equation with its bounded rotation multiplier gives the reverse inequality. The constant terms in (1) vanish.

## A lower bound at the critical Gaussian type

Let $\Lambda$ be the complex period lattice of $E_1$ for the fixed differential, with area $A$. The symmetric section $C(z)=\sigma(z)^{90}P_{225}(\wp(z)^3)$ has degree $d=90$. In the equianharmonic reduced coordinate its quasi-period is
$$
 C(z+v)=\exp\big(2\tau\bar v z+\tau|v|^2\big)C(z)\quad(v\in\Lambda),
 \qquad                         \tau=\frac{\pi d}{2A}.
$$
Indeed $\eta(v)=\pi\bar v/A$ and the sigma sign is killed by the even degree. In particular $|C(z)|e^{-\tau|z|^2}$ is bounded and periodic with strictly positive mean square. Its values at the lattice translates of a nonzero value also show that the type of $C$ equals $\tau$.

For any entire $f$ define
$$
       \|f\|_R^2=\frac{1}{\pi R^2}
             \int_{|z|\le R}|f(z)|^2e^{-2\tau|z|^2}\,dA(z).
$$
For the $Z$ in (2) we have the unconditional bound
$$
                          \|Z\|_R\gg(\log R)^{3/2}
                        \qquad (R\ \text{sufficiently large}).        \tag{6}
$$
It also holds for every entire $Z$ satisfying (2) with an error of order less than two, or of order two and type strictly below $\tau$.

Write $v_0=\lim_{R\to\infty}\|C\|_R^2>0$. For $k\ge1$ the infinite-plane mean of $\overline C\,U_u^kC$ with Gaussian factor $e^{-2\tau|z|^2}$ has absolute value at most $13^{-k/2}v_0$. To prove this let $\Lambda'=u^{-k}\Lambda$ and use the magnetic translations
$$
                 T_vf(z)=e^{-2\tau\bar v z-\tau|v|^2}f(z+v).
$$
They preserve the mean inner product. The vector $C$ is fixed by $T_v$ for $v\in\Lambda$, and $U_u^kC$ is fixed for $v\in\Lambda'$. The translates $T_vU_u^kC$ for $v\in\Lambda/(\Lambda\cap\Lambda')$ have distinct characters under $\Lambda'$. Indeed the magnetic commutator is $\exp(\pm 2\pi i\,d\,\mathrm{Im}(\bar v w)/A)$ for $w\in\Lambda'$. Its annihilator is $d^{-1}\Lambda'$; since $13\nmid d$ and $[\Lambda:\Lambda\cap\Lambda']=13^k$, its intersection with $\Lambda$ is precisely $\Lambda\cap\Lambda'$. The index follows directly from the coprime prime ideals $(\alpha_0),(\bar\alpha_0)$ and $\Lambda=\Omega\mathcal O_K$. These $13^k$ translates are therefore mutually orthogonal and have squared norm $v_0$. Their pairings with $C$ all have equal absolute value. Bessel's inequality gives the asserted bound. The mean argument can also use any translation-invariant subsequential limit of disk averages on bounded products of normalized translates. For $C$ paired with $U_u^kC$ the product itself is periodic on the intersection lattice and has an ordinary disk mean.

The lattice $\Lambda\cap\Lambda'$ is $\bar\alpha_0^k\Lambda$ and has a fundamental parallelogram of diameter $O(13^{k/2})$. The Gaussian-normalized cross product is bounded independently of $k$. Tiling the disk and estimating the boundary parallelograms thus bounds the error of its disk mean by $O(13^{k/2}/R)$ when $13^{k/2}\le R$. Rotational invariance of the disk gives the same estimate for the pair $U_u^j C,U_u^{j+k}C$. For $m=\lfloor c_0\log R\rfloor$ with a sufficiently small fixed $c_0>0$, the Gram matrix on $0\le j\le2m$ has a uniform strictly positive lower bound. Indeed its infinite-plane diagonal is $v_0$ and the sum of the off-diagonal bounds in a row is at most $2v_0/(\sqrt{13}-1)<v_0$. The disk error in row norm is $O(m13^m/R)=o(1)$.

Take the tent weights, the coefficients of $P_m(t)=(1+t+\cdots+t^{m-1})^2$. Their squared sum is $\gg m^3$, while the sum of absolute coefficients of $P_m(t)(t+t^{-1}-2)=t^{-1}(1-t^m)^2$ is four. Hence $\|P_m(U_u)C\|_R\gg m^{3/2}$ by the Gram bound. The global Gaussian integral for $|E|^2$ is finite, giving $\|P_m(U_u)E\|_R=O(m^2/R)$. Applying $P_m(U_u)$ to (2) and using the isometry of each rotation on the disk proves (6).

Thus the exact arithmetic expansion has one component of the original Gaussian type, with all its other components strictly below this order. Its critical mean grows at least as in (6). An independent bounded-mean estimate for a primitive solving (2) would contradict (6); no such estimate follows from the denominator statement in (1).


## 补证：The full Gaussian spectrum in each original Hermite progression

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-gaussian-spectrum-on-each-native-congruence-class-of-the-original-hermite-indices.md)。以下保留全部证明正文。

# The Gaussian spectrum on each native congruence class of the original Hermite indices

Let $C=s_{225}$ in the fixed additive coordinate of $E_1$, with period lattice $\Lambda=\Omega\mathcal O_K$, $K=\mathbf Q(\sqrt{-3})$. Use the Gaussian type $\tau=90\pi/(2\operatorname{area}\Lambda)$ and disk inner product
$$
 \langle f,h\rangle_R=\frac1{\pi R^2}\int_{|z|\le R}
                         \overline{f(z)}h(z)e^{-2\tau|z|^2}\,dA(z).
$$
The preceding [fixed-direction calculation](../notes/2026-12-10-concentrating-the-original-integral-double-difference-in-one-cm-direction.md) controls all rotations by powers of $u=(1+2\sqrt{-3})/(1-2\sqrt{-3})$. Its denominator and numerator ideals lie over 13. Write $U_\lambda f(z)=f(\lambda z)$ for $|\lambda|=1$. The canonical entire primitive $Z$ has no constant term, has Hermite coefficients $108h_n(C)/(u^n+u^{-n}-2)$ at positive indices divisible by six, and is zero in all other degrees. It satisfies
$$
                      (U_u+U_u^{-1}-2) Z=108C.                      \tag{1}
$$
The lower bound for the algebraic rotation divisor in the fixed-direction calculation gives its order two and type $\tau$. No choice of integral lift occurs in this definition.

For every $6\mid d$, and $a\bmod d$ with $6\mid a$, set
$$
          P_{d,a}f=\frac1d\sum_{\zeta^d=1}\zeta^{-a}U_\zeta f .
$$
This retains exactly the original Taylor indices $n\equiv a\bmod d$. For every $v\in K$ of norm one the following limits exist, and
$$
 \lim_{R\to\infty}\langle P_{d,a}C,U_vP_{d,a}C\rangle_R
          =\frac6d\lim_{R\to\infty}\langle C,U_vC\rangle_R .         \tag{2}
$$
We also prove absolute constants $c,C_1>0$, for this fixed original section and $u$, such that
$$
 \|P_{d,a} Z\|_R\ge
       \frac{c}{\sqrt d}\left(\frac{\log R}{\log(2d)}\right)^{3/2}
 \quad\text{if}\quad \log R\ge C_1(\log(2d))^2 .                    \tag{3}
$$
These estimates include $d=(p-\chi_K(p))p^j$ for both study-prime types. They also isolate $n=(p-\chi_K(p))p^j$ modulo $(p-\chi_K(p))p^{j+1}$, where the multiplier has exactly the prescribed $p$-adic valuation.

## The rotation correlations outside the CM field

Write $F=C$, $G=U_t C$ for $|t|=1$. The normalized functions $|F|e^{-\tau|z|^2},|G|e^{-\tau|z|^2}$ have the same uniform bound. The same holds for every magnetic translate
$$
                 T_vh(z)=e^{-2\tau\bar v z-\tau|v|^2}h(z+v).
$$
In the infinite-plane mean inner product these translations act isometrically. The section $F$ is fixed by $\Lambda$ and $G$ by $\Lambda'=t^{-1}\Lambda$, in their respective magnetic actions. The commutator pairing for $T_v,T_w$ is $\exp(\pm 2\pi i\,90\,\operatorname{Im}(\bar v w)/\operatorname{area}\Lambda)$.

If $t\notin K$ then $\Lambda\cap (90^{-1}\Lambda')=\{0\}$. Fix $v=\Omega$. The magnetic translates $T_{jv}G$, for arbitrary distinct integers $j$, belong to distinct characters of $\Lambda'$. They are orthogonal in any translation-invariant mean of the normalized products. All their pairings with $F$ have the same absolute value. Bessel's inequality with arbitrarily many translates makes this absolute value zero. This also gives convergence of the ordinary disk mean: for any subsequence on which the original pairing converges one can take a further diagonal subsequence for the countably many translates under the two lattice bases. The disk boundary error vanishes under each fixed translation, and the resulting mean has the invariance just used. If $t\in K$ the cross product is periodic on $\Lambda\cap\Lambda'$ after inserting the Gaussian, by the common degree-90 multiplier, so its disk mean exists.

Now $U_v$ commutes with the orthogonal disk projector $P_{d,a}$. Its mean pairing in (2) averages the correlations for $t=\zeta v$. Exactly the six $\zeta\in\mu_6$ lie in $K$. At those rotations $U_\zeta C=C$ and $\zeta^a=1$. All others have zero mean. This proves (2).

## A finite disk bound for the non-CM terms

Let $\zeta^d=1$, $\zeta\notin\mu_6$, and $t=\zeta u^k$. For an integer $L\ge2$ consider $T_{j\Omega}G$ for $1\le j\le L$. To distinguish two of their characters on $\Lambda'$, test its two basis vectors $t^{-1}\Omega$ and $t^{-1}\omega\Omega$, where $\omega=(-1+\sqrt{-3})/2$. For $1\le m<L$ the larger of the distances from one of their two commutator phases to one is, up to fixed metric constants, the torus distance from $90mt$ to $\mathcal O_K$. This follows by writing $m\Omega$ in the basis of $\Lambda'$ and using the integral symplectic area pairing, whose dual lattice is $\Lambda'$ itself.

Uniformly in $m,d,k$, this distance is at least
$$
         \exp\big(-C(1+|k|+\log(2L))\log(2d)\big)=:\eta .           \tag{4}
$$
Indeed take a nearest $\beta\in\mathcal O_K$. If $N\beta\ne(90m)^2$, the integer norm difference bounds the distance below by a fixed constant times $1/m$. In the equal-norm case $w=(\beta/(90m))u^{-k}$ belongs to $K$ with norm one and logarithmic height $O(1+|k|+\log(2L))$. If $w$ is a root of unity it belongs to $\mu_6$, and its distance from $\zeta$ is $\gg1/d$. Otherwise use $|\zeta-w|\ge|1-w^d|/d$ and the two-logarithm bound of [Baker and Wüstholz](https://doi.org/10.1515/crll.1993.442.19). Apply it to $d\log w-2h\log(-1)$ with $|h|\ll d$, taking the principal argument. The number field has degree two and the bound is uniform with the stated linear factor in the logarithmic height of $w$. This proves (4).

The disk average changes by $O(1/R)$ under translation by either basis vector of $\Lambda'$. The constant is uniform since their lengths and the normalized sup norms are fixed. Applying either translation multiplies an off-diagonal inner product of $T_{j\Omega}G$ and $T_{j'\Omega}G$ by the commutator phase, up to this boundary error. By (4), the off-diagonal entry is $O(1/(R\eta))$. The diagonal entries are bounded. The pairings of $F$ with these translates have absolute value at least $|\langle F,G\rangle_R|-O(L/R)$, using $T_{j\Omega}F=F$ and the translated disk. The Gram norm bound for these $L$ vectors, or Bessel's inequality for their synthesis map, gives
$$
           |\langle F,G\rangle_R|
                \ll L/R+ L^{-1/2} + (R\eta)^{-1/2}.                  \tag{5}
$$

## Uniformity in the selected indices

Write $v_0=\lim_R\|C\|_R^2>0$. For an integer $M\ge1$ consider $0\le j\le2M$. The Gram matrix of $U_u^jP_{d,a}C$ is an average of the correlations just estimated, with $|k|\le2M$. Its six CM terms have infinite-plane Gram matrix $(6/d)G$, where $G$ has diagonal $v_0$ and off-diagonal absolute entries bounded by $v_0\,13^{-|k|/2}$, as proved by the index-$13^{|k|}$ magnetic translate calculation. The difference between the CM disk and plane entries is $O(13^M/R)$ before the factor $6/d$, when $13^M\le R$. Therefore $G$ has lower bound $(1-2/(\sqrt{13}-1))v_0>0$, independently of $M$.

For the other roots choose $L=\lceil B d^2(M+1)^2\rceil$ with a sufficiently large fixed $B$. Formula (5) makes each such entry at most $\varepsilon/(d(M+1))$ for a sufficiently small prescribed $\varepsilon>0$, provided
$$
                \log R\ge C_2(M+\log(2d))\log(2d).
$$
Here (4) absorbs $\log L=O(\log(2d)+\log(M+1))$, and $C_2$ is fixed after choosing $\varepsilon$. Averaging over the non-CM roots preserves the entry bound. The row norm of this error matrix is $O(\varepsilon/d)$. The CM boundary error is smaller than a fixed small multiple of $1/d$ under the same condition, by enlarging $C_2$. This gives a lower Gram bound $c_2/d$.

Take $M=\lfloor c_3\log R/\log(2d)\rfloor$ with $c_3>0$ sufficiently small and the constant in (3) sufficiently large. The polynomial $P_M(t)=(1+t+\cdots+t^{M-1})^2$ has squared coefficient norm $\gg M^3$, whereas $P_M(t)(t+t^{-1}-2)=t^{-1}(1-t^M)^2$ has coefficient norm four in $\ell^1$. Apply $P_M(U_u)P_{d,a}$ to (1). The lower Gram bound and the isometry of rotations in the disk give (3).

## The local reading of the same fixed primitive

Let $p\notin S$, $p\ne13$, $r=p-\chi_K(p)$ and $t_p=v_p(u^r-1)-1$. The valuation is at a place over $p$, normalized by $v_p(p)=1$. It is unchanged by conjugation. The integer $t_p\ge0$ is finite since $u$ is not a root of unity. For $n=rp^j$ the canonical rotation multiplier has valuation $2(1+j+t_p)$. The [fixed-divisor comparison](../notes/2026-12-10-two-integer-fixed-divisors-and-one-strongly-divisible-denominator-sequence-for-both-study-prime-types.md) gives the two conclusions
$$
 \begin{aligned}
 s_p<\infty,\quad 1+j>s_p:\quad&
   v_p(h_n(Z)/\Lambda_n)=s_p-1-j-2t_p,\\
 s_p=\infty:\quad&
   v_p(h_n(Z)/\Lambda_n)\ge-2t_p \quad(j\ge0).
 \end{aligned}
$$
For the first assertion its positive denominator exponent gives $v_p(H_n/\Lambda_n)=1+j+s_p$; for the second it gives $v_p(H_n/\Lambda_n)\ge 2(1+j)$. The same statements hold with $j=v_p(n/r)$ for every positive multiple $n$ of $r$. Thus unbounded negative valuations on the native indices of this fixed entire primitive detect finiteness of the whole usual primary group. The loss $2t_p$ is constant for each $p$; neither full residue order nor a nonzero first principal digit of $u$ is required. The complex estimate isolates those same congruence sectors, but does not bound their local valuations from above.
