# R1351. An embedded double-sided normal collar of the R1348 annulus

Let $X$ be the R1346 polynomial/Fourier map with SHA-256 `435b9cb5ab9b246be28459689fb70dca0bac6995bab3d29c387f5c0a7cceba03` on its whole material annulus $J\times S^1$, where $J$ runs from the stored .169 knot through the stored .440 knot. R1348 certifies its continuous relative Gram error below one ppm. Let $N=X_v\times X_q/|X_v\times X_q|$. For every $h$ in the closed interval $[-0.2581,0.2581]$, the physical normal map
$$
(v,q,h)\longmapsto Y=X(v,q)+hN(v,q)
$$
is a $C^1$ embedding of the whole product. Moreover both moduli of principal curvature of $X$ are strictly below 3.85 and $|X|<1.29$. In particular the stated normal half-width exceeds one tenth of the diameter of this physical annulus.

**Directed geometric tests.** Write $V=X_v$, $U=X_q$, $n=V\times U$ and $L=|n|$. Use the exact degree-five Bernstein controls of position and their exact radial and angular derivatives, including both components of all Fourier coefficients with the R1348 single Nyquist weight. On each angular cell use the R1348 integer-enclosed roots of unity at its midpoint. If $b$ is a real Fourier polynomial occurring at any radial Bernstein control, evaluate $b,b'$ there. The cell bound is the value enclosure widened by $\Delta\sup |b'(q_0)|+\Delta^2\|b''\|_1/2$, where $\Delta$ is an upper bound for half the cell width and the last norm denotes the sum of absolute real and imaginary Fourier coefficients with their actual weights. Radial Bernstein convexity and these Taylor bounds give Cartesian boxes for all six physical derivatives. The code uses $2\cdot10^{-12}(2+\lceil\|b\|_1\rceil)$ for each binary64 coefficient conversion and trigonometric-dot error, exceeding the R1348 dot-product budget, and 0.51 in the quadratic Taylor term. The remaining interval arithmetic uses explicit outward rounding. All angular and radial boxes are included.

In each box the kernel checks the two leading-minor conditions for both signs of
$$
3.85 L \begin{pmatrix}V\cdot V&V\cdot U\\V\cdot U&U\cdot U\end{pmatrix}
\ \pm\begin{pmatrix}n\cdot X_{vv}&n\cdot X_{vq}\\n\cdot X_{vq}&n\cdot X_{qq}\end{pmatrix}.
$$
It also checks $1.29^2-|X|^2>0$, $L>0$, the angular and axial projection determinants at $h=0$, and
$$
-n_\perp\cdot X_\perp-0.2581L>0,
$$
where $\perp$ denotes the last two Cartesian coordinates. The last inequality implies $Y_\perp\ne0$ and $-N_\perp\cdot Y_\perp>0$ for every permitted $h$, since $|N_\perp|\le1$. The full 712-by-2048 cell calculation covered 18 disjoint consecutive radial batches, 17 of length 40 and the final one of length 32. Every batch returned zero undecided cells and strictly positive lower bounds on all nine rows. The smallest of the four curvature rows was .300395; the minimum ball-square margin was .0084359, the minimum $L$ was 1.701939, and the minimum last-row margin was .294159.

**Projection of each parallel surface.** Write $x$ for the axial Cartesian coordinate and $\theta=\arg(Y_y+iY_z)$. The principal-curvature bound ensures $\det(I-hS)>0$ throughout, where $S$ is the shape operator. The cross product of the derivatives of $Y$ at fixed $h$ equals $\det(I-hS)n$. The Jacobian of $(v,q)\mapsto(x,\theta)$ has the sign of $-Y_\perp\cdot(Y_v\times Y_q)_\perp$, hence is positive. At the left initial latitude the determinant of the fundamental ellipse in the transverse plane is positive. The exact rational inequality comparing its squared determinant against its squared Frobenius norm times the squared sum of all the other transverse coefficient magnitudes proves winding one for this initial circle. Since $Y_\perp$ never vanishes, every latitude at every $h$ has the same winding number.

On both terminal latitudes, a second outward computation uses 8192 angular cells and 256 subintervals of $h$ across its whole prescribed interval. Let $\omega=Y_yY_{qz}-Y_zY_{qy}$. Its left and right lower bounds were .224875 and .512321. These winding-one circles therefore project to single-valued graphs $x_-(h,\theta)$ and $x_+(h,\theta)$. Even after independent enclosure in both end angles and offsets, the smallest possible right axial coordinate exceeds the largest left one by more than .111085. For a fixed $h$, the degree of $(x,\theta)$ on the annulus is one between these graphs and zero outside. This follows from the opposite boundary orientations: the two graphs are winding-one graphs of opposite induced signs and can be straightened to the two boundaries of a cylinder. All interior preimages have positive local degree. Thus projection gives one sheet in the interior and none outside. The simple disjoint boundary graphs and the local inverse theorem extend the uniqueness to the closed edges.

**Separation of different offsets.** At either edge,
$$
\omega\,\partial_h x_{\pm}\big|_{\theta}
 =N_x\omega-Y_{qx}(Y_yN_z-Y_zN_y).
$$
The same terminal boxes gave a positive lower bound .006762 on this expression at the left edge and a positive lower bound .183955 on its negative at the right. Consequently, for every fixed projected pair $(x,\theta)$ the admissible offsets form a connected interval. On its interior the physical cylindrical radius has a derivative of fixed nonzero sign with respect to $h$ at fixed $x,\theta$. Indeed this derivative is the quotient, up to the fixed coordinate orientation and a strictly positive cylindrical factor, of the nonsingular three-dimensional normal Jacobian $\det(Y_v,Y_q,N)$ and the positive two-dimensional projection Jacobian. Continuity gives strict ordering across any included endpoints. Hence points at distinct permitted offsets cannot have the same three-dimensional position, and each individual offset already has unique preimages. The normal Jacobian remains nonsingular through the boundary by the curvature bound. Compactness gives the asserted embedding.

This proves normal-coordinate injectivity for this annulus. Reach of a set with boundary additionally involves the boundary normal cones. Global reach of a completed sphere additionally involves cross-region pairs and its two remaining joins.

Use the R1346 physical archive and the R1348 Gram module. The geometry run supports disjoint radial index ranges for parallel execution.
```sh
python 199e704e_normal_shoulder_tube.py 61e-central-169-440-j44.npz
python 199e704e_normal_shoulder_tube.py 61e-central-169-440-j44.npz --angles 8192 --ports
```
