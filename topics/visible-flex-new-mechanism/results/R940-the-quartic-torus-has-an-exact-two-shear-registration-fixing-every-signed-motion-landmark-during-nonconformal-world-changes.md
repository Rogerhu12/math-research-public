# Positive material shears on the changed quartic tori

Let $Z$ contain the union of the two signed material witnesses of the quartic torus. The construction also fixes the two marks supporting its terminal diameter estimate. Choose dyadic $h<1/4$ with $2h$ smaller than the smallest wrapped maximum-coordinate distance between distinct marks; the genuine coordinate pairs admit this finite rational check. For a uniform periodic scalar quintic spline $u$ define

$$
L_Zu(q)=u(q)-\sum_{p\in Z}\left(1-\frac{|q-p|^2}{h^2}\right)_+^4u(p).
$$

Each support uses its unique local torus difference. At every mark $L_Zu=0$ exactly and its derivative equals the derivative of $u$. On a support the magnitude of each first derivative of the cutoff is at most $2/h$. If $c$ is the scalar coefficient array with $n_i$ coefficients in direction $i$, the longitudinal derivative of its periodic spline is a convex average of $n_i(c_a-c_{a-e_i})$. Consequently the two true shear maps, one in the first coordinate followed by one in the second, are global orientation-preserving $C^2$ diffeomorphisms if each longitudinal margin

$$
1+n_i\min_a(c_a-c_{a-e_i})-\frac{2}{h}\max_{p\in Z}|u(p)|
$$

is positive. The minimum of the two endpoint margins bounds a linearly interpolated knot segment from below by concavity. The implementation evaluates each quintic value at the supplied dyadic marks using the truncated-power formula in rational arithmetic. A numerical equality imposed before rounding merely improves this margin. The correction itself fixes each exact mark after rounding. Composition fixes all witnesses, so each signed endpoint estimate on the actual world carries to this material registration. Its image and reach are also unchanged for that world.

For every proposed world and material field, the full pulled-back tangents are the derivative of the composed material map times the true two physical tangents at its displaced position. At the identity shear, a scalar variation $v$ in coordinate $j$ contributes $(\partial_a v)X_j+v X_{aj}$ to tangent $a$. This includes the change caused by evaluating the world at the moved point. The joint optimization allows real nonconformal displacements, holds the original initial comparison tensor fixed, and prices total-area-normalized worlds, both marked periods, affinity, two wave moduli, and physical focal and ordinary contact loads. [Positive material maps](../scripts/r940_fix_the_exact_material_landmarks_of_the_returned_quartic_torus_by_two_separately_monotone_quintic_shears.py) and [joint world and material comparison](../scripts/r940_optimize_true_cartesian_and_exactly_anchored_material_jets_together_on_the_nonconformal_quartic_torus.py).
