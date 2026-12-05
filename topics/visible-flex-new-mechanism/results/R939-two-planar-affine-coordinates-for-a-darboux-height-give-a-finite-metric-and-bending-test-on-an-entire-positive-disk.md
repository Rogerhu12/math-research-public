# Two planar coordinates for a Darboux height give a finite metric and bending test

**Proved.** Let $g$ be the given metric on a material disk and let $h$ be a height with $w=|dh|_g^2<1$. Put $\lambda=1-w$ and $k=g-dh\otimes dh$. Take $g,h$ sufficiently smooth for classical curvature identities in the first paragraph. The subsequent connection, second-form and finite-error identities require only a continuously differentiable metric and twice continuously differentiable coordinate functions. The boundary matching of an exact positive disk to an incoming annulus is addressed separately in [the two cap normal traces](R939-six-generator-lines-control-the-rigid-pose-of-an-entire-ruled-annulus-and-two-cap-normal-traces-close-a-common-metric.md).

Write $H=\nabla_g^2 h$. In any coordinates,
\[
 (\Gamma_k)^p{}_{ij}=(\Gamma_g)^p{}_{ij}
       -\frac{(\nabla_g h)^p}{\lambda}H_{ij},\qquad
 K_k=\frac{K_g\lambda-\det_g H}{\lambda^2}.                  \tag{1}
\]
For the first identity differentiate $k$ covariantly with respect to $g$ and apply the metric connection formula. The two mixed terms cancel and $k^{-1}dh=g^{-1}dh/\lambda$. For the second identity, view $(\operatorname{id},h)$ as a graph in the product of $(D,k)$ and a line. Its induced metric is $g$, its upward normal has vertical component $\sqrt\lambda$, and its second form is $H/\sqrt\lambda$. The ambient sectional curvature of its tangent plane is $K_k\det k/\det g=\lambda K_k$. The Gauss equation now gives (1).

When $h$ solves $\det_g H=K_g\lambda$, the simply connected disk with $k$ is flat. Parallel-transport an oriented orthonormal coframe from any point. The Levi-Civita connection has zero curvature and zero torsion, so the two parallel forms are globally defined and closed. Integrating them gives planar coordinates $P=(U,V)$ with $\nabla_k dP=0$ and $dP^\top dP=k$. The surface $(P,h)$ realizes $g$. The planar rigid motion is fixed by one position and one oriented first jet at an anchor. Global one-to-one projection holds, for instance, when the boundary projects once onto a simple Jordan curve and the projection has positive Jacobian throughout. The winding number then counts all interior preimages with the same sign. This is also why failure of a height's ellipticity or of its boundary normal trace must be diagnosed separately from fitting two planar coordinate functions.

### The finite metric test

For any actual $C^2$ pair $P$ write $E=\nabla_k dP$, using the ordinary Euclidean connection in the range. Suppose $dP$ has singular values in $[a_0,b_0]$ at an anchor, relative to $k$. For each point choose a material path from the anchor with unit $k$-tangent $T$ and put
\[
 \eta=\int \|E(T,\cdot)\|_{k\to\mathbb R^2}\,d\ell_k .
\]
Parallel-transport the domain frame along the path. In that frame the operator $dP$ changes by at most $\eta$, by direct integration of its covariant derivative. The two singular values at the destination therefore lie between $a=(a_0-\eta)_+$ and $b=b_0+\eta$. Other anchors and paths may sharpen the two bounds independently. The actual metric $I_Y$ of $Y=(P,h)$ then obeys
\[
 \min(1,a^2)g\ \preceq\ I_Y\ \preceq\ \max(1,b^2)g.          \tag{2}
\]
Indeed $a^2 k\preceq dP^\top dP\preceq b^2 k$ and adding $dh\otimes dh$ gives (2). This argument does not require the trial height to solve its Darboux equation exactly. A directed estimate of the accumulated planar Hessian on paths can certify the true metric of an explicitly reconstructed surface.

### The actual second form

Take the unit normal $N=(N_{\rm hor},N_z)$ of the realized $Y$. On its immersed part one has the exact identity
\[
             II_Y=N_{\rm hor}\cdot E+\frac{N_z}{\lambda}H.    \tag{3}
\]
Both sides use the convention $II_Y=N\cdot Y_{ij}$. If the shape operator is defined by $dN$, its bilinear form is the negative of (3). Indeed (1) gives
$\nabla_g dP=E-\lambda^{-1}dP(\nabla_g h)H$. Normal orthogonality implies $N_{\rm hor}\cdot dP(\nabla_g h)=-N_z w$, giving (3) without differentiating a computed normal. When $a>0$ the projected metric $m=dP^\top dP$ is nondegenerate. The elementary graph normal formula gives $|N_z|=(1+|dh|_m^2)^{-1/2}$. Since $|dh|_k^2=w/\lambda$,
\[
 \frac{a\sqrt\lambda}{\sqrt{a^2\lambda+w}}
 \le |N_z| \le
 \frac{b\sqrt\lambda}{\sqrt{b^2\lambda+w}} .
\]
For example if $\|E(v,v)\|\le e\,k(v,v)$, every actual principal curvature satisfies
\[
 |\kappa_Y|
 \le\frac{e+b\|H\|_{\rm op,g}/(\sqrt\lambda\sqrt{b^2\lambda+w})}
             {\min(1,a^2)}.                                   \tag{4}
\]
This follows by evaluating (3) on $g$-unit vectors and using (2). Retaining the signed terms in (3) can improve the two-sided interval. Order-one residuals, failed positive definiteness of $k$, and a finite selection of paths do not give a full-domain metric or curvature certificate.

The four actual moving shoulder/cap inputs use disk coordinates $r(\cos u,\sin u)$ smooth at the material pole, a height with assigned boundary values, and independent planar functions with an anchor jet. Their numerical operator measures the actual three-dimensional forms, the principal stretches, the frame rotation around guarded circles and the two terms in (3). The unchanged initial disk supplies a replay for the curvature convention and the orientation of the chart.
