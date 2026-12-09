# An outward annular lid with a fixed shallow shell and a same-phase material test

Consider a smooth rotational lid $y=u(s)$, $0\le s\le R$, with a flat collar at its rim, $u(R)=0$, $0\le u\le h$. Reflecting the height of an inward lid in its rim plane leaves its metric and the absolute principal curvatures unchanged. This choice places the active annulus above the stationary shell. The following two estimates can be used independently on a new fixed film. They do not assume an actual large-amplitude solution.

**Reference closure.** Suppose the two absolute principal curvatures of the complete radial graph are at most $1/\rho$. Choose a smooth convex solid of revolution $K$ in $s\le R+\eta$, $-\rho-H_0\le y\le-\rho$, with horizontal top disk extending strictly beyond $R$, bottom planar around the axis and a smooth short side join. It suffices to choose a convex plane meridian with flat ends and smooth nonnegative turning; all its unspecified corner radii may be small. On $\partial(K+\rho B)$ replace the concentric top disk of radius $R$ by the given lid. The open planar collars make this a smooth compact sphere.

The normal offsets of the graph with $|t|<\rho$ are graphs over the same disk. Indeed if $\nu=u'/\sqrt{1+u'^2}$ the new radius is $s-t\nu(s)$, with derivative $1-t\nu'(s)>0$, and both endpoints fixed. At fixed offset radius the height derivative in $t$ is $\sqrt{1+u'^2}>0$. Every such graph lies strictly above $-\rho$. The other offsets are the retained portions of $\partial(K+(\rho+t)B)$. Over $s\le R$ the only retained portion is the lower boundary, which lies at or below $-\rho$ provided the convex meridian is chosen with its entire vertical side and rounded corner joins outside $s=R$ and its bottom disk extending beyond $R$. This stronger choice is available with arbitrarily small $\eta,H_0>0$. The retained outer-lid collars and side lie at radii $>R$ at every positive parallel distance: their radial outward normal components are nonnegative. The surfaces for distinct offsets therefore stay disjoint, and each offset is embedded. This gives reach at least $\rho$ for the assembled reference.

Top--top, top--shell and shell--shell chords respectively give
$$
 D\le\max\left\{
 \sqrt{4R^2+h^2},\
 \rho+\sqrt{(2R+\eta)^2+(h+\rho+H_0)^2},\
 2\rho+\sqrt{4(R+\eta)^2+H_0^2}
 \right\}.
$$
The middle estimate writes a shell point as a point of $K$ plus a vector of length at most $\rho$. For example $R=1,\rho=0.4,\eta=0.001,H_0=0.01,h\le2.3$ give $D<3.78$. This is a sufficient closure conditional on the real new radial profile's height and focal bounds. Conversely, on an inward construction, wherever a retained vertical wall of radius $S$ is present, its inward $\rho$-ball excludes other points of the lid at that same height with $S-2\rho<s<S$. These restrictions on lateral motion need separate assessment when changing the orientation or the shell.

**Material witness at a finite phase.** Let $X(s,\theta)$ be an actual embedded annulus at one frozen radial metric and use the compensating rotation at the outer circular port. Let $\bar X$ be the average of any material latitude with respect to its angular clock. Write its horizontal vector as $Bv$, with $v$ a unit horizontal vector. Suppose two stationary shell marks are $\pm Av$ at a common height relative to the rim axis. Write $H$ for the signed height of $\bar X$ relative to those marks. At phase $\pi$ the centroid is $-Bv$ at the same height. A uniform error bound after any rigid alignment also bounds the centroid error by integration. For any $0<p<1$ use weights $p$ for the centroid and $(1-p)/2$ for each mark. Orthogonal Procrustes after subtracting the two means yields
$$
 \delta_{\rm mat}^2\ \ge\
 2(1-p)\left[
 A^2+p(B^2+H^2)
 -\sqrt{\{A^2+p(H^2-B^2)\}^2+4p^2B^2H^2}
 \right].
$$
In the two-dimensional plane spanned by $v$ and the vertical direction the cross covariance, after division by $1-p$, is $A^2vv^T+p(-B,H)^T(B,H)$, writing the two vectors in these coordinates as a column and a row. Its determinant is $pA^2H^2$ and its nuclear norm is the displayed square root. The third direction contributes zero. The resulting lower bound holds for both components of $O(3)$. For example if a genuine phase has $A=1.4$, $H=1.45$, $B=1.5$, $D_0\le3.8$, then $p=0.37$ gives $\delta_{\rm mat}>1.1644>0.30D_0$. These sample dimensions describe a sufficient test, not measured motion.

For a complete angular sample or measure invariant under $\theta\mapsto\theta+\pi$, put $e=(X+X_\pi)/2-\langle X\rangle$, $o=(X-X_\pi)/2$, where $X_\pi=X(s,\theta+\pi)$ before ambient compensation. With $E=\langle ee^T\rangle$, $O=\langle oo^T\rangle$ the same bound is
$$
 \delta_{\rm mat}^2\ge 2\operatorname{tr}(E+O)-2\|E-O\|_* .
$$
The mean cross term vanishes under the half turn, and a fixed ambient compensation leaves the minimized norm unchanged. If $E,O$ both dominate $mvv^T$, the lower bound is at least $4m$ by subtracting that matrix and using the trace norm triangle inequality. The finite marks can track motion generated on the active annulus even when a tiny inner port confines its rigid cap. [Meridian upper bound and small-port confinement](R940-a-flat-port-with-radius-below-the-reach-traps-one-entire-side-of-a-closed-sphere-in-its-own-radius-ball.md).