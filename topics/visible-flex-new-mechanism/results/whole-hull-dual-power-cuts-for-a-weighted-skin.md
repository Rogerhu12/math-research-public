# Convex optimization of a weighted skin center over the entire source hull

Fix the finite true ribbon samples \(p_i,n_i\), a common radius \(r>0\) and \(0<t<1\). The original centers are \(b_i=p_i-rn_i\), with squared weight \(r^2\), and the original convex hull is \(H=\operatorname{conv}\{b_i\}\). A corrected shape may already contain additional centers of smaller weights. To preserve the finite marked ribbon values and normals and keep the full diameter unchanged, a new center \(z\) of squared weight \(q^2>0\) must satisfy the sufficient original-site conditions
\[
 z\in H,\qquad q^2\le r^2,\qquad
 q^2\le r^2+t|z-b_i|^2-2r\,n_i\cdot(z-b_i) \quad\hbox{for every }i.
\]
All original sites stay in the construction. These conditions leave the support diameter \(\operatorname{diam}H+2r\) unchanged. The constrained sites are the original finite sample set. True continuous ribbon conditions require an independent uniform estimate.

For a regular power diagram, the current support at a point \(a\) in its dual complex is
\[
 S(a)=\max_j\{q_j^2-t|c_j-a|^2\}.
\]
A new center strictly changes the power support at \(a\) exactly when \(q^2-t|z-a|^2>S(a)\). Let \(a_1,\ldots,a_k\) be any finite set of such test points. The globally optimal minimum improvement under the complete hull and finite contact constraints is the solution of a convex program (three position coordinates and two scalars). Fix \(a_0\), write \(v=z-a_0,\ d_j=a_j-a_0,\ e_i=a_0-b_i\), and put \(\eta=q^2-t|v|^2\). Maximize \(\delta\) subject to
\[
\begin{aligned}
&a_0+v\in H,\qquad \eta+t|v|^2\le r^2,\\
&\eta\le r^2+t|e_i|^2-2r\,n_i\cdot e_i+(2t e_i-2r n_i)\cdot v,\\
&\delta\le \eta+2t\,v\cdot d_j-t|d_j|^2-S(a_j).
\end{aligned}
\]
The proof is expansion of the squared norms. All the non-diameter constraints except the one displayed quadratic are half-spaces. Allowing \(q^2\le0\) in this program is a relaxation of the nonzero size condition. Every returned site is verified to have \(q^2>0\) before it is admitted. A feasible site with positive size attaining the relaxation optimum solves the positive-size problem as well.

A succession of linear programs gives a two-sided objective check. At every cut \(w\) use the necessary affine inequality \(\eta+2t w\cdot v\le r^2+t|w|^2\). Each resulting LP optimum upper bounds the true optimum. Its primal \(v,\eta\) yields an admissible point for the unrelaxed program by reducing \(\eta\) to \(\min(\eta,r^2-t|v|^2)\), and reducing \(\delta\) by the same amount. Its value is a lower bound provided the remaining affine constraints hold. Add \(w=v\) and repeat. With floating LP input and solvers these are numerical objective brackets until residuals and the dual signs have validated enclosures. For the finite \(D_2\)-symmetric data one may reconstruct \(z\) by nonnegative barycentric coefficients of at most four original hull vertices and apply each of the four original site permutations to those same coefficients. Each image point remains in the true original finite hull. Admissible weights are recomputed against all four orbits and all recorded contacts.

## Which physical defects are being cut

For a regular simplex with common dual power \(\theta\), its dual \(a\) lies in the corresponding closed power face, satisfying \(|a-c_i|^2-q_i^2/t=\theta\) at the active generators. The mixed-cell reach formula supplies the lowest feasible \(\theta\) at zero level. One selected point can certify contact with a particular old dual face; improving finitely many such supports alone does not guarantee an improved reach. Every admitted set must have its entire new regular complex, zero-level feasible mixed cells, diameter and weighted-body topology recomputed. Lowering the global minimum is possible even after all selected old supports have been raised.

In particular, for an active singleton \(j\), the physical patch is a sphere of radius \(q_j\). In the notation \(A_j,B_j\) for the least and greatest dual powers of its Voronoi cell, assume its three-dimensional power cell has nonempty interior. Under this hypothesis an open part of that sphere is exposed if
\[
 A_j<\frac{1-t}{t}\frac{q_j^2}{t}<B_j.
\]
Indeed at a singleton the simplex-side power is \(-q_j^2/t\); the zero-level equation forces its dual power to the middle value. The nonempty convex interior is dense in the full-dimensional Voronoi cell. Under the strict inequalities it contains points of power on both sides of the middle value; the segment joining two such interior points stays in the interior. Under the strict inequalities an interior level point on the positive-radius sphere and then an open patch exist. The curvature of that patch yields \(\operatorname{reach}\le q_j\). Closed inequalities alone can describe boundary contacts. This gives a precise test for whether a small repair site itself limits thickness and whether the site must be hidden or replaced. The implemented actual-radius optimization also considers removal of a complete added orbit followed by independent whole-geometry verification.
