# A bounded or eventually full-slope law for one specified rational strict class in the actual twisted Tate–Shafarevich groups

Keep the primitive strict rational line $R=R_p^*$ from the two fixed rational points of $A=E_{225}$. We use $R$ also for its Kummer class in $H^1(K,T_A)$, where $T_A=T_{\bar\pi}A$. It is primitive, including after restriction to $K^{\rm ab}$. In the [genus-two isogeny Selmer calculation](2026-12-13-transverse-local-kummer-conditions-on-the-two-actual-congruent-elliptic-curves-and-the-full-strict-and-relaxed-isogeny-selmer-groups-of-their-genus-two-jacobian.md), at $N=p^b$ let $p^{e_b}$ be the exact order of the image of this rational class in the **usual** $\Sha(A^\epsilon/L_0)[N]$. The quadratic graph twist and $L_0$ there depend on $b$. Multiplication of the class by a scalar unit, including the opposite component of $\pi^b$, does not change $e_b$.

Let $m$ be a $\Lambda=\mathbf Z_p[[s-1]]$-basis of the integral norm-compatible global point module $\mathcal M$ of the true inverse tame holomorphic coefficient $\Phi$. Let $Z_m$ be its specialization at $s=\gamma=1+p$ in the same $H^1(K,T_A)$. It is nonzero, is strict at both study places, and spans a line independent of the choice of basis. Then for each fixed eligible $p$ precisely the following alternatives hold:
$$
 \begin{array}{ll}
 R\in\mathbf Q_p Z_m: & e_b\ \text{is bounded for all }b,\\
 R\notin\mathbf Q_p Z_m: & e_b=b-d_p\ \text{for all sufficiently large }b,
                                      \quad d_p\text{ a fixed nonnegative integer}.
 \end{array}                                                            \tag{1}
$$
In particular any unbounded sequence of deficits $b-e_b$ forces the full global norm-compatible generator to specialize on the actual rational Mordell–Weil line. In the second case the original usual primary over $\mathbf Q$ is infinite, and the orders of these specified classes grow at the fastest possible slope at all sufficiently deep levels. The second conclusion alone does not decide which line occurs at infinitely many study primes.

## The tame projection and the norm row

At wild layer $K_{b-1}$ of degree $n=p^{b-1}$, the representations $T_A$ and $T_\Phi$ agree modulo $p^b$, with the actions over the base differing by the wild character $\kappa(s)=\gamma$. Write $M_b$ for the global completed point lattice of $\Phi$ at this layer. Let $x_b$ be the restriction of $R\bmod p^b$ at $K_{b-1}$, in the identified coefficient. Its finite-level $\Sha$ order is precisely $p^{e_b}$: in other words, $e_b$ is the least $e$ such that $p^e x_b$ lies in the image of $M_b/p^bM_b$. Here is the descent check for the genuinely quadratic twist. Over the full graph field $L$, its points identify with the $\sigma_{-1}$-odd points of $A$ when descended to $L_0$. The connected coefficient of the twist over $L_0$ is the connected coefficient of $A$ times the sign of $L/L_0$. This sign is also the inverse Teichmüller character of the ratio there. Thus the connected coefficient of $B=A^\epsilon$ over $L_0$ is the restriction of $\Phi$; the exchanged rational class is $x_b$ up to an invertible scalar in the matching line. From $K_{b-1}$ to $L$ the remaining degree is $p-1$. Restriction detects finite cohomology classes there, and projecting any point lift onto the specified inverse tame coefficient by the integral tame idempotent gives a lift in $M_b$. Conversely such a lift gives a point class of $B$ over $L_0$ by the same odd projector. The opposite CM component is removed integrally on the completed point groups. This proves the equality of orders.

Put $R_b=\mathbf Z_p[\langle s\rangle]/(s^n-1)$, meaning the group ring of the cyclic group of order $n$, and let $m_b$ be the image of $m$. The actual [global index factorization](2026-12-13-exact-separation-of-the-global-heegner-index-and-localization-including-the-entire-finite-capitulation-correction.md) gives a constant $c$ depending only on $p$ such that for every $b$
$$
                p^cM_b\subset R_bm_b\subset M_b,\qquad R_bm_b\simeq R_b.
                                                                         \tag{2}
$$
Indeed $M_b$ has coordinate $g_bJ_b^\#$ with $m_b$ corresponding to $g_b$ up to a unit, $g_b$ a non-zero-divisor and $\Lambda/J$ finite. Take $p^c\in J$. The [integral Shapiro specialization](2026-12-13-the-characteristic-zero-strict-class-on-the-original-curve-and-an-inert-finite-field-criterion-for-finiteness-of-the-entire-usual-primary.md) applies to **every** $m\in\mathcal M$, giving
$$
 \operatorname{res}_{K_{b-1}}(Z_m\bmod p^b)=D_bm_b,\qquad
 D_b=\sum_{i=0}^{n-1}\gamma^{-i}s^i\bmod p^b .
$$
It also gives injectivity on specialization $\mathcal M/(s-\gamma)\mathcal M$ and on the restriction of base cohomology modulo $p^b$. Strictness of $Z_m$ follows from the vanishing at $s=\gamma$ of localization of the entire trace-compatible lattice and the opposite zero local condition.

## Bounding the loss by one exterior product

Take $y_b\in M_b$ representing $p^{e_b}x_b\bmod p^b$. The twisted $s$-action on $x_b$ is $\gamma$, so $(s-\gamma)y_b\in p^bM_b$ by the Kummer injection. By (2), $p^cy_b$ lies in $R_bm_b$ with $(s-\gamma)p^cy_b\in p^bR_bm_b$. The kernel of $s-\gamma$ on the free regular module modulo $p^b$ is the single row generated by $D_b$, by comparing its consecutive coefficients and using $\gamma^n\equiv1\bmod p^b$. Therefore for some scalar $a_b$,
$$
                         p^{e_b+c} R\equiv a_b Z_m\bmod p^b\mathcal H ,
                                                                         \tag{3}
$$
where $\mathcal H=H^1(G_{K,S},T_A)$ with the fixed bad and study places in $S$. This uses injection upon restriction and the injection of $\mathcal H/p^b\mathcal H$ in cohomology modulo $p^b$. The finite-rank $\mathbf Z_p$-module $\mathcal H$ is torsion-free, since the residual coefficient has no invariants.

If $R$ and $Z_m$ are independent, let $d'$ be the finite $p$-content of $R\wedge Z_m$ in $\bigwedge^2\mathcal H$. Wedging (3) gives $b-e_b\le c+d'$. To see why the bounded error actually stabilizes, use the unscaled $x_b$. Under the transition from layer $b$ to layer $b+1$, restrict cohomology and include coefficients by $T_\Phi/p^b\to T_\Phi/p^{b+1}$, multiplication by $p$. The twist identifications on the higher layer are compatible with reduction, so the image of $x_b$ is $p x_{b+1}$. These operations carry point Kummer classes to point Kummer classes (on points the inclusion sends a representative $P$ to $pP$). Hence $e_{b+1}\le e_b+1$. The sequence $b-e_b$ is nondecreasing and bounded, proving the second formula in (1).

If the two classes are proportional, choose $c_0\ge0$, $a\in\mathbf Z_p$ with $p^{c_0}R=a Z_m$. At every layer $aD_bm_b$ is an actual completed point representative, so $e_b\le c_0$. Finally if the original usual primary is finite, the [nonzero specialized original Heegner class](2026-12-13-all-original-stickelberger-division-fields-descend-from-one-sided-unramified-strict-kummer-extensions-of-the-two-fixed-rational-points.md) lies on the rational line. It is a scalar multiple of $Z_m$ since the trace module is free of rank one. This proves the finiteness implication asserted after (1). Earlier formulas determine the total inverse-weight subgroup and its corank; the order dichotomy here concerns its single specified class coming from the fixed original rational basis.