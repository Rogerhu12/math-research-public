# A mixed-volume test for the distance between two complete images with simultaneous motion of both endpoints

For compact images $A,B\subset\mathbb R^3$, let $\delta_E=\inf_{Q,b}d_H(QA+b,B)$, where $Q\in O(3)$ and $b\in\mathbb R^3$. Uniform closeness of images implies the same closeness of their convex hulls. This observation permits comparisons that include both handednesses with no registration variables. The [oriented normal-chain construction](R938-whole-image-circumradii-from-an-oriented-normal-chain-and-joint-spatial-changes.md) gives upper supports on a complete terminal image, including its unsampled material. Here those bounds can be combined linearly to change both physical endpoints in one finite step.

## One bound from an arbitrary template

Write $C=\operatorname{conv}B$. Let $K$ be any bounded solid convex polytope with consistently oriented faces. For each face let $a_f$ be its **area times its outward unit normal**. Triangulation into consistently oriented faces is allowed. Let $H_f\ge h_C(a_f)$, where $h_C(n)=\max_{x\in C}n\cdot x$. Suppose $v_A>0$ is a lower bound on the volume of $\operatorname{conv}A$. Then
\[
 \delta_E\ \ge\
 \max\left\{0,\frac{3\,V(K)^{2/3}v_A^{1/3}-\sum_f H_f}{\sum_f |a_f|}\right\}.
\]
Any number of templates and both endpoint orders can be used. The maximum of their lower bounds still applies to the same unlabelled images.

Indeed, a Hausdorff tolerance $s$ places a rigid copy of $\operatorname{conv} A$ inside $C+s\mathbb B$, with $\mathbb B$ the unit ball. In particular $V(C+s\mathbb B)\ge v_A$ independently of the registration. Minkowski's first inequality and the surface-area representation of the mixed volume give, for $T=C+s\mathbb B$,
\[
 3V(K)^{2/3} V(T)^{1/3}
 \ \le\ 3V(K,K,T)
 =\sum_f h_T(a_f)
 \ \le\ \sum_f(H_f+s|a_f|).
\]
The formulas also hold for lower-dimensional $C$ by continuity. They yield the displayed bound by taking a sequence of rigid motions approaching the infimum. Since $\sum_f a_f=0$, the sum of the actual supports is translation invariant. A uniform bound using an outer polytope or another translated complete cover respects the same cancellation. For the standard mixed-volume identity and inequality see Campi, Gardner, Gronchi and Kiderlen, [*Lightness functions*, equations (3)–(4)](https://doi.org/10.1016/j.aim.2012.08.015). The argument here applies these facts to complete image enclosures and to simultaneous spatial controls.

This template family is complete for the strict **volume** comparison using exact supports. If $V(C+s\mathbb B)<v_A$ and $T=C+s\mathbb B$ is solid, equality in Minkowski's inequality at $K=T$ gives a strict violation of the required bound. Approximating $T$ by full-dimensional convex polytopes preserves strictness by continuity of ordinary and mixed volumes. For a degenerate $T$, a small positive outer parallel body makes $T$ solid and still leaves its volume below $v_A$. Monotonicity of the supports transfers that strict test to $T$. Different congruent-volume bodies may require other invariants.

To compare known inner and outer hulls directly, let $P\subset\operatorname{conv}A$ and $C\subset U$. In dimension three, write $S$ for surface area and $M$ for the coefficient of $s^2$ in Steiner's polynomial. An $s$-close congruence implies each of
\[
 \begin{split}
 V(P)&\le V(U)+S(U)s+M(U)s^2+4\pi s^3/3,\\
 S(P)&\le S(U)+2M(U)s+4\pi s^2,\\
 M(P)&\le M(U)+4\pi s .
 \end{split}
\]
These follow by inclusion of the rotated and translated $P$ in $U+s\mathbb B$, monotonicity of the intrinsic volumes and the parallel-body formula. A strict violation of any row excludes the specified tolerance, in either endpoint order. This argument compares hulls of the actual images, without an embeddedness or reach hypothesis.

## Certified lower and upper operands

If actual labelled source points $x_i$ have enclosures $|x_i-\hat x_i|\le e$, take $P_0=\operatorname{conv}\{\hat x_i\}$ and verify $c+\rho\mathbb B\subset P_0$ with $\rho>e$. Then
\[
  c+(1-e/\rho)(P_0-c)\ \subset\ \operatorname{conv}\{x_i\}.
\]
For each unit $n$ one has $h_{\operatorname{conv}\{x_i\}}(n)\ge h_{P_0}(n)-e$ and $h_{P_0}(n)-n\cdot c\ge\rho$, which give the inclusion by support comparison. This supplies a source volume lower bound using only certified positions, with no assumptions on whether noisy data have the same hull triangulation. A rational inner polytope can be used in place of the full midpoint hull.

On the other endpoint, a whole-material upper support must cover every material parameter. If the normal-chain construction provides a finite list of outer vertices $v_I$ whose convex hull contains $C$, one can take $H_f\ge\max_I a_f\cdot v_I$. Thus the template faces need not use the normals of the measured supports. A rational inner or template polytope has rational triangle area vectors $a_f=(v_2-v_1)\times(v_3-v_1)/2$ and rational volume. The Euclidean norm in $\sum |a_f|$ is rounded up. Equivalently use a downward rational cube root for the source factor and upward support bounds. At any nonnegative proposed gap $s$ the comparison can instead be cubed after verifying that the right hand side is nonnegative. These are bounds on positions; merely computing a hull of terminal grid samples does not furnish $H_f$.

## A single finite step with both images free

Fix a full-dimensional source template $P$. At each vertex $v$ choose the generating rays $n_{vi}$ of its outer normal cone (the incident face normals suffice) and a fixed convex combination $p_v(c)$ of actual labelled positions of the moving source. These may be different labels and weights for different vertices. For spatial controls $c$, a common translation $z$ and a free scale $\lambda\ge0$, impose
\[
 n_{vi}\cdot p_v(c)\ \ge\ n_{vi}\cdot(z+\lambda v)\qquad(v,i).
\]
For every unit direction one of the vertices supplies its normal cone. Positive combination of the incident inequalities implies $h_{\operatorname{conv}A(c)}(n)\ge n\cdot(z+\lambda v)=h_{z+\lambda P}(n)$. Hence $z+\lambda P\subset \operatorname{conv}A(c)$ and the source volume cube root is at least $\lambda V(P)^{1/3}$. There is no fixed source pose or imposed correspondence between the source and target images.

On the target, either verified global affine support majorants or the normal-chain outer vertices can be used. In the latter case the directional bounds $h_i$ in the original full cover are variables constrained by valid majorants for the changed complete field. Each chain vertex $v_I(h)$ is linear in these three bounds. Add the inequalities
\[
 H_f\ge a_f\cdot v_I(h)\quad\text{for all }f,I,\qquad
 \sum_f H_f+s\sum_f |a_f|
 \le 3\,\lambda V(K)^{2/3}V(P)^{1/3}.
\]
With affine Cartesian motions at both endpoints and affine majorants for the target supports, these and the source normal-cone conditions are jointly linear in the shape coefficients and in $z,\lambda,s,H_f,h_i$. They remain convex for target majorants expressed as convex epigraphs. One can create or preserve a positive unregistered gap while seeking improvements to the first forms or the rolling-ball inequalities. A source label may move freely inside the finitely many inequalities that use it. Its presence in a source convex combination does not turn the unregistered distance into a material-displacement test.

Certified uncertainty in each source row is charged with its correct sign, and every target support must use the whole changed field. For a floating candidate, one can substitute the stored coefficients and re-evaluate the finite certificate outwards. Existing support-plane data or a distinct known material-displacement lower bound can be reused where their hypotheses hold. No numerical volume separation or complete shell qualification is asserted by this theorem.
