# Exact completion of any finite set of collars near elliptic paraboloids by one positive metric

**Proved.** In the [simultaneous disk theorem](./R940-simultaneous-positive-disks-with-full-height-and-all-but-finitely-many-normal-data.md), all the nonconstant conditions can also be eliminated, with **no change of the exterior**. More precisely, for each fixed finite list of distinct positive diagonal $B_i$ of common determinant, and any sufficiently small prescribed tolerance on $H,w_i-Q_i$ in $H^{s+2}$, there is a neighborhood of the model data (including small $\tau$) on which a single common metric inside the disk realizes every given pair of Cauchy traces satisfying $J_i=0$. The boundary jets of the metric remain as prescribed there. The full exterior collar hypotheses of that theorem suffice, giving a $C^2$ join. One can choose the solutions smoothly on such data locally. There is no uniformity asserted as the tolerance goes to zero, as two curvatures approach each other, or as the number of poses grows.

The freedom used below is in the **common interior tensor**. The construction does not allow the whole target metric to be specified in advance. One chooses it once for the entire list. In particular one cannot apply the theorem independently at every finite level of a time refinement and then claim a fixed metric in the limit.

## Keep the null directions in the disk construction

Use the notation of the preceding proof. Let $\mathcal P$ be its adjoint polynomial space and $\mathcal P_0$ the constant tuples. Identify $\mathcal P$ with its boundary space $E$ by $p\mapsto(p_i\nu^t C_i\nu)_i$. Use the pulled back boundary Gram inner product, denoted by $\langle\, ,\,\rangle_b$. Set $V=\mathcal P\ominus\mathcal P_0$ in this inner product. The dimension of $V$ is $(N-1)(N-2)/2$. The case $V=0$ was proved already.

In applying the earlier inverse, keep an additional free parameter $k=(H_k,u_k)$ in a finite-dimensional subspace of the clamped kernel $\ker M$ to be chosen shortly. Add it before solving on the image of the right inverse. Denote the resulting normal correction, identified with $\mathcal P$, by $c(k,d)$ where $d$ collects the data and $d_*$ is the model at $\tau=0$. We need to annul
$$
                    A(k,d)(p)=\langle p,c(k,d)\rangle_b,\qquad p\in V.
$$
Then $c$ is constant in the polynomial identification. The $J_i$ argument eliminates exactly these constants, since it compares a given uncorrected pair with the pair corrected by a multiple of $\nu^t C_i\nu$ at each pose separately. The condition $J_i=0$ for given data can be evaluated with $H=0$ and any nearby lift.

At $d_*$ the correction vanishes at $k=0$ and has zero first derivative in the free directions. Pair the equation to order two against $p$. The curvature term $\mathcal R(h+H)$ at $\tau=0$ is linear and the only nonlinear term is the negative height determinant. By Green's identity,
$$
 A(k,d_*)(p)=Q(k)(p)+O(\|k\|^3),\quad
 Q(k)(p)=\sum_i\int_D p_i\det D^2u_{k,i}
       =-\frac12\sum_i\int_D (\nabla u_{k,i})^t
                  \operatorname{cof}(D^2p_i)\nabla u_{k,i}.
$$
For the last identity integrate the cofactor form twice using the divergence-free Hessian cofactor and clamping, then integrate once more. Both the equation and the correction are smooth, so this Taylor expansion can be differentiated in finite-dimensional kernel coordinates.

## Every nonzero test sees both signs inside any open subdisk

Take any small ball $U$ in the open first quadrant of $D$. Start with a smooth test $\psi$ supported there and sum its four reflected copies. Set
$$
 u_{k,i}=\prod_{j\ne i}L_j\,\psi,\qquad
 H_k=2B_1\prod_{j\ne1}L_j\,\psi .
$$
Here $\psi$ now denotes the reflected sum. Since $\mathcal R(2B_1 f)=-L_1f$, this is in $\ker M$, compactly supported away from both the boundary and the origin.

For $x\in U$ and real $s'$ take the wave covector $\xi=(1,s')$. Use positive symbols $\ell_i(\xi)=\xi^t C_i\xi=a_i((s')^2+b_i)$, $b_i=\kappa/a_i^2$. Consider the vector in $V^*$ given by
$$
 W(x,\xi)(p)=-\sum_i \left(\prod_{j\ne i}\ell_j(\xi)^2\right)
                         \xi^t\operatorname{cof}(D^2p_i(x))\xi .
$$
Dividing by $-\prod_i\ell_i(\xi)^2$ gives
$$
 \sum_i\frac{(\partial_{11}p_i)((s')^2-b_i)-2(\partial_{12}p_i)s'}
                  {a_i^2((s')^2+b_i)^2}.
$$
Indeed $\partial_{22}p_i=-b_i\partial_{11}p_i$. Each summand is integrable on the full real line with integral zero, by oddness and the derivative of $s'/((s')^2+b_i)$. For nonzero $p\in V$ there is an $x$ in $U$ at which some Hessian is nonzero. Otherwise polynomiality and parity give a tuple of constants. At that point the displayed rational function cannot vanish identically. The distinct complex pole pairs force each numerator of degree at most two to be divisible by its own quartic denominator if their sum is zero. Thus the function takes both signs. So does $W(x,\xi)(p)$.

## Disjoint packets give a regular exact zero

For each unit $p\in V$ select a direction and point making the pairing strictly negative. Openness and compactness give a finite list with strictly negative minimum at every unit $p$. The maximum over unit $p$ of these minima is still strictly negative. Hence zero lies in the interior of the convex hull of this finite list, also after sufficiently small perturbations of all vectors. Move their points slightly inside $U$ to be distinct and choose disjoint small balls there with reflected copies still disjoint.

For one such ball choose a smooth real cutoff $\chi$ there with $\int\chi^2=1$. Before reflection use
$$
                  \psi_n(x)=n^{-(2N-1)}\chi(x)\cos(n\xi\cdot x).
$$
Each leading gradient of $u_{k,i}$ is the same signed sine times $\chi\,\xi\prod_{j\ne i}\ell_j(\xi)$, with remainder $O(n^{-1})$ in $L^2$. The square sine averages to $1/2$, and all four reflected integrals are equal by tensor symmetry. With the factor $-1/2$ above this gives convergence of the quadratic output to $\int\chi^2 W(x,\xi)\,dx$. First take the balls small enough and then the frequencies large enough. The **actual** quadratic outputs $q_l=Q(k_l)$ still have zero in the interior of their convex hull. All cutoffs and frequencies are now fixed and all Sobolev norms are finite.

There are strictly positive weights $\alpha_l$ summing to one with $\sum_l\alpha_l q_l=0$. For instance mix a small positive multiple of the uniform barycenter with a convex combination representing its small opposite. By disjoint supports,
$$
 Q\Big(\sum_l t_l k_l\Big)=\sum_l t_l^2 q_l .
$$
At $t_l=\sqrt{\alpha_l}$ this expression vanishes and its derivative is onto $V^*$. Divide $A(\epsilon\sum_l t_l k_l,d_*)$ by $\epsilon^2$. Taylor's formula with integral remainder gives a smooth extension to $\epsilon=0$ with exactly this quadratic value. Apply the ordinary implicit function theorem in a full rank subset of the $t_l$. For all sufficiently small **fixed** nonzero $\epsilon$ the original equations at $d_*$ have a zero with surjective derivative in these same coordinates. A second use of that theorem, now varying the data at this fixed $\epsilon$, gives an open neighborhood of exact zeros of the projected correction. All solutions are as close as desired to the models if $\epsilon$ is chosen small first and the neighborhood small afterwards. The preceding constant elimination and development complete the proof.

In particular the conclusion applies with a single finite list of five or seventeen distinct polar matrices. It needs exact common exterior jets, the collar regularity and neighborhood assumptions, and the given compatibility. The approximate whole spheres alone do not provide these hypotheses. The regular zero argument uses neither a vanishing allowed metric error nor a limit of metrics through different lists.