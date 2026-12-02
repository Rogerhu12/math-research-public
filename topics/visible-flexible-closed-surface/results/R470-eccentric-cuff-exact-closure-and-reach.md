# R470. Eccentric circular collars: exact closed gluing, a material witness, and uniform reach transfer

**Proved conditional construction.** The input is one annulus and a static reach margin. The annulus with the numerical parameters below has not been constructed. The result does not assert that such an annulus exists.

Let the material annulus be $[s_-,s_+]\times\mathbb R/2\pi\mathbb Z$ with a $C^2$ embedding $X$ whose induced metric is invariant under $(s,u)\mapsto(s,u+\theta)$. For instance its three material Gram coefficients may all depend on $s$ only, with the mixed coefficient allowed. On two open end collars require
$$
 X(s,u)=b_i+z_i e_3+R_i(s)e(u+\phi_i),\qquad
 e(v)=(\cos v,\sin v,0),\quad i\in\{-,+\},
$$
where $b_i$ are horizontal vectors, $R_i>0$, $R_i'\ne0$ and $\phi_i$ are fixed phases. The two embedded planes are parallel and use the same angular handedness. Let $D_i$ be two material disks. In each disk choose an open boundary collar parametrized by the same $u$ and by a smooth continuation of $s$ across $s_i$. On this collar extend the displayed map using a $C^2$ continuation of $R_i$, with the same signed $R_i'$ and matching $R_i''$. On the full disk assume a $C^2$ embedding $Y_i$ whose image is invariant under all ambient rotations $A_i(\theta)$ about $b_i+\mathbb R e_3$, agreeing with this collar formula. A meridian/arclength description, when used, is $Y_i(v,u)=b_i+h_i(v)e_3+r_i(v)e(u+\phi_i)$, $r_i^2+h_i^2$ here unconstrained. Require $r_i>0$ off its pole, smooth extension in Cartesian disk coordinates at the pole, and on the collar $h_i=z_i$, $r_i=R_i(s(v))$. Any chosen reversal of the disk's inward coordinate is already encoded by $s(v)$, including the sign of its first derivative. No equality of unsigned second fundamental forms is substituted for this two-sided Cartesian formula.

Assume the joined unmarked map is a closed embedding with image $S$ and diameter $D_0$. Write $q_0=\operatorname{reach}(S)$ and assume the **single static margin** $q_0>0.1D_0$. For $t\in[0,1]$ put $\theta=\pi t$ and define on the entire material domain
$$
 F^0_t(s,u)=X(s,u+\theta),\qquad F^0_t(p)=A_i(\theta)Y_i(p)\quad(p\in D_i).
$$
On the two-sided collars the expressions are literally the same $b_i+z_ie_3+R_i(s)e(u+\phi_i+\theta)$. Thus two-jets, including mixed derivatives and the signed normal supplied by any fixed orientation of the resulting sphere, agree. The joined maps are continuous in $C^2$ in $t$ by continuity of rotations and translations on $C^2$ functions. On the annulus longitude translation preserves the entire metric. On each disk $A_i$ is an ambient isometry. Hence all the maps induce exactly the same metric on the entire material sphere. All images equal $S$ and each map is an embedding since its pieces cover their original image sets injectively with the same collar identifications. The unmarked closed images are mutually identical.

Take any latitude from each planar collar and write $r_i$ for its radius. Let $d=|b_+-b_-|>0$, $e=(b_+-b_-)/d$, $H=|z_+-z_-|$ and $L=r_++r_-$. Choose the two actual cuff labels whose initial positions are $b_++z_+e_3-r_+e$ and $b_-+z_-e_3+r_-e$. Their chord lengths at zero and the half-turn are $\sqrt{(L-d)^2+H^2}$ and $\sqrt{(L+d)^2+H^2}$. For every ambient Euclidean isometry, including reflections, its maximum material misalignment at these two points is at least half the change of their chord length. Consequently
$$
 \delta_{\rm mat}\ge B(d,L,H):=
 \frac{2Ld}{\sqrt{(L+d)^2+H^2}+\sqrt{(L-d)^2+H^2}}.
$$
The centers of the planar cuff circles need not belong to the surface. This estimate uses no fictitious center material point.

Suppose henceforth $B>.05D_0$, and that $S$ is locally $C^{2,1}$ throughout. There is a nonzero, arbitrarily small $C^2$ change of the disks alone for which the family has $\delta_E>0$ while maintaining the material and reach margins. To see this, choose flat subcollars in the interiors of the two disks, away from their boundary gluing neighborhoods and pole. In each subcollar choose one surface point $p_i$ with initial horizontal coordinate $b_i+v_i$, such that $(b_+-b_-)\cdot(v_+-v_-)\ne0$; independent choices on two open circular rings allow this. Around each point take a small planar disk of coordinates $x$ centered there. Replace the flat height by
$$
 z_i+\varepsilon\chi_i(|x|^2)|x|^{2+\beta_i},\qquad 0<\beta_-<\beta_+<1,
$$
where the cutoff is smooth, equals one near zero and is supported in that disk. Let $Y_i^\varepsilon$ be these embeddings, and use exactly $A_i(\theta)Y_i^\varepsilon$ for the entire modified disks at time $t$. This preserves all bicollars and again gives one fixed full induced metric, now including the two bumps. Material cuff points are untouched. The norm of the modification in $C^2$ tends to zero.

At a center in a cap's planar coordinates the second derivatives scale like $|x|^{\beta_i}$, with a nonzero coefficient along a radial ray. They are locally $\beta_i$-Hölder and fail every higher exponent. In particular the unique two exceptional points of the compact image can be identified separately by the supremum of the exponents $\gamma\le1$ for which it is locally a $C^{2,\gamma}$ surface. An ambient isometry preserves this property by treating the surface as a local graph over its tangent plane. At all other points local $C^{2,1}$ holds. The centers have not moved relative to their original cap locations since the perturbation vanishes at $x=0$. Between $t=0,1$ their horizontal difference changes from $(b_+-b_-)+(v_+-v_-)$ to $(b_+-b_-)-(v_+-v_-)$, with unchanged vertical difference. Thus the signed change of squared chord lengths is $-4(b_+-b_-)\cdot(v_+-v_-)\ne0$. No rigid motion, proper or improper, can identify the two compact images. The optimum Hausdorff distance is therefore positive: any putative sequence with distance tending to zero has bounded translations and an orthogonal subsequence converging to an exact congruence.

For the reach the marker changes can be realized by global maps $T_t=\mathrm{id}+h_t$ of ambient space. Choose disjoint small cylindrical neighborhoods of the two flat cap subcollars, away from the annular seam and all other parts of the surface. Extend each local height bump using a smooth vertical cutoff. Rotate each extension by its own $A_i(\theta)$ and sum them. The full rotational sweeps of the supports stay in the chosen flat subcollars; reducing their transverse thickness keeps them disjoint from the rest of the compact surface. The resulting maps equal the identity off these supports and send $S$ to the marked image. For every $t$ they satisfy uniform bounds
$$
 \|h_t\|_\infty\le\eta,\qquad \|Dh_t\|_\infty\le a<1,
 \qquad\|D^2h_t\|_\infty\le b,
$$
where $\eta,a,b$ tend linearly to zero with the marker amplitude. Bounds on the displayed compactly supported functions give finite explicit constants. Such a $T_t$ is injective and globally $(1-a)$-co-Lipschitz, by integration along straight segments. Properness and local invertibility make it a global $C^2$ diffeomorphism.

Here is the quantitative transfer used in this construction. If a compact embedded $C^2$ surface $S$ has reach at least $r$, the two tangent-ball inequalities give
$$
 |n_p\cdot(q-p)|\le\frac{|q-p|^2}{2r}\quad(p,q\in S).
$$
For $T=\mathrm{id}+h$ with the above derivative bounds, its new normal is
$\widetilde n_p=DT_p^{-T}n_p/|DT_p^{-T}n_p|$. Taylor's formula on the segment from $p$ to $q$ and $|DT_p^{-T}n_p|\ge1/(1+a)$ show
$$
 |\widetilde n_p\cdot(Tq-Tp)|
 \le\frac{(1+a)/r+b}{2}|q-p|^2
 \le\frac{(1+a)/r+b}{2(1-a)^2}|Tq-Tp|^2.
$$
This implies
$$
 \operatorname{reach}(T(S))\ge
 r' :=\frac{r(1-a)^2}{1+a+br}.
$$
Indeed, for any normal displacement of length $|s|<r'$ from a point $P$ of the new surface, every other point $Q$ satisfies
$|Q-P-s\widetilde n_P|^2-s^2\ge(1-|s|/r')|Q-P|^2>0$.
Every point within distance $r'$ has a nearest point by compactness, and the minimizing displacement is normal, so its nearest point is unique. This proves the reach bound without inferring global reach from pointwise curvature alone.

Apply this argument uniformly in $t$, with any $r<q_0$. The initial marked diameter is at most $D_0+2\eta$. Therefore it is enough to choose a nonzero marker amplitude satisfying
$$
 \frac{r(1-a)^2}{1+a+br}>.1(D_0+2\eta),\qquad
 B>.05(D_0+2\eta).
$$
Both inequalities hold for sufficiently small positive amplitude because of the two assumed strict static margins. The exact metric, continuous $C^2$ family, embedding, material lower bound and positive image separation were already proved above. The same numerical inequalities are a direct interface for a future explicit annular input.

**Design benchmark, not an annulus solution.** For $r_-=.65$, $r_+=1.20$, $d=.20$, $H=.30$ and $D_0\le3.20$, one has $B>.197>.05(3.20)$. Indeed $\sqrt{2.05^2+.3^2}<2.072$ and $\sqrt{1.65^2+.3^2}<1.678$, hence $B>.740/3.750>.197$. The benchmark needs a static unmarked reach above $.32$ and an actual compatible rotational-metric annulus. A necessary check for any flat cuff of radius $R$ in a closed embedded surface of reach $q$ is $D\ge2R+2q$: for $r<q$ the two interior tangent balls at opposite cuff points have parallel common inward normals, so their centers have separation $2R$, and their union has diameter $2R+2r$. The bounded enclosed region has the same diameter as its boundary (extend a chord through interior points to the boundary). Let $r\uparrow q$. Thus at ten-percent reach one needs $D\ge 2.5R$, and the revised dimension target satisfies this preliminary necessary condition. Exact same-axis collars have $d=0$ and this particular witness yields zero. The argument neither builds the missing annulus nor certifies any of the repository's earlier finite annuli against these static inputs.

The single-width target can be searched directly: impose the full equations $\partial_u|X_s|^2=\partial_u(X_s\cdot X_u)=\partial_u|X_u|^2=0$ on the actual spatial positions, with exact eccentric planar end bicollars. After discovery freeze the three radial Gram functions. If using an independently established exact analytic or $C^k$ input and a numerical representation, the finite reconstruction and fixed-geometry refinement must still be demonstrated before calling the requested numerical package complete.

The first actual eccentric-collar discovery attempt is recorded in [the numerical note](../notes/2026-12-02-fdae-eccentric-collar-first-discovery.md). It does not meet the input assumptions of this theorem.
