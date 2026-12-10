# Cubic support and a fourth-power all-size bound for the actual Hankel capacity

**Proved.** Let $90\mid L$, and take the original numerator ideals $J_m(L)$ of the nonzero positive-tail minors for the $225/5625$ section pair. Keep the coefficient field $F$ and the fixed exclusions $S$ of the [common-support comparison](2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md). Put $r_q=q-\chi_K(q)$, $g_q=(L,r_q)$, and $\tau_q=1+v_qL$. For every $\epsilon>0$ the following bounds hold with constants independent of $L$:
$$
 \begin{aligned}
 \exists m\ge1,\ \mathfrak q\mid q,\ q\notin S,\ v_{\mathfrak q}J_m(L)>0
       &\quad\Longrightarrow\quad q\ll_\epsilon g_q^{3+\epsilon},\\
 \limsup_{m\to\infty}\frac{v_{\mathfrak q}J_m(L)}{m^2}
       &\ll_\epsilon \tau_q\,g_q^{3+\epsilon}\quad(q\notin S),\\
 C_{\rm sup}^S(L)=\limsup_{m\to\infty}
      \frac{\log\operatorname{Norm}^S J_m(L)}{[F:\mathbf Q]m^2}
       &\ll_\epsilon L^{4+\epsilon}.
 \end{aligned}                                                       \tag{1}
$$
No synchronization of favorable subsequences is needed. At split primes the second bound uses the second wild layer, whereas at inert primes it uses different estimates on the two sides of the first wild range.

Take $b<1/3$ so close to $1/3$ that $1/b<3+\epsilon/2$. For split primes the [moving-prime orbit theorem, (1)](2026-12-10-a-shifted-prime-average-for-the-actual-negative-tame-derivative-and-both-positive-orbits.md) supplies a nontrivial allowed central value of the target if $g_q\le q^b$ and $q$ is sufficiently large.
 The [ordinary comparison, (6) and its antidiagonal](2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) excludes every size; the smallness restriction there was used only to produce the central value. For inert primes use $G=(c_0L,q+1)$ with the fixed witness multiplier $c_0=90\cdot89^{t_0}$. We have $g_q\le G\le c_0g_q$. If $G\le q^b$, the inert part of that same theorem gives a nonzero target derivative at a nonzero exponent $i$ with $6\mid i$, $G\mid i$. Apply [the negative tame elliptic-unit comparison, (1)](2026-12-10-the-negative-tame-elliptic-unit-line-and-prime-exclusion-in-every-original-hankel-size.md). Again every size is excluded. These statements prove the first bound, even with exponent $1/b$, allowing the constant to cover finitely many smaller primes.

For a large split prime pass to the subgrid multiplying all row and column nodes by $r_q/g_q$. This only multiplies every entry for the native stride $Lr_q/g_q$ by a $q$-unit. The tail and nonzero conditions are preserved. If the original primary group is finite, this native ideal has valuation zero. Otherwise the [second wild layer](2026-12-10-the-second-wild-layer-by-sieving-pairs-on-the-critical-projective-lattices.md) bounds its all-size quadratic coefficient by $q\tau_q+1$. This proves the second bound at split primes.

At inert primes first suppose $G>q^{2b}$. The same subgrid and [third-layer estimate](2026-12-10-the-third-wild-layer-and-all-deeper-positive-layers-uniformly-in-the-tame-character.md) give an all-size coefficient at most $q^2\tau_q+q+1$, which suffices since $q^2<G^{1/b}$. For $G\le q^{2b}$ apply (2) of the moving-prime orbit theorem with $b'=2b$. Both physical sections have nonzero first-wild evaluations on the entire tame orbit of exact order $(q+1)/G$.

In particular the [reference degree and innermost pole argument, (1)–(3)](2026-12-10-the-average-first-wild-reference-and-the-innermost-circle-of-the-inert-hankel-ratio.md) applies with $G$ in place of its small-gcd parameter. To spell out the extension, its estimate on the squared mean of the unnormalized Fourier sums on the full $K$-orbit is $O_V(G(q+1)\log\log(3(q+1)))$ by orthogonality and grouping cosets of the $G$-element subgroup. The bound is valid for every $G\mid q+1$ by the same counting. All terms are nonzero by the new input. The product formula at the unique inert place of $K$ therefore puts the valuation of one marked reference sum at most $1/2+b+o(1)<1$. The integral frame has nonnegative valuation there. The denominator stem for that angle has zero common valuation and distinguished degree $\le(1/2+b+o(1))(q-1)<q-1$. All other steps of the cited argument use only these facts, the admissibility of the exponent, and the first-wild numerator nonvanishing. In particular its proof gives zero valuation for order less than two at zero, all-size coefficient at most $\tau_q$ in the analytic case, and at most $(q-1)(\tau_q+1/(q-1))$ when poles remain, by bounding the total innermost order by the denominator degree. Thus in this range the cost is $O(q\tau_q)$, sufficient by the first bound. The finitely many smaller good primes have cost $O_q(\tau_q)$ by the fixed available layer and the same native subgrid. This proves the second assertion with exponent $1/b$ as well.

Finally for any $g\mid L$ the common-support estimate bounds $\sum\log q$ over the actual supporting primes with $g_q=g$ by $O(g\log(2g))$, simultaneously in every size. The support for fixed $L$ is finite, so the limsup of its sum is at most the sum of the individual limsups.
 After summing the normalized residue degrees, we obtain
$$
 C_{\rm sup}^S(L)\ll_b (1+\log L)\sum_{g\mid L}g^{1+1/b}\log(2g)
                 \ll_\epsilon L^{4+\epsilon}.
$$
In fact $\sum_{g\mid L}g^{1+1/b}\le\zeta(1+1/b)L^{1+1/b}$, and the slack in $1/b$ absorbs the logarithms. This completes (1). On a native stride $r_q\mid L$ one has $g_q=r_q$, so this argument gives no exclusion there. The fourth-power upper bound does not meet the subpolynomial threshold of the shifted-prime criterion.
