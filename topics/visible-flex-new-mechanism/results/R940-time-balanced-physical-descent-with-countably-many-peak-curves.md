# A time-balanced test and countably many peak curves

**Proved.** For a path with strict geometric slack as in [physical descent](./R940-physical-descent-at-the-active-time-pairs-of-a-closed-conformal-motion.md) and positive width $D$, consider its compact set of active triples $(t,s,x)$ with $w_t(x)-w_s(x)=D$. Call a probability on it balanced if its two time marginals agree. No initial or final embedding is frozen in this test.

A sufficient condition for a strict physical descent in the same conformal class is the following. For every balanced probability, on a set of times of positive marginal measure **at least one** of the two active label sets $P_t,Q_t$ is contained in a countable union of smooth curve patches on which the second form on the tangent is nonzero. It suffices that the condition hold at every time, and even the absence of a balanced probability suffices. One can replace containment by the relevant conditional distribution giving a positive mass to such a union. The curves need not be selected measurably.

## Separating the active derivatives

Allow all continuous $C^{2,\alpha}$ velocity families $W_t$ in the mirror symmetries with $\operatorname{tf}_\sigma E_t(W_t)=0$. On the compact set of triples consider the subspace of continuous functions
$$
     \dot w_t(W_t)(x)-\dot w_s(W_s)(x),\qquad
     \dot w_t(W)=\tfrac12\operatorname{tr}_{G_t} E_t(W).
$$
A strictly negative element gives the desired descent by the same nonlinear integration and compact maximum argument. If none exists, separation from the open negative cone and the representation theorem for positive functionals give an annihilating probability $\mu$. For example, the separating functional must vanish on the subspace by scaling, be nonnegative on nonnegative functions by approximation with positive functions, and have positive value on one. The velocity $W_t=a(t)X_t$ gives $\dot w_t=a(t)$ for arbitrary continuous $a$, so $\mu$ is balanced.

Disintegrate the projections to $(t,x)$ and $(s,x)$ over their common time law $\lambda$ as $p_t,q_t$. They are supported on the disjoint compact sets $P_t,Q_t$ almost everywhere. Average $\mu$ over the finite mirror group first, keeping the same time law, so that the conditional distributions too are invariant. An assertion of positive mass on curves for an unaveraged probability still gives positive mass after this averaging.

For almost every $t$ we have simultaneously
$$
    \int \dot w_t(\Pi_t U)\,d(p_t-q_t)=0
            \quad\text{for every smooth equivariant }U.            \tag{1}
$$
Here $\Pi_t$ is the angular correction projection in the preceding result. Indeed apply the annihilator to the velocities $a(t)\Pi_t U$ for arbitrary continuous $a$ and a countable smooth family dense among smooth equivariant fields in $C^{1,\beta}$, $0<\beta<\alpha$. Such a family is obtained by polynomial approximation including derivatives, followed by averaging. Use boundedness of $\Pi_t$ in the lower norm to extend after discarding a single null set.

## Testing the signed measure one patch at a time

Fix a time satisfying (1). Write $\eta=p_t-q_t$. On any one such patch $r=0$ take any compactly supported smooth weight $a$ in the neighborhood where $b_{\tau\tau}$ stays nonzero. Apply the preceding localized construction with this weight, smoothing the ambient fields with an additional $o(1)$ error in $C^{1,\beta}$ and averaging. The half trace after projection differs in supremum by $o(1)$ from the group average of $a\chi(r/\delta)$ as $\delta\downarrow0$. In (1) the average can therefore be dropped on this last expression by invariance of $\eta$. Bounded convergence gives
$$
                          \int_{\{r=0\}}a\,d\eta=0.
$$
The restriction of $\eta$ to the curve patch vanishes. Since the two supports are disjoint, **each** probability gives that curve zero mass. Countable unions still have zero mass. This argument works on all eligible patches after the same null set was removed, proving the claim.

In particular if there is no descent, then at almost every participating time **both** extremal populations must avoid every such curve, including every isolated nonflat point. A label distribution concentrated on an asymptotic curve or a two-dimensional region is not disposed of by this test. A quantitative iteration would have to deal also with limits of almost balanced concentrations and with the cost of small supports.
