# The three-quarter integrality and near-linear conductor windows at the actual wild switch

**Theorem (proved).** Keep the hypotheses and notation of [the first wild height bound](R2119-height-and-quadratic-discriminants-in-the-wild-binary-switch.md), except that the restriction on $C$ is replaced by $C\le p^{1-\delta_0}$, for any fixed $\delta_0>0$. Thus $J$ is not a local cube at three, $3\nmid v_2(J)$, the binary sign $\delta$ is unramified at two, and the auxiliary quadratic character is $x=\delta\varepsilon_K$. Then, for every $\epsilon>0$,
$$
 \log^+|J|\ll_{\epsilon,\delta_0} p^{4/3+\epsilon} C^{2/3},\qquad
 \log\operatorname{den}(J)\ll_{\epsilon,\delta_0}
             p^\epsilon\big(p^{4/3}C^{2/3}+p^{5/3}C^{-2/3}\big).     \tag{1}
$$
In particular the full rational height has a fixed power saving below $p^2$. If $C\le p^{3/4-\delta_0}$ then $J$ is integral. More generally integrality holds throughout $C\le p^{1-\delta_0}$ on the density-one set $2^{\omega(p-1)}\le(\log p)/10$.

Consequently in the whole near-linear window $p$ has actual depth one and is the sole largest exceptional prime. In the integral portion the two discriminant conclusions of [the first wild height bound](R2119-height-and-quadratic-discriminants-in-the-wild-binary-switch.md) apply, including $D_K\gg p^{16/3+c}$ for some absolute $c>0$. This is a mixed-conductor statement with no upper bound on $D_K$ or on the binary discriminant.

## 1. Ranks and poles

Use $F=\mathbf Q(\sqrt{-3})$ and $\theta=\eta_J(x\circ N)$ of [the binary switch](R2119-the-binary-sign-switch-for-the-wild-ternary-moment-over-varying-cartan-fields.md). We have $p\equiv2\bmod3$, and its ring class conductor is $2\cdot 3^a p^b C$ with $a=1$ or $2$ and $b=0$ or $1$. At two the character on units is the nontrivial residue cubic. At three the rational quadratic twist is unramified upon restriction, while the nontrivial Kummer character on the local quadratic field is ramified and trivial on rational units. It is trivial on $1+9\mathcal O_{F,3}$ by the local logarithm and cubing on $1+3\mathcal O_{F,3}$. Outside six the tame cubic and quadratic characters cannot cancel and a rational quadratic at an unramified quadratic or split algebra is detected on unit norms. Thus the stated conductor uses exactly the support in the theorem, and the character is anticyclotomic and trivial on rational idèles.

Use [the wild Hurwitz moment](R2119-the-wild-ternary-hurwitz-moment-with-every-small-local-p-angle.md) with $j=1$. The nonvanishing systems of principal order greater than six are non-CM by the argument in [the binary switch](R2119-the-binary-sign-switch-for-the-wild-ternary-moment-over-varying-cartan-fields.md). The same rank-zero implication applies since the primitive local factors and Artin representation have not changed. For clarity, it is $L(g/F,\theta,1)=L(g\otimes\rho',1)$ by induction. The argument uses no analytic bound on $C$ once that nonvanishing has been supplied. For the actual complex cusp choose the order-$(p-1)$ parameter with first-frequency overlap $\gg1/p$ as in [the first wild height bound](R2119-height-and-quadratic-discriminants-in-the-wild-binary-switch.md). The rank count $t\gg p^{-\epsilon}(p/C)^{2/3}$ at this exact parameter and [the bounded Artin correspondence](R2119-short-correspondences-for-a-bounded-artin-component-and-the-original-ternary-height.md) give (1) for the archimedean part.

If $\ell$ is a pole, $\ell\ge2p-1>C$, hence $6p\mid-v_\ell(J)$ by [the binary switch](R2119-the-binary-sign-switch-for-the-wild-ternary-moment-over-varying-cartan-fields.md). At the actual cusp apply the projection of that proof for all odd principal characters of order greater than six giving a nonzero toric period. The first Fourier sum must vanish modulo $\ell$ at every such parameter. In the notation of [the formal pole argument](R2119-integrality-from-the-actual-ternary-artin-quotient.md) the multiplicative spectrum of $F(u)-F(-u)$ is confined to at most
$$
                      p^{o(1)}(1+C^2/p)                         \tag{2}
$$
labels by [the wild Hurwitz moment](R2119-the-wild-ternary-hurwitz-moment-with-every-small-local-p-angle.md), allowing the omitted bounded orders. Here the function called $F(u)$ denotes the cusp sum, unrelated to the field $F$. Its odd support has size $\gg\sqrt p$ by [the residual support theorem](R2119-a-square-root-of-cusp-support-in-every-residual-characteristic-and-two-uniform-conductor-bounds.md), applying the additive Fourier transformation in [the locally cubic application](R2119-the-three-quarter-cubic-conductor-window-over-every-actual-cartan-field.md) with a difference in place of the sum (the sign in that transform is reversed). This contradicts (2) throughout the three-quarter range. On the stated density-one set [the exact-order test](R2119-maximal-order-at-every-residual-cusp-and-a-density-one-nearly-cubic-conductor-window.md) supplies a surviving primitive character; [the wild Hurwitz moment](R2119-the-wild-ternary-hurwitz-moment-with-every-small-local-p-angle.md) gives nonvanishing at every such character throughout the larger window. This proves the integrality claims.

## 2. The finite part with the binary sign retained

We give the details making the norm argument of [R2070 §6](R2070-nearly-linear-original-cubic-conductor-window-and-full-rational-height.md) work here. It suffices to assume $C>\sqrt p$, since the smaller range is already integral by §1. With $\gamma>0$ sufficiently small in terms of $\epsilon,\delta_0$, set
$$
                R=p^{-\gamma}(p/C)^{2/3}<p,\qquad m=p-1.
$$
Fix a primitive label $\alpha$. In the type of [the wild Hurwitz moment](R2119-the-wild-ternary-hurwitz-moment-with-every-small-local-p-angle.md) let $\mathcal G_\alpha$ be all the complex systems whose simple factor has zero Mordell–Weil component at $\rho'$ in the sense of [the bounded Artin correspondence](R2119-short-correspondences-for-a-bounded-artin-component-and-the-original-ternary-height.md). These include every nonzero period system for this label. The rows $v_n=(a_n(g))_{g\in\mathcal G_\alpha}$ at $n\le R$, $n\equiv5\bmod6$ have rank at least $k\gg R/\log p$. Indeed all the inert odd primes in the independent subfamily of [the Hurwitz moment, §3](R2119-the-wild-ternary-hurwitz-moment-with-every-small-local-p-angle.md) are in this progression. The corresponding translated toric sums lie in the marked Fourier component of the initial period acted on by $T_r$, up to nonzero scalars. On each newform system the action is scalar $a_r(g)$, so row rank is at least column rank there. The same holds at every primitive label by conjugation of that period calculation.

Take the first $k$ independent rows in increasing order from this progression, indexed by $n_1,\ldots,n_k$. The good systems commute with coefficient conjugation since their defining property is on rational simple factors. The indices therefore work at all primitive labels. With $L=\mathbf Q(\zeta_m+\zeta_m^{-1})$, the successive Gram determinants $\Delta_j$ of these real rows are nonzero algebraic integers of $L$; each entry is invariant under automorphisms fixing the unordered principal pair. There are $O(p)$ systems by the cellular bound in [the bounded Artin correspondence](R2119-short-correspondences-for-a-bounded-artin-component-and-the-original-ternary-height.md) and its proof reference. Deligne's estimate and Hadamard give $|\Delta_j^\sigma|\le\exp(O(R\log p))$. The integral linear combination of forms with coefficient vector
$$
    d_j=\Delta_{j-1}v_{n_j}
           -\sum_{u,v<j}\langle v_{n_j},v_{n_u}\rangle
                        \operatorname{adj}(G_{j-1})_{uv}v_{n_v}
$$
has coefficients zero at every earlier index in the progression and coefficient $\Delta_j$ at $n_j$. Here $G_{j-1}$ is the preceding Gram matrix and $\Delta_0=1$.

At each pole $\ell$ set $s_\ell=-v_\ell(J)/(6p)\ge1$. Use the full projective marking and the averaged Abel images of [the binary switch](R2119-the-binary-sign-switch-for-the-wild-ternary-moment-over-varying-cartan-fields.md). Select the ternary unipotent line for the progression $n\equiv2\bmod3$ inside the entire ternary constituent. The binary sign forces $n$ odd. Thus the only visible frequencies are $5\bmod6$. At $p$ use the outer-sign line of the nonsplit normalizer. At frequencies $n\le R$ the change from the full split-diagonal pullback to this line multiplies the coefficient by a factor independent of $g$, equal up to an $\ell$-unit to
$$
                 S_\alpha(a_\ell n)
                     =\sum_{z\in\mathbf F_p}\alpha^{-1}(z^2-d_*)\,
                                   \zeta_p^{a_\ell n z}
$$
for one fixed nonsquare $d_*$ and some nonzero $a_\ell$ independent of $n$. Indeed the homogeneous section is $\alpha^{-1}$ of the norm and conjugation acts by the outer sign since $\alpha$ is odd. Centering and scaling the norm form changes the frequency by $a_\ell$ and contributes only roots of unity. In the split-diagonal vector the corresponding finite unipotent coefficient is a classical Gauss sum times a unit, hence an $\ell$-unit. These are precisely the local ratios of R2070 §6 with trivial torus weight. The ternary diagonal vector has unit components in the two nonzero frequencies after normalization and the binary sign is one-dimensional. The transformation can be made by integral group algebra over the local integers: all group orders are $\ell$-units, and in the regular principal series one can take the matrix unit sending the split-diagonal section to the norm section using character orthogonality and its squared norm $p-1$. The whole expansion is integral by the full-level argument in [the formal pole argument](R2119-integrality-from-the-actual-ternary-artin-quotient.md). Projection to the ternary line is permitted because rank zero holds on the whole standard type.

Consequently the zero formal integral for the combination with coefficients $d_j$ has leading candidate at $n_j$ with coefficient $\Delta_j S_\alpha(a_\ell n_j)$ up to an $\ell$-unit. All later integrated terms have valuation at least $(n_j+1)s_\ell$: below $\ell$ their denominators are units, and for $n\ge\ell$ one has $n-v_\ell(n)\ge\ell-1>R+1$. Thus for every primitive label,
$$
            v_\ell(\Delta_j)+v_\ell(S_\alpha(a_\ell n_j))\ge s_\ell .
$$
The algebraic integer $S_\alpha(1)$ is nonzero by irreducibility of $\Phi_p$ over $\mathbf Q(\zeta_m)$ and nonconstancy of its coefficients. Its conjugates have absolute value at most $p$. At each $\ell$ the $\varphi(m) k$ embedding labels for these sums are distinct in $\mathbf Q(\zeta_m,\zeta_p)$, by the independence of the two roots and $n_j<p$. The determinants use only $L$, with each embedding repeated twice per $j$. Thus summing over poles costs at most the full absolute norms:
$$
      \varphi(m) k\sum_{\ell}s_\ell\log\ell
            \ll p\varphi(m)\log p+k\varphi(m)R\log p .
$$
Here each embedding is evaluated at a single fixed extension of the valuation at its prime. Summing all embeddings counts residue degrees in the norm, so distinct poles do not multiply the right hand side. Multiplication by $6p/(\varphi(m)k)$ gives the finite part of (1), since $R^2\le p$ and $\gamma$ can be arbitrarily small.

The depth assertions follow as in [the first wild height bound](R2119-height-and-quadratic-discriminants-in-the-wild-binary-switch.md) from the full height bound, using $\epsilon<2\delta_0/3$. In the integral case the height is $o(p^2)$, so the same class-number and enhanced-product argument there proves the two discriminant conclusions.
