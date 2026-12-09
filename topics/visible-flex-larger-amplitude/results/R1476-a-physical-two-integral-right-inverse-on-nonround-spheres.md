# R1476 — A physical two-integral correction near every nonround immersed sphere

**已证明。** This gives independent actual-position corrections of area and total mean curvature, and a uniform local correction for a compact family. It does not establish a common-metric movie or a quantitative correction neighborhood large enough for the current candidates.

## Statement and variation formulas

Let $F:S^2\to\mathbb R^3$ be a $C^2$ immersion. Choose a continuous unit normal $N$ and use
$$
II_{ij}=\langle F_{ij},N\rangle,\qquad dN=-dF\,S,\qquad
H=\tfrac12\operatorname{tr}S,\qquad K=\det S.
$$
Write $A(F)=\int dA$ and $M(F)=\int H\,dA$. For every smooth material vector field $W:S^2\to\mathbb R^3$,
$$
DA_F(W)=-2\int H\langle W,N\rangle\,dA,\qquad
DM_F(W)=-\int K\langle W,N\rangle\,dA.                 \tag{1}
$$
The linear map $W\mapsto(DA_F(W),DM_F(W))$ has rank two exactly when the image of $F$ is not a round sphere.

For smooth $F$, a normal variation $W=fN$ gives
$\delta g=-2fII$ and $\delta S=\nabla^2f+fS^2$ in this convention.
Combining the area variation with half the trace of the second identity gives
$\delta(H\,dA)=(\tfrac12\Delta f-Kf)dA$. The Laplacian and the tangential divergence integrate to zero, proving (1). For $C^2$ immersions, approximate $F$ in $C^2$ by smooth immersions with consistent normals, with $W$ fixed. On the open set of immersive two-jets, the two functional densities and their directional derivatives are smooth algebraic functions of those jets. Compactness gives convergence of their integrals and of the right sides of (1). Thus (1) remains valid.

## Only a round sphere can lose rank

If the two rows are dependent, smooth $W$ separate continuous vector densities, so some constant nonzero pair $(a,b)$ satisfies $2aH+bK=0$ everywhere. The possibility $H\equiv0$ is impossible: $\Delta_gF=2HN$ would make all three coordinate functions harmonic on a compact connected surface. The possibility $K\equiv0$ contradicts Gauss--Bonnet. Hence the remaining relation is
$$
K=cH,\qquad c\ne0.
$$
Reverse $N$ if necessary so that $c>0$. At a maximum of $|F-o|^2$ with positive radius, $F-o$ is normal and
$$
g+\langle F-o,N\rangle II\le0.
$$
This is a strictly elliptic point. There $K=cH$ forces both principal curvatures positive. The identity
$$
(\kappa_1-c/2)(\kappa_2-c/2)=c^2/4
$$
and $c/2=\kappa_1\kappa_2/(\kappa_1+\kappa_2)<\min(\kappa_1,\kappa_2)$ at that point imply, by connectedness and continuity, $\kappa_i>c/2$ everywhere.

The $C^1$ Gauss map is a local diffeomorphism. Compactness makes it a covering of the round sphere; since the target is simply connected, it is globally invertible. Parametrize by $\nu=N$ and put $h=\langle F,\nu\rangle$. Then
$$
F=h\nu+\nabla h,\qquad \nabla^2h+hI=-S^{-1}.
$$
Here the chosen normal is inward. The reparametrized $F$ is $C^1$, which makes $\nabla h$ continuously differentiable and hence $h\in C^2$. Taking traces yields
$$
\Delta h+2h=-\operatorname{tr}S^{-1}=-2/c.
$$
The kernel of $\Delta+2$ on the round sphere consists exactly of the degree-one spherical harmonics. Therefore $h=-1/c+v\cdot\nu$ and $F=v-\nu/c$, a round sphere. Conversely, on a round sphere $K/H$ is constant and the two rows in (1) are proportional. This proves the statement.

## A uniform correction by actual positions

Let $t\mapsto F_t$ be continuous into $C^2$ immersions for $0\le t\le1$, and suppose none of the images is round. At each $t$ choose two smooth material Cartesian vector fields giving independent rows. Independence persists in a time neighborhood. A finite cover yields a single finite list $W_1,\ldots,W_n$ whose two-by-$n$ derivative matrix $J_t$ has full row rank for every $t$. Thus
$$
D_t=J_t^T(J_tJ_t^T)^{-1},\qquad J_tD_t=I_2,
$$
is continuous and uniformly bounded.

If a continuous matrix family $Q_t$ obeys $\langle Q_tF_t,N_t\rangle>0$ everywhere, the same construction can instead use $W_j(t)=\chi_jQ_tF_t$ with finitely many smooth material scalar functions $\chi_j$. The positive weight and the nonproportional continuous functions $H_t,K_t$ ensure two independent scalar tests at each time; the same finite-cover argument applies. If variations must vanish on a prescribed region, their restricted rank must be proved separately: the unrestricted theorem alone does not supply it.

For either choice define the true-position map
$$
P_t(a)=(A,M)\left(F_t+\sum_j(D_ta)_jW_j(t)\right),\qquad a\in\mathbb R^2.
$$
It is continuously differentiable in $a$, jointly with $t$, and $DP_t(0)=I_2$. Choose $r>0$ so that all these maps are immersions for $|a|\le r$ and
$\sup_{t,|a|\le r}\|DP_t(a)-I_2\|\le1/2$. Such an $r$ exists by compactness. For any continuous target $y_t$ satisfying
$\sup_t|y_t-P_t(0)|\le r/2$, the map
$$
a\longmapsto a+y_t-P_t(a)
$$
is a contraction of the closed $r$-ball into itself. Its unique fixed point $a_t$ is continuous in $t$ and satisfies
$|a_t|\le2|y_t-P_t(0)|$. The resulting actual positions have the two target integrals exactly and vary continuously in spatial $C^2$. At every time whose target already equals the original integrals, uniqueness gives $a_t=0$ and fixes the entire original position map.

A positive definite cost on the finite coefficient space gives the corresponding weighted right inverse by the same formula with that cost's inverse. Strict embedding or normal-tube margins can be retained only after placing these corrections inside a separately established open $C^2$ neighborhood. The induced metric, diameter, material displacement and reach always belong to the corrected positions.

## Application boundary and records

The theorem does not quantify $r$ for R1475's approximate movies. It proves local solvability of two scalar constraints, not the three pointwise Gram equations. In the exact R1475 input the target moments can be constant. For its distinct floating near-root input, the numerical experiments interpolate the two measured endpoint targets so that both endpoint positions stay fixed.

The complete proof source and original affine reconstruction receipts are in pure blob b890fc92895e6592b444ef55b9c9e04a71b25a5d. The actual-position numerical work and every completed failed budget remain in [the two-integral note](../notes/2026-12-09-actual-area-and-mean-curvature-position-correction.md). The main task remains open.
