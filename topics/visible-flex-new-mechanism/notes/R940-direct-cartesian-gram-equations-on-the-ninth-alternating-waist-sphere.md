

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

## First actual-position result and the missed curvature peak

[First complete direct Cartesian run](https://github.com/Rogerhu12/math-research-public/blob/255f7f1d714cd65420c10d3371d5ae483c372851/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_fields_on_the_ninth_alternating_waist_sphere.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/255f7f1d714cd65420c10d3371d5ae483c372851/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49290579439. The fit uses 20225 free position coefficients and ten metric coefficients. Its largest radial Fourier fitting errors in value, first derivative and second derivative are 3.933e-10, 7.980e-8 and 2.825e-5. The actual linear chord is .0705901649526, within 1.61e-10 of the independent original-frame value .0705901647919. The finite-difference gate reports metric Jacobian defect 4.183e-7, curvature defect 6.759e-7 and chord defect 2.530e-11 at the stated scaled direction and step 4e-7. These are finite numerical checks, not analytic roundoff bounds.

The initial independent actual error is .137872831023 ppm. Holding that chord through 16 accepted updates reduces the independent actual error to **.0900549698181 ppm**, with focal diagnostic .82869781507. State SHA-256 c1de19f9be67d07ce989cf5c13a7b72851d6021d56f8105b8c0341f12ab8af36. This is a small static result with metric controls still changing.

Another 16 updates hit the next chord .071, but the independent error rises to **102.587984031 ppm**. The working-grid maximum curvature is 4.400000344, whereas the denser grid finds **5.790860412** near x=.3766006898, theta=1.0717412438. Its focal diagnostic is **1.22038625466**. This stage is rejected. The failed state is 020708d5a12f51d0bb7c165f47af5e1001e3e1ebefcba2d2eb1b80abf1c05e96. A whole-domain curvature check cannot be inferred from the working-grid penalty.

Report SHA-256 6316685180992618bff60fb9687457eedadf1d769c4f6e33b3757a7a86acc460; archive 16754832424 SHA-256 d1bbef734438ef60059d55ab3b94204904d35262ee4fbf00d2c8dc681bdf8546. Total 1953.304 seconds, peak memory 4113 MiB.

### Correcting the specific search failure

The next run starts from the successful **physical .071 and .072 chord states of the separate meridian solver**, both with actual error below one ppm. Their positions are fitted in the same new reference-plus-correction space. Their secant predicts the next physical target instead of asking a point constraint alone to choose an arbitrary deformation direction.

Every curvature penalty and every trial acceptance now uses the denser grid as well as the working grid. The physical step is regularized through its actual first and second Cartesian derivatives. For a coefficient with angular frequency w and radial basis P, angular orthogonality makes the derivative norm block diagonal in the Fourier fields. The radial block is the positive quadrature of
\[
 \mu_1\big(|V_x|^2+w^2|V|^2/r^2\big)
 +\mu_2\big(|V_{xx}|^2+2w^2|V_x|^2/r^2+w^4|V|^2/r^4\big).
\]
The angular average is 1/2 for each C2 horizontal U or V field and each nonconstant vertical cosine, and one for C3 complex horizontal fields and the vertical mean. Cross terms vanish exactly. A separate five-node Gauss rule on each spline interval integrates the unweighted squared second radial derivative exactly; a higher polar rule covers the retained powers. The r-weighted terms are quadrature penalties, not interval enclosures. All degrees of freedom are retained. The regularization pays increments and does not replace the actual metric objective.

The new source also records the actual radial support and imposes its sampled margin. Continuous curvature and metric certification remain pending; none of these finite-grid improvements closes the full research problem.

## Frozen-g actual positions: a remaining radial representation error

The first reference-plus-correction solve keeps exactly the same four frozen metric parameters and every old radial knot. The fit errors in radial Fourier value, first derivative and second derivative are 1.860e-12, 3.650e-10 and 2.581e-7. The initial independent actual Gram error is 6.91819160586e-10. After 22 accepted steps, it is **3.96384550865e-10**, near x=.8725050249 and theta=1.5217089416. This remains larger than the original frame input's 4.33077079607e-11.

The actual chord stays near .0512811320832, changing by only 3.24e-12. The independent focal diagnostic is .80551067578, radial support is .58735439034, and its ratio to the sampled enclosing radius is .56317255989. These give a large sampled margin for the radial tube criterion, while continuous enclosures remain necessary. The fixed-g actual metric has not reached the requested 5e-12 tolerance.

State SHA-256 c09389dd2052705436c9dacca5f27bd439dedcfdd3161d5804ebb0c2ddf4f0de; report f9110c30fb6bdb78d12349b90196612744921a19f8fc3ed9fcbacf5f90a7d211. Archive 16755619128 SHA-256 2cddecaeb64a17c8483d360a8f95bbbd756c535a52852353a4b8d54e5da2ad42. Total 896.180 seconds, peak memory 10312 MiB. The finite-difference metric and curvature defects were 2.614e-8 and 3.567e-8.

### The rotational embedding of the frozen metric as background

There is a further known part of the position that can be retained explicitly. For these same fixed metric coefficients let
\[
 a_h=\frac{\sqrt{1-e^{-2h}r_x^2}}r,\qquad n_h=K_h/a_h,\qquad
 Z_h'=e^h r a_h,\qquad Z_h(0)=0.
\]
The positive square root is admissible on this input. The rotational position
\[
 F_h=(r\cos\theta,r\sin\theta,Z_h)
\]
has the **same fixed target metric** by the algebraic identity
\[
 r_x^2+(Z_h')^2=e^{2h}.
\]
Its second radial derivative is evaluated as
\[
 Z_h''=e^h(h_x r a_h+r_x n_h),
\]
and its polar curvature is \(\sqrt{\kappa^2+2h_2/{\rm cut}^2}\). Thus no finite radial spline need represent either the original reference or the known axisymmetric change caused by the frozen metric profiles.

The next fixed-g run uses F=F_h+V, starts again from the more accurate saved full physical input, and retains every old knot and angular position direction. The actual Gram error of V=0 is checked first as a numerical background test. The fixed nonzero chord window then excludes that rotational solution from the refinement. The parameters of g and the permitted phase interval remain unchanged.


[First frozen Cartesian source](https://github.com/Rogerhu12/math-research-public/blob/0c05ae54622d4c857e615a7e5bc101aed1b6fd7b/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0c05ae54622d4c857e615a7e5bc101aed1b6fd7b/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49295628873.

## 2026-12-14 — Eliminate the complete meridian metric zero mode during input search

**Proved algebraic reduction; its use in large-chord construction is a numerical experiment.** The nine selected meridian profiles can be removed from the input search. For a physical Fourier position $F(x,\theta)$ with the exact reflection and polar constraints already in the direct ansatz, define
$$
q_F(x)=\frac1{2\pi}\int_0^{2\pi}|F_x(x,\theta)|^2\,d\theta,\qquad
g_F=q_F(x)\,dx^2+r(x)^2\,d\theta^2.
$$
Here the angular radius function $r$ is the same fixed reference function. The complete physical problem becomes
$$
R_0=|F_x|^2/q_F-1,\quad
R_1=\sqrt2\,F_x\cdot F_\theta/(\sqrt{q_F}\,r),\quad
R_2=|F_\theta|^2/r^2-1.
$$
Zero residual is equivalent to an actual isometric embedding of the axisymmetric metric $g_F$. Every exact embedding with this fixed $r$ and an arbitrary positive meridian coefficient is retained, because its meridian coefficient must equal $q_F$. No finite selection of meridian profiles remains. This statement concerns the search for one input: changing $F$ changes $g_F$ in general.

The angular integral is evaluated by exact Fourier orthogonality, not by selecting a few meridians. With the full C2 horizontal coefficients $U_n,V_n$ and vertical coefficients $Z_n$, including the explicit reference contribution,
$$
q_F=\tfrac12\sum_n\big((U_n')^2+(V_n')^2\big)
      +(Z_0')^2+\tfrac12\sum_{n\ge1}(Z_n')^2.
$$
For C3, with $X+iY=\sum_k W_k e^{i(1+3k)\theta}$ and $Z=\sum_n Z_n\cos(3n\theta)$, the horizontal term is $\sum_k(W_k')^2$. These formulas follow by integrating the cosine and sine cross terms. The background contributes $\sqrt2 r'$ to $U_0'$ in C2, $r'$ to $W_0'$ in C3, and its actual height derivative to $Z_0'$.

The exact chain rule is included in the physical Jacobian:
$$
\delta R_0=\frac{2F_x\cdot\delta F_x}{q_F}
             -\frac{|F_x|^2}{q_F^2}\delta q_F,\qquad
\delta R_1=\frac{\sqrt2(\delta F_x\cdot F_\theta+
 F_x\cdot\delta F_\theta)}{\sqrt{q_F}r}
             -\frac{R_1}{2q_F}\delta q_F.
$$
Here $\delta q_F=2\langle F_x\cdot\delta F_x\rangle_\theta$. The third row is unchanged. Holding the angular mean fixed in these rows would be a different and incorrect Newton matrix. The executable checks the mean against the independently integrated finite Fourier samples and checks the complete Jacobian by centered differences.

The waist parities make $q_F$ even across the waist. The fixed leading polar coefficients give $q_F=1+O(\rho^2)$, even in $\rho$, at the regular pole. Thus the resulting metric has the same required reflection and polar regularity as the position ansatz. Positivity is tested directly. The curvature Jacobian remains the one of the actual physical position; it does not substitute curvature of a comparison metric.

This removes a concrete restriction on possible inputs. It does **not** pass the fixed-$g$ refinement requirement: after obtaining a useful static position, its complete function $q_F$ must be frozen and evaluated unchanged during all spatial, frequency and time refinements. The all-time embedding, reach and nonzero image-displacement requirements are also still open. The source includes this as the explicit \`free_meridian_average\` option; it cannot be combined with \`fixed_metric\`.

## 2026-12-14 — Same frozen metric with its exact rotational background

[Pinned direct-position source](https://github.com/Rogerhu12/math-research-public/blob/ce87d64c776aab3e70cbfa8600fcdd6d128abe20/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ce87d64c776aab3e70cbfa8600fcdd6d128abe20/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49301756309 retains exactly the four frozen metric parameters
$$
(-.024804483503863144,\ .000003159077252478794,\
 .018593234954351723,\ -.00001563263259224231).
$$
The explicit background is the rotational embedding of this same metric. Its height is integrated, while its first and second derivatives use the exact metric and meridian curvature identities. Its actual Gram baseline error is $7.784191643547024e-16$. This check is a rotational baseline, not the nontrivial candidate.

The nontrivial GC position is fitted after subtracting that background. The three fit errors (value, first radial derivative, second radial derivative) are $1.5620144067085562e-13$, $3.80617065642852e-11$, and $2.2787858544592865e-8$. Initial independent actual metric error is $6.146616549074224e-11$. Twenty-two accepted corrections in 24 iterations yield **$3.834776940436768e-11$**, or .00003834776940436768 ppm. This improves both the previous direct basis floor $3.96384550865e-10$ and the previous GC best near $4.31573e-11$.

The true nonzero chord stays .05128113209288677; its change from the fitted input is about $1.29e-11$. The independent actual focus is .8055106853296369, radius 1.0429385807731728, and radial support .5873543900868388. The static comparison is unchanged. Neither a changing target metric nor collapse to the rotational baseline accounts for the reduction.

The residual now peaks at $x=.876222690460273$, $\theta=0$. Almost all remaining decrease stops after the first correction: the final accepted line fractions are as small as $2^{-13}$ and a further trial is declined. Repeating the same normal solve is therefore not the next step. A direct Fourier residual decomposition will determine whether the remaining error is a finite angular tail or local radial approximation before changing the corresponding resolution. The requested $5e-12$ metric gate has not been reached, and no time-refinement or true-image-flex conclusion follows.

State SHA-256: `3d56c4616fcb4f9d771a3661ce08a30bb20ec9ed688c66eaecd9fba242600fba`; report: `aec75f85e7e8bfee36b25ac92d2c3849e802883bc754a370b3f85e3db2577d56`; archive 16761751007 SHA-256 09b420c519a31d38244d6e0ef0a9ddf014c04c347368648eab70f9c4a786a5d4. Runtime 641.437 seconds; memory 10698 MiB.

## 2026-12-14 — The remaining fixed-metric error is in low angular modes

[Actual residual spectrum](https://github.com/Rogerhu12/math-research-public/blob/ab90869aeb38f3a58595169db07e3bcf0d858b2d/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/ab90869aeb38f3a58595169db07e3bcf0d858b2d/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49306960014 evaluates the already computed physical position against exactly the same frozen metric, with no Newton steps. The leading meridian residual Fourier coefficients are:

| Angular frequency | Largest signed coefficient | Radial location |
|---:|---:|---:|
| 0 | $2.2564135166806363e-11$ | .0999106434693664 |
| 2 | $2.7564593435345407e-11$ | 1.0344242577740772 |
| 4 | $1.0733289944716011e-11$ | .876222690460273 |
| 6 | $-7.506872263148625e-12$ | .8725050248728611 |

The scaled mixed row has frequency-2 coefficient $-1.8140198218834175e-11$ near .06848535874789836. The angular-length row has frequency-2 coefficient $9.121774880605125e-12$ near .006878329013643662. By contrast, the listed leading modes at frequencies 60, 62 and 64 are about $1.1$–$1.25e-13$. This does not support raising the angular cutoff as the first repair for the current $3.835e-11$ maximum.

The next run bisects existing radial spans in $[0,.125]$, $[.8,.905]$, and $[1.01,1.06]$, while leaving the 30 position harmonics, the metric, and the polar degree unchanged. It transfers the actual solved position by Boehm knot insertion. The raw quintic B-spline coefficients are prolonged by convex knot-insertion combinations; the independent coefficients of the constrained basis are then read from its identity rows, and all old polar coefficients are retained. Thus it is a nested representation of the same position, up to reported floating-point arithmetic. The source checks raw coefficients and all three radial jets before taking a new physical solve step.

Diagnostic output SHA-256: `bd307583fd222c9e4fc959df467e54846bbed6e3899ff4200d554623c4202a54`; archive 16761772184 SHA-256 1214d35aa99efb03308ea53eab5b3e13cf01bfc79c808500f290a2041e4d6e19. Runtime 18.825 seconds; memory 1028 MiB. This is a diagnosis of one static fixed-metric approximation, not a completed closed flex.

## 2026-12-14 — Three actual sub-ppm true-chord advances

[Direct Cartesian continuation](https://github.com/Rogerhu12/math-research-public/blob/87eee3fcda6fb783f4ecd28afc1872e58091c529/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/87eee3fcda6fb783f4ecd28afc1872e58091c529/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49299979832 advances from the accepted .071/.072 physical surfaces. The first- and second-derivative step penalties and independent-grid curvature checks are active throughout. The accepted actual results are:

| True chord | Independent maximum metric error (ppm) | Actual focus | State SHA-256 |
|---:|---:|---:|---|
| .07300000000000001 | .06144949327759714 | .8334395763061375 | `667da00e6909098eb121f0a06eb9e8f98872af507b1f124b310cca6070d40ab3` |
| .074 | .07238436849689075 | .8354567710920704 | `2b512f146c69cdd67644f22f246cc0e0da0f1c6828f75a22aa72ed1be3844b32` |
| .075 | .08432744385706644 | .8374982507048793 | `6ca1805a0c18c3b8f4610e86d9a84755bcb74e4f17efb4d35207478c84eacd31` |

The .075 state has radius 1.0663118046383298, curvature 3.927079523371406 and support .562385608649083, or .5274119691845972 times the radius. These are genuine physical-position Gram and curvature calculations, with exact waist and polar constraints in the ansatz. They are finite-grid evidence, not interval bounds on reach.

The three secant predictors have actual errors 49.5661, 49.0324 and 48.5123 ppm, so the 50 ppm trial gate accepts them before correction. The next doubled step to .077 has predicted error 143.5490 ppm and is declined. Newton from the last accepted .075 state reaches only .07522816326229613 before it meets the trial error ceiling; the endpoint error is 49.995561370419495 ppm. That unfinished state `195794e1226b947df5ee532527f2b6acc9235d4b605c86bd252baa0218560d5c` is **not** an accepted .077 state.

The next predictor uses the three accepted physical positions, including their corresponding input metric parameters, in a quadratic interpolation in the true chord. It will still be evaluated by the full actual metric and curvature gates before use. During input search, an independent .25 ppm stopping tolerance is sufficient before taking the next step; trying to reach the earlier $2e-9$ target at each changing input needlessly repeated already sub-ppm corrections. This change applies only to the input search. The separate frozen-$g$ convergence test retains its $5e-12$ target.

These three states have different comparison metrics. No continuous fixed-$g$ flex, large normalized displacement, or nonzero physical-image motion is claimed. Report digest: `93301f84a8fd3b5b964c540b57ed108d1d671ecdb729a7df2487f41c8f637f9d`; archive 16760553978 SHA-256 b4fc77d7b0e96b0ff90d34d7efdc3d1f07e29eea019cf523098a19372327449d. Runtime 2433.949 seconds; memory 5154 MiB.

## 2026-12-14 — Free both complete axisymmetric metric coefficients

The previous exact zero-mode elimination extends to the angular coefficient:
$$
q_F=\langle |F_x|^2\rangle_\theta,\qquad
Q_F=\langle |F_\theta|^2\rangle_\theta,\qquad
g_F=q_F\,dx^2+Q_F\,d\theta^2.
$$
The material reflection symmetries force the averaged mixed coefficient to vanish. For the same physical ansatz, exact isometry to a diagonal axisymmetric metric is therefore equivalent to vanishing of
$$
R_0=|F_x|^2/q_F-1,\quad
R_1=\sqrt2\,F_x\cdot F_\theta/\sqrt{q_FQ_F},\quad
R_2=|F_\theta|^2/Q_F-1.
$$
This is an identity and imposes no finite preselected radial profile on either target coefficient. In C2,
$$
Q_F=\tfrac12\sum_n(2n+1)^2(U_n^2+V_n^2)
       +\tfrac12\sum_{n\ge1}(2n)^2Z_n^2.
$$
In C3 the horizontal summand is $\sum_k(1+3k)^2W_k^2$, and the vertical frequency is $3n$. Background terms are included before taking squares. Both means are computed by exact angular orthogonality and independently checked against the sampled trigonometric integral.

The additional exact Jacobian terms are
$$
\delta R_1=
 \frac{\sqrt2(\delta F_x\cdot F_\theta+F_x\cdot\delta F_\theta)}
      {\sqrt{q_FQ_F}}
 -\frac{R_1}{2}\left(\frac{\delta q_F}{q_F}+
                         \frac{\delta Q_F}{Q_F}\right),\qquad
\delta R_2=\frac{2F_\theta\cdot\delta F_\theta}{Q_F}
 -(R_2+1)\frac{\delta Q_F}{Q_F},
$$
where $\delta Q_F=2\langle F_\theta\cdot\delta F_\theta\rangle_\theta$. The source retains the actual physical Gram in its curvature calculation; the freely chosen comparison coefficients are used only to normalize the metric residual.

The existing pole constraints imply $q_F=1+O(\rho^2)$ and $Q_F=\mathrm{cut}^2\rho^2+O(\rho^4)$ with even expansions, while both coefficients are even at the waist. They consequently define a regular closed comparison metric wherever the physical rank is positive. The C2 and C3 position matching conditions remain unchanged.

This branch is a wider **static input search**, starting from the same three actual .073/.074/.075 states. It permits changes of the radius profile that the previous branch prohibited. An accepted final input must subsequently freeze both complete functions $q_F,Q_F$ and pass the refinement test. Intrinsic phase shifts of a single such surface keep its physical image unchanged, so this reduction alone cannot satisfy the requested nonzero image displacement.

## 2026-12-14 — First nested radial refinement, same metric and position

[Nested direct solve](https://github.com/Rogerhu12/math-research-public/blob/32096bae68976d0e62a0ceeb41d2cee29bac0d8f/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/32096bae68976d0e62a0ceeb41d2cee29bac0d8f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49308149843 inserts 44 knots into the 448-knot position space without changing the metric, harmonic cutoff or polar degree. The raw coefficient discrepancy is $2.710505431213761e-20$. Position, first-jet and second-jet discrepancies of knot insertion are $1.0408340855860843e-17$, $1.3281042932078435e-14$ and $2.7904434318770654e-10$. The true chord is unchanged to the last displayed digit.

After 13 accepted steps the independent actual error is **$2.9111824062511056e-11$**, down from $3.834776940436768e-11$. RMS error is $1.6013104094483995e-12$. The remaining maximum has moved to $x=.5875271749667207$, $\theta=\pi/2$, outside the three refined ranges. Focus remains .8055106853238057 and true chord .05128113209268705. The final line steps again stagnate, so the next mesh will cap the length of every remaining coarse radial span rather than repeat these iterations. The $5e-12$ gate remains open.

State `06609052cab698ec8fd36376bac87fd4e60ab9a19b1a67e7a67b1a178596a361`; report `367685de6f02936c715bbc534b79404d92edb5ca725380694e0cedc050967878`; archive 16765205971 SHA-256 27b7d8dcaa897f9bd48026ba9330ed682ea4fd42559b720029fd659573c4d308. Runtime 1162.619 seconds; memory 9412 MiB.

## 2026-12-14 — Quadratic prediction advances the original profile branch to .089

[Quadratic physical continuation](https://github.com/Rogerhu12/math-research-public/blob/2787ba2e178951474e6d7375d989ce9953b1454e/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/2787ba2e178951474e6d7375d989ce9953b1454e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49309485038 uses the three accepted .073/.074/.075 actual positions. The .077 predictor has only 2.41419 ppm error, compared with 143.549 ppm for the old linear doubled-step predictor. A single correction gives .11151773723152693 ppm at true chord .077, and a single correction at .080 gives .20202707329275427 ppm. Sixteen corrections at .084 give .37730019597503883 ppm. Sixteen at .089 give **.7590135860935376 ppm**, focus .8673981649658531 and radius 1.10728810210357. The .089 state is below 1 ppm, but narrowly misses this continuation's stricter .75 ppm advancement gate, so it is not advanced automatically.

The .077/.080/.084/.089 state digests are, respectively, `010d030bfb93556a850d3224dab97c217e492d27fbb816067e74018a3100ccb3`, `5002660b03ff91392b5467187ce27943a9b264cd7a634943ecbd8e58c0865302`, `eba7743829e99fcc7fae71b9983fdad884ce7c499a66b135e462b322ec2f8a45`, and `734b1e30506ed9beb013a26a568d64ac34d48e8ecfacce7ef1756bdf7bcc6dd6`. Report `63b0ee45b72fd87adde99382026927acd16c01287071a5d8c9d6c4b26eb9a150`; archive 16763343877 SHA-256 de1a6d3207a34d6c27938cd6c4c85707c978c496f8b1ab696ae84e78e87d39df. Runtime 798.561 seconds; memory 5151 MiB.

The direct quadratic prediction is effective, but the old angular radius and finite meridian profiles still constrain this input search. The separate full-mean branch below is therefore preferred for the next continuation.

## 2026-12-14 — Both full metric averages reach a true .099 chord

[Full-mean quadratic continuation](https://github.com/Rogerhu12/math-research-public/blob/e984f08e88eb3e79931d068e6329d109b67f8fdc/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e984f08e88eb3e79931d068e6329d109b67f8fdc/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49310280470 computes both metric coefficients from the complete physical angular means. Their independent Fourier integration discrepancies are $2.22e-15$ and $9.99e-16$; the position Jacobian includes both means' derivatives. The actual results are:

| True chord | Independent metric error (ppm) | Actual focus | Accepted corrections |
|---:|---:|---:|---:|
| .077 | .04394115227235318 | .8415986698228746 | 1 |
| .080 | .13976987567332344 | .8477985493214559 | 1 |
| .084 | .24863648973028063 | .856388401409461 | 5 |
| .089 | .5458347515086004 | .867450059782588 | 16 |
| .095 | .7331492828420157 | .8810478864267793 | 16 |
| .099 | .7089429671222865 | .8902790242482337 | 16 |
| .103 | 1.5759378517721245 | .8996661650055823 | 16 |

The requested .103 jump from .095 initially predicts 65.86 ppm and is declined. The automatic halving uses .099, whose prediction is 18.33 ppm and whose corrected state passes the .75 ppm gate. The later .103 correction reaches the true chord and keeps the physical curvature margin, but **fails the metric gate**. It can be refined at the same chord; it is not a completed sub-ppm state.

At .099 the radius is 1.1371803904306819, support .5417500134291708 and support/radius .47639760409867343. At .103 the radius is 1.1491342153785435, support .5379577679897581 and support/radius .46814180692770174. The new angular metric profile differs from the original by a maximum logarithmic radius ratio of only .00024679291842464365 at .103; freeing it has not yet produced a substantially redesigned radius profile. The remaining error peaks near $x=.874765417364162$, $\theta=0$. The next refinement keeps this real geometry and inserts radial knots around that region before further chord steps.

Useful state digests: .089 `54fd19f5a923e38c8f7532ab7ed9949b040e50a8eecec59cc0d048deea7811ba`, .095 `976a76453f3b92b1eec5ed1a0de2301d30a4b3c0a73ec84827ea485f0cdf3795`, .099 `647442223abd750de2c5e3d6f75b0399cdce9a4870a1740af848b2c323a52784`, and unfinished .103 `25b8e889cfa56e7f2ba26413f40550debc10dc36c9d5043307445ea1c59eab69`. Report `68ad5ba5317d31cbdbba82dd026cf3fc7bfdaa054eaf2ffdc399bda2fa117b6a`; archive 16764737100 SHA-256 78ebf3a94010703cb8d51925112c29f6478fb3870c18a5c8c692455ed52b2e36. Runtime 797.577 seconds; memory 5170 MiB.

Every row chooses its own full comparison metric. These are static mother-surface searches; fixed-metric refinement, macroscopic normalized displacement and true image change remain required.

## 2026-12-14 — Price actual focus while the physical radius changes

The full-mean .103 trial has focus about .900 although its maximum curvature remains close to 3.915. A soft bound on curvature alone misses the effect of a growing physical radius. The next input solve therefore uses the actual dimensionless quantities
$$
f_i=.2\,R_{\max}(F)\,|\kappa_i(F)|,\qquad
R_{\max}(F)=\max_{p}|F(p)|,
$$
including the true pole. The soft threshold is .93; the existing independent-grid .985 trial ceiling remains unchanged.

At a smooth active radius maximizer $p_*$,
$$
DR_{\max}[V]=\frac{F(p_*)\cdot V(p_*)}{|F(p_*)|},\qquad
Df_i[V]=.2\big(R_{\max}D|\kappa_i|[V]+|\kappa_i|DR_{\max}[V]\big).
$$
At an active pole the first derivative is the signed polar height coefficient. The executable uses these exact active derivatives for both the sampled surface and polar penalties. Symmetry-equivalent maximizers give the same derivative on the symmetry-preserving position space. A switch between unrelated maximizing sites is treated by the actual finite-step merit and admissibility evaluations, not by claiming differentiability of the maximum there.

Both the soft penalty and every line-search test use the finer physical curvature grid. The radius derivative is checked separately by centered differences; the curvature derivative already has its independent test. A small sampled focus is still not a continuous reach certificate.

For the free-metric input search only, the numerical restriction on $|\tfrac12\log q_F|$ is made configurable. The old .3 cutoff is a coordinate/search restriction and is not one of the problem's geometric conditions. The widened input branch uses .8, while keeping positivity, actual metric determinants, radial support, the focus ceiling and the 1 ppm target. No frozen comparison metric is changed by this option.

The new .103 refinement increases the position frequency cutoff to 32 and bisects the observed .8–.95 radial region. The current state and both earlier predictor states are prolonged by exact knot insertion into this same space. It first repairs the unfinished .103 metric error; larger targets are attempted only after the independent metric gate passes.

## 2026-12-14 — The complete meridian mean removes the finite-profile floor

[Meridian-mean source](https://github.com/Rogerhu12/math-research-public/blob/e10605ce7bd05f0b053749365e1c0adf8a52f113/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e10605ce7bd05f0b053749365e1c0adf8a52f113/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49306369294 changes only the meridian target coefficient to the full physical angular mean and keeps the old angular radius. Exact Fourier averaging agrees with the independent trigonometric samples within 1.56e-15. At true chords .073/.074/.075/.077, after 32 accepted corrections each, the independent actual errors are respectively **.005491446296856175, .010934096073000887, .016280988890393644, .036758272536907555 ppm**. The .077 focus is .8414767408338968, radius 1.0719929727548971. This supports removing the finite meridian-profile restriction. It is not a frozen-metric convergence test.

The .077 state is `698cacf9b28c8ff21d82f61d2fbce8fd146656faed94ea1de585d5f59f7b177f`. The next .080 request has only one correction at the checkpoint and reaches .07718750000000002 with 28.246492764338882 ppm, so it is unfinished. Report `5aeab7ed167e071ca26a9b82ba5d70adf45e189df4caa7dbb19a1c616d3361de`; archive 16766296347 SHA-256 94b36d5f17472659ca3b8c9beb386b9bf8fb57c4852ff2745063b095cd697ac8. Runtime 2430.789 seconds; memory 5152 MiB. The full two-mean quadratic branch now has the farther .099 sub-ppm state; the iteration counts differ, so these final errors are not a matched-cost comparison of the two parameterizations.

## 2026-12-14 15:29 UTC：同一固定度量、全部粗径向段精确二分后为 $8.06533\times10^{-12}$

原生运行 **49314695235**（源提交 **5d8b98e464a859a3fa4987bedbc11683ee148d54**）已完成。输入是上节同一固定度量、同一非零弦的实际 Cartesian 位置，不改四个参数
$(-.024804483503863144,.000003159077252478794,.018593234954351723,-.00001563263259224231)$。
保持 $M=30$、极端 12 项，将余下长度大于 $.004$ 的径向段用 Boehm 插结精确二分；结点表从 492 增至 601（增加 109）。重建前后原始样条系数差 $4.34\times10^{-19}$，位置及一、二阶径向 jet 差分别 $1.735\times10^{-17},1.706\times10^{-15},2.161\times10^{-12}$，真实弦未变。这是同函数的嵌套表示，不是更换比较度量或重新拟合初形。

24 次迭代中接受 18 次；最终独立网三项实际 Gram 的相对谱峰为 **$8.065326184692759\times10^{-12}$**，RMS $2.9041108920\times10^{-13}$，峰在 $x=.44596766641050345,\theta=\pi/2$。工作网峰 $8.2397422219\times10^{-12}$。前级独网 $2.9111824063\times10^{-11}$ 再下降约 3.61 倍，**仍未过此次 $5\times10^{-12}$ 求解门**。真实弦为 $.05128113209030327$，半径 $1.0429385933111475$，细网焦比 $.8055135807719578$，径向支撑比 $.5631725528807178$；这些仍是网格检查，不替代连续域管半径证书。

最终残差角 Fourier 诊断再次表明主要瓶颈为低角频的径向逼近：第一方程频率 2 的最大系数 $5.57698\times10^{-12}$ 位于 $x=.4427293$，频率 4 为 $-1.32448\times10^{-12}$；混合方程频率 2 为 $-6.09655\times10^{-12}$，在 $x=.9368353$；第三方程频率 2 为 $8.73019\times10^{-13}$。频率 60–66 的主要系数约 $10^{-13}$。最后数步线搜索已缩至很小步长，继续在原空间重复普通迭代没有充分理由。下一次针对这些径向段精确嵌套，或在达到内存上限时改用按径向块组装正规方程。

本次 1917.12 秒，内存峰 **14294 MiB**；此资源事实限制了下一次全局加密，不能忽略。输出状态 SHA256 **b83ece94e538b7959fd46c86dd2d5ba348ca8cff3c09dd2845779470cf45ffdd**；报告 SHA256 **86ff3a2f56c4ec8cd3cf192ab2519f76acf6453c27ef5417bcf3a159ec3c46bd**。临时工件 16773816372，ZIP SHA256 **52c4935d07280549ce3734fc8425917eb702dd68b407878d03f59184306748ea**，仅用于继续计算；仓库保存脚本和参数，不保存可再生大数组。

本条只补强固定 $g$ 的小弦实际位置收敛链。它没有宏观材足位移，也没有真换像整时族，故不算 README 完成。

## 2026-12-14 15:40 UTC：整角移的有限轨道配准，未发现单弦漏掉的宏幅

本条补的是输入筛选，角移的像集仍是同一静态曲面，故 $\delta_{\rm E}=0$。

对本脚本的 $m=2,3$ 两类真实位置，记 $\alpha=\pi/m$，材料变换 $J(x,\theta)=(-x,\theta+\alpha)$，以及空间正交变换 $S=R_\alpha\operatorname{diag}(1,1,-1)$。各个 Fourier 场的腰部奇偶性给出精确关系 $F\circ J=SF$，经线反射对应 $Y$ 反射。比较 $F$ 与 $G=R_{-\alpha}F\circ T_\alpha$；二者对同一 $4m$ 元群等变。任一点的整个轨道均值为零，轨道交协方差为
$$
 \operatorname{diag}(c,c,d),\qquad
 c=\tfrac12(F_xG_x+F_yG_y),\quad d=F_zG_z.
$$
因此任意若干完整轨道、权重 $w_i\ge0$、$\sum_iw_i=1$ 的最佳全部 $O(3)$ 刚体配准平方均方差，准确等于
$$
 \min_{a,b\in\{-1,1\}}\sum_iw_i
 \left|F(p_i)-\operatorname{diag}(a,a,b)G(p_i)\right|^2.
$$
证明直接用正交 Procrustes 公式：平移由两个零均值消去，交协方差仍为上述对角形式，其核范数为 $2|\sum w_ic_i|+|\sum w_id_i|$。所以该值开平方给全材料 $L^\infty$ 刚体位移的下界，连反射竞争者也已包含。有限候选点上选择轨道权重是只有四个损失约束的线性规划；列生成及其对偶余量只是搜索这些有限候选点的计算方式。

原生 **49324342584**，源 **4e0dffb50c5cade9b047334d6c8ebe176978d849**，已对两个上一代合格输入运行。实际群轨道的零均值及协方差公式逐一回验误差低于 $8.33\times10^{-17}$。

| 输入 | 候选材料点数 | 最优有限轨道下界 | 已扫原始角移最大 | 以网格半径计的诊断比 |
|---|---:|---:|---:|---:|
| C2，真弦 .099 | 234882 | .11329987412794 | .11329987412794 | .04981613959 |
| C3，真弦 .060 | 259972 | .06001167209865 | .06001167209865 | .02887806631 |

两例各一个轨道即最优。C2 代表点是 $x=.7063694151468973,\theta=0$，首位置 $(.6149145496391273,0,.5782759217935792)$，配准后末位置 $(.5157317802125438,0,.5235069549758543)$。C3 是 $x=.6199110215469639,\theta=0$，首末分别 $(.7164289795112965,0,.5023202886883944)$、$(.6679619312322482,0,.46693178746000086)$。对应两个对角协方差系数都为正，故轨道的最佳刚体正是已用的配准。

这给出实际有限标记下界，并排除了此次网格上由别处材料点造成的大幅度漏检；**没有给连续域位移最大值的上界，也没有给连续域半径证书**。表末列仅是诊断，不能作为 $\delta_{\rm mat}/D$ 的严证数值。无论这一很小的采样差异如何，两条输入都尚没有达到 $.3D$ 的证据，继续扩大和重塑实际输入。

报告 SHA256 **dea0bc109e4c61485293c4084e5536742df2daab900213462ddf253ec7863ba9**，4.50 秒、291 MiB。脚本与两个已登记输入哈希足够重建；临时报告工件 **16774002863** 的 ZIP SHA256 为 **d1c3b9665b97e6363e536c2f3bd54f4c2776925c763202af3d6da61f094d7d57**。

## 2026-12-14 15:54 UTC：C2 真弦 .103 修到 .440279 ppm；.107 仍需改变实际位置

原生 **49316573780**（源 **859b618646082c843f082895c6f6668dff18c9d6**）完成。三份实际位置由 M28 精确延拓到 M32，在 $.8$–$.95$ 插 20 个结点，结点表 223→243。原始系数重构误差为零，位置/一阶/二阶 jet 差分别不超过 $6.94\times10^{-17},2.63\times10^{-14},6.71\times10^{-11}$。这是同一旧输入的嵌套表示。

先修正真实弦 $.103$：32 次接受后，独网谱峰 **$.4402785177676$ ppm**、RMS $.03207872855$ ppm，细网焦比 $.8996715702$、半径 $1.1491343515$、径向支撑比 $.4681273818$，故这次实际输入过了内部 $.75$ ppm 继续门。状态 SHA256 **0fbf174bb67293f6a5348505347868b9a77c5534ae2cdf91bd69b7055dcc6da6**。

下一个 $.107$ 的实位二次预测为 $20.0479$ ppm、焦比 $.95301$。加入已登记的真实焦比软惩罚后，30 次接受（后段均为全步）降为独网 **$4.4725747272434$ ppm**，RMS $.1490202$ ppm，焦比 $.9301196610$，半径 $1.1611300678$。最后从约 $4.64$ ppm 缓慢降到 $4.47$ ppm，执行块到时；弦虽准确等于 $.107$，但度量未过门。状态 SHA256 **1f3b09674b791f05ffef47dc6ad68bcc596d3ee86b6953450e7d353cbd0592f5** 仅为待修正输入。

其第一方程主残差频率含 $36,38,40,62$，约 $4.2$–$4.6\times10^{-7}$；混合方程频率 $40,48,66,68$，第三方程频率 $68,70,72,74$ 都到约 $3$–$4.5\times10^{-7}$。频宽和实际焦约束已经同时参与，继续单纯重复旧空间的少量迭代不足以说明能达到门槛。后续一支增加实际位置频宽并减轻步长正则；另一支已从旧合格 $.099$ 开始同时固定真实细网半径，防止自由度量搜索中的整体尺寸增长遮蔽相对幅度。两者都保持实际曲率、支撑和 Gram 接受检查。

报告 SHA256 **6d6625dc9a001f3223db2bb429b148660999a48169931a7d1859f60d902540de**，3008.82 秒，7626 MiB；临时工件 **16775326554**，ZIP SHA256 **a14fb38fae5b4b4ffbaa5f26c7072419300908ad78e820b1039cd503000451f1**。还将从过门的 $.103$ 源实位一次性冻结完整 $q(x),Q(x)$，以同一个源函数在每一级新网求值，补上这一自由度量输入的固定 $g$ 精化检验。此处没有宏幅或整时真换像完成结论。

## 2026-12-14 16:03 UTC：完整角平均度量可固定为同一个源函数，再仅精化位置

已加入 `frozen_full_mean_metric` 接口，原生 **49328923255**（源 **4511cabb6968b7f6d0347782dde73631229dd761**）正在执行首个检验。它冻结上一条合格 $.103$ 状态 **0fbf174bb67293f6a5348505347868b9a77c5534ae2cdf91bd69b7055dcc6da6**，不再让分母随 Newton 位置改变。

设该源位置为 $X$，定义
$$
 q_*(x)=\frac1{2\pi}\int_0^{2\pi}|X_x(x,\theta)|^2\,d\theta,
 \qquad
 Q_*(x)=\frac1{2\pi}\int_0^{2\pi}|X_\theta(x,\theta)|^2\,d\theta,
 \qquad g_*=q_*\,dx^2+Q_*\,d\theta^2.
$$
积分使用已登记的有限 Fourier 正交公式。源位置的原结点、原极次数、原背景和全部系数都由一个固定哈希读取；专门用源配置构造源径向基，**不能把新的极次数套给旧源系数**。每一级新网只在新坐标点计算同一组 $q_*,Q_*$。改变网格或当前位置不会重选 $g_*$。保存状态若已有该冻结源，再恢复时必须保持同一源标识。

由于各场的腰部奇偶性，两个系数关于腰均为偶函数。在极盘，水平场和高度场的正确整数幂给 $q_*=1+O(\rho^2)$、$Q_*=a^2\rho^2+O(\rho^4)$，且余项是偶次幂；固定的水平首项与坐标尺度 $a$ 一致。若源位置 $X$ 是浸入，则内点的 $q_*,Q_*$ 都严格为正，结合上述极点展开，便定义同一闭材料球上的正规旋转度量；其定义是完整函数，不是只在采样点给的比较矩阵。对本次数值输入，内区正性目前仍是网格检查，连续域正下界须另行验证，不能由有限网格替代。当前有限位置只有规定的 C² 拼接，故这一步不把它升级为光滑解析输入，也不自动满足后续精确转移定理的高正则假设。

对新的任意实际位置 $F$，三项比较量准确为
$$
 A=|F_x|^2/q_*-1,\quad
 B=\langle F_x,F_\theta\rangle/\sqrt{q_*Q_*},\quad
 C=|F_\theta|^2/Q_*-1.
$$
脚本仍输出 $\begin{pmatrix}A&B\\B&C\end{pmatrix}$ 的相对谱范数。相应线性化分别为
$$
 \delta A=2\langle F_x,V_x\rangle/q_*,
 \quad \delta B=(\langle V_x,F_\theta\rangle+\langle F_x,V_\theta\rangle)/\sqrt{q_*Q_*},
 \quad \delta C=2\langle F_\theta,V_\theta\rangle/Q_*.
$$
没有当前位置角平均的链式分母项。源与初始嵌套位置的两个平均先按相对误差 $2\times10^{-11}$ 门重现，再做实际有限差分及小网完整正规矩阵比较。初次测试仅把位置增至 M40 并插结，以 $10^{-10}$ 为本次求解目标，允许真实弦在原非零值的 ±1% 内调整，避免强行把可能有误差的原弦值当作独立精确条件。

这一接口解决的是固定比较对象的可复现性；**当前新运行尚无收敛结果**，更没有因此得到宏幅或真换像族。旧四参数固定度量的 $8.066\times10^{-12}$ 是另一输入，不能混写为这个新 $g_*$ 的成绩。

## 2026-12-14 16:09 UTC：固定旧度量分块法等价检查通过；内存降到 5975 MiB，实误差 $6.59728\times10^{-12}$

原生 **49323371852**（源 **bfbb7865d1934f52fea35cffb358adf3dc383199**）完成。在同一个旧四参数 $g$、同一 $M=30$ 和极次数 12 下，围绕两个低角频径向峰又插入 46 个结点，601→647。原始系数重构误差 $4.34\times10^{-19}$，位置/一阶/二阶 jet 差 $1.39\times10^{-17},1.35\times10^{-14},5.08\times10^{-10}$，源弦保持。

此次没有缓存整张超大 $J$，而按完整径向块重建同一实际 Gram 导数。每个正规矩阵都按 $\sum_bJ_b^TJ_b/(3N)$ 组装；缓存线性化点不变时，右端仍严格使用该旧 $J$ 乘当前残差，并非另换梯度法。在含 7 个代表径向点、全部 65 个工作角、完整 61238 个位置未知量的小网上，分块法与直接稀疏乘法的正规矩阵相对差 **$1.998\times10^{-16}$**、残差梯度相对差 $6.476\times10^{-18}$，三方向矩阵作用差不超过 $1.905\times10^{-15}$。实际位置导数检查也通过。

20 次迭代接受 17 次，独网最大相对谱误差 **$6.597278279231296\times10^{-12}$**，RMS $1.92621150895\times10^{-13}$。真实弦 $.05128113209030148$，细网焦比 $.80551358077331$，四个度量参数完全未变。仍未通过 $5\times10^{-12}$ 目标门。

峰移到新细化段右侧的 $x=.4621595897,\theta=\pi/2$，第一方程频率 2 系数 $4.7920\times10^{-12}$；混合方程原 $.937$ 峰已降，现频率 2 最大 $2.3751\times10^{-12}$ 在 $.91577$。高频仍在约 $10^{-13}$，下一次应继续解决径向尾部，而非把角频堆高当作答案。

每次完整正规矩阵有 63522236 个非零，组装约 201–206 秒。总 1945.26 秒，内存峰 **5975 MiB**，比此前较少结点却占 14294 MiB 的全缓存方式明显下降。这解除了已遇到的内存障碍；后续可再用精确角向矩收缩加速重复右端与组装，但任何新方式仍须对照直接 $J^TJ$。

状态 SHA256 **01d5f7f45912411755cc1c141646c99d67bea21538721c4d8173b9dfbb12a262**；报告 **287632e502305554ef53cbd194d24e31c1adb4254f442a18df5219a50cdf1148**。临时工件 **16776148177**，ZIP SHA256 **cf09cbe86c88a2155d0918a183dcc3251698a092d689a6dceea72d10452eb818**。这是旧固定 $g$ 的小弦链，不是新冻结 $.103$ 输入的结果，更没有完成宏幅真换像条件。

## 2026-12-14 16:39 UTC：同一旧 $g$ 一步到 $2.13480\times10^{-12}$；角向矩组装通过等价检查

原生 **49334100433**（源 **8351da1d0e078207093a095e37fe90691f3e0c3c**）已完成。固定原四参数度量、M30、极12项及非零弦窗口，把所有余下大于 $.002$ 的径向段精确二分。结点 647→1036（增加389），实际位置未知量97415；原始系数误差 $4.34\times10^{-19}$，位置、一阶、二阶 jet 差 $2.43\times10^{-17},5.33\times10^{-15},2.19\times10^{-11}$，并非改换输入。

新组装先在每个径向点沿全部65个实际工作角收缩导数。若每个标量场的径向值、导数变化为 $(v_f,w_f)$，三个残差的变化分别写成
$$
 \delta r_0=A_{10}w,\qquad
 \delta r_1=A_{11}w+A_{01}v,\qquad
 \delta r_2=A_{02}v.
$$
保留相同的离散角权，构造
$$
 Q_{11}=A_{10}^TA_{10}+A_{11}^TA_{11},\quad
 Q_{00}=A_{01}^TA_{01}+A_{02}^TA_{02},\quad
 Q_{10}=A_{11}^TA_{01}.
$$
再由各字段的原径向值/导数矩阵组合这三个矩，准确得到同一个 $J^TJ/(3N)$。当前残差右端用同一缓存线性化的四个 $A$ 收缩；没有丢掉高频、改变目标函数或换成当前新梯度。自由角平均情形的链式项也保留在四个 $A$ 中，但本次原生验证是固定旧 $g$。

代表小网上，对完整97415变量的直接稀疏乘法，正规矩阵相对差 $9.324\times10^{-16}$、梯度差 $1.006\times10^{-15}$、三个矩阵作用差均低于 $9.21\times10^{-16}$。实际 Gram/曲率/弦导数检查通过。

只需一次接受的 Newton 步，独网最大相对谱误差达到 **$2.134794483541045\times10^{-12}$**，RMS $4.82419338116\times10^{-14}$，工作及独网均过此次预定 **$5\times10^{-12}$ 求解门**。真实弦 $.05128113209029436$，细网焦比 $.8055134736$；度量、非零幅度窗口、时间诊断范围均未随精化缩小。余峰在 $x=.39032965$，仍以低角频为主。这完成了此小输入的既定求解精度子任务，未得到宏幅或换像族。

新完整正规矩阵100531307个非零，组装14.09秒；总169.19秒，内存10983 MiB。上一较小63.5百万非零的逐行分块组装约201秒；此处只报告实际测时，不据此保证任何其它配置的性能。现在把这一组装用于更大自由输入和新冻结完整 $q,Q$ 的继续计算。

状态 SHA256 **38d1e20e2b88d052b84e72770d2e6aeceb3c52ca7e9ee846d31cdcaf0c3f9cff**，报告 **8718b1630383375d8c45a856e32d5218ad447952d3179f1da16e0f5d8042fbe9**。临时工件 **16778973099**，ZIP SHA256 **b12511eec3731997a009dc36124a5fbbeb14d4398ef15a5fceaf51414706ea94**。

## 2026-12-14 16:46 UTC：固定实际半径分支的首个目标未到，先修正已到位置

原生 **49326827890**（源 **cdb65ea82a3cf8f4ed7561becd00b4d5e88307ac**）固定细网真实最大半径 $R_*=1.1371803904306819$，允许误差 $2\times10^{-9}$。加入实际半径梯度的第二约束行后，先在真弦 $.099$ 修到独网 **$.3768625156933$ ppm**，半径准确保持，焦比 $.8902796575$。状态 **519cb66dfd19bf0da044e735c72b4aca343ce9fc5d985d6d432ae413b0eb2e8a**。

下一目标 $.100$ 未达到。第一次四分之一步只到 $.09925$ 且误差已 $40.8361$ ppm；随后不断缩步，最后真实弦为 **$.09928703634530152$**，独网谱峰 **$49.99744262735$ ppm**，已贴住 $50$ ppm 搜索门，焦比仍 $.89009$，半径仍准确。这是距离目标有差且度量未过门的失败推进，绝不能按 $.100$ 计。末状态 **3ae168bd9f859aa4494fc4e0df41c0e88d140b7dcf22059ed956aff868ff838c**。

此时目标弦罚项远大于度量项，使线搜索接受了弦接近而度量变差的小步；继续强迫原目标不会解决已积累的三项 Gram 残差。下一运行先把阶段目标设成这个真实已到弦，保持同一 $R_*$ 修正实际位置；步长 H1/H2 正则将大幅减小，以免在自由轮廓方向上因步长惩罚而容忍一阶度量缺陷。成功后才采用两份同半径实际位置做小步预测。没有放宽半径或曲率门，也不把这一次失败推广为固定半径分支不存在。

3028.26秒，2473 MiB；报告 **87d5ca2ca256affb0eb5bd7a5455e748c917b3b6fa285bc597c942a0cc5b880d**。临时工件 **16782516978**，ZIP **2414cc806071bbd22224997814313f7265a7e8988cb0e7a9f9772e5808bee4fb**。

## 2026-12-14 16:56 UTC — Freeze both complete metric means at the accepted .103 input

The source is the accepted actual Cartesian C2 position with state SHA-256 `0fbf174bb67293f6a5348505347868b9a77c5534ae2cdf91bd69b7055dcc6da6`. Both functions $q(x)=\langle|F_x|^2\rangle$ and $Q(x)=\langle|F_\theta|^2\rangle$ are evaluated from that source with its **original** radial basis and polar degree at every new grid point. They are fixed functions, with zero derivatives with respect to the new position unknowns. This is the first actual large-input run with these complete functions frozen; it is distinct from both the older four-parameter fixed metric and the ongoing free-mean searches.

[Actual source](https://github.com/Rogerhu12/math-research-public/blob/4511cabb6968b7f6d0347782dde73631229dd761/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4511cabb6968b7f6d0347782dde73631229dd761/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49328923255 ran as **49328923255** at push `4511cabb6968b7f6d0347782dde73631229dd761`. M32 became M40, and 40 exact radial knots in [.8,.95] increased 243 to 283 knots. Raw coefficient reproduction was exact; position, first- and second-derivative discrepancies were respectively $4.164\,10^{-17}$, $7.933\,10^{-14}$, and $1.433\,10^{-9}$. The two frozen source functions reproduced the starting full means with relative errors $1.384\,10^{-13}$ and $3.331\,10^{-16}$. The small direct comparison of the streamed normal equations gave matrix/gradient errors $1.647\,10^{-15}$/$3.830\,10^{-16}$ and direction errors below $1.174\,10^{-14}$.

After 18 accepted steps, the independent spectral Gram peak was **$3.3510138249461463\,10^{-7}$ (0.335102 ppm)**, RMS $1.816951598028396\,10^{-8}$. The actual signed chord is .10300073285360922, within the fixed nonzero one-percent window. The sampled radius is 1.149134352143717, sampled focal quantity .9300000000581521, and sampled support/radius .4681277535538398. The source metric and its normalization did not change. State SHA-256: `818cb910d152c34955f3e7dbed062b13aeef50b78da17e55eed488188f129dd4`; report: `7da92e31612d431e65bf9b2eb55b3aa750292b9810f9c9f6377693b1857732be`; temporary artifact 16785090432, archive SHA-256 `7f85e01c191202003bd7fd15e435ec5eaef3907ac4ce51c891b2607e904b5994`.

This is **not** convergence to solver tolerance. The last steps alternated very small steps across the focal soft barrier .93 and nearly stationary corrections; the independent peak stopped improving. Eleven normal builds each cost 230–242 seconds, total 3208.59 seconds, peak memory 4112 MiB. The next run uses the independently checked angular-moment assembly, a small physical derivative step penalty, and the still-strict focal soft level .96, while retaining hard .985, this exact same source metric, the actual position and the nonzero chord window. Continuous whole-surface metric/tube certification and genuine image-changing motion remain separate missing gates.

## 2026-12-14 16:57 UTC — M48 at free-mean .107: five actual accepted corrections

[Source](https://github.com/Rogerhu12/math-research-public/blob/c75cc310928c47a1609916700eaeaea1a827830a/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c75cc310928c47a1609916700eaeaea1a827830a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49329157234 ran as **49329157234**, push `c75cc310928c47a1609916700eaeaea1a827830a`. This continues the actual .107 position, **with both full angular metric means free**; it is not part of the frozen-q/Q experiment above. Exact M32-to-M48 prolongation and 33 inserted radial knots gave 276 knots. Raw coefficient discrepancy was $2.776\,10^{-17}$; position/first/second jet discrepancies were $5.552\,10^{-17}$, $8.456\,10^{-14}$, $1.773\,10^{-9}$. The actual earlier .099 and .103 predictor positions were prolonged to the same space. The direct normal comparison passed with matrix error $1.786\,10^{-15}$ and three action errors below $1.656\,10^{-14}$.

The independent peak decreased from **4.469823 ppm to 2.258857 ppm** in five accepted full steps; independent RMS is $8.545929618814701\,10^{-8}$. The actual chord remains .107, radius 1.1611273580066543, sampled focal quantity .9300303501603806, and support/radius .45979290968577435. Every step decreased both the merit and the independent peak; the sequence of independent ppm peaks was 3.061417, 2.620487, 2.433181, 2.327900, 2.258857. This has **not** passed the 1 ppm gate and did not advance to .109.

Changing focal active sets forced a new normal assembly on every step. Each build cost 594–602 seconds for about 69.15 million nonzeros, so only five iterations fit in 3174.86 seconds; peak memory was 5350 MiB. The remaining error cannot be called a numerical floor after these five improving steps. The next continuation keeps the actual M48 position, uses exact angular-moment assembly checked against the direct Jacobian before solving, and lowers the derivative step regularization from $(3\,10^{-7},3\,10^{-9})$ to $(3\,10^{-8},3\,10^{-10})$.

State SHA-256 `df6d4cb6d7bbb5e9acde345477b3a54a4878a5bc7b2f318e22e4cefb50bbe9ae`; report `412c8ea2275ba936fd26fcc8c38101668c23a8eb4506483893c767e50c8b8405`; temporary artifact 16785445087, archive SHA-256 `40bf348fddbfe870ecbcaba402124e46c8635064cf25e33b7be6df24f2d9d71d`.

## 2026-12-14 17:16 UTC — Same complete source metric: 0.200237 ppm with focal slack restored

[Source](https://github.com/Rogerhu12/math-research-public/blob/4ba08eff15791f9b55ed87bcd375788ff6df4c81/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4ba08eff15791f9b55ed87bcd375788ff6df4c81/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49341805158 ran as **49341805158**, push `4ba08eff15791f9b55ed87bcd375788ff6df4c81`. It keeps the **same two functions** from source `0fbf174bb67293f6a5348505347868b9a77c5534ae2cdf91bd69b7055dcc6da6`, restored in its own M32/243-knot basis whenever evaluated. The unknown position remains M40/283 knots, with no refit or change to $g$. The angular-moment/direct-Jacobian comparison gave matrix $2.470\,10^{-15}$, gradient $1.669\,10^{-15}$ and action errors below $4.447\,10^{-15}$.

Forty accepted steps with physical first/second derivative step penalties $(10^{-10},10^{-12})$ reduced the independent peak from .335102 ppm to **$2.0023696639323256\,10^{-7}$ (0.200237 ppm)**, with RMS $8.720816870629156\,10^{-9}$. The working peak was $1.0357600110921794\,10^{-7}$. Actual chord .10299856074199565, sampled radius 1.1491343417049646, sampled focal quantity .899671998461123 and support/radius .46813862909541926. The relaxed soft level .96 was not saturated at this outcome: the earlier local curvature spike has disappeared. Thus the previously observed .93 stopping pattern was not a proved geometric obstruction.

The new independent maximum is just before the regular-pole chart, at $x=1.4447211171764427$. Frequency2 dominates the mixed and angular residuals with coefficients $1.33501\,10^{-7}$ and $1.80679\,10^{-7}$; its meridional coefficient reaches $-9.52099\,10^{-8}$ at $x=1.3894677981$. A smaller meridional error near $x=.99939$ has frequencies4–8, while frequencies74–78 remain around $1.2$–$1.6\,10^{-8}$. The next refinement raises the pole degree and bisects every radial span above .006, keeping M40 initially; this addresses the measured low-frequency radial/pole defect before attributing it to angular bandwidth. The physical step penalties decrease tenfold.

The nonzero chord window for all subsequent refinements is explicitly fixed at **[.10197,.10403]**, the original one-percent window about .103. It is not recentered at each saved position. The two completed runs' actual chords lie within this same fixed window. Metric, reference shape, source polar basis, time-independent input and this amplitude window remain fixed.

Normal assembly cost 11.18–11.25 seconds for about49.57 million nonzeros, total828.34 seconds, peak5398 MiB. State SHA-256 `84affe1973b1a082da4725fa0ce178141e06c7bdc3f6baf5e405645bc8671f64`; report `6a8591af684d69253d079c01bac5c338035d53261cf205ee3d50f45c15b79a7c`; temporary artifact16788945730, archive `00c690020fbb7f469b7bf7e82fe78e097315bba43a4abfe3587574e5688ba4ab`. The solver-tolerance, whole-surface and genuine-motion gates remain open.

## 2026-12-14 17:32 UTC — Actual free-mean .107 below one ppm

[Source](https://github.com/Rogerhu12/math-research-public/blob/6019d63e3699be6c38ef21f319321130874af0f5/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/6019d63e3699be6c38ef21f319321130874af0f5/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49341734151 ran as **49341734151**, push `6019d63e3699be6c38ef21f319321130874af0f5`. This keeps the actual M48 position and both freely varying full metric means. The angular-moment comparison with the direct Jacobian gave matrix error $2.777\,10^{-15}$, gradient $2.093\,10^{-15}$ and action errors below $5.361\,10^{-15}$.

Forty accepted corrections reduce the independent spectral Gram peak from 2.258857 ppm to **$8.387548123420227\,10^{-7}$ (0.838755 ppm)**, RMS $3.629790954193321\,10^{-8}$. Actual chord .10700000000000001, sampled radius1.1612166335568723, focal quantity .9300080210915833, support/radius .4593811177489244. This is below1 ppm, but still above the deliberately stricter $7.5\,10^{-7}$ continuation gate, so the code did not advance to .109. The last four full steps gave independent peaks .851461, .847116, .842857 and .838755 ppm; these are genuine accepted-position decreases, not changes of reporting grid.

Low frequency2 remains at the regular-pole join ($2.02579\,10^{-7}$ in the angular equation), together with meridional frequencies92/94 and lower/intermediate modes around $10^{-7}$. Next continue the saved actual position, raise the pole terms10to14 by exact padding, and reduce physical step penalties another factor10; keep M48 and the current spatial grid until the new residual indicates otherwise. The geometric hard gate and the $7.5\,10^{-7}$ forward gate are unchanged.

The new normal builds cost23.65–23.80 seconds instead of about600 seconds, total1785.59 seconds, peak7226 MiB. State `d4e63758cef0a50ebd2d79f49844411970c68f0212ad80f5a8b884e7f79f344e`; report `5afda2b233061b0e7eb2e327f9944de9cde29568dbed5a0df4baaec148034534`; temporary artifact16788893988, archive SHA-256 `df55e63b52851bd0ff144cbc49150cf59f5b5de737f4f4836deff6c9704e58f2`. No macro or genuine-image claim follows from this static input.

## 2026-12-14 17:33 UTC — Repair the actual fixed-radius failure and continue to .1000875

[Source](https://github.com/Rogerhu12/math-research-public/blob/c4bd9b552c129faa67c87f3f239be4b04922ff0f/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c4bd9b552c129faa67c87f3f239be4b04922ff0f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49339647437 ran as **49339647437**, push `c4bd9b552c129faa67c87f3f239be4b04922ff0f`. The previously failed target .100 was not silently substituted: the actual saved chord .09928703634530152 with49.99744 ppm residual was repaired first. The radius remains the same actual fine-grid maximum **1.1371803904306819**, with tolerance $2\,10^{-9}$, in every state below. Both full metric means are free; this radius constraint does not freeze $g$.

The actual M32/243-knot solve uses physical first/second derivative step penalties $(10^{-9},10^{-11})$, one thousand times smaller than the first radius experiment, and angular-moment assembly. The direct matrix, gradient and three action checks passed at $1.820\,10^{-15}$, $9.087\,10^{-16}$ and at most $4.460\,10^{-15}$. The repaired initial state's independent peak is .273792 ppm. The subsequent **actual** passed states are:

| Stage | Actual chord | Independent ppm | Sampled focal quantity | Accepted steps | State SHA-256 |
|---:|---:|---:|---:|---:|---|
| 0 | 0.0992870363453 | 0.273791742 | 0.8881758663 | 40 | `9e16c3fdb6bc729fcae0aab2947aef26df20a7eb21d82fbe31a49625300da219` |
| 1 | 0.0994000000000 | 0.289073482 | 0.8873986119 | 40 | `52e5e67a626462997eef5aa44d8174195e80926549d3dceae789a992a57a0601` |
| 2 | 0.0996000000000 | 0.249990217 | 0.8861210275 | 40 | `443d67b068977d601d6fb40aad2b89d97553f503e6584ac1cf88226b47c0f71a` |
| 3 | 0.0998000000000 | 0.329898475 | 0.8860313731 | 40 | `5903c0e7d2d052449cf8fb37919940a9e0a4e35d26c647ed0c18f35b5aae37f6` |
| 4 | 0.0999000000000 | 0.379842145 | 0.8873180286 | 40 | `a33ce16f39c47daf3ba5b18ebb02f107eb7d45412908c0adf5cacffb91f94eee` |
| 5 | 0.100000000000 | 0.373145013 | 0.8903023826 | 40 | `3cd4db5aed45714fae14be052e612233dee3eecd769c81802eab7fa7f2f3d3eb` |
| 6 | 0.100087500000 | 0.346522993 | 0.8951468003 | 4 | `b474aa62f6bb6ca4b671db803d0505361484211a1c31d516bc43eadcbaca697b` |

All listed chords, radius errors, independent metric peaks and physical geometry passed their configured advance gates. The intermediate .0998 and .0999 targets, and the final .1000875 target, are the real reduced steps selected by predictor backtracking; they must not be reported as attainment of the original larger requested targets. The final state used only four corrections before the run budget. Its independent RMS is $1.2573296094938339\,10^{-8}$ and support/radius .46873088879428243. The angular mean's maximum log change is now .0046235311, while the meridional log change is .1405651054; freeing these functions gives a different geometric path from allowing the radius to grow.

Each new normal assembly costs roughly6–8 seconds, total2408.70 seconds, peak3221 MiB. Report SHA-256 `6b59c4865c4f23536d9752c41ee603dec8e8c80690ec3b77d323e8ad407cfdb0`; temporary artifact16786558847, archive `c02ec99c7b45f18990065c38cc4b94b57ea404e736d842986ea4edc84ed72c71`. Continue from the final actual state and the actual .0999/.100 predictors. For this free-input continuation the within-stage target may be relaxed to .5 ppm to avoid spending40 iterations polishing already-passed static inputs; the independent .75 ppm forward gate, the fixed radius and all physical gates stay unchanged. This is not the solver-tolerance target for a frozen-metric refinement.

## 2026-12-14 17:40 UTC — Whole static-phase extent on the new physical inputs

[Source](https://github.com/Rogerhu12/math-research-public/blob/8eda714c951ad3ad0dc78b233be6db6d02bb70af/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8eda714c951ad3ad0dc78b233be6db6d02bb70af/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49350259920 ran as **49350259920**, push `8eda714c951ad3ad0dc78b233be6db6d02bb70af`. This repeats the previously proved finite symmetry-orbit registration test on **new positions**, to check whether the fixed-radius path or a shifted radial maximum has made the single continuation chord unrepresentative. It does not solve a new motion.

| Actual input | Phase | Position samples | Finite-orbit registration lower bound | Sampled $2R$ ratio | Maximizing sampled radial coordinate |
|---|---:|---:|---:|---:|---:|
| C2 free radius, chord .107 | $\pi/2$ | 286027 | .12188680391053618 | .05248237081189168 | .708726959177939 |
| C2 fixed radius, chord .1000875 | $\pi/2$ | 254182 | .11428803241381588 | .05025061695380265 | .6957734205458417 |
| C3, chord .070 | $\pi/3$ | 303397 | .070020219868596 | .033691285082378536 | .6236286871343759 |

For all three inputs one full symmetry orbit attains the finite-grid dual bound with zero computed squared duality gap. The covariance-diagonal checks are below $5.552\,10^{-17}$. In particular the new fixed-radius state, despite its larger change of the angular mean metric, has a measured full-phase extent comparable to its continuation marker; this computation provides no larger macro-amplitude candidate.

The bounds are finite-orbit lower bounds for the rigid-registration problem. Their displayed normalization uses a sampled radius, and the equality with the maximum on the diagnostic grid is **not** a continuous whole-surface upper bound or a diameter certificate. The entire static angular orbit has the same physical image, so $\delta_E=0$ throughout. A real fixed-metric image-changing family and the prescribed macro ratio remain required.

Report SHA-256 `08736c65f093d87c2beefd4632cc4d1bf01aa1f3989d314e189daf33c36acfe3`; total10.31 seconds, peak436 MiB. Temporary artifact16787714913, archive `f33a94fb37e16dce796b1b4c767443ea5993248d26d305f5c51b9c5ca0982dc7`. Input hashes are those of the accepted .107, .1000875 and .070 states recorded above and in the C3 note.

## 2026-12-14 17:49 UTC — Same complete metric: radial and pole refinement reaches 0.083417 ppm

[Source](https://github.com/Rogerhu12/math-research-public/blob/bce7b1eb5a8f47c79b31b3b8dfccc2cb6dc12e86/topics/visible-flex-new-mechanism/scripts/r940_actual_cartesian_fourier_positions_on_regular_two_and_three_fold_closed_spheres.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/bce7b1eb5a8f47c79b31b3b8dfccc2cb6dc12e86/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49346147121 ran as **49346147121**, push `bce7b1eb5a8f47c79b31b3b8dfccc2cb6dc12e86`. The physical position was prolonged from283to514 radial knots, with231 exact insertions to make every span at most .006, and pole terms10to14. M40 was unchanged. The raw coefficient discrepancy was $2.776\,10^{-17}$; position/first/second-jet discrepancies were $8.327\,10^{-17}$, $9.063\,10^{-15}$ and $2.930\,10^{-11}$. Both metric functions remain the functions of the **same original source state**, evaluated with its original M32/243-knot/pole10 basis. The window [.10197,.10403] also remains fixed.

The exact angular-moment/direct-Jacobian comparison passed at relative matrix $9.850\,10^{-16}$, gradient $2.195\,10^{-15}$ and action errors below $2.927\,10^{-15}$ for64880 position unknowns. After40 accepted steps the independent spectral peak is **$8.341605456189558\,10^{-8}$ (0.083417 ppm)**, RMS $3.2849518463162683\,10^{-9}$. Working peak $7.576877973739032\,10^{-8}$. Actual chord .10299835783091207, sampled radius1.1491343401844358 and focal quantity .8996809522467911.

The former pole-join frequency2 peak has been removed. The independent maximum is now at $x=.85665313197$, angular coordinate .04295146206. Meridional frequencies74–78 contribute $1.16$–$1.64\,10^{-8}$; the angular equation contains frequencies84–100 up to $8.016\,10^{-9}$. A remaining low-frequency radial defect near $x=.99602$ has frequency2 coefficients $-2.64436\,10^{-8}$ and $-3.70317\,10^{-8}$ in the first two equations. The final three iterations barely change the maximum, so the next refinement enlarges the actual Fourier space M40to48 and locally bisects .975–1.02, retaining pole14 and the same frozen functions. The step penalties decrease another factor10. No solved-tolerance claim is made at this value.

Normal matrices have90071828 nonzeros and build in22.74–22.83 seconds; total1629.10 seconds, peak10071 MiB. State SHA-256 `a5c84fa5657a67397a195f334137fdc7a51a6cd9ff6f9aec6005304ac4dcd36a`; report `1b5613c1b185d1cb38d09324ba4df0c5d3bf8719635540ee98069d3917228920`; temporary artifact16789259842, archive `aefaf3bf85a72ac4f9fe57198528c079f0bbea266eb62574ece5f6ba741ff9d8`.

## 2026-12-14: the actual radius stays fixed through eight forward repairs

**Numerical evidence.** Run [49350094247](https://github.com/Rogerhu12/math-research-public/actions/runs/49350094247), source `413e4efc09cd232a403d41d0ef98175a999c4677`, continues the true .1000875 state at the **same actual radius 1.1371803904306819**, with radius tolerance $2\times10^{-9}$. The working grid still has 81 angular samples and the independent grid 193. Twelve exact knots in the prescribed .72–.84 range increase the count from 243 to 255, with no added angular mode: $M=32$. Position and first/second derivative prolongation discrepancies are bounded by $3.470\times10^{-17}$, $3.609\times10^{-15}$ and $1.706\times10^{-12}$ for the restored input. Both true predictor states use the same exact prolongation. The 26,183-variable angular-moment matrix and gradient compare with the direct seven-point calculation to $1.619\times10^{-15}$ and $6.812\times10^{-16}$.

The free-input within-stage stopping threshold is $5\times10^{-7}$, as declared before this run; the unchanged forward gate is $7.5\times10^{-7}$. Every radius in the following independent checks equals the target to the displayed binary64 precision.

| Stage | Actual chord | Accepted steps | Independent error (ppm) | Focal quantity | Actual saved state SHA-256 |
|---:|---:|---:|---:|---:|---|
| 0 | 0.1000875000000000 | 0 | 0.342814413745 | 0.895146800264 | `606a70f5ff25af589e3f797b76b7452fcde0977eb03233e19e6e047ed0fba36f` |
| 1 | 0.1002000000000000 | 1 | 0.472323808955 | 0.905688059067 | `8cd5e465aebf6fafb342f9b4c3a6775fd5219874a03f5affb26b09324a69cfb7` |
| 2 | 0.1003000000000000 | 7 | 0.453053114907 | 0.921831002108 | `19a5631894356692e114161e18920576b9797d00c1e7938bba66af2ed2921583` |
| 3 | 0.1003500000000000 | 20 | 0.496635920961 | 0.930039357802 | `65d2d1e09f9ce2bd350ee3a89b2acb8f8dd89c4c25a95dc30e97535e994cd271` |
| 4 | 0.1004000000000000 | 32 | 0.663420007748 | 0.930085671204 | `c70f4de2b76aa785ccea9e154d2716ce51f847cd62e1cf5331003684ce7260d5` |
| 5 | 0.1004250000000000 | 19 | 0.468152334218 | 0.930032668619 | `64a2b109519f5feadd313f51a6558f74d7811cc8f8fe5e353750f1b9c6fa2a86` |
| 6 | 0.1004484375000000 | 30 | 0.493520510417 | 0.930047227376 | `26f61c05db7a2055b43d46ba46c212dadbf54fc5a9db9a46c3c93f7dcce66d60` |
| 7 | 0.1004594238281250 | 32 | 0.504850787491 | 0.930045961866 | `cd3f85172ce967da598aba23417a30bb80c4da468eccc8cafee90fb5e5c65aa1` |
| 8 | 0.1004700668334961 | 32 | 0.849792816869 | 0.930029289742 | `12f10aabe2c5e00867fe113473ff1a51a0ab5edf2dd7a9583c5894a50edd842e` |

Stage zero merely confirms the restored state and takes no Newton step. Stages 2, 3, 5, 6, 7 and 8 have **actual backed-off targets**, not the original requested schedule. Predictors which exceed the unchanged 50 ppm trial error or .985 hard focal ceiling are rejected. In particular the first request .1004 has 185.522 ppm and focal quantity 1.00624; its .1003 backoff is accepted and repaired. Near the end the actual continuation steps shrink to roughly $10^{-5}$. Stage 7 at .10045942382812502 passes the forward gate after 32 steps. Stage 8 at .10047006683349614 has independent error .849792816869 ppm, below one ppm but **above the .75 ppm forward gate**, and the routine stops this branch there. This is an actual gate failure, not a run-time limit.

For the last state the independent RMS is $2.493071321354\times10^{-8}$, the maximum occurs at meridian coordinate 1.2728859504523562 and angle 1.2517283229146832, and the focal maximum is .9300292897420295 near meridian 1.2634428207895574. The angular mean log ratio has changed to .009542058299385 and the support/radius ratio to .455977728265208. Thus the actual fixed-radius path changes its two mean functions while developing additional curvature constraints; it is not a fixed-$g$ refinement. Its small continuation increments do not establish a geometric impossibility.

The computation used 2045.523 seconds and peak recorded memory 3491 MiB. Report SHA-256 `f08accc27fcb2caa209fa58e43ec4ef463267671d3d0f978b1346631272ad46a`; archive 16792194879 SHA-256 6525142ec0b81e0bc0f7e418946eeb368d25b58882d4366c84871672b7e2b8fe. This result keeps the existing large-displacement, true-image motion and continuous tube gaps open.

## 2026-12-14: additional true polar coefficients repair .107 and permit a .109 predictor

**Numerical evidence.** Run [49350180700](https://github.com/Rogerhu12/math-research-public/actions/runs/49350180700), source `bb90ebc4365e5a89dbad41a4f3816d627235b3f8`, keeps $M=48$ and 276 radial knots but raises the regular polar degree count from 10 to 14. The old higher coefficients are zero, so the restored .107 physical position and both checked derivatives are unchanged exactly. The physical first/second derivative step penalties are $3\times10^{-9}$ and $3\times10^{-11}$; the full mean functions remain free. There are 42,554 position variables. The independently assembled matrix, gradient and three actions agree to at most $2.388\times10^{-15}$.

After 40 accepted corrections the actual .107 chord has independent maximum $3.588536336451\times10^{-7}$, or **.358853633645 ppm**, and RMS $1.604545097644\times10^{-8}$. Its radius is 1.1614634848212406, focal quantity .9300053377910463, and support/radius .4581586846504046. It therefore passes the unchanged .75 ppm forward gate. State `cart-state-00.npz` has SHA-256 `4603d0efd690b5805074dc196ff99c207ab3b09d57915abfee2cc3765152e165`.

The true quadratic position predictor to .109 passes the existing trial gate with 31.18940687619 ppm and focal quantity .9509814897528043. The remaining computation time permits only 11 accepted corrections. The **actual .109** state then has independent maximum **1.441749247766 ppm**, RMS $5.363303577328\times10^{-8}$, radius 1.1675314342263237 and focal quantity .9300505186662053. Its last pre-step checks decrease through 2.39925, 2.19592, 1.95444 and 1.68760 ppm. It has not passed the forward gate, and the computation chunk ends before a new target. State `cart-state-01.npz` has SHA-256 `5b4f16e95e0283e1751bb5d319b7105d092240a9f00425d0873d69a8d1c2e03c`.

The .109 residual now contains substantial meridional frequencies 38–46 near .77 and mixed frequencies 32–44 near .62–.75, rather than only a missing polar coefficient. Its mean-profile logarithmic change .1869353190762429 and support/radius .4521319069741936 describe the changed actual geometry; these are not a fixed-metric error. Total computation 2410.792 seconds, peak recorded memory 7486 MiB, report `d92f5b2af31e6f74ce4e23074f704979a5ea2d95ea59bb751c8f1c78f4885ed1`; archive 16792844395 SHA-256 5b037e4c09901aa19be09ff7c61caa5a4b19c60f58d8b98ae0a9a29540a0e53a. Large material displacement and a genuine fixed-$g$ image-changing family remain open.

## 2026-12-14: the same complete frozen metric reaches .017014 ppm

**Fixed-input numerical refinement.** Run [49352806808](https://github.com/Rogerhu12/math-research-public/actions/runs/49352806808), source `10e300b42240d090e1aa0f1a9f6f27238e7b7033`, keeps the full angular-mean metric defined by source state `0fbf174bb67293f6a5348505347868b9a77c5534ae2cdf91bd69b7055dcc6da6`. Its source evaluator, two complete functions and original chord window **[.10197,.10403]** do not change. Exact insertion adds 17 radial knots in [.975,1.02], increasing 514 to 531, and zero padding increases the angular count from $M=40$ to $48$. The polar count stays 14. Raw coefficient discrepancy is $1.388\times10^{-17}$ and the checked zero, first and second jets differ by at most $5.552\times10^{-17}$, $2.812\times10^{-14}$ and $5.348\times10^{-11}$.

The 80,039-variable angular-moment matrix, gradient and three test actions agree with the direct assembly to at most $2.496\times10^{-15}$. With the declared step penalties $10^{-12},10^{-14}$, 32 accepted steps give independent maximum
$$
  1.7013848865831666\times10^{-8}
      = .017013848865831666\ \text{ppm},
  \qquad \mathrm{RMS}=6.45309292009749\times10^{-10}.
$$
The actual chord is .10299834269907264, radius 1.1491343441979327, focal quantity .8996809342606663 and support/radius .46813994177225027. The fixed chord window is satisfied.

This continues the **same full-source-$g$** sequence .335102, .200237, .083417 and .017014 ppm; it does not borrow the earlier four-parameter metric's separate solver-precision result. The final four independent maxima are all $1.701385\times10^{-8}$ to the shown precision, and hence the present space has stagnated above its declared $10^{-10}$ stopping target. The residual has a low frequency-two component of $1.118398883875\times10^{-8}$ near meridian 1.410806161870705, meridional frequencies 86–94 near .86, and mixed/angular frequencies 98–110 near .85–.90. These identify where a further change of approximation space is needed; extra unchanged-space iterations do not establish convergence.

The normal matrix has 132,694,295 nonzeros; total computation 1712.241 seconds and peak recorded memory 14,229 MiB. State `cart-state-00.npz` SHA-256 `ebaf3399a14b3c6bde4e54144955f100b24562049646578fb2d5dfb97bdadb60`, report `99e20017208016c1eac63f0b4f526af59115fe5508ef8762162d19e9f0b8e9bb`; archive 16793851510 SHA-256 cd76b0152c9d2c0b4a0c62a1146416da3b4e1fa1295153fbe03637eec31e63a6. This is still a small-displacement static input, with no continuous-tube or genuine motion certificate.

## 2026-12-14: actual reshaping restores focal room at the same chord and radius

**Numerical evidence of a different physical input.** Run [49352144049](https://github.com/Rogerhu12/math-research-public/actions/runs/49352144049), source `47da5b7c07bd404ac388c3a0c861e4903849d331`, restores the previous free-mean .107 state `d4e63758cef0a50ebd2d79f49844411970c68f0212ad80f5a8b884e7f79f344e`. Hold both its true chord **.107** and its actual radius **1.1612166335568723** fixed, at the existing radius tolerance $2\times10^{-9}$. Keep $M=48$, 276 radial knots, 10 polar terms and both full physical angular-mean functions free. Change the soft focal objective from .93 to .90, while the hard admissibility threshold remains .985. This changes the actual position in search of a more useful continuation input.

Forty accepted corrections give independent values
$$
 \text{Gram maximum}=4.640555313804943\times10^{-7}
                  =.4640555313804943\ \text{ppm},\qquad
 \text{RMS}=2.1305978397289063\times10^{-8},
$$
with the unchanged chord and radius. The actual focal quantity is **.9000050129196224**, down from .93000802109 in the restored input. The maximum absolute principal curvature is 3.8752674863210324 near meridian .8450014239722605, angle zero. The independent Gram maximum is near meridian .767976444881152 and angle .0859029241215959. The support/radius ratio is .4555220906967391.

The full mean functions have changed: the meridian log ratio is .17800109032804187 and the angular log ratio .0021292942861636803. This is therefore neither a frozen-$g$ refinement nor a mere comparison-metric change at fixed positions. It provides actual geometric room for a new continuation. The deliberately small stopping tolerance $10^{-12}$ prevented a premature stop after crossing one ppm; the run does not claim to have reached that tolerance. The final independent errors continue downward from .486359 and .475389 ppm to .464056 ppm.

State `cart-state-00.npz` SHA-256 `ab0abc805aed0bac4c97aea65e555d299480b20e523b8731492b7a2f0b12914e`, report `5c04e96a6d2b420222137d36e73ef46455e12866a1a33f65de9fb19dd54da2a5`; archive 16795210091 SHA-256 86eadefff4eaaad475cb2dbfbcf708af450b2ecb3e350ba69a7ada4dfc7325e3. Total 2011.239 seconds, peak recorded memory 7502 MiB. Continuous reach, macro displacement and genuine image change remain separate unfinished conditions.

后续固定半径、实际重塑后的继续计算见 [新笔记](R940-fixed-radius-continuation-after-actual-curvature-room-recovery.md)。
