# R937. Boundary-normal coordinates and two-ended distance tests on the actual moving annulus

Take both complete registered open collars of the original R937 annulus. Write its prescribed tensor as $g=m(t)^2dt^2+D(t)^2(d\alpha+c(t)dt)^2$. In this result $s(t)=\int_{t_0}^{t}m$, $L=s(t_1)$, $\psi=\alpha+\int_{t_0}^{t}c$, and $d(s)=D(t(s))$. Thus $g=ds^2+d(s)^2d\psi^2$. The two rims bounding the free annulus are included. Distances below are internal path distances in this compact annulus, up to and including its rims. The two attached stationary pieces or the second reflected annulus cannot be used as shortcuts in these distances.

## A necessary metric test for any interior registration

Let $X$ be a regular physical candidate with the two true collars and let $h=X^*e$. If any orientation-preserving diffeomorphism from the material annulus onto this physical annulus has the prescribed collar values and relative metric error at most $\eta<1$, then, for every pair of prescribed hard points $A,B$,
$$
 \sqrt{1-\eta}\,d_g(A,B)\ \le\ d_h(XA,XB)\ \le\
 \sqrt{1+\eta}\,d_g(A,B).
$$
Indeed the derivative inequalities integrate over each rectifiable curve and the bijection identifies the two complete path classes, in both directions. Chart notation $XA$ denotes the physical point prescribed by the collar.

At any point of either rim the $g$-distance to the entire other rim equals $L$. The lower bound follows from the total variation of $s$, and the path of constant $\psi$ attains it. Its upper angular label is exactly the starting label minus $\int c\,dt$. Consequently any actual physical path joining the two rims with certified length $U<\sqrt{1-\eta}\,L$ rules out every such registration of the particular shape $X$. This implication allows freely chosen endpoint angles; extra restrictions on winding or final angle are unnecessary. An alternative is a true scalar potential $f$ on the physical annulus with $|df|_{h^{-1}}\le1$ everywhere: if, for one fixed point of one rim, its difference from all values on the opposite rim in the same direction exceeds $\sqrt{1+\eta}\,L$, the opposite inequality fails. Both tests can use a rigorously bounded $L$. A finite graph's shortest path length alone supplies neither rigorous conclusion. A path must be realized on $X$ and its length bounded above, or the potential derivative bounded on the entire true annulus.

Across any piecewise smooth path $\gamma(\lambda)=(t,\theta)$ with regular image, a spatial correction $Z$ at fixed raw labels gives
$$
 {d\over d\epsilon}\operatorname{len}((X+\epsilon Z)\circ\gamma)\big|_0
 =\int { (X_t\dot t+X_\theta\dot\theta)\cdot
              (Z_t\dot t+Z_\theta\dot\theta)
        \over |X_t\dot t+X_\theta\dot\theta|}\,d\lambda .
$$
This derivative concerns the concrete path used for the inequality; uniqueness or smooth variation of a minimizing path is unnecessary. In a spatial solver each short path supplies its own necessary inequality and its full clamped spatial columns. Strictly raising one path's length leaves the remaining paths to be checked.

## Exact characterization with no unknown interior chart

For this subsection assume enough regularity for classical normal geodesic flow and scalar Jacobi fields, for example $C^3$ metric data. They may also be used piecewise when the normal flow, its variation in the starting label, and the limiting frame extend across the interfaces and the asserted smooth chart exists. The distance inequalities above require only the relative metric inequalities.

Shoot the inward unit $h$-normal geodesic from each point $\psi$ of the complete lower rim, using its actual registered starting angle. If a global collar-preserving isometry exists, these very geodesics form a one-to-one normal coordinate system $Y(s,\psi)$ for $0\le s\le L$. Each first reaches the upper rim at $L$, with the label $\psi-\int c\,dt$ and with normal incidence. They have Jacobi width $|Y_\psi|=d(s)$. A shorter path, cut point, focal point, wrong terminal label or incompatible hard germ invalidates that chart. These are statements about the actual intrinsic surface.

Conversely suppose that this normal flow exists and defines a $C^2$ diffeomorphism of closed annuli, including the two actual hard collars with their specified germs. Its metric in these coordinates is $ds^2+j(s,\psi)^2d\psi^2$, $j>0$. Indeed $Y_s$ has unit length, $\partial_s\langle Y_s,Y_\psi\rangle=\tfrac12\partial_\psi\langle Y_s,Y_s\rangle=0$, and the cross term starts at zero. Geodesic deviation gives $j_{ss}+K_h(Y(s,\psi))\,j=0$. On the lower hard collar $j(0,\psi)=d(0)$, $j_s(0,\psi)=d_s(0)$ by its prescribed two-jet. Thus $K_h(Y(s,\psi))=-d_{ss}(s)/d(s)$ for all $(s,\psi)$ forces $j=d$ by scalar ODE uniqueness along each ray. Equivalently one may check $j=d$ directly. The radial and angular transforms above now give the required global isometry, with both hard germs already fixed. Normal incidence together with the full upper pointwise correspondence also recovers the upper germ by normal geodesic uniqueness within the given isometric upper open collars. A rank test on a local normal ray alone does not establish global coverage, injectivity, or terminal agreement.

The exact curvature criterion is restricted to exact isometry. Continuous closeness of two quadratic forms gives the path-distance inequalities in the first section without giving pointwise closeness of their curvatures. These results distinguish an obstruction to repositioning material labels on one physical shape from an obstruction to changing that shape or to solving the prescribed metric by another embedding.
