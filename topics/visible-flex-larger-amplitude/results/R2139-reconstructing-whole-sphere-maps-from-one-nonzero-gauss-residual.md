# R2139. Reconstructing whole-sphere maps from a nonzero scalar Gauss residual on the fixed R2118 metric

**Proved global error estimate.** Fix the actual initial metric $g=P_0^*e$ of [R2118](R2118-one-ppm-on-a-single-thick-closed-motion.md). A reflection-invariant scalar mean curvature on this metric gives the exact Codazzi tensor of [R1724](R1724-one-mean-curvature-and-a-directed-focal-exclusion.md). Here we develop its approximate data into a single actual spatial $C^2$ map of the entire material sphere, including when the scalar Gauss equation has nonzero residual. The metric error is bounded by a constant times that residual, uniformly over all curvatures fed to the reconstruction. This supplies actual positions at every approximation level. Under a uniform Sobolev bound one also controls their actual second forms and obtains an all-time reach test. A moving scalar branch with decreasing residual and the geometric margins on its reconstructed maps remains to be exhibited.

## One fixed comparison and the inputs

Choose one smooth unit round metric $h$ on the material sphere and constants $0<m\le M$ with $m h\le g\le M h$. The same choices apply at all times and refinement levels. The finite R2118 position is spatially $C^{2,1}$ in a compatible finite atlas. The finitely many quintic pieces have bounded third derivatives off their seams, the second derivatives match at every seam, and in Cartesian coordinates around a pole the terms remaining after the matching quadratic Taylor polynomial have the form $r^j a_j(\theta)$, $j\ge3$, with smooth angular factors. Their third derivatives off the origin are bounded. Thus $g$ is $C^{1,1}$, and its actual initial Gauss curvature $K$, calculated from the initial second form, is Lipschitz.

For definiteness give $H$ in $W^{1,p}$, $p>2$, invariant under the three material reflections. Set $B=Hg+T$, where the trace-free symmetric tensor $T$ solves $\operatorname{div}_g T=dH$. Here and below all determinants of covariant forms mean determinants after raising one index with $g$. The divergence equation is first-order elliptic on trace-free tensors in dimension two. The homogeneous equation gives real parts of holomorphic quadratic differentials in isothermal coordinates, a zero space on the sphere. The adjoint kernel consists of conformal vector fields. Every invariant conformal vector field vanishes at the six axis marks, since at each such mark the two fixing reflections have different tangent fixed lines. Its holomorphic vector field on the Riemann sphere consequently has more than two zeros and vanishes identically. Averaging the adjoint kernel thus makes every invariant right hand side compatible. To obtain the requisite regularity, solve $\operatorname{div}_g\mathcal D V=dH$ on the complement of the conformal kernel, with $\mathcal D V=\operatorname{sym}\nabla^g V-\tfrac12(\operatorname{div}_g V)g$ and the vector index lowered. The operator has the rough Laplacian as its strongly elliptic principal part, and a bounded Gauss-curvature potential. The Fredholm alternative and the compact-sphere $W^{2,p}$ elliptic estimate for this fixed $C^{1,1}$ metric give $V\in W^{2,p}$ and $T=\mathcal D V\in W^{1,p}$. In particular $T$ depends continuously on $H$ in $W^{1,p}$. The contracted Codazzi equation $\operatorname{div} B=d\operatorname{tr} B$ is equivalent to full Codazzi in dimension two.

Orient the material sphere by the outward physical normal $N_0$ and use the convention $B_0(X,Y)=\langle D_X dP_0(Y)-dP_0(\nabla_X^gY),N_0\rangle$. With this sign an outward round sphere has negative second form. Define the scalar residual
$$
 D=K-\det(g^{-1}B)=K-H^2+\tfrac12|T|_g^2,\qquad \delta=\|D\|_\infty .
$$
The argument below applies unchanged to any such regular Codazzi tensor supplied directly, including without reflection symmetry.

## Building one globally defined nearly isometric differential

Use the rank-three Euclidean bundle $E=TM\oplus\mathbb R$ with norm $g\oplus1$, the canonical injection $\theta(X)=(X,0)$, and the metric connection
$$
 \nabla^B_X(Y,s)=(\nabla^g_X Y-s B^\sharp X,\; Xs+B(X,Y)).
$$
The symmetry of $B$ gives $d^{\nabla^B}\theta=0$. By Codazzi its curvature vanishes off the tangential rotation block, where its operator norm on any oriented $h$-orthonormal pair is $|D|\,dA_g/dA_h\le M\delta$. This follows by multiplying the displayed connection, and applies in distributions at the stated regularity. Metric parallel transport has operator norm one independently of $B$.

Cover the round material sphere by the two polar caps of radius $2\pi/3$. Orient the bundle so that the physical initial identification preserves orientation. In each cap take an oriented fiber isometry at the center and propagate it by radial parallel transport, obtaining $U_i:E\longrightarrow\mathbb R^3$. Here $D_B U_i$ denotes the covariant derivative with the trivial Euclidean target connection and the source connection $\nabla^B$. Its radial component is zero. In polar coordinates its angular component on the unit round angular tangent has norm at most
$$
 \frac{M\delta}{\sin r}\int_0^r\sin s\,ds
       =M\delta\tan(r/2)\le k,\qquad k=\sqrt3 M\delta .
$$
Indeed variation across a family of radial paths integrates the curvature on the radial and angular coordinate vectors, conjugated by norm-one transports. This also follows by differentiating the angular connection in radial gauge. For the nonsmooth input use a local $g\oplus1$-orthonormal frame. The connection matrix and its curvature are Hölder continuous, and $d\omega=\mathcal R-\omega\wedge\omega$ is Hölder continuous as a two-form in distributions. Smoothing the skew matrix in a local trivialization gives uniform convergence both of connection and curvature on compact subcharts. Thus the radial formula passes to these inputs. In smooth Cartesian coordinates on each cap its integral form also gives $U_i\in C^{1,\beta}$ for $0<\beta<1-2/p$. One first gets $C^1$ from the continuous curvature formula, and then the Hölder bound from the same formula with uniformly Lipschitz transports along radial subsegments, or by writing those subtransports as products of values of the radial gauge.

Rotate one constant target frame so that $U_N=U_S$ at a chosen equatorial base point. On the overlap $Q=U_NU_S^{-1}$ satisfies $\|dQ\|_h\le2k$. Any point of the overlap is joined to the base point by an equatorial arc and a meridian of total length at most $7\pi/6$. Therefore
$$
 \|U_N-U_S\|\le q,\qquad q=(7\pi/3)k .
$$
Choose a fixed round latitude cutoff $0\le\chi\le1$ which is one on the north-only region, zero on the south-only region, and has derivative norm at most $2$. Such a smooth cutoff exists across the overlap of width $\pi/3$. Define the bundle map $U=\chi U_N+(1-\chi)U_S$, using the native gauge outside the overlap. It differs from either available isometry on the overlap by at most $q$, and $\|D_B U\|_h\le k+2q$. Put $\alpha=U\theta$, now a single globally defined vector-valued one-form. Its exterior derivative has
$$
 \|\star_h d\alpha\|_{\infty}\le 2\sqrt M(k+2q)
$$
because the torsion term vanishes and each $h$-unit vector has $g$-length at most $\sqrt M$.

## Recovering positions and their Gram matrix

R2043 already gives a round Hodge recovery estimate when a global formal frame and its curl estimate are supplied. The preceding construction obtains such a globally controlled approximate frame from the single Gauss residual of the fixed material Codazzi tensor. [R2043](R2043-a-simultaneous-position-projection-on-the-whole-resonant-sphere-and-a-uniform-curl-estimate.md)

Take the exact part $dF$ of $\alpha$ in its round Hodge decomposition, componentwise in $\mathbb R^3$. Equivalently solve $d_h^*dF=d_h^*\alpha$ on the closed sphere and fix the three additive constants by one material base point. There are no harmonic one-forms. Consequently the correction $\alpha-dF$ is, up to a sign, the rotated derivative of the round scalar Green potential of $\star_h d\alpha$. For the unit sphere the gradient norm of the scalar Green kernel at distance $r$ is $(4\pi)^{-1}\cot(r/2)$. Its integral equals
$$
 \tfrac12\int_0^\pi \cot(r/2)\sin r\,dr=\pi/2 .
$$
The same operator estimate holds for vector-valued sources by the triangle inequality. Hence $\|\alpha-dF\|_{h,\infty}\le\pi\sqrt M(k+2q)$. For every tangent vector $v$ and either available nearby isometric gauge $U_i$,
$$
 |dF(v)-U_i\theta(v)|\le A\delta\,|v|_g,\qquad
 A=\sqrt3 M\left[\frac{7\pi}{3}
       +\pi\sqrt{M/m}\left(1+\frac{14\pi}{3}\right)\right].
$$
In particular, when $A\delta<1$, the output is an immersion and
$$
 (1-A\delta)^2g\le F^*e\le(1+A\delta)^2g.
$$
The bound uses the initial metric, the fixed auxiliary round metric and one uniform scalar residual. It is independent of a discretization, of derivatives of the residual, and of the size of the Codazzi tensor. These last quantities can affect the spatial geometry even when the metric estimate is small. The function $F$ is $C^{2,\beta}$ by the Schauder estimate for the round scalar Poisson equation since $\alpha\in C^{1,\beta}$.

Anchoring the initial fiber identification by the actual $(dP_0,N_0)$, with the matching sign of second form, gives $F=P_0$ at $H=H_0$. Indeed that fiber identification is parallel for the realized initial data, hence both gauges agree globally and the exact form $dP_0$ passes through the Hodge projection unchanged. If $H_t$ is continuous in $W^{1,p}$, transport, the residual formula for its angular derivatives and the fixed Hodge operator give continuity of $F_t$ in spatial $C^2$ by using the same estimates in a strictly smaller Hölder exponent. Set the target-frame identifications at the poles continuously and choose the base-point translation continuously. These choices only fix the Euclidean freedom at the flat initial data.

## Recovering the actual second form and the full tube

Suppose now that the inputs have a uniform $W^{1,p}$ bound and residuals $\delta_n\to0$, uniformly in physical time. Choose $0<\gamma<\beta<1-2/p$ and put $\tau_n=\delta_n^{1-\gamma/\beta}$. The cap gauges in fixed local bundle frames are uniformly $C^{1,\beta}$ and the connection matrices uniformly $C^{0,\beta}$ by the radial formula and the Sobolev bounds above. The blended $D_BU$ is $O(\delta_n)$ in $C^0$ and bounded in $C^{0,\beta}$. Interpolation gives $\|D_BU\|_{C^{0,\gamma}}=O(\tau_n)$. The same bound holds for $d\alpha$. The fixed round Schauder estimate for the mean-zero source $\star_h d\alpha$ gives its scalar Green potential in $C^{2,\gamma}$ with norm $O(\tau_n)$. Differentiating once yields
$$
 \|\alpha-dF\|_{C^{1,\gamma}}=O(\tau_n).
$$

To compare frames at first order, in a fixed source frame with connection one-form $\omega_B$ write $L=U-U_i$. On the overlap $\|L\|=O(\delta_n)$ and $\|D_BL\|=O(\delta_n)$. Ordinary derivatives satisfy $dL=D_BL+L\omega_B$ because the target connection is trivial. Thus $\|L\|_{C^1}=O(\delta_n)$ under the stated uniform bound on $\omega_B$, and $\|(U-U_i)\theta\|_{C^1}=O(\delta_n)$ since $\theta$ is fixed. Outside the overlap use the native gauge, which equals $U$.

For an $\mathbb R^3$-valued one-form $\xi$ the notation $(\nabla^g_X\xi)(Y)$ means $D_X(\xi(Y))-\xi(\nabla_X^gY)$, with ordinary Euclidean differentiation in the first term. For $\nu=(0,1)\in E$ the connection formula gives
$$
 (\nabla^g_X(U_i\theta))(Y)=(D_BU_i)(X)\theta(Y)+B(X,Y)U_i\nu.
$$
The oriented normal $N_F$ is the normalized cross product on positive material frames. The estimate $dF-U_i\theta=O(\delta_n)$ shows $N_F-U_i\nu=O(\delta_n)$ since $U_i$ preserves orientation and $\theta$ is isometric on $g$-unit tangents. The true second form is $\mathrm{II}_F(X,Y)=\langle(\nabla^g_XdF)(Y),N_F\rangle$ because any difference of material connections subtracts a vector tangent to $F$. Combining the preceding $C^1$ estimates gives
$$
 \|\mathrm{II}_F-B\|_\infty=O(\tau_n).
$$
The shift of normal multiplies a uniformly bounded $B$. By the Gram comparison the ordered eigenvalues relative to the true $F^*e$ differ by $O(\tau_n)$ from the ordered eigenvalues of $g^{-1}B$. The constants in this paragraph depend on the common Sobolev bound as well as the fixed geometry.

In particular, suppose $\rho>.1D_0$ is fixed, all eigenvalues of $g^{-1}B$ have absolute value $\le k_*<1/\rho$, and for one positive definite symmetric Euclidean matrix $W$, the reconstructed positions and available positively oriented cap normals $n_i=U_i\nu$ satisfy
$$
 n_i\cdot WF-\rho\,n_i\cdot Wn_i\ge c>0
$$
uniformly. The positions stay bounded after fixing the base-point translation by the Gram and diameter bounds of the fixed material domain. For sufficiently small $\delta_n$ the true oriented normals and principal curvatures retain both strict margins. Each offset $F+sN_F$, $|s|\le\rho$, is then immersed with positive weighted support. Projection along the linear flow $\exp(uW)$ to the unit round sphere is a one-sheeted covering, and the offset levels along each orbit are ordered and disjoint. This yields global embedding, fixes the chosen normal as the outward one and proves reach $\ge\rho$. The argument requires the uniform Sobolev, curvature and support assumptions in addition to the scalar residual. [R2034](R2034-a-convex-full-jet-test-for-the-moving-normal-tube.md)

## Consequence for refinement

For actual scalar movies $H^{(n)}_t$ with $H^{(n)}_0=H_0$ on this fixed sphere and fixed full time interval, put $\delta_n=\sup_t\|K-\det(g^{-1}B(H^{(n)}_t))\|_\infty$. Their reconstructed position movies have relative Gram error at most $2A\delta_n+A^2\delta_n^2$ as soon as $A\delta_n<1$. In particular the threshold $\delta_n\le (\sqrt{1+\varepsilon}-1)/A$ suffices for true-space, all-time tolerance $\varepsilon$. R1724 requires the scalar residual to vanish before exact development. This estimate gives positions and a fixed comparison for nonzero residuals all the way down to the desired tolerance.

A constant initial scalar movie has zero residual and zero displacement. A successful application must continue a moving scalar branch, reconstruct its actual spatial embedding and verify the prescribed macro witnesses and reach. A verified spatial $C^2$ neighborhood of R2118 is another way to retain them. No such branch or numerical decrease is asserted by this estimate.

The weak flat compatibility and reconstruction theorem for the exactly vanishing case is also available in [S. Mardare, *On Pfaff systems with $L^p$ coefficients and their applications in differential geometry*](https://www.sciencedirect.com/science/article/pii/S0021782405000814). The explicit nonzero-residual estimate above comes from the two radial gauges and the elementary round Green kernel.
