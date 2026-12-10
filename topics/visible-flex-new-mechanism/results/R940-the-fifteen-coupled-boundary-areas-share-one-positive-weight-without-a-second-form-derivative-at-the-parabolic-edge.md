# Recover all fifteen signed areas from one positive interior weight

Use the [six fields](R940-the-six-simultaneous-angular-and-translational-coordinates-of-an-infinitesimal-bending-share-one-boundary-convex-combination.md) $U=(\omega,t)$ on the positive disk and suppose their **prescribed boundary trace** is piecewise $C^1$ (rectifiability suffices). Require a horizontal reference plane at height $h$ strictly below the disk, with $N\cdot X^h>0$ everywhere, $X^h=X-h e_3$. For example use strict exposure against all other rim points, strict interior support, the minimum attained at the rim and half-turn symmetry: first take the midpoint of a lowest reflected pair, then lower the midpoint slightly by compactness. No derivative of either shape coefficient at the parabolic edge from the cap side is assumed.

With $d\omega=D\,dX$ in the interior, define $d\mu=(-\det D)dA\ge0$. Then $\mu$ has finite mass. For arbitrary constant pairs $a,b$ and $c,d$, $f=a\cdot\omega+b\cdot t$, $g=c\cdot\omega+d\cdot t$,
$$
 \oint f\,dg=-\int N\cdot[(a+b\times X)\times(c+d\times X)]\,d\mu.         \tag{1}
$$

## Why the rim integral really suffices

For the two horizontal components of $t^h=t+h\,\omega\times e_3$, the bracket on the right of (1) is $(Z-h)N\cdot X^h$, $Z=X_3$. It has a strictly positive minimum. This remains true in an open neighborhood of the pair in coefficient space. For each of those projections the interior Jacobian is exactly the negative of this bracket times the density of $\mu$ by the two differential identities. In particular it has just one sign.

The [degree identity away from the boundary curve](R940-the-vertical-rotation-and-translation-loop-on-a-true-mouth-can-have-no-negative-winding-and-must-cover-the-pole-twice.md) applies. No interior Jacobian mass lies over the boundary image: locally the $W^{1,2}$ map agrees on countably many pieces covering almost all points with Lipschitz maps, with the same derivatives there. To see the decomposition, cut off on a slightly larger chart. On the Lebesgue points where the centered maximal function of the gradient norm is at most $n$, the map is $C n$-Lipschitz by telescoping the averages on dyadic balls and comparing the two outer averages by Poincaré. These sets exhaust almost every point. Apply coordinatewise Lipschitz extension, equality of weak derivatives almost everywhere on equality sets, and the area formula on each piece; a rectifiable curve has zero planar measure.

The integral of winding over the plane equals $\oint f\,dg$ for the given rim. For instance, on almost every vertical line $f=u$ the winding as a function of vertical coordinate is the sum of the signed crossings below that coordinate, with sign of the horizontal velocity. The total number of crossings is integrable in $u$ by the one-dimensional area formula. Vertical integration gives the negative sum of the signed heights, and integration in $u$ gives $-\oint g\,df$. Reparameterize the trace by arclength if needed. Thus the interior signed Jacobian integrates to this finite quantity by the one-sign degree identity. The positive bracket lower bound gives finiteness of $\mu$. Both sides of (1) are now bilinear in the coefficient pairs and agree on an open set, so agree for all pairs.

This argument also applies with a continuous weight in the two projected variables on the open set, by the weighted degree formula. For polynomial weights the equality extends by polynomial continuation: for each integer $k\ge0$ replace the left side by $\oint f^{k+1}dg/(k+1)$ and the integrand on the right by $f^k$ times that in (1). This supplies tests of restricted parts of the six-field data in addition to total areas.

## Physical margins

For cyclic $(i,j,k)$ put $W_i=-\oint\omega_j d\omega_k$, $I_i=\oint\omega_i dt_i$, $R_i=(\sum_j I_j)/2-I_i$. Then
$$
 W_i=\int N_i\,d\mu,\qquad R_i=\int X_i N_i\,d\mu .
$$
In particular both $R_1,R_2$ are nonnegative under the supported vertical mirrors. Define
$$
 S_h=\tfrac12\sum_i I_i-hW_3,\qquad
 A_h=-\oint t^h_1 dt^h_2.
$$
For any $h$ with nonnegative support $N\cdot X^h$ (now allowing equality), $S_h=\int N\cdot X^h\,d\mu$ and $A_h=\int(Z-h)N\cdot X^h\,d\mu$. Thus
$$
 (Z_{\min}-h)S_h\le A_h\le(H-h)S_h.                             \tag{2}
$$
Here $H$ is the highest point. This is a polar-height test using only areas from a single traversal of the physical rim. Moreover $A_h=A_0-h(I_1+I_2)+h^2 W_3$ by direct expansion. The quadratic terms cancel in both inequalities (2), so checking endpoints covers any whole allowed interval of $h$.

For a filled disk of horizontal bounds $|X_i|\le U_i$ and anchored mirror intercept $a_i$ at height $Z_i$, horizontal reflection also gives
$$
 \tfrac12\sum_j I_j-Z_i W_3\ \ge\ (a_i/U_i)\,R_i\qquad(i=1,2).
$$
Indeed compare the support against both actual intercept points and integrate $a_i|N_i|\ge a_i X_i N_i/U_i$. These are necessary conditions, with no sufficiency assertion. A boundary with unproved regularity must first satisfy the hypotheses above.
