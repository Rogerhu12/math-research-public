# Short material arcs and both endpoint rolling balls

Let $Y$ be an immersed surface, $p,q$ two distinct images of fixed materials, and $r>0$. Suppose a regular material curve from $p$ to $q$ has length $L\le\pi r/2$ and spatial curvature at most $1/r$. For its unit-speed image $c$ with tangent $T$, the angle between $T(u)$ and $T(v)$ is at most $|u-v|/r$. Integrating $T(u)\cdot T(v)\ge\cos((u-v)/r)$ over the square gives $|q-p|^2\ge 2r^2(1-\cos(L/r))$. Every surface normal $n_p$ at the first endpoint is perpendicular to $T(0)$, so $|T(u)\cdot n_p|\le\sin(u/r)$. Integration gives $2r|(q-p)\cdot n_p|\le |q-p|^2$. Reversing the same curve gives the other endpoint. Both signs of each ordinary tangent ball are covered.

A different bound accommodates a general material path $c(s)$ and its surface unit normal $n(s)$. Set $\omega(s)=\int_0^s|n'(t)|dt$. Since $c'(s)\cdot n(s)=0$,
$$
 |(q-p)\cdot n(0)|\le\int_0^1 |c'(s)|\sin(\min\{\omega(s),\pi/2\})\,ds.
$$
The signed double integral $-\int_{0<t<s<1} n'(t)\cdot c'(s)\,dt\,ds$ gives the exact numerator. On parameter intervals of widths $h_j$, if $D_j,V_j$ enclose $n'$ and $c'$, the scalar numerator lies in the interval sum of $-h_j(\sum_{i<j}h_iD_i)\cdot V_j-h_j^2D_j\cdot V_j/2$. The denominator can be bounded with $q-p\in\sum h_jV_j$. This expression avoids subtracting the rounded positions of nearby feet.

On the selected inverse-shear successor 48234142864 the original directed finite table left 1,542 ordered pairs undecided. The additional test selected 71 unordered pairs containing 140 of those ordered entries. It evaluated the true spatial two-jets on straight marked paths, midpoint-Christoffel quadratics, and cubics matching the two endpoint Christoffel accelerations. All three path choices met the curvature and length criteria on their 33 sample nodes for all 71 pairs. The largest measured path length was 0.106819 and the largest sampled true endpoint ratio was 0.995297 at $r=0.955$. Halving the grid resolution changed the normal-rotation quadrature by less than $1.85\,10^{-8}$. Endpoint Taylor integration agreed with the direct chord ratio within $7.41\,10^{-9}$. These are finite prices. No new continuous pair is included in the count on this basis.

[Material paths and normal derivatives](../scripts/r940_follow_true_material_arcs_between_the_remaining_middle_rolling_feet_of_the_inverse_shear_torus_and_price_the_normal_rotation.py). Native 48239569813, job 148083012803, artifact 16253607419, 132047 bytes, SHA-256 `8667cab78fa4c4037c98abd39e5ce80423882fe11268dc893329a82ea7c018c2`.

For interval evaluation on the original material chart let $d$ denote the true signed distance and $e_i$ a fixed world coordinate direction. The guide component $v_i=[d(X+h e_i)-d(X-h e_i)]/(2h)$ is the average of $d_i(X+t e_i)$ for $-h\le t\le h$. Its first material derivative is the average of $e_i^TD^2d(X+t e_i)X'$. Its second derivative is the sum of the average of $e_i^TD^2d(X+t e_i)X''$ and
$$
 \frac{X'^T[D^2d(X+h e_i)-D^2d(X-h e_i)]X'}{2h}.
$$
These formulas require only the genuine twice differentiable signed distance on the used normal neighborhoods. The interval program checks those neighborhoods and intersects these enclosures with direct finite differences, then composes the true normalization, implicit signed-level root, ambient world maps and both actual registration charts. The certificate records the covered fraction and the undecided intervals for every chosen arc.

[Directed complete-arc calculation](../scripts/r940_bound_the_curvature_of_complete_genuine_material_arcs_between_unresolved_torus_contacts_by_a_directional_signed_distance_jet.py).

The four actual raw-material attempts returned at 128 subintervals per arc. The footprint interval solver could certify no subinterval on pairs 86/89, 82/83, 38/39 or 24/41. Its direct raw interval rank and normal-chart box limits were reached before the curvature inequality. This outcome leaves the original 1,542 ordered entries unresolved. Run 48240409918, jobs 148085784105, 148085784531, 148085784534 and 148085785368. Artifacts 16252549562, 16252978968, 16254328006 and 16254611670 retain each subdivision and failure count. Further subdivision of the same undifferentiated position box has been retired.
