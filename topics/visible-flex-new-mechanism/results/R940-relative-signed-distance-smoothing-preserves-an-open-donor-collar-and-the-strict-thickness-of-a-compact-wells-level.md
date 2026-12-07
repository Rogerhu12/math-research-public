# Smoothing a closed rolling surface while preserving an open analytic donor collar

Let \(S\) be a compact regular level of class \(C^{1,1}\) in \(\mathbb R^3\) with ambient reach at least \(\rho>0\). Let \(C\) be a compact portion of a known smooth embedded donor. Suppose \(S\) agrees with the donor on a relatively open neighborhood of \(C\), including a positive-width collar beyond its intended material boundary. For every \(r<\rho\) and every \(\delta>0\) there exists a smooth closed surface \(S'\), with the same components and topology, of reach at least \(r\) and Hausdorff distance less than \(\delta\) from \(S\). On an open neighborhood of \(C\) the surfaces agree as subsets, so all specified material jets there can be retained. Their diameters differ by at most \(2\delta\).

## Signed-distance proof

Orient \(S\) by a defining function. In a tube of width \(a<\rho\), its signed distance \(d\) is \(C^{1,1}\), has unit gradient and satisfies the almost-everywhere bound \(\|D^2d\|\le(\rho-a)^{-1}\). This follows from the two rolling spheres and differentiation along normal fibers, or by the principal-curvature transformation \(k\mapsto k/(1+vk)\) on the almost-everywhere twice differentiable set. The metric projection onto \(S\) is single valued throughout the tube. In a smaller tube above the smooth donor collar, \(d\) is smooth.

Choose a smooth cutoff \(\chi\) vanishing near \(C\), identically one outside the donor neighborhood, with its transition supported strictly inside the smooth collar. In a smaller full tube set
\[
 d_\epsilon=d+\chi(d*\varphi_\epsilon-d)
\]
using a nonnegative compactly supported smooth mollifier of total integral one. The smaller tube and its convolution stencils lie inside the first. \(d_\epsilon\) is smooth: in the cutoff transition \(d\) is smooth, and off that neighborhood it is fully mollified. Uniformly there, \(d_\epsilon\to d\) in \(C^1\), \(\inf|\nabla d_\epsilon|\to1\), and \(\limsup\|D^2d_\epsilon\|_\infty\le(\rho-a)^{-1}\). For the last statement, the Hessians of \(d\) and its convolution enter as a convex combination. All cutoff derivative terms tend uniformly to zero. There is no assertion of uniform Hessian convergence across the old mixed-cell interfaces.

For \(\epsilon\) small the new zero level is a single-valued graph along each old normal fiber, by the strictly positive normal derivative and the opposite signs on the two sides. It is therefore compact and homeomorphic to \(S\). Its closest-point projection to \(S\) converges uniformly to the identity along fibers, and its normals converge uniformly to the old normals. The graph is unchanged on an open donor neighborhood of \(C\).

Choose \(a\) sufficiently small that \((\rho-a)^{-1}<1/r\). For all chord pairs \(p,q\) sufficiently close on the new zero level, the segment lies in the smaller tube. Taylor’s integral remainder and \(d_\epsilon(p)=d_\epsilon(q)=0\) give
\[
 |N_\epsilon(p)\cdot(q-p)|
 \le \frac{\|D^2d_\epsilon\|_\infty}{2\inf|\nabla d_\epsilon|}|q-p|^2
 \le\frac{|q-p|^2}{2r}.
\]
For pairs with chord bounded below by this fixed local cutoff, the old Federer inequality with radius \(\rho\) has a uniform positive margin against the target \(r\). Uniform convergence of positions and normals transfers the inequality to those pairs as well. This proves the global reach assertion for both signs. If one connected component is wanted, taking the component containing the embedded donor preserves the same inequality on its point pairs.

## How to obtain the required genuine open collar

For the true inside-center family \(A=\{p-RN(p):p\in D\}\cup A_f\) of a smooth embedded disk \(D\), assume
\[
 |a-p-U N(p)|\ \ge R+U\qquad(a\in A,\ p\in D).
\]
Set \(c=R/(R+U)\) and use \(H(x)=\min_\mu\{|x-m|^2+cV\}\) as in the [unequal-radius construction](R940-unequal-interior-and-exterior-tangent-radii-control-opposite-curvatures-of-the-complete-wells-level.md). At every \(p\in D\) the single inside center \(p-RN(p)\) gives the primal value \(R^2\). The dual site \(p+UN(p)\) attains \(R^2\) by the displayed separation. The unique minimizing mean is therefore \(p-RN(p)\); \(\nabla(H-R^2)/(2R)=N(p)\). Wherever the full level is regular, the smooth interior of \(D\) is relatively open in the level by invariance of domain in a local surface chart. Retaining a compact subdisk gives the needed buffered agreement. A finite collection of hard sites supplies individual first jets; it does not itself supply this open-neighborhood hypothesis.

On the nonreal native disk one can retain the material core \(P\le3.999\) within the complete genuine donor \(P\le4\). The native radial speed obeys \(P_s\ge1\), hence each of the eight prior rim markers moves by at most 0.001 at either endpoint of the prescribed phase range. In the full orthogonal-and-translation displacement quotient the resulting marker lower bound is at least \(2.452416319041-0.002\). This estimate addresses the hard marked motion. A closed common metric, actual realizations at the other times, and unmarked displacements require their own evidence.
