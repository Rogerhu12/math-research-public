# R2465. Exact radial metric on a complete island attachment while fixing both boundary collars

Let $(s,\sigma)\in[0,1]\times S^1$ be a closed material annulus surrounding an isometric island of a surface $Y$. The exterior of the annulus can be an already constructed entire moving sphere. Let $Y,F$ be $C^2$ immersions, where $F$ is the reference map. Choose a smooth mask $0\le\eta(s)\le1$ vanishing near both ends and equal to one on a prescribed closed subannulus. Put
$$
 \ell_*=(1-\eta)|Y_s|+\eta |F_s|,\qquad E(\sigma)=\int_0^1(\ell_*-|Y_s|)\,ds.
$$
Choose a $C^2$ field $V(s,\sigma)$ compactly supported in the open annulus. For fixed $\sigma$ define $m=\inf|Y_s|>0$, $M=\sup|V_s|$, $A=\int_0^1\widehat{Y_s}\cdot V_s\,ds$. Suppose $\delta M<m$, $A>0$ and
$$
 B=\frac{\int_0^1|V_s|^2\,ds}{m-\delta M},\qquad A-B\delta>0,\qquad
 |E|<\delta(A-\tfrac12 B\delta).
$$
Uniform strict conditions on the parameter circle give one $C^2$ map on the whole annulus, equal to $Y$ on neighborhoods of both boundary circles, with squared meridian speed exactly $\ell_*^2$. In particular $g_{ss}=(F^*e)_{ss}$ throughout the chosen complete subannulus. This preserves the rigid island and the surrounding sphere pointwise off the joining annulus, including both boundary two-jets. Continuity in any additional time parameter follows from the same construction with uniform margins. If $Y=F$ at the initial clock one may take the canonical zero correction there.

Indeed, $L(a)=\int|Y_s+aV_s|$ has $L'(0)=A$, $0\le L''\le B$ for $|a|\le\delta$. The strict hypotheses give unique $a\in(-\delta,\delta)$ with $L(a)=L(0)+E$, also $|a|\le |E|/(A-B\delta)$. Put $Z=Y+aV$ on the ray. Define the increasing parameter $\phi$ by
$$
 \int_0^{\phi(s,\sigma)} |Z_u|\,du=\int_0^s\ell_*\,du.
$$
The equal total integrals give $\phi(1)=1$. Both integrands agree with the original speed near either end, so $\phi=s$ there. Then $\widetilde Y(s,\sigma)=Z(\phi(s,\sigma),\sigma)$ has the specified speed and
$$
 \|\phi-\mathrm{id}\|_\infty\le
 \frac{\int|\ell_*-|Y_s||+|a|\int|V_s|}{m-\delta M}.
$$
Immersion, embedding and finite curvature bounds for the changed interior follow if the actual spatial first and second variations stay within the corresponding open margins. The construction leaves $g_{s\sigma}$ and $g_{\sigma\sigma}$ for independent verification.

The cumulative integrals are $C^2$ even for a piecewise analytic $C^2$ material surface at radial knots. For $C^2$ $X$ with $X_s\ne0$, a smooth fixed weight $w(s)$, and $T=X_s/|X_s|$, the second parameter variation of $J(s,\sigma)=\int_0^s w|X_u|\,du$ is
$$
 J_{\sigma\sigma}=\int_0^s \frac{w|(\mathrm{Id}-T\otimes T)X_{u\sigma}|^2}{|X_u|}\,du
 +[wT\cdot X_{\sigma\sigma}]_0^s-\int_0^s(wT)_u\cdot X_{\sigma\sigma}\,du .
$$
Smooth approximation in $C^2$ proves this identity, polarization gives mixed derivatives for further parameters including $a$. This verifies the second-order implicit steps with the original material regularity.

A finite family producing the required sign exists whenever no original ray is a straight segment up to reparametrization. On any one ray some $\omega\in C^\infty_c(0,1)$ has $m_\omega(\sigma)=\int\omega'(s)T(s,\sigma)\,ds\ne0$, by the distributional derivative test. Finitely many such weights work over the compact circle, and over compact time as well if the same nonstraight condition holds. Approximate each continuous vector $m_i(\sigma,t)$ uniformly by a smooth field $n_i$. Taking $V=\sum_i\omega_i n_i$ gives $A=\sum_i n_i\cdot m_i$, uniformly positive by sufficiently close approximation. The magnitude condition on $E$ is still required. The estimate handles positive and negative length errors by the same family and uses no global choice of surface normal. Mirrored copies on disjoint material annuli give the corresponding attachments to every symmetry-related island.
