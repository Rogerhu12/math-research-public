# The shifted archimedean mean of the actual Heegner differentials in every fixed progression

Use the fixed original angular projector for $W=E_{225}$ or $E_{5625}$ and the canonical complex disk $w$ at its maximal-order CM point. Write its projected primitive as $J_W(w)=\sum_{m\ge1}J_{W,m}w^m$. Here $w$ is the unit disk coordinate before any rescaling to an algebraic period frame. The selected orientation gives $J_{W,m}=0$ unless $m\equiv1\bmod6$. We give a sharp mean for every fixed stride and all its finitely many fixed shifts. The leading constant is independent of the stride after accounting for its density.

Let $N$ be a positive multiple of six, let $a\equiv1\bmod6$, and let $u,v$ be fixed multiples of six. Extend the coefficients by zero at nonpositive indices. There is a constant $b_W>0$, computed on the original connected Shimura component, with
$$
 \lim_{X\to\infty}{1\over X}
    \sum_{\substack{1\le m\le X\\m\equiv a\bmod N}}
       m\,J_{W,m+u}\overline{J_{W,m+v}}
          ={6 b_W\over N}\,\mathbf 1_{u=v}.                         \tag{1}
$$
In particular, let $v_1,\ldots,v_k$ be distinct fixed multiples of six. The actual translated coefficient determinants satisfy
$$
 \sum_{\substack{1\le m_1<\cdots<m_k\le X\\m_i\equiv a\bmod N}}
   (m_1\cdots m_k)
       \left|\det(J_{W,m_i+v_j})_{i,j\le k}\right|^2
                  \sim (6b_W X/N)^k .                                \tag{2}
$$
The order of limits in these equations holds $N$ and the shifts fixed.

## The circle on the original component

Put $G=\mathrm{PSL}_2(\mathbf R)$ and let $\Gamma$ uniformize the chosen connected component. Choose its lift of the CM point as the origin, and put
$$
        f_W(\Gamma g)=(g^*dJ_W)_0(\partial/\partial w),\qquad
        b_W=\int_{\Gamma\backslash G}|f_W|^2\,dg ,
$$
where Haar measure has total mass one. The function is bounded and continuous, also for a cuspidal holomorphic differential at noncompact level. It has Haar mean zero since it has nontrivial weight under $K_0=\mathrm{SO}(2)$. It is nonzero on this component by the [progression theorem for the genuine angle](2026-12-10-the-nonzero-angular-differentials-in-every-progression-and-fixed-clean-conjugates-of-the-inert-companion.md) and the first reference differential.

Write $k_\theta w=e^{i\theta}w$ and $a_r w=(w+r)/(1+rw)$ for $0<r<1$. Then
$$
  f_W(\Gamma k_\theta a_r)=(1-r^2)\sum_{m\ge1}
                           mJ_{W,m}r^{m-1}e^{im\theta}.
$$
Let $S=k_{2\pi/N}$ and $t=N/6$. The diagonal $G$-orbit through $(\Gamma S^j)_{0\le j<t}$ is dense in $(\Gamma\backslash G)^t$. Indeed the rational-commensurator calculation at this CM point in the progression theorem gives $S^{j-i}\notin{\rm Comm}(\Gamma)$ for unequal indices in that range. The diagonal subdirect-product and lattice argument there applies on this same component.

As $r\uparrow1$, the law of
$$
     \big(\theta,\,(\Gamma S^j k_\theta a_r)_{0\le j<t}\big)
$$
for uniform $\theta$ tends to the product of uniform circle measure and Haar probability on the full product quotient. For the unweighted circle this is [Shah, Corollary 1.2](https://arxiv.org/pdf/math/0002184#page=4), applied after inversion with the simple diagonal $G$, its connected maximal compact symmetric subgroup and the escaping geodesic. The compact orbit is closed; the density hypothesis is exactly the diagonal density just proved, since the geodesic escapes modulo the compact and $G$ is simple. For the additional circle coordinate the same proof applies to uniform measure restricted to each sufficiently small arc: this is the measure on the set $\Psi$ in the proof of that corollary, equations (12)–(13) and Claim 6.3. Subdivision proves convergence on every arc, and approximation by step functions gives any continuous weight of $\theta$. This justifies keeping the Fourier phase in the shifted comparison. [Arc version in the proof](https://arxiv.org/pdf/math/0002184#page=15).

## Shifted Fourier coefficients

Projection of the displayed angular Fourier series to $m\equiv c\bmod N$ uses the $N$ rotations. If $c\equiv1\bmod6$, the six rotations in each class modulo $t$ contribute identically, using the actual order-two action of $\delta$ as well as the unit rotations. Hence the projected function is
$$
             B_c(\theta,r)=t^{-1}\sum_{j<t}
                  e^{-2\pi i cj/N} f_W(\Gamma S^j k_\theta a_r).
$$
For distinct limiting coordinates the Haar integral of $f_W\overline{f_W}$ factors and is zero. On one coordinate it equals $b_W$. For finitely many distinct shifts $v_j$, take the squared norm on the circle of $\sum_j z_j e^{-iv_j\theta} B_{a+v_j}(\theta,r)$, with arbitrary complex $z_j$. In the limiting law the phase integral kills every off-diagonal shift, including shifts differing by a multiple of $N$. The limit is $b_W t^{-1}\sum_j|z_j|^2$. Multiplying any summand by $r^{-v_j}$ does not change its limit. Parseval now gives
$$
  (1-r^2)^2\sum_{m\equiv a(N)}
  \left|\sum_j z_j(m+v_j)J_{W,m+v_j}\right|^2 r^{2m-2}
                  \longrightarrow b_Wt^{-1}\sum_j|z_j|^2.
$$
The finitely many terms with $m\le0$ disappear in this normalization. Apply the Hardy–Littlewood–Karamata Tauberian theorem to this nonnegative series with $r^2=e^{-s}$. Its partial sum up to $X$ is asymptotic to $X^2 b_W\sum|z_j|^2/(2t)$ for a nonzero coefficient vector. Partial summation with $1/m$ gives leading term $X b_W\sum|z_j|^2/t$. For each fixed $v$, the one-shift bound in particular gives $\sum_{m\le X,\ m\equiv a(N)}m|J_{W,m+v}|^2=O_{v,N}(X)$. Thus the factors $(m+v_j)/m$ may now be replaced by one at cost $o(X)$, by splitting at a fixed large index and using Cauchy–Schwarz. Polarization gives (1). Cauchy–Binet on the matrix with rows $\sqrt m(J_{W,m+v_j})_j$ gives (2).

For the two curves independently, (1) implies that every fixed interval $[\lambda X,X]$, $0<\lambda<1$, eventually contains a member of the progression with $J_{R,m}\ne0$ and
$$
                     |J_{C,m}/J_{R,m}|^2\le 2b_C/b_R .
$$
Otherwise the two separate square means on that interval contradict each other. The bound is independent of $a,N,\lambda$; the threshold for $X$ may depend on them. Via the [real square comparison](2026-12-10-the-real-structure-on-the-two-heegner-differentials-and-their-single-place-katz-comparison.md), this bounds the physical Hermite ratio at those indices whenever its reference coefficient is nonzero, after converting the two complex disk normalizations by their fixed nonzero period factors. In fact $J_{R,m}\ne0$ guarantees both reference central factors are nonzero, hence also its physical coefficient. The target coefficient is permitted to vanish.

The sharp archimedean means above estimate the differentials and their translated determinants. Bounds for denominators of ratios of physical coefficients, or for the valuation of a specified coefficient at the prime varying with it, require additional arithmetic information.