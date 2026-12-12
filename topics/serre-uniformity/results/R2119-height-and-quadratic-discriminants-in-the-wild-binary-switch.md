# Height and both quadratic discriminants in the wild binary switch

**Theorem (proved).** Suppose a non-CM $E/\mathbf Q$ has a sufficiently large nonsurjective prime $p$. Write $\delta$ for the binary sign, $K$ for the actual Cartan field at $p$, and $D_K,D_2$ for the absolute discriminants of $K$ and the field of $\delta$. Assume
$$
       J=j(E)\notin\mathbf Q_3^{\times3},\quad
       3\nmid v_2(J),\quad \delta_2\text{ unramified}.
$$
Let $x=\delta\varepsilon_K$ and set
$$
    C=\prod_{\substack{q\nmid6p\\3\nmid v_q(J)\ {\rm or}\ x\ {\rm ramified\ at}\ q}}q .
$$
For any fixed $\eta>0$, if $C\le p^{1/2-\eta}$, then $J$ is integral and
$$
  1+h(J)+\prod_{s>37\ {\rm nonsurjective}}s^{h_s}
       \ll_\epsilon p^{7/4+\epsilon} C^{1/2}.
$$
Here $h_s$ is the maximum attained normalizer depth. In particular $p$ has depth one, no larger prime is exceptional, and the product of the other attained large powers is $\ll_\epsilon p^{3/4+\epsilon}\sqrt C$. For some absolute $c>0$ one also has
$$
        D_2=D_K\,\operatorname{cond}(x),\qquad
        D_K\gg p^{16/3+c}.
$$

**Proof.** By [the binary sign switch](R2119-the-binary-sign-switch-for-the-wild-ternary-moment-over-varying-cartan-fields.md), $J$ is integral, $p$ is inert in $\mathbf Q(\sqrt{-3})$ and $K$ is unramified at two. The odd ramification of $K$ is contained in that of $\delta$ by [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). Thus every shared odd prime cancels on passing to $x$, and all the quadratic characters at issue are unramified at two. This proves the conductor equality, including a possible factor at $p$ on the right from $x$.

Use the level $6p$ marking with $H=S_3\times S_4\times N_p$. Use the central projector for the tensor of binary sign, ternary standard through $S_4/V_4$, and the outer sign of $N_p$. The left ideal restricted to the actual image consists of the Artin constituent $\rho\otimes x$ with multiplicity. The first-frequency projector has trace one against the entire ternary type and against the binary sign, and by [R1947 §1](R1947-short-integral-hecke-operators-and-near-linear-original-height.md) one can take a principal character of order $p-1$ with trace $\gg1/p$ against the outer sign at the actual complex cusp. At this very character [the inert Hecke rank theorem](R2119-full-rank-on-inert-hecke-rows-for-each-actual-cubic-rankin-type.md) supplies
$$
              t\gg_{\eta,\epsilon} p^{1/4-\epsilon}C^{-1/2}
$$
distinct non-CM systems. The argument of the switch gives the Mordell–Weil vanishing on this constituent. Its splitting degree is at most twelve, so [the bounded Artin height theorem](R2119-short-correspondences-for-a-bounded-artin-component-and-the-original-ternary-height.md) yields the asserted height after rescaling $\epsilon$. For the product use [R1838](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) applied to the same original curve. For the displayed product $P$ that estimate has an extra degree $d\le 2^{\omega(P)}$ and gives $P\ll d(1+h(J)+\log d)$. Thus $P^{1-\gamma}\ll_\gamma 1+h(J)$ for every fixed $\gamma>0$. Since $C\le\sqrt p$, decreasing $\epsilon$ first and taking $\gamma$ sufficiently small absorbs this loss in the displayed $p^\epsilon$. In particular taking $\epsilon<\eta/2$ excludes a second power at $p$ or another exceptional prime larger than $p$.

If the class number of $K$ were one, [R2065 (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) and the class number one theorem would give $1+h(J)\gg p^2$, impossible with the same choice of $\epsilon$. Thus [the enhanced product bound](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md) applies. Integrality gives enhanced factor $p^2$, so $p^2\ll D_K^{3/8-c_0}$ for an absolute $c_0>0$. This gives the claimed strict exponent. This argument allows the full odd ramification of a very large $K$ to cancel from $x$; it does not bound $D_K$ from above.
