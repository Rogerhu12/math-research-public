# Finite changes of a short normal chord by two compact fields

Let $P,Q$ be distinct points on an oriented immersed surface. Write $D=Q-P$, $d=|D|$, $a=N\cdot D$, $h=|D-aN|>0$, and $v=(D-aN)/h$. For either source normal sign $s\in\{-1,+1\}$ the signed reciprocal ball radius is $k_s=2sa/d^2$. The target lies outside the open ball centered at $P+srN$ with radius $r$ exactly when $k_s\leq 1/r$.

## An exact tilt at the source

For $0<R<d$ set $f(x)=(v\cdot(x-P))(1-|x-P|^2/R^2)_+^5$. The map $Y(x)=x+cNf(x)$ fixes both endpoints. Its true transported normal at the source is $(N-cv)/\sqrt{1+c^2}$ since $f(P)=0$, $df(P)=v$, and $v\perp N$. Thus

$$
k'_s=\frac{k_s-2sch/d^2}{\sqrt{1+c^2}}.
$$

The source Hessian vanishes. In the source tangent plane the new metric is $I+c^2v\otimes v$. In these same coordinates the second fundamental form is the old form divided by $\sqrt{1+c^2}$.

For $u=|x-P|^2/R^2\leq1$ the operator carrying $v$ to $\nabla f(x)$ has tangential eigenvalue $(1-u)^5$ and radial eigenvalue $(1-u)^4(1-11u)$. The latter has absolute maximum 1 since its negative part reaches $2(8/11)^4<1$ at $u=3/11$. Hence $\|\nabla f\|_\infty=1$. Every $|c|<1$ gives a global ambient diffeomorphism by contraction inversion. A finite sum of fields with different centers and unit directions has the same conclusion when the sum of its individual Lipschitz upper bounds is below one.

## A midpoint field whose core contains both endpoints

Set $C=(P+Q)/2$, $z=v\cdot(x-C)$. On a cylinder containing both endpoints take $f=B_0+z^2/2$ and extend it by the compact two-width construction with its longitudinal and transverse plateaus. The source has $z=-h/2$ and the target $z=h/2$. Their finite displacements $cN(B_0+h^2/8)$ agree. The source gradient is $-hv/2$, so

$$
k'_s=\frac{k_s+sch^2/d^2}{\sqrt{1+c^2h^2/4}}.
$$

The transverse displacement from the center to each endpoint has magnitude $|a|/2$. The transverse plateau must contain this quantity and the axial plateau must contain $h/2$. The surrounding support must also respect the moving cap clearance.

For either formula the numerator and denominator give a direct signed trial for the stored pair. At other points the actual field gradient and Hessian determine the transported normal and second form. For combinations of fields the integrated chord formula in the signed-chord results applies to the sum of the increments and avoids subtraction of nearby gradients.

## The physical inputs on which the remaining short pairs occur

Run 47613670509 reduced previously accepted compact source-group coefficients on both real moving surfaces. It then accepted one new two-width directional correction at anchor 3. The largest absolute principal curvature on that independently sampled two-dimensional patch fell from 4.058845 to 2.9675980155. The worst measured signed short-chord ratio at this anchor was 2.9675980155. At anchor 8 the updated local patch fell from 3.034603 to 2.26827565. On the eight other retained layouts the largest sampled curvature was 2.81671477, and the short-chord ratio was 2.839155077. The far signed searches stayed nonpositive on both surfaces. Area closures refer to their two numerical integration rules. The independently transferred common-coordinate area discrepancies remain separate.

Run 47614149989 recovered the whole updated family at 49 original material points at each of the two anchors. Positions, two tangent columns and all three accelerations agreed to less than $4.66\times10^{-14}$. The source/target chord lengths at the two largest current obstructions were 0.0151708951 and 0.0141769967. Each endpoint was on the free registered surface. The reported peak at one such pair fixes concrete locations at which to sample the two transverse sides of the actual surface before applying a new finite correction.

The complete source and physical configuration are respectively `scripts/r940_restore_the_complete_spindle_after_revising_inherited_spatial_groups_and_adding_two_width_directional_curvature_fields.py` (4cc3dab4d5a72c3f6c37efede2d4debdca045ab5) and `computations/registered-full-spindle-with-revised-original-focal-groups-and-accepted-asymmetric-area-constrained-curvature-fields-20261206.json` (f0bbc98b4631fa3254f75368287c0edb26cbfc20). The two complete result archives are 15972711813 (SHA-256 ff54b0b4efef30bbc33675b66684d192af2e4c06e317e7748b047919c5bcd414) and 15972951682 (SHA-256 7ceb3082a5dc9402b70ced09d6221aecb70ef6c32afa42ad09c193c54655c7fb).
