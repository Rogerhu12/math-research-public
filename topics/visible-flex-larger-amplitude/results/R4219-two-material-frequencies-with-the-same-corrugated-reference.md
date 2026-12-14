# R4219. Two material frequencies with the same corrugated reference

Freeze the slow data in one orthonormal material frame. Write $K_t$ for the second form, and $h_t$ for a smooth real periodic normal height. Use the same two independent phase gradients at every clock, hence the same period lattice in fast material coordinates. At this step derivatives act only on the fast argument. Put
$$
 E_t=-2h_tK_t+dh_t\otimes dh_t .
$$
The nonconstant part of $E_t-E_0$ is cancellable by $DL_t+DL_t^t$ with a periodic tangential covector field precisely when
$$
 \det(K_t+D^2h_t)-\det K_t=\det(K_0+D^2h_0)-\det K_0 .
$$
Indeed $\partial_{22}E_{11}-2\partial_{12}E_{12}+\partial_{11}E_{22}$ on $E_t$ gives $-2$ times the left hand side by direct differentiation. On each nonzero Fourier mode $k$, this scalar operator tests exactly the restriction of the matrix to $k^\perp$. All other components can be removed. For a symmetric coefficient $M$ write $\nu$ for a unit normal to $k$. Then
$$
 M-M[\nu]\,\nu\otimes\nu=k\otimes b+b\otimes k,\qquad
 b=Mk/|k|^2-M[k]k/(2|k|^4).
$$
The coefficient $ib$ of $L_t$ accomplishes the removal. This choice is real after summing conjugate modes, preserves smoothness and gives $L_0=0$.

Take unit covectors $p_i$, perpendicular unit vectors $v_i$, positive frequencies $N_i$, and $\theta_i=N_i p_i\cdot x$ for $i=1,2$. Assume $p_1,p_2$ independent and $K_t[v_i]\ne0$ at every clock. Define
$$
 r_i=K_0[v_i]/K_t[v_i],\qquad
 h_t=\sum_{i=1}^2(a_i r_i/N_i)\cos\theta_i .
$$
The $a_i$ are fixed in time. R3951 removes the single-phase modes and the remaining mean is
$$
 \sum_i \tfrac12 a_i^2(r_i^2-1)p_i\otimes p_i .
$$
Each sign of the mixed frequency $k_\pm=N_1p_1\pm N_2p_2$ has a cosine coefficient before projection of
$$
 \mp \tfrac12 a_1a_2(r_1r_2-1)(p_1\otimes p_2+p_2\otimes p_1).
$$
For $a_1a_2\ne0$ the exact cancellation criterion is therefore $r_1r_2=1$. In fact for $\nu_\pm$ perpendicular unit vectors to $k_\pm$, the operator above leaves mixed terms
$$
 \sum_\pm b_\pm\cos(\theta_1\pm\theta_2)\,\nu_\pm\otimes\nu_\pm,\qquad
 b_\pm=\frac{a_1a_2(r_1r_2-1)N_1N_2\det(p_1,p_2)^2}{|k_\pm|^2}.
$$
For any slow symmetric residual $S$ including the mean, the **exact** supremum of the operator norm after this projection is
$$
 \max_{\sigma_\pm=\pm1}
 \left\| S+\sum_\pm \sigma_\pm b_\pm\nu_\pm\otimes\nu_\pm\right\|.
$$
The two cosine arguments cover the full torus and the norm is convex. Similarly the leading curvature test with bound $\kappa$ is exactly
$$
 -\kappa I\preceq K_t\pm\sum_i N_i |a_i r_i|p_i\otimes p_i\preceq\kappa I
$$
for both signs, by monotonicity. These are tests for the indicated projection, without a claim of minimax optimality among tangential choices.

The sign and size of the mixed defect can also be read without ratios near a repeated eigenvalue. Write $D=\det(v_1,v_2)$, $m_t=K_t[v_1,v_2]$. Then
$$
 (1-r_1r_2)K_t[v_1]K_t[v_2]
 =D^2(\det K_t-\det K_0)+m_t^2-m_0^2.
$$
This is the determinant formula in the $v_i$ basis. Thus a pair conjugate for $K_t-K_0$ at every clock has exact cancellation if the determinants are constant. For unequal determinants the formula gives the defect directly. For a frequency ratio $\rho=N_1/N_2<1$, the mixed norm alone is at most $2|a_1a_2(r_1r_2-1)|\rho\det(p_1,p_2)^2/(1-\rho)^2$.

These formulas apply also where $K_t$ is definite. They impose a single initial height on all clocks. Neither near constancy of the determinants nor nonvanishing of the denominators follows from an approximate metric bound alone. Realization still requires actual common phases, derivatives of the fitted slow coefficients, finite Gram and geometry estimates and the initial averaging choice as in R3951.
