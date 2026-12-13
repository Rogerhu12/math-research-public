# Opposite inertia and nearly linearly many sharp denominator embeddings of the genuine quadratic ordinary reading

Retain $e=p-1$, $V\in E[\lambda]$, $\lambda=\bar\pi$, the tautological $\theta$ at $\pi$, and the characteristic-zero readings $S_2$, $B=S_2-2ZS_1$ in the [two-companion computation](2026-12-13-one-square-root-size-ordinary-reading-of-the-original-quadratic-moment-from-two-fixed-pure-companions-and-one-zeta-projection.md). All valuations are normalized by $v(p)=1$. Use complex-conjugate pairs of places on the coefficient field $K(\mu_e)$. At a place over $\pi$ write $\omega$ for the local Teichmüller character and $\theta=\omega^k$. At the paired place over $\lambda$ write $\theta=\omega^h$, so $h=-k\bmod e$. The possible $k$ are the units modulo $e$ congruent to $1$ modulo $6$ since $K=\mathbf Q(\mu_6)$. The results concern every extension of these places to the division field with the indicated markings.

At every sufficiently large ordinary $p$,
$$
  v_\pi S_2,\ v_\pi B\ \ge -2,\qquad
  v_\lambda S_2,\ v_\lambda B\ \ge \{2h/e\}>0.                       \tag{1}
$$
Here the entries refer to the specified embedding, and braces denote fractional part. At a relative-density-one set of ordinary primes there are
$$
                     \gg \frac{p}{\log p\,(\log\log p)^4}             \tag{2}
$$
distinct coefficient embeddings at which both marked lower bounds $-2$ are attained, and the paired lower bound $\{2h/e\}$ for $S_2$ is attained as well. If $p\equiv1\bmod12$ the embeddings can be chosen so that the paired lower bound for $B$ is also attained. In particular these conclusions hold on a relative-density-one subset of this latter progression. The estimates concern conjugates of the same nonzero algebraic readings. The original unit test is specifically the place $k=1$.

## The two local calculations

At $\pi$ the exact second Fourier formula gives
$$
      v_\pi S_2=v_\pi\int_{\mathbf Z_p^\times}
                        \omega^{2(1-k)}(x)\langle x\rangle^2\,d\nu_G(x)-2 .
                                                                         \tag{3}
$$
Likewise $v_\pi S_1=v_\pi\int\omega^{1-k}\langle x\rangle\,d\nu_G-1$ by the [first Fourier reciprocity](2026-12-13-the-exact-opposite-tame-first-derivative-and-a-two-dimensional-fourier-reciprocity-law-for-the-original-ordinary-source.md): its opposite $1/\pi^2$ times a Gauss factor multiplies the connected first derivative, itself the inverse Gauss factor times the integral up to a differential unit. The Gauss factors multiply to $p$ times a root of unity. At the original place $v_\pi Z=-1$. At every $k\ne1$ it is integral, because $\widetilde{\pi E_1^*([j]V)}=jd$ and $\sum j^{1-k}=0$ there. This proves the first two lower bounds, including the original place where both $B$ and $S_2$ are integral by the linked computation. If $n>0$ is congruent to $2(1-k)$ modulo $e$, the reduction of the integral in (3) equals the reduction of the full $n$th moment. Indeed the characters agree on the units modulo $p$, and the nonunit part of the latter vanishes modulo $p$. The invariant derivative gives $\iota^{-n}\partial^nG(O)$ for that moment, with $\iota$ an unramified unit. Thus when this derivative is a unit and $k\ne1$, $v_\pi S_2=v_\pi B=-2$ since $v_\pi ZS_1\ge-1$. The double vanishing of the trivial tame branch alone applies to (3) only when $2(1-k)\equiv0\bmod e$.

At $\lambda$, $V$ is a primitive first point of the connected formal group and its parameter has valuation $1/e$. We claim $v_\lambda E_1^*([j]V)\ge-1/e$. Choose a CM scalar $a\equiv1\bmod\lambda$ with $a,\bar a,\bar a-1$ units at $\lambda$, which is possible by the Chinese remainder theorem at the two distinct factors. It fixes $V$. Then $(\bar a^{-1}-1)E_1^*([j]V)=(Na)^{-1}\partial\log\Psi_a([j]V)$ by the exact division formula. Since $a$ is prime to $p$, the only zero or pole of its division function in the origin disk is the origin. After removing a constant, its local factorization is a power of the parameter times an integral unit with unit constant: all other division points extend to disjoint sections over the maximal unramified extension. Taking its logarithmic derivative gives the claimed bound. Each $G_l$ has an integral germ at $O$ of order at least $6-l$, for $0\le l\le2$. Consequently $v_\lambda S_l\ge(6-l)/e$. The lower bound for $Z$ before projection is $-1/e$.

For the full first connected division field over an unramified base, the tame inertia action $\sigma_v V=[v]V$ on its uniformizer has residual character $v$. Thus any nonzero $\theta^l$ eigenvector has valuation congruent to $lh/e$ modulo $\mathbf Z$. Now $\sigma_v S_l=\theta(v)^l S_l$ and $\sigma_v Z=\theta(v)Z$. Choosing $1\le h\le e-1$, one has $v_\lambda Z\ge h/e$ except if $h=e-1$, when the lower bound is $-1/e$. Also $v_\lambda S_l\ge\{lh/e\}$, since $S_l$ is integral. These inequalities imply (1) even when $h=e-1$. In particular, whenever $e/2<h<e-1$, the correction $ZS_1$ has valuation at least $1+\{2h/e\}$.

The exact formula matching $S_2$ and the actual connected $\partial^2G$ additionally gives
$$
  v_\lambda S_2=\{2h/e\}
       +v_\lambda\left(\sum_{j\ne0}\theta(j)^2\partial^2G([j]U)\right),
             \qquad U\text{ a generator of }E[\pi].                  \tag{4}
$$
In this calculation $U$ is étale at $\lambda$, all omitted differential-independent factors in that Fourier identity are units there, and the denominator $\pi^3$ is a unit. The Gauss sum for $\theta^{-2}=\omega^{-2h}$ has valuation $[2h]_e/e$, with $[\,]_e$ the least nonnegative residue. For example expand $(1+v)^j$ at the primitive root with $v=\zeta-1$: the first binomial coefficient sum nonzero modulo $p$ has degree $[2h]_e$, smaller than $e$. All terms in smaller degrees are divisible by $p$. A change of primitive root only changes the character phase. Thus the remaining first digit in (4) is the actual étale reading $\sum j^{[2h]_e}\partial^2G([j]U)$.

## Many simultaneous conjugates

For $X<p\le2X$ put $J=\lfloor X/(\log X(\log\log X)^3)\rfloor$. Consider $1\le j\le J$ with $(1-6j,e)=1$, put $k=1-6j\bmod e$, and use $n=12j$ in (3). The paired exponent $h=6j-1$ has $[2h]_e=12j-2$. There are two fixed-field tests for this index:
$$
                         \partial^{12j}G(O),\qquad b_{2,12j-2}.       \tag{5}
$$
The second is the actual coefficient of the [reciprocal angular square](2026-12-13-the-entire-growing-square-of-ordinary-angular-derivatives-is-reciprocal-and-its-prime-antidiagonal-reads-every-interior-critical-value-of-one-original-hecke-power.md), giving the reduction of the sum in (4) times a unit. Both are nonzero for each $j$. For the second the indices are unequal. For the first, the convergent lattice derivative has summand $t(d)/d^{12j+1}$ at the origin up to a fixed weight scalar and factorial. It is the nonzero Euler product of an absolutely convergent Hecke series, since the six units compensate. Their absolute logarithmic heights are $O(j\log(2j))$. For the second this is the [Kronecker germ height bound](2026-12-13-one-fixed-kronecker-germ-bounds-the-global-height-of-every-ordinary-angular-entry-and-gives-simultaneous-units-in-a-growing-square-and-diagonal.md). For the first one can use Cauchy's estimate for the fixed analytic germ at zero and the factorial. At finite places the original invariant vector field and rational germ at zero are integral outside a fixed set. At the remaining places its germ in an integral local coordinate has a fixed positive convergence radius, and iterating the integral-coordinate derivation costs at most a fixed exponential per order. Equivalently use the same height proof for the holomorphic Taylor coefficients of the old simple poles. This gives the asserted bound over a single fixed field at every index.

The number of pairs $(p,j)$ for which at least one entry of (5) fails to be a unit somewhere above $p$ is $O(J^2)$. Indeed at each $j$ it is at most $O(j\log(2j)/\log X)$ by both numerator and denominator norms in the fixed field. For all but $O(J\log\log X)=o(X/\log X)$ rational primes in the block, fewer than a sufficiently small fixed constant times $J/\log\log X$ labels are lost, by the first-moment bound. On the other hand
$$
 \#\{j\le J:(1-6j,e)=1\}
   =J\prod_{\substack{\ell\mid e\\\ell>3}}(1-1/\ell)
                   +O(2^{\omega(e)})\gg J/\log\log X
$$
by inclusion-exclusion and the usual totient bound. The remaining indices are distinct, and (3), (4) and (5) prove (2) with the three equalities asserted for general $p$.

Finally if $12\mid e$ replace $k$ by $k+e/2$. It is still a unit congruent to one modulo six: odd prime factors of $e$ divide $e/2$, and $e/2$ is even. The character $\theta^{-2}$ at the place is unchanged and the new $h$ is $6j-1+e/2$. The paired derivative and both readings $S_2$ therefore have exactly their earlier valuations. The new spot still has $k\ne1$, and now $e/2<h<e-1$, so that $ZS_1$ is strictly above the sharp $\lambda$ slope. This proves sharpness also for $B$. The exceptional-pair bound holds on each fixed positive-density progression. These denominator embeddings show explicitly which other specializations enter any attempt to use the full norm for the single marked residual unit.
