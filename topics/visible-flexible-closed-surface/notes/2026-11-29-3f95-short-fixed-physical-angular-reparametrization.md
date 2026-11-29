# Exact material reparametrization at both fixed physical rims

Session Astra-visible-flex-3f95e8ce-20261129. The construction applies to a literal finite joining field such as the complete gentle/native bridge or its two-boundary Hermite counterpart. Its prescribed rotational target $g=e(s)\,ds^2+g_0(s)\,du^2$ is kept fixed.

## A global map that preserves the physical family

Use $t=s/L$ in the joining strip and let $B_i$ be its open clamped quintic B-spline basis after the first and last three controls have been omitted. For any stored binary64 numbers $c_{ij}$ define, exactly,

$$b(s,w)=\sum_{i,j} B_i(t)c_{ij}\frac{\sin(3jw)}{3j},\qquad \Phi(s,w)=(s,w+b(s,w)).$$

The quotient by $3j$ in this formula is rational division of the stored number. The basis is nonnegative and its sum is at most one. If $C=\max_i\sum_j|c_{ij}|<1$, then $1+b_w\ge1-C>0$ on the complete strip. Each angular map has degree one on the periodic circle and is therefore a global diffeomorphism. The basis omissions give $b=b_s=b_{ss}=0$ at both boundary circles, including every angular derivative needed for two-jet matching. The resulting $\Phi$ and its inverse have the identity two-jet there. The map is $C^4$ and commutes with the threefold periodicity and reflection. The whole patch maps onto itself.

For any genuine reference joining field $F(s,w)$ set $Y=F\circ\Phi^{-1}$. For each phase apply the same angular material translation and ambient placement that were applied to the old reference. Its joining image as a point set is exactly the old joining image at that phase, and both rim jets remain those of the old field. All other physical pieces, including the actual held set, retain their original material parametrization. Consequently the complete family's images, Euclidean and held Hausdorff distances, diameter, embeddedness, support, actual curvature and reach are unchanged whenever these have been established for the source. This implication makes no shape assertion beyond what was paid on that source.

## Actual metric and an invariant of this angular change

Write $V=F_s$, $U=F_w$, and $E=|V|^2$, $F_c=V\cdot U$, $G=|U|^2$. At the new material point $(s,w+b)$ the actual Cartesian first derivatives of $Y$ are

$$Y_u=U/(1+b_w),\qquad Y_s=V-b_sU/(1+b_w).$$

Thus the complete normalized Gram matrix can be evaluated on the original parameter domain without inversion, since the new target depends only on the unchanged $s$. There is an independent check at prescribed new material coordinates by inverting the increasing angle and evaluating the original $F$ jets directly there.

The scalar $E-F_c^2/G$ is invariant at a material pair identified by $\Phi$: it is the squared norm of the component of $V$ orthogonal to $U$. If the relative operator discrepancy of $Y$ is at most $\epsilon$, then $(1-\epsilon)e\le E-F_c^2/G\le(1+\epsilon)e$. Indeed, minimize the squared norm of $Y_s+vY_u$ over real $v$, using the corresponding diagonal target inequality for the lower estimate and $v=0$ for the upper estimate. This gives a pointwise diagnostic of what a pure angular reparametrization can remove.

To eliminate the mixed and angular components exactly at a particular point one would require

$$b_s=F_c/\sqrt{Gg_0},\qquad b_w=\sqrt{G/g_0}-1.$$

These two quantities need not be the derivatives of one periodic function. The implementation first fits them in the specified scalar spline and Fourier space. It then seeks minimax updates using the true derivative of the new Gram eigenvalues; each accepted candidate is judged from the actual nonlinear pair $(Y_s,Y_u)$ above on two independent physical-parameter grids. The complete source field and frozen target stay fixed. Every saved candidate includes the original Cartesian coefficients, the true angular-map coefficient array and the exact row-sum check. Its two-grid evidence is an observation, while its global change-of-variables and preservation of all physical geometry are exact implications. The separate final material-grid check computes the inverse and reevaluates the source rather than treating a linearized target improvement as a new field.

Source: `scripts/3f95_short_arc_material_angular_map.py`.
