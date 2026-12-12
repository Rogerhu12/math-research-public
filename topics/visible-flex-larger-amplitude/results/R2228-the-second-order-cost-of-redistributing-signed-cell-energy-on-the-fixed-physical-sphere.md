# R2228. The second-order cost of redistributing signed cell energy on the fixed physical sphere

Give the initial R2151 sphere its induced metric $g$, area measure $\mu$, and area $A$. Take one actual mirror-symmetric physical image, join its metric to $g$ by a positive metric path $g_\epsilon$, and multiply by a spatially constant factor to give every metric area $A$. This includes the convex interpolation of the two metrics followed by this normalization. Let $S=\partial_\epsilon g_\epsilon|_0$, $f=\tfrac12\operatorname{tr}_g S$, $T=S^0/2$, and $DX=(\operatorname{sym}\nabla X)^0$. Thus $\int f\,d\mu=0$. All tensors and contractions below refer to $g$.

For a mirror-invariant finite material partition $P$, allow all twice-differentiable paths of marked diffeomorphisms starting at the identity. In the lexicographic expansion of their maximum signed cell-mean half-trace, the smallest first-order coefficient is zero. Among paths attaining it, the infimum of the second-order coefficients is exactly
$$
 B(P)=\frac1A\inf_X\int|T+DX|^2\,d\mu,\qquad
 \int_C(\operatorname{div}X+f)\,d\mu=0\quad(C\in P).
$$
The label $C$ may be a lifted octant cell, with its seven reflected copies. The hypotheses on the partition are positive cell mass, null boundaries, and an open interior of full cell measure. The second-order coefficient uses the expansion in $\epsilon^2$, without a factorial. The result concerns paths with a regular second variation. It does not interchange an unrestricted nonlinear infimum at fixed $\epsilon$ with its Taylor expansion.

## Equalizing the finite cells

In an orthonormal frame write the eigenvalues of the registered metric as $h\pm s$, so its signed area density is $a=\sqrt{h^2-s^2}$. Then $h-a=s^2/(h+a)$. At first order both $h$ and $a$ change by $f+\operatorname{div}X$, at second order their difference is $\epsilon^2|T+DX|^2+o(\epsilon^2)$. Because total area is exactly $A$, the global first-order coefficient is zero and the global second-order coefficient of $h$ is the displayed square integral divided by $A$. Solving $\Delta u=-f$ gives a symmetric first field $X=\nabla u$ satisfying every mean constraint, so a zero maximum at first order requires equality on every positive-mass cell.

Fix any admissible smooth first field. Compose its path with a flow at time $\epsilon^2$ of a second field $Y$. This adds $\operatorname{div}Y$ to the second-order half-trace. Prescribe the integral of that divergence on each cell to be the difference between the desired common coefficient and the current cell integral, with the common coefficient multiplied by the cell mass. These differences sum to zero. Smooth bumps of unit mass supported in the interiors supply a smooth global right-hand side with all the desired integrals. Solve its mean-zero Poisson equation and use the gradient field as $Y$. The resulting path has exactly the global average as second-order coefficient on every cell.

One may average first fields over the eight physical reflections before this construction. Convexity of the square and linearity of the constraints show that this average has no larger cost, even if the original path was allowed to break symmetry. At the six axial marks the two independent fixing reflections force an invariant tangent field to vanish. Average the bumps and the Poisson solution as well. Therefore these marked paths realize the same infimum as the unconstrained first-field problem. Smooth approximation with arbitrarily small subsequent corrections to the finitely many divergence integrals gives the same infimum in $H^1$. For the piecewise-smooth native metric all integrations are weak identities. One can prescribe cell divergence integrals using smooth transverse test fields across the finitely many adjacent cell edges, with opposite fluxes on the two sides, a spanning tree realizes every collection of zero-sum changes, also after symmetry averaging. This gives the same construction without a global smoothness assumption on the Poisson solution. This finite-interface alternative applies to the rectangular/curvilinear material partitions used on the physical sphere.

## Resolution limit and an intrinsic way to compute it

For nested partitions $P_n$ whose maximum diameter tends to zero,
$$
 B(P_n)\uparrow B_\infty=\frac1A\min_{\operatorname{div}X=-f}\int|T+DX|^2\,d\mu.
$$
Indeed the constraints are nested. The invariant conformal Killing kernel is zero: in uniformizing coordinates a conformal Killing field on a sphere with three distinct zeros vanishes identically. Elliptic Korn coercivity of $D$ on that invariant subspace bounds the $H^1$ norms of a minimizing sequence. Weak lower semicontinuity and density of partition step functions impose the full divergence constraint on every weak limit. Conversely every globally feasible field is feasible at each finite level.

For the limit solve $\Delta u=-f$ with zero mean. Every remaining correction is $J\nabla v$, where $J$ is positive rotation by a right angle and $v$ is a scalar stream function: there are no harmonic one-forms on the sphere. Thus the limit is the squared $L^2$ distance of $T+D\nabla u$ from the space of tensors $DJ\nabla v$, divided by $A$. The normal equation tests against all $DJ\nabla w$. This also identifies zero cost: both $(S+\mathcal L_X g)^0=0$ and $\operatorname{tr}(S+\mathcal L_X g)=0$ must hold in one marked gauge.

There is a direct lower test on the initial physical two-jet. Write $B$ for its second fundamental form and $H=\tfrac12\operatorname{tr}B$. Codazzi makes $Hg-B^0$ divergence free. Integration against $\operatorname{sym}\nabla X$ for an admissible field gives $\int(-B^0):DX=\int Hf$. Accordingly
$$
 B_\infty\ \ge\
 \frac{\left[\int\big(-B^0:T+Hf\big)\,d\mu\right]^2}
 {A\int|B^0|^2\,d\mu}.
$$
Reversing the global normal has no effect. The denominator is positive by the physical saddle band. The seam contributes no boundary work because the two-jets agree there. This tests an intrinsic registration of a specified physical image. Changing that image changes $S$ and can change the cost.

[R2216](R2216-two-trace-free-equations-on-the-complete-original-sphere-fall-below-a-tenth-of-a-ppb-at-both-early-clocks.md) measured the conformal and scalar strains separately on actual marked maps. [R2224](R2224-the-limit-of-the-best-signed-cell-energies-over-all-marked-material-registrations.md) is the full finite-amplitude relaxation over admissible registrations, the present result gives its regular two-jet counterpart and its computable pressure test.
