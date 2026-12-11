# Physical Gram variation in the two-ended control space and a corrected finite-stroke audit

**Status: proved within the stated scope.**

For the four full-angular transfers of R1748 there is a direct derivative of the developed position, its actual Gram components and its principal curvature along every retained meridional control. The derivative uses two ordinary integrals in the physical frame. It includes the response of the fitted rigid alignment of the two independently developed interfaces. The resulting four original finite searches improve the world-coordinate errors with the true axial speed, while leaving substantial discrepancies on the two sides of the hemisphere.

## Developed position and its variation

Use the fixed metric $g=E\,dx^2+2F\,dx\,dq+G\,dq^2$ of one actual R1736 input. On a meridian the developed position is $P$ and its frame is $(U,V,N)$. Here $P_x=U$, $U\cdot U=E$, $U\cdot V=F$, $V\cdot V=G$, and $U\times V=\sqrt{EG-F^2}\,N$. Denote by $l,m,n$ the full covariant second form used in this development. The $x$-frame ODE is the Gauss-Weingarten equation along that single direction. The actual derivative $P_q$ can differ from $V$ while the Gauss equation on the annulus has residual.

Fix each physical end germ and vary the meridional controls inside the kernel of all right-hand transfer rows. The two normalized Codazzi transport rows are linear in those controls, so their variations in $l,m,n$ are furnished by the same transfer matrices. For each fixed longitude the two frame triples realize precisely the same first metric, so their first variation is represented by a unique infinitesimal rotation $w$ in world coordinates. Differentiating the meridian equations for $U$ and $V$ gives
$$
 w_x\times U=\dot l N,\qquad w_x\times V=\dot m N .
$$
The unique solution and the actual position derivative are
$$
 w_x=\frac{\dot m U-\dot l V}{\sqrt{EG-F^2}},\qquad
 \dot P_x=w\times U .
$$
Both $w$ and $\dot P$ start at zero on the appropriate fixed bounding germ. The formulas hold in either direction of integration. In particular the two remaining physical Gram derivatives are
$$
 \partial (U\cdot P_q)=(w\times U)\cdot P_q+U\cdot\partial_q\dot P,\qquad
 \partial (P_q\cdot P_q)=2P_q\cdot\partial_q\dot P .
$$
No differentiation of a meridian shooting solution with respect to every coefficient is necessary. Actual curvature sensitivity follows using $\partial U_q=\partial_q(w\times U)$, $\partial P_{qq}=\partial_{qq}\dot P$ and $\partial U_x=w\times U_x+\dot lN$. For a simple normalized generalized eigenpair $(\lambda,\xi)$ of the actual first and second forms, $\dot\lambda=\xi^T(\dot{II}-\lambda\dot I)\xi$.

For the independent rigid alignment, assemble centered interface positions and one quarter of the normals, using row vectors. Let $A$ be the stack from the waist and $P=BR$ the optimally rotated stack from the pole. At a regular optimum $S=P^TA$ is symmetric. If the raw right stack varies by $\dot B$ and the rotation varies by $\dot R=R\Omega$, then
$$
 \Omega S+S\Omega=M-M^T,\qquad M=(\dot B R)^T A+P^T\dot A .
$$
Solving on skew matrices gives the aligned derivative $\dot A-\dot B R-P\Omega$. Translations were already eliminated by centering. These formulas concern the actual physical objective, and permit the signed Gauss transport discussed in R1601 without demanding small pointwise Gauss as the numerical objective.

## What exact Gram would imply for the predicted angular frame

At a point where the actual Gram equals $g$, both $P_q$ and $V$ have the same projection on $U$ and the same transverse length $v=(G-F^2/E)^{1/2}$. Write $T=(V-(F/E)U)/v$. There is an angle $\phi$ with $P_q=(F/E)U+v(\cos\phi\,T+\sin\phi\,N)$. If the Gram equals $g$ on an open region, the tangential part of $U_x$ in both surface frames uses the same Christoffel symbols. In the normal plane to $U$ its developed coefficients are $(c,l)$ in $(T,N)$, where $c=\Gamma^q_{xx}v$. Projection onto the actual transverse tangent therefore gives
$$
 c\cos\phi+l\sin\phi=c .
$$
For $\sin(\phi/2)\ne0$ this is $l\cos(\phi/2)=c\sin(\phi/2)$, and the actual meridian normal coefficient is $-l$. On the branch $\phi=0$ it is $l$. Thus a continuous departure from the predicted angular frame at a previously matched latitude requires $l=0$ at the departure point. Raw Gauss residuals of an arbitrarily prescribed second form and the measured Gram of its developed positions are distinct tests.

## Frozen audit and original direct optimization

The four original R1748 ZIPs were verified against their original SHA-256 digests. The new run restored the original selected meridional and polar coefficients and set the actual waist axial speed before constructing the world developer. No original optimization was repeated. For the two finer words, the exactly known opposite map's waist-side Gram error then dropped from roughly $.09$ to less than $1.18\times10^{-9}$. The independent polar-side error stayed below $9.7\times10^{-9}$.

New damped Gauss–Newton steps directly used the two physical Gram components, the full interface position and normal, and a penalty on actual principal curvature. Composite Simpson integration of the variational formulas, including midpoint frames, gave physical directional Jacobian errors below $1.5\times10^{-7}$ against independent centered position differences. The fine $.55$ word at the half turn reduced its combined RMS objective from $.02072$ to $.00854$. Its final independent maximum waist and polar Gram errors were $.04650$ and $.03846$, and the interface position and normal gaps were $.02460$ and $.03936$. The actual estimated curvature maxima both exceeded $3.14$. The best world positions here still fail the required metric accuracy, and the two separated interface placements do not supply a closed realization.

The [frozen-axis and original direct-fit record](../notes/2026-12-11-r1752-actual-gram-control-returns.md) identifies every source, return and diagnostic.
