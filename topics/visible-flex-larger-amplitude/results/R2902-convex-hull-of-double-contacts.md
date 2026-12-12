# R2902. The convex hull of simultaneous opposite contacts controls descent of the whole movie

Let $F$ be a continuous $C^2$ movie of embeddings of a compact closed material surface. Freeze $F_0$. Consider either the full relative spectral error against $F_0^*e$, or its infimum over common smooth metrics as in R2063. Assume a positive peak $E<1$. In the second case use the peak from R2633 over the whole surface, equal to the infimum by the strict-margin construction in R2063.

Mark each active signed direction in the first case. In the second, mark all positive-weight entries of maximizing R2633 tuples, including limiting marks. Let $P_t,N_t$ be the **world positions** marked with each sign at time $t$.

**Theorem.** If $P_t\cap N_t$ lies on a line for each $t>0$ (in particular, at most two points suffice), some continuous $C^2$ variation vanishing at zero has strictly negative right derivative of the peak. The lines need not vary continuously. More generally, failure of strict first-order descent requires a nonzero equilibrium supported inside $\operatorname{conv}(P_t\cap N_t)$ at some positive time.

**Proof.** The peak is a maximum over compact indices, using up to four slots with zero weights allowed and unit vectors for a fixed auxiliary metric. For a variation $W$ write $x=|dF_t v|^2$ and $\dot x=2dF_t v\cdot dW_t v$. The derivative is the largest active derivative, by uniform Taylor expansion and passage to a convergent subsequence of maximizing indices. The derivatives are signed $\dot x/|dF_0v|^2$ or
$$
 2(B\dot A-A\dot B)/(A+B)^2 .
$$
If none of the variations is strictly descending, their linear images in the continuous functions of the active index miss the open negative cone. Separation gives a probability measure on active indices annihilating every variation. In a space of $m$ parameters at most $m+1$ such indices suffice by convexity in $\mathbb R^m$.

Expand its integral into a signed sum over slots, absorbing all positive coefficients into the masses. Positive times have positive total unsigned mass. Indeed a maximizing tuple cannot use only time zero since then $A=B$. Test with $W_t=\eta(t)V(F_t)$ for smooth ambient vector fields and $\eta(0)=0$. Condition the unsigned mass on time, retaining the signs. For almost every positive time with respect to its marginal,
$$
 \int DV:d(S^+-S^-)=0,\qquad S^\pm=\int (dF_t v)^{\otimes2}\,\delta_{F_t(p)}\,dm_t^\pm(p,v).
$$
Here $m_t^\pm$ are the conditional sign parts. A countable dense set in the $C^1$ norm on a containing box allows all tests simultaneously. Both tensors are positive semidefinite and supported on the corresponding marked images. Their difference cannot vanish. At a common point the contributing directions for opposite signs are orthogonal after applying $dF_t$. Indeed choose any optimal form at that material point. Every positive-weight slot there saturates its inequality by equality in the quotient bound, so the two signs belong to distinct generalized eigenspaces, orthogonal also in the induced form. This argument applies to the actual slots almost everywhere, without requiring continuity of an optimal form. Embedding ensures a unique material preimage. Taking densities against the total trace now excludes cancellation.

Write $K=P_t\cap N_t$, using closed mark sets. A closed ball containing $K$ in its interior supports the whole stress in the following sense. Take a smooth radial potential constant inside the ball with strictly positive Hessian outside (integrate a flat positive second derivative twice). Use its gradient on the positive support and its negative gradient on the negative support. This is a smooth test after separation by cutoffs outside a smaller concentric ball still containing $K$ in its interior, since the two remaining compact supports are disjoint. The integral is strictly positive if either mass lies outside the ball. For empty $K$ use the quadratic potential directly. Intersecting all such balls gives the convex hull, by strict hyperplane separation and approximation by large balls.

Finally a compactly supported symmetric divergence-free tensor measure on a line vanishes. Tests linear in each transverse coordinate times arbitrary smooth functions along the line kill its transverse columns. The remaining longitudinal entry has zero distributional derivative and compact support. This contradicts noncancellation and proves the theorem.

For a descent of the infimum, a smooth metric strictly below the old peak exists after the step by R2063. Only the first case automatically retains the original metric. Neither conclusion supplies a uniform step size through successive refinements.
