# Full-latitude metric inequalities and a uniform second-derivative bound for a Fourier–Bernstein bridge

On a regular closed radial slab, use arclength $s$ and material angle $u$ for a target $ds^2+p(s)^2du^2$ with positive $p$. Assume one Cartesian position $Y$ is polynomial in $s$ on each prescribed interval and is a trigonometric polynomial in $u$. All three entries $E=|Y_s|^2$, $F=Y_s\cdot Y_u$, $G=|Y_u|^2$ use derivatives of that same position. The estimates below apply to this slab, including its full circles.

### Six polynomial inequalities

Suppose the two vertical mirrors and their half-turn act in the registered labels, so $E,G$ are even and $\pi$-periodic and $F$ is odd and $\pi$-periodic. If every Cartesian component has angular frequency at most $m$, write $w=\cos 2u$. The product-to-sum identities give real polynomials
$$
E=e(w),\qquad G=g(w),\qquad F=\sin(2u)f(w),\qquad
\deg e,\deg g\le m,\quad\deg f\le m-1 .
$$
The coefficients can depend on $s$. This follows from $\cos(2ju)=T_j(w)$ and $\sin(2ju)=\sin(2u)U_{j-1}(w)$, including at the axes by continuity. Write $l=1-\epsilon$, $h=1+\epsilon$, with $0\le\epsilon<1$. A relative operator-norm metric error at most $\epsilon$ on the entire parallel is equivalent to the nonnegativity on $[-1,1]$ of the following six expressions:
$$
h-e,\quad hp^2-g,\quad (h-e)(hp^2-g)-(1-w^2)f^2,
$$
$$
e-l,\quad g-lp^2,\quad (e-l)(g-lp^2)-(1-w^2)f^2 .
$$
These are the two diagonal tests and the determinant test for each symmetric semidefinite matrix in the pair of Loewner inequalities. They include singular equality and vanishing mixed coefficient at either axis. In the unmodified middle of the degree-five radial, frequency-six Cartesian mirror construction, with degree-eleven $p$, the rectangle degrees are at most 30 radially and 12 angularly. Indeed $E,F,G$ have radial degrees at most 8,9,10. Subdivide the true knot intervals and the angular interval and convert to tensor Bernstein coefficients. Exact nonnegative coefficients certify the whole rectangle; a negative point evaluation disproves it; a negative coefficient by itself leaves the rectangle undecided. For every polynomial among the six that has a strict positive lower bound, sufficiently fine uniform subdivision eventually gives positive coefficients for that polynomial.

The degree budget must be reset after a genuine shape change. For example $\sin^4(2u)V$ preserves the value and first two angular derivatives at all four mirrors. Applied to a frequency-one horizontal direction it can introduce frequency nine. Compact collar profiles, a radial origin compression, an angular reparametrization and a true donor disk have their own functional definitions. The rectangle test applies unchanged only on regions where the input truly has its stated polynomial form. On compressed regions one may instead enclose the actual derivatives of the composed position. The common-metric test can bound phase comparisons by $(1+\epsilon)/(1-\epsilon)$ when the common metric is rotationally invariant; it does not supply individual sharp ordered phase readings.

### Bounding the derivatives of a proposed step before a nonlinear trial

Let a single position increment on a radial interval of length $d$ have the expansion
$$
V(s,u)=\Re\sum_{k=0}^{m}\sum_{j=0}^{q} C_{jk} B^q_j((s-s_0)/d)e^{iku}.
$$
The convention counts each positive-frequency real wave once. For $0\le a\le q$ put $C^{[a]}_{jk}=q!\Delta^a C_{jk}/((q-a)!d^a)$. If for each row $j$ of degree $q-a$,
$$
\sum_{k=0}^m k^b (\|\Re C^{[a]}_{jk}\|+\|\Im C^{[a]}_{jk}\|)\le T_{ab},
$$
then $\|\partial_s^a\partial_u^bV\|\le T_{ab}$ everywhere, with $0^0=1$. Differentiate the Bernstein basis and the complex waves, take the vector norm and apply the nonnegative partition of unity. For piece boundaries require compatible Cartesian position derivatives through order two. This gives explicit convex restrictions on actual control differences for all $a+b\le2$. Widths enter through $d^{-a}$. New controls in an arbitrarily short interval can otherwise create large second derivatives at small amplitudes. Nonlinear maps applied after an increment require the chain rule or an independent enclosure.

For one geometric consequence put $g_0=(dX)^*dX$ on a regular base, assume $\|\mathrm{II}_X\|_{g_0,\mathrm{op}}\le K_0$, and suppose $\|dV\|_{g_0,\mathrm{op}}\le\tau<1$ and $\sup_{|v|_{g_0}=1}|(\nabla^{g_0}dV)(v,v)|\le H$. Then $X+V$ is regular and its principal curvature magnitudes are bounded by
$$
\frac{K_0+H}{(1-\tau)^2}.
$$
The tangent triangle inequality gives the denominator. At the new unit normal, evaluating the new second fundamental form with the old connection gives the same scalar second form because the connection difference is tangent to $X+V$. The old normal-valued Hessian of $X$ has magnitude at most $K_0$. The new increment contributes at most $H$. Bounds for $\tau,H$ on a chart follow from the six Cartesian bounds, an eigenvalue lower bound for $g_0$, and bounds for its Christoffel symbols. This estimate supplies a selectable sufficient step size. It does not exclude larger shape improvements or prove a normal-tube radius.

### Closing an angular correction at a hard radial end

A bounded endpoint spline may be fixed first. Let the signed angular distance to a mirror be $v$, and in an angular collar add
$$
\chi(v/w(s))\{a(s)+v b(s)+v^2 c(s)/2\}.
$$
Choose an even $C^2$ cutoff equal to 1 to second order at zero, supported on $[-1,1]$, with zero two-jet at its support boundary. Let $w(s)$ be positive inside and comparable to the distance $d$ from each radial end, with bounded first and second derivatives. Assume that all three coefficient functions extend $C^2$ to each endpoint, allowing one-sided endpoint derivatives. If $a=a'=a''=0$, $b=b'=0$, $c=0$ at the respective radial end, then this correction extends by a zero two-jet there. Indeed on $|v|\le w$, the braces are $o(d^2)$, their first derivatives are $o(d)$, and every second derivative tends to zero. The rescaled cutoff costs $O(d^{-1})$ and $O(d^{-2})$ for its first and second derivatives. These estimates are uniform in the angle and also hold on the boundary of the shrinking collar. Consequently four disjoint corrections preserve the complete primary hard rims and glue a single $C^2$ position. A hard corner mismatch in $a,b,c$ can be recorded and removed just to orders two, one, zero, respectively. No second radial derivative of an angular-curvature correction needs to be carried into a collar of fixed radial width.
