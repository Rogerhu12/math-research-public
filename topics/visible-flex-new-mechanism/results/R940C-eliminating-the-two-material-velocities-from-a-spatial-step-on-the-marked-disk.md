# Removing both material velocities from a spatial step on the marked disk

Let $X$ be the physical position at time zero, $h=dX^\top dX$ its actual metric and $g$ the fixed R940C target. On the free material disk write $z=x(\cos p,\sin p)$, where $x$ runs from the lower pole to the held upper circle. Changes below vanish on a neighborhood of the entire held circle. The prescribed phase on the free piece is a material rotation followed by the prescribed rigid motion in space.

## Physical and material variations

For a physical displacement $V$ and a material velocity $u$ the derivative of the metric of $(X+\epsilon V)\circ(\operatorname{Id}+\epsilon u)$ in the initial coordinates is
$$
B(V)_{ij}+L_u h_{ij}
=X_i\cdot V_j+X_j\cdot V_i+
u^k\partial_k h_{ij}+h_{ik}\partial_j u^k+h_{kj}\partial_i u^k.
$$
This follows by differentiating the two position derivatives. Two derivatives of $X$ suffice. Where $V=fN$ with the actual unit normal, $B(fN)=-2f\,\mathrm{II}$ for $\mathrm{II}_{ij}=N\cdot X_{ij}$. For merely $C^2$ positions a whole finite perturbation by this normal need only be $C^1$. A usable $C^2$ physical field instead fixes the measured world normals $n_l$ at selected labels and takes $V=\sum f_l(z)n_l$. Its metric columns are the first two terms of the displayed formula with the actual differentiated $f_l$. Away from their own centers these directions can include tangential motion.

There is an exact finite identity behind the linear split. On a free disk with an oriented $C^2$ immersion, let $S$ be a symmetric contravariant tensor with integrable coefficients and distributional $\operatorname{div}_h S=0$. Take a $C^1$ vector displacement $V$ compactly supported in the interior, and decompose it pointwise into $dX(u)+fN$. With the original material labels,
$$
\int S^{ij}\big[(X+V)_i\cdot(X+V)_j-h_{ij}\big]\,dA_h
=-2\int f S^{ij}\mathrm{II}_{ij}\,dA_h+
\int S^{ij} V_i\cdot V_j\,dA_h .
$$
Indeed the cross terms for $dX(u)$ contract to $2S^{ij}\nabla_i u_j$. Integration by parts gives zero. Continuous first derivatives of the compactly supported $u$ suffice by approximation in local charts. The exact quadratic term uses the whole Cartesian field. This identity also applies to $V=X\circ\Phi-X$ for a finite compactly supported registration $\Phi$; its actual normal component can be nonzero. The prescribed source-fillet stress and its two boundary works are treated in [R846](R846-equilibrium-stress-and-two-physical-boundary-works-on-the-complete-source-fillet.md).

## A finite system with the material velocity eliminated

At a common set of physical labels take the three entries of $g^{-1/2}(h-g)g^{-1/2}$, with weight $\sqrt2$ on the mixed entry. After weighting the rows, write $r$ for their vector. Write $A$ for their true Cartesian derivative in the physical columns and $U$ for the derivative in two components of the material vector. Add rows $K$ with residual $b$ for the signed principal curvatures at the same original physical labels. A material map preserves the unmarked physical image, so its columns in those rows are zero. The physical columns differentiate the normal, both fundamental forms and the actual shape eigenvalues. At a repeated eigenvalue one must use the eigenspace variation or re-evaluate both eigenvalues directly. The model may use a selected eigenframe there, and every proposed body must undergo the direct calculation.

For positive definite penalty matrices $R_x,R_u$ minimize
$$
\|r+Aq+Uu\|^2+\|b+Kq\|^2+q^\top R_xq+u^\top R_u u.
$$
Define $C=U^\top U+R_u$ and $P=I-U C^{-1}U^\top$. Completing the square in $u$ yields
$$
(A^\top PA+K^\top K+R_x)q=-A^\top P r-K^\top b,\qquad
u=-C^{-1}U^\top(r+Aq).
$$
The matrix $P$ is strictly positive definite. Indeed $v^\top P v$ is the minimum of $\|v+U a\|^2+a^\top R_u a$, which vanishes only at $v=0$. On $\ker(U^\top)$ it acts as the identity. The reduced solve therefore retains every row combination that the selected material columns cannot change. Positive regularization also retains some of the other combinations. No continuum divergence-free condition follows from a finite left null vector. A physical-only comparison solves the same system with $u=0$.

## Spatial changes and positive finite registrations

At a label $z_l$ choose an invertible real matrix $M_l$ and set $b_l(z)=(1-|M_l(z-z_l)|^2)_+^4$. The constant-direction columns $b_l n_l$ and $b_l [M_l(z-z_l)]_i[M_l(z-z_l)]_j n_l$ are $C^3$ across their cutoff. The second type has zero position and first derivative at its center and changes the second form there. All ellipses lie strictly inside the free disk. At the lower pole these are ordinary functions of the Cartesian disk coordinates.

For the material step choose only ellipses a positive distance from both the pole and the held circle. Put $V_m=\sum b_l a_l$ with planar coefficients $a_l$. On its support, $|\nabla b_l|\le 2\|M_l\|_{\rm op}$, since $8s(1-s^2)^3<2$ for $0\le s\le1$. A global Lipschitz upper bound is the maximum, over centers $i$, of the sums of $2\|M_l\|_{\rm op}|a_l|$ over the enclosing disks that meet disk $i$. Every set of ellipses containing a common point is included in at least one such neighborhood. If this bound is $L$, choose an integer $m>L$ and compose $m$ copies of $\operatorname{Id}+V_m/m$. Each copy is injective by the reverse triangle inequality. For each destination $z$ the equation for its inverse is the strict contraction $w=z-V_m(w)/m$. Thus the entire plane map is a $C^2$ orientation-preserving diffeomorphism. It fixes neighborhoods of the pole and the boundary, maps the disk onto itself, and preserves every hard jet. The derivative of the composed family at zero amplitude is $V_m$, for any fixed positive number of factors.

A spatial trial first forms $X+V$ and then composes that single position with the complete disk map. The full first and second derivatives include its mixed terms. At every phase the free part has the image of the corresponding rigid transform of $X+V$; the held cap retains its specified position. Consequently both the original physical labels and the registered samples are available for curvatures and ordered ball tests on the same body. Full metric errors use the registered positions compared to the fixed $g$. A finite improvement in the reduced model alone proves neither an improvement in those errors nor any all-material reach bound.
