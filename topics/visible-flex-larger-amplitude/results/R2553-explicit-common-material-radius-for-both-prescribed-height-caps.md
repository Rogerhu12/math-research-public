# R2553. Explicit common radius for the two prescribed-height caps of the actual movie

For the entire R2151 clock the two R2549 polar developments extend through the **closed original material radius $r=1/250=.004$**, with the genuine original height $z_t$. Their angular and mixed Gram entries are exactly those of the physical initial surface. On these disks $\sigma>.85$, $k>.025$, and the projected radial Schur complement $H>.730$. Each material disk contains the initial intrinsic ball of radius .00345 about its pole. These conclusions include every longitude, both poles and the native time joins. They give uniform positivity and quantitative continuation for the fixed physical height. The remaining radial Gram entry is measured by R2545. A bound at the requested solver tolerance still requires that measurement or further changes of height.

Use the original flat polar orthonormal material frame, including its limiting values on rays. Write $U=F_{0,r}, Q=F_{0,q}/r$ and $\ell=(u,v)=(z_{t,r},z_{t,q}/r)$. Let $g$ be the true initial Gram in this frame and $G=g-\ell\ell^T$. Set $\sigma=\sqrt{G_{22}},\ \beta=G_{12}/G_{22},\ H=G_{11}-G_{12}^2/G_{22}$. The actual current normal begins vertical at either pole. Along a fixed material ray its derivative per unit actual arclength has norm below 3.0229 by R2245. R2159 bounds the ray's speed and the maximum singular value of the full material differential by 3.084, uniformly in the clock. Accordingly the tangential projection of the ambient vertical unit vector has norm at most $3.0229(3.084)r$ and
$$
 |\ell|\le 3.0229(3.084)^2 r<29r.
$$
R2159 also gives $g\succ .74390 I$. For $0\le r\le .004$, it follows that $G\succ .730 I$, $H>.730(1+\beta^2)$, $.85<\sigma<3.084$.

Let $C_0=D^2_{\rm flat}F_0(e_q,e_q)$, $c_t=D^2_{\rm flat}z_t(e_q,e_q)$, so that $Q_q=r C_0-U,\ v_q=r c_t-u$. Substitution into $k=\partial_r(r\sigma)-\partial_q(G_{12}/\sigma)$ cancels both mixed second derivatives and yields exactly
$$
 \sigma k=H-r\big[(U-\beta Q)\cdot C_0-(u-\beta v)c_t\big].
$$
Here $|C_0|<174,\ |c_t|<101$. For these deliberately coarse numbers, the eight slices of the signed native verifier checked that each entry in all 6 Cartesian control vectors of the positive rational old word had absolute value below 100. The allowance was $8\cdot10^{-8}$. R2237 adds less than .03516 to each disk flat angular Hessian component. Thus each resulting component has absolute value below 100.036 and $\sqrt3(100.036)<174$. The argument only needs the angular Hessian column, so the looser radial derivative bounds do not enter. These are previously completed checks on the full material sphere.

Set $V=U-\beta Q,\ w=u-\beta v$. Since $H=|V|^2-w^2$, the bounds above give
$$
 |w|/\sqrt H<.116/\sqrt{.730}<.136,\qquad
 |V|/\sqrt H<\sqrt{1+.136^2}<1.010 .
$$
Consequently
$$
 \sigma k>\sqrt H\,[\sqrt H-.004(1.010\cdot174+.136\cdot101)]
 > .85[.85-.004(1.010\cdot174+.136\cdot101)] >.0771.
$$
Division by $\sigma<3.084$ yields $k>.025$. The limiting center follows by continuity. R2549 now extends across the entire closed radial interval, and reflection gives the other cap. Any path reaching the bounding material circle has initial intrinsic length at least $.86250 \int |dr|\ge .00345$, by R2159. This proves the intrinsic ball inclusion.

**Reproduction.** Use R2159's full-domain singular-value theorem, R2245's curvature theorem, and R2237's disk correction bound (run 48876984192, signed native disk data SHA-256 `f827b985e2e08ade338fadd6b914e366ab855f3fb73dc4a5725246bb639663ee`). The positive native control test is the `max(abs(A))<100` assertion before the quadrant and time contractions in `signed_gauss.py::run`, for all 8 radial residues. [Native workflow at fixed commit](https://github.com/Rogerhu12/math-research-public/blob/7499f2ea52d87020b6098d3a3aebd6cd301761b9/.github/workflows/larger-6b811939-spatial-four-fans-1661.yml) · [Eight public native results](https://github.com/Rogerhu12/math-research-public/actions/runs/48916814913).
