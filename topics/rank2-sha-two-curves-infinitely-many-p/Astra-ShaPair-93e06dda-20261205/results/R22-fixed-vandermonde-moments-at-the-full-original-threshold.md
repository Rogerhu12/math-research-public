# R22. Fixed Vandermonde moments recover the original determinant at its full precision

**Proved intermediate result.** This retains the original determinant modulo any fixed power of the study prime. It proves no new nonvanishing at infinitely many study primes.

The registered inputs are our R14 (commit `8df5c52097567b4ae8993963f03f23c291e0099d`), [R21](R21-one-fixed-plane-source-for-the-original-gaussian-residue.md) (commit `097f86b27117b733a43a27787b3b390bcc05ab24`), and the older fixed-germ R3 (commit `e125fd164c064c08a3a1ea22999c24421b8ccb3c`). Write $W$ for the integer ring of a finite unramified local field containing the fixed coefficient field at a chosen good place; the fixed finite ramification and denominator primes are excluded.

Let $p\equiv3\bmod4$ be a sufficiently large original good prime, $M=p+1$. Work on the common unscaled $b=1$ chart. Write $x=27t^2/4$, $U=T/t$ and $B$ for the two normalized Picard–Fuchs solutions, and $g_d(t)=\omega_d/dt$ for the two original branches. The projective parameter is $X=t U/B$. For every fixed $h\ge2$, the same genuine determinant $W_p$ of [R14](R14-four-fixed-germs-for-the-original-two-weight-determinant.md) can be recovered modulo $p^h$ by a fixed number of normalized coefficient extractions of polynomials of degree $O_h(p)$, two fixed rational source numerators with their common denominator, and formal series operations through degree $2p+1$. In particular $h=4$ covers the original simultaneous-failure threshold. The even Picard–Fuchs period really can have coefficients with valuation $-1$; its binomial normalization below has valuation exactly one. The following interpolation retains those terms.

### Two polynomial constant terms at linearly growing exponents

Write $(c)_k=c(c+1)\cdots(c+k-1)$. The recurrence in [the fixed-germ comparison](../../Astra-ShaPair-94578025-20261204/results/R3-fixed-characteristic-zero-germs-for-the-original-divided-elliptic-coefficient.md) and the initial values give
$$
 B={}_2F_1(1/12,5/12;1/2;x),\qquad
 U={}_2F_1(7/12,11/12;3/2;x).                                          \tag{1}
$$
Both are zero-balanced. For either pair $(\alpha,\beta)$ in (1), choose $r,s\in\{1,5,7,11\}$ by $rp\equiv12\alpha,\ sp\equiv12\beta\bmod12$. Write $d_0=(r+s)/12$. For the first pair $\{r,s\}=\{7,11\}$ and $d_0=3/2$; for the second $\{r,s\}=\{1,5\}$ and $d_0=1/2$. The ordering depends on $p\bmod12$. For $i=1,\ldots,h+1$ put $b_i=1+12i$, and let $w_i$ be the fixed rational Lagrange weights for evaluation at zero of a polynomial of degree $\le h$ from its values at $b_1,\ldots,b_{h+1}$. Define nonnegative integers
$$
 a_i=(r p b_i-12\alpha)/12,\qquad c_i=(s p b_i-12\beta)/12
$$
and the rational polynomials
$$
 H_i(x)=\frac{[y^{a_i}](1+y)^{c_i}(1+y-x)^{a_i}}
                       {\binom{a_i+c_i}{a_i}},\qquad
 H^\sharp(x)=\sum_{i=1}^{h+1}w_i(1-2d_0 b_i)\,H_i(x).                 \tag{2}
$$
For every $0\le k\le p-1$, uniformly,
$$
 [x^k]\,{}_2F_1(\alpha,\beta;\alpha+\beta;x)
                       -[x^k]H^\sharp(x)\ \in p^h\mathbf Z_p .          \tag{3}
$$
The comparison is additive inside $\mathbf Q_p$, including where a coefficient of the first series is not integral.

Indeed consider the rational function of an interpolation variable $v$
$$
 F_k(v)=\frac{(\alpha-rpv/12)_k(\beta-spv/12)_k}
               {(\alpha+\beta-d_0pv)_k\,k!}.
$$
Here $k!$ is a unit. Among $\alpha+\beta+j$, $0\le j<k$, the only possible nonunit is $p/2$ itself: the positive odd numerator $2(\alpha+\beta+j)$ is at most $2p-1$. If present after shifting, its factor is $(p/2)(1-2d_0v)$. Every other denominator factor has unit constant term and its inverse is an integral formal power series in $pv$. The numerator is also a polynomial integral in $pv$. Consequently the Taylor coefficient in degree $j$ of $p(1-2d_0v)F_k(v)$ belongs to $p^j\mathbf Z_p$. When the exceptional factor is present it cancels exactly; when it is absent the extra factor $p(1-2d_0v)$ has the same property. The series converges on $\mathbf Z_p$ and reduces modulo $p^{h+1}$ to a polynomial of degree at most $h$. Lagrange interpolation (all fixed denominators are units for large $p$) and division by $p$ give (3), since
$$
 [x^k]H_i=(-1)^k\binom{a_i}{k}
                    \binom{a_i+c_i-k}{a_i}\big/\binom{a_i+c_i}{a_i}
       =\frac{(-a_i)_k(-c_i)_k}{(-a_i-c_i)_k\,k!}=F_k(b_i).
$$
The chosen $b_i\ge13$ ensure $a_i+c_i>p$, so none of these last characteristic-zero denominators is zero.

For the first pair the binomial denominator in (2) has $p$-valuation one for every $i$, and for the second it is a unit. In both cases write the least nonnegative residues of $a_i,c_i$ as $(rp-12\alpha)/12,(sp-12\beta)/12$. Their sum is $(3p-1)/2$ for the first pair and $(p-3)/2$ for the second. For sufficiently large $p$ the next base-$p$ digits and their sum are bounded in terms of $h$ and less than $p-1$, so there is precisely one carry in the first case, none in the second. Equivalently apply Legendre's factorial valuation formula with $a_i+c_i=O_h(p)<p^2$. This explicit normalization is required even if one only needs the final result modulo $p$.

For $p$ in either of its two residue classes modulo 12, each numerator in (2) is a constant term of a fixed Laurent polynomial times a power of another fixed Laurent polynomial. Indeed write $p=12n+\rho$, $a_i=r b_i n+a_i^0$, $c_i=s b_i n+c_i^0$. The numerator is the constant term in $y$ of
$$
 (1+y)^{c_i^0}\big((1+y-x)/y\big)^{a_i^0}
 \left((1+y)^s\big((1+y-x)/y\big)^r\right)^{b_i n}.
$$
The binomial denominator is the same constant term at $x=0$. This gives the actual fixed input polynomials and exponents; in particular the calculation does not use a prime-dependent Hasse polynomial or a separately specified Frobenius lift as input.

### The source numerator through the required digits

Use the fixed plane equation $L(t,z)$ and the two original $A_d(t,z)$ from [R21](R21-one-fixed-plane-source-for-the-original-gaussian-residue.md). There $A_d/L$ is the generating function of the polynomial moments $\operatorname{Tr}(\Phi^j\omega_d/dt)$ on $S/\langle J_0\rangle$, $m=|T/\langle J_0\rangle|$, and $\Phi=\epsilon_x k_0+O(t^3)$ on the selected orbit, $O(t^3)$ elsewhere. Here $k_0=u(O)$ is an algebraic unit at the allowed primes and the original germs on the selected orbit satisfy $g_{d,x}=\epsilon_x g_d$ exactly. Let the fixed odd polynomial
$$
 R_h(v)=\frac{\int_0^v(1-z^2)^{h-1}dz}{\int_0^1(1-z^2)^{h-1}dz}
       =\sum_j r_{h,j}v^j .
$$
It has $R_h(0)=0$ and $R_h(\pm1+Z)=\pm1+O(Z^h)$. Set
$$
 g_d^\sharp(t)=\frac{1}{m}\sum_{j=1}^{2h-1}
       r_{h,j}k_0^{-pj}[z^{jp}]\,\frac{A_d(t,z)}{L(t,z)}.               \tag{4}
$$
This is a polynomial in $t$. On each selected branch $(\Phi/(\epsilon_x k_0))^p-1$ is divisible by $p$ in the ring of integral series modulo $t^{3p}$: binomial terms short of the last carry $p$, and the last has order at least $3p$. On the other branches $(\Phi/k_0)^p$ already has order $\ge3p$. Summing $R_h((\Phi/k_0)^p)\omega_d/dt$ along the étale branches gives exactly (4) and proves
$$
                    g_d^\sharp\equiv g_d \pmod{(p^h,t^{3p})}.
$$
It also has order at least three in characteristic zero, since the two original differentials have fourth-order map contact on the selected orbit. Degrees of the fixed-index moments $[z^{jp}]A_d/L$ as polynomials in $t$ are $O_h(p)$: from the denominator recurrence each step increases the degree by a bounded amount.

### The genuine projective coefficient and its sole denominator loss

Apply (2) to the two pairs with the same target precision $h$ and denote the resulting polynomials by $B^\sharp,U^\sharp$ after putting $x=27t^2/4$. In the truncated positive $t$-degrees through $2p-2$, both $U,U^\sharp$ are integral units. For $U$, its sole possible denominator $p/2$ occurs only at $k\ge(p-1)/2$. By that point the numerator already contains a multiple of $p$: its first root occurs at $j=(p-7)/12$ for the parameter $7/12$ if $p\equiv7\bmod12$, or $j=(p-11)/12$ for $11/12$ if $p\equiv11\bmod12$. Formula (3) gives the same integrality and unit constant for the approximation. The coefficients of $B$ and $B^\sharp$ have valuations at least $-1$, and terms of negative valuation can first occur at $t$-degree $p+1$. This follows from $1/2+j=p/2$ in the even-period denominator and from (3). In particular two terms of negative valuation cannot occur together in a product contributing through degree $2p-2$. All four series and every required inverse are used over the genuine local field before reducing the final coefficients.

For $n=M,2M$ put
$$
 f_{d,n}^\sharp=\frac1n[t^{n-1}]\,g_d^\sharp
                          (B^\sharp)^n(U^\sharp)^{-n}.
$$
Lagrange inversion gives this same exact expression with no sharps for the original $f_{d,n}$. The coefficients of $(U^\sharp)^{-n}-U^{-n}$ through $2p-2$ lie in $p^h$ by integrality of both inverse units and (3). In each product with a single perturbation of $g_d,B$ or $U^{-n}$, all other even-period factors together cost at most one power of $p$ at the larger index. The order-three contact reduces the required even-period depth to $2p-2$; the difference of the two $g_d$'s also vanishes through degree two. At $n=M$ only indices up to $p-3$ enter the period factors, where they are all integral. The integers $n$ are $p$-units. Therefore
$$
 f_{d,M}^\sharp-f_{d,M}\in p^hW,\qquad
 f_{d,2M}^\sharp-f_{d,2M}\in p^{h-1}W.                                 \tag{5}
$$
The original comparisons give $f_{d,M}\in pW$ and $f_{d,2M}\in W$, so the determinant formed using the four entries (5) equals the genuine $W_p$ modulo $p^h$. The two indices and all source normalizations remain those of the original determinant.

This is a fixed-precision finite formula for the whole original determinant. The truncated inverse of the true unit $U^\sharp$, the normalization of the first binomial moments by a factor of valuation one, and the extraction of the final determinant are part of it. The individual polynomial moments need not have the nonvanishing or valuation of their final combination, and no infinitude of study primes follows from (1)–(5).
