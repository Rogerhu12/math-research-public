

# Direct Cartesian Gram equations on the ninth alternating-waist sphere

This is a new full-sphere numerical representation of the already registered ninth input. It does not assert a new finite-Fourier existence theorem. The unknowns are the actual three Cartesian coordinates. The solver pays the actual pullback metric, and builds the waist and pole conditions into its finite space.

## One closed C2 material domain

Write x in [0,L] for the northern meridian, with waist x=0, pole x=L and t=L-x. On the full angular circle use
\[
 X=\sum_{n=0}^M X_{2n+1}(x)\cos((2n+1)\theta),\quad
 Y=\sum_{n=0}^M Y_{2n+1}(x)\sin((2n+1)\theta),\quad
 Z=\sum_{n=0}^M Z_{2n}(x)\cos(2n\theta).
\]
The southern sheet is the northern sheet reflected by x to -x, theta to pi/2-theta and the spatial map (X,Y,Z) to (Y,X,-Z). For k=2n+1 set
\[
 U_n=(X_k+(-1)^nY_k)/\sqrt2,\qquad
 V_n=(X_k-(-1)^nY_k)/\sqrt2.
\]
The waist conditions are U_n'(0)=0, V_n(0)=V_n''(0)=0. The Z coefficient is even at the waist for odd n and odd for even n. These are exactly the matching conditions through order two. The existing quintic spline basis enforces them and matches the regular polar expansion through order two.

At rho=t/cut use powers rho^(2n+1+2j) for U,V and rho^(2n+2j) for Z. These are restrictions of Cartesian polynomials in the polar disk. Fix the leading U_0 coefficient to sqrt(2) cut and the leading V_0 coefficient to zero. The leading horizontal position is then (t cos(theta),t sin(theta)); the material tangent metric at the pole is the identity in this disk coordinate. The constant Z_0 coefficient determines the pole height. The odd waist condition on Z_0 fixes the vertical translation gauge.

The symmetry calculations were independently checked by the global-route agent. The basis supplies a closed C2 immersion whenever its actual differential stays nonsingular. It does not by itself certify injectivity or reach.

## Actual equations and the true chord

Keep the existing axisymmetric target
\[
 g=e^{2h(x)}dx^2+r(x)^2d\theta^2,\qquad
 h(x)=\sum_{\alpha=1}^{10}p_\alpha H_\alpha(x).
\]
Here r is the fixed ninth reference radius; the ten controls are the nine registered internal profiles and the independent quadratic polar profile. During input selection these controls may vary. A later fixed-metric refinement must freeze them.

The three residuals are
\[
 A=e^{-2h}|F_x|^2-1,\qquad
 B=e^{-h}r^{-1}F_x\cdot F_\theta,\qquad
 C=r^{-2}|F_\theta|^2-1.
\]
The least-squares vector is (A,sqrt(2)B,C), and the independent acceptance number is the operator norm of the symmetric matrix with entries A,B,C. No Gauss or Codazzi residual replaces this number.

At x=.69 the two half-chord radii along the horizontal axes are
\[
 R_0=\sum_n(U_n+V_n)/\sqrt2,\qquad
 R_{\pi/2}=\sum_n(U_n-V_n)/\sqrt2.
\]
Their difference is the **linear** position functional sqrt(2) sum V_n(.69). For an embedded member both signed radii are positive: they start positive near the pole and could only change sign by identifying an antipodal material pair. The implementation does not infer embedding solely from that observation. It treats this linear functional as a true chord difference only after the relevant geometric gates.

For a position variation V and a metric-profile variation eta, the exact derivative of the first component is 2e^(-2h) F_x dot V_x -2(A+1)eta. The derivative of B is e^(-h)/r times (F_theta dot V_x +F_x dot V_theta)-B eta. The last derivative is 2F_theta dot V_theta/r^2. These determine the sparse Jacobian.

## Physical curvature derivative

All curvature comes from the actual first and second Cartesian derivatives. Use u_0=F_x, u_1=F_theta/r, their Gram matrix G, the oriented unit normal N, and the actual second fundamental matrix B in this normalized coordinate frame. For a simple principal eigenvalue lambda choose v with v^T G v=1 and Bv=lambda Gv. Put
\[
 T_v=v_0u_0+v_1u_1,\quad
 D_v=v_0^2F_{xx}+2v_0v_1F_{x\theta}/r+v_1^2F_{\theta\theta}/r^2.
\]
Let c=G^(-1)(D_v dot u_0,D_v dot u_1)^T. Then
\[
 \delta\lambda=N\cdot\delta D_v
 -c_0N\cdot\delta F_x-c_1N\cdot\delta F_\theta/r
 -2\lambda T_v\cdot(v_0\delta F_x+v_1\delta F_\theta/r).
\]
This formula includes the variation of the normal and of the physical metric in the generalized eigenproblem. The code uses it only on curvature penalty sites, keeping second-derivative sparse maps local. A separate finite-difference gate checks this derivative against curvatures recomputed from the perturbed positions. Pole curvatures are read directly from the quadratic Z_0 and Z_2 coefficients.

Only six sparse first-derivative position maps are held globally. Actual values and all second derivatives are evaluated by factored radial and Fourier multiplication. The linear chord constraint uses two right-hand sides in the damped normal solve. An optional small regularization prices the actual position-derivative increment, rather than deleting shape directions.

## Initialization and verification

The seed is the already completed nine-profile .04 surface, state SHA-256 262f5ca5b8449ac5f648ba8b64536ee1b3aac27687397618f7283c25e2d246d0 and actual position arrays 146d101df086f1cb55c7850fc0d063ca2173bbbfad9d0187c452872a42f1b724. The original decoder and geometric basis are read from commit ae6d532ecb631bbe1586a60eca7efd2b83fcd80d, blob 851965b69b0fdadf1d63401ff03ffd742438315f. Archive 16747780171 has SHA-256 a23697e2a20502ab3452ad1c93b6bfe6d9f3b16589a19f82dc07143df3474831.

The code reconstructs the stored actual position and its first two meridian derivatives, including the actual C2 waist correction. It then projects into odd horizontal and even vertical Fourier coefficients and fits each coefficient and its two meridian jets in the new radial basis. This fit is a new approximation, so it is evaluated independently before any continuation. It is not assumed to preserve the old surface or its error exactly.

The first stage fixes the fitted chord and attempts to reduce the actual Gram error. Following stages increase that same physical functional. Each stage uses a different, denser radial-angular grid before advancing. The raw focal diagnostic .2 max|F| max|kappa| alone remains insufficient to certify global reach. A useful additional check is the previously proved radial tube criterion: a continuous bound F dot N >= R together with both principal curvatures bounded in modulus by 1/R gives the full tube. Continuous spatial certificates, a macroscopic marker, fixed-g refinement and a genuine change of image are still required for completion.


Initial [source and native computation](https://github.com/Rogerhu12/math-research-public/blob/255f7f1d714cd65420c10d3371d5ae483c372851/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_fields_on_the_ninth_alternating_waist_sphere.py) with [parameters](https://github.com/Rogerhu12/math-research-public/blob/255f7f1d714cd65420c10d3371d5ae483c372851/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) and [run 49290579439](https://github.com/Rogerhu12/math-research-public/actions/runs/49290579439).
