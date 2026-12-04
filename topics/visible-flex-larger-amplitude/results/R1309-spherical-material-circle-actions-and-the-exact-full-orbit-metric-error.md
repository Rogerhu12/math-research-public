# R1309. All intrinsic circle actions of a static sphere and the exact fixed-metric cost of their finite flows

**Proved.** Let $X:S^2\to\mathbb R^3$ be a smooth embedded sphere expressed in a global conformal material chart $I=X^*e=e^{2\phi}g_0$, with $g_0$ the unit round metric. Uniformization gives such a chart. An approximate chart requires separate error bounds. The shape can be asymmetric in physical space and the material poles are unknown.

## The unknown material action

Take the round gradient and put
$$
 W(x)=(x\times\nabla\phi,\ \nabla\phi-x),\qquad
 H=\int_{S^2}WW^T\,dA_0 .
$$
There is a nontrivial connected group of intrinsic isometries precisely when $H$ is singular. Its infinitesimal generators are exactly
$$
 Y_q(x)=a\times x+b-(b\cdot x)x,\qquad q=(a,b)\in\ker H .
$$
Every nonzero such generator has period $2\pi/\sqrt{|a|^2-|b|^2}$. Six genuine material points with a nonsingular matrix of rows $W(x_i)^T$ exclude every exact continuous rotation of this image.

Indeed, a Killing field of $I$ is conformal for $g_0$. In stereographic coordinates any infinitesimal orientation-preserving conformal field is represented by an entire holomorphic coefficient $f(z)$. Smoothness in $\zeta=1/z$ makes $-\zeta^2 f(1/\zeta)$ regular at zero. Therefore $f$ has degree at most two and the real dimension is at most six. Round rotations give the three fields $a\times x$. The round gradient of $b\cdot x$ equals $b-(b\cdot x)x$ with Hessian $-(b\cdot x)g_0$, yielding three more conformal fields. The two triples have opposite parity as functions of $x$ and each triple is independent. Thus these span all conformal fields, and
$$
 \tfrac12\mathcal L_{Y_q}I=(Y_q\phi-b\cdot x)I=(q\cdot W)I .
$$
The continuous nonnegative integrand in $q^THq$ has integral zero exactly when it vanishes everywhere. The six-point criterion follows. Changing uniformization conjugates the actions. Nonzero eigenvalues of $H$ with Euclidean normalization of $q$ may depend on the chart.

Write $[a]_\times v=a\times v$ and define
$$
 L_q=\begin{pmatrix}0&b^T\\ b&[a]_\times\end{pmatrix},\qquad
 (r_t,r_t y_t)=e^{tL_q}(1,x),\qquad \Phi_t(x)=y_t .
$$
$L_q$ is infinitesimally orthogonal for $-s^2+|v|^2$. Its exponential preserves future null rays so $r_t>0$ and $|y_t|=1$. Differentiating gives $\dot r_t/r_t=b\cdot y_t$ and $\dot y_t=Y_q(y_t)$. On taking Lorentz norms of a differential in $x$, the terms proportional to the null ray drop out since it is orthogonal to $(0,dy_t)$. Thus $r_t^2|dy_t|^2=|dx|^2$, giving $(\Phi_t)^*g_0=r_t^{-2}g_0$. The standard light-cone model is described in U. Hertrich-Jeromin, *Introduction to Möbius Differential Geometry* (2003), §1.3. [Author's text](https://www.geometrie.tuwien.ac.at/hertrich-jeromin/imdg/imdg.pdf).

For nonzero $q\in\ker H$, the complete $I$-isometry flow fixes a zero of $Y_q$ by the hairy ball theorem. The derivative flow at this point is a one-parameter group of oriented planar rotations. Any isometry fixing a point and its tangent frame is the identity, first in a normal neighborhood via the exponential map and then throughout a connected manifold by continuation. Consequently the derivative action is nonconstant and any positive period $P$ of it is a period of the full flow. Its round conformal factor then forces $r_P=1$, so $e^{PL_q}$ fixes the spanning set $(1,x)$ and is the identity. Average $e^{tL_q}(1,0)$ over a period. The average is fixed by $L_q$ and future timelike by convexity and the uniform positive difference between time and spatial norm on the compact averaging interval. Normalize its time coordinate to one, giving $(1,v)$ with $|v|<1$. The spatial equation is $b=-a\times v$, hence $a\cdot b=0$ and $|a|>|b|$.

Conversely these two conditions give a fixed timelike vector by taking $v=(a\times b)/|a|^2$. On its Lorentz orthogonal complement $L_q$ is an ordinary skew operator on three-dimensional Euclidean space. Its eigenvalues are $0,\pm i\omega$ and the trace of $L_q^2$ gives $\omega^2=|a|^2-|b|^2$. Its rotations have least positive period $2\pi/\omega$, also on the sphere of null rays since identity on the sphere forces $r_t=1$ for every $x$. This proves the asserted period and characterizes all elliptic candidates independently of whether they preserve $I$.

## Actual metric on the complete time interval

For arbitrary real $q$ and $0\le t\le T$, put $F_t(x)=X(\Phi_t(x))$. Then
$$
 I_t=F_t^*e=c_t(x)g_0,\qquad c_t=e^{2\phi(y_t)}/r_t^2,\qquad
 \partial_t\log c_t=2q\cdot W(y_t).
$$
Let $c_+(x)=\max_{[0,T]} c_t(x)$ and $c_-(x)=\min_{[0,T]} c_t(x)$. The optimal maximum relative spectral Gram error on all of $S^2\times[0,T]$ over all continuous fixed positive definite metrics equals
$$
 E_*=\max_x\frac{c_+-c_-}{c_++c_-}
     =\tanh\!\left(\tfrac12\max_x\operatorname{osc}_{[0,T]}\log c_t(x)\right).
$$
The fixed metric $g_*=(c_++c_-)g_0/2$ attains it. Indeed, on each eigenline of any candidate metric relative to $g_0$, with eigenvalue $d>0$, the errors at the two extremizing times include $c_+/d-1$ and $c_-/d-1$. Their maximum magnitude is minimized by $d=(c_++c_-)/2$. The scalar choice gives simultaneous equality on all lines. Compact-parameter extrema are continuous. If a smooth reference is required, smooth positive approximations of the midpoint achieve any strict upper tolerance above this infimum. Over an entire elliptic period the midpoint metric is invariant since pulling back the whole family permutes its members and multiplies the local factors by one common positive factor. In round coordinates conjugating that action to an ordinary rotation, the two extrema are the actual maximum and minimum of $e^{2\phi}$ on each material latitude.

For $B=\|q\cdot W\|_\infty$, integration gives $E_*\le\tanh(BT)$, or maximum error at most $e^{2BT}-1$ against the original smooth fixed metric $I$. For one period $P$, using the shorter arc between extremizing times gives $E_*\le\tanh(BP/2)$. A finite space-time evaluation can provide certified bounds. Suppose the round spatial sampling has fill distance $h_x$, the time sampling has fill distance $h_t$, and $G\ge\|\nabla\phi\|_\infty$. Write $(\alpha_t,v_t^T)$ for the first row of $e^{tL_q}$ and put
$$
 K=\max_{0\le t\le T}\frac{2(G+|v_t|)}{\alpha_t-|v_t|}.
$$
This row is future unit timelike, so the denominator is positive. From $r_t=\alpha_t+v_t\cdot x$ and $\|D\Phi_t\|_{g_0}=1/r_t$ one obtains $|\nabla\log c_t|\le K$. At the true spatial maximum of the temporal oscillation, compare the two extremizing times with their temporal samples at a common nearest spatial sample. The maximum sampled same-site time oscillation of $\log c$ plus $2Kh_x+4Bh_t$ bounds the true maximum. If sampled logarithms have absolute error at most $e$, add $2e$. A small positive eigenvalue of $H$ alone supplies no supremum estimate.

## Three physical plane reflections locate every possible pole without solving a clock

Suppose that the physical image is invariant under reflection in three mutually perpendicular coordinate planes and its intrinsic Gaussian curvature is nonconstant. Each reflection preserves the bounded component of the complement, so it reverses the orientation of the boundary sphere. Its fixed set is nonempty: the image has a point off the plane and its reflected point on the opposite side, joined inside the connected surface. The eight sign changes act faithfully, since a sphere cannot lie in the proper linear fixed space of a nonidentity sign change.

In any global round uniformization these isometries are conformal or anticonformal. The full isometry group is compact (for example, by equicontinuity of isometries and their inverses on a compact metric space). Regard it in the future-preserving Lorentz group acting on null rays; orientation reversals are included by adjoining any round reflection to the Möbius group. A subgroup compact in the uniform topology is compact in this matrix model: convergence to an invertible uniform limit gives convergence of the Möbius maps from the images of three distinct points, and orientation-reversing elements are handled by composition with a reflection. Its Haar average of the orbit of a future unit timelike vector is future timelike. Conjugation carrying the normalized average to the time axis therefore realizes the entire isometry group in ordinary $O(3)$. Its connected Lie algebra, a subalgebra of $\mathfrak{so}(3)$, has dimension zero, one or three since the cross product of two independent vectors gives a third. Dimension three would make the action transitive and force constant Gaussian curvature. In the nontrivial case there is exactly one connected circle subgroup.

The three physical mirrors become distinct commuting orientation-reversing orthogonal involutions with fixed points on the round sphere. Each is reflection in a plane through the origin; two distinct such reflections commute only for perpendicular normals. Their normal lines are the three coordinate lines in a suitable round basis. The unique circle is normalized by all three, so its axis is a common invariant line of the mirrors and is one of these three lines. On the sphere, the two poles on any coordinate line are the fixed points of the product of the other two reflections. In physical space that product is the half-turn about the corresponding physical coordinate axis. Thus its two intersection points with $X(S^2)$ are exactly this pole pair. The two pairs on the other axes lie on one equatorial material orbit, and a quarter turn identifies their points up to signs. In particular their Gaussian curvature values must coincide (the sign choices themselves are related by a mirror). If the three axial-pair curvature values on the genuine image are pairwise distinct, the sphere has no continuous group of intrinsic isometries. The test uses the physical curvature at the landmarks and no numerical uniformization.

If a given exact uniformization already makes those mirrors the three coordinate reflections, one need not compute a further Lorentz conjugation to test the surviving generators. Their product acts by $x\mapsto-x$. The pushforward sends $Y_{(a,b)}$ to $Y_{(a,-b)}$. It preserves the one-dimensional Lie algebra of any nontrivial isometry group under the nonconstant-curvature hypothesis. Its generator is therefore pure rotation or pure boost, and a nonzero pure boost fails the proved ellipticity condition. Thus $b=0$ and the same three common eigenline test applies directly in this chart. Equality of curvatures is necessary for exact symmetry; unequal pointwise curvatures give no positive lower bound on a $C^0$ metric defect in the absence of additional derivative estimates.

## Use for this problem

The actual embedding $X$ and an elliptic generator can be chosen together. Pairwise-distinct physical axial curvatures would exclude all exact clocks on a particular three-mirror image, regardless of cap coordinates. This does not quantify the minimum error at one part per million. On the 2228f6f4 source the rolled polar disk has zero Gaussian curvature; independent evaluations of the two equatorial axial landmarks give opposite signs. These latter readings are numerical until their bounds are proved. Neither the generator nor global conformal accuracy can be certified from the reported hemisphere conjugate-coordinate discrepancy. The 52 transformations in [the prior conformal study](../notes/2026-12-04-bbc97128-polar-conformal.md) act on ambient three-space. Here the matrices act on the material two-sphere.

For any material pair $p,p'$ and any $t$, the absolute change in $|X(\Phi_t p)-X(\Phi_t p')|$ divided by two bounds the material registration error from below, by the triangle inequality for every element of $E(3)$. The reparametrizations are embeddings with identical image, diameter and reach; they have zero image Hausdorff displacement. A genuine shape-changing modification must preserve the fixed metric and regularity on its actual seams and pay its own full-time normal tube. Under a modification of uniform position at most $\eta$ at every phase the material lower bound can drop by at most $2\eta$ and initial diameter can grow by at most $2\eta$, but the position bound gives no lower bound on reach. No new complete 20-percent family is asserted. Fixed $g$, parameters, time interval and physical refinement remain essential.
