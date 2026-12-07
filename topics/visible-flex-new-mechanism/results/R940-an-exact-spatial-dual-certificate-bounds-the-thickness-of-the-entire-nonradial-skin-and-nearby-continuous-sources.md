# A global integer certificate for the nonradial skin

For the selected radius \(R=22/25\), 610 added centers and the finest initial 17,507-site input, round each stored generic center to the nearest coordinate multiple of \(1/Q\), \(Q=6,553,600\). The program checked every one of the 52,521 scalar rounding operations using the exact numerator and denominator of the stored IEEE value. This defines a finite compact level surface whose reach is at least \(0.83\) and whose diameter is at most \(51,213,757/Q=7.814599151611328125\). The proof covers all possible zero points in space and uses integer inequalities.

## The zero-set test

For a compact center set \(A\), let \(m\) and \(V\) be the mean and variance of a probability supported on \(A\). Define
\[
 H_A(x)=\min_\mu (|x-m|^2+V/2),\qquad F_A=(H_A-R^2)/(2R).
\]
The minimizing mean is unique. At a point \(x\), a feasible probability gives the upper bound \(U=|x-m|^2+V/2\). Every \(y\) gives the lower bound
\[
 L=\tfrac12d_A(y)^2-|y-x|^2 .
\]
To see the bound, average the squared distances to \(y\). The difference between the primal objective and the average dual expression is the nonnegative quantity \(\tfrac12|m-(2x-y)|^2\). Equality is obtained by taking \(y=2x-m_*\) for the minimizing mean \(m_*\); its active sites minimize distance to \(y\). The objective is \(1\)-strongly convex in the mean after lifting the linear second-moment term. Consequently \(|m-m_*|\le\sqrt{2(U-L)}\).

The map \(x\mapsto \nabla H_A(x)/2=x-m_*(x)\) is 1-Lipschitz. Consider a cube centered at \(x\) with circumradius \(d\). Put \(e_m=\sqrt{2(U-L)}\), \(g=|x-m|\). The entire cube is inside if
\[
 U+2(g+e_m)d+d^2<R^2,
\]
and outside if \(L-2(g+e_m)d-d^2>R^2\). At any zero in the cube the gradient radius \(R|\nabla F_A|\) is at least \(g-e_m-d\). A lower bound \(r\) on all zeros gives the two global tangent balls of radius \(r\) by the Lipschitz gradient quadratic bound on \(F_A\). The regular compact zero set has reach at least \(r\).

The computation constructs feasible weights with denominator 65,536. A floating fully corrective search proposes at most four site indices and their weights. The program rounds the weights to nonnegative integers with exact total 65,536 and recomputes every primal expression in integer arithmetic. It also rounds the trial dual point \(y\) and calculates its exact nearest-site squared distance with an integer median tree. Each pruned tree branch has squared axial separation exceeding the current squared distance. Square-root endpoints are verified against integer products on both sides. Thus a poor floating proposal can cost subdivisions but cannot validate a false cell.

## Continuous center perturbations

Let \(A_f\) be the finite rational center set. Suppose that every point \(a\) of another compact nonempty set \(A\) has a probability on \(A_f\) of variance at most \(v\) whose mean is within \(e\) of \(a\). In the reverse direction suppose every \(a_f\in A_f\) is within \(\eta\) of an actual point of \(A\). Three distinct estimates enter the same cube test.

1. At a dual probe \(y\), \(d_A(y)\ge\max(0,\sqrt{\max(0,d_{A_f}(y)^2-v)}-e)\). This follows by averaging squared distances to \(y\) over the assigned finite probability.
2. Transport each support site in the feasible finite primal probability by at most \(\eta\). Its mean moves by at most \(\eta\), and its standard deviation grows by at most \(\eta\), by the centered \(L^2\) triangle inequality. Therefore a valid upper bound is \(U+(2g+\sqrt V)\eta+3\eta^2/2\).
3. Add \(\eta\) to the resulting strong-convexity radius when comparing the new minimizing mean against the old trial mean. Also, \(A\subset\operatorname{conv}(A_f)+B_e\), so its skin diameter is at most the finite diameter bound plus \(2e\).

The same spatial traversal certifies the following two claims.

| Center set | \(e\) | \(v\) | \(\eta\) | Proved reach |
|---|---:|---:|---:|---:|
| Integer 17,507-site set | 0 | 0 | 0 | \(5,439,488/Q=0.83\) |
| Any compact set obeying the three sampling bounds | \(1638/Q\) | \(68,719,476,736/Q^2\) | \(655/Q\) | \(5,124,916/Q>0.782\) |

All budgets in the table are upper bounds on the errors and a lower bound on reach. The second row covers, in particular, the original finite input before rounding: its sites move by at most \(\sqrt3/(2Q)\), and a point mass gives zero variance. Whether the **continuous hard source** meets these budgets requires its own coverage and world-position estimates. The conditional body has diameter at most \(51,217,033/Q\), so the certified radius still exceeds one tenth of that bound. A closed level with these properties has \(C^{1,1}\) regularity. Directed preservation of the prescribed continuous hard points, relative \(C^2\) smoothing, and a common metric on the entire moving cap are separate requirements.

The traversal starts with \([-8,8]^3\). All finite centers lie in \([-6,6]^3\), and the continuous source lies in its \(e\)-enlargement. Outside the root cube, the distance to their convex hull exceeds \(R\). Subdivision visited 742,329 cubes to depth 11. Both sets of requirements ended with zero unresolved cubes. An all-pairs calculation gave the exact squared finite-center diameter \(1,574,456,378,088,757/Q^2\).

Run 47758874837, job 146428425200, science 38.246280598 seconds. Artifact 16032094498 is 193528 bytes, SHA-256 6317427579c772e3c8310774846a5b5797d61e2bd26190386a75cb5394c87723. It contains the complete integer site table, per-depth cube counts, and the empty unresolved list. The replay uses C++ blob b0e54db631de9e7105d837f7f17cfc64f366f34b and Python blob cddbf411a3e6c066488d64febf17c13bd3176682.

[Compact-envelope theorem](R940-opposite-tangent-balls-determine-a-bounded-Wells-envelope-with-an-exact-diameter-and-a-global-variance-thickness-test.md)

[Original fourteen floating full-cell measurements](R940-a-frozen-interior-fill-of-the-nonradial-shoulder-retains-positive-full-skin-thickness-under-spatial-and-phase-refinement.md)
