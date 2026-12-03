# R29. One global sign between the original conductor-800 elliptic and weight-one theta readings

**已证明（中间结果）；不主张无穷多个素数非消失。**

For either fixed pair $(b,\ell,d)=(1,137,137),(3,73,219)$ keep the original source $b$, common torus marking, and the chosen Gaussian component $u=\bar\psi_b(\mathfrak l)$ over $\ell$. Use the actual numerator $J_F=\log(F_d(t)-F_d(O_b))$ with target $A:y^2=x^3-5x$ and reference $J_G$ with target $A'_d:y^2=x^3-5bd\,x$. Use $dx/(2y)$ on both targets. Write $j_{S,m}=[X_b^m]J_S$ for $S=F,G$. The weight-one coefficients $\kappa_{H,m}$ are in $q_b X_b^m$ with $q_b=1/B_b$, for $H=\theta,b$, for the two original fixed sections on that same marked chart. Use the fixed algebraic calibrations $c_d,c_{\theta,d}$ of [the conductor-800 comparison (2)](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md) and [the signed-theta comparison R23 (2)](../../Astra-TwoSha-421b40c0-20261203/results/R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md).

There is a single $\epsilon_d\in\{1,-1\}$ for which every positive $m$ divisible by four satisfies
$$
 c_d j_{F,m}\kappa_{b,m}=\epsilon_d c_{\theta,d}j_{G,m}\kappa_{\theta,m}.        \tag{1}
$$
This includes weights with a zero entry. For calibrations fixed independently, $\epsilon_d$ is their relative sign at any one weight where all four coefficients are nonzero. Calibrating $c_d$ by the actual signed R23 value at one such weight makes $\epsilon_d=1$. The equality is in the fixed number field of the original marked sections and calibrations. In particular (1) is a characteristic-zero equality of two Hadamard products, with the original Gaussian phase restored in either root by multiplying by $\bar u^m$.

## Comparing two true angular components at one inert prime

At every sufficiently large good inert $p$, put $M=p+1$, $\pi^M=p$ and write $\lambda$ below for the nonzero residue of the signed relative Frobenius ratio in this very $b$-chart. Use the integral coordinate $Z$ and weight-one unit $J_0$ of [R24, simultaneous linearization](../../Astra-TwoSha-421b40c0-20261203/results/R24-exact-integral-angular-coordinates-and-original-multiplication-matrix.md). In the formal inverse $X_b=\pi x$, $Y=x^M$, the scaled angular coordinate satisfies
$$
 Z(\pi x)/(\pi x)\equiv E(Y),\qquad E=1+\lambda Y E^M.
$$
Here $Z(\pi x)$ denotes $Z$ expressed in $X_b$ at $X_b=\pi x$. These are congruences in the residue field of the integral scaled series, as in [the all-weight calculation (1),(2)](R24-all-original-weights-and-the-next-secondary-digit.md). The same assertion in any original $b$-chart also follows from [the first-node reduction in R27](../../Astra-TwoSha-421b40c0-20261203/results/R27-inert-signed-central-slope-and-actual-cauchy-period.md), where the signed first coefficient is called $c_b$. All four coefficients in (1) are taken in that chart. Scaling to another fixed isomorphic source is unnecessary.

Fix $0<r<M$ with $4\mid r$. Because $p\equiv3\bmod4$, one has $r\le p-3$. For all $j\ge0$, the following are congruences of integral entries:
$$
 \begin{split}
 p^j j_{S,r+jM}&\equiv j_{S,r}\lambda^j {Mj+r-1\choose j} &&(S=F,G),\\
 p^j\kappa_{H,r+jM}&\equiv \kappa_{H,r}\lambda^j {Mj+r\choose j} &&(H=\theta,b).
 \end{split}                                                                      \tag{2}
$$
For the first congruence use the proof of [the all-weight calculation (4)](R24-all-original-weights-and-the-next-secondary-digit.md). It applies to the reference $J_G$ as well. Its only input on the primitive in this nonzero angular component is integrality of the based differential in $Z$, valid on both original marked smooth models outside a fixed finite set. In fact $p^k[Z^{r+kM}]J_S$ is divisible by $p$ for all $k\ge1$, since $k-v_p(r+kM)\ge1$. At $k=1$ use $r+1<p$, and for $k\ge2$ use $r+kM<p^k$ at all sufficiently large $p$. The $r$-component after scaling and dividing by $(\pi x)^r$ therefore reduces to $j_{S,r}E^r$. Formal Lagrange inversion gives its first line in (2), using $r/(pj+r)\equiv1\bmod p$.

For the weight-one line write $f_H(Z)=H(t(Z))/J_0(t(Z))$, integral because the fixed section is raw integral at all good places and $J_0$ is an integral unit. The series $B_bJ_0$ is exactly angularly invariant by R24. Its constant is one. In the raw scaling $t=\pi s$, $B_b(\pi s)\equiv1+\lambda s^M$, $J_0(\pi s)\equiv1$, and the inverse source map reduces to $s=xE(Y)$. These are the first-period and inverse reductions explicitly used for the reference in [R27, no-carry nonvanishing](../../Astra-TwoSha-421b40c0-20261203/results/R27-inert-signed-central-slope-and-actual-cauchy-period.md). Consequently $B_bJ_0$ expressed in $X_b=\pi x$ reduces to $1+\lambda YE^M=E$. The $r$-component of $B_bH$ is exactly $B_bJ_0\sum_{k\ge0} f_{H,r+kM}Z^{r+kM}$. Since $Z=X_b+O(X_b^{M+1})$, $f_{H,r}=\kappa_{H,r}$. After the same scaling and division by $(\pi x)^r$, all $k\ge1$ terms vanish upon reduction through their factor $p^k$. The remaining series is $\kappa_{H,r}E^{r+1}$. The integer Lagrange coefficient
$$
 [Y^j]E^{r+1}=\lambda^j\frac{r+1}{pj+r+1}{Mj+r\choose j}
$$
is interpreted before reduction, with $pj+r+1$ prime to $p$. This proves the second line. The final coefficients in both normalized arrays belong to the unramified marking ring, giving congruences modulo $p$ there. The original two differential recurrences in (2) have different binomial factors. For every $0\le j<p-r$, **both** factors are nonzero mod $p$: the low digit of $Mj+r-i=pj+(j+r-i)$ is $j+r-i\ge j$ for $i=0,1$, and is less than $p$.

## Two comparable inert primes join any two supported weights

For arbitrarily large $X$ there are distinct $p,q\in[X,2X]$, each $3\bmod8$, with $\gcd(p+1,q+1)=4$. One may discard any fixed finite set of primes. To see this, let $P_X$ count the primes of the chosen progression in that interval. The prime number theorem in fixed arithmetic progressions gives $P_X\sim X/(4\log X)$. For each fixed odd prime $h$, the limiting proportion of ordered pairs for which $h\mid p+1,q+1$ is $1/(h-1)^2$ since the additional condition singles out one reduced residue modulo $8h$. The sum of these limiting proportions over all odd primes is at most $\sum_{k\ge1}(2k)^{-2}=\pi^2/24<1$.

To justify the union bound with moving $h$, fix $L$. For $L<h\le\sqrt X$, the number of rational primes $p\in[X,2X]$ with $p\equiv-1\bmod h$ is at most $4X/((h-1)\log X)$, up to an irrelevant endpoint convention. This is [Montgomery–Vaughan, The large sieve, Theorem 2 (1.10)](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf). Squaring and summing costs $O(X^2/(L\log^2 X))$. For $\sqrt X<h\le2X+1$, the upper bound $1+X/h$ for a single progression gives $O(X^{3/2})$ pairs after squaring and summing even over all integers $h$ in that range. Divide by $P_X^2$, first take $X\to\infty$, then $L\to\infty$. A positive proportion of pairs have coprime odd parts. The two $2$-adic valuations are both two; omitting the diagonal costs only $P_X$.

For each large positive supported $m$ all four entries are nonzero by the bounded-conductor nonvanishing with the local root signs in the two source comparisons. Those comparisons give the *same* squared original ratio $\ell^{m+1/2}L_d(m)/L_b(m)$. Their quotient thus defines
$$
 e_m=\frac{c_d j_{F,m}\kappa_{b,m}}{c_{\theta,d}j_{G,m}\kappa_{\theta,m}}\in\{1,-1\}.
$$
The *same* $\bar u^m$ cancels before reduction. This also defines $e_m$ at any other positive supported index where all entries are nonzero.

Take any two distinct such indices $r_1,r_2$. Choose $X$ large in terms of them and the finite set of primes where any of the fixed coefficients or calibrations is not a unit. The chosen $p,q$ may be arbitrarily large in both slots. Let $a=(p+1)/4$, $b'=(q+1)/4$, and $R_i=r_i/4$. These two moduli are coprime and exceed both $R_i$. The simultaneous congruences $T\equiv R_1\pmod a$, $T\equiv R_2\pmod {b'}$ have a representative $0\le T<ab'$. It satisfies $T>R_1,R_2$: neither residue can occur below its own least representative, and equality with one would give $R_1=R_2$ since both are below both moduli. Consequently
$$
 N=4T=r_1+j(p+1)=r_2+k(q+1),\qquad 0<j<b',\quad 0<k<a .
$$
Both $j+r_1<p$ and $k+r_2<q$, since $p,q\in[X,2X]$ and $r_i$ are fixed. At $p$, (2) therefore makes all four entries at $N$, multiplied by $p^j$, units and gives $e_N\equiv e_{r_1}\bmod\mathfrak p$. At $q$ the same argument gives $e_N\equiv e_{r_2}\bmod\mathfrak q$. These statements concern the same characteristic-zero number $e_N\in\{1,-1\}$, even though the two places and Frobenius scalars differ. The odd residues distinguish these two signs. This proves $e_{r_1}=e_{r_2}$.

Finally let $r>0$ be an arbitrary multiple of four, including a possible exceptional zero weight. For every sufficiently large good inert $p$, $N=r+p+1$ is in the proved nonzero range, so the cleared equality (1) holds there. Multiply it by $p^2$ and use (2) with $j=1$. The common multiplier on both sides at $r$ is $\lambda^2 r(r+1)$, a unit for $p>r+1$ (the reductions of the two binomials are $r$ and $r+1$). Thus the cleared difference at $r$ vanishes at a place over every sufficiently large inert rational prime. It is a fixed algebraic number, hence zero. This proves (1) at every stated index.

## Exact signed comparison of the two marked endpoint readings

At each sufficiently large good original inert $p$, let $x_*,V_G,K_{d,p},I_{*,\theta,d},a_{0,b}$ have the same meanings and transported full markings as in [the conductor-800 comparison (1)](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md). Then
$$
 c_d\frac{K_{d,p}(x_*)}{V_G(x_*)}
        =\epsilon_d\frac{M c_{\theta,d}}{a_{0,b}}I_{*,\theta,d}.               \tag{3}
$$
Indeed for $n=p^h$, the shared residue $B_n$ is a unit and the corresponding raw normalized entries at $m=Mn$ satisfy
$$
 p^n j_{F,Mn}/B_n=nK_{d,p}(x_*)+O_p(n^2),\qquad
 p^n j_{G,Mn}/B_n=-V_G(x_*)+O_p(n).
$$
The marked reference $V_G(x_*)\ne0$. Thus $j_{F,Mn}/(n j_{G,Mn})$ tends to $-K_{d,p}(x_*)/V_G(x_*)$. For the weight-one ratio [R27 (1)](../../Astra-TwoSha-421b40c0-20261203/results/R27-inert-signed-central-slope-and-actual-cauchy-period.md) gives $\kappa_{\theta,Mn}/(n\kappa_{b,Mn})\to-M I_{*,\theta,d}/a_{0,b}$ after canceling the common nonzero Teichmüller limit of $\bar u^{Mn}$ in that formula. The reference there is nonzero for every $n=p^h$. Taking the limit of the actual unsquared (1) proves (3). A simultaneous Frobenius conjugation of all marked data fixes the rational sign $\epsilon_d$. This comparison preserves the usual-primary detection in the source results. It supplies no assertion that either endpoint is nonzero at infinitely many primes.

## Review and the local analytic refinement

The two original comparisons R23 and the conductor-800 R67 supplement were read with the same Gaussian component and complete Euler factors. The interval Brun–Titchmarsh inequality used above is Theorem 2, printed p. 121, equation (1.10), in Montgomery–Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134; the primary author PDF was checked. The fixed-modulus prime number theorem is used only before the explicit moving-modulus tail bound. A separate global review checked the two-prime CRT and the zero-entry extension.

The [local analytic refinement](R29-supplement-signed-original-ratios-on-local-weight-branches.md) also fixes the analytic sign on the stated carry-free sets at any one inert prime. Neither statement supplies nonvanishing of an original secondary endpoint at infinitely many primes.
