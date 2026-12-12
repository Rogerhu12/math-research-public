# The trace-third descent is the rotation norm of the three raw cubic radicals

Use [the fixed-curve obstruction](R2119-a-fixed-genus-fifteen-obstruction-to-cubic-radicals-over-the-actual-label-fields.md), with $L=F_0 F_2$ and notation of [the fixed minus descent](R2119-one-fixed-cubic-extension-in-all-the-rational-minus-companions.md). Thus $L/F_0$ is cyclic cubic and each $w_i$ is non-cubic over $L$ for large $p$. Write $[\,]$ for classes modulo cubes, in the indicated field.

**Proposition (proved).** With $A=\sum_i r_i$, $C_0=\sum_i r_i^{-1}$ as in [the companion theorem](R2119-two-independent-mordell-points-and-a-rational-third-from-the-three-odd-marks.md), one has
$$
 \prod_i w_i=\omega\frac{A-\omega^2 C_0}{A-\omega C_0},\qquad
   [y(Q_0)+t]=\left[\omega^2\frac{A-\omega C_0}{A-\omega^2 C_0}\right],
 \quad t=96\sqrt{-3}(A^3-C_0^3),\quad \sqrt{-3}=1+2\omega .
$$
Indeed $\prod_i(r_i-\omega)=\omega^2(A-\omega^2C_0)$ by $\prod r_i=1$. For the second identity use $y(Q_0)=-288(A+C_0)(A^2+AC_0+C_0^2)$ and
$$
          y(Q_0)+t=-192(1-\omega)(A-\omega C_0)(A-\omega^2 C_0)^2.
$$
Here $-192(1-\omega)=64\omega^2(1-\omega)^3$. All factors used are nonzero because the discriminant and $A^3-C_0^3$ are nonzero.

Thus the trace-third cubic descent class over $F_0$ is the inverse of the norm of $w_i$ from $L/F_0$. The nontrivial minus class of the fixed minus descent theorem cuts out this last cyclic cubic extension. If the trace-third class is nonzero in $F_0^\times/F_0^{\times3}$, it stays nonzero in $L^\times/L^{\times3}$: the Kummer kernel is the line of the minus class, with Galois character $\eta\delta$, whereas the rational trace-third class transforms by $\eta\varepsilon\delta$ (changing $t$ to $-t$ inverts the class). These characters differ since $\varepsilon$ is nontrivial. Nonzero norm in the latter space then forces the three $w_i$ classes independent there, since the norm operator is $(\sigma-1)^2$ in $\mathbf F_3[C_3]$ for a generator $\sigma$. In this case the field obtained from $L$ by adjoining the three cube roots has group $C_3\wr C_3$ over $F_0$: the three independent radicals can be cycled with order three. If the trace-third class is zero, the argument above still gives a nontrivial extension over $L$ of degree at least three. In either case all $w_i$ reduce to $-1$ at every true pole by [the pole calculation](R2119-first-odd-gluing-term-at-every-true-pole-over-the-actual-cartan-field.md), so the extension over $L$ splits there by Hensel's lemma.

For clarity the norm statement also gives the intermediate cases without ambiguity. Write $U$ for the span of the three classes over $\mathbf F_3$ in $L^\times/L^{\times3}$. As a cyclic module it is a quotient of $\mathbf F_3[t]/(t^3)$, $t=\sigma-1$, and it is nonzero. In the zero-norm case it has dimension one if the three classes coincide and two otherwise. In dimension one the cyclic cubic radical extension over $L$ can have nontrivial descent data even though its norm class is zero. In dimension three the presentation by adjoining independent radicals has no further relations, so sending each chosen radical to the next, and acting on $L$ by $\sigma$, defines the asserted order-three automorphism. The norm identity alone does not force dimension three.
