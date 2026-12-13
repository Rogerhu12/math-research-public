# R1. Height-two native inverse bounds for the actual differentiated Bernoulli towers

2026-12-13. Proved intermediate result. At supersingular primes the principal denominator bound is linear in jet length after summing over primes, rather than of order H log H. This is an integral estimate on the original native coefficient matrices; it does not prove G1 or G2.

## Input and statement

Use the two actual centered even Robert derivative germs $f_d$, $d=137,219$, of [93e06dda R32](../../Astra-ShaPair-93e06dda-20261205/results/R32-small-common-dilations-for-integral-original-divided-germs.md), and the fixed Bernoulli multiplier and differentiated towers of [9b31e7c2 R1](../../GPT62-ShaPair-9b31e7c2-20261213/results/R1-native-euler-derivative-removes-euler-denominators.md), commit f3b4138057bc012ecb3949d0b5021ffcefb7ca1a. In particular we use its exact integral inclusion from section 2, not merely the adjugate estimate that follows it. On the common elliptic curve $E:y^2=x^3-x$ take $t=-x/y$, $u=1/x$, invariant coordinate $z$, $\xi=z^2$, and $D=\partial_z$. The definitions are
$$B(\xi^k)=\frac{B_{2k}}{2k}\xi^k,\qquad F_{j,d}=B^jf_d,\qquad G_{j,d}=tDF_{j,d}=2u\partial_u F_{j,d}.$$
All actual coefficients and original markings are retained. Work at an unramified good coefficient place, uniformizer $p$ odd, away from the fixed denominators and marking level $N$. Let $\mathcal O$ be its integer ring and let $W_H$ be the odd $t$-jets modulo $t^{2H}$, free with basis $t,t^3,\ldots,t^{2H-1}$. Multiplication by $t$ identifies this integrally with the centered even native $u$-jets modulo $u^{H+1}$: $t^2=u/(1-u^2)$. Choose $g\equiv1\bmod N$ a topological generator of $\mathbb Z_p^\times$. Write $A=g[g]^*-1$ acting on $W_H$. Let $s$ be any available original integral inverse depth in the cited inclusion, with $s=0$ at good integral source places, $s=2$ at the proven ordinary places, and $s=4$ there under the original usual-primary infinitude hypothesis for the given row (R32). That inclusion gives
$$G_{j,d}\bmod u^{H+1}\in t A^{-(j-s)_+}W_H.$$
No assertion about unknown ordinary conjugate places is needed below.

Let $f$ be the formal-group height (1 ordinary, 2 supersingular), $h=\lfloor 2H/(p-1)\rfloor$, and set
$$ b_{p,f}(H)=\begin{cases}0&h=0,\\
1+\lfloor(h-1)/d_f\rfloor+v_p(h!)&h>0,\end{cases}\qquad
d_f=(p^f-1)/(p-1).$$
For every integer $e\ge0$,
$$ A^{-e}W_H\subset p^{-e b_{p,f}(H)}W_H. \tag{1}$$
Thus $b_{p,1}(H)=h+v_p(h!)$ recovers the previous bound. But at height two $b_{p,2}(H)\le1+CH/p^2$ for $h>0$, with an absolute constant, and
$$\sum_{p\equiv3\bmod4,\ p\ {\rm good}}b_{p,2}(H)\log p=O(H). \tag{2}$$
These are all good supersingular places of the actual curve, not an auxiliary curve. For any fixed tower depth $r$ the differentiated native linear coefficient matrices (arbitrary finite shifts $u^a$, $a\ge0$) therefore have a common supersingular row denominator of logarithmic ideal norm $O_{K,r}(n+1)$ in row $u^n$, where $K$ is the fixed coefficient field. At a fixed nonzero minor with row orders $n_i$, the sum of these bounds is $O_{K,r}(\sum_i(n_i+1))$. This replaces the previous supersingular $O_{K,r}(\sum_i(n_i+1)\log(n_i+2))$ principal denominator certificate. The analogous assertion for monomials of bounded total degree is proved below, with explicit degree dependence.

## Proof of (1)

Integer multiplication maps extend to $[a]$ for $a\in\mathbb Z_p$ on every finite jet over $\mathcal O$: approximate by integers, using the characteristic-zero formal logarithm to see that each fixed coefficient depends continuously (polynomially) on $a$. Integrality is closed in the complete DVR. All multiplication maps commute. Inversion acts by $-t$ for this Weierstrass equation. Define the integral odd strict coordinate
$$ w(t)=\frac1{p-1}\sum_{\zeta\in\mu_{p-1}}\zeta^{-1}[\zeta](t).$$
Its linear term is $t$, its inverse integral by recursive substitution, and $w([\zeta]t)=\zeta w(t)$. Thus the monomial $w^{2k-1}$ has character $\zeta^{2k}$ under the twisted multiplication operator $\rho(\zeta)=\zeta[\zeta]^*$. The integral direct sum of tame character spaces is stable under $A=\rho(g)-1$. In the increasing monomial basis $A$ is triangular with diagonal $g^{2k}-1$. Outside the trivial tame block every diagonal entry is a unit because $g$ generates $\mathbb F_p^\times$, so $A$ is an integral automorphism there.

The trivial block has basis $w^{(p-1)i-1}$, $1\le i\le h$. Write $g=\zeta_g a$ with $a\in1+p\mathbb Z_p$. On this block $\rho(g)=\rho(a)$. Since $a=1+pb$, $b\in\mathbb Z_p$, the multiplication map $[a]$ is the formal-group sum of the identity and $[p]\circ[b]$. In characteristic $p$, $[p](w)$ has first nonzero degree $p^f$ (definition of the height), and therefore $[a](w)\equiv w\bmod (p,w^{p^f})$. Consequently all off-diagonal terms in $A$ with positive degree jump strictly less than $p^f-1$ vanish modulo $p$. In the trivial tame block this means index jump strictly less than $d_f$. The diagonal entries $\lambda_i=g^{(p-1)i}-1$ satisfy $v_p(\lambda_i)=1+v_p(i)$ by lifting the exponent, since $g$ generates also modulo $p^2$.

Write the lower triangular matrix as $D_0+L$ with $D_0$ diagonal and $L$ strictly lower triangular. In characteristic zero its inverse is
$$\sum_{k=0}^{h-1}(-D_0^{-1}L)^kD_0^{-1}.$$
An entry of a summand expands into paths $i_0<\cdots<i_k$. Its denominator valuation is $k+1+\sum_{\nu=0}^k v_p(i_\nu)$ and its numerator has valuation at least the number of jumps $i_{\nu+1}-i_\nu<d_f$. The number of remaining jumps is at most $\lfloor(h-1)/d_f\rfloor$, because their disjoint lengths sum to at most $h-1$. Also $\sum_\nu v_p(i_\nu)\le v_p(h!)$. Every path has valuation at least $-b_{p,f}(H)$, hence the same is true of their sum. This proves the inverse bound for $e=1$, and composition proves (1). The empty block requires no denominator. This argument uses the mod-$p$ vanishing of specific entries, not just the determinant valuation.

## Global consequence and nonlinear rows

For height two $d_f=p+1$ and $h\le 2H/(p-1)$. By Legendre's bound $v_p(h!)\le h/(p-1)$, the quantity $b_{p,2}(H)$ is at most $1+CH/p^2$ for $h>0$. Only $p\le2H+1$ can have $h>0$. Summing $\log p$ over these primes costs $O(H)$ by Chebyshev, and $\sum_p(\log p)/p^2<\infty$. This proves (2); in particular it is unconditional, even if both usual primary groups were finite at a supersingular prime.

At each such coefficient place, the input inclusion and (1) give
$$v_p([u^n]G_{j,d})\ge -(j-s)_+ b_{p,2}(n).$$
For undifferentiated $F_{j,d}$ the corresponding estimate costs at most the additional $v_p(2n)=v_p(n)$ for $n>0$. All bounds for $G$ hold without this correction. The polynomial columns have integral coefficients. For $u^aG_{j,d}$, use $n-a$ in place of $n$ when positive, and the bound at $n$ is valid by monotonicity. This proves the stated common row bounds simultaneously for any actual native shifts. At a rational prime we sum only over the actual coefficient places and with their residue degrees; this introduces at most $[K:\mathbb Q]$, not an extrapolation from a designated place to its conjugates. Multiplying row denominators gives the assertion for the same actual minor, with no assumption about its nonvanishing. A nonzero minor can thus use this improved denominator certificate without replacing its entries.

More generally consider the same row in any native monomial $u^a\prod G_{j,d}^{m_{j,d}}$, where $1\le j\le r$ and total tower degree at most $D$. Each nonzero convolution term uses positive indices $k_i$ with sum at most $n$. An index contributes the constant 1 in the bound for $b$ only if $k_i\ge(p-1)/2$. Hence at height two
$$\sum_i b_{p,2}(k_i)\le\min(D,\lfloor2n/(p-1)\rfloor)+Cn/p^2.$$
The same denominator bound, multiplied by $r$, holds for the coefficient by the ultrametric inequality; it holds simultaneously for all such monomials. Let $B_0=\min(D,n)$ for $n,D\ge1$. Summing the first term times $\log p$ over primes up to $n/B_0$ costs $O(n)$; from there to $2n+1$ it costs $O(n(1+\log B_0))$ by partial summation of Chebyshev's bound. The second term costs $O(n)$. Thus bounded-degree monomial rows also have supersingular denominator log norm $O_{K,r,D}(n+1)$, or uniformly $O_{K,r}((n+1)(1+\log(1+\min(D,n))))$. No uniform linear bound independent of unbounded $D$ is being claimed.

## Relevance and remaining gap

The previous determinant/adjugate certificate used $h+v_p(h!)$ also at height two, whose weighted sum over $p\equiv3\bmod4$ is of order $H\log H$ (prime number theorem in the fixed progression). The present proof removes that entire order from the linear matrices and from bounded-degree nonlinear row certificates. Under failure of G1, outside a fixed finite set both original primary groups are infinite. At the ordinary coefficient places where R32 supplies depth four, all four differentiated layers are integral. Combining those places with the present height-two bound and the earlier fixed-bad-prime bounds gives linear log denominator cost on this portion of the coefficient places. At other split coefficient places one must retain the old bound unless the same depth is proved there. In particular we do not multiply a selected split-place saving by the whole coefficient-field degree.

The complex factorial growth remains, and no strictly negative net height budget for a nonzero minor follows from (1) or (2). This is an improvement of actual denominators across all supersingular primes, not a new finite-prime nonvanishing test. The missing global argument must still produce infinitely many distinct successful primes on the original curves; G1 and G2 are open.
