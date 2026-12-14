# R3598. Zero-height flat contacts may meet mirrors and vertices

In R3586 remove the conditions that $E$ avoid mirrors and the finite vertices. Allow any compact $E\subset Z$. Require $II_X=0$ on $E$ and $H_C=0$ on $E\cap C$ for every closed chamber. Keep strict support on the double projection outside $E$ in every incident chamber, and the countable flat tangency exception outside $E$. The same conditional uniform descent conclusion holds on B and R2151.

## A local average preserving each mirror

At a point on a mirror choose round exponential coordinates centered at that point. The stabilizer of the point acts linearly and orthogonally in these coordinates. Shrink the chart to meet only mirrors through the center. Use the restriction of the global round-mean-zero potential $Y$, without adding a local constant. On a smaller concentric invariant ball convolve it with a positive radial kernel. It satisfies
$$
 Y_r\circ g=\det(g)\,R_gY_r
$$
for each stabilizer element, by the transformation rule of R3190. In particular along a reflecting edge both $Y_r$ and its tangential derivative lie in the one-dimensional minus eigenspace of the ambient reflection.

For any two radii $s,h$ the pullbacks to that edge of both forms
$$
 Y_h\times dY_h,\qquad
 (Y_s-Y_h)\times(dY_s+dY_h)
$$
vanish. Hence all boundary terms in R3586's Stokes calculation vanish on chamber edges, even when its weight is nonzero there. This also holds at a corner with several mirrors by imposing the entire finite stabilizer. The endpoints of edges contribute no additional boundary integral. Interior charts use the same convolution with the trivial stabilizer.

## Separate collars in the closed chambers

For each chamber take a Lipschitz cutoff $\chi_{C,h}$ supported within distance $2h$ of $E\cap C$, equal to one near this compact set, with slope at most $C/h$. It is zero if that set is empty. Distances are measured in a fixed chart or in the round metric, which give equivalent bounds. The cutoffs need not agree across edges.

For a point in this collar choose a nearest $e\in E\cap C$. The identities $dN(e)=0$ and $(X(e)-p_C)\cdot N(e)=0$ give precisely the uniform $o(h)$ estimates (1) and (2) of R3586 on a full chart ball about $e$, including the other side of a mirror. The cone argument uses the full local signed equation on that ball. It therefore bounds the difference of the two averages without imposing any boundary trace assumption on $Y$.

Apply the weighted Stokes comparison within $C$, with the boundary cancellation just proved. Its mass bounds use only $\mu(S^2)$, so
$$
 \lim_{h\downarrow0}\limsup_{s\downarrow0}
 \left|\sum_C\int_C\chi_{C,h}
 (X-p_C)\cdot(dY_s\times dY_s)\right|=0 .
$$
Use a finite partition of the charts. Replace local averages by the rotational averages at fixed $h$ by R3382. That proof has the same boundary cancellation for arbitrary fixed Lipschitz weights. The finitely many chamberwise collars cause no additional error.

On each chamber complement use the R3586 point and strip construction. The weights sum to one separately in each chamber, so the R3190 identity still applies to their total. Send the remaining collar costs to zero, then shrink these flat collars. The mixed product vanishes on each compact set off $Z$. R3414 separates the signs there. The arc argument of R3274 then removes common divergence on $Z$ and its final finite-point argument handles the vertices. This uses no zero-mass assertion on $E$ and no direction covering test there.

The condition still concerns limiting marked embeddings. It does not assert that the numerical family has the necessary compactness or supply a quantitative starting tolerance.
