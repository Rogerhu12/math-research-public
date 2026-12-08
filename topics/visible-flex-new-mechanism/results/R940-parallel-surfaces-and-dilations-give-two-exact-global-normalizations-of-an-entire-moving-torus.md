# Two exact integral normalizations for a moving torus

Let $X$ be an oriented closed smooth embedded torus, $g$ its first fundamental form, $B_{ij}=N\cdot X_{ij}$, $S=g^{-1}B$, $H=\tfrac12\operatorname{tr}S$, $A=\int dA$, $J=\int H\,dA$. For a parallel displacement $d$ below its normal injectivity radius and a dilation $l>0$, write $Y=l(X+dN)$. Differentiating $N_i=-S_i{}^j X_j$ and using $\int K\,dA=0$ gives
$$
 g_Y=l^2(I-dS)^Tg(I-dS),\qquad
 A_Y=l^2(A-2dJ),\qquad J_Y=lJ .
$$
These formulas require $I-dS$ positive and the displacement to retain the intended embedded sheet. For the integral identities alone an orientation-preserving immersed parallel sheet suffices. Indeed the transformed principal curvatures are $k_i/[l(1-dk_i)]$, the area factor is $l^2(1-2dH+d^2K)$, and their product gives the pointwise transformed mean-curvature density $l(H-dK)dA$.

For a continuous family with $J_t$ of one nonzero sign, fixing the initial values $A_0,J_0$ specifies the two shape parameters
$$
 l_t=J_0/J_t,\qquad d_t=(A_t-A_0/l_t^2)/(2J_t).
$$
More generally the initial parallel offset $d_0$ may be selected by replacing $A_0$ with $A_0-2d_0J_0$. The preceding formulas then give common total area and common integrated signed mean curvature wherever the regular branch persists, with fully released pointwise mean and Gaussian curvature. For smooth-time isometric deformations the total mean curvature is invariant by the Euclidean variation identity on a closed surface. The stronger smooth-time hypothesis is only needed for that interpretation. The research problem permits continuous time in the spatial $C^2$ topology.

There are genuine world-shape freedoms left before this normalization. For an orientation-preserving affine linear map $M$, setting $T$ to the two tangent row vectors, $t=\lVert M^{-T}N\rVert$, gives
$$
 g_M=(TM^T)(TM^T)^T,\quad B_M=B/t,\quad
 dA_M=(\det M)t\,dA,\quad
 J_M=\tfrac12\det M\int\operatorname{tr}(g_M^{-1}B)\,dA.
$$
In particular each material coordinate and all principal curvatures of the affine-parallel correction can be computed from the original position and its two spatial derivatives. This permits independent checks of both marked periods, every material Gram entry, all three rolling-ball inequalities and the actual diameter and displacement after the shape change. Common total area and common total mean curvature alone leave local metric variations.

The native implementation [evaluates five symmetric trace-free linear directions and corrects their parallel surfaces](../scripts/r940_match_the_marked_periods_area_and_integrated_mean_curvature_of_the_actual_redistributed_torus_by_world_affine_maps_and_parallel_surfaces.py). The eleventh actual parent already exhibited both intrinsic area and marked period drift across three independent layouts. Its [physical Hodge receipt](../notes/2026-12-08-the-complete-eleventh-torus-has-a-marked-period-and-total-area-drift-before-any-choice-of-harmonic-origin.md) gives the true values before this new correction. The present identities are exact geometric formulas. Success of a particular physical trial requires its own geometry and period receipt.
