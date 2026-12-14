# The exact depth of every undepleted critical zero beyond its first connected division point and all derivative valuations at that point

Fix a large ordinary marked prime $p$, put $e=p-1$, and take an original simple pole $P$ and a nonzero connected first division point $T\in E[\pi]$. For $s\ge1$ let $h(s)\in\{1,\ldots,e\}$ represent $s$ modulo $e$. For every $r\ge1$ the original unmodified derivative satisfies
$$
             v_\pi\bigl((\partial^rG)(P+T)\bigr)
                         =-v_p(r+1)-h(r+1)/e .
 \tag{1}
$$
Consequently, for $n=(p-1)p^j$, $j\ge1$, every one of the $p^j-1$ actual zeros $Z$ in the [cluster at $P+T$](2026-12-14-every-zero-in-an-old-pole-disk-at-the-genuine-central-approximating-weights-is-closer-to-a-unique-first-connected-division-point-and-contains-its-tame-field.md) has the exact depth
$$
             v_\pi(t(Z-P-T))=\frac1{p-1}+\frac1{p^j-1}.
 \tag{2}
$$
Its local ramification index on the Weber line is divisible by $p^j-1$. For the distinguished disk-of-origin raw root $r_n$, all but at most $p\deg G_{\rm Weber}$ of its geometric conjugates have such local ramification. At fixed $p$, this forces $[K(r_n):K]\ge p^j-1$ for all sufficiently large $j$.

## Absolute value of each derivative at the genuine translate

Over the completed maximal unramified extension use the ordinary multiplicative coordinate $Y$, with differential scaling $\Omega_p$ a unit as in the cluster theorem. Write $G(P+\iota(Y))=r_P'/Y+A(Y)$ with integral $A$ and unit $r_P'$. Every derivative of $A$ under $(1+Y)d/dY$ is integral at $Y=\zeta-1$, where $\zeta$ is the marked primitive $p$th root corresponding to $T$. It suffices to compute the negative valuation of the derivatives of the simple polar term.

With $B_k$ the ordinary Bernoulli numbers and $z$ the logarithmic multiplicative variable,
$$
             \frac1{\zeta e^z-1}
                    =\sum_{a=0}^{p-1}\frac{\zeta^a e^{az}}{e^{pz}-1}.
$$
In the $r$th derivative at zero the contribution of the $k=0$ Bernoulli term is
$$
                     \frac1{p(r+1)}
                          \sum_{a=0}^{p-1} a^{r+1}\zeta^a .
$$
For $1\le k\le r+1$ the other coefficient is $\binom r{k-1}p^{k-1}B_k/k$ times an integral finite sum. It is integral by the Bernoulli denominator theorem, also when $p\mid k$. The possible common $z^{-1}$ term on the right cancels because $\sum_a\zeta^a=0$.

Put $\lambda=\zeta-1$, $s=r+1$. In $\sum_a a^s(1+\lambda)^a$, the coefficient of $\lambda^k$ is divisible by $p$ for $0\le k<e-h(s)$, by the finite-field power sums applied to $a^s\binom ak$. At $k=e-h(s)$ the term of degree $s+k$ has nonzero sum modulo $p$, and all lower degrees have zero sum. Thus this finite Fourier sum has valuation $(e-h(s))/e$. The displayed $k=0$ Bernoulli contribution has valuation exactly $-v_p(r+1)-h(r+1)/e<0$ and dominates all other terms, including the integral regular part of the original source. This proves (1).

## The Newton side inside the first circle

Use the local additive variable $w$ with physical displacement $\Omega_p\lambda w$ from $P+T$. It parametrizes exactly the open disk in the cluster theorem. The valuation of the coefficient $c_k$ of $w^k$ in the Taylor expansion of $\partial^nG$ is, by (1) and Legendre's factorial formula,
$$
      v_\pi(c_k)
       =-\frac1e+\left\lfloor\frac{s_p(k)}e\right\rfloor
                                   -v_p(n+k+1),
 \tag{3}
$$
where $s_p(k)$ is the sum of the base-$p$ digits. Indeed $h(n+k+1)=1+(s_p(k)\bmod e)$ because $e\mid n$. Put $m=p^j-1$. For $0\le k<m$, $v_p(n+k+1)=v_p(k+1)$, and the last two terms in (3) have nonnegative sum since the trailing $p-1$ digits of $k$ already contribute $e\,v_p(k+1)$. At $k=0$ one has $v_\pi(c_0)=-1/e$. At $k=m$ the valuation drops by exactly one, since $n+m+1=p^{j+1}$.

For every $k$ the valuation in (3) is at least $-1-1/e$. If $r'=v_p(n+k+1)\le j$ then $p^{r'}\mid k+1$, so the trailing digits suffice as above. If $r'>j$, then $k\equiv-1-(p-1)p^j\bmod p^{r'}$. Its lowest $r'$ digits are $p-1$ in all but the $j$th position, where the digit is zero. Thus $s_p(k)\ge(r'-1)e$. This proves the asserted uniform bound on the coefficients.

For $0<v_\pi(w)<1/m$ the term of degree $m$ has strictly smallest valuation. For $v_\pi(w)>1/m$ the constant term has strictly smallest valuation. The cluster theorem supplies exactly $m$ zeros in the open unit disk in $w$, so they all have $v_\pi(w)=1/m$. Translation back to the physical integral parameter adds $1/e$ because the small-disk exponential is isometric. This proves (2).

The completion of the zero over the unramified old marking already contains $T$, and its ramification index is a multiple of $e$ by the cluster theorem. Subtracting the valuation $1/e$ from the value in (2) shows that $1/m$ lies in its value group, so $m$ divides its ramification index. Passing to the Weber coordinate and removing the unramified base change preserves this index. The global assertions follow because the local orbit count outside the old disks is at most $p\deg G_{\rm Weber}$ and the [degree of the distinguished raw zero tends to infinity](2026-12-14-the-geometric-weber-zero-curve-of-the-original-mellin-function-is-transcendental-and-its-actual-algebraic-samples-have-unbounded-degree.md).
