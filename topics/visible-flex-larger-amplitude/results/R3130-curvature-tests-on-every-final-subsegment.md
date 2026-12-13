# R3130. Curvature restrictions on every terminal subsegment of an obstructing contact ray

**Necessary for failure of descent.** Use R3114 on the physical initial metric $g$ and moving metric $h$, both induced by spatial $C^2$ embeddings. Retain its support condition on the double contacts. If the positive full peak $E<1$ admits no strictly descending first variation, a segment of R3114 from a double contact to a same-sign isotropic contact must satisfy the following additional tests.

Use $g$-arclength $0\le s\le L$ from the double end. The sign is $\sigma$, the constant squared longitudinal stretch is $\lambda=1+\sigma E$, and the transverse stretch $a$ goes from $\sqrt{1-\sigma E}$ to $\sqrt\lambda$. Write $K_g,K_h$ for the Gaussian curvatures at the same label. Define

Sign | $d$ | $P$
---|---|---
$+$ | $a$ | $\lambda(a^2 K_h-K_g)$
$-$ | $1/a$ | $K_g/a^2-K_h$

For **every** $0\le r<L$ one has
$$
 \int_r^L(s-r)^2 P(s)\,ds\ \ge\ \int_r^L(s-r)^2 |d'(s)|^2\,ds>0 .
$$
For $r=0$ the right side exceeds $4|d(L)-d(0)|^3/(27\max |d'|)$. In particular at the isotropic end
$$
 \sigma (K_g-\lambda K_h)\le0 .
$$
Since $K_h\le0$ along a straight line on the surface, the positive sign requires negative initial curvature somewhere on **every** terminal subsegment. These are conditions on actual positions even in a nonanalytic limit. Without the support assumption the same inequalities hold on any such saturated segment if it occurs.

**Comparison with the far end free.** R3114 makes the segment a geodesic for both metrics. Its tangent and the positive $g$-unit perpendicular $e$ diagonalize $h$ relative to $g$ by saturation. The fields $e$ and $e/a$ are parallel for $g,h$ respectively. At $L$, all first derivatives of $h-\lambda g$ vanish. Indeed each constant-coordinate quadratic evaluation is one-signed and zero there. Thus the connections agree at that end.

Vary the material curve by the field $f e$, $f(0)=0$, allowing the other end to move. The energy difference for $h-\lambda g$ has sign $-\sigma$ on every curve and vanishes on this one. Its second variation, with the one-half convention for energy, gives
$$
 \sigma\int_0^L \left\{((af)')^2-\lambda K_h a^2 f^2
      -\lambda (f')^2+\lambda K_g f^2\right\}\,ds\le0.
$$
The boundary accelerations cancel by the connection equality and $h=\lambda g$ at $L$, with the starting point fixed.

Here is a direct justification at the stated regularity. Choose a material variation using any smooth auxiliary exponential and a piecewise $C^1$ field. In either embedding write its image $Z_\epsilon=Z+\epsilon U+\epsilon^2 V/2+o(\epsilon^2)$ uniformly, with the first-order expansion also in piecewise $C^1$. In the energy increment integrate the cross term with $Z'$ by parts before using the second-order expansion. This gives the boundary term $[Z'\cdot V]$ and the integral of $|U'|^2-Z''\cdot V$. Since $Z''$ is normal and the normal part of $V$ is the second form on the variation field, the Gauss determinant identity gives exactly the displayed index terms. The tangential acceleration in the boundary term uses only the connection and the material variation. No differentiated second form is needed.

For $\sigma=+$ use $f=(s-r)_+$. After subtracting $f^2(a')^2$ the derivative terms on the tail are the derivative of $(s-r)(a^2-\lambda)$, with zero boundary difference. For $\sigma=-$ use $f=(s-r)_+/a$ and divide the signed inequality by $\lambda$. The corresponding derivative is that of $(s-r)(a^{-2}-\lambda^{-1})$. This proves both bounds. Each tail has nonconstant $a$ since the interior has no isotropic contact. The end test follows by continuity. Finally let $\Delta=|d(L)-d(0)|$, $H=\max |d'|$ and $b=\Delta/(3H)$. On $[b,L]$ the change is at least $2\Delta/3$. Apply Cauchy–Schwarz with $\int_b^L s^{-2}ds<1/b$.

Failure of these tests for all candidate segments therefore gives the R3114 descent and compact-family version under the same support hypothesis. No uniform cumulative gain on the target movie is assumed.
