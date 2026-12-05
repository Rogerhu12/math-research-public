# R1153 — The archimedean bound and the net quadratic budget for the actual theta Toda polynomial

Research date 2026-12-06. **Status: proved.** The estimates concern the coefficient vector of the actual Toda polynomial. The whole-primary finiteness question remains open.

Let $\Lambda_b$ be the period lattice of $dz=dx/(2y)$ on $y^2=x^3+b$, initially for $b=17$. Put $A_\Lambda=\operatorname{area}(\mathbf C/\Lambda_b)$, $\gamma_0=\pi/(2A_\Lambda)$, $\gamma=34\gamma_0$, and $H=N(N-1)/2$. Write $S=\sigma^{34}x^2P_4(x^3)$ for the section of R295 and
$$
 W_N(z)=\det\big(S^{(i+j)}(z)\big)_{0\le i,j<N},\qquad
 A_N(x(z))=7^N W_N(z)/\sigma(z)^{34N}.
$$
R1149 gives $0\ne A_N\in\mathbf Z[x]$, with degree at most $17N$. All finite contents below are contents of this same polynomial.

## A complex place estimate

The equianharmonic automorphy law gives $\eta(\lambda)=\pi\bar\lambda/A_\Lambda$. Consequently $|S(z)|e^{-\gamma|z|^2}$ and $|\sigma(z)|e^{-\gamma_0|z|^2}$ descend to continuous functions on the torus. Define
$$
 C=\max_{z\bmod\Lambda_b}|S(z)|e^{-\gamma|z|^2},\qquad
 m_1=\min_{\substack{z\bmod\Lambda_b\\ |x(z)|=1}}
            |\sigma(z)|e^{-\gamma_0|z|^2}>0,\qquad
 K=\max(1,14C/m_1^{34}).
$$
The level set in this minimum is compact and excludes the origin, the only zero of the sigma norm. For every $N\ge1$,
$$
 \boxed{\quad \|A_N\|_{\rm coeff}
        \le K^N(4\gamma)^H\prod_{j=0}^{N-1}j! .\quad}                 \tag{1}
$$
Here $\|\cdot\|_{\rm coeff}$ is the largest absolute value of the coefficients. The only unspecified term in the archimedean logarithm is at most $N\log K$.

To prove (1), fix $z$ and set $F(w)=e^{-\gamma|z|^2-2\gamma\bar z w}S(z+w)$. Then $|F(w)|\le Ce^{\gamma |w|^2}$. Multiplication of a function by $e^{tw}$ changes its derivative Hankel matrix by a binomial lower triangular matrix on the left and its transpose on the right, both with diagonal one. Thus its determinant here equals $e^{-N\gamma|z|^2}W_N(z)$.

For $a>\gamma$, integrate in polar coordinates to obtain the moment formula
$$
 F^{(k)}(0)=\frac{a^{k+1}}{\pi}\int_{\mathbf C}F(w)\bar w^k
                                          e^{-a|w|^2}\,dA(w).
$$
Indeed on each circle the angular integral extracts the $k$-th Taylor coefficient of $F$; the remaining radial integral of $|w|^{2k}e^{-a|w|^2}$ equals $\pi k!/a^{k+1}$. The assumed bound gives absolute convergence. With $a=2\gamma$ and $Y=a\bar w$, the moments are those of a complex measure whose total variation measure is bounded by $2C\,dG_v$, where $v=4\gamma$ and $dG_v(Y)=(\pi v)^{-1}e^{-|Y|^2/v}dA(Y)$.

Expanding both Vandermonde determinants and using Fubini gives Andréief's identity with the square $\Delta(Y_1,\ldots,Y_N)^2$ against the product complex measure, divided by $N!$. Applying the preceding total variation bound leaves $(2C)^N/N!$ times the integral of $|\Delta|^2$ against $G_v^{\otimes N}$. The monomials $1,Y,\ldots,Y^{N-1}$ are orthogonal for $G_v$, with squared norms $v^jj!$. A second determinant expansion gives the last integral as $N!v^H\prod_{j<N}j!$. Hence
$$
  e^{-N\gamma|z|^2}|W_N(z)|
       \le (2C)^N(4\gamma)^H\prod_{j<N}j! .
$$
For every $|x|=1$, choose any preimage $z$ under $x=\wp(z)$. Divide at this same point by $(|\sigma(z)|e^{-\gamma_0|z|^2})^{34N}$ and multiply by $7^N$. Cauchy's formula on the unit $x$-circle bounds every coefficient of $A_N$, proving (1).

## A single finite and infinite place comparison

Let $c_N=\operatorname{cont}(A_N)>0$ and let $A_N^{\rm prim}=A_N/c_N$. The established ordinary content lower bound, the inert generic Smith bound at $q>17$, and the homogeneity at $17$ give disjoint factors
$$
 \begin{split}
 U_N&=\prod_{\substack{q>17\\q\equiv1\pmod6}}
             q^{2\sum_{j<N}v_q(j!)},\\
 V_N&=\prod_{\substack{q>17\\q\equiv5\pmod6}}
             q^{(N-q^2)_+},\qquad
 e_N=\max\{0,\lceil (N^2-7N)/6\rceil\}.
 \end{split}
$$
Thus $R_N=c_N/(U_NV_N17^{e_N})$ is a positive integer. If the exact ordinary content theorem is invoked, $R_N$ has no prime factor $q>17$ with $q\equiv1\bmod6$. The inequality here only uses the lower bound.

For the $17$ factor, construct the initial integral polynomial first over $\mathbf Z[b]$:
$7f=x^2(X+b)(X-8b)(7X^2-4bX+16b^2)$, $X=x^3$. In the integral differential determinant of R1149 assign weights $2,3,6,1$ to $x,y,b,\zeta$. Its operator $D+34\zeta$ raises weight by one, and $7f$ has weight $28$. In every term of the determinant the sum of the derivative orders is $N(N-1)$, so the total weight is $N^2+27N$. The two unipotent and parity arguments of R1149 take place over $\mathbf Z[b]$. A term $x^k$ in the resulting polynomial consequently has coefficient an integer times $b^{(N^2+27N-2k)/6}$; an exponent outside the nonnegative integers means that term is absent. Since $k\le17N$, specialization $b=17$ yields the asserted divisor.

The explicit comparison for the projective height of the coefficient vector is
$$
 \boxed{\quad
 h(A_N^{\rm prim})\le N\log K+
  H\log(4\gamma)+\sum_{j<N}\log(j!)
   -\log U_N-\log V_N-e_N\log17-\log R_N .\quad}             \tag{2}
$$
Here $h(A_N^{\rm prim})=\log\|A_N^{\rm prim}\|_{\rm coeff}$. All known factors are subtracted from the same nonzero polynomial. The scales $\Lambda_{17}=17^{-1/6}\Lambda_1$ and $\gamma_{17}=17^{1/3}\gamma_1$ show that $H(\log\gamma_{17}-\log\gamma_1)-e_N\log17=O(N)$; the fixed twist scaling has been counted. Formula (2) saves the unspecified archimedean error of order $N^2$. It only yields an $O(N\log N)$ bound if the **remaining actual arithmetic combination** in (2) is that small, or a further archimedean saving specific to $S$ is proved. The absolute-value step is an upper bound for this particular determinant. The finite generic content does not by itself impose the conditional central defect on a nonzero scalar specialization.

## The remaining quadratic coefficient after the proved local estimates

Put $H=N(N-1)/2$, $B_{q,N}=\sum_{j<N}v_q(j!)$ and $\chi=(\frac{-3}{\cdot})$. We use the twist-scaled $b=1$ frame. The $17$ homogeneity factor for the original model cancels $H(\log\gamma_{17}-\log\gamma_1)$ up to $O(N)$, as in (2). More explicitly, in the $x^k$ coordinate the variation from the smallest such power of $17$ is at most $17N/3+1$, so a content estimate established at $b=1$ also transfers with this accuracy. Write $r_{17}=1/288+1/1200$ and $\delta_{17}=197/1800$.

The local inputs on this very polynomial are $2B_{q,N}$ at the ordinary primes $q>17$, $2B_{2,N}$ at $2$, $2B_{3,N}-(N(N-1)+O(N))/4$ at $3$, and $\liminf v_q(\operatorname{cont}A_N)/H\ge 2/(q^2-1)$ at each inert $q\ge5$. At $17$ the same bound is strengthened to $2/16-2r_{17}$, which exceeds $2/(17^2-1)$ by exactly $\delta_{17}$. Here the improvement uses $17\mid34$ in the actual Gaussian, after the twist scaling. The inert estimates are lower bounds. For any prescribed finite inert set their contributions add to a lower bound on the liminf. Passing to increasing finite sets is legitimate by nonnegativity and convergence of $\sum_q\log q/(q^2-1)$.

Under these inputs, the logarithmic primitive height satisfies
$$\limsup_{N\to\infty}\frac{h(A_N^{\rm prim})}{H}\le C_0+\frac{\log7}3+\frac{\log13}6,\qquad C_0=\log(4\gamma_1)+\frac{L'(1,\chi)}{L(1,\chi)}-\frac43\log 2-\delta_{17}\log17.\tag{3}$$
If the ordinary double factorial bound is paid also at $7,13$, the two displayed positive terms can be removed. We keep that case as an optimistic comparison unless these two places have been separately established.

To prove (3), temporarily subtract $2B_{q,N}\log q$ at every split prime. Then
$$\lim_{N\to\infty}\frac{\sum_{j<N}\log(j!)-2\sum_{q\text{ split}}B_{q,N}\log q}{H}=\tfrac12\log3+\frac{L'(1,\chi)}{L(1,\chi)}+2\sum_{q\text{ inert}}\frac{\log q}{q^2-1}.\tag{4}$$
Here is the needed prime-sum justification. At each fixed $q$, $v_q(j!)/j\to1/(q-1)$. For the signed sum at $q\ne3$, one has $\sum_q\chi(q)v_q(j!)\log q/j\to\sum_q\chi(q)\log q/(q-1)$. The latter series converges by the fixed-modulus prime number theorem with its classical zero-free-region error. The $q^k$ terms with $k\ge2$ pass to the limit by absolute domination by $\sum_q\log q/(q(q-1))$. In the first powers, for $q\le\varepsilon j$ the total floor error divided by $j$ is $O(\varepsilon)$. For $\varepsilon j<q\le j$ group by the finitely many values of $\lfloor j/q\rfloor$; the signed prime number theorem on each of these intervals gives $o_\varepsilon(1)$ after division by $j$. The tail of the convergent signed main sum likewise tends to zero. Let $j\to\infty$ and then $\varepsilon\downarrow0$. Weighted Cesàro summation over $j<N$ gives the first expression in (4) as $\log3/2-\sum_{q\ne3}\chi(q)\log q/(q-1)$. Comparing with the logarithmic Euler derivative at $s=1$ gives (4). For an inert prime this comparison leaves $1/(q-1)-1/(q+1)=2/(q^2-1)$, including $q=2$.

The actual $3$ estimate subtracts $\log3/2$ per $H$. The actual $2$ estimate subtracts $2\log2$, while the inert sum in (4) retains its $q=2$ term $2\log2/3$. All $q\ge5$ in that sum are paid by the good inert estimates, with the further $\delta_{17}\log17$ paid once. Removing the provisional ordinary deductions at $7,13$ adds respectively $2\log7/6$ and $2\log13/12$. Formula (2) now proves (3).

The sign can be certified without computations. Set $r=\Gamma(1/3)/\Gamma(2/3)$. The lattice area in the actual $dx/(2y)$ frame at $b=1$ is
$$A_{\Lambda_1}=\frac12\int_{\mathbf C}\frac{dA(x)}{|x^3+1|}=\frac\pi6\frac{\Gamma(1/3)\Gamma(1/6)}{\Gamma(2/3)\Gamma(5/6)}=\frac{\pi 2^{1/3}}6r^3.$$
The factor $1/2$ includes the two sheets of $x$ and the $1/4$ from the differential. For the second equality put $w=-x^3$; the integral becomes $(1/6)\int_{\mathbf C}|w|^{-4/3}|1-w|^{-1}dA(w)$. The complex beta integral follows by giving each inverse power its ordinary Laplace–Gamma integral, completing the square in $w$, then substituting the sum and ratio of the two positive Laplace variables. The last equality is the Gamma duplication identity. Thus $4\gamma_1=68\pi/A_{\Lambda_1}=408/(2^{1/3}r^3)$. The odd primitive Dirichlet functional equation with conductor $3$, together with $L(s,\chi)=3^{-s}(\zeta(s,1/3)-\zeta(s,2/3))$, gives $L(0,\chi)=1/3$, $L'(0,\chi)/L(0,\chi)=-\log3+3\log r$ and $L'(1,\chi)/L(1,\chi)=\gamma_{\rm E}+\log(2\pi)-3\log r$. Consequently
$$e^{C_0}=\frac{816\pi e^{\gamma_{\rm E}}}{2^{5/3}r^6\,17^{197/1800}}>1.$$
Indeed Gamma log-convexity at $4/3=(2/3)/3+2(5/3)/3$ implies $r\le3(2/3)^{2/3}=12^{1/3}$; also $17^{197/1800}<17^{1/8}<3/2$, $2^{5/3}<4$, $\pi>3$ and $\gamma_{\rm E}>0$. The numerator lower bound already exceeds the denominator upper bound.

This positive quantity is the residual coefficient of the proved upper estimate after deducting the listed guaranteed contributions. It supplies no lower bound for the true primitive height. Further signed archimedean cancellation in $W_N$ or additional content in the same polynomial could reduce it. The estimates here alone do not reach $O(N\log N)$ or force a conditional central defect in a nonzero scalar.
