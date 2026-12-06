# Hard spherical directions bound the squared radius throughout the terminal stadium cap

The metric $g$ is the original strongcut stadium metric with belt parameter $.18$. We take the terminal hard negative-curvature collar at phase $.95$ and material shift $.32$. Each radial candidate below uses the same material domain, including the complete upper cap. The squared radial distance is $f=|Y|^2/2$ and $r=\sqrt{2f}$. In the numerical comparisons the metric tolerance is $\epsilon=10^{-6}$.

## A hard-to-hard path uses only first derivatives of the radial field

Let $U=Y/r$. For any material curve $c$ and any $\epsilon$-relative realization of $g$, differentiation gives
$$
\left|(U\circ c)'\right|^2
 =\frac{|dY(c')|^2-dr(c')^2}{r^2}
 \le \frac{(1+\epsilon)g(c',c')-dr(c')^2}{r^2}.
$$
If both ends lie in the hard collar, their directions are fixed. The spherical distance between these prescribed directions is at most the integral of the square root of the right side along *every* such material path. Thus one sufficiently short path rules out the specified scalar independently of the reconstruction of its two angular coordinates. The exact pointwise and path inequalities require neither positive support nor a graphical cap.

At positive support a closed embedded realization projects bijectively to the sphere if its radial projection is a degree-one covering. Consider any simple material circle with cap side $D$. For $\lambda=1-|dr|_g^2>\epsilon$ its angular area is bracketed by
$$
A_-=\int_D\frac{\sqrt{(1-\epsilon)(\lambda-\epsilon)}}{r^2}\,dA_g,\qquad
A_+=\int_D\frac{\sqrt{(1+\epsilon)(\lambda+\epsilon)}}{r^2}\,dA_g.
$$
These follow from the two quadratic-form bounds on $g_Y-dr^2$. Its perimeter is at most $L_+=\oint\sqrt{1+\epsilon-(Tr)^2}\,ds_g$, with $T$ the $g$-unit tangent. The spherical isoperimetric inequality gives $L_+^2\ge \min A(4\pi-A)$ on $[A_-,A_+]\cap[0,4\pi]$. All four sampled terminal fields below passed this perimeter test on the 273 circles. The least computed margins were $1.1941,.2415,.2547,.2507$.

## Directional path and rectangular curvature measurements on four retained fields

The domain graph contains original material meridians, circular arcs on the return, and corresponding meridians and parallels all the way to the last regular cap latitude at $\alpha=\pi/2-.002$. It includes the additional true transition samples on each selected upper meridian. A shortest graph path supplies an explicit material route. Its cost is a quadrature of the curve integral and the archive contains the route and all hard-pair prices. The finest grid uses 64 original hard directions shared exactly by the stored material grids. The spherical lower bound is evaluated using the actual shifted hard jets.

For each of 256 true return rectangles we also measured $\int(1-K_\gamma)dA_\gamma$, where $\gamma=(g-dr^2)/r^2$. In addition to the area this uses the four oriented geodesic-curvature integrals and the four exterior angles. With $(s,y)$ positively oriented, let $\alpha$ be the $\gamma$ angle between the positive coordinate velocities. The signed corner contribution after subtracting $2\pi$ is $-\alpha_{\rm lower,left}+\alpha_{\rm lower,right}-\alpha_{\rm upper,right}+\alpha_{\rm upper,left}$. In forming each residual we subtract the initial-field control evaluated with the same quadrature. Its largest uncorrected cell residual decreased from $.000896$ to $.000225$ to $.0000481$ on the three grids.

| Terminal radial field | Sum of absolute signed defects on 256 rectangles | Shortest-path deficit for its worst hard pair | Pairs over the angular bound out of 2016 |
| --- | ---: | ---: | ---: |
| Original scalar from the upper placement | 35.0021 | .78463 | 907 |
| Narrow aperture correction | 10.7391 | 1.17752 | 972 |
| Wide aperture correction | 34.0204 | 1.52061 | 895 |
| Nested circle correction | 18.4202 | 1.24225 | 1049 |

For the nested scalar the finest worst pair comprised opposite hard labels 0 and 32. Its exact-direction numerical separation is $3.0003692776$ radians and the path cost is $1.758124043$. Coarser grids on the same pair gave $1.887439$ and $1.750225$. On the finest grid the rectangular signed sum is $-.0013730$ even though the sum of absolute contributions is $18.4202$. The largest cell difference between direct integration of the scalar Gauss defect and the contour computation was $.012736$. These are finite tests on the specified radial fields. Rigorous continuum exclusions would require directed bounds on the lengths, scalar values and hard directions of the selected paths.

Run 47713642973, job 146284836641, stored the three-grid comparisons in artifact 16014601340, 176276 bytes, SHA-256 `637d1ff8b4f7f184ae1550cee85e64e2ef57ea1dc058121db86501d4a874e6b8`.

[Four scalar fields, their specified material paths and rectangular Gauss–Bonnet checks](../scripts/r940_check_the_regional_spherical_area_and_the_intrinsic_angular_distance_between_actual_hard_marks_on_four_terminal_radial_fields.py)

## Change the scalar using actual path derivatives and upper convexity

For fixed material velocity $v$ define $N=\sqrt{2f(1+\epsilon)g(v,v)-df(v)^2}$. The angular path integrand is $N/(2f)$. Its partial derivatives in the value and directional derivative of $f$ are $(1+\epsilon)g(v,v)/(2fN)-2N/(2f)^2$ and $-df(v)/(2fN)$. We summed those loads on 224 actual material curves, preserving all additional cap transition samples. A centered perturbation of the complete field checked the 224 derivatives to $2.94\,10^{-9}$.

In the original orthonormal material frame, positive support gives $b=(\nabla_g^2 f-g)/w$. The convexity sign proved for this complete upper cap therefore requires $\nabla_g^2 f\preceq g$ on that cap. We included this as an active spectral penalty along with the two-sided curvature window and a sampled lower support of $.955$. The free scalar space includes the regular hard-mask basis and five cap modes obtained from the genuine original Cartesian field, tapered on the return. In particular it can change the squared radius of the whole upper cap by a translation.

At the twelfth iterate the maximum training path deficit decreased from $1.17150$ to $.92521$ and the greatest positive virtual cap curvature from $3.92837$ to $1.89335$. The final independent search over 64 hard labels found a new path from label 31 to label 62, with angular separation $2.98263444$ and estimated cost $2.04141321$. The new maximum deficit is $.94122123$, with 970 pairs over the bound. The position-trace reconstruction has maximum Gram error $2.127225$ and maximum curvature $12.26587$. The full hard-trace map has maximum Gram error $2.168458$, maximum curvature $36.23903$, minimum support $.724742$ and smallest sampled chart Jacobian $.00192714$. The corresponding two receiver diameters are $7.512297$ and $4.170063$ and the vertical width is $.571565$. The rolling tests still have negative gaps. These updates restore positive sampled angular orientation to the full-trace map while leaving large metric and curvature defects.

Run 47714503897, job 146287529152, saved the complete changed field, routes and two physical realizations in artifact 16013949111, 113453364 bytes, SHA-256 `f7b7660b81e62bd061f2f7b85b6571cf64187882ca7bef29db53d4e363e24b60`.

[True angular-path loads, convexity branch and both physical fields](../scripts/r940_change_one_whole_terminal_radial_field_to_restore_geodesic_angular_distances_under_the_convex_branch_of_the_actual_stadium_cap.py)
