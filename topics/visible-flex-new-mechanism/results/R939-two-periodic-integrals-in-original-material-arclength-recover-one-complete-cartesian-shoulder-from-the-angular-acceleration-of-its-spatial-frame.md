# Two periodic integrals in original material arclength recover one complete Cartesian shoulder from its spatial frame

Use a fixed material angle $u$ of period $2\pi$ on the shoulder, with $s$ the meridian arclength. The original angle $u$ is independent of $s$. For $g=ds^2+P(s)^2du^2$ let $T=X_s$, $e=X_u/P$ and $N=T\times e$. Write the Gauss--Weingarten equations in the convention of the actual shoulder solver,
$$
T_s=nN,\qquad e_s=mN,\qquad N_s=-nT-me,\qquad
e_u=-P'T+P\ell N.
$$
The Cartesian angular acceleration is
$$
S=X_{uu}=P(-P'T+P\ell N).
$$
It uses only frame and shape **values**. This matters when the positions sampled in a different turning angle have converged much faster than their second numerical angular derivatives.

### Construction in the original material angle

For a periodic continuous vector field $f$, let $I f$ be the unique zero-mean periodic primitive of $f-\bar f$, where the bar denotes mean with respect to $du$. Its convolution kernel on $(0,2\pi)$ is $(\pi-u)/(2\pi)$. Thus $\|I f\|_\infty\le(\pi/2)\|f\|_\infty$, including for Euclidean vector norms. An exact periodic immersion satisfies
$$
X(s,u)=\bar X(s)+I^2 S(s,u).
$$
Both the zero Fourier component and the material angle in this expression are fixed. In turning coordinates $du=\rho(\theta)d\theta$, an angular average must include this weight.

Here is a finite version with explicit reconstruction and regularity. At ordered radial stations and fixed increasing original material knots, prescribe the three arrays $S,S_s,S_{ss}$ and three radial center traces $C,C',C''$. Interpolate the three source arrays linearly in $u$ with a final interval crossing the period seam. Interpolate in $s$ with the quintic Hermite polynomial matching all three radial traces at both ends of each radial interval. Call the resulting field $W$ and use the same radial interpolation for $C$. The two interpolation operations commute because they are linear and their knots do not move. The field
$$
Y=C+I^2 W
$$
is a single periodic $C^2$ Cartesian map on the entire closed shoulder strip. In particular,
$$
Y_s=C'+I^2 W_s,\quad Y_u=IW,\quad
Y_{ss}=C''+I^2 W_{ss},\quad Y_{su}=IW_s,\quad
Y_{uu}=W-\bar W.\tag{1}
$$
Continuity of the piecewise linear source suffices for the last derivative. Its radial second derivative is continuous by the common endpoint data and the quintic construction. The first two angular primitives on each material interval integrate an affine polynomial exactly. The two constants are fixed by the material means. The seam therefore has the same two continuous angular derivatives as every other angular knot. For each fixed $s$, the maximum discrepancy of $Y_{uu}$ from the supplied field $W$ equals the Euclidean length $|\bar W|$. This is a directly checkable three-component closure residual.

For a smooth true donor suppose $d_j$ bounds $\|\partial_s^j(W-S)\|_\infty$ and $b_j$ bounds $\|C^{(j)}-\overline{\partial_s^j X}\|_\infty$ for $0\le j\le2$. Formula (1) gives the following uniform position and derivative errors.
$$
\begin{aligned}
\|\partial_s^j(Y-X)\|_\infty&\le b_j+(\pi/2)^2d_j && (0\le j\le2),\\
\|\partial_u\partial_s^j(Y-X)\|_\infty&\le (\pi/2)d_j &&(j=0,1),\\
\|Y_{uu}-X_{uu}\|_\infty&\le2d_0.
\end{aligned}
$$
The last bound can be sharpened to $d_0+\|\bar W\|_\infty$ because $\bar S=0$ for the true closed donor. These statements require errors against the true source. Differences between two resolutions give diagnostics.

### Recovering the three radial traces

In the stored diagonal Gauss--Codazzi variables write $v=P'$, $b=P''$, $c_1=P\ell=1/C_d$, and $F=-vT+c_1N$. The state variable $C_d$ is distinct from the Cartesian center $C$. Then
$$
\begin{aligned}
S&=PF,\\
S_s&=vF+P(-bT-vT_s+c_1'N+c_1N_s),\\
S_{ss}&=bF+2vF_s+P(-P'''T-2bT_s-vT_{ss}+c_1''N+2c_1'N_s+c_1N_{ss}).
\end{aligned}
$$
The radial frame derivatives follow from the displayed frame equations. The registered computation differentiates the original filtered evolution for its stored residual variables and keeps the unfiltered circular background separate. This step can involve angular derivatives of the Gauss--Codazzi **state**. No angular derivative of the stored Cartesian position enters any of the three source arrays. The center traces used in the finite model are material means of $X,T,nN$ with a single fixed quadrature.

For a measured map, comparison with the ideal frame can also be carried out directly after (1). If the operator-norm difference of the physical and ideal first derivatives on $g$-unit vectors is at most $\eta<1$, the normalized Gram eigenvalues lie between $(1-\eta)^2$ and $(1+\eta)^2$. If the covariant Cartesian acceleration on each such unit direction differs by at most $d$ from $N$ times an ideal normal curvature of magnitude at most $B$, the actual principal curvatures have magnitude at most $(B+d)/(1-\eta)^2$. The first bound follows from the triangle inequality on unit vectors. For the second, project onto the actual unit normal and divide by the lower bound on the realized squared tangent length. These sufficient tests can be applied to the entire interpolated strip as well as to a boundary latitude.

The [material-arclength primitive](../scripts/r939_recover_all_six_cartesian_derivatives_of_the_widened_shoulders_by_two_exact_periodic_integrals_in_original_material_arclength.py) and the [variable-waist and variable-cap full-surface calculation](../scripts/r939_change_the_entire_registered_annulus_and_both_polar_disks_through_three_genuinely_different_waists.py) implement this construction. The analytic negative-shoulder existence and its curvature budget remain separate from the sampled bounds of these finite fields.
