# Logarithmically short CM pullback differences make the integer detecting ordinary finiteness squarefree at every large prime

Use the [two original pullback arrays](2026-12-13-two-arrays-of-actual-cm-pullbacks-exclude-every-exterior-prime-from-an-integral-test-for-finiteness-of-the-whole-usual-primary-group.md) at $K=N,6N$, where $6\mid N$ and $v_2N=1$. Write $r_{ij}(K)$ for their four primitive rational integer rows, $0\le i\le3$, $0\le j<18N+2$, and $s$ for the fixed positive shift. The rows come from the original rational derivatives $J_{K(s+i+j)}$ on $A:y^2=x^3+225$. We give additional columns obtained from genuine integer CM dilations. After adjoining them, the positive rational generator of the intersection of the sum of the two determinantal ideals with $\mathbf Z$, stripped of its factors at fixed small primes, is **squarefree**. Each of its prime factors certifies finiteness of $\Sha(A/\mathbf Q)[p^\infty]$. At large split primes $p-1\mid N$ it includes exactly those with $D_{p,v_pN}=2$, where $D_{p,h}$ is the original closed-disk zero count.

In particular, unboundedness of these positive integers would already imply the required infinitude of distinct primes. Increasing the depth at any fixed successful prime can never cause such unboundedness.

## Small integral divided differences

For every rational prime $a\le C(\log(3N+2))^2$, where $C$ is a sufficiently large absolute constant, put
$$
 g_K(a)=\gcd(K,a^K-1),\qquad
 Z_{a,j}(i)=
 \frac{a^{K(s+i+j)}-a^{K(s+j)}}{g_K(a)}\,r_{ij}(K).
$$
Both terms in the numerator are columns of the original pullback array or scalar multiples of its identity column; equivalently one can include these small dilations explicitly. The division is integral since $a^{Ki}-1$ is divisible by $a^K-1$ for $i\ge1$, and the entry is zero at $i=0$. The denominator is at most $K$. Denote the enlarged ideals of four-rowed minors by $\mathfrak d_K^+$ and use
$$
            \mathfrak h_N^+=\mathfrak d_N^++\mathfrak d_{6N}^+ .
$$
The original minors remain available, so every prime of this sum is among the candidates in the preceding note. Thus every sufficiently large one lies over an ordinary split $p\le3N+1$, with $p-1\mid6N$.

At any such native step $p-1\mid K$ all added columns are zero modulo $p$. If $p\mid a$, the power $a^{K(s+j)}$ kills the column and $p\nmid g_K(a)$. If $p\nmid a$, set $h=v_pK$. For odd $p$, elementary lifting gives
$$
 v_p(a^K-1)=v_p(a^{p-1}-1)+h\ge h+1,\qquad v_p(g_K(a))=h .
$$
Consequently the exact native rank from the preceding note is unchanged. This proves the assertion about detecting exactly $D_{p,v_pN}=2$ when $p-1\mid N$.

## A uniform small prime escaping the Teichmüller subgroup

The [global ordinary difference operators](2026-12-13-global-integer-multiplication-maps-of-polylogarithmic-size-and-the-exact-wieferich-correction-to-the-original-ordinary-difference-equation.md) already use the small non-Wieferich inputs and cite a sharper unrestricted list bound. The elementary argument here also works within a fixed positive-density set of auxiliary primes. Its application below is the exact exponent of the ordinary determinantal ideal.

For every sufficiently large $p$ there is a rational prime $a\le C(\log p)^2$ with $a^{p-1}\not\equiv1\bmod p^2$. Indeed put $L=\log p$, $l=\log L$, $y=C L^2$, and $k=\lfloor2L/\log y\rfloor$. If all primes through $y$ were Teichmüller units modulo $p^2$, then every squarefree product of $k$ of them would lie in the same subgroup. These products are distinct positive integers smaller than $p^2$, while the subgroup has only $p-1$ elements. Writing $m=\pi(y)$, the prime number theorem and Stirling's formula give
$$
 \begin{aligned}
 k&=\frac{L}{l+\tfrac12\log C}+O(1),\qquad
 \log(m/k)=l+\log(C/2)+o(1),\\
 \log {m\choose k}
   &= k\big(\log(m/k)+1+o(1)\big)
     =L+\frac{L}{l}\big(1+\tfrac12\log C-\log2+o(1)\big).
 \end{aligned}
$$
Choosing $C=100$, for example, makes this strictly greater than $L$. Small exceptional primes may instead be included in the fixed excluded set. The same argument permits restricting $a$ to a prescribed fixed positive-density set of primes satisfying its prime number theorem, upon increasing $C$ by a fixed factor.

## Exact valuation at a successful step

At a native $p$ with $D_{p,h}=2$, the old columns at $\alpha=1$, up to row and column units, are the evaluations of $P(s+i+j)$ on $i=0,1,2,3$, where $P$ is quadratic with nonzero leading coefficient. As $j$ runs through all residues, these span the full three-dimensional quadratic evaluation space. Choose a small prime $a$ as above. Then $(a^K-1)/g_K(a)$ has valuation exactly one, and for $i=1,2,3$,
$$
       \frac{a^{Ki}-1}{a^K-1}\equiv i\pmod p .
$$
After division by $p$ the new column $Z_{a,j}$, subject to the same row units as the old columns, reduces to a nonzero scalar times $iP(s+i+j)$, also at $i=0$. This polynomial is cubic with nonzero leading coefficient. Evaluation at the four distinct labels separates it from the old span. The old rank and this argument hold after residue-field extension, hence hold over the original residue field. Three old columns and one genuine divided-difference column therefore give an integral minor with valuation exactly one. All minors have positive valuation by the rank computation, proving
$$
                 v_{\mathfrak p}(\mathfrak d_K^+)=1
            \qquad(p-1\mid K,\ D_{p,h}=2).
$$

If $\mathfrak p\mid\mathfrak h_N^+$ lies over any sufficiently large $p$, the second step is native and has $D_{p,h}=2$. Its ideal has exact valuation one, so the sum also has exact valuation one. The CM direction set is closed under conjugation and the new columns are rational. Both primes above each such split $p$ therefore have exponent one. The positive generator of $\mathfrak h_N^+\cap\mathbf Z$, after removal of fixed small-prime factors, has the claimed squarefree support. The proof supplies control of repeated prime powers; a lower bound growing with $N$ for this generator remains to be proved.
