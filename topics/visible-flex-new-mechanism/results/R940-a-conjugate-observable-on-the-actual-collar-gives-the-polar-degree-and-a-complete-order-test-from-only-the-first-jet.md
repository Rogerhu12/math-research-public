# An exact conjugate observable from the first jet

Use the notation and hypotheses of the [cofactor identity](R940-the-angular-height-quotient-solves-a-weighted-cofactor-equation-with-a-signed-energy-test-on-every-rim-superlevel.md) with the original angular bending. Write $q=C'$, $\alpha=R\cdot T$, $\beta=R\cdot V$, $T_z=T\cdot e$ and likewise for other vectors. Put
$$
 v=-C\alpha/d,\qquad U=-{CV_z+q d\over \sigma}.
$$
The two numbers are computed on each collar circle without taking a derivative of its frame. For the orientation $(T,V)$, let $\mathcal J(x,y)=(-y,x)$. Then
$$
 \nabla U=\mathcal J{d^2\over\sigma^2}(\operatorname{cof}B)\nabla v.
$$
In particular $U_\phi=j$ is exactly the section flux density. Indeed
$$
 \sigma_\phi=C(c\alpha+m\beta),\quad \sigma_s=m\alpha+a\beta,\quad
 (CV_z+qd)_\phi=-C^2mN_z,\quad
 (CV_z+qd)_s=-C(aN_z+Kd).
$$
Substitute $-d=\alpha T_z+\beta V_z+\sigma N_z$ and the [two components of the angular gradient](R940-the-upper-pole-projection-has-three-turns-when-the-single-quarter-peak-of-a-position-scalar-is-already-decreasing.md) to obtain the formula.

With a strictly convex pole at $P$ and $e=N(P)$ this map extends to $(0,-1)$. In distance $r$ from the pole, $C=r+o(r)$, $q=-1+o(1)$ and for the directional polar curvature $\kappa>0$ we have $d,\sigma=\kappa r^2/2+o(r^2)$ and $V_z=\kappa r+o(r)$ uniformly. The bound on $\nabla v$ in the cofactor proof now bounds both gradients across the pole.

For positive definite $B$ in the interior, the pair $(v,U)$ has locally bounded distortion there, since its Jacobian is the positive quadratic form in the cofactor identity and the coefficient matrix is uniformly elliptic on compact interior sets. In the nonconstant case the [open and discrete argument](R940-the-pole-uses-two-sheets-so-each-mirror-that-needs-an-interior-unit-crossing-costs-another-pair.md) applies. Hence if the full trace avoids $(0,-1)$ its winding is positive and at least two with the two spatial mirrors and axial pole, by half-turn invariance. Independently of pole counting, the degree about any point off the trace is nonnegative.

## Two mirrors with a single sign

Suppose $v>0$ on the first open quarter, with the two mirrors as before. Then
$$
 U_y>U_x .
$$
To see this, take the positive levels down to zero in the superlevel flux test. They give $U_y-U_x\ge0$. Strictness follows without a boundary derivative hypothesis. In the open quarter $v$ is positive by the maximum principle for the locally elliptic equation. At an interior point on the first mirror the inward derivative in the quarter is strictly positive by the boundary point lemma on a small tangent disk. On any compact segment there the strict derivative holds continuously and the outward conormal flux is strictly negative. Equivalently integrate (1) of the preceding result over the quarter. The two legs have nonpositive outward flux and one compact segment contributes a strictly negative integral. The puncture contributes zero, the coefficient extends boundedly and the outer rim accounts for the remaining flux. In fact the same proof allows $v\ge0$ with at least one positive value. Reverse the order when the rim sign reverses.

At a physical axial intercept of radius $a_i$, set $n_i=N_z$ and $l_i=V_z>0$. For the two radial spatial mirror planes with outward horizontal normal component $l_i$, the observable takes the form
$$
 U_i=-{Cl_i+q d_i\over a_i l_i-d_i n_i}.
$$
Thus in the strict ordering failure the function $\partial_\phi|X-P|^2$ must reverse sign somewhere on the first quarter if it starts negative. This requires a change in the actual rim positions or tangents. High derivatives making a different angular bending loop wind many times do not by themselves imply this change.

For checking the pole degree over a height interval, the loop $(d v,\sigma(U+1))$ avoids zero exactly when the original loop avoids $(0,-1)$. Multiplication by the two positive factors preserves degree by linear homotopy through positive diagonal matrices. When $P=(0,0,H)$ both new coordinates are affine in $H$. This allows a uniform speed cover of the scaled polygon without having to bound a rational function near a small support. One must still check both factors and the gap between the sampled and continuous loops.
