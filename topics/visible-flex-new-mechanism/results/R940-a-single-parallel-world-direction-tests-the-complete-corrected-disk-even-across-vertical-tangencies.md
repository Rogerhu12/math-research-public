# A signed parallel world direction on the whole regular disk

This boundary formulation for the corrected Γ20 disk permits the vertical normal component to change sign. Let $g$ be a smooth oriented disk metric and $S$ a $C^1$ symmetric shape operator. Use the metric connection on $E=TM\oplus\mathbb R$

$$D_X(Y,a)=(\nabla_XY-aSX,\;Xa+\langle SX,Y\rangle).$$

Use the true rim components of a fixed ambient unit vector as boundary data. Seek $V=(T,\nu)$ on the whole disk with $D V=0$ and $\det S=K_g$. The norm of $V$ stays one. Symmetry gives $d(T^\flat)=0$ and hence $T=\nabla h$ for a single height $h$, up to translation. The two equations are $\operatorname{Hess}_g h=\nu S^\flat$ and $d\nu=-S^\flat(\nabla h,\cdot)$. Related vertical-vector compatibility equations appear in [Daniel, *Commentarii Mathematici Helvetici* 82 (2007)](https://doi.org/10.4171/CMH/86). The earlier [regular polar height calculation](R940-the-regular-polar-twofold-mode-has-an-exact-mean-response-and-two-additional-natural-morse-tail-lines.md) uses planar development on the region where projection is regular.

## Curvature at a vertical tangent

The skew curvature operator $R^D(e_1,e_2)$ annihilates $V$. Its axial vector is therefore a scalar multiple of $V$. The normal component of that axial vector is, up to the fixed orientation sign, $K_g-\det S$. The whole curvature thus vanishes where $\nu\ne0$ and on the closure of this set. On the interior of $\{\nu=0\}$, $T$ is parallel of unit length and $ST=0$. The metric is flat there. Write $S=\mu\,T^\perp\otimes T^\perp$. The remaining Codazzi equation is precisely $T\mu=0$. Impose it on every such open region. These hypotheses make $D$ flat on the entire disk.

Parallel trivialization on the simply connected disk sends $X\mapsto(X,0)$ to a closed world-valued one-form, by zero torsion of $\nabla$ and symmetry of $S$. Its primitive gives an isometric immersion with the specified shape. If $g,S$ match the true annular solution on an open edge region, one frame and one point fix their relative rigid placement. Agreement of the metric through its first jet and the full boundary shape also fixes the frame and curve along the seam by their ordinary differential equations, and matches both second jets. Global fields, actual embedding, reach, and diameter must still be obtained.

Two parallel sections with perpendicular true boundary values force the curvature to vanish everywhere without special handling of an open vertical set, since no nonzero skew operator on three-space annihilates two independent vectors. With one section, a small numerical residual gives no uniform Codazzi estimate by division at $\nu=0$.

In the regular conformal Cartesian coordinate $g=e^{2L}(dx^2+dy^2)$ put $T=p e_1+q e_2$. Then

$$\begin{aligned}
D_x V&=(p_x+L_yq-e^L\nu S_{11},\ q_x-L_yp-e^L\nu S_{12},\ \nu_x+e^L(S_{11}p+S_{12}q)),\\
D_y V&=(p_y-L_xq-e^L\nu S_{12},\ q_y+L_xp-e^L\nu S_{22},\ \nu_y+e^L(S_{12}p+S_{22}q)).
\end{aligned}$$

These six rows include the pole. They do not divide by $\nu$ or require a global horizontal graph.
