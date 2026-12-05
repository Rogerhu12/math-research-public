# A single angular period and common Hermite data for the spindle reference

Let the true angular variable be $u\in\mathbb R/(2\pi\mathbb Z)$. A stored spline table has increasing rational knots $b_0,\ldots,b_n$. Put $P=b_n-b_0$ using the exact stored endpoints. Choose the physical origin $u_0$ of this table. For a scalar periodic tabulation $F$, its geometric meaning is
\[
 f(u)= F\left(b_0+P\left\{\frac{u-u_0}{2\pi}\right\}\right).
\]
Here the braces denote the fractional part. Each angular derivative of order $j$ has the factor $(P/(2\pi))^j$. In particular a support defined this way has horizontal curvature radius $f+(P/(2\pi))^2 F''$. The two support values used for axial normalization are taken at the actual normals $(1,0)$ and $(0,1)$. Sines, cosines, normal directions, and the disk's spherical metric always use the true circular angle. The stored rational circumference is needed only to identify which polynomial and derivative the finite table supplies. Each separate grid receives its own period and origin. For a table using a nonzero initial angular knot, choose the original geometric angle of that knot for $u_0$. This also covers a binary last knot produced by a rounded addition.

On a scalar interval of length $d$ the unique quintic polynomial with the endpoint value, first derivative and second derivative specified on both sides has Bernstein controls
\[
(y_0,\ y_0+dy'_0/5,\ y_0+2dy'_0/5+d^2y''_0/20,\ 
 y_1-2dy'_1/5+d^2y''_1/20,\ y_1-dy'_1/5,\ y_1).
\]
Attaching the same jet at each interior node and at the periodic node yields a $C^2$ function on the closed angular circle. The conversion to physical angle multiplies both traces at a seam by the same factor. It therefore preserves their equality. Apply this construction separately to the two radial meridians, the frozen angular traces, and each of the three radial derivative data of the Cartesian donor. For the latter, at each Cartesian/radial/periodic node keep a single $3\times3$ array of derivatives of angular order $0,1,2$ and radial order $0,1,2$. Tensor Hermite interpolation then agrees across each whole cell edge: its three normal derivatives are univariate quintics determined by the same two endpoint jets. This covers the mixed derivatives as well. At the waist the planar position, vertical first radial derivative and planar second radial derivative give a $C^2$ continuation by physical reflection, provided the same component identities hold along the complete angular trace. They can be checked coefficientwise using the shared angular value, first and second derivatives of the vanishing components.

On the closed bridge let the horizontal support be $h(z,\theta)$. Normal-angle coordinates supply $h, h_z,h_{zz},h_\theta,h_{z\theta},\rho=h+h_{\theta\theta}$. A $C^2$ support with $h>0$ and $\rho>0$ gives a $C^2$ position in the physical height and **bearing** $\beta$. Indeed the radial distance satisfies
\[
 R(z,\beta)=\min_{\cos(\theta-\beta)>0}
       \frac{h(z,\theta)}{\cos(\theta-\beta)} .
\]
The supporting point is unique. The first-order stationarity condition is $h_\theta+h\tan(\theta-\beta)=0$. Its derivative with respect to $\theta$ at that point is $\rho>0$. The implicit function theorem gives a $C^1$ minimizing angle, and differentiating the envelope once removes its derivative. Both first derivatives of $R$ are consequently $C^1$. This argument avoids requiring third angular derivatives of a merely $C^2$ spline at a knot. Writing $A=h_\theta/h$, $B=h_z/h$ and $Q=h_{z\theta}-A h_z$, the bearing derivatives are
\[
R_\beta=RA,\quad R_z=RB,\quad R_{\beta\beta}=R(1+2A^2)-R^5/(h^3\rho),\quad
R_{z\beta}=RAB+R^3Q/(h^2\rho),\quad R_{zz}=(R/h)(h_{zz}-Q^2/\rho).
\]
They follow by $\beta=\theta+\arctan(h_\theta/h)$ and $\beta_\theta=h\rho/R^2$. Conversely the section of a regular native $C^2$ position admits the same $C^2$ support if its height and horizontal normal angle are an invertible chart. In that chart $h_z=-N_z/|N_h|$ and $h_\theta=X_h\cdot e_\theta$ are $C^1$.

At a donor junction the interior scalar cutoff $w$ is quintic with $w=w'=w''=0$ on the donor edge. The blended support $h_D+w(h_B-h_D)$ has exactly the donor two-jet there and retains it on every open patch where $w=0$. The finite model uses the original true donors on the exterior and a physical $2\cdot10^{-4}$ graft on the interior at both raw meridian endpoints. The signed-radius and horizontal-bearing conditions must also hold through this graft. A positive angular convex combination, a smooth nondegenerate change of coordinates or a smooth ambient map preserves the required regularity in its domain. No spatial sampling certifies all their hypotheses.

This is the precise periodic-coordinate convention for the [shared-node source](../scripts/r939_reseal_the_actual_initial_spindle_supports_and_native_shoulder_in_the_same_object_used_by_every_movie_time.py) and its [nine physical time slices](../notes/2026-12-05-47561453064-nine-actual-times-on-the-same-resealed-spindle-reference-and-two-new-physical-disk-clouds.md). The exact definition uses the analytic $2\pi$ in the ratio even when a numerical evaluator represents both numerator and denominator by the same binary precision. The exact common-node construction addresses regularity at the joints. Positive bearing Jacobians, positive rank everywhere, the complete two-sided tube, and one common metric for the moving family still require independent bounds.
