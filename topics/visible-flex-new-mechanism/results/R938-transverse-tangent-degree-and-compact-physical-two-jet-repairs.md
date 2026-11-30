# The transverse tangent, the material boundary degree and two-jet repairs on the R938 bridges

At vertex 4711 the two measured target-normalized tangents have least singular value 0.023910688663666666. The material time, azimuth and six derivatives are given in the experimental note for run 46361396509. A small coefficient step can improve the tangents at this single mark while moving the region of high curvature into a neighboring angle. Both the bounding material loop and the interior neighborhoods enter the following construction.

## A continuous obstruction for a fixed small support

Let $T=X_s$ and $C=X_\phi$ on a closed material rectangle contained in one free bridge. Suppose $C$ is nonzero throughout and that some fixed vector $a$ is nowhere parallel to it. Define
$$
 g_1=|C|^2(T\cdot a)-(T\cdot C)(a\cdot C),\qquad g_2=(C\times a)\cdot T .
$$
The vectors $|C|^2a-(a\cdot C)C$ and $C\times a$ are orthogonal and span $C^\perp$. Hence $g=(0,0)$ exactly when $T,C$ are dependent. If $g\ne0$ on the boundary and its winding about zero is nonzero, a zero lies in the rectangle. Otherwise $g/|g|$ on the disk would continuously extend a circle map of nonzero degree. For a corrected surface with the same boundary tangents the conclusion applies provided the same $C\ne0$, $C\nparallel a$ hypotheses continue to hold in its interior. A changing chart for $C^\perp$ requires its own transition check.

A finite polygonal boundary sweep by itself does not give the degree of the true loop. For example, on each parameter subarc with initial value $v$ it suffices to bound the entire variation of $g$ strictly below $|v|$. The curve and its endpoint chord then stay in the same simply connected disk missing the origin, so they have the same contribution to the winding. Bounds on the first derivatives of $g$ use only the two tangents and the three second derivatives of $X$. In the accompanying experiment there are two sampling grids through and beyond each support, and each reports the sampled minimum and largest edge turn. No continuous derivative enclosure is asserted. Larger supports, offsets in the normal direction and a correction spanning both full bridges remain available. A fixed-boundary obstruction in a particular chart is not a statement about every possible shell or prescribed metric.

## Prescribing the material two-jet of the physical field

Fix an actual regular mark in the interior and its target scale factors $m,D$. Compute the singular-value decomposition of $[X_t/m,X_\phi/D]=U S V^t$. Change the singular values to prescribed positive values in a chosen interval while retaining $U,V$. Restore the two original material scale factors to obtain new physical tangents. Their oriented plane is the original one. As a separate trial, rotate both new tangents by a prescribed angle about the **new angular tangent**. This keeps the point and turns its unit normal by that same rotation. The zero-tilt trial keeps its original position and oriented normal exactly in real arithmetic, and therefore keeps every nonlocal ball test with another unchanged point and unchanged source normal at the two centers.

Write $A$ for the old physical tangent matrix and $B$ for the new one, let $J=B^t B$, and let $n,b$ be their respective unit normals. Take the old second form $L_{ij}=n\cdot X_{ij}$ and the old tangential projection coordinates $\Gamma_{ij}=(A^t A)^{-1}A^tX_{ij}$. Diagonalize $J^{-1/2}LJ^{-1/2}$. Clip its real eigenvalues to $[-K,K]$ and conjugate back by $J^{1/2}$ to obtain $L'$. Choose
$$
 X'_{ij}=B\Gamma_{ij}+b L'_{ij}.
$$
At that mark the prescribed first form is then $J$, and the absolute principal curvatures are at most $K$. This construction works at repeated eigenvalues. Positive singular values and the chosen phase convention keep the prescribed orientation.

Let $x=s-s_0$, $y=\sin(\phi-\phi_0)$. If the radial variable in the original polynomial data is a clock $s(t)$ with $s_t>0$, convert the desired tangent and second-derivative differences using $\Delta_s=\Delta_t/s_t$, $\Delta_{ss}=(\Delta_{tt}-s_{tt}\Delta_s)/s_t^2$, $\Delta_{s\phi}=\Delta_{t\phi}/s_t$. The correction is
$$
 \left(1-x^2/h_s^2\right)_+^4
 \left(1-2(1-\cos(\phi-\phi_0))/h_\phi^2\right)_+^4
 \left(\Delta_s x+\Delta_\phi y+
 \tfrac12\Delta_{ss}x^2+\Delta_{s\phi}xy+\tfrac12\Delta_{\phi\phi}y^2\right).
$$
The multiplier has value one and zero gradient at the center; the polynomial has zero constant. The first and second jets therefore change by exactly their specified differences. Both supports have zero traces through order three at their external boundaries. The formula is periodic in the original material angle and keeps every hard-end jet when the support is contained in the free region. Disjoint supports give simultaneous prescriptions at their centers. In the finite solver a fractional step is a physical affine interpolation between these two-jets, so claims for the full center correction cannot be transferred to a fractional step without measurement.

The source uses the same three-dimensional corrected surface at every phase and rotates it by the original rigid phase action, with the original stationary completion and fixed material tensor. It compares multiple radial and angular supports, spectral floors, and genuine positively and negatively tilted tangent planes. The two grid resolutions include the full original geometry meshes, the interior and transition of every selected support and a layer beyond its boundary. Separate actual full-model tests reselect opposite faces and both normal-ball signs. The compact candidates and the independent fixed-floor finite-curvature cone steps are spatial proposals; an improvement at a repaired center does not imply improved curvature between centers, a qualifying metric, or an embedded closed shell.
