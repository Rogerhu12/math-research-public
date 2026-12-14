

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

## Keeping the exact rotational background and extending to C3

The next representation uses F=F_ref+V, with the already specified rotational reference position kept explicitly. Its radial functions and derivatives are the same functions defining the reference metric. Only V is expanded in radial splines and finite Fourier modes. The horizontal leading polar correction is zero. In particular a finite spline fit no longer has to recover the entire reference surface from samples. This changes the approximation space, and all actual metric and curvature gates still apply. It is not an assertion of exact equality with the old numerical seed.

For C3 use the horizontal complex coordinate
\[
 W=X+iY=\sum_{k=-M}^M w_k(x)e^{i(1+3k)\theta},\qquad
 Z=\sum_{n=0}^M z_n(x)\cos(3n\theta),
\]
with real coefficient functions. The vertical mirror theta to -theta is built into these real coefficients. For the waist reflection with a=pi/3, W transforms as exp(ia) conjugate(W), and Z changes sign. Thus w_k has even waist jets when k is even and odd waist jets when k is odd; z_n is even for odd n and odd for even n. Pole powers are rho^(|1+3k|+2j) and rho^(3n+2j). Only k=0 has horizontal degree one, fixed by the material polar chart and frame.

Combining the vertical mirror with the waist reflection gives the physical transformation consisting of a horizontal rotation by pi/3 and a sign change of z. Its third power is central inversion. Hence every member of this full closed C3 position space is centrally symmetric, even before solving the metric equations. At a nonzero marked position the true antipodal half-chord difference is
\[
 C=|F(x,0)|-|F(x,\pi/3)|.
\]
The implementation fixes its sign from the initial nonzero value. Its exact derivative is the difference of the position variations dotted with the respective radial unit vectors. This is a nonlinear chord constraint with an explicitly checked derivative; the C2 version remains linear. The global-route agent independently checked these symmetries and the antipodal interpretation. The C3 moving-transfer hypotheses discussed in the separate record remain unproved.

At each actual evaluation the code also records min F dot N and its ratio to max|F|, including the pole limit. The new searches require that sampled ratio to stay above .21, alongside focal diagnostic below .985. These are finite-grid prerequisites for the existing radial tube theorem, not continuous certificates. Both north-south reflection and the spatial angular symmetries preserve F dot N.

The two new tasks have different purposes:

* C3 begins with the actual .024 state, whose previous corrected metric error was 3.48915 ppm. It seeks the same actual three Gram equations with the complete 24-harmonic position space and four free metric profiles, then grows the true antipodal chord.
* The ninth fixed-metric task keeps precisely (-.024804483503863144, .000003159077252478794, .018593234954351723, -.00001563263259224231) for the three internal profiles and the polar profile. It retains all old radial knots, 30 position harmonics and 12 polar terms. It permits the chord to vary within one percent of the starting value, rather than adding an exact scalar equation copied from a finite numerical approximation. This keeps the nontrivial marker while allowing a nearby solution on the same fixed metric. Its requested actual tolerance is 5e-12.

The larger systems reuse a previously assembled normal matrix for at most four or six iterations, rebuilding when curvature penalty sites change or a step is rejected. Every trial uses freshly evaluated actual positions, Gram tensors, curvature and the true chord. The reuse affects the numerical search direction; it does not alter the acceptance quantities or independent grid.


[C3 actual-position implementation](https://github.com/Rogerhu12/math-research-public/blob/94d4c344d733d3c69c0b457c58a3efa6b2c77d38/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/94d4c344d733d3c69c0b457c58a3efa6b2c77d38/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49295612220; [Fixed-metric actual-position implementation](https://github.com/Rogerhu12/math-research-public/blob/0c05ae54622d4c857e615a7e5bc101aed1b6fd7b/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0c05ae54622d4c857e615a7e5bc101aed1b6fd7b/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49295628873.
