# R2290. The two-connection difference and uniform linear density on a material pair

Let $P,Q$ be $C^2$ immersions of the same compact surface, with a common finite atlas of rational interiors, finite piecewise smooth semialgebraic seams and finitely many singular chart endpoints. This includes the radial, mirror and pole conventions in R2151. Write $B,D$ for the two scalar second forms. At each point use
$$
 {\cal A}=\operatorname{span}\{B,D,(\Gamma^k(Q)-\Gamma^k(P))_{ij},\ k=1,2\}
 \subset\operatorname{Sym}^2 .
$$
The connection difference is tensorial. Suppose:

1. In each open cell the span has dimension three somewhere.
2. The two second forms never both vanish as tensors, including on the seams.

Then
$$
 (U,V)\longmapsto J_Q V-J_P U,\qquad J_P U=2\operatorname{sym}(dP^T dU)
$$
from $C^2$ fields has **uniformly dense range** in continuous symmetric tensors. In particular for every fixed tensor $H$ there are actual pairs $(P_\epsilon,Q_\epsilon)$ with
$$
 G(Q_\epsilon)-G(P_\epsilon)=G(Q)-G(P)+\epsilon H+o(\epsilon)
$$
and both displacements tending to zero in $C^2$. This result is about two movable sections, including a variable reference. It does not assert a bounded inverse or allow the reference to be fixed.

### The missing algebraic row comes from the connections

By Hahn–Banach and Riesz it suffices to kill a common equilibrium measure $S$ with contravariant symmetric tensor values. It annihilates each first-form derivative separately. Use $C^1$ variations by approximation. Normal tests give $B:S=D:S=0$. For the $P$ equation prescribe arbitrary compactly supported $C^1$ material covector $\eta$, and take the tangent field $U=dP\,G(P)^{-1}\eta$. The equation is
$$
 \int(\partial_i\eta_j-\Gamma^k_{ij}(P)\eta_k)\,dS^{ij}=0 .
$$
Use the same covector in the $Q$ equation. Subtraction cancels the derivative of the unknown measure and gives the two other algebraic rows. This uses the **same measure**, without inserting a different area element in each integral.

There is also a constructive local formula. On a smooth full-rank patch choose both tangent fields from the same $\eta$ as above and add respective normal fields $a n_P,b n_Q$. The entire prescribed tensor is obtained from the algebraic equation
$
 H=-2(\Gamma^k(Q)-\Gamma^k(P))\eta_k+2aB-2bD .
$
A smooth right inverse is given by transposing the three-by-four matrix and multiplying on the right by the inverse of its Gram matrix of rows. This realizes smooth compactly supported targets on that patch exactly at the linear level with the same support. Conditioning near rank loss and the cost of differentiating the coefficients are separate issues.

In each open cell remove nonzero scalar normalizing factors on the two normal rows. The minors are now rational. By the first hypothesis the measure is confined to a finite graph, including seams and isolated points. For example use one nonzero minor per cell, clear denominators, and cut its real plane zero set at the exceptional projections after removing repeated factors and separating vertical components. Polar arcs terminate at a single additional vertex.

### Balance at vertices without a stress sign assumption

As in R2129, cutoff affine tests exclude atoms. On an open edge only the tangent-tangent entry remains, by testing fields vanishing on the arc with arbitrary transverse derivative. For any regular edge coordinate $s$ one has $P_s S^{ss}=c\,ds$ with constant ambient vector $c$, and likewise for $Q$. Thus a loaded edge is straight in **both** images. After parametrization by arc length of its $P$ image the first force is a nonzero constant vector along that segment. Its endpoint terms add to zero at every vertex. This follows by integration on the finitely many edges, including singular endpoints since the restriction to the segment has finite length and the immersed material lift has bounded speed.

The limiting material tangent line exists at each loaded end by inverting $dP$ on its image. It is null for both forms by straightness and continuity. By the second hypothesis at most two material lines are possible. Distinct lines are independent under $dP$, so balance holds on each line separately. To see why negative weights cannot permit termination on one side, take an extreme vertex of the loaded $P$ graph for a linear height nonconstant on each of the finitely many loaded segments. Each incident loaded segment points strictly downhill. On each allowed line at most one such incident germ can occur: two with the same outgoing ray would coincide near the vertex by local injectivity of $P$. Hence no nonzero force can balance there. This contradiction proves density. The argument does not use a simple-eigenvalue or a positivity assumption.

Finally choose linear approximants at successively smaller tolerances and take $\epsilon$ sufficiently small for each one that the exact quadratic terms are $o(\epsilon)$ and the displacement is $o(1)$ in $C^2$. For a single chosen tolerance the cost is $O(\epsilon)$ in $C^2$. Given a finite symmetry group and invariant data, average the fields before taking the step. With $H=G(P)-G(Q)$ the actual relative norm using the new denominator also needs control of $J_P U$; the conclusion for a prescribed difference alone gives descent in the original measuring norm.

### Test on a material mirror

Write $x$ for the native radius of the cell and $q$ for longitude. On either mirror let $p$ denote the two profile coordinates of the immersion in the mirror plane, let $e$ be the signed transverse component of $P_q$ and $f=e_x$. Put
$$
 L=\det(p_x,p_{xx}),\quad N=\det(p_x,p_{qq}),\quad
 E=p_x\cdot p_x,\quad T=p_x\cdot p_{xx}.
$$
Here $p_{qq}$ denotes the appropriate two components of the ambient derivative. The normal row is a nonzero multiple of $(L,0,N)$ in tensor coordinates. The odd connection row has mixed coefficient $\Gamma^q_{xq}=f/e$. Consequently simultaneous nonvanishing at one mirror of
$$
 A=L_t N_0-N_t L_0,\qquad C=f_t e_0-e_t f_0
$$
certifies rank three at that label and in the adjacent interior. For a cell touching a knot, use its upper endpoint with the common second derivatives. The condition is open and concerns the actual two positions, even when the difference of their induced connections is very small.
