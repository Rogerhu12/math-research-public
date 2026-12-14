# A degree bound for the height of each genuine critical zero and finiteness through all weights near any fixed Mordell–Weil span

Let $H$ be a fixed rational function on the original CM elliptic curve $E:y^2=x^3+225$ having a simple pole at a torsion point $P$. Choose a fixed number field $F$ containing $K=\mathbf Q(\sqrt{-3})$, $P$ and the coefficients. For every algebraic zero $Z$ of every $\partial^nH$, $n\ge0$, one has
$$
                     \widehat h(Z)\le\tfrac12\log[F(Z):\mathbf Q]+O_{H,F}(1).
 \tag{1}
$$
The constant is independent of the order of differentiation. In particular, the union of all these zero sets contains only finitely many points of any prescribed bounded absolute degree.

For $H=G$ the [fixed division level near a Mordell–Weil span](2026-12-14-almost-every-zero-of-the-moving-critical-derivative-stays-a-positive-distance-from-the-real-span-of-any-fixed-mordell-weil-group.md) therefore gives a stronger conclusion. For some $\epsilon_F>0$, all zeros of all sufficiently large even derivatives at distance less than $\epsilon_F$ from $E(F)\otimes\mathbf R$ lie in one fixed finite set. Thus the number of simple poles of $G/\Theta_p$ outside that neighborhood is $Dp-O_{G,F}(1)$, where $D$ is the number of original simple poles.

## The radius at each ordinary and supersingular prime

Discard finitely many rational primes so $F$ is unramified, the curve and the old pole have a good integral model, the poles have disjoint reduction, and the principal coefficient at $P$ is a unit. Write $h=1$ for a split rational prime $\ell$ and $h=2$ for an inert prime. This is the height of the reduced formal group. Use the translated integral parameter $T$ at $P$ and the invariant flat parameter $z$ with linear coefficient one. A fixed scalar change of the differential has no effect on zeros.

The formal logarithm gives an isometric analytic isomorphism to the additive disk on
$$
                        |T|_\ell<R,\qquad R=\ell^{-1/(\ell^h-1)}.
$$
Indeed the series $[\ell](T)$ has linear term $\ell T$, integral coefficients, and every coefficient of degree strictly between one and $\ell^h$ is divisible by $\ell$. On each smaller closed disk, $[\ell](T)/\ell$ differs from $T$ by a strict contraction with zero linear term. The iterates $[\ell]^k(T)/\ell^k$ converge uniformly there to the formal logarithm: the norms of the successive differences decrease geometrically because the nonlinear terms have degree at least two and $[\ell]$ shrinks radii by $|\ell|_\ell$. The limit still differs from $T$ by a strict contraction and hence has an analytic isometric inverse there. Let the radius increase to $R$.

In this disk the Laurent expansion is
$$
                      H(P+\exp_E z)=r/z+\sum_{i\ge0} a_i z^i,
                  \qquad |r|_\ell=1,\quad |a_i|_\ell\le R^{-i-1}.
$$
Indeed on each closed circle of radius $\rho<R$ the product $z H(P+\exp_E z)$ has norm at most one, by the integral expansion at the unique simple pole and the isometry. The coefficient bounds follow by letting $\rho$ increase. At any $0<|z|_\ell<R$, the ratio of the regular part of the $n$th divided derivative to its polar term has absolute value at most $(|z|_\ell/R)^{n+1}$, since $\binom{i}{n}$ is integral. There is no zero there, uniformly in $n$. Hence at every place $w$ above such $\ell$,
$$
                     0\le \lambda_w(Z-P)\le\frac{\log\ell}{\ell^h-1}.
 \tag{2}
$$
If the local height is positive, it is at least $\log\ell/e_w$, where $e_w$ is the absolute ramification index in $F(Z)$. In particular $\ell^h-1\le [F(Z):\mathbf Q]$ in this case.

At each fixed exceptional finite place a smaller nonzero disk suffices. Use the local exponential and a convergent Laurent expansion at the characteristic-zero simple pole. On a smaller circle the coefficients of the regular part satisfy $|a_i|\le M R_0^{-i}$ for fixed $M,R_0>0$. After a further fixed shrink, the polar term dominates every divided derivative by the same binomial estimate. At each complex embedding the corresponding assertion follows by applying Cauchy's derivative estimate to the regular part on a fixed disk and shrinking the disk once more. Therefore at all these finitely many places $\lambda_w(Z-P)$ is bounded above independently of $n$ and the extension field. The statement holds for every conjugate.

Sum (2) with absolute local weights. At inert primes the sum of $\log\ell/(\ell^2-1)$ converges. At split primes one only has to sum up to $[F(Z):\mathbf Q]+1$. Mertens's estimate in the reduced classes modulo three gives
$$
             \sum_{\ell\le L,\ \ell\equiv1\bmod3}
                         \frac{\log\ell}{\ell-1}=\tfrac12\log L+O(1).
$$
Since $\widehat h(Z-P)=\widehat h(Z)$, this proves (1). Northcott's theorem proves the bounded-degree finiteness. The previously obtained fixed division level places every near-span exceptional zero in $[N_F]^{-1}E(F)$, whose elements all have degree at most $N_F^2$ over $F$. This proves its asserted finiteness.

## Degrees on most of a single divisor

There is also a ramification statement for the individual derivatives of $G$. For any ordinary good $\ell$ with $n/2+1<\ell\le n$, the root disk at each fixed old pole contains exactly $\ell-1$ zeros, each with local parameter valuation $1/(\ell-1)$. In fact $v_\ell(n!)=1$ and the remainder $a\in[1,\ell-1]$ of $n$ modulo $\ell-1$ satisfies $n-a=\ell-1$. The preparation polynomial at that pole from [the critical height calculation](2026-12-14-the-total-canonical-height-of-the-original-critical-zero-divisor-is-one-half-n-log-n-up-to-linear-error.md) has degree $\ell-1$, monic, with reduction a pure power and with constant term of valuation one. It is Eisenstein. The pole disks are disjoint. Thus at least $D(\ell-1)$ of the $D(n+1)$ geometric zeros carry local ramification divisible by $\ell-1$, after the fixed unramified base change containing the old labels. Taking ordinary primes $\ell=(1-o(1))n$ from the prime number theorem in progression shows that all but $o_G(n)$ zeros have field degree at least $(1-o(1))n$ over $F$.
