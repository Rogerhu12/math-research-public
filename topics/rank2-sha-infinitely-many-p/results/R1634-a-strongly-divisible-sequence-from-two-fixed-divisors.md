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
