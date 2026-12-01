# An unlabelled surface point inside its own convex hull and the complete initial helical depth

Let $K$ be a nonempty compact subset of $\mathbb R^3$ and $h_K(n)=\max_{y\in K}n\cdot y$ its support function. Set
$$
 b(K)=\max_{x\in K}\min_{|n|=1}\{h_K(n)-n\cdot x\}.
$$
For each $x$ the inner minimum is the largest $r$ with $x+r\overline B\subset\operatorname{conv}K$, by the support halfspace characterization of a compact convex set. It vanishes for any point on the convex boundary, also when the convex hull has empty interior. The maximum scans the actual observed surface. Thus $b$ uses information that a comparison of the two support functions alone loses. It is invariant under translation, rotation and reflection.

If $d_H(K,L)\le e$, then $|h_K-h_L|\le e$ on the unit sphere. Every $x\in K$ has some $y\in L$ within $e$, which changes each support deficit by at most $2e$. Apply the same argument from $L$ to $K$. It follows that any two unlabelled images satisfy
$$
 \inf_{Q\in O(3),\,c\in\mathbb R^3} d_H(K,QL+c)\ \ge\ \tfrac12|b(K)-b(L)|.
$$
No normal, material correspondence or embeddedness of the terminal image is required for this inequality.

## 1. A strict depth bound on the entire helical initial image

Use the initial ideal helical reference and the same binary lengths as in the [whole initial position comparison](R938-terminal-helical-points-and-every-rigid-copy-of-the-thick-initial-surface.md). Write $r_b$ for the turn radius, $\epsilon$ for the ramp width, $R$ for the tube radius and $L$ for the centerline length. The source constants are the binary values of $0.212,0.016,0.105,0.78$ respectively, with $\sigma=2^{-30}$. Let $\theta$ be the monotone turn from $0$ to $\pi$ in that reference and $C(u)$ its centerline, $-L/2\le u\le L/2$. Its fixed unit axis is $a=(12/13,5/13,0)$, its angular frequency is $\omega=13/5$ and
$$
 C'(u)=\beta a+\nu E(u),\qquad
 \beta=12/13,\quad\nu=5/13.
$$
Here $E$ is unit in $a^\perp$. It rotates in that plane by angle $\omega\theta$. Choose the quarter turn $J$ with $E'=\omega\theta'JE$. Write $C_\perp$ for the projection onto $a^\perp$. On the constant-slope central interval $\theta'=1/r_b$, the point $O=C_\perp+AJE$ is constant with $A=\nu r_b/\omega$. On either exterior component the exact displacement $C_\perp+AJE-O$ is the oriented integral of $\nu(1-r_b\theta')E$ starting at the adjacent central endpoint. Its total variation on that component is at most
$$
 \mu=\nu(L-\pi r_b)/2.
$$
Indeed the density is nonnegative and symmetric and vanishes on the central interval. The turn remaining across either ramp and straight tail is $\epsilon/(2r_b)$, since the clipped quintic transition has integral $1/2$ on its unit ramp. Hence, for any integration point on that side, $|JE(u)\cdot E(v)|\le\omega\epsilon/(2r_b)$. Expanding the squared distance gives
$$
 |C_\perp(u)-O|^2\le A^2+\mu^2+2A\mu\omega\epsilon/(2r_b)<(0.0402)^2 .
$$
The displayed bound also covers the central interval. For the strict arithmetic use $A<0.0314$, $\mu<0.022$ and $\omega\epsilon/(2r_b)<0.099$, with $3.1415<\pi$ and the stated binary lengths.

Every initial surface point $x$ lies at distance in $[R,R+\sigma]$ from its associated center $C(u)$. For a side point its radial unit direction $m$ is perpendicular to $C'(u)$. On an end cap use its endpoint center, with $m\cdot T_{\rm out}\ge0$. These claims for the rounded cap follow from the established radial level and $(s-\sigma)_+^2\le{\rm hinge}(s)\le s_+^2$ on the straight endpoint extension. In particular $h_{X_*}(n)\le h_C(n)+R+\sigma$.

At a side point take $n$ in the direction of the projection of $m$ onto $a^\perp$. Since $m\perp C'$, one has $|m\cdot a|\le\nu$ and $m\cdot n\ge\beta$. The full centerline obeys $h_C(n)-n\cdot C(u)<2(0.0402)$. On an end cap let $a_{\rm out}$ be the signed axis pointing outward. If $m\cdot a_{\rm out}\ge0$, choose $n=m$. The axial part of $n\cdot(C(v)-C(u))$ is nonpositive for every center by the monotonicity $a\cdot C'=\beta$. The transverse part is again bounded by $2(0.0402)$. If $m\cdot a_{\rm out}<0$, the outward cap hemisphere $m\cdot T_{\rm out}\ge0$, together with $T_{\rm out}\cdot a_{\rm out}=\beta$, implies $|m\cdot a|\le\nu$. Use the projected direction as on the side. In all cases
$$
 b(X_*(M)) < 0.0804 + R(1-\beta)+\sigma < 0.0885 .
$$
The actual frozen initial position has whole transfer error $e_0\le3771/9007199254740992$, as printed in [official job 142610919029](https://github.com/Rogerhu12/math-research-public/actions/runs/46638419678/job/142610919029). That return evaluated the finite primitive and angle coefficients in the linked comparison on the complete material domain. The Lipschitz inequality above therefore gives **$b(X_0(M))<0.0886$**. All lengths here use physical coordinates. This is a complete initial depth bound for every later trajectory retaining this initial position.

## 2. A point in the ideal planar terminal

Consider the [planar terminal of the same helical mother](R938-a-thick-helical-sphere-and-a-plane-turn-with-the-same-labelled-curvature-and-area-form.md). Its centerline is $C_1$. The convex hull of its shell contains $\operatorname{conv}(C_1)+R\overline B$. To see this, maximize $n\cdot C_1$ over the closed centerline interval. At an interior maximum $n$ is perpendicular to its tangent, so the circular side supplies the extra $R$ in that direction. At an endpoint maximum $n$ is in the outward tangent hemisphere and the rounded cap extends at least $R$ in that direction. This proves the support inequality in every direction.

Take the actual surface point $x=C_1(0)+R m$ at the middle, with $m$ the inward planar unit normal. By reflection, the midpoint of the chord joining the two extreme centers lies on the ray $C_1(0)+\mathbb R_+m$. Its distance along the ray is the projection of the right half centerline displacement, equal to
$$
 \int_0^{L/2}\sin(\theta(u)-\pi/2)\,du
 \ \ge\ r_b \int_{\pi/2}^{\pi}\sin(\theta-\pi/2)\,d\theta
 \ =r_b>R .
$$
The inequality uses the positive measure $du-r_b\,d\theta$. Thus $x\in\operatorname{conv}(C_1)$ and $b(X_1(M))\ge R$. In particular the actual initial image and this **ideal planar terminal** have rigidly unregistered distance greater than $0.0081$, from $(R-0.0886)/2$. A free Cartesian terminal must supply its own inner-ball witnesses. The preceding numerical constant concerns these stated two images and supplies no isometry of the intervening family.

## 3. Affine inner supports for real terminal updates

Let $x$ be one labelled point on the terminal image. For each spherical triangle with nonzero vertices $v_1,v_2,v_3$ chosen from an oriented covering chain as in the [normal-chain certificate](R938-whole-image-circumradii-from-an-oriented-normal-chain-and-joint-spatial-changes.md), choose one real terminal partner $y$. The sufficient inequalities for that triangle are
$$
 v_i\cdot(y-x)\ge r|v_i|,\qquad i=1,2,3 .
$$
Every unit direction in its positive cone has the form $n=(\sum_i t_i v_i)/|\sum_i t_i v_i|$, $t_i\ge0$. For $r\ge0$ the triangle inequalities imply $n\cdot(y-x)\ge r$ there. Different triangles can use different partners. Covering all of $S^2$ gives $x+r\overline B\subset\operatorname{conv}K$ and hence $b(K)\ge r$. Intervals for both endpoint positions multiply the actual integer directions outward. The norm on the right may be replaced by its rational upper bound. One can also take any verified inscribed polytope built from real points and use its exact distance from $x$ to all its supporting planes.

If each point moves affinely under the same position coefficients, all the displayed signed rows are affine in those coefficients and in $r$. They allow real partner and source motion at the same time as the full metric, curvature and ordered-ball change. The gap from this test is at least $(r-0.0886)/2$ whenever that number is positive. No upper hull of the new terminal, no guessed pose and no restriction to displacements near a previously failing ball are needed. The finite partner choices provide sufficient lower witnesses. An inconclusive selected fan can be replaced by a finer fan or other actual points, while the physical surface continues to move.
