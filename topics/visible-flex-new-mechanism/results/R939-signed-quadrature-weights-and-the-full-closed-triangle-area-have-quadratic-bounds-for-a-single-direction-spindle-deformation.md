# Full quadratic bounds for the area of a single-direction spatial deformation

Let $X$ be a regular material surface, let $e$ be a fixed unit vector, and let $Y=X+f_c e$, where $f_c$ depends linearly on a coefficient vector $c$. At a material point put $n=X_1\times X_2$ and let $D$ have columns
$$
(f_j)_1 e\times X_2+(f_j)_2 X_1\times e .
$$
The new area vector is exactly $n+Dc$. For a triangle with three moving vertices use $n=((X_1-X_0)\times(X_2-X_0))/2$ and use the two corresponding differences of $f_j$ in $D$, with the same factor $1/2$. Both formulas hold at finite amplitude.

For a quadrature rule with real weights $w_i$ and nonzero base area vectors $n_i$, define
$$
 b=\sum_i w_i D_i^\top \hat n_i,\qquad
 Q_\pm=\sum_i\frac{(\pm w_i)_+}{2|n_i|}D_i^\top D_i.
$$
Then the full weighted area of any finite coefficient vector is enclosed by
$$
 A(0)+b^\top c-c^\top Q_-c\ \le\ A(c)\ \le\ A(0)+b^\top c+c^\top Q_+c .
$$
The norm support inequality supplies the lower bound per element. The arithmetic–geometric mean applied to $|n+Dc|^2$ and $|n|^2$ supplies the upper bound. Multiplication by a negative weight reverses their order. The additive area of any fixed hard component is carried through both sides. Division by the fixed positive reference area produces the same formulas for a relative area difference.

With nonnegative weights $A(c)$ is convex. This includes the exact material area integral with positive surface density, provided the displayed integrals exist. It also includes the full closed piecewise-linear area and the positive trapezoidal rule in the retained spindle layouts. The two quadratic bounds apply unchanged to composite Simpson rules on nonuniform radial stations where some weights can be negative. A tolerance interval on each finite reading can be imposed using two convex quadratic inequalities. A low-rank square root of each $Q_\pm$ gives one Lorentz cone per active inequality. The lower Taylor support and the upper bound meet to first order at the base. Tight tolerance windows can exclude valid coefficients because of their second-order gap, so physical trials retain their separate full-area readings.

For an area target on one such surface, fix positive $\gamma$ and set $v(c)$ equal to the room remaining below the upper target after the constant and linear terms. When $Q_+=R^\top R$, the cone
$$
 \big\|(2\sqrt{\gamma}Rc,\ v(c)-\gamma)\big\|_2\le v(c)+\gamma
$$
is equivalent to $c^\top Q_+c\le v(c)$. The same construction applies to the lower-target inequality with $Q_-$.

In the bounded spindle calculation the physical basis has compact quintic controls in $|z|$, first and last three radial controls zero, an angular Fourier expansion in physical bearing, and a radial cutoff identically zero on a cylinder about the vertical axis. The candidate maps are $P\mapsto P+f_c(P)e$. The univariate derivative along each line parallel to $e$ is $1+\partial_e f_c$. A positive global lower bound and the bounded displacement make each line map a bijection and the ambient map a global $C^2$ diffeomorphism. For vertical $e$ the complete radial derivative control differences bound $|\partial_e f_c|$. For horizontal $e$, with cutoff supported at radius at least $r$ and equal to one from $R>r$, the Fourier coefficient of angular frequency $m$ costs at most $15/(8(R-r))+|m|/r$. The resulting rational bound is independent of sampled surface positions. Each proposed change is supported below a fixed positively separated height of the true upper cap and above the full lower shoulder. Signed area, both material spectral branches, principal curvatures, the complete closed mesh spectra and both ordered ball tests can consequently be evaluated on the same physical deformation. Certification of the finite quadrature expressions alone leaves the quadrature-to-smooth-surface error and the all-time common-metric and normal-tube conditions open.
