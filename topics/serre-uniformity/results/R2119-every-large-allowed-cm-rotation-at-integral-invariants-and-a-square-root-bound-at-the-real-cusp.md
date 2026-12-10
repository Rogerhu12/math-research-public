# Every large allowed CM rotation at integral invariants, and a square-root bound at the real cusp

**Proved.** Let $p>37$ be an actual exceptional prime on a non-CM $E/\mathbf Q$, $J=j(E)$, $n=p+1$. Use any of the three systems of [the full-height theorem](R2119-full-absolute-height-from-a-single-missing-cm-rotation-for-every-actual-field-and-either-congruence-class.md), with exactly the markings and allowed orders there. Fix $\epsilon>0$. If an allowed order
$$
                      m\mid n,\qquad m\ge p^{1/2+\epsilon}
$$
is missing, then for every fixed $\eta>0$
$$
                    \log^+|J|\ll_{\epsilon,\eta} p^{1/2+\eta}.        \tag{1}
$$
In particular **every** such order occurs for all sufficiently large $p$ if $J$ is integral. This has no hypothesis on the Cartan field, its class number, the other levels, or the external conductor. For general $J$ omission forces
$$
         \log\operatorname{den}J\ge p^{1-o(1)},\qquad
         \frac{\log\operatorname{den}J}{h(J)}\longrightarrow 1
$$
along any sequence of omissions with $p\to\infty$. The complementary upper bound $h(J)\le p^{1+o(1)}$ is the full-height theorem. The lower bound used here is just Furio's Theorem 5.2 as quoted at the end of [the external support theorem](R2119-the-weighted-external-rotation-support-and-the-height-of-the-original-invariant.md).

## 1. Vanishing of the actual path integrals above the square-root scale

Write $N=w^2$ for the level, $w=p,2p,3p$ respectively, and $k$ for the inducing field of discriminant $-D=-p$ or $-3p$. We show, **without** using the size assumption on $m$ in this step, that for a missing allowed order and
$$
                    \log^+|J|>p^{1/2+\eta},                         \tag{2}
$$
all the individual translated path integrals in §2 of the full-height theorem are zero once $p$ is large in terms of $\eta$.

Take one translate of the cyclic map there and the integral combination $n A_m$ on the marked path from the cusp to the given point. As proved there, after applying the map and projecting to the optimal quotient, a common positive multiple $b\le p^{O(1)}$ closes to an integral cycle $e$. In particular the original path times this multiplier computes the periods on $e$ of **all** class rows of the orbit. For the radial coordinate $z=\exp(2\pi i\tau/w)$ let $t=-\log|z|$. In (2),
$$
                    t\gg p^{-1/2+\eta}.
$$
At the cusp on the marked cover, each translate of the pullback of $2\pi i f_{\psi^\sigma,C}\,d\tau$ has coefficients of $z^{j-1}dz$ bounded by $p^{O(1)} j$ by §3 of the full-height theorem and class-character inversion. More importantly it starts no earlier than
$$
         b_C=\min\{p,\ \min_{[\mathfrak d]=C}N\mathfrak d\},
$$
using all nonzero integral ideals in the inner minimum. In fact at $j$ prime to $w$ the coefficient of a translate is the original $j$-th newform coefficient times a common finite-type functional independent of the ordinary class twist, by the index calculation of §4 there. Class inversion therefore leaves only ideals of class $C$. The same holds after fixing any conjugate of the inducing character and varying the ordinary class twist. At $j<p$ divisible by the low auxiliary prime there is no coefficient: at two the sign type has no invariant under the unipotent of order two, and at three the two-dimensional pairing type has no invariant under the unipotent of order three. This proves the claimed start for every translate separately.

After integration on the path the coefficients of $nA_m$, the number of terms and $b$ cost only powers of $p$, and $(1-e^{-t})^{-1}$ is polynomially bounded as well. Hence in [class-by-class reciprocity, (1)](R2119-class-by-class-reciprocity-for-integral-periods-of-a-varying-cm-system.md) the maxima satisfy
$$
                           U_C\le p^{O(1)} e^{-b_C t}.
$$
The mean of $b_C$ is $\gg_\alpha p^{1/2-\alpha}$ for every fixed small $\alpha>0$. Indeed at most $O(x\log(2x))$ ideals have norm at most $x$, while $h(k)\gg_\alpha p^{1/2-\alpha/2}$ by Siegel's theorem. Take $x=p^{1/2-\alpha}$. Thus the geometric mean is at most $p^{O(1)}\exp(-c_\eta p^{\eta/2})$ for small $\eta$, impossible for a nonzero period by class-by-class reciprocity and Siegel's theorem again. It suffices throughout to treat arbitrarily small $\eta>0$.

It follows that all the periods are zero. Dividing by $bn$ and allowing all cyclic maps proves the path assertion, including arbitrary complex linear combinations of the translated newvectors after projection by $A_m$.

## 2. A uniform bound for the finite projector

Let $\pi$ be the finite $p$-type, $T$ the nonsplit projective Cartan and $E_i$ the projector onto a nontrivial upper-unipotent character of index $i\in\mathbf F_p^\times$. For all $i$ and all $m\mid n$ we have
$$
     \operatorname{tr}(E_i A_m)
          =\frac{\varphi(m)}{n}+O(\tau(m)p^{-1/2}).                  \tag{3}
$$
Here the types are the quartic cuspidal for $p\equiv3\bmod4$ and quartic principal series for $p\equiv1\bmod4$. In either case the nontrivial unipotent indices have multiplicity one.

We give details of the square-root cancellation, including the twist in the determinant. For $s\in T-\{1\}$ take a matrix lift with determinant $d$ and nonzero lower left entry $c$, nonzero since a nonscalar nonsplit element fixes no rational line. Writing $u(x)$ for upper unipotent translation, the traces of $s u(x)$ run over $\mathbf F_p$ via $v=\operatorname{tr}s+cx$. None of the matrices is scalar. The finite character formula for the principal or cuspidal type can be written
$$
  \operatorname{tr}\pi(su(x))
       =\pm\sum_{\substack{N y=d\\ \operatorname{Tr} y=v}}\mu(y).
$$
Use the split quadratic algebra in the principal case and the unramified quadratic finite field in the cuspidal case. Here $\mu$ has order four, trivial on the diagonal scalars, the signs are respectively plus and minus, and a double root contributes just once, reproducing the value on a nonscalar Jordan block. This is the ordinary $\mathrm{GL}_2(\mathbf F_p)$ character table (for example I. G. Macdonald, *Symmetric Functions and Hall Polynomials*, second edition, 1995, Chapter IV). Thus $p\,\operatorname{tr}(E_i\pi(s))$, up to sign and a unit phase, is a complete sum on $Ny=d$ of $\mu(y)$ times a nontrivial additive character of $\operatorname{Tr}y$.

Fix $y_0$ of norm $d$ and write $y=y_0 z$ on the norm-one torus. The restriction of $\mu$ to this torus is quadratic: the map to the quotient by rational scalars has image of index two. Its value at $z$ equals the number of square roots there minus one. The desired sum is therefore a constant of modulus one times a difference of the two sums with phases $\operatorname{Tr}(y_0 z^j)$, $j=2,1$, without a multiplicative character. On the smooth rational compactification each phase has just two geometric poles of order $j$: in a split coordinate it is $A z^j+B z^{-j}$ with $AB\ne0$. These orders are prime to $p$, so the additive Weil bound on the rational curve gives $O(\sqrt p)$ uniformly (A. Weil, *On some exponential sums*, 1948). This proves $|\operatorname{tr}(E_i\pi(s))|\ll p^{-1/2}$.

The coefficient of $s$ in $nA_m$ is the Ramanujan sum $c_m(l)$ if $s$ is the $l$-th power of a chosen generator. By $c_m(l)=\sum_{d\mid(m,l)}d\,\mu_{\rm Mob}(m/d)$ the mean absolute value is at most $\tau(m)$. Separating the identity contribution proves (3).

## 3. One class suffices after period vanishing

For the indicated large $m$, (3) yields
$$
                  \operatorname{tr}(E_i A_m)\ge\varphi(m)/(2n)
$$
at every nonzero additive index for all sufficiently large $p$, by the elementary divisor and totient estimates. Use any one of the primitive ideals of norm $a\in[\sqrt p/10,\sqrt p/5]$ prime to the indicated auxiliary primes in §4 of the full-height theorem. Project the cyclic newvector to the indicated index at $p$ and, when required, at three, then apply $A_m$ and isolate the ideal class by ordinary Fourier inversion. The differential has only the term
$$
            \psi(\mathfrak a)\operatorname{tr}(E_{ra} A_m)z^{a-1}dz
$$
through $j<4a$, where $r$ is a nonzero scaling of the additive labels and $|\psi(\mathfrak a)|=\sqrt a$. This is exactly the single-term calculation there. In particular no assumption that the actual torus has a preferred orientation is needed. After integration and division by $z^a$ the leading term has modulus at least $\varphi(m)/(2n\sqrt a)$. All subsequent terms together have modulus
$$
          \ll p^{O(1)} e^{-3at}/(1-e^{-t}),
$$
since the finite projectors and the Fourier inversion have polynomial coefficient mass. Under (2) this is smaller than any negative power of $p$. This contradicts the path vanishing of §1 and proves (1). For bounded $p$ use the full-height theorem, enlarging the implied constant.

Finally $p\le\Lambda$ in the cited height lower bound and $h(J)=\log^+|J|+\log\operatorname{den}J$. Taking $\eta<1/2$ gives the remaining conclusions. In particular the same proof forces every large order when $\log\operatorname{den}J\le(1-\delta)h(J)$ for any fixed $\delta>0$.
