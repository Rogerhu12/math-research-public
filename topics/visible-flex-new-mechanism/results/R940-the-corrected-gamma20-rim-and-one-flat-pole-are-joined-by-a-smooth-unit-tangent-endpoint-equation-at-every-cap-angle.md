# A common meridian length and both endpoint collars from one vector equation

Use outward meridian arclength $l$ from a common flat pole $P$ to the closed corrected spatial rim $\gamma(\theta)$ at $l=L$. Inside the rim the tangent is taken from the actual Gauss–Codazzi solution on the negative annulus. At the pole use a single orthonormal pair $e_1,e_2$ and the tangent $e_1\cos\theta+e_2\sin\theta$. Take a smooth periodic unit tangent $T_0$ joining these fields and a nonnegative $\beta(l)$ supported away from both endpoint collars. At each angle solve

$$T_a=\frac{T_0+\beta a}{|T_0+\beta a|},\qquad \int_0^L T_a\,dl=\gamma(\theta)-P.$$

The Jacobian in $a\in\mathbb R^3$ is the symmetric matrix $J=\int \beta(I-T_aT_a^t)/|T_0+\beta a|\,dl$. It is positive definite if two nonparallel directions occur where $\beta>0$. This is the gradient equation of a convex function obtained by integrating $(|T_0+\beta a|-1)/\beta$ with its continuous extension at $\beta=0$, and subtracting $a\cdot(\gamma-P)$. On any nonvanishing regular solution branch the implicit function theorem gives smooth angular dependence. Then $F=P+\int_0^lT_a\,dl$ closes at the prescribed rim and agrees with the exact Gauss–Codazzi surface throughout the untouched rim collar. It agrees with the same flat plane near the pole. The radial metric coefficient is one by construction.

For a candidate warp $C(l)$ the two remaining coefficients are $b=T_a\cdot F_\theta$ and $c=|F_\theta|^2$. For $0<\epsilon<1$ the entire tensor condition in these material coordinates is equivalent to

$$\max_\theta\frac{c+b^2/\epsilon}{1+\epsilon}\ \le C(l)^2\le\ \min_\theta\frac{c-b^2/\epsilon}{1-\epsilon}.$$

The test used one cubic spline $C$ between the exact flat and outer quadratic pieces. The equality conditions at each end match the value and first two derivatives. On each spline interval the coefficients of the cubic Bernstein representation of $K_{\rm lim}C\pm C''$ can be required nonnegative by linear inequalities. The current LP and its curvature tests used floating point.

## Actual two input families

Run 48388182336, job 148604312942, uses the saved 91 by 160 Darboux field and the installed 87th physical cap as two separate sources of tangents. Twelve complete candidates combined the sources with three common lengths and two support widths. Position residuals reached $1.05\times10^{-11}$ or better at every tested angle. At the selected independently resolved 503 by 256 field the common length was 9.226441051 and the endpoint residual was $1.56\times10^{-14}$. The largest norm of the vector correction was 0.070646 and the smallest Jacobian eigenvalue was 0.9886699. The selected numerical warp gave full log peak 0.860113. Its focal ratio reached 6.04574 near $l=0.44524$, its centered diameter estimate was 16.55523, and the largest sampled ball ratio was 4.74906. This field fails the geometry budget. On the physical seed, length 6.227874 and the broader support gave centered diameter 10.07047 but focal ratio 4.38865 and full log peak 1.72446. The set of angle roots has been evaluated on finite grids. A uniform interval proof for their continuation and acceptable remaining physical tensors have not been obtained.

The defining source is [the common unit meridian cap generator](../scripts/r940_close_all_real_gamma20_disk_meridians_at_one_flat_pole_and_the_true_open_gauss_codazzi_rim_by_a_vector_convex_endpoint_equation.py). The computational artifact is 16326104590, 5166059 bytes, SHA-256 c1818b21a6001043ce0fe3d6bbc130a4a7a3077e0ba0b7bc979ba1c214682739. The angular material coordinates of the physical candidate follow the original native meridians after the rim clock. They differ from the inverse of the complete two-dimensional registration of the 87th cap.
