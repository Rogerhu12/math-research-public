# R3109 — An entire joint law over all study primes on one rational reduction and an unconditional fourth-root asymptotic

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-an-entire-joint-law-over-all-study-primes-on-one-rational-reduction-and-an-unconditional-fourth-root-asymptotic.md)。以下保留全部证明正文。

# An entire joint law over all study primes on one rational reduction and an unconditional fourth-root asymptotic

Use $A:y^2=x^3+225$ and the study set $\mathcal P$ of natural density $\delta=1/64$ in the [absolute coefficient formula](../notes/2026-12-13-absolute-zeta-independence-at-all-primes-and-depths-and-the-rational-prime-law-of-one-original-half-field.md), with the same finite exclusions. Use **only the actual square half** at each depth. The following two integers are defined at a rational prime $\ell\nmid30$ split in $K=\mathbf Q(\sqrt{-3})$.

For each $p\in\mathcal P$ take $b=v_p(\#A(\mathbf F_\ell))$. Retain the index only if
$$
 b\ge2,\qquad \ell\not\equiv1\bmod p,\qquad (\ell/p)=1.
$$
Let $a(\ell;p,b)$ be the number of prime ideals of absolute norm $\ell$ in the actual degree $4p^b$ field for the square half. Put
$$
 D_p(\ell)=\frac{a(\ell;p,b)-2}{p^b},\qquad
 S(\ell)=\#\{p:D_p(\ell)=1\},\qquad T(\ell)=\#\{p:D_p(\ell)=2\},
$$
taking $D_p=0$ at the discarded indices. These are finite searches, with neither a depth parameter nor a cutoff on the study primes to choose.

For the average over such split primes $\ell\le X$ one has, locally uniformly on $\mathbf C^2$,
$$
 \lim_{X\to\infty}\mathbf E_X\, u^{S(\ell)}v^{T(\ell)}
 =H(u,v)=\prod_{p\in\mathcal P}\big(1+\rho_p(u-1)+\eta_p(v-1)\big),      \tag{1}
$$
where, writing $k_p=e_p+\tfrac12\ell_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty]$ as before and $(b-\infty)_+=0$,
$$
 c_p=\frac{p-3}{p-1},\qquad
 g_p=\frac{c_pp^{-4}}{1-p^{-2}},\qquad
 \eta_p=c_p\sum_{b\ge2}p^{-2b-(b-k_p)_+},\qquad
 \rho_p=2(g_p-\eta_p).
$$
In particular all joint moments converge. On one line the full answer is independent of all unknown primary orders:
$$
 H(1+t/2,1+t)=\prod_{p\in\mathcal P}(1+tg_p),\qquad
 \log H(1+t/2,1+t)\sim 4\delta\pi\sqrt2\,\frac{t^{1/4}}{\log t}
 \quad(t\to+\infty).                                                  \tag{2}
$$
The following are equivalent:

* The entire usual primary is finite for infinitely many $p\in\mathcal P$.
* $S(\ell)$ is unbounded, even just as a set of values on individual split primes.
* Each nonnegative integer occurs as $S(\ell)$ with positive natural density.
* $H(u,1)$ is not a polynomial.

In contrast, each nonnegative integer occurs as $T(\ell)$ with positive density unconditionally. The expectation of $S+2T$ is also independent of all primary orders in the limit.

## Finite specifications

On the split primes the probability of the retained conditions with a given exact $b$ is $c_pp^{-b}$. Indeed one specified CM scalar is $1$ to exact depth $b$ with probability $p^{-b}$, and the other scalar reduces to a nonidentity square with probability $(p-3)/(2(p-1))$. Either orientation works and the two events are disjoint. At any finite collection of distinct primes these specifications are independent. For clarity, on the full product of CM torsion lines over $K$, impose prescribed scalar residues at each of the good primes, and residue one modulo the fixed conductor of the CM character. The Chinese remainder theorem supplies a principal ideal generator with those residues. On its ideal the CM character has the prescribed value at all the good primes. Thus the finite abelian image is the full product. Chebotarev over $K$ gives the indicated distribution on degree-one primes, and every rational prime being sampled occurs twice with unchanged statistics.

By the absolute coefficient formula, conditional on these abelian data, $D_p$ counts the equalities $Z=L$ and $Z=-L$ in $\mathbf Z/p^b$. Here $Z$ is uniform in this ring, and independently $L$ is uniform in its subgroup of order $m=p^{(b-k_p)_+}$. These two equalities coincide exactly when $L=0$. The probabilities of a single and double hit are respectively $2(1-1/m)/p^b$ and $1/(mp^b)$. The argument over $K^{\rm ab}$ in that formula applies unchanged with the extra scalar digit imposing exact depth. The translation images for different $p$ are independent since they are groups of relatively prime orders over this abelian field. Summing gives (1) for any finite list of indices: to pass from bounded to arbitrary depth for each such prime the omitted tail has upper density $O(p^{-B})$ beyond depth $B$, by the scalar condition. A uniform bound as the list grows is needed even for the ordinary mean.

## A uniform square-divisor bound

Let $d>1$ be squarefree supported on $\mathcal P$. Count primes $\ell\le X$ at which every $p\mid d$ is retained, ignoring the translation tests. With $\omega(d)$ the number of prime divisors, the count is
$$
 \ll\begin{cases}
  4^{\omega(d)}X/(d^2\log X), &d\le X^{1/8},\\
  2^{\omega(d)}X/d^2, &d>X^{1/8}.
 \end{cases}                                                         \tag{3}
$$
In fact the CM generator $\lambda$ has norm $\ell$, and $\# A(\mathbf F_\ell)=N_{K/\mathbf Q}(1-\lambda)$. For each $p\mid d$ exactly one prime above $p$ divides $1-\lambda$, since otherwise $\ell\equiv1\bmod p$. Its square divides $1-\lambda$. Hence in the Eisenstein lattice
$$
             \lambda=1+\alpha t,\quad |\alpha|=d,\quad t\ne0,
             \qquad |1+\alpha t|\le\sqrt X,
$$
with at most $2^{\omega(d)}$ choices of principal ideals $(\alpha)$ and one generator per ideal. In particular $d\le\sqrt X+1$. The disk of radius $R=\sqrt X/d$ has $O(R^2)$ lattice points in this range. This gives the second estimate.

For the first estimate fix $\alpha$ and put $z=X^{1/100}$. Sieve by rational primes $r\le z$ congruent to one modulo three and prime to $d$. On the two coordinates modulo $r$ the proportion with norm divisible by $r$ is $h(r)=2/r-1/r^2$. Extend $h$ multiplicatively to squarefree products of sieving primes. For such a product $k$, the number with norm divisible by $k$ is
$$
         h(k)M+O(2^{\omega(k)}(R+k)),
$$
where $M$ is the disk area divided by the covolume. Indeed the number of residue classes is at most $2^{\omega(k)}k$, and comparison with fundamental cells has error $O(1+R/k)$ per class.

Here are details of the upper sieve. Take real weights $\lambda_a$ supported on squarefree products $a\le z$ of the sieving primes with $\lambda_1=1$. Sum the square of the sum of the weights over divisors of the norm. This majorizes the count for prime norms exceeding $z$. The main quadratic form divided out from $M$ is
$$
 \sum_{a,b}\lambda_a\lambda_b h([a,b])
    =\sum_j\frac{y_j^2}{g(j)},\qquad
 y_j=\sum_{j\mid a}\lambda_a h(a),\qquad g(r)=h(r)/(1-h(r)),
$$
where $g$ is multiplicative on this support, as follows by expanding $1/h((a,b))$. Take $y_j=\mu(j)g(j)/G$, $G=\sum_{j\le z}g(j)$ on that support. Inversion gives $\lambda_1=1$, $|\lambda_a|\le1/h(a)\le a$ and main form $1/G$. The total error is $O(z^6(R+z^2))$ by $[a,b]\le z^2$ and $2^{\omega(k)}\le k$.

One has $G\gg 2^{-\omega(d)}\log z$. Indeed use first all products of the allowed primes up to $z^\epsilon$ for small fixed $\epsilon$. Their total weight is
$$
        \prod_r(1-h(r))^{-1}=\prod_r(1-1/r)^{-2}
                       \gg 2^{-\omega(d)}\log z
$$
by K. S. Williams, [Mertens' theorem for arithmetic progressions](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf), 1974, pp. 353–359. Each omitted prime dividing $d$ costs a factor at most two. Under the normalized product weights the expectation of $\log j$ is $\sum_r h(r)\log r\ll \epsilon\log z$ by the Chebyshev bound. Thus at least half the mass has $j\le z$. Since $R\ge X^{3/8}$, the error is $O(R^2/\log X)$, and the $O(z)$ possible prime norms up to $z$ can also be included. Summing over the choices of ideal proves (3).

## Convergence and the size of the common specialization

Expand $u^S v^T$ as a product of factors $1+(u-1){\bf1}_{D_p=1}+(v-1){\bf1}_{D_p=2}$. On a compact set the term attached to $d$ is bounded by $C^{\omega(d)}$ times the indicator in (3), for fixed $C\ge1$. After averaging, the terms with $d\le X^{1/8}$ are dominated by the summable sequence $(4C)^{\omega(d)}/d^2$ times an absolute constant. Those with $d>X^{1/8}$ contribute in absolute value at most
$$
 O\left((\log X)X^{-1/16}
             \sum_{d\ge1}(2C)^{\omega(d)}d^{-3/2}\right)=o(1).
$$
Thus the finite specifications give the entire limit (1), including convergence of all derivatives on compact sets.

Put $Y=t^{1/4}$. For $0<a<A<\infty$, the prime number theorem and the density of the study set give
$$
 \frac{\log Y}{Y}\sum_{aY\le p\le AY,\ p\in\mathcal P}\log(1+tg_p)
       \longrightarrow \delta\int_a^A\log(1+x^{-4})\,dx
$$
by $p^4g_p\to1$. The upper tail is $O(A^{-3})$ in this normalization by summing over doubled intervals for $A>1$. Below $\sqrt Y$ the contribution tends to zero by the trivial bound $O(\log Y)$ per prime. Between $\sqrt Y$ and $aY$ the bound on each halved interval with upper endpoint $2^{-i}aY$ is $O(2^{-i}a(1+i+|\log a|))$ after normalization, by the Chebyshev bound. Thus the lower tail also disappears as $a\downarrow0$. Integration by parts gives the full integral $4\int_0^\infty dx/(1+x^4)=\pi\sqrt2$. This proves (2).

Finally $\eta_p>0$ always and $\rho_p>0$ precisely for $k_p<\infty$. Both series of probabilities converge and every zero-count factor at a single prime is positive. Hence any finite list of positive-probability hits and no others has positive limiting probability, by (1) or the same tail bound. If $k_p=\infty$, the strict class at every depth is identically zero, so that $D_p=1$ is impossible even at an individual eligible prime, by the actual Frobenius formula. This proves the equivalences. In particular the fourth-root asymptotic alone does not force a single hit: it uses the combination $\rho_p+2\eta_p$ in which the unknown contribution cancels.
