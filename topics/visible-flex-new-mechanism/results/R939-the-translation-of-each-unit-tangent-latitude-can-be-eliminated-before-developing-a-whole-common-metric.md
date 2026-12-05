# Eliminating the center velocity of every latitude of a common metric

Let $s$ range over a regular annulus, $u$ have period $2\pi$, and $t$ label members of a motion. Let $a(s)>0$ and let $e_t(s,u)$ be a unit vector field with zero angular average. The zero-mean periodic primitive gives $Q_t=a I_u e_t$. Fix body angular velocities $\omega_t(s)$ and rotations $R_t'=R_t[\omega_t]_\times$. The complete latitude is
$$
 X_t(s,u)=c_t(s)+R_t(s)Q_t(s,u),\qquad p_t=R_t^T c_t',\qquad
 W_t=\partial_sQ_t+\omega_t\times Q_t .
$$
Both $Q_t$ and $W_t$ have angular mean zero. Thus the two material velocity columns in the body frame are $p_t+W_t$ and $a e_t$. The center velocity has just three components at each $(s,t)$.

## A prescribed metric

Write the common target as $g=(L^2+S^2)ds^2+2aS\,ds\,du+a^2du^2$ with $L>0$, and put $G=L^2+S^2$. At one station and member, drop the subscript $t$, use angular mean $\langle\cdot\rangle$, and put $D=\langle|W|^2\rangle$. Define a linear map from $\mathbb R^3$ to two scalar functions by
$$
 Ap=(e\cdot p,\,2W\cdot p),\qquad
 b=(S-e\cdot W,\,G-\langle G\rangle-|W|^2+D).
$$
There exists a center velocity giving this metric on the entire circle if and only if $b\in\mathop{\rm ran} A$ and the affine space $Ap=b$ meets the sphere $|p|^2=\langle G\rangle-D$. Indeed, the first row reads the true mixed metric coefficient. Subtracting the angular mean of $|p+W|^2$ gives the second row. The missing mean is $|p|^2+D$.

This test requires a linear least-squares solve with three columns. Let $p_*=A^+b$ be its minimum-norm solution and $d=\langle G\rangle-D-|p_*|^2$. An exact linear solution and $d=0$ suffice at full rank. At lower rank the condition is $d\ge0$, and all velocities are $p_*+v$ with $v\in\ker A$ and $|v|=\sqrt d$. For fixed $s$ this is an exact test of the prescribed whole angular metric after allowing every center velocity.

An approximate velocity still gives a complete measurable metric error. Put $(r_1,r_2)=Ap-b$ and $r_3=|p|^2+D-\langle G\rangle$. The relative Gram defect in the target orthonormal basis has entries
$$
 \begin{pmatrix}
 d_1 & d_2\\ d_2&0
 \end{pmatrix},\qquad
 d_1=(r_2+r_3-2S r_1)/L^2,\qquad d_2=r_1/L .
$$
Its operator norm is $(|d_1|+\sqrt{d_1^2+4d_2^2})/2$. A positive tolerance $\epsilon$ is attained precisely when $d_2^2+\epsilon|d_1|\le\epsilon^2$ at every angle.

## A metric shared across time

One can perform the center elimination before choosing $S$ and $G$. For every $t$ compare with member $0$ and write $D_t=\langle|W_t|^2\rangle$. The two full angular equations
$$
\begin{aligned}
 e_t\cdot p_t-e_0\cdot p_0&=e_0\cdot W_0-e_t\cdot W_t,\\
 2W_t\cdot p_t-2W_0\cdot p_0&=|W_0|^2-D_0-|W_t|^2+D_t
\end{aligned}
$$
are linear in every center velocity. The remaining scalar equation is $|p_t|^2+D_t=|p_0|^2+D_0$. Together these are necessary and sufficient for equality of the material first forms. A strict immersion further requires $|p_t+W_t|^2-[e_t\cdot(p_t+W_t)]^2>0$ everywhere. If $e_t$ has angular degree $m$, so do $Q_t,W_t$. All comparison equations have degree at most $2m$. Their Fourier coefficients, their continuous least-squares normal equations, and the squared angular residual are obtained from more than $4m$ equispaced samples in exact arithmetic. The seven-harmonic construction needs at least 29 samples for this step. The true angular equations concern all angles and all times. A finite set of sampled times alone does not enforce intermediate members.

There are at most three coupled scalar unknowns even if the family has many members. Set $A_t p=(e_t\cdot p,2W_t\cdot p)$ and let $b_t$ be the two right sides of the comparison equations. With $\Pi_t=A_tA_t^+$, collect the linear conditions
$$
 (1-\Pi_t)(b_t+A_0p_0)=0\quad\text{for every }t.
$$
These cut out an affine set of possible $p_0$ in $\mathbb R^3$. On it let $h_t(p_0)=A_t^+(b_t+A_0p_0)$, an affine function of those same three variables. The entire remaining feasibility problem is
$$
 D_t+|h_t(p_0)|^2-D_0-|p_0|^2
 \begin{cases}
 =0,&\mathop{\rm rank} A_t=3,\\
 \le0,&\mathop{\rm rank} A_t<3 .
 \end{cases}
$$
Necessity follows from orthogonality to the kernel. Conversely choose $p_t=h_t(p_0)+v_t$, where $v_t$ lies in $\ker A_t$ and has squared length $D_0+|p_0|^2-D_t-|h_t(p_0)|^2$. This solves every angular and mean equation. Smooth choices still have the regularity and endpoint conditions below. In particular, if the linear constraints determine $p_0$ uniquely, the scalar tests at all other times require no nonlinear search.

The same calculation permits a necessary convex test with *free* angular velocity as well. Write $A_t(u)=[Q_{t,s}\; I_3\; -[Q_t]_\times]$ and $y_t=(1,p_t,\omega_t)$. Then $A_t y_t=p_t+W_t$. The mixed and radial Gram entries divided by $a$ and by one, respectively, are $e_t^T A_t M_t e_1$ and $\mathop{\rm tr}(A_t^TA_t M_t)$, where $M_t=y_ty_t^T$ and $e_1$ selects the constant coordinate. Requiring $M_t\succeq0$, $(M_t)_{11}=1$ and the shared Gram equalities drops only the rank-one condition at each station. Infeasibility excludes those sections even with free angular and translational velocities. A feasible higher-rank matrix remains a relaxation. For a prescribed relative tolerance one may impose the two actual Loewner inequalities with the same positive reference matrix at each angle.

## Spatial development and registration

For a smooth family of admissible velocities, integrate $c_t'=R_t p_t$ from one actual hard center. The other center must equal the resulting endpoint, and the body frame and section must match its donor. Constant rank, a smooth prescribed target and a strictly positive $d$ on a contractible parameter patch allow a smooth null direction in the lower-rank formula. Rank changes and zero slacks require independent matching. At polar degeneracies use the regular hard disk or an independently regular polar parametrization.

These formulas construct the spatial surface from the same unit tangent and metric data. The annular boundary poses, second jets, nonintersection, normal tube, macroscopic motion and all-time metric control remain separate requirements. They apply to the [localized finite rotations of actual space tangents](../scripts/r939_integrate_two_finite_rotations_of_every_latitude_tangent_and_change_the_six_spatial_frame_velocities_of_the_entire_sphere.py).
