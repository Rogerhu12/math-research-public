# R853. An exact midpoint chord bound for the whole Enneper core

This is an exact geometric input for the new R851 closed-shell construction. It pays all ordered core–core pairs for the surface-normal ball inequality. It does not pay a core–shoulder pair, a shoulder–bottom pair, the normal cone of the boundary of a disk considered in isolation, or a complete closed-shell reach bound. The old analytic flat-shoulder obstruction remains registered in R731 and is not re-proved here.

## 1. The actual embedding and its entire chord

Write the horizontal plane as one complex coordinate and take
$$
 F(z)=\left(z-\frac{\bar z^3}{3},\ \Re z^2\right),\qquad |z|\le T.
$$
The first component represents two real Cartesian coordinates. For a real tangent vector represented by a complex number $e$,
$$
 DF(z)e=(e-\bar z^2\bar e,\ 2\Re(ze)),\qquad |DF(z)e|=(1+|z|^2)|e|.
$$
This identity follows by expanding the horizontal squared norm and using $4(\Re ze)^2=2|ze|^2+2\Re(z^2e^2)$. Thus the exact metric is $(1+|z|^2)^2|dz|^2$.

For any two actual material points $z,w$ put $d=z-w$ and $m=(z+w)/2$. The complete cubic difference gives
$$
 F(z)-F(w)=DF(m)d-\left(\frac{\bar d^3}{12},0\right).
$$
In particular,
$$
 |F(z)-F(w)|\ge\left(1+|m|^2-\frac{|d|^2}{12}\right)|d|
 \ge\left(1-\frac{T^2}{3}\right)|z-w|.                 \tag{1}
$$
Only $|d|\le2T$ and $|m|^2\ge0$ were used in the last inequality. The usual horizontal-projection estimate $1-T^2$ loses the vertical component. Formula (1) retains the full three-dimensional position and stays positive for every $T<\sqrt3$.

For $0<T\le\sqrt3$, the global lower Lipschitz constant in (1) is sharp. At $z=T,w=-T$, both real, the vertical difference is zero and the horizontal difference is $2T(1-T^2/3)$. Therefore the closed material disk is an embedded surface with boundary for $0<T<\sqrt3$. At $T=\sqrt3$ the distinct boundary points $\pm\sqrt3$ have the same image $(0,3)$; every larger disk contains these points. No numerical grid or limiting interpolation enters this conclusion.

## 2. Every ordered core–core normal-ball test

Throughout this section assume $0<T<\sqrt3$ and take distinct $z,w$ in the closed material disk. For $|e|=1$ the exact second derivative is
$$
 D^2F(z)[e,e]=(-2\bar z\bar e^2,\ 2\Re e^2),\qquad
 |D^2F(z)[e,e]|\le2\sqrt{1+T^2}.                       \tag{2}
$$
Let $N_w$ be either unit surface normal at $F(w)$. The straight material segment from $w$ to $z$ lies in the disk. Since $N_w\cdot DF(w)d=0$, Taylor's integral identity and (2) imply
$$
 |N_w\cdot(F(z)-F(w))|
 \le\int_0^1(1-s)\,2\sqrt{1+T^2}\,|d|^2\,ds
 =\sqrt{1+T^2}|d|^2.
$$
Combining this with (1) proves the full ordered-pair inequality
$$
 \frac{2|N_w\cdot(F(z)-F(w))|}{|F(z)-F(w)|^2}
 \le\frac{2\sqrt{1+T^2}}{(1-T^2/3)^2}=\frac1{\rho_T},
 \qquad
 \rho_T=\frac{(1-T^2/3)^2}{2\sqrt{1+T^2}}.            \tag{3}
$$
It includes the limit of arbitrarily close distinct points and both signs of the normal. Equivalently, for every $0<r\le\rho_T$, neither open ball of radius $r$ centered at $F(w)\pm rN_w$ contains any other core point. This follows directly by expanding $|F(z)-F(w)\mp rN_w|^2-r^2$; no theorem about an unexamined boundary normal cone is invoked.

For the proposed larger input $T=3/4$, (3) gives the exact rational value
$$
 \rho_{3/4}=\frac{169}{640}.
$$
At $T=4/5$ it gives $3481/(2250\sqrt{41})$. For every $T\le1$, the common bound $\rho_T\ge2/(9\sqrt2)$ also follows immediately from the numerator and denominator in (3). These constants leave substantial room for the separate shoulder and closing-cap geometry. They do not assert that this room has been spent successfully.

## 3. Scope in the continuous moving closed shell

For the rotation-conjugate material family
$$
 F_\alpha(s,\phi)=R_z(\alpha)F(se^{i(\phi-\alpha)}),
$$
the intrinsic metric above is independent of $\alpha$. As an unlabelled set, the complete core at time $\alpha$ is the rigid rotation $R_z(\alpha)F(\{|z|\le T\})$. Its entire ordered-pair normal-ball inequalities are therefore exactly (3) for all $\alpha$, not merely for several sampled angles.

A complete shell containing this core must still supply every other ordered pair, all physical seams, the stationary marked region, and its full common-metric transition. The geometric set of a disk has boundary normal directions beyond the two surface normals; (3) alone is not stated as the reach of that isolated closed subset. In the proposed closed shell, the core points carry the actual surface normals appearing in (3), which is precisely the part of the global normal-ball test proved here.

The initial small-speed quintic shoulder considered during R851 has a separate large normal-curvature defect near its core end. Enlarging the core using (1)–(3) does not repair that shoulder. R851 must replace it by an actual low-curvature shoulder and then pay the full mixed-region geometry, the whole-image displacement relative to the diameter, and the full metric equations. No nonzero-angle large-amplitude completed shell is claimed in this note.
