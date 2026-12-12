# The three-quarter cubic conductor window over every actual Cartan field

**Theorem (proved).** Let $E/\mathbf Q$ be non-CM with an actual nonsplit-normalizer prime $p>37$, $K$ its quadratic field, and
$$
            J=j(E)\in\mathbf Q^\times\cap
               (\mathbf Q_3^{\times3}\setminus\mathbf Q^{\times3}),
      \qquad f=\prod_{\ell\ne3,p,\ 3\nmid v_\ell(J)}\ell .
$$
For each $\epsilon>0$ and all sufficiently large $p$,
$$
                 f\le p^{3/4-\epsilon}\quad\Longrightarrow\quad
                                  J\in\mathbf Z .                  \tag{1}
$$
In particular every such rational point satisfies
$$
          f\,|\operatorname{disc}K|^{3/4}
                           \gg_\epsilon p^{3/4-\epsilon},          \tag{2}
$$
and in the range of (1) the right hand side of (2) can be increased to $p^{1-\epsilon}$. There is no restriction on $p\bmod3$ or the unit character at $p$ of the original cubic Kummer field. The conclusion applies also when the corresponding three-partition point cannot be oriented over that field.

## The single parity available over the actual field

Put $M=\mathbf Q(\sqrt{-3})$, and let $\theta$ be the character of $M(\sqrt[3]J)/M$ in [R2057, Part II](R2057-integrality-windows-for-the-original-cubic-conductor-and-relative-exclusion.md). It is nontrivial, trivial at $3$, and its ring class conductor stripped of $3p$ is the given $f$. Use only the even principal types $\alpha$ on $\mathbf F_p^\times$, omitting $\alpha^2=1$ and $\alpha^3=1$. The latter omission in particular keeps the split local test away from the exceptional endpoint characters. We need no vanishing on odd types. This is the distinction from the two-parity argument in [R2071](R2071-all-prime-integrality-and-exclusion-in-the-eisenstein-cubic-conductor-window.md).

For $f\le p^{1-\delta}$ with $\delta>0$ fixed, at most
$$
                         p^{o(1)}(1+f^2/p)                          \tag{3}
$$
of these even types can fail to supply a system with vanishing Mordell–Weil component for the two nontrivial characters over $M$. Here and below we may assume $f>1$ for the pole argument, since bounded $f$ is covered by R2057. To detail the uniformity, take the unamplified toric column of [R2070, §§5, 7–8](R2070-nearly-linear-original-cubic-conductor-window-and-full-rational-height.md), so $r=s=1$. It is measured on the torus of $M$, independently of $K$. Same-axis contributions to the normalized squared norm give a constant bounded below on the indicated parity by the calculation of R2057 Part III, since $12f^2<p^2$. For distinct axes, the group algebra element of R2070 §8 still uses one common projector $e_\upsilon$, with the actual character $\upsilon$ of the torus modulo scalars. That torus has size $p+1$ or $p-1$ according to the splitting of $p$ in $M$. Its distinct conjugates have intersection of size at most two in the projective group. The split case has the same integral trace count by R2070 §7. Thus with $h_f=|\operatorname{Pic}(\mathcal O_f)|$, the squared group algebra norm is
$$
           \ll p^{-2+o(1)}(h_f^2+h_f^4/p).
$$
On summing the squared matrix coefficients over all these even principal types, finite group Plancherel costs at most $2|\operatorname{PGL}_2(\mathbf F_p)|/(p+1)$. Normalizing by $h_f^2$ therefore bounds the sum of squared deviations by (3). Each zero toric column costs a positive constant. The passage from a nonzero column to the required rank-zero component, including the possible CM coincidence in the split case, is R2057 Part II. This argument takes place before any choice of a cusp.

## The physical cusp

Suppose $J$ has a pole $q$. We have $q>p+1>f$ and $3p\mid v_q(J)$ by R2057, so we can use its single unramified Tate marking for every even type. At this marking and one fixed residue embedding put
$$
             F(v)=\sum_{x^2=d+v}\psi(x),\qquad d\text{ nonsquare}.
$$
The nonsplit physical torus is the original one for $E[p]$, regardless of the split or nonsplit torus used to measure the period. The actual logarithm argument of R2057 Part II forces the Mellin coefficient of $F$ to vanish at each successful even type. Thus (3), plus a bounded number of omitted types, bounds the support of $F(v)+F(-v)$ on the multiplicative group.

For clarity this last support has size $\gg\sqrt p$ even though only **one** parity is involved. The additive Fourier transform of $F$ at $y\ne0$ is a fixed nonzero quadratic Gauss factor times
$$
                         \eta(y)\psi(-dy-1/(4y)),
$$
where $\eta$ is quadratic, using the positive sign convention for the transform. Since $F(0)=0$, dilation equivariance up to inversion and nonvanishing of all the multiplicative Gauss factors (including the trivial sum $-1$) preserve the support size on restricting the transform to $y\ne0$. Adding the reflection and removing the quadratic factor gives the function of the [square-root support theorem](R2119-a-square-root-of-cusp-support-in-every-residual-characteristic-and-two-uniform-conductor-bounds.md) with sign $\eta(-1)$. In fact the product set of the surviving even characters has size $\gg p$ by that theorem. A pole in the near-linear window would therefore require this same large product set inside the failing and omitted characters. For $f\le p^{3/4-\epsilon}$ even their total number is $o(\sqrt p)$, a contradiction.

This proves (1). For integral $J$, R2070 (B) proves the stronger product bound with exponent $1-\epsilon$. Outside (1) the lower bound (2) is immediate from $f$ itself. This proves the claims for the original rational point, with the same field and character throughout.
