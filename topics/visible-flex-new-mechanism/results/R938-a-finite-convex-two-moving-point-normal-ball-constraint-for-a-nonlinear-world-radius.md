# A finite convex normal-ball constraint for two moving points of a nonlinear cylindrical radius graph

Consider a registered cylindrical surface
$$
 X_i=r_i e_i+\eta_i r_i^\lambda e_z,\qquad e_i=(\cos\phi_i,\sin\phi_i,0),\qquad 0<\lambda\le1 ,
$$
at two distinct sites of a fixed world chart. The functions $\eta,\phi$ are fixed. Let $r=r_0+d$, with $d$ and its first derivatives affine in the common control increment and vanishing at the zero increment. Allow a sitewise fixed trust $|d|\le T<r_0$. The two sites can include a fixed point with zero variations, and known orthogonal reflections preserving the vertical axis. All spatial vectors below use the actual registered world frame. Take site 0 as source, site 1 as target, let $b>0$ be the design radius, set $D=X_1-X_0$, write $D_0$ for its value at the incoming state, and let $J=DX_0$ denote the two tangent columns at the source. Assume the incoming and tested source charts have rank two. Set $\xi=(J_0^TJ_0)^{-1}J_0^TD_0$. Use hats for affine first-order expansions of the actual ambient vectors $D,J$ in the controls. In particular the horizontal parts of both hats are exact.

At each site put $f(r)=r^\lambda$ and take $A_k=\sup_{[r_0-T,r_0+T]}|f^{(k)}|$ for $k=2,3$. Define
$$
 e_X=\tfrac12 |\eta|A_2d^2,\qquad
 e_j=\tfrac12\bigl(|\eta_j|A_2+|\eta r_{0,j}|A_3\bigr)d^2
     +\tfrac12 |\eta|A_2(\gamma_j d^2+\gamma_j^{-1}d_j^2),
$$
for any fixed $\gamma_j>0$, $j=1,2$. The first bounds the absolute vertical remainder in position. For a tangent column, expand $\eta_j f(r)+\eta f'(r)(r_{0,j}+d_j)$. The three remaining terms after its affine part have absolute values bounded by $|\eta_j|A_2d^2/2$, $|\eta r_{0,j}|A_3d^2/2$ and $|\eta|A_2|d d_j|$. Young's inequality gives $e_j$. With $e_D=e_{X,0}+e_{X,1}$ and all derivatives in the following sum taken at the source, impose
$$
 2b\|\widehat D-\widehat J\xi\|+
 2(b+|D_{0,z}|)e_D+2b\sum_{j=1}^2 |\xi_j|e_j
 \le 2D_0\cdot\widehat D-|D_0|^2+\tau(2b-\tau),
 \qquad 0\le\tau<b. \tag{1}
$$
This is convex jointly in the controls and the penetration allowance $\tau$. A second-order cone and convex quadratic epigraphs suffice to represent it. The same $\tau$ may be shared over any collection of ordered pairs. Separate ordered constraints are required when interchanging the source and target.

Let $N$ be a unit normal at the tested source. Since $N\cdot J\xi=0$, the triangle inequality gives
$$
 |N\cdot D|\le \|\widehat D-\widehat J\xi\|+e_D+\sum_j|\xi_j|e_j .
$$
The identity $|D|^2\ge2D_0\cdot D-|D_0|^2$ gives a lower bound for $|D|^2$ in terms of $\widehat D$ by subtracting $2|D_{0,z}|e_D$. It follows from (1) that $2b|N\cdot D|-|D|^2\le\tau(2b-\tau)$. Consequently both distances $|D\pm bN|$ are at least $b-\tau$. This proves an actual finite-displacement condition against the two moving centers $X_0\pm bN$.

At the zero increment the residual in (1) equals the true two-sign residual $2b|N_0\cdot D_0|-|D_0|^2-\tau(2b-\tau)$. When $N_0\cdot D_0\ne0$ the residuals also have the same first derivative. Indeed $D_0-J_0\xi=(N_0\cdot D_0)N_0$ and differentiating $N\cdot J=0$ gives $\delta N\cdot D_0=-N_0\cdot\delta J\xi$. All explicit remainder terms vanish to second order. In particular this applies to any nonzero chord active at $\tau=0$. The bound uses the sum of the two site remainders and can be too conservative on tiny chords. The near-diagonal geodesic estimate, the stricter fixed-source radial intervals and their separate covering assumptions are given in [the finite radius interval result](R938-finite-world-radius-intervals-preserve-both-signed-normal-balls-from-fixed-sources.md). Applying (1) to sampled pairs alone provides their finite-displacement bounds.
