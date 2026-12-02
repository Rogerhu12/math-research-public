# Admissible weighted refinements of the closed ribbon skin

The symmetric rank-four finite ribbon skin at \(r=.27375503111160604\) has a controlling Delaunay edge joining material \((1.94697667616,-.015)\) to \((3.44609071250,.015)\). Its exact full-skin formula evaluated on the floating input gives radius .18168897333 and diameter 2.17465260190. Equal-radius convex-hull additions can be restricted by the exterior tangent balls. A smaller auxiliary radius provides a continuous degree of freedom with exactly zero initial change of the body. [Original geometric job](https://github.com/Rogerhu12/math-research-public/actions/runs/46883671089/job/143469055132)

## Redundant sites and rigorously admissible lifts

Keep the original ribbon sites \(c_i=p_i-rn_i\) at radius \(q_i=r\). For other centers use squared radii \(q_i^2\le r^2\). For a mixture with barycenter \(y\) and variance \(v\), define the body by
\[
 2rF(x)=\min_\lambda\{|x-y|^2+t v-\textstyle\sum_i\lambda_i q_i^2\}.
\]
Put a new center \(c=\sum_j\theta_jc_j\) at its old mixture's effective squared radius
\[
 q_0^2=\sum_j\theta_j q_j^2-t\sum_j\theta_j|c_j-c|^2.
\]
The added site is exactly redundant. In any new minimizing distribution replace its mass by the mixture \(\theta\). The law of total variance preserves the objective term by term, and the old distributions remain allowed. This statement also allows signed squared weights in the lifted regular triangulation; for an actual auxiliary solid ball one uses \(q^2\ge0\).

At a prescribed ribbon point \(p_i\), convexity of the objective in distributions gives the exact admissibility condition for the new weight:
\[
 q^2\le q_{\rm cap}^2(c):=
 \min\!\left(r^2,\ r^2+\inf_i\{t|c-c_i|^2-2r n_i\cdot(c-c_i)\}\right).
\]
The infimum is over every original material site, or over the continuous ribbon for literal ribbon interpolation. This is the directional derivative from the minimizing Dirac mass at \(c_i\) as in the equal-radius calculation. Every increase of \(q^2\) from \(q_0^2\) to the cap enlarges the body monotonically, preserves the jets, and leaves its diameter equal to \({\rm diam}(C_0)+2r\), since all centers stay in \({\rm conv}(C_0)\) and all squared radii are at most \(r^2\). The original generator balls still realize the diameter.

For a mixture of original equal-radius sites the difference between the uncapped upper weight at a fixed \(i\) and \(q_0^2\) equals
\[
 \sum_j\theta_j\bigl(t|c_j-c_i|^2-2r n_i\cdot(c_j-c_i)\bigr).
\]
If each unequal original pair obeys strict admissibility, any distribution supported on two distinct original sites gives a positive difference for every fixed \(i\). Compactness and continuity make its infimum positive for the continuous collar. The additional cap \(r^2\) also has positive slack since the mixture has positive variance. This guarantees a nonzero admissible weight increment even in circumstances in which installing a full radius-\(r\) ball at that barycenter would be impossible. Other mixed cells can become limiting as the weight increases; global diameter preservation alone gives no thickness monotonicity.

## Global weighted mixed-cell measurement

Put \(w_i=q_i^2/t\) and use the regular Delaunay subdivision dual to the power diagram of the weighted sites. Each dual point \(z\) of a simplex \(T\) has common power \(Z=|z-c_i|^2-w_i\), \(i\in T\). Let \(o\) be the equal-power center in \({\rm aff}(T)\), with signed common power \(R\). The active lower convex graph is now the interpolation of \(|c_i|^2-w_i\). Its subgradient at \(y\in T\) includes \(2z\) precisely at the common power witnesses. The same prox calculation yields \(x=(1-t)y+tz\), \(y-o\perp z-o\), and \(\nabla F(x)=(x-y)/r\).

The weighted variance \(v_p=v-\sum_i\lambda_iw_i=R-|y-o|^2\) traverses an interval \([L_T,U_T]\) independently of the power \(Z\in[A_T,B_T]\), where
\[
 L_T=-\max_{i\in T}w_i,\quad
 U_T=\min_\xi\max_{i\in T}(|\xi-c_i|^2-w_i).
\]
Indeed \(v_p\) is concave on \(T\), so its minimum is achieved at a vertex. Its maximum is at the projection of \(o\) onto \(T\). If that projection is \(a\), the projection inequality shows that every site's power at \(a\) is at most \(R-|a-o|^2\). For a supporting probability with barycenter \(a\), the average power at any other center \(\xi\) equals \(R-|a-o|^2+|\xi-a|^2\). These bounds prove the displayed minimax formula. \(A_T\) is the weighted alpha filtration; \(B_T\) is the largest incident full-cell power in the bounded case and \(+\infty\) on hull faces.

Since \(r^2|\nabla F|^2=t^2(Z-v_p)\), the zero equation is \(t^2Z+t(1-t)v_p=0\). Thus a mixed cell contributes exactly the following interval of squared powers, provided it is nonempty:
\[
 \max\!\left(A_T,-{1-t\over t}U_T\right)
 \ \le Z\le\
 \min\!\left(B_T,-{1-t\over t}L_T\right).
\]
Here \(r|\nabla F|=t\sqrt{Z/(1-t)}\). Let \(Z_*\) be the lowest left endpoint among contributing cells. Taylor's global two-point inequality gives
\[
 {\rm reach}\{F=0\}\ge
 \min\!\left(1,{1-t\over t}\right)t\sqrt{Z_* /(1-t)}
\]
when \(Z_*>0\). For \(t=1/2\) the Hessian on an open mixed cell still has eigenvalues \(\pm1/r\); the tangent-plane curvature argument in the [symmetric skin proof](R938-a-closed-Whitney-skin-through-an-oriented-ribbon-with-global-diameter-and-reach.md) gives equality. The original unweighted computation is recovered with \(A_T=A_T^{\rm unweighted}-r^2/t\) and \(U_T=M_T^{\rm unweighted}-r^2/t\). The topology of a regular weighted skin is read from the weighted alpha complex at power cutoff zero under the hypotheses of Edelsbrunner's body homotopy theorem.

The ordinary, unweighted Čech filtration cannot replace \(U_T\) when radii differ. For a simplex of at most four sites it can be computed recursively. If its equal-power center in the affine span lies inside the simplex, \(U_T=R\). Otherwise the concave maximum is attained on its boundary and \(U_T=\max_{F\ {\rm facet\ of}\ T}U_F\), starting with \(-w_i\) at a vertex. This gives a finite computation of the actual weighted body and its limiting patch. It supplies neither a longitudinal metric nor the isometric time evolution of a closed surface.

Primary geometry: H. Edelsbrunner, *Deformable Smooth Surface Design*, §§5–7, including Theorem 18. The GUDHI 3.11.0 regular triangulation and weighted alpha synthesis use the signed power weights above. [Primary paper](https://www.cs.ucdavis.edu/~amenta/s09/edels-skin.pdf) · [Versioned GUDHI manual](https://gudhi.inria.fr/python/3.11.0/delaunay_complex_ref.html)