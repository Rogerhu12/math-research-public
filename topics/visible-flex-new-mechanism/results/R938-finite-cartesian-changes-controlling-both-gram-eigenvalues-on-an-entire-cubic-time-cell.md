# A finite Cartesian change controlling both Gram eigenvalues throughout a cubic time interval

Fix an interval of geometric time and a material point. Choose any orthonormal frame for the fixed material metric there. In this frame let the two rows of $A_i\in\mathbb R^{2\times3}$ be the material derivatives of the four Cartesian Bézier control positions, $i=0,1,2,3$. The material basis is independent of the proposed step. Each $A_i$ can depend affinely on the same vector of changes. The statements below also apply when some coefficients are fixed or shared between adjacent intervals. A monotone, onto change of time preserves all the bounds.

The physical tangent matrix is $A(t)=\sum_i b_i^3(t)A_i$, where $b_i^n$ are the ordinary Bernstein basis polynomials on $[0,1]$. By their product identity, the degree-six coefficient of $G=A A^\top$ is
\[
G_k=\sum_{i+j=k}w_{ij}\operatorname{sym}(A_i A_j^\top),\qquad
w_{ij}=\frac{\binom3i\binom3j}{\binom6k},\qquad \sum_{i+j=k}w_{ij}=1 .
\]
Here $\operatorname{sym}(M)=(M+M^\top)/2$. Use both ordered pairs for $i\ne j$. Put $S=(A_i+A_j)/2$ and $D=(A_i-A_j)/2$ for each pair, and write $S_0,D_0$ for the actual current controls. Set $L_X(Y)=XY^\top+YX^\top-XX^\top$. Then, in the Loewner order,
\[
L_{S_0}(S)-DD^\top
\ \preceq\ SS^\top-DD^\top=\operatorname{sym}(A_i A_j^\top)\
\preceq\ SS^\top-L_{D_0}(D).
\]
The two errors are respectively $(S-S_0)(S-S_0)^\top$ and $(D-D_0)(D-D_0)^\top$. Both vanish to first order at the current field. For each $k$ sum with the positive weights, obtaining a concave lower matrix $H_k^-$ and a convex upper matrix $H_k^+$. In particular the finite-step conditions $H_k^-\succeq lI$ and $H_k^+\preceq uI$ imply $lI\preceq G(t)\preceq uI$ for **every** time in the interval. They are jointly convex constraints on the Cartesian changes. One direct semidefinite representation of the upper constraint places $uI+\sum w_{ij}L_{D_0}(D)$ and an identity on the diagonal of a block matrix and places the horizontal concatenation of $\sqrt{w_{ij}}S$ off the diagonal. For the lower constraint the corresponding blocks are $\sum w_{ij}L_{S_0}(S)-lI$, an identity, and $\sqrt{w_{ij}}D$. Taking Schur complements gives exactly the displayed inequalities. This uses the two-frame tangent support of [R935, §6](R935-a-finite-Cartesian-full-step-after-freezing-the-material-chart.md).

One may first subdivide the four controls by de Casteljau on any prescribed time subinterval. The resulting controls remain affine in the original simultaneous changes. The bounds agree with the actual Bernstein matrices at zero step. If a candidate satisfies the true inequalities with uniform strict margin, then sufficiently fine subdivision gives the exact degree-six coefficient inequalities by uniform convergence to the point values. The finite-step inner supports for a proposed change also carry the two explicit quadratic errors above; there is no unconditional assertion that mesh refinement removes the lower-support loss at a nonzero step. One may recenter at an accepted field.

A separation algorithm can test proposed finite changes. For an upper violation choose a unit maximizing eigenvector $v$ of $H_k^+$. The scalar gradient of $v^\top H_k^+v$ is
\[
2\sum w_{ij}\{(S^\top v)\cdot(\delta S^\top v)-(D_0^\top v)\cdot(\delta D^\top v)\}.
\]
For $-H_k^-$ the corresponding terms are $2[(D^\top v)\cdot(\delta D^\top v)-(S_0^\top v)\cdot(\delta S^\top v)]$. The tangent supporting planes supply necessary cuts for feasible points. A finite number of linear cuts alone does not certify the true quadratic inequalities; evaluate the original two symmetric matrices at the returned candidate. The same four Cartesian controls generate the position, both material tangents and their three second derivatives. The spectra control time at the material points where the hypotheses hold. Controlling the full closed surface additionally requires covering the material domain; curvature, ordered normal balls and the two endpoint amplitudes each retain their own tests.
