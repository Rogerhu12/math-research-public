# R1193 — 原第一wild射线谱的统一高度下界

**状态：已证明。** Let $p>17$ split in $K=\mathbb Q(\sqrt{-3})$. Take the actual source $S$ of [R300](../results/R300-jzero-full-theta-prime-core-and-single-euler-measure.md). At the first wild ray level $p^2$ take the genuine tame projection of its discrete logarithmic moment. For every nonzero filtered moment below its root mean square over the ray conjugates stays strictly above the product-formula threshold for all sufficiently large $p$. This holds for the actual non-$p$ denominator clearing, even when the clearing and filter vary with $p$. It leaves open direct geometric-mean estimates and higher ray levels.

## 1. The first wild ray and both local normalizations

Let $\pi=\psi_{17}(\mathfrak p)$, $b=\bar\pi^2$, and $A(c)=\nu_S(c+p^2\mathbb Z_p)$ for $c\in(\mathbb Z/p^2)^\times$. The masses sum to zero, by the split measure identity. In [R376, (7)](../results/R376-original-additive-ball-theta-group-formula-and-integral-torsion-values.md), $A(c)$ is given by algebraic functions defined over $K$ evaluated at $Q_c=cQ_1$ with $Q_1$ a primitive $E[b]$-point. They are units at the chosen prime. The ray extension $L=K(E[b])$ is abelian over $K$, unramified at the chosen $\mathfrak p$, and its Galois action at the conjugate prime $\bar{\mathfrak p}$ contains the full $(\mathbb Z/p^2)^\times$. Indeed $E[b]$ is étale at $\mathfrak p$ and the connected ordinary line at $\bar{\mathfrak p}$. At the latter place the determinant is cyclotomic and the complementary line is unramified, so inertia on the connected line has full cyclotomic image. For $\sigma_t Q_1=tQ_1$ we have exactly $A(c)^{\sigma_t}=A(tc)$.

Take a generator $g$ of $G=(\mathbb Z/p^2)^\times/T$ with $T$ the subgroup of order $p-1$; choose any lift of it to $G$'s original unit group. For $c$ in the original group let $j(c)\in\{0,\ldots,p-1\}$ denote its logarithm in the quotient with this generator. Put
$$B=\sum_c j(c)A(c),\qquad \sigma=\sigma_g\mid L^T.$$
This equals the tame average of the full discrete logarithmic moment when the full generator lifting $g$ is primitive: the omitted constant is $p(p-2)/2$ times total unit mass zero. Under the whole-bad hypothesis $v_{\mathfrak p}B\ge1$ at every conjugate, since $\log_p x/\log_p\langle g\rangle\equiv j(c)\bmod p$ on the indicated ball and the unit logarithmic integral vanishes. The conductor-$p^2$ bound in the complementary place $v_{\bar{\mathfrak p}}B\ge-1$ already holds unconditionally: at $\bar{\mathfrak p}$ the genuine connected division formula gives
$$ b A(c)=\int_{\mathbb Z_p}\zeta_{p^2}^{cx}\,d\nu'(x). \tag{1}$$
Here $\nu'$ is the ordinary measure for the conjugate place, with one harmless unit scaling of the primitive root. To verify (1), differentiate $\Sigma([b]Q)=\Sigma(Q)^{p^2}r_b(Q)$ at the formal torsion point $Q_c$, obtaining $Dr_b(Q_c)=b/\Sigma(Q_c)^{p^2}$. Use the same division formula for $a=\pi^2$ at $Q_c$ in R376 (7); this gives the actual Amice value at the primitive torsion point $aQ_c$. For the bound on $B$, the finite sum $\sum_c j(c)\zeta^{cx}$ is constant modulo $p$ on each valuation shell. Multiplying $x$ by a unit changes $j$ additively modulo $p$, and each Ramanujan sum for all units modulo $p^2$ is divisible by $p$. Each shell and the terminal ball have measure zero for $\nu'$ by the original core and $S(0)=0$. Integrate (1).

Thus for $X=C P(\sigma) B$ with $C\in K^\times$ a unit at both primes above $p$ and $P(T)\in K[T]$ integral there, the same local estimates hold. We allow $P(1)$ to be a unit at $\mathfrak p$ so the targeted moment can be retained. In fact the lower bound below also applies to any filter resulting in $X\ne0$ under these local conditions. Suppose $X$ and its ray conjugates are integral at every finite place not above $p$. This condition allows the actual clearing of $X$ and all its conjugates; no clearing of the individual $A(c)$ away from $p$ is necessary. Under whole bad, $(\bar\pi/\pi)X$ is then a global algebraic integer, and $|\bar\pi/\pi|=1$ at infinity. A sufficient contradiction would be a nonzero $X$ with root mean square of conjugates below one.

## 2. Actual Fourier coefficients give algebraic integers

Fix a primitive $p$-th root $\zeta$ in characteristic zero, and set
$$ y_k=\frac1p\sum_{r=0}^{p-1}X^{\sigma^r}\zeta^{-kr},
       \qquad x_k=\bar\pi y_k,\qquad 1\le k<p.$$
The constant Fourier coefficient is zero by total unit mass zero. For $\chi(g)=\zeta$ and $\widehat A_k=\sum_c\chi(c)^{-k}A(c)$, the finite Fourier identity has the form
$$ y_k=C P(\zeta^k)\widehat A_k\,\frac{1}{\zeta^k-1}, \tag{2}$$
up to a unit sign or a reversal of $k$ if the opposite character convention is used. More explicitly, with the displayed definition of $y_k$ the inner sum in $B^{\sigma^r}$ is $\frac1p\sum_r j(g^{-r}c)\zeta^{-kr}=\chi(c)^{-k}(\zeta^k-1)^{-1}$; this fixes the convention in (2).

All $x_k$ are integral everywhere. Away from $p$ this follows from the defining Fourier transform and the hypothesis on the conjugates of $X$. At $\mathfrak p$, the coefficients $A(c)$ are integral and $\sum_c A(c)=0$, so $\widehat A_k$ is divisible by $\zeta^k-1$. At $\bar{\mathfrak p}$, (1) and the primitivity of $\chi^k$ modulo $p^2$ give
$$b\widehat A_k=\tau(\chi^{-k})
             \int_{\mathbb Z_p^\times}\chi^k(x)\,d\nu'(x),$$
allowing a root of unity for a different primitive additive character. Here $v_p(\tau)=1$. For a direct proof write each unit $c$ as $r+pt$, $1\le r<p$. In the inner sum over $t\bmod p$, the product of the multiplicative character on $1+p\mathbb Z/p^2$ and the additive character is linear. Exactly one residue $r\bmod p$ survives, contributing $p$ times a root of unity. Nonunit additive parameters yield zero. The unit integral is divisible by $\zeta-1$ by total unit mass zero at the conjugate place. Since $v_{\bar{\mathfrak p}}(b)=2$, the product $\bar\pi\widehat A_k/(\zeta^k-1)$ is integral. The same argument allows division by a genuine tame stabilizer such as $6$ when it is a unit at $p$ and the resulting $X$ has already been integrally cleared away from $p$.

The fields $L$ and $K(\zeta)$ are linearly disjoint over $K$, since the second is totally ramified at $\mathfrak p$, whereas $L$ is unramified there. For $p>17$, $[K(\zeta):K]=p-1$. Consequently, for nonzero $X$, every $x_k$ is nonzero and for embeddings fixing $K$ the complex absolute values of the conjugates of $x_1$ are precisely the $|x_k|$, repeated with equal multiplicities. In detail, conjugating $\zeta$ over $L$ permutes $k$ transitively, and ray Galois over $K(\zeta)$ multiplies $y_k$ by a root of unity. The embeddings inducing the other embedding of $K$ contribute the same multiset of absolute values by complex conjugation.

None of these $x_k$ is a root of unity. A wild ray generator over $K(\zeta)$ multiplies $x_k$ by a primitive $p$-th root of unity. If $x_k$ were torsion its order would therefore be divisible by $p^2$: its prime-to-$p$ part cannot supply a nontrivial $p$-part in that quotient, and $\mu_p$ is fixed. But $L K(\zeta)$ has ramification index at most $p-1$ at $\mathfrak p$ and cannot contain $\mu_{p^2}$.

## 3. A uniform lower bound for the root mean square

All the $x_k$ lie in $K^{\rm ab}$. Francesco Amoroso and Umberto Zannier, *A relative Dobrowolski lower bound over abelian extensions*, Ann. Scuola Norm. Sup. Pisa (4) **29** (2000), 711–727, [Theorem 1.1, p. 712](https://www.numdam.org/article/ASNSP_2000_4_29_3_711_0.pdf) for relative degree one gives a fixed $c_K>0$ such that every non-torsion element of $(K^{\rm ab})^\times$ has absolute logarithmic height at least $c_K$. Apply it to $x_1$. Write $t_k=\log|x_k|$. Integrality and the nonzero integer absolute norm give
$$\frac1{p-1}\sum_k t_k\ge0,\qquad
 \frac1{p-1}\sum_k\max(t_k,0)=h(x_1)\ge c_K.$$
For real $t$, $e^{2t}\ge1+2t+2\max(t,0)^2$. Cauchy–Schwarz now shows
$$\frac1{p-1}\sum_{k=1}^{p-1}|x_k|^2\ge1+2c_K^2.$$
Finally ordinary finite Parseval, $y_0=0$ and $|\bar\pi|^2=p$ give
$$\boxed{\frac1p\sum_{r=0}^{p-1}|X^{\sigma^r}|^2
 =\frac1p\sum_{k=1}^{p-1}|x_k|^2
 \ge(1-1/p)(1+2c_K^2).}$$
For every $p>1+1/(2c_K^2)$ this is strictly greater than one. No assumption on individual Archimedean toric periods, their correlations, the primitive generator, or whole badness is used in this lower bound. Its scope is the nonzero first-wild, tame-projected scalar with a common root-mean-square estimate. It makes no assertion that the geometric mean of the conjugates of $X$ exceeds one, nor that an ordinary central derivative vanishes.
