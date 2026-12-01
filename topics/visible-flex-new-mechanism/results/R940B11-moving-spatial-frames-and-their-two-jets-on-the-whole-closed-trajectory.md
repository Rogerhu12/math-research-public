# Moving three-dimensional frames on a thick marked sphere

Let $X_t$ be a specified physical family with its material labels, and write $p_-,p_+$ for the positions of two labels at the terminal time of this donor. The fixed initial metric and diameter refer to $X_0$. The earlier [fibre translations](R940B11-an-ambient-motion-carrying-labelled-positions-and-preserving-their-spatial-two-jets.md) prescribe anchor positions. In this construction each anchor can also undergo a different rotation. All three spatial coordinates enter the field away from the anchors.

## A globally defined motion with prescribed local frames

Let $p_i(u)$ be finitely many smooth curves in Euclidean three-space, pairwise distinct at every $0\le u\le1$. Let $Q_i(u)\in SO(3)$ be smooth, with $Q_i(0)=I$, and set $\Omega_i=Q_i'Q_i^\top$. Fix a positive width $h$. At each $u$ use a vector-valued linear combination of Gaussian kernels $k(x,y)=\exp(-|x-y|^2/(2h^2))$ centred at the $p_i$, with all centre derivatives of orders zero, one and two. The spatial interpolation data are
$$
 v_u(p_i)=p_i',\qquad Dv_u(p_i)=\Omega_i,\qquad D^2v_u(p_i)=0 .
$$
These conditions determine a unique field in this finite space. In fact the matrix in the derivative-representer basis is the Gram matrix of the distinct point jets. The Fourier transform of the Gaussian is strictly positive. If their quadratic form vanishes, the Fourier transform of the corresponding finite sum of point masses and their derivatives vanishes. This distribution is zero. Testing with independently prescribed jets on disjoint balls about the sites makes every coefficient zero. Rescaling derivative functionals by $h$ or $h^2$ does not change invertibility. The source uses the equivalent basis of polynomials of degree at most two times each centred Gaussian. In dimensionless $z=(x-p_i)/h$, these can be written as $1,z_j,z_jz_k$ with $j<k$, and $z_j^2/2$. Replacing the last three columns by $(z_j^2-1)$, with their indicated rescaling and the constant correction, gives the second diagonal representers.

The centres stay separated on the compact time interval. The finite linear system and its inverse depend smoothly on $u$, so the coefficients and all spatial derivatives of $v_u$ are bounded there, uniformly in $x$. The ODE $\partial_u\Phi_u(x)=v_u(\Phi_u(x))$, $\Phi_0(x)=x$, has a smooth globally invertible flow, with inverse obtained from the backwards equation. At $p_i(0)$ uniqueness gives $\Phi_u=p_i(u)$. The first spatial derivative satisfies $J'=\Omega_iJ$ with $J(0)=I$. The second satisfies $H'=\Omega_i H$ since the inhomogeneous term $D^2v_u[J,J]$ vanishes at the centre. Therefore
$$
 D\Phi_u(p_i(0))=Q_i(u),\qquad D^2\Phi_u(p_i(0))=0 .
$$
The true six jets of every surface through that initial point have exactly the prescribed rotated first and second derivatives at its transported point. The construction permits rotations about time-dependent axes.

For the second B trajectory put $o=(p_-+p_+)/2$, $e=(p_+-p_-)/L$, $L=|p_+-p_-|$. Choose a unit $v\perp e$, $w=e\times v$, a terminal $d>0$, a signed sag $b$ and tilt and twist parameters $a,\psi$. The paths are
$$
 p_{\pm}(u)=o\pm\tfrac12[(1-u)L+ud]e,\qquad p_c(u)=o+ubv .
$$
They have separation at least $\min(L,d)/2$. The centre frame is fixed. At the two ends use opposite signs $s=\pm1$ and $Q_s(u)=R_w(sau)R_e(s\psi u)$. Its spatial angular velocity vector is $sa w+s\psi R_w(sau)e$. The middle handle may lie inside the solid and requires no material label. For $F_t=\Phi_{a_0(t)}\circ X_t$, choose $a_0(0)=0,a_0(1)=1$. A smooth scalar clock with vanishing endpoint derivatives preserves the required time joins. The two terminal labelled positions of $F$ are exactly the prescribed ends even when those same donor labels move at the intermediate times. If their initial distance is $d_0$, the absolute material displacement after any common orthogonal map and translation is at least $|d_0-d|/2$. The ratio to the true initial diameter still requires an upper bound for that diameter.

## A norm bound for the exact field

At fixed $u$, let $G$ be the Gram matrix of the dimensionless derivative functionals, $F$ the matrix of all three columns of interpolation data (the derivative rows contain $hDv$ and $h^2D^2v$), and $S=F^\top G^{-1}F$. For a unit output vector $b$, $b\cdot v$ has squared Gaussian Hilbert space norm $b^\top S b$. For a unit input direction $e$, the squared norms of the first and repeated second derivative evaluation functionals are $1/h^2$ and $3/h^4$, respectively. This follows by differentiating the one-dimensional kernel $\exp(-(s-t)^2/(2h^2))$ at $s=t$. Consequently
$$
 \sup_x\|Dv_u(x)\|_{\rm op}\le \sqrt{\lambda_{\max}(S)}/h,\qquad
 \sup_{x,|e|=1}|D^2v_u(x)[e,e]|\le \sqrt{3\lambda_{\max}(S)}/h^2 .
$$
The same bound applies to the bilinear operator norm of the Hessian by symmetry and scalarization against each unit $b$. These bounds can be used with spatial derivative or normal-tube estimates for a donor for which the required inequalities are available. The existence of this ambient diffeomorphism preserves embeddedness of an embedded donor. A quantitative lower reach bound needs curvature and separation on the transported surface.

## A single position map in the numerical realization

At a fixed physical time use one common, predetermined number of classical RK4 steps on $[0,a_0(t)]$. Differentiate each stage of that same position formula twice with respect to the native material coordinates. The differentiated discrete stages are precisely the RK4 stages of the first and second variational system with the same stage coefficients: for any native directions $i,j$ the right-hand sides are
$$
 v(Y),\quad Dv(Y)Y_i,\quad Dv(Y)Y_{ij}+D^2v(Y)[Y_i,Y_j].
$$
This is proved by the chain rule and induction on the explicit stage order. There is one globally smooth discrete position map as the physical time varies. Its anchor positions, rotating tangents and Hessians are evaluated rather than replaced by the analytic ODE targets. Step doubling at physical extrema measures an integration discrepancy there. Neither it nor the range of sampled collocation residuals provides an all-material bound for the continuous flow or for its reach.

Subsequent material-dependent Cartesian repairs need their own true first and second derivatives. If their scalar basis row difference on the two end labels is $r$, their coefficient matrix is $C$ and the current chord vector is $z$, the complete finite new chord is $z+rC$. For a positive radius $b_0$ and $r\ne0$, the coefficient matrix
$$
 C'=C+\frac{r^\top}{rr^\top}
 \left[\operatorname{proj}_{\overline B(0,b_0)}(z+rC)-(z+rC)\right]
$$
is its nearest Frobenius-norm correction satisfying $|z+rC'|\le b_0$. Orthogonal splitting into the row direction and its kernel proves the formula. It permits terminal changes in the direction of the chord. The original and corrected proposals both undergo the physical two-sided rolling, principal curvature, metric, and two-component material comparisons on the whole set of observed labels and times. The repair does not inherit the exact flow's differential at an anchor.
