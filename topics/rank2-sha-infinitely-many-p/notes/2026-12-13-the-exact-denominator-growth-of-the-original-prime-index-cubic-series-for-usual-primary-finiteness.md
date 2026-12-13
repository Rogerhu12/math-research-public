# The exact denominator growth of the original prime-index cubic series for usual-primary finiteness

Let $C(w)=Z(w^6)=\sum_{d\ge0}c_dw^d$ be the [fixed cubic series of the original curve $y^2=x^3+225$](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md). Write $D_M$ for the least positive rational integer such that $D_Mc_d\in\mathcal O_K$ for all $d\le M$, where $K=\mathbf Q(\sqrt{-3})$. Then
$$
                         \log D_M=(1/2+o(1))M\log M.                   \tag{1}
$$
The lower bound comes from split primes and holds separately with either choice of their places. The prime-index test in the linked note gives finiteness of the entire usual $p$-primary group when $v_{\mathfrak p}(c_{p-1})<3$ at a sufficiently large split $p$. Formula (1) concerns the external denominators of that same series.

## An upper bound from both reduction types

Use $g=(1+225w^6)^{-1/2}$, $R=G(w)$, $F=z(w)/w$, and $P=w^{-1}\int_0^w Rg\,dw$. Thus $F,P$ have coefficients $[w^d]g/(d+1),[w^d](Rg)/(d+1)$ respectively. Set $B=Pg/F$ and $D=w\,d/dw+1$. Then $C=B-D(B\log F)+D^2(B\log^2 F)/2$.

Outside fixed primes $g,R$ are integral series. At a split prime $\ell$ put $e=\ell-1$. From $d+1\ge\ell^{v_\ell(d+1)}$ one has $v_\ell(F_d)\ge-d/e$, with equality in positive degree possible only at $d=e$; there it holds because $\binom{2e/6}{e/6}$ is an $\ell$-unit. At an inert prime put $e=\ell^2-1$. For $d=6j$, $a=v_\ell(6j+1)$, the least residue of $j$ modulo $\ell^r$ is $(5\ell^r-1)/6$ for odd $r\le a$ and $(\ell^r-1)/6$ for even $r\le a$. The valuation formula for $\binom{2j}{j}$ thus counts at least $\lceil a/2\rceil$ carries. In particular $v_\ell(F_d)\ge-\lfloor a/2\rfloor\ge-d/e$.

Products and inversion of a series with constant $1$ preserve this additive slope bound. Each formal logarithm through degree $M$ costs at most $\log_\ell(M+1)$ in addition, by expanding in $F-1$. The single factor $P$ costs at most $\log_\ell(M+1)$ as well. The Euler operator does not increase any denominator. Primes larger than $M+1$ contribute nothing, outside the fixed set. The fixed places have an $O(M)$ logarithmic cost by the same series algebra, using an arbitrary fixed linear coefficient-valuation bound for $R,g,F,P$ at such a place. Summing all logarithmic losses costs $O(M)$ by the prime number theorem. Inert slope costs sum to $O(M)$ and the split slope cost equals $(1/2+o(1))M\log M$ by the prime number theorem in progressions modulo three.

## A coefficient of exact negative valuation

Fix a large split $\ell$, $e=\ell-1$, a place over $\ell$, and $\tau^e=\ell$. Write $c=\ell F_e$, an $\ell$-unit. In the corresponding tame extension, with a fresh formal variable $U$, we have
$$
 F(\tau U)\equiv1+cU^e,\qquad
 \tau^{-6}P(\tau U)\equiv bU^6,\qquad g(\tau U)\equiv1\pmod\tau,     \tag{2}
$$
where $b=P_6\ne0$ is a unit for all sufficiently large $\ell$. Here $G$ starts in degree six by the [original sixth derivative formula](2026-12-13-the-sixth-derivative-of-the-original-conductor-ninety-function-on-untranslated-primitive-torsion-is-a-normal-basis-for-every-unit-invariant-angular-row.md). For $P$ at $d=e$, the original Cartier calculation in the cubic-series note gives $[w^e](Rg)\equiv0\bmod\ell$. Every other $d$ with $\ell\mid d+1$ has $d-e v_\ell(d+1)>6$ for large $\ell$. This verifies the second congruence, including the potentially exceptional degree.

The difference between $\log F(\tau U)$ and $\log(1+cU^e)$ belongs to $\tau\mathcal O[[U]]$. Indeed the ratio is $1+\tau H$ with zero constant term in $H$, and $j/e-v_\ell(j)\ge1/e$ for $j\ge1$. For an integer $k\ge1$, put
$$
 s=\lfloor\log_\ell k\rfloor,\quad a=\lfloor k/\ell^s\rfloor,\quad
 H_j=\sum_{i=1}^j1/i,\quad h_j=H_j^2-\sum_{i=1}^j1/i^2 .
$$
Through degree $6+ke$ the series $\ell^s\log(1+cU^e)$ is integral. For $s\ge1$ the coefficient of $U^{6+ke}$ in $\ell^{2s}\tau^{-6}C(\tau U)$ therefore reduces modulo $\tau$ to
$$
                   \frac b2(-c)^k(7-k)^2 h_a.                         \tag{3}
$$
The Euler eigenvalue is $7+ke\equiv7-k$. The coefficient of $X^k$ in $(1+X)^{-1}\log^2(1+X)$ is $(-1)^kh_k$, by twice differentiating the binomial series in its exponent. Multiplication by $\ell^{2s}$ reduces $h_k$ to $h_a$ since only indices divisible by $\ell^s$ survive. When (3) is nonzero, the exact valuation is $v_\ell(c_{6+ke})=-k-2s$.

For $s=0$ the same calculation retains the two lower log powers. The valuation equals $-k$ whenever
$$
                    F_k^*=1+(7-k)H_k+(7-k)^2h_k/2\ne0\bmod\ell.       \tag{4}
$$

## Gaps and the sum of the local contributions

Three consecutive $h_a$ cannot all vanish for $1\le a,a+1,a+2<\ell$, since $h_{a+1}-h_a=2H_a/(a+1)$ and $H_{a+1}-H_a=1/(a+1)$. The gaps between nonzero (4) are bounded independently of $\ell$. Indeed the rows giving $F_{k+t}^*$ on $(1,H_k,h_k)$ for $t=0,1,2$ are
$$
 (1+x_tu_t+x_t^2(u_t^2-v_t)/2,\ x_t+x_t^2u_t,\ x_t^2/2)
$$
with $x_t=7-k-t$, $u_t=\sum_{i=1}^t(k+i)^{-1}$, $v_t=\sum_{i=1}^t(k+i)^{-2}$. Their determinant is a fixed rational function nonzero at $k=7$, where its value is $-11/9$. For large $\ell$ it has a bounded number of zeros and poles over $\mathbf F_\ell$. Any run of zeros of (4) of length exceeding that number plus two would therefore contain three consecutive equations with invertible coefficient matrix.

Fix $\epsilon>0$ and use split $\ell$ with $M^\epsilon\le\ell\le M^{1-\epsilon}$. Omit $\delta$-neighborhoods in $\log\ell/\log M$ of the finitely many numbers $1/j$ meeting that interval or its endpoints. With $K_0=\lfloor(M-6)/e\rfloor$, the integer $s=\lfloor\log_\ell K_0\rfloor$ is bounded. Away from these boundaries $a=\lfloor K_0/\ell^s\rfloor$ grows as a positive power of $M$. If $s\ge1$, choose $a'\in[a-2,a]$ with $h_{a'}\ne0$ and set $k=a'\ell^s$. Then $7-k$ is a unit. If $s=0$, use the bounded gap of (4) to choose $K_0-O(1)\le k\le K_0$. Thus each retained $\ell$ contributes at least $(1-o(1))M\log\ell/(\ell-1)$ to $\log D_M$, uniformly for fixed $\epsilon,\delta$. The harmonic prime sum in each retained interval has main term half its logarithmic length. Let $\delta$ tend to zero and then $\epsilon$ tend to zero. This proves the other inequality in (1).
