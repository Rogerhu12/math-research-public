# Small CM directions of Gaussian order and the common denominator of the original coefficients

Write $H_n=108h_n(C)$ for the integer attached to $C=s_{225}$, and retain $B_n,\Lambda_n,b_n$ and the finite exceptional set $S$ from [the two fixed divisors](2026-12-10-two-integer-fixed-divisors-and-one-strongly-divisible-denominator-sequence-for-both-study-prime-types.md). Integer divisibilities below discard the factors in $S$. Put $K=\mathbf Q(\delta)$, $\delta^2=-3$, $r_p=p-\chi_K(p)$, and take $n>0$ divisible by six. The preceding [exact short-direction construction](2026-12-10-short-cm-directions-for-the-entire-two-type-fixed-divisor-and-a-convergent-double-difference-expansion.md) realizes $B_n$ using directions of size $O(n^\gamma)$ with $\gamma<1/4$. Here a simultaneous estimate at all primes allows smaller directions and bounds the extra denominator over every initial interval of Taylor coefficients.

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

Put $\Delta_\alpha G(z)=G(\alpha z)-G(\bar\alpha z)$, and write $108C=\sum_\alpha\Delta_\alpha^2G_\alpha$ by the integral Bézout construction of the [short-direction expansion](2026-12-10-short-cm-directions-for-the-entire-two-type-fixed-divisor-and-a-convergent-double-difference-expansion.md), using $\mathcal A_n$ in each degree. Write $g_{\alpha,n}$ for the Hurwitz coefficients of $G_\alpha$. The joint least denominator of $g_{\alpha,n}/(\Lambda_n(N\alpha)^{2l_n})$ is precisely $\widetilde b_n$ away from $S$, by primitivity of the integer Bézout relation for $\gcd d_{\alpha,n}^2$. Consequently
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
