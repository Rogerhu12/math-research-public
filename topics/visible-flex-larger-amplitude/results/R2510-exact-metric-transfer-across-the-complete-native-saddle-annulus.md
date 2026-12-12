# R2510. Exact finite metric transfer through every radial join of a fixed full saddle annulus

**A fixed, full-width annulus on a closed physical sphere.** Put $P=P_t$ as in R2151 and $g_t=G(P_t)$. On the two material bands
$$
 A=\{.273232\le |x|\le1.203888\}
$$
of R2477 one can make the actual metric **exactly**
$$
 (1-\lambda(t))g_t+\lambda(t)g_0
$$
with $\lambda$ continuous, $\lambda=1$ on a positive initial time interval and $\min_{[0,1]}\lambda>0$. In particular the error against the same $g_0$ on every one of these circles is multiplied, as a tensor, by $1-\lambda(t)$. The entire motion can be taken arbitrarily close to $P$ in continuous spatial $C^2$, with $P_0$ fixed, all three mirror symmetries, reach at least .33072, both displacement tests and whole-surface metric error less than 7.401 ppb. The changes can be supported in any preassigned open neighborhood of the two bands. Shrinking the neighborhood or the permitted position budget can decrease the positive time length and the guaranteed fraction.

This uses a free outgoing edge. There is no claim of solving the metric at both joins outside $A$. Below is also a transfer test for prescribed incoming and outgoing surfaces.

### Data on the entire interval

Use the upper band and enlarge it slightly at both ends, retaining a compact cylinder $[a,b]\times S^1$ in the chosen neighborhood. The strict R2477 conclusions and compactness permit this with uniform negative Gauss curvature and $|II_{qq}|$ bounded away from zero. The latter follows because $\partial_q$ cannot be asymptotic. Fix a continuous normal convention. There are finitely many radial pieces. All angular derivatives of the position and its first two radial derivatives match and are continuous in time, with bounded higher one-sided derivatives on each piece.

Allow any small perturbation of the metric $g_t$ in the piecewise $C^2_x C^{10}_q$ norm, with continuous first derivatives and continuous $\partial_x^2 g_{qq}$ across radial joins. These hypotheses hold for the displayed interpolation. Indeed $P_{xxq}$ matches. For the prescribed metric $g$ both the Christoffel symbols and $D=K_g\det g$ are continuous across the joins, together with the required angular derivatives. In the coordinate curvature formula the only pure second radial derivative is that of $g_{qq}$. We can keep $D$ uniformly negative.

**Closed incoming data.** Write $\gamma=P_t(a,\cdot)$ and rescale this curve about the origin by the ratio of the prescribed circumference to its old length. Reparametrize by matching cumulative lengths starting at $q=0$. The resulting closed $Y$ has $|Y_q|^2=g_{qq}$. Solve for its transverse vector $U$ by
$$
 U\cdot Y_q=g_{xq},\qquad
 U\cdot Y_{qq}=\partial_q g_{xq}-\tfrac12\partial_x g_{qq},\qquad
 |U|^2=g_{xx}.
$$
At the old data the three vectors $Y_q,Y_{qq},U$ are independent since $II_{qq}\ne0$. Take the unique nearby branch. Both constructions respect both longitude reflections by symmetry of the data when these are imposed. With $n$ the oriented normal of $(U,Y_q)$ prescribe $M=n\cdot U_q,\ N=n\cdot Y_{qq}$. The equations give the full tangential parts of $Y_{qq}$ and $U_q$ by differentiation. They also work on any other nearby compatible incoming edge.

### No shrinking of radial width

Evolve $M,N$ by putting $L=(D+M^2)/N$, $B_{xx}=L,B_{xq}=M,B_{qq}=N$ and using the two Codazzi equations
$$
 M_x=L_q+\Gamma^i_{xx}B_{iq}-\Gamma^i_{xq}B_{ix},
 \qquad
 N_x=M_q+\Gamma^i_{xq}B_{iq}-\Gamma^i_{qq}B_{ix}.
$$
The angular derivative matrix on the right is
$$
 C=\begin{pmatrix}2M/N&-L/N\\1&0\end{pmatrix}.
$$
Its eigenvalues $(M\pm\sqrt{-D})/N$ are uniformly distinct in a tube around the known solution on the **whole** cylinder. With rows $(1,-\lambda_\mp)$ for those two eigenvalues $\lambda_\pm$, the matrix $R$ diagonalizes $C$. Thus $R^TR$ is a uniformly positive symmetrizer. The coefficients left over involve only $\Gamma,D,D_q,M,N$ and $1/N$.

For clarity, the uniform continuation argument uses angular Sobolev order four. With $w$ the difference from the native second form pair, use the sum of the squared symmetrized norms at derivative orders zero through four. As long as $\|w\|_{H^4}$ stays below a small fixed radius, $M,N$ and their first derivatives are bounded, the radial ones by the equations. $D_x$ has uniform one-sided bounds. On each radial piece differentiation of the energy gives
$$
 E'\le C_0(E+\delta^2)
$$
for perturbation size $\delta$ in the stated norm, including incoming data in $H^4$. Indeed the top derivative term integrates in $q$ against the symmetric matrix, costing only its first derivative. The commutator has $L^2$ norm bounded by a constant times $\|w\|_{H^4}$ by the product rule and the one-dimensional $H^1$ embedding. The coefficient difference multiplying the known smooth angular derivative and the lower terms cost at most $C(\|w\|_{H^4}+\delta)$. The native solution is bounded with one more angular derivative uniformly over $t$.

One can obtain local solutions here by freezing the coefficients at the preceding iterate and solving the resulting two periodic transports after diagonalization. The same estimates on a short interval keep the iterates in a bounded $H^4$ ball with bounded $H^3$ radial derivative, and the difference estimate at order three contracts in the supremum over this interval by taking its length small. The limit solves the equations with the stated bound. The estimates also give continuous dependence at order three. Restart with the common outgoing data at each radial knot. The energy has no jumps and the equations agree on both sides. Gronwall over $b-a$ prevents exit from the tube for all sufficiently small $\delta$, with one choice working for the entire time family.

Integrate the Gauss–Weingarten frame and the position radially from the incoming data. Gauss and Codazzi give the angular equations by propagation of their zero initial defects. This follows on each smooth radial piece and restarts with matching frames and angular derivatives. Periodicity follows directly from the radial initial-value problems. All second position derivatives have matching traces since $B,\Gamma$ and the frame do. The position is $C^2$ across every native join, with continuous dependence in this norm. When prescribing the other edge too, the test on this branch is equality of the outgoing position and transverse vector as functions of $q$, assuming the same target metric and first metric derivatives at the join. Indeed these traces give $M,N$, and Gauss fixes $L$ provided $N\ne0$. This proves sufficiency for matching the two-jet and necessity follows from uniqueness of the Cauchy development in the regular class.

### Returning to a whole motion

The native metric family is continuous in the stated piecewise norm. Choose a small constant fraction for all times and raise it continuously to one on a sufficiently short initial interval where the entire metric difference is already small. The developed field is exactly $P_0$ initially. Cut off the position difference in the enlarged band outside $A$ and reflect it on the lower half. The cutoff is fixed before choosing the smallness radius. All global claims now follow from arbitrarily small uniform $C^2$ change, R2245, R2474 and R2259. On $A$ the agreement with the prescribed tensor is exact. The argument gives no lower bound near one for the fraction away from the initial interval, nor any improvement factor on the transition strips.
