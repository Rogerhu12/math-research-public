# Whole matrix constraints for the free quartic controls

Use the [first physical table of 285 controls](./R940-finding-and-moving-the-dominant-contacts-of-the-79-ppm-physical-family.md#all-285-physical-bernstein-controls-allowed-to-move). The issue in the deeper steps was the gap between the costs at the old selected directions and those of the actual updated surfaces. The following local projections keep complete signed matrix constraints at a selected set of labels and times. They are exact projections in a split linearized problem, with no claim of global nonlinear convergence.

## Simultaneous spectral projections at the true physical contacts

For the first 285-row table, allow **all** interior time controls and all endpoint rows to change, sharing each interior knot and restricting the last row to the symmetric subspace. At a sample point whiten by the reference two-frame. Identify a symmetric matrix with the triple
$$
 (a,x,y)\longleftrightarrow
 \begin{pmatrix}a+x&y\\y&a-x\end{pmatrix}.
$$
The Euclidean quadratic cost of a triple is half its squared Hilbert-Schmidt norm. For the two whitened physical derivatives $u,w$ and a variation $U,W$ their exact Gram derivative in these coordinates is
$$
 (u\cdot U+w\cdot W,\ u\cdot U-w\cdot W,\ u\cdot W+w\cdot U).
$$
In the exchanged half the last component changes sign. The variation at a time $\tau$ of a link has the five quartic Bernstein weights $\beta_k(\tau)$ on its five controls. Each incidence in the split linear problem has factor $\sqrt{\beta_k}$ on the physical variation and another $\sqrt{\beta_k}$ on assembly. The sum of squares of the assembly weights is one.

At each selected label take four upper and four lower matrix contacts. For each sign $\sigma_i\in\{1,-1\}$ take the first two largest violations at the current fitted tensor, exclude their neighborhoods in the same half of the sampled clock, then take two more competitors. The complete matrix enters the next step. For tolerance $e$ and comparison $I+z$, write $H_i=G_i-I$ and $B_i$ for the Gram derivative. In a local physical increment $x$ the signed order condition becomes
$$
 \sigma_i(H_i+B_i x)-eI+c_i z\preceq0,\qquad c_i=-\sigma_i-e.
$$
In terms of a cumulative displacement, subtract the linearization offset from $H_i$ first. This is an exact matrix constraint on the linearized position problem. It is used to produce new real positions, whose nonlinear Gram matrices need separate tests.

For a triple $y=(a,v)$ with $r=|v|$ set $p=(a+r)_+$, $q=(a-r)_+$. The projection onto the positive cone is
$$
 \Pi_+(y)=\big((p+q)/2,\,(p-q)v/(2r)\big)
$$
with zero second entry at $r=0$. Indeed the eigenvalues are $a\pm r$ and projection clips them separately. With the tensor incidences $c_i z$ represented as separate variables $t_i$, their common least-squares projection on the sharing subspace is $t_i=c_i(\sum_j c_j t_j)/(\sum_j c_j^2)$. At a signed residual $R_i$, including that incidence, the smallest Euclidean correction to the lifted constraint subtracts $\Pi_+(R_i)/2$ from the tensor incidence and $\sqrt{\beta_k}\Pi_+(R_i)/2$ from each physical incidence. The divisor is $1+\sum\beta_k=2$. This permits simultaneous changes of both eigenvectors at every projection, with a single comparison shared by the eight selected signed rows.

## Eliminating the common comparison inside the projection

For the same lifted physical incidences one can instead minimize over the common comparison **inside** the local projection. Let $R_i$ now omit the free tensor. At a fixed $z$ the closest corrections subtract $\sqrt{\beta_k}P_i$ from the physical incidences of constraint $i$, where $P_i=\Pi_+(R_i+c_i z)$. This follows by Cauchy-Schwarz and $\sum\beta_k=1$. Thus the remaining problem has only three real variables, regardless of the number of active poses.
$$
 f(z)=\tfrac12\sum_i\|\Pi_+(R_i+c_i z)\|^2,\qquad
 \nabla f(z)=\sum_i c_i P_i .
$$
The formula is the gradient of squared distance to the negative cone. The function is convex and coercive because both signs occur. If a unit limit direction of $z$ gave zero leading term then both signs of that direction would be negative semidefinite. Therefore a minimizer exists and its physical projection is unique by strict convexity in the physical corrections. The minimizer in $z$ can fail to be unique.

At an indefinite triple $(a,v)$ let $u=v/|v|$. The derivative of the positive part is
$$
 \tfrac12(1,u)(1,u)^T+
 \frac{a+|v|}{2|v|}\begin{pmatrix}0&0\\0&I-uu^T\end{pmatrix}.
$$
On the positive or negative definite regions the derivative is respectively the identity or zero. Multiply each derivative by $c_i^2$ and sum to obtain a Newton matrix. The numerical code uses limiting derivatives on the boundary, diagonal regularization and backtracking.

There is a direct error bound on the physical projection even with a singular Newton matrix. Put $b=\sum c_iP_i$ and $S_i=P_i-R_i-c_i z\succeq0$. Add $E_i=\Pi_+(b)/(1+e)$ to one upper contact and $E_j=\Pi_+(-b)/(1-e)$ to one lower contact, with zero additions elsewhere. Then $Q_i=P_i+E_i$ are positive semidefinite with $\sum c_iQ_i=0$. The corrections $P_i$ minimize squared cost among the corrections for the chosen $z$. The feasible dual value $\sum_i\langle Q_i,R_i\rangle-\frac12\sum_i\|Q_i\|^2$ follows by minimizing the Lagrangian in each physical incidence and in $z$. Since $\langle P_i,S_i\rangle=0$ the primal minus dual cost is
$$
 \tfrac12\sum_i\|E_i\|^2+\sum_i\langle E_i,S_i\rangle .
$$
Twice this bounds the squared error in the projected physical incidence vector by strong convexity. The two contacts receiving the corrections can separately minimize their inner product terms. This is an exact mathematical bound with exact inputs. A floating evaluation of it in the search supplies a diagnostic, and cannot certify either the entire physical path or the inactive constraints.
