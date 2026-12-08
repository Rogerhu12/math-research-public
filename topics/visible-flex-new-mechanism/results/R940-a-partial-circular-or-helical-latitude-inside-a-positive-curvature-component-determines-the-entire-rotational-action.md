# A circular latitude segment in a positive-curvature band

Let $g=d\ell^2+J(\ell)^2du^2$, $u\in\mathbb R/(2\pi\mathbb Z)$, be $C^2$, and let a connected, rotation-invariant open band have $J>0$ and $K_g>0$. Let $F$ be a $C^2$ isometric immersion of the band. If a nonempty open segment of one material latitude $\ell=\ell_0$ maps to a spatial circle of radius $a$, then $J(\ell_0)/a$ is a positive integer. The entire band carries the ambient rotations about that circle's axis. If the latitude is embedded, $J(\ell_0)=a$. A nonzero-pitch circular helix on any such open latitude segment is impossible even for an immersion.

For $C^{2,1}$ immersions the rigidity step used here is Ghomi and Spruck's Theorem 1.1. Their result compares two positively curved, properly oriented isometric immersions agreeing on any curve segment. Their extension across parabolic sets has separate hypotheses and still requires a comparison segment of positive curvature. [Ghomi and Spruck, *Rigidity of Nonnegatively Curved Surfaces Relative to a Curve*, Theorems 1.1 and 5.1](https://ghomi.math.gatech.edu/Papers/rigidity.pdf)

## Rigidity step when the independently prescribed metric is $C^2$

For clarity, suppose $F_1,F_2$ are $C^2$ isometries of the same $C^2$ metric on a positively curved patch. Orient so their second fundamental forms are positive relative to the same material orientation. At an arclength-parametrized common curve let $T$ be the common unit tangent and let $k_g$ be its signed intrinsic geodesic curvature. The normal curvature is then $k_n=+\sqrt{|\dot T|^2-k_g^2}>0$ for both maps. The equation $\dot T=k_g(N\times T)+k_nN$ uniquely determines the compatible normal. Hence the complete first differentials agree on the comparison arc.

For each constant world vector $e$ in a sufficiently small open cone about a common normal, set $z_i=F_i\cdot e$. Each height satisfies
$$
 \det(\nabla_g^2z_i)=K_g\det g\,(1-|\nabla z_i|_g^2).
$$
This follows since $\nabla_g^2 z_i=(e\cdot N_i)B_i$ for unit $e$. The two Hessians are uniformly positive definite on a smaller patch. Use unit $e$ in that cone. Set $w=(z_1+z_2)/2$, $v=z_1-z_2$. In two dimensions the cofactor map is linear and the determinant difference is precisely
$$
 \det(\nabla_g^2z_1)-\det(\nabla_g^2z_2)
 = A^{ij}(\nabla_g^2v)_{ij},\qquad A=\operatorname{cof}(\nabla_g^2w).
$$
The matrix $A$ is continuous and locally uniformly elliptic. In these coordinates $\operatorname{cof}(D^2w)$ has distributional column divergence zero. The rest of $A$ is the cofactor of the matrix $-\Gamma^k_{ij}w_k$, with bounded first derivatives because $g,w$ are $C^2$. Thus the difference equation has divergence form $\operatorname{div}(A\nabla v)+c\cdot\nabla v=0$ with bounded drift. It does not require a third derivative of either world map. It falls under Alessandrini's planar unique-continuation theorem on every sufficiently small coordinate disk. [Alessandrini, *Strong unique continuation for general elliptic equations in 2D*, Theorem 1.1](https://arxiv.org/abs/1004.4527)

On the common arc $v=dv=0$. Extend $v$ from either side by zero to the other side of a small disk. Its conormal flux vanishes on the arc, so the extension solves the same divergence equation weakly there (a uniformly elliptic extension of the coefficients to the other side suffices). Unique continuation gives $v=0$ on a neighborhood. Three linearly independent choices of unit $e$ in the cone yield equality of the two world maps. To continue on the connected positively curved component, take a boundary point of the set on which the maps agree locally. The maps and their first derivatives coincide at that point by continuity. The three local elliptic comparisons then each vanish on a nonempty open subset of a small disk and hence on that disk. This proves continuation on the component. The extra $C^2$ hypothesis here concerns the metric itself, which an arbitrary $C^2$ immersion need not supply in a prescribed material chart.

## Apply the comparison and the period

An orientation-preserving intrinsic shift $u\mapsto u+\delta$ carries the segment into the same circle for sufficiently small $\delta$ after slightly shortening the segment. Its spatial map there agrees with the unique rotation about the circle axis through angle $\pm J(\ell_0)\delta/a$, with sign fixed by the direction of travel along the circle. Compare these two isometric immersions on the whole positive component. Their mean-curvature orientations agree because the shift and the ambient rotation preserve orientation. The preceding rigidity step makes the same identity hold on the whole band. Composing small shifts gives all angles.

The intrinsic shift by $2\pi$ is the identity, including on the original circle segment away from its axis. Therefore $J(\ell_0)/a$ is a positive integer. An embedded latitude winds once. For a true helix the matching one-parameter screw instead has nonzero translation along its axis after one intrinsic period and has no fixed point anywhere in space.

The zero-curvature product waist and the negative-curvature circular development of the nominal $R=300$ seat lie outside the strict positive-curvature hypothesis. The argument makes no assertion that a round arc crosses a parabolic seam into a positive band. Thus it gives no universal obstruction for a mixed-curvature sphere or for a noncircular latitude in a positive band.
