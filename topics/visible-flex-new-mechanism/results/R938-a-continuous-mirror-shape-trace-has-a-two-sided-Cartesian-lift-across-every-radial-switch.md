# A continuous mirror curvature trace has a Cartesian $C^2$ lift across every radial switch

Let a pair of registered plane curves in physical unit arclength be $\gamma_i=(A_i,Z_i)$, with $T_i=\gamma_i'$, $U_i=(T_{i,z},-T_{i,r})$ and $T_i'=n_i U_i$. On each closed subinterval of a finite partition suppose the curves, positive radius $p$, and prescribed mirror parallel curvatures $\ell_i$ are smooth up to the interval boundaries. Across the partition suppose the curves and $p$ are $C^2$, while $\ell_i$ is continuous. Choose the two mirror parities $X(s,-u)=(X_x,-X_y,X_z)$ and $X(s,\pi-u)=(-X_x,X_y,X_z)$. The following construction gives one $C^2$ periodic Cartesian map from these data and prescribes its complete second jet on both mirrors. It implies neither regularity of the other latitudes nor a diameter or tube bound. All derivatives and signs below use the plane normal $U_i$; it is compared to the genuine end normals when selecting the meridians.

On the first quadrant define
\[
 X_x^0=\tfrac14[(3A_0+p)\cos u+(A_0-p)\cos3u],\quad
 X_y^0=\tfrac14[(3A_1+p)\sin u+(p-A_1)\sin3u],\quad
 X_z^0=\tfrac12[Z_0+Z_1+(Z_0-Z_1)\cos 2u].
\]
This single map already gives both $\gamma_i$, both $X_s,X_{ss}$ and $X_u=p e_i$, $X_{su}=p'e_i$ with $e_0=e_y$, $e_1=-e_x$. Its remaining two mirror accelerations in their radial–vertical planes are $(2p-3A_i,-2(Z_i-Z_{1-i}))$. Subtract this vector from $-pp'T_i+p^2\ell_i U_i$ to obtain a continuous plane vector $D_i(s)$. If $n_i\ell_i=-p''/p$ then the completed jet also has the prescribed Gauss product on every mirror, including at zeros of either curvature.

Let $w$ be angular distance to one mirror and fix a collar of width $w_0<\pi/4$. Each interior radial knot $s_k$ has a rounding width $\eta_k w$ where $\eta_k w_0$ is less than one half of the smaller adjacent span. Outside these shrinking neighborhoods put $\widehat D(s,w)=D_i(s)$. Inside a neighborhood extend each one-sided branch of $D_i$ by its second Taylor polynomial on the opposite side of $s_k$. Denote the resulting $C^2$ branches by $D^-,D^+$. With $b(z)=10z^3-15z^4+6z^5$ on $[0,1]$ and flat constant continuations set
\[
 y=\tfrac12+\frac{s-s_k}{2\eta_k w},\qquad
 \widehat D=(1-b(y))D^-+b(y)D^+ .
\]
The plane vector added in its two Cartesian directions is
\[
 C_i(s,w)=\tfrac12w^2[1-b(w/w_0)]\widehat D(s,w).
\]
On $w\ge w_0$ take zero. The two angular collars are disjoint.

For $w>0$ the matching values and first two derivatives of the step at its two ends make this a $C^2$ field, including the moving interfaces. Near a radial knot the branches satisfy $D^+-D^-=O(w)$, $(D^+_s-D^-_s)=O(1)$, since their values coincide at the knot and both one-sided first derivatives are bounded. Uniformly on these neighborhoods, $\widehat D-D_i(s)=O(w)$, $\partial_s\widehat D,\partial_w\widehat D=O(1)$ and all second derivatives are $O(1/w)$. This last estimate follows by differentiating the displayed $y$ on $|s-s_k|\le\eta_k w$: its first derivatives are $O(1/w)$, and the second derivatives of $b(y)$ multiply the $O(w)$ difference. Consequently
\[
 C_i,\ (C_i)_s,\ (C_i)_w,\ (C_i)_{ss},\ (C_i)_{sw}\longrightarrow0,\qquad
 (C_i)_{ww}\longrightarrow D_i(s)
\]
uniformly as $w\downarrow0$. The same assertions hold off the rounding neighborhoods by the piecewise smooth bounds. These limits and integration along coordinate lines give the actual two derivatives on the mirrors. The correction acts in the corresponding radial and vertical directions only and extends evenly across the mirror; $X^0$ has the required parities already. Extending all four quadrants therefore yields a single $C^2$ map and preserves the three stated mirror rows for every physical $s$. A radial derivative of $\ell_i$ continuous across a knot is unnecessary.

In the piecewise linear signed-carrier construction the exact $\theta_i'$ has degree at most three on a span and $p''$ has degree at most four. The position of each axis is defined by integrating $(\sin\theta_i,\cos\theta_i)$, with $\theta_i$ the actual polynomial primitive. For an $n$-point Gauss read over a span of length $h$, choose an integer $a$ with $4a\le2n-1$. Expanding $\exp(i(\theta_i(s)-\theta_i(s_0)))$ at the start of that span, the Gauss rule integrates through order $a$ exactly in exact arithmetic. Since the angles are real and $|\theta_i'|\le B$, the integral Taylor remainder for the exponential and the positive Gauss weights bound its geometric displacement error by $2h(Bh)^{a+1}/(a+1)!$. This addresses the explicit one-dimensional integration; floating evaluation and the approximation of the donor ends still have separate errors.

A completed finite bridge can match two entire end circles by lifting the differences in their three primary Cartesian traces using compact physical Hermite functions. Every angular derivative of such a correction must be taken from the corresponding *same* primary trace. An exact intersection of the two prescriptions requires compatible jets at the four corners. Otherwise the correction is a candidate surface: measure its change to the axes over the collars, its actual Gram, curvatures and all signed normal pairs. A pair of fitted plane curves, even if both their Gauss products are strict on all spans, does not complete the angular problem.
