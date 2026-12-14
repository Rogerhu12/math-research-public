# A graph of peak labels requires a whole common geodesic at the sharp length ratio

**Proved.** In the notation of the [material descent criterion](./R940-a-positive-local-optimum-under-material-changes-needs-a-connected-set-of-expensive-labels.md), let $E>0$ and suppose the set $K$ of labels with optimal pointwise error $E$ lies on a finite graph of regular $C^2$ arcs. Edges have disjoint embedded interiors, meeting only at their vertices. Include the finitely many desired fixed labels on the graph as vertices. Other fixed labels can lie outside it. One may split a loop by putting a vertex on it.

If there is no strict descent by arbitrarily small time-dependent material changes fixing these points and with initial map the identity, **some entire edge is in $K$**. At two times $t_+,t_-$ this edge is geodesic in both metrics and its lengths satisfy
$$
      \frac{L_{t_+}^2-L_{t_-}^2}{L_{t_+}^2+L_{t_-}^2}=E.              \tag{1}
$$
Moreover the ratio of its speeds is constant along the edge at these two times. No requirement of preserving the graph is imposed on the changes. When the graph and the fixed labels are preserved by a finite group acting by isometries of every $g_t$, one may require equivariant changes. For a graph of mirror curves this keeps the mirrors.

Thus covering a peak set by edges whose length prices are all strictly smaller than $E$ suffices for strict descent. The same holds if the remainder of $K$ is contained in finitely many separated small regions satisfying the [local size test](./R940-a-positive-local-optimum-under-material-changes-needs-a-connected-set-of-expensive-labels.md), with closures disjoint from the graph.

## Removing a scalar obstruction along an edge

Parametrize a closed edge interval by $s\in[0,1]$, write $T$ for the velocity, $\ell_t^2=g_t(T,T)$, $L_t=\int\ell_t\,ds$. For each $s$ the allowed interval
$$
 \max_t \ell_t^2/(1+E)\ \le h\le\ \min_t \ell_t^2/(1-E)
$$
is nonempty by the common comparison at that point. Take its continuous midpoint $h(s)$. Define
$$
           a_t=\frac{L_t}{\int h/\ell_t\,ds}.
$$
This is a weighted average of $\ell_t^2/h$, so $1-E\le a_t\le1+E$. Either endpoint equality forces the corresponding pointwise equality at every $s$.

Denote the $g_t$ unit tangent by $\tau_t$, and choose a continuous unit normal $\nu_t$ within the material tangent plane along the parametrized interval. These are $C^1$ along the edge and continuous in time in that topology. Write $k_t=g_t(\nabla^t_T\tau_t,\nu_t)$. A field $V_t=v_t\tau_t+w_t\nu_t$ satisfies
$$
  \frac{(\mathcal L_{V_t}g_t)(T,T)}{2\ell_t}
                     = v_t'-k_t w_t .                                \tag{2}
$$
Let $\mathcal G$ be the compact set of times for which $k_t$ vanishes identically. If $a_t$ takes both extreme values on $\mathcal G$, (1) holds by the preceding pointwise equalities. The speed ratio at every label then forces $E(p)=E$ there.

Assume henceforth that this does not happen on any edge. We construct fields for strict descent. On any edge with $\mathcal G$ nonempty, its extreme values of $a_t$ have ratio strictly below $(1+E)/(1-E)$. Therefore there exists $c>0$ such that
$$
                    1-E<a_t/c<1+E\qquad(t\in\mathcal G).
$$
By compactness choose a continuous positive $\alpha_t$ equal to $a_t$ on a neighborhood of $\mathcal G$ and satisfying the same strict bounds with $\alpha_t/c$ for all times. Use interpolation to the constant $c$ outside a smaller neighborhood. For empty $\mathcal G$ take $\alpha_t=c=1$.

Choose any continuous positive tensor $H$ on the interval with $H(T,T)=h$. Our first choices for a new comparison $B$ and the tensor $B_t$ to be realized as $g_t+\mathcal L_{V_t}g_t$ there are
$$
               B=cH,\qquad B_t=\alpha_t H .
$$
They satisfy $E B\pm(B_t-B)>0$ with uniform slack. For $v_t$ to vanish at both ends, (2) requires exactly
$$
             \int\left(\frac{B_t(T,T)-\ell_t^2}{2\ell_t}
                                      +k_t w_t\right)ds=0 .           \tag{3}
$$
The first term already integrates to zero near $\mathcal G$ by the definition of $a_t$. On the compact support of that integral as a function of time, there are locally fixed smooth bumps in the open edge with $\int k_t w\,ds\ne0$. Use a finite time partition of unity and the corresponding bumps, multiplying each by the required scalar divided by its integral. This gives a time-continuous family $w_t$ supported away from both ends satisfying (3). It is continuous into $C^1$ in space.

## Compatibility at all vertices

Near every vertex choose a single linear coordinate field as in the local size test, vanishing there. Its tensor $B_t=g_t+\mathcal L_{V_t}g_t$ and $B=g_0$ satisfy the same two strict inequalities in a uniform neighborhood of that vertex. On each incident edge modify the choices above near its two endpoints by a continuous convex interpolation to these two tensors. The strict tests persist. Use the normal component of the actual vertex field for $w_t$ on the endpoint subintervals, interpolating by a smooth cutoff to the old $w_t$ on the rest.

The change of the integral (3) tends uniformly to zero with the widths of these intervals. Correct it exactly by adding to $B_t$ a small scalar multiple, depending continuously on time, of $\chi H$ for a fixed nonnegative nonzero bump $\chi$ in the open unmodified middle. Indeed $\int\chi h/(2\ell_t)\,ds$ is bounded away from zero. For sufficiently small endpoint neighborhoods the two strict tests still hold.

Now solve (2) for $v_t$ by integrating the integrand in (3) from zero to $s$. It agrees with the vertex field's tangential component near each end by (3), (2), and the vanishing values at both vertices. The prescribed tensor $B_t-g_t$ has now been realized in the $TT$ entry. Use the remaining derivative $\nabla^t_{\nu_t} V_t$ to realize the other two entries uniquely, using
$$
 \begin{split}
  g_t(\nabla^t_{\nu_t}V_t,\nu_t)&=(B_t-g_t)(\nu_t,\nu_t)/2,\\
  g_t(\nabla^t_{\nu_t}V_t,\tau_t)&=(B_t-g_t)(\nu_t,\tau_t)
                                     -g_t(\nabla^t_{\tau_t}V_t,\nu_t).
 \end{split}
$$
These choices also agree exactly with the vertex field near each end.

## Extension and strict descent

Only uniform approximation to the resulting first jets is needed. Subtract a smooth spatial field made from the vertex fields with cutoffs equal to one at the ends. On the remaining compact subarcs take charts flattening the curve to $r=0$ and a spatial partition of unity. In each chart the residual vector components have $C^1$ traces $f_t(s)$ and continuous transverse derivatives $d_t(s)$. Smooth these in $s$ and extend the smoothed pair as $f_t(s)+r d_t(s)$ with a cutoff. The trace and tangential derivative of the first part converge uniformly, as does the transverse derivative of the second. The partition of unity does not affect convergence of first jets. The extensions in these $C^2$ charts can also be smoothed in the smooth structure in $C^1$. Use a common smoothing scale for the compact family of times, avoiding the vertices and all other pinned points. Add back the vertex fields. This gives smooth spatial fields continuous in time that preserve the two strict tensor inequalities on the graph.

Use (1) of the material descent criterion with these fields and the comparison $B$ just constructed. For finite group symmetry average the fields and the corresponding $B$ on the graph. The strict signs persist by affine dependence and the fixed labels are preserved. For the additional separated regions one can simply add their fields with disjoint supports, before any averaging. The criterion gives a strict uniform improvement while keeping all images, the initial parametrization and the pinned labels. This proves the claimed necessity.

## Implication for the certified 79 ppm motion

The [unscaled forty-span input](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) has optimal global error above $77.64$ ppm. The [physical mirror calibration](./R940-matching-the-exact-full-tensor-on-the-three-closed-mirrors-by-physical-calibration-and-material-maps.md) rescales its three axes by factors in $(e^{-r},e^r)$ with $r=.0000332$, making each of the twelve marked arcs have constant length in time. Consequently the ratio of any two unscaled lengths of the same arc is at most $e^{2r}$. The corresponding ratio in (1) is at most $\tanh(2r)<66.4$ ppm. This uses the calibration only to estimate the original physical arc lengths.

Thus the three original complete mirrors alone cannot be the peak set of a positive local minimum at this input. The conclusion remains true with additional separated small peaks as above. In fact one can strictly lower the peak on the mirrors if they contain active labels by an arbitrarily small material flow respecting all three mirrors and their six vertices, keeping the original global strict 79 ppm margin by compactness. Apply the construction to this network alone, using the original comparisons elsewhere at the strictly larger tolerance. Any initial reparametrization removed at the end preserves the network setwise. Whether a single such change lowers the maximum over **all** labels of this physical input still requires control of the off-mirror peak set.
