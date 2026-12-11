# R2071 — Individual positive values at every odd wild index from three onward

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-individual-positive-values-at-every-odd-wild-index-from-three-onward.md)。以下保留全部证明正文。

# Individual positive values at every odd wild index from three onward

For every sufficiently large inert study prime $p$, every odd $n\ge3$ and every anticyclotomic character $\chi$ of exact order $p^n$, all three original central values $L_K(\psi_D\chi,1)$ for $D=E_{225},E_{25},E_{5625}$ are strictly positive. Their unweighted counting means on that orbit are at least $\exp(-C\log p/\log\log p)$. The conductor at $p$ is exactly $p^{n+1}$. Thus the second admissible layer $n=3$ already works, uniformly in the research prime. All old Euler normalizations and the sign refer to the same primitive CM characters as in [the fixed-depth theorem](../notes/2026-12-11-positive-primitive-cm-central-values-at-a-fixed-absolute-depth-in-every-sufficiently-large-inert-tower.md).

We use its notation and equation numbers (2), (4), (6), (7), (8). Briefly, $L=\log p$, $B=\log L$ and $J$ is the free group of primitive directions at the rational split primes prime to $30$. The primitive representative of $g$ has norm $H(g)^2$, and its CM coefficient $b(g)$ has modulus $H(g)^{-1}$. $K_j$ is the subgroup whose angular quotient reduces into the norm-one Teichmüller subgroup modulo $p^j$. The sign-$+$ primitive mean with an ideal-character test in (2) is the difference of the two coset sums $M_k,M_{k-1}$ with relative coefficients $p,-1$ and common radial cutoff $p^k$. Each available coset contains $O(p(1+T^2/p^j))$ primitive directions of height at most $T$. These inputs and invariance of vanishing on the full orbit are proved in [the folded moment calculation](../notes/2026-12-11-primitive-wild-central-values-at-logarithmic-depth-and-separation-at-every-positive-power-of-the-study-prime.md). Positivity here establishes individual primitive nonvanishing; detecting the native derivative at the trivial character requires a separate input.

## Refined product and mollifier estimates

The following changes to the quantitative estimates give the theorem. In this section $\delta=.01$, $A=1.05$, $y=cL^2$ with $c>0$ sufficiently small in terms of $\delta$,
$$
           \log X=\sqrt L\, B,\qquad Z=p^{.4},\qquad k=n+1\ge4 .
$$
Only the main kernel $K_k$ needs the product estimates. For any translate of $K_{k-1}$ the folded absolute sum is $O(\sqrt p+p^{2-k/2})=O(\sqrt p)$. Indeed below height $\sqrt p$ use the bound $O(T^2)$, and above that height use $O(p(1+T^2/p^{k-1}))$ with the same exponential cutoff. Thus $|M_{k-1}^P|/p\le p^{-1/2+o(1)}$.

In a fixed orthant, the number of distinct $h$-fold product directions of height $\le T^h$ is now bounded by
$$
                       O\bigl(p(1+T^{2h}/p^k)\bigr).               \tag{9}
$$
Every product is primitive because no conjugate prime factors were paired; it is in a fixed coset of $K_k$. Thus the original primitive-direction count applies directly, even across the point $T^{2h}=p^k$.

We record three uniform bounds on any coset of $K_k$, up to $t=\log T\le 1.08L$.

* For $t\ge L^{.95}$ the unrestricted count is at most $T^{.96}$. The same upper bound with a slightly smaller saving holds for the count weighted by $C_4^{\omega(H(g)^2)}$ for any fixed $C_4$. Hence the unrestricted weighted $1/H$ sum up to $p^{1.08}$ is $\le\exp(O_{C_4}(L^{.95}))$.
* For $1\le t\le L^{.8}$ the logarithm of the rough count divided by $T$ is at most $(t/B)\log(C_5\sqrt L/t)$.
* For $L^{.8}\le t\le 1.08L$ the rough count is at most $T^{.91}$.

Here are details. For $t\le .7L$ choose $h=\lfloor2L/t\rfloor$, so (9) is $O(p)$, and $L/h\le t/(2-t/L)$. For $.7L\le t\le1.08L$ take $h=2$, so the logarithm of (9) divided by $h$ is at most $(L+(4t-4L)_+)/2+O(1)\le .72t+O(1)$. In the unrestricted case use $\sigma=.08$ in the proof of the unrestricted divisor bound, which is valid at any fixed positive $\sigma<1$. Where $t\ge L^{.95}$ the post-root error $O(h^{1/\sigma-1}/\log h)$ is $O(L^{.575})$. The terms $2\sigma t$, $t/(2-.7)$ and the orientation loss $o(t)$ together are less than $.96t$. For $h=2$ use the preceding $.72t$ bound. A fixed weight $C_4^{\omega(H^2)}$ costs $\exp(O_{C_4}(t/\log t))$, which preserves a power saving. Use the unrestricted lattice count below the cutoff.

For rough directions replace the divisor term by $2t\log h/\log y$ as before, and restore orientations at cost $\exp(2t\log2/\log y)$. When $t\le L^{.8}$, the bound $(L+O(1))/h\le t/2+O(t^2/L+t/L)$ and $\log h\le B-\log t+\log2$ give the second assertion, since $t^2/L=O(t/B)$ there and $\log y=2B+O_c(1)$. In the interval $L^{.8}\le t\le .4L$ use $L/h\le t/(2-.4)$ and $2\log h/\log y\le .2+o(1)$. In the interval $.4L\le t\le .7L$ use $L/h\le t/(2-.7)$ and bounded $h$, and above $.7L$ use $h=2$ and the $.72t$ bound. These prove the third assertion.

The calculus maximum of $(t/B)\log(C_5\sqrt L/t)$ is $O(\sqrt L/B)$. For $t\ge\log X$ in the second range it is at most $-(t/B)(\log B-O(1))$. Therefore the rough $1/H$ sum up to $p^{1.08}$ is $\le\exp(O(\sqrt L/B))$, and its part above $X$ is $\ll\exp(-c_6\sqrt L\log B)$. Dyadic summation costs at most $O(L)$ intervals.

Use the positive small-prime polynomial (4) again. By making $c$ small, its absolute coefficient tail above $H(v)=p^\delta$ is $\ll\exp(-3\delta L/(4B))$. The full main smoothed sum is at most $\exp(O(L^{.95}))$ on every translate: use the unrestricted bound up to $p^{1.08}$ and the original smoothed tail beyond. For the truncated $v$ replace the smoothed sum by $S_p(0)$ times the sum with $H(vg)\le p^A$. Included $g$ have height at most $p^{A+\delta}$, while every $g$ below $p^{A-\delta}$ is included. The radial replacement costs at most $p^{(2(A+\delta)-k)/3}\exp(O(L^{.95}))$. The smoothed tail bound above $p^{A-\delta}$ is $O(p^{1-A+\delta}+p^{1-k/2})$; for the unsmoothed annulus ending at $p^{A+\delta}$ it is $O(p^{1-A+\delta}+p^{1+A+\delta-k})$. These all save a fixed power after multiplication by the total absolute coefficient mass in (4).

To restore *all* $v$ in the unsmoothed convolution we must save the tail without an estimate at height $p^{5A}$. For every $u$ and $s=1/B$ the local coefficients in (4) give directly
$$
 \sum_v |m(v)|H(v)^s |b(v^{-1}u)|
     \le H(u)^{-1}(\log y)^{C_7} C_8^{\omega(H(u)^2)}.             \tag{10}
$$
In fact if the exponent of $u$ at $\ell\le y$ vanishes, the three states have total relative weight $1+\ell^{-1}+2\ell^{-1+s/2}$. At a nonzero exponent one of the two nonconstant states can have relative weight $\ell^{s/2}$, and the other has weight $\ell^{-1+s/2}$. Since $y^{s/2}$ is bounded, the zero-state product is $\ll(\log y)^{C_7}$, and each supporting prime costs at most a fixed extra factor. Apply (10) with $u\in K_k$, $H(u)\le p^A$, and multiply by $p^{-\delta/B}$. The first uniform counting bound pays the total cost with error $\ll\exp(-\delta L/(2B))$. Thus (6) holds for $j=k$ with this error, cutoff $p^A$, and the same positive factor $\beta_y$.

Finally form $F,R$ on $y<\ell\le X^2$, using the present $Z$. The Fourier-support interval $(Z,Z^2]$ for the error in $FR$ lies in the range of the third rough bound. The divisor cost is $T^{O(1/B)}$ there, so $E_k(FR)=1+O(p^{-c_9})$. Also $E_k|R|^2\le\exp(O(\sqrt L/B))$. The error in the harmonic coefficient of $|F|^2$ for $H(u)\le X$ is $\ll\exp(-c_{10}\sqrt L)$: use $\sigma=B/(10\log X)$, for which $\sigma\log(Z/X)\gg\sqrt L$ and the log of the auxiliary Euler product is $O(L^{1/10}\log L)$. Multiplying by the rough $1/H$ sum costs $\exp(O(\sqrt L/B))$. Both the high harmonic sum supported below $Z^2$ and the high part of the true rough sum supported below $p^A$ have absolute value $\ll\exp(-c_{11}\sqrt L\log B)$ after including $P_I$ where appropriate. Cauchy and the Fourier calculation of (7)–(8) give a real rough main term $\ge\exp(-C_{12}\sqrt L/B)$ at every odd $n\ge3$. The lower projector estimated at the beginning of this section and the small-prime truncation error are smaller. This proves the strengthening, including the same unweighted lower bound and the individual Galois nonvanishing. At $n=1$, $k=2$, primitive directions of height comparable to $p$ can already contribute order one in the geometric bound; the argument above establishes no first-layer nonvanishing.
