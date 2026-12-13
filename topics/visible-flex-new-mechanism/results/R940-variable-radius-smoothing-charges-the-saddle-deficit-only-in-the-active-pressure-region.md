# Variable-radius smoothing charges the saddle deficit only in the active pressure region

**Proved.** Use the patch $P$, the scalar pressure equation, the measure $\lambda=\mu+|m|$ and $W=1+K$ of the [local deficit estimate](./R940-a-local-quadratic-bound-for-the-saddle-deficit-around-mutually-dominating-pressures.md), with reach scaled to one. Both position pressures dominate a fixed positive multiple of $\mu$ on $P$. We can remove the outer series in that estimate. The new bound makes no growth assumption even at very low mass sites.

For a fixed smooth radial kernel of total mass one, positive and nonincreasing in the interior of the unit ball and zero outside, let $K_t$ denote its rescaling to radius $t$. Take a nonnegative smooth spatial radius function $\eta$ of small supremum, supported over the patch, such that
$$
                 \|\nabla\eta\|_\infty+\|\eta D^2\eta\|_\infty\le c_0.
$$
Here $c_0>0$ is sufficiently small depending on the comparability of the two pressures and the kernel. We may use compact ambient support sufficiently close to the surface. Write $p(y)$ for the nearest site. Then
$$
 \int_{\{\eta>0\}}\int K_{\eta(x)}(y-x) W(p(y))\,dy\,d\mu(x)
                      \le C\int \eta^2\,d\lambda .                      \tag{1}
$$
Consequently, for any compact subset $E\subset P$ and all sufficiently small $\ell$ for which the relevant neighborhood remains in the patch,
$$
      \int_E \ell^{-2}\!\int_{S\cap B_\ell(x)} W\,dA\,d\mu(x)
          \ \le\ C\ell^2\lambda\{x:\operatorname{dist}(x,E)<C\ell\}.     \tag{2}
$$
All constants can be fixed independently of $E,\ell$. One uses a radius equal to $8\ell$ on $E$ with support in the indicated neighborhood, then integrates over normal fibers up to height $\ell$. Such a radius is obtained by smoothing the indicator of the $2L\ell$ neighborhood by a probability kernel of radius $L\ell$, and multiplying by $8\ell$, for fixed sufficiently large $L$.

## The scale derivative has no singular kernel

With signed distance $d$ set $q(x,t)=(K_t*d)(x)$ for small positive $t$. For $x\in S$ put
$$
                 Z(x,t)=\int K_t(y-x)W(p(y))\,dy .
$$
Then, for every unit tangent $w$,
$$
  t^{-1}|\partial_t q|+|\partial_{tt}q|+|\partial_w\partial_t q|
                     \le C\big(Z(x,t)+t^2\big).                       \tag{3}
$$
Indeed the kernel of $\partial_t q$ acting on $\Delta d$ is
$$
      H_t(z)=t^{-2}\int_{|z|/t}^1 s K_1(s)\,ds
       \quad(|z|\le t),\qquad H_t=0\quad (|z|>t).
$$
We use $K_1(s)$ for the radial value. This follows directly from $\nabla H_t(z)=-(z/t)K_t(z)$, hence $\Delta H_t=\partial_t K_t$. Monotonicity implies
$$
              t^{-1}|H_t|+|\nabla H_t|+|\partial_t H_t|\le C K_t .
$$
On $B_t(x)$, by the parallel curvature identity of the localized estimate,
$$
       \left|\Delta d(y)+2N(x)\cdot(y-x)\right|
                       \le C\big(W(p(y))+t^2\big) .
$$
The linear term integrates to zero for both radial kernels and the tangent derivative of $H_t$ by symmetry. This proves (3). Only derivatives with respect to the smoothing scale are being estimated here.

## Absorption at the same scale

Use first a positive scale at a site and evaluate all derivatives in $x$ of $q$ keeping its second argument fixed. By the parallel eigenvalue bound as in (6) of the [area comparison](./R940-opposite-focal-pressures-have-no-common-area-part-on-a-C11-limit-surface.md),
$$
  D_N q(x,t)+sD^2_{ww}q(x,t)+C t^2
       \ge c\int K_t(y-x)\big(1+\min_i (s k_i(p(y)))\big)\,dy .        \tag{4}
$$
Here $k_i$ are the eigenvalues of $D_SN$, $s=\pm1$ and $w$ can be any unit tangent. In particular after summing with conditional pressure weights the right side dominates a fixed positive multiple of $Z(x,t)$ at $\mu$-almost every site of $P$.

Now apply $D_N+sD^2_{ww}$ to $f(x)=q(x,\eta(x))$ where $\eta>0$. The additional terms are
$$
       \eta_N q_t+s(2\eta_w q_{wt}+\eta_w^2 q_{tt}+\eta_{ww} q_t).
$$
By (3) their absolute value is at most $C c_0 (Z+\eta^2)$. Choose $c_0$ small to absorb the $Z$ term in (4). Also $|f|\le C\eta^2$ on $S$ by the Lipschitz gradient of $d$.

For rigor when the radius vanishes, use $\eta+\epsilon$ for fixed $\epsilon>0$, and a fixed smooth cutoff identically one near the surface sites in the support of $\eta$, supported over a compact subset of $P$. These tests are smooth for small $\epsilon$. On the support of derivatives of the cutoff, $\eta$ is identically zero in a neighborhood of the relevant sites, so terms involving cutoff derivatives are $o(1)$ uniformly by $q(x,\epsilon)=O(\epsilon^2)$ and $D_w q(x,\epsilon)=O(\epsilon)$ on $S$. The bound for $(\eta+\epsilon)D^2\eta$ only increases by $o(1)$ for each fixed radius function. Take the cutoff nonnegative and bounded by one. Substituting the resulting tests in the scalar pressure equation (2) of the localized estimate and letting $\epsilon\downarrow0$, Fatou's lemma gives (1). Constants in (1) are independent of the auxiliary cutoff since all terms involving its derivatives disappear.

## Limiting ball form

For example, in the notation of the [pressure magnification](./R940-a-pressure-magnification-has-at-most-one-line-of-each-characteristic-direction.md), when $\lambda/m_j$ in the same rescaling has local weak limit $\lambda_*$, the limit inequality is
$$
          \nu(B_t(y))\,\sigma(B_t(y))
                 \le C t^4\lambda_*(\overline B_{C t}(y)).            \tag{5}
$$
Use $E$ the closed ball of radius $tr_j$ on the surface at the indicated site in rescaled coordinates and $\ell=2tr_j$. Pass to open balls on the left and a closed ball on the right. This version also applies on compact subregions in which the three rescaled measures have local limits under any common positive normalization of the two pressure measures, keeping the fourth power normalization for $W\,dA$. It does not require any estimate of masses outside those subregions.
