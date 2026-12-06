# Finite spatial corrections at neighboring principal-curvature peaks

Use a physical ball of center \(C_i\) and radius \(r_i>0\), write \(s=(X-C_i)/r_i\), \(u=|s|^2\), and extend the following field by zero outside that ball:

\[
V_i(X)=e_i r_i^2(1-u)_+^5
\left(c_i+L_i\cdot s+\frac12s^TQ_i s\right),\qquad Q_i=Q_i^T .
\]

Different balls may use different axes. There is no restriction on their intersections. Define

\[
w_i=r_i|e_i|\left(\frac{21}{10}|c_i|+|L_i|+\frac{3}{16}\|Q_i\|_F\right).
\]

Join two distinct closed balls if their center distance is at most the sum of their radii. Let \(w\) be the largest total weight of a clique, including a one-vertex clique. When \(w<1\), the actual finite map \(\Psi(X)=X+\sum_i V_i(X)\) is a global \(C^2\) diffeomorphism. In fact the lower and upper Lipschitz factors are \(1-w\) and \(1+w\), respectively. The same bounds apply to every intermediate coefficient in \([0,1]\) multiplying each whole ball separately. Each zero field may be omitted from the graph.

To see the constants, drop the index and differentiate the scalar factor in the direction of arbitrary changes of the three spatial coordinates. Up to the factor \(r\), the constant term contributes at most \(10\max_{0\le u\le1}\sqrt u(1-u)^4|c|=(10/3)(8/9)^4|c|\). The term linear in \(s\) acts on \(L\) by the symmetric matrix \((1-u)^4[(1-u)I-10ss^T]\). Its tangential eigenvalue lies in \([0,1]\). The absolute value of its radial eigenvalue \((1-u)^4(1-11u)\) attains its negative-branch maximum \(2(8/11)^4<1\) at \(u=3/11\). Thus the whole linear contribution is bounded by \(|L|\), including arbitrary cancellation between the saved linear coefficients.

The quadratic gradient is \((1-u)^4[(1-u)I-5ss^T]Qs\). Its norm is at most \(\sqrt u(1-u)^4\max(1-u,|1-6u|)\|Q\|_{op}\). For the positive part use \(\max\sqrt u(1-u)^5=\sqrt{1/11}(10/11)^5\). For the negative part with \(u\le 1/2\), use \(6u-1\le4u\) and the bound \(4(3/11)^{3/2}(8/11)^4\). For \(u\ge1/2\), the function \(6u^{3/2}(1-u)^4\) decreases, giving the bound \(6(1/2)^{11/2}\). All three bounds are strictly below \(3/16\), as is seen by squaring the displayed rational powers. Assemble the actual symmetric \(Q\) before taking its Frobenius norm.

At every spatial point all contributing balls are pairwise adjacent. Consequently \(\|D\sum_i V_i\|_{op}\le w\) everywhere. The global difference bounds follow by integration on straight lines. For arbitrary target \(Y\) the map \(X\mapsto Y-\sum_iV_i(X)\) contracts all of \(\mathbb R^3\), so it has one fixed point. The differential has all singular values at least \(1-w\), and the inverse function theorem supplies the claimed regularity. For the lower reflected half use the reflected family of balls. If the upper balls miss a slab about the reflecting plane, the two families have no common active point, and the same bound suffices on the complete doubled space.

These coefficients are constant vectors for one field. At a moving time they may depend continuously on time, with a common strict bound, to define a path continuous in the spatial \(C^2\) topology. Time-dependent hard cap containment and exact identity of the fields on the entire hard collars require their own support or time-gate checks.

For an actual parametrized patch with position \(X\), tangents \(T_i\), Cartesian second derivatives \(A_{ij}\), and oriented unit normal \(N\), the finite traces are
\[
Y=\Psi(X),\quad Y_i=D\Psi(X)T_i,\quad
Y_{ij}=D\Psi(X)A_{ij}+D^2\Psi(X)[T_i,T_j],\quad
N_Y=\frac{D\Psi(X)^{-T}N}{|D\Psi(X)^{-T}N|}.
\]
All fields in this *sum* are evaluated at the same original spatial point. The inverse-transpose must use the full matrix for all participating axes. Curvature, signed normal balls, the fixed-reference material metric and area use these actual transformed traces. The derivative estimate controls global injectivity of the ambient correction; quantitative reach and a common metric impose further inequalities on the entire moving surface.
