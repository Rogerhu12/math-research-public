# Collisions and cancellations of labeled poles on closed material surfaces

**Proved.** Consider an exact continuous isometric motion of a closed connected surface by $C^2$ immersions with a $C^2$ intrinsic metric. Let the rotation taking a reference tangent-normal frame to the corresponding moving one be rational in the real time parameter on a nontrivial interval. On a connected finite unbranched orientable cover suppose the rotation is given by
$$
 R(t,p)=\frac{A(t,p)}{\prod_{j=1}^d(t-\lambda_j(p))^{m_j}}                 \tag{1}
$$
with polynomial numerator of bounded degree with $C^1$ coefficients, $C^2$ nonreal finite pole labels, and positive integers $m_j$. Combine identical labels and remove factors common everywhere. Assume the indicated pole orders and distinctness hold off a closed set of area zero, and that a nonconstant label is constant on no open set.

* If the Euler characteristic is nonzero the motion is rigid.
* In the remaining case a nonrigid motion requires at least two moving labels with **different geodesic line fields and pole images intersecting in positive one-dimensional Hausdorff measure**. One can require the images to meet on the boundary facing infinity, as specified below.

In particular the first assertion applies to real analytic globally factored denominators and analytic numerators on a sphere. Multiplicities are arbitrary, several pole locations can coincide, and the actual highest coefficients can vanish on whole curves. For analytic data the exceptional-set conditions follow by removing all global cancellations and the null-set property of nonzero real analytic functions (also obtained locally by slicing in a direction with a nonzero finite derivative). Repeated products of quaternion factors with nonvanishing analytic leading terms and strictly nonreal root pairs of their norm quadratics are an example, including coincident factors. The labels can be read from the quadratics before multiplying. Genuinely branched material roots need a separate argument.

## A cutoff using the pole value alone

Fix one nonconstant label $\lambda=u+iv$. At points of the open good set of (1) the [arbitrary-order pole argument](./R940-rational-material-frame-rigidity-for-arbitrary-pole-orders-without-collisions.md) applies locally. In its notation the two tangent entries of the right null line of the leading coefficient are proportional to $d\lambda$ wherever $d\lambda\ne0$. Near real rank one the normal entry is nonzero and the complex unit covector $\xi$ in the residue formula satisfies
$$
            d\lambda\wedge\xi=0,\qquad d\lambda\wedge\nabla\xi=0.      \tag{2}
$$
Both statements also hold off the good set near any point of real rank one where $d\lambda\ne0$, with either continuous choice of
$$
                 \xi=d\lambda/\sqrt{\langle d\lambda,d\lambda\rangle}
$$
using the bilinear product. Indeed the denominator is nonzero near the point, and (2) is now a continuous identity true on a dense set. No bound for an individual Laurent coefficient near the collision set is needed.

Write $D=|d\lambda|$ for the Hermitian norm and $j$ for the density of $du\wedge dv$ in the oriented area form. On $D>0$ use $h=2j/D^2$. Near the zero set of $h$, $|dh\wedge d\lambda|\le C|h|$ on compact subpatches. To see this, use $\xi=\cosh s\,\theta_1+i\sinh s\,\theta_2$ in an oriented orthonormal coframe with $\theta_1$ in the direction of its real part. Then $h=\tanh(2s)$ and (2) gives $s_2=(\tanh s)\alpha_1$ for $\nabla\theta_1=\alpha\otimes\theta_2$, by the calculation in the [simple-pole proof](./R940-no-motion-of-a-closed-sphere-with-simple-moving-poles-in-the-material-frame.md). The estimate follows from this equation for $s_2$ and the factor $\tanh s$ on $s_1$ in the wedge.

Choose a smooth cutoff $\chi(D/\delta)$ zero up to 1 and one from 2 on, and a smooth bounded sign approximation $\sigma_\epsilon(h)$ equal to the sign for $|h|\ge\epsilon$, with derivative bounded by $C/\epsilon$. Integrate the exterior derivative of
$$
                    \chi(D/\delta)\sigma_\epsilon(h)\,u\,dv .
$$
At fixed $\delta$, the term differentiating the sign tends to zero by the estimate and dominated convergence, including at $h=0$. The term differentiating the first factor is bounded in absolute integral by $C\,\operatorname{area}\{\delta<D<2\delta\}$, since $|dv|\le D$ and $|dD|$ is bounded on $D>0$. Letting first $\epsilon$ and then $\delta$ go to zero gives $\int|j|=0$. Thus every moving label has rank at most one everywhere. On the regular locus its kernel lines are geodesic by (2), since there $\xi$ is real and parallel along its kernel.

## Extension of the geodesic lines through critical points

Choose a real unit projection $\pi$ of the complex plane such that $f=\pi\lambda$ has nonzero differential on a dense open set. This is possible simultaneously for all moving labels by excluding countably many projections, using a countable basis of open sets and a pair of unequal values in each. By Sard's theorem the union of the globally regular levels is dense, since a submersion maps an open set onto an open set. Each of their components is a compact simple closed geodesic, and $\lambda$ is constant on it.

These geodesics are disjoint. At any material point the limits of their tangent lines form a nonempty set with only **one** element. Indeed two different limits would give a transverse intersection of two short geodesic segments through that point. Such an intersection persists for close initial conditions on the regular components by continuous dependence for the geodesic equation and transversality. It cannot occur, even on a single simple regular component. By compactness of the projective fibers the extended line field is continuous, and it agrees with $\ker d\lambda$ wherever $d\lambda\ne0$ by continuity. Its orientation cover has a nonvanishing continuous tangent vector field. Multiplicativity of Euler characteristic under finite coverings and the Euler characteristic obstruction to such a vector field give $\chi(M)=0$.

If all labels are fixed, (1) places every spatial differential in a fixed finite-dimensional span, hence also the positions after translation by evaluation at a point. The [finite-dimensional rigidity theorem](./R940-a-finite-dimensional-position-space-contains-only-finitely-many-rigid-classes-at-one-metric.md) and continuity give rigidity, including on the original surface by surjectivity of the cover. This proves the first assertion.

## Overlap required even on a torus

Use a simultaneous projection $\pi$ as above and a perpendicular direction $e$ along its fibers. Let $Y$ be the union of the projected moving images, of positive length if at least one label moves. For $y\in Y$ take the last point $z$ of the union of the moving images on the line $\pi=y$, in the direction $e$. Discard the finitely many fixed heights of constant labels and the critical values of all moving projected labels. For almost every remaining $y$, every regular level component of every such label at that value meets the good set of (1) in full arclength measure. This follows by Fubini in countably many submersion charts since the exceptional set has area zero.

Take a component $\gamma$ for a label $\lambda_i$ attaining $z$. Then $\lambda_i=z$ all along $\gamma$. If any other moving label has the identical line field, it is constant along $\gamma$ since its differential annihilates that line even at critical points. That constant cannot be $z$ by the good points. We claim that some other label must take the value $z$ somewhere on this same component.

Otherwise $\lambda_i$ is separated from all other values along this particular compact curve. In the parallel tangent frame along $\gamma$ with first vector $T$ the unit tangent, the row $B(t)(T,\cdot)$ of the second form is regular through $t=z$ and $B(z)(T,T)=0$ at every good point by the [leaf argument](./R940-rational-material-frame-rigidity-for-arbitrary-pole-orders-without-collisions.md#removing-the-whole-pole-from-the-leaf). These identities extend across the remaining points: the row is rational by the spatial frame equation, and its Laurent coefficients on a small common circle around $z$ are continuous along $\gamma$. All negative coefficients and the indicated constant entry vanish on the dense good set.

Consequently for the moving orthonormal frame $P_t(s)$ along that geodesic, $P_t(0)^T P_t(s)$ extends holomorphically across $z$ by the same linear frame equation with initial value $I$. Its first column there is identically $e_1$. The integral of that column over the curve vanishes on the real interval by closure of the positions. The ray from $z$ in direction $e$ meets no remaining pole on the curve. Outside a large disk it connects to the real axis, itself pole-free. The integral must therefore vanish at $z$ as well, contradicting its value $\operatorname{length}(\gamma)e_1$.

This proves the claim. Thus all but a null set of the projected heights in $Y$ give actual coincidences with a different line field at the exposed value $z$. By finiteness, some pair has an intersection on this exposed set of positive projected outer length, hence of positive one-dimensional Hausdorff measure. It is the occurrence of other poles **on the same closed material leaf** that is required. Intersections of curves of pole values at isolated points cannot supply it.
