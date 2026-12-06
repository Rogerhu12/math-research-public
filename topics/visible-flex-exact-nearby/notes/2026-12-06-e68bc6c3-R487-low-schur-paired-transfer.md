# Continuous transfer of the balanced R487 scalar and its Jacobi coefficients

The three inputs are the 2244-node degree-64 field, the 7232-node degree-96 field on its original metric, and the refitted 7232-node degree-96 field on the phase-adjusted physical metric. Each field is the actual globally twice-integrated degree-five acceleration with the two compact endpoint corrections. All clocks and nodal jets in their numerical definitions are regarded as exact binary64 values. The source binds the three complete rowwise hashes before starting a comparison. The last physical field has $\eta=4.061398403453756\,10^{-6}$, $\lambda_{\rm metric}=6.581255954053919\,10^{-7}$ and $\lambda_{\rm KW}=-4.361545677185582\,10^{-14}$. The low field's physical amplitude is $-5.739030447708013\,10^{-8}$ and its metric phase is zero. The same Möbius warp .43 and the same material meridian coordinate apply to all three.

### Subtracting the two actual fields

Use the union of the two node lists and the two bubble endpoints $L=5.05$, $R=6$. The southern and northern cuts coincide exactly. For every original panel the six Bernstein coefficients of the acceleration are determined by its two endpoint jets $q,q',q''$. For example, the first three coefficients on an interval of width $h$ are $q_L$, $q_L+h q'_L/5$, and $q_L+2h q'_L/5+h^2q''_L/20$. The last three use the right derivatives with the backward sign. Each coefficient is also hulled with the Bernstein transform of the actual dyadic power coefficients returned by the evaluator. De Casteljau subdivision of each unit basis vector gives its exact restriction matrix on a common subinterval. Subtract corresponding restricted coefficients, filling the absent Fourier harmonics with exact zero. This subtraction precedes taking any angular norms or independent radial ranges.

For the acceleration difference coefficients $Q_0,\ldots,Q_5$ of one common panel, initialize $P_0,V_0$ with the incoming differences. Integrate with the exact Bernstein recurrences
$$P_{k+1}=P_k+h Q_k/6,\qquad V_{k+1}=V_k+h P_k/7.$$
The final coefficients are the starting differences for the next panel. The joint Bernstein hull thus covers the whole new panel including both sides of every old subdivision. Its unbalanced endpoint values determine the two differences $d_p,d_v$ of the excesses over the prescribed north traces. Put $\ell=R-L$ and write $T$ for the northern clock. The difference in the two balancing coefficients is
$$c_a=-140d_p/\ell,\qquad c_b=2520\{d_v-[T-(L+R)/2]d_p\}/\ell^2.$$
Hull these with the differences of the two corresponding floating evaluator coefficients. The bubble acceleration is $c_a b_0+c_b b_1$ with $b_0=x^3(1-x)^3$, $b_1=(2x-1)b_0$. On its support the absolute bound is $(|c_a|+|c_b|)/64$, and the maximum duration of either integration there is $\ell$. After the support its value correction is $c_a[\ell^2/280+(t-R)\ell/140]-c_b\ell^2/2520$ and its momentum correction is $c_a\ell/140$. There is no accumulated pole error left implicit.

For $|\operatorname{Im}y|\le.045$ weight the Fourier coefficient of mode $j$ by $e^{.045 j}$. Material angular differentiation multiplies $\partial_y$ by $J=3(1+a^2+2a\cos y)/(1-a^2)$. Its derivative is accounted for in $\partial^2_\theta=J^2\partial_y^2+JJ_y\partial_y$. Compute each normalized derivative and Hessian difference at *one common metric* using the actual radial ladder and its two-control enlargement. The algorithm gives both the supremum over every panel and the sum of each per-panel supremum times its exact width. These are upper bounds for the uniform and $L^1_t L^\infty_{\theta}$ norms. Clock propagation, compact balancing, trigonometric majorants and the radial divisions use directed 128-bit fixed-point intervals. The physical strip $|\operatorname{Im}(3\theta)|\le.017$ embeds in the stated Möbius strip by the disk automorphism bound. This covers the whole annulus between the two positive cap cuts.

### Changing the actual metric

Write $P_A=p_A/w_A$ and $T_A=(v_A)_\theta/w_A$. The old complex-strip prices give $|P_A|<1.510$, $|T_A|<.511$, and $|B_{ss}|<8.150$, $|B_{\theta\theta}|<7.524$, $|B_{s\theta}|<1.140$. On either slope support $w_A>.9988$. If the parameter changes are $d\eta,d\lambda$, put $E=1.235|d\eta|+|d\lambda|$, $U=13.261|d\eta|+5|d\lambda|$. The full changes in $p/w$ and $v_\theta/w$ cost their common-target-metric field differences plus $(e^E-1)|P_A|$ or $(e^E-1)|T_A|$. For a diagonal Hessian entry the change at fixed initial scalar costs
$$
(e^{2E}-1)|B_{ii,A}+1|+e^{2E}U|P_A|/.9988.
$$
For the mixed entry use $|B_{s\theta,A}|$ in the first term and $|T_A|$ in the second. The latter term vanishes outside the bridge slope support, including both complete cap transition strips. The common-metric scalar changes must still be added. The change in $W=2v-P^2-T^2$ is bounded using its two actual gradient differences. The formulas also hold for any target metric in the full parameter rectangle by using the largest possible distances to the *original* scalar's physical metric.

For the true curvature, $\delta k=-d\eta\,c'_1-d\lambda\, h''$. The new derivative kernel intersects both companion charts' full polynomial, taper and blend domains. It uses the product rule on $c_1=16384\,\chi(u_+-u_-)$ with the value difference evaluated at the same midpoint, plus interval derivative times displacement. For the late compact adjustment write $z$ for its affine coordinate and $y=z(1-z)$. Its derivative factor $e^{4-1/y}/y^2$ is increasing on $0<y\le1/4$, allowing a signed interval derivative all the way to the flat ends. Sum each upper absolute derivative times its true cell length for the total variation price. Outside the root bridges the compact derivative of $k$ vanishes. The baseline $|k_A|<9.512$, $|K_A|<9.55$ are from the earlier independent metric upper estimate.

### Weak and flux operators

Set $a=W^{3/2}/B_{\theta\theta}$, and bound $|b|=|B_{s\theta}/B_{\theta\theta}|$. The Hamiltonian angular diagonal is the same radial convex combination, for the fixed common type cutoff, of
$$
\frac{B_{ss}-B_{s\theta}^2/B_{\theta\theta}}{W^{3/2}},\qquad
\frac{K}{B_{\theta\theta}\sqrt W}.
$$
For the conformal potential keep the true off-shell contribution
$$
 V_c=3 w^2(B_{ss} B_{\theta\theta}-B_{s\theta}^2) W^{-5/2}-k W^{-3/2}.
$$
The weak meridional and mixed principal entries are $B_{\theta\theta}W^{-3/2}$ and $-B_{s\theta}W^{-3/2}$. The corrected angular entry is the same convex combination of $B_{ss}W^{-3/2}$ and $B_{s\theta}^2/(B_{\theta\theta}W^{3/2})+K/(B_{\theta\theta}\sqrt W)$. The scalar price kernel encloses all differences of these expressions. A product of two fields of baseline suprema $X,Y$, changes $d_x,d_y$ and integrated changes $i_x,i_y$ costs $Xd_y+Yd_x+d_xd_y$ in the supremum and $X i_y+Y i_x+\min(d_x i_y,d_y i_x)$ in the integral. For a time-dependent convex combination use the maximum of the uniform costs and the sum of the integrated costs. For inverse powers of $W$, use the right half-plane lower bound along the whole straight segment between the two values. Reciprocal $B_{\theta\theta}$ uses the product of the two endpoint lower moduli. Outer cap boundary graph changes are an additional problem.

The resulting separated-band estimates use the physical angular strip, the weighted variables $q_j=(1+9j^2)^{1/4}v_j$, $p_j=(1+9j^2)^{-1/4}\pi_j$ and the geometric sum of squared Fourier-block bounds as in the [original derivation](2026-12-06-e68bc6c3-R487-low-schur-far-tail.md). The bound applies in both directions before evolving. For a finite evolution it is necessary to control the transport conditioning of the actual Lagrangian half-planes and the outer cap graphs. The far off-diagonal prices leave the intermediate harmonics and possible resonances in the problem.

[Joint-clock integer kernel](2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs) · [Three-state hash gate](2026-12-06-e68bc6c3-R487-low-schur-paired-ci.mjs) · [Curvature column kernel](2026-12-06-e68bc6c3-R487-low-schur-physical-curvature-column.mjs) · [Operator prices](2026-12-06-e68bc6c3-R487-low-schur-paired-operator-price.mjs)

### Eliminating the complete radial zero-trace complement

For fixed angular sector $|j|\le m$ in $\varphi=3\theta$, consider the real corrected weak form on each material panel. Its exact principal part after completing the square is
$$
 (-\widetilde A_{ss})|u_\tau+\widetilde A_{s\theta}u_\theta/\widetilde A_{ss}|^2-d|u_\theta|^2 .
$$
Here $d$ is the angular Hamiltonian coefficient priced above. Let $D_0$ be a uniform positive lower bound on $-\widetilde A_{ss}$, $b_0,d_0,V_0$ the upper moduli of the three other coefficients. If the two nodal traces of $u$ vanish on an interval of length $h$ then $\|u\|\le(h/\pi)\|u_\tau\|$ and the angular Bernstein inequality gives $\|u_\theta\|\le3m\|u\|$. When $3m h b_0/\pi<1$ the complete radial bubble form therefore has the lower bound
$$
 \left[D_0(1-3m h b_0/\pi)^2-d_0(3m h/\pi)^2-V_0(h/\pi)^2\right]\|u_\tau\|^2 .
$$
The code uses $3<\pi$ and $D_0=(-\sup B_{\theta\theta})/\sup |W|^{3/2}$. For strictly positive bracket $c$, the genuine zero-nodal-trace operator on each panel is invertible from the dual of the displayed derivative norm with inverse at most $1/c$. Thus **all radial functions between the chosen nodes** may be eliminated at once. This assertion still uses a finite angular sector. For any trial extension $X$ of the nodal vector, evaluating the true form on $X$ gives the exact nodal Schur form plus $R^*D^{-1}R$, where $R$ is the residual tested only against the zero-trace space and $D$ its true bubble operator. The positive error is bounded by $\|R\|^2/c$ in the chosen nodal norm. This leaves a block-tridiagonal nodal operator with the actual two endpoint graphs, finite border sources and the gauge and anchor rows; its verified inverse still needs to be computed.

An indefinite bordered pencil may be self-adjointized by doubling source and target variables. Bubbles of this doubled pencil split into the two signed copies of the symmetric radial principal form. With a mass reference $\|u_\tau\|^2+\|u_\theta\|^2+\|u\|^2$, shifting the undoubled positive copy by magnitude $a$ costs at most $a[1+(3mh/\pi)^2+(h/\pi)^2]$ in the bubble coercivity bound, and the negative copy has the reflected bound. Thus inertias at two nonzero thresholds can be studied after genuine radial elimination at both thresholds. This gives a way to retain control of near-conjugate directions without assuming a continuous-time ODE condition number from its sampled evolution.
