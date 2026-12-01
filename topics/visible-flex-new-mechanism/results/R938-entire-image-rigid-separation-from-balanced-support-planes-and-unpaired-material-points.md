# Entire-image rigid separation from balanced support planes and unpaired material points

Let $A,B$ be nonempty compact subsets of three-space. Their points may be represented by different material charts or have no prescribed correspondence. Write $h_K(n)=\max_{x\in K} n\cdot x$ and define $d_E$ as the infimum of the Hausdorff distance between $QA+b$ and $B$, over $Q\in O(3)$ and $b\in\mathbb R^3$. Complete outer bounds on the support of $B$, together with true material points of $A$, can prove $d_E>0$. Diameter separation is one instance. Several nonparallel support planes can prove separation even for congruent diameters.

## 1. Elimination of translation for an ordered comparison

Take finitely many unit vectors $n_j$ whose convex hull contains zero in its interior, upper bounds $u_j\ge h_B(n_j)$, and true points $p_i\in A$. The measured clearance after the best translation for a given $Q$ is
$$
m(Q)=\min_b \max_{i,j}(n_j\cdot Qp_i+n_j\cdot b-u_j)
=\max_{\lambda\ge0}\sum_{i,j}\lambda_{ij}(n_j\cdot Qp_i-u_j),
\qquad \sum\lambda_{ij}=1,\quad \sum\lambda_{ij}n_j=0.
$$
Indeed the positive spanning condition makes the maximum coercive in $b$, so it has a minimizer. At a minimizer the convex hull of the active normals contains zero, since otherwise a separating vector decreases every active plane. The associated convex weights attain the equality by cancellation of $b$. Any feasible weights give the opposite inequality at every $b$. Four active ordered pairs suffice by Carathéodory's theorem in three dimensions. The chosen source labels may coincide or differ. The balance condition is on target directions alone.

If $QA+b$ is within distance $s$ of $B$ at every point, every indicated plane violation is at most $s$. Thus
$$
d_E\ \ge\ \max(0,\min_{Q\in O(3)}m(Q)).
$$
No assumption on convexity, reach, regularity, or matching labels was used for this lower bound. If enclosures for the $p_i$ have independent Euclidean errors $e_i$ and bounds for $u_j$ have additional upper errors $a_j$, one subtracts $\sum\lambda_{ij}(e_i+a_j)$ from the tested expression. Using actual enclosing intervals already pays these errors.

## 2. A different set of planes on each rotation cell

Cover the proper and improper components by unit-quaternion charts, with a fixed reflection for the improper component. For any fixed balanced weights and any fixed association of their planes to actual source points, the quantity in §1 is affine in the entries of $Q$. On the chart $q_k=1$, $|q_l|\le1$, it is a quadratic polynomial divided by $1+\sum_{l\ne k}q_l^2$, including the constant offset. For a proposed $s\ge0$, clear this positive denominator and strictly bound the resulting quadratic below on the cell. Interval Bernstein coefficients or a bound on its linear and quadratic terms suffice. The weights, source points and target planes may be different on every cell. The test requires the entire terminal support bound for every used plane. A support value measured on a sampled mesh may instead be used to choose the planes for a later outward evaluation.

If a positive margin $\min_Qm(Q)-s$ exists, finitely many such cell tests suffice. At each pose choose active weights as in §1. Their strict lower bound remains strict on an open neighborhood of that pose by continuity. Compactness gives a finite subcover, and sufficiently fine dyadic chart subdivision is subordinate to it. With rational source enclosures, rational upper support bounds and rational raw directions $v_j$, the balance can be imposed exactly in raw directions. Use the inequalities $v_j\cdot(Qp_i+b)-u'_j\le s|v_j|$, impose $\lambda\ge0$, $\sum\lambda v_j=0$, and test whether $\sum\lambda(v_j\cdot Qp_i-u'_j)>s\sum\lambda|v_j|$. Then a common positive normalization of the weights is immaterial. Feasible floating LP multipliers alone never certify an exact balance. Solve the at-most-four homogeneous balance columns exactly for the selected support when the raw directions are rational, or verify a separate bound on the translation before accounting for any balance residual. The quaternion rotation covering and whole-position error transfers already used for [registered material amplitude](R938-registered-material-amplitude-from-rotation-cells-with-independent-active-labels.md) apply to this distinct support expression.

## 3. Which distance becomes exact

Let $A_c=\operatorname{conv}A$, $B_c=\operatorname{conv}B$. For each fixed pose,
$$
d_{\to}(QA_c+b,B_c)
=\max\{0,\max_{|n|=1}[h_A(Q^Tn)+n\cdot b-h_B(n)]\}.
$$
The inequality from left to right follows by supporting a nearest point of $B_c$ to a point outside it with the plane normal to their difference. The reverse follows by testing any support direction against the nearest point. Maximizing over points of $A_c$ uses the same support values as maximizing over $A$.

As source points become dense in $A$, normals dense in the sphere and upper support errors uniformly tend to zero, the positive part of the pose-minimized expression converges to the best directed convex-hull containment distance. To see uniformity in the translation, keep a fixed positive-spanning set of normals throughout. For all $Q$ a comparison with $b=0$ gives a fixed finite objective ceiling. A retained normal has dot product at least $c|b|$ with any $b$, for one $c>0$ independent of its direction. Bounded source points and upper supports then give a uniform bound on every minimizing translation. On that compact translation ball the support functions and all rotation evaluations are equicontinuous. Uniform approximation of the maximum commutes with taking its minimum.

There is also a two-order version that uses the *same* translation and rotation. At a center $Q_*$ of a rotation cell use both families
$$
 n\cdot(Qp_i+b)-u_B(n),\qquad
 n\cdot y_j-u_A(Q_*^T n)-n\cdot b-R_A\|Q-Q_*\|,
$$
where $y_j\in B$ and $R_A\ge\max_{x\in A}|x|$ about the chosen source origin. The second family is valid because $h_A(Q^T n)\le u_A(Q_*^Tn)+R_A\|Q-Q_*\|$. The translation normals are now $n$ and $-n$, both independent of $Q$. The same four-plane balance applies to their union. With vanishing cell diameter, dense true points in each set, dense normals and uniform support accuracy, the same compactness argument gives exactly the rigid Hausdorff distance of the *two convex hulls*. This can be smaller than $d_E$ when nonconvex geometry carries the separation. A certified positive bound for the convex hulls is sufficient for the original full images in either case. The ordinary diameter test is recovered from two opposite planes and farthest source points in their common axis.

For shape changes of either endpoint, globally bounded point displacements $e_A,e_B$ reduce every directed or symmetric lower bound by at most $e_A+e_B$. Alternatively reevaluate the entire support functions for the changed endpoint. The radius and full isometry conditions still concern the actual moving surface and its fixed reference metric.
