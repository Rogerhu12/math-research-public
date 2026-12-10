# An initial cap may change its intrinsic route lengths while its reflected global diameter stays bounded

Let a closed world be symmetric about $z=0$, and use on its upper half an odd increasing height map $h(z)=\int_0^z\sqrt{v(s)}\,ds$, exactly the identity through the waist interval. Each time may have its own positive $C^1$ profile. At material position $p$ put $P_t=dz_t\otimes dz_t$ and denote the horizontal pullback by $G_{t,h}$. Defining the new comparison as the entire new initial pullback gives
$$
G'_t=G_{t,h}+v_t(z_t)P_t,\qquad
g'=G_{0,h}+v_0(z_0)P_0.
$$
Both Loewner windows are affine at fixed relative tolerance. The same initial profile is used in every comparison. This construction changes the candidate metric, after which a chosen profile and the entire metric must remain fixed during refinement.

A sufficient global initial-diameter window is
$$
 \int_0^z(v_0(s)-1)\,ds\le0\quad(z\ge0).
$$
It implies $0\le h_0(z)\le z$ from $2\sqrt v\le1+v$. For any two initial points, their new vertical separation is at most $|z_p|+|z_q|$. Reflection supplies an original point pair with the same horizontal chord and exactly that vertical separation. Hence $D'_0\le D_0$ on the entire closed surface. Positive values of $v_0-1$ on a height band are allowed. If $v_0-1$ is a degree $k$ spline with coefficients $c_i$, knots $t_i$, and a zero primitive at the first knot, its primitive coefficients are the cumulative sums of $c_i(t_{i+k+1}-t_i)/(k+1)$. Requiring every sum nonpositive gives a finite sufficient certificate. The first and last two controls may vanish to splice a $C^1$ profile into the identity. Terminal widths measured on the untouched waist, initial waist marks, and the original upper bound for initial diameter can all be retained. The new first form and local and remote tube conditions require their own evaluation.

On an initial material path with horizontal and vertical squared speeds $a,b$, its new length is the concave function $\int\sqrt{a+bv_0(z)}$. A terminal waist chord shorter than this route is a convex condition on the initial profile. A lower supporting interpolation on any $[v_-,v_+]$ is the secant with slope $b/(\sqrt{a+bv_-}+\sqrt{a+bv_+})$. Satisfying a route window removes that particular route as an obstruction. It does not control shorter paths elsewhere. For two specified initial points one can alternatively bound their true vertical separation by $\int(v_0+v_{\rm ref})/(2\sqrt{v_{\rm ref}})$ between their heights, which is affine in $v_0$ and exact at the positive reference profile. A finite set of such point-pair windows needs whole-body enclosure before it can yield a diameter bound.

A changed physical height leaves the planar normal ordering and the waist fixed. Its normalized second spatial jets in any chart obey $\partial_{ij}h=\sqrt v\,\partial_{ij}z + (v'/(2\sqrt v))\partial_i z\partial_j z$. The positive initial-diameter certificate above has no implication for the focal or far-foot margins of these new jets.

There is a test for the part that even completely independent height slopes cannot change. At a labelled point choose material vectors $a\in\ker dz_0$ and $b\in\ker dz_t$. The cross difference $c=(G_{t,h}-G_{0,h})(a,b)$ is invariant. With $\xi=|c|/\sqrt{G_{0,h}(a,a)G_{t,h}(b,b)}$, any ordinary relative error bound $\varepsilon<1$ for the two actual full tensors requires
$$
\varepsilon\ge\frac{2\xi}{\sqrt{4+\xi^2}+\xi}.
$$
Indeed, the singular values of $(g')^{-1/2}(G'_t-g')(G'_t)^{-1/2}$ in their respective normalized frames are $|\lambda_i-1|/\sqrt{\lambda_i}$ for generalized eigenvalues $\lambda_i$. Their maximum is at most $\varepsilon/\sqrt{1-\varepsilon}$. The two lengths used in $\xi$ are unchanged for the chosen test vectors. A large invariant at a real site identifies a horizontal world or material direction that still has to move.

The [physical profile and full-world comparison](../scripts/r940_change_the_initial_induced_metric_and_all_fifth_sphere_caps_with_positive_vertical_profiles_and_an_integrated_global_diameter_constraint.py) retain the initial material first derivatives and include the separate whole-cap contact and path checks.
