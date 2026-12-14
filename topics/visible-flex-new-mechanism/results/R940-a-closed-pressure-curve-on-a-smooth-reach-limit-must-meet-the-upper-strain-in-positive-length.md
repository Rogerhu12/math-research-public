# Upper strain on a limiting curve of reach pressure

**Proved, with the smooth-curve conclusion conditional on regularity and the contact type.** Use [the linear price for reach](./R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md) on one fixed rational initial metric. If the approximation alternative there fails, choose the limiting pose and the pressure measures more specifically as below. Denote the selected poses by $F_j$, their smooth images by $S_j$, the full motion errors by $E_j$, the limiting $C^{1,1}$ image by $S$, its unit outward normal by $n$, and the limiting radius by $R$.

Let $\mathcal A$ consist of the limits on this sequence, allowing subsequences, of
$$
 \left(F_j(p),\frac{dF_j(p)u}{|dF_j(p)u|}\right),\qquad
 |u|_g=1,\qquad |dF_j(p)u|^2-(1+E_j)\longrightarrow 0.
$$
Let $\mathcal B$ be the corresponding limits of positions with material area Jacobian tending to one. Write $A$ for the projection of $\mathcal A$ onto positions. These are closed sets. The demands on strain and Jacobian here concern the actual approximants, without requiring their derivatives to converge in material coordinates.

The following conclusions hold if the limiting surface has no nontrivial arcs on empty tangent balls of radius $R$.

* The full first variation of the limiting reach pressure defines a **normal vector measure** $P=n\pi$. On every area-null Borel set away from the protected marks and $A$ it has zero variation. On sets of zero length away from the protected marks it has zero variation even at $A$.
* Suppose the diagonal pressure is nonzero and $S$ is $C^5$ near its spatial support. Let $\gamma$ be any of its [closed component curves](./R940-the-two-signs-of-limiting-curvature-pressure-have-the-same-support-unless-there-is-a-circular-arc.md#smooth-mixed-pressure-forces-closed-curves-crossing-both-support-levels). If the distinct-pair force gives zero mass to $\gamma$, then
$$
                        \mathcal H^1(A\cap\gamma)>0.                    \tag{1}
$$
  With $C^6$ regularity there is an entire open subarc in $A$. On some open subarc either the upper direction is tangent everywhere, or the area floor is approached everywhere as well. The two limiting tests at a position can use different subsequences.
* In the case of only distinct-pair pressure, if its spatial support is area-null, $A$ meets that support in positive length.

Thus under these hypotheses a single limiting pose carries a joint restriction over more than one point. The assertions do not impose smoothness on arbitrary limits, eliminate the exceptional cases, or assert that the upper directions are limits of maximizing directions on a fixed material circle.

## Selecting only the active strain and area conditions

Retain the exact scalar optimization $P(X)-cR$ in [the earlier proof](./R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md#a-linear-price-for-reach), including its initial sphere, protected flag and terminal penalty. The notation $P$ without a movie argument below denotes the vector measure. In the finite-field selection argument there, use the same near-active normal chords and marked-point tests. Replace the absolute derivative test by two one-sided tests
$$
 w\cdot DW(x)w<\varepsilon,\qquad
             -P_T(x):DW(x)<\varepsilon,                               \tag{2}
$$
where $P_T=I-n\otimes n$. Impose the first test only on material directions with squared speed at least $1+E_j-1/m$, using their normalized images $w$. Impose the second only when $J\le1+1/m$. Use the same $\varepsilon$ for the sum of norms on the protected points.

For precision, if every pose of all sufficiently late movies has one of a fixed finite list of successful fields for some fixed $m$, shrink all three active windows by half, relax the right sides of (2) to $2\varepsilon$ and the test on the normal quotient from $-50$ to $-40$. Compactness and the closed protected flag allow a continuous convex combination in time. The initial pose has a uniform gap in the reach and upper tests, so we can choose the zero field on a neighborhood of time zero. Use the same cutoff $\beta$ as before, one whenever the combined field is nonzero, and apply the ambient perturbation of size $s$ followed by scaling by $1+8\varepsilon s\beta$.

Indeed, on the first window the factor on squared speed before scaling is at most $1+4\varepsilon s+O(s^2)$. On the second window the area factor is at least $1-2\varepsilon s-O(s^2)$. The scaling gives $E_{\rm new}\le E_j+30\varepsilon s$ and $J_{\rm new}\ge1$ for small $s$. Where the field is zero, the scaling alone preserves the latter inequality. Outside a window the fixed gap pays for the bounded changes, since $s$ can be chosen after the list and $m$. The reach calculation, protected terminal estimate, polynomial approximation and strict decrease of the priced objective are unchanged. This contradiction allows the same extraction of one sequence of poses, with the modified tests.

Passing to limits of the near-active data as $m\to\infty$ gives subsets of the sets $\mathcal A,\mathcal B$ defined above. As in the earlier argument, no smooth field can obey the resulting strict tests simultaneously. Separation with the one-sided inequalities yields
$$
 \int\mathcal L_W\,d\Lambda
       =\int_S DW:d\Sigma+\sum_{z\in M} b_z\cdot W(z),\qquad
          \Sigma=P_T\rho-U,\qquad
          U=\int w\otimes w\,\delta_x\,d\alpha(x,w).                    \tag{3}
$$
Here $\Lambda$ is again a probability on the limiting normal data, $\rho\ge0$ is a measure on $\mathcal B$, $\alpha\ge0$ is a measure on $\mathcal A$, and $M$ is the set of protected marks or the empty set. Indeed each unbounded negative direction of (2) forces the corresponding separating coefficient to be nonnegative. The reach coefficient cannot be zero as all remaining test coordinates range over a neighborhood of zero. Averaging over the half-turns again allows arbitrary ambient fields. Even if a near-active test set is empty it can be dropped, with zero measure in (3).

## The normal measure at low regularity

For the diagonal part of $\Lambda$ let $\Lambda_\sigma,\mu_\sigma,\nu$ have the meaning in [the scalar formulation and translated signed-distance estimates](./R940-the-two-signs-of-limiting-curvature-pressure-have-the-same-support-unless-there-is-a-circular-arc.md). All those estimates apply to (3) since both indices of $\Sigma$ are tangential. The full left side of (3) is
$$
             \int_S W\cdot n\,d\pi,\qquad
    \pi=\nu+R^{-2}(\mu_+-\mu_-)+\pi_{\rm diam},                         \tag{4}
$$
where $n\pi_{\rm diam}$ is the distinct-pair force of formula (6) in [the original variation](./R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md#shrinking-chords). These contacts must be diameters by the no-arc assumption and therefore contribute only normal values.

For a direct verification, in the cited scalar formula apply $\sigma H_\sigma$ to $n_\tau\cdot W$ with $n_\tau=\nabla d_\tau$ the unnormalized mollified signed distance gradient. The two limits in (6) of the translated estimates give, in $L^1(\Lambda_0)$,
$$
 \sigma H_\sigma(n_\tau\cdot W)\longrightarrow
    \sigma n\cdot D^2 W[v,v]+
 \frac{n\cdot DW n-2v\cdot DW v}{R}-\frac{\sigma}{R^2} n\cdot W .
$$
This is the desired diagonal integrand less its last normal term. Uniform convergence on the right side of the scalar formula proves (4).

By (3) and (4) the divergence of every row of $\Sigma$ is a measure. Hence $|\Sigma|$ vanishes on $\mathcal H^1$-null sets by the [projection argument](./R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md#a-measure-identity-and-its-projections). Moreover, away from $M$,
$$
                              |\pi|\le C|\Sigma| .                      \tag{5}
$$
For this test (3) with $W=f n_\tau$, supported off $M$. The term differentiating $f$ tends to zero by tangentiality, and the other term is bounded by $C\int |f|\,d|\Sigma|$.

On an open patch off $A$ the measure $\Sigma$ is $P_T\rho$. Here $\rho$ is absolutely continuous with respect to area. In fact pass to a local graph and project the measure onto its horizontal coordinates $y$. Write $D(y)$ for the horizontal two by two submatrix of $P_T$, Lipschitz and uniformly positive definite on a smaller chart. Testing with horizontal vectors depending only on $y$, and cutting off normally, shows that the distributional divergences of the rows of $D\rho$ are measures in these coordinates. Approximate each column of $D^{-1}$ locally uniformly by smooth columns with uniformly bounded first derivatives. Use each such column times a smooth scalar test in the divergence equations, and pass to the limit in the term differentiating the scalar test. This bounds the action of each partial derivative of $\rho$ by the supremum norm of that test on compact subcharts. Hence each partial derivative is a measure. Equivalently the mollified, locally cut off measures have uniform $L^1$ bounds on both values and first derivatives. They are precompact in $L^1$ by the translation estimate, proving the assertion. Together with (5) this proves both null-set conclusions.

## Restricting to one closed component

On a $C^5$ component use the notation $s,t,w,\kappa,F,G,m,b,c$ of [the curve calculation](./R940-the-two-signs-of-limiting-curvature-pressure-have-the-same-support-unless-there-is-a-circular-arc.md#the-transverse-and-tangential-equations). In particular $w$ here is transverse to the curve within the tangent plane. On this component the diagonal scalar force in (4) equals
$$
             (F'-2\kappa G)'+R^{-2}F .                                \tag{6}
$$
Both $F,G$ have $C^1$ densities by formula (11) there, since the carrier arc is $C^2$ and $bc$ stays away from zero. The first term in (6) is the derivative of a continuous function, so it has no atoms as a measure. This also covers the marked points, without needing to identify their force coefficients.

The diagonal force on **each** component is nonzero. Use a smooth cutoff supported away from all other components and equal to one near the chosen component. For the diagonal part alone test with this cutoff times $W(x)=x$. Formula (3) of the original variation is $-1/R$ at every such diagonal datum. Thus
$$
 \int_\gamma (x\cdot n)\,d(\pi-\pi_{\rm diam})
                    =-\frac{\mu_+(\gamma)+\mu_-(\gamma)}{R}<0.
$$
If the distinct-pair force has zero mass there, (5) and the area-null assertion prove (1).

With $C^6$ smoothness the implicit carrier arc is $C^3$. Formula (11) gives $C^2$ densities for $F,G$, so (6) has a continuous density and is nonzero on an open subarc. Shrink it off the finite marked set. The area-null assertion and closedness of $A$ put the entire subarc in $A$.

To refine the direction statement, $\Sigma$ restricted to any such curve has both indices tangent to the curve. Indeed take a local $C^1$ defining function $r$ with surface gradient nonzero and orthogonal to the curve. For smooth $V$ test the measure divergence equation with $\delta h(r/\delta)V$, where $h$ is smooth compactly supported with $h'(0)=1$, and let $\delta\downarrow0$. A cutoff restricts to the defining patch. The value tends uniformly to zero. The derivative term tends by dominated convergence to the contraction of $\Sigma$ on the curve with the transverse gradient and $V$. This gives zero transverse row, and symmetry gives zero transverse column. $C^1$ tests suffice by smooth approximation. If the subarc lies in $\mathcal B$ we have the second stated possibility. Otherwise shrink to an open subarc missing $\mathcal B$. Here $\Sigma=-U$. Positivity and the zero transverse row force the upper directional measure on the curve to be carried by its tangent line. Every relatively open interval there has nonzero $|\Sigma|$ by (5) and the nonvanishing density. The tangent line therefore occurs among the directions of $\mathcal A$ at every point by compactness. One may include both orientations since material tests include $u$ and $-u$.

Finally in the case of only distinct pairs we have $\pi=\pi_{\rm diam}$, nonzero by testing with $W(x)=x$ on the whole sphere. The protected points cannot occur at these contacts by the axial separation in [the earlier proof](./R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md#antipodal-contacts-on-empty-balls). If the support is area-null, both null-set properties above force its intersection with $A$ to have positive length.
