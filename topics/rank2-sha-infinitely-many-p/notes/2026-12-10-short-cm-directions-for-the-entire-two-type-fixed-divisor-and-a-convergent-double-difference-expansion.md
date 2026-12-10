# Short CM directions for the entire two-type fixed divisor and a convergent double-difference expansion

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and $N\alpha=\alpha\bar\alpha$. Denote by $B_n,I_n,\Lambda_n,b_n$ the integers in [the two fixed-divisor formulas](2026-12-10-two-integer-fixed-divisors-and-one-strongly-divisible-denominator-sequence-for-both-study-prime-types.md), for $6\mid n$, $n>0$. Let $S$ be their fixed exceptional set. We use $B_n$ for the divisor supported at both prime types. The separation of the inert part in $\Lambda_n$ remains in effect.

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
