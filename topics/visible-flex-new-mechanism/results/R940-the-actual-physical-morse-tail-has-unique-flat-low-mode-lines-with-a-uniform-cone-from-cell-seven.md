# R940 — The actual physical Morse continuation has unique flat low-mode lines, with an explicit uniform cone from cell 7 onward

## The result and its precise scope

For the positive Morse cells and physical joins specified below, each mode j=2,3 has a unique nonzero solution line that is smooth and flat at the finite outer accumulation radius. Write m=j², Λ=m(m−1), and p=r f_r in the physical radial variable. At the inner end of every cell n≥7 the flat line satisfies

\[
 {p\over f}=m+\Lambda A_n x_n,\qquad {4\over5}\le x_n\le {9\over10}.
\]

The backward map from the next such interval takes it strictly into this interval. It satisfies the stronger estimates

\[
 \left|{p_n\over f_n}-m-{27\over32}\Lambda A_n\right|
 \le 10^6 A_n^2,\qquad
 \left|{dx_n\over dx_{n+1}}\right|
 \le {10^6 A_n^2\over Q_n}<10^{-38},
\tag{1}
\]

where

\[
 Q_n={\lambda_{n+1}\over\lambda_n}{A_{n+1}^2\over A_n^4}>80000.
\tag{2}
\]

The constants use the physical state and actual join lengths. They do not follow by multiplying model-cell matrices without the scale changes.

This is a low-frequency infinite-tail theorem. It does not certify the earlier finite Magnus quadrature, its printed cut digits, an all-angular inverse or a finite nonlinear bending. In particular, a directed transfer through cells 3–6 and the first physical bridge is still needed to turn this theorem into rigorous numerical boundary intervals for the regular-polar lid.

## 1. Fixing the complete tail literally

Let d_n be the least nonsquare integer at least exp(n²), and set

\[
 A_n=d_n^{-1}(1+2d_n^{-4})^2,\quad B_n=d_n^{-9},
 \quad \rho_n(X)=A_n(e^{-X}-e^{-2X})-B_n .
\]

Put X_i=−log(3/2), let X_R be the larger zero of ρ_n, and define

\[
 r_{n,XX}=-\rho_n r_n,\qquad
 r_n(X_R)=1,\quad r_{n,X}(X_R)={A_n^5\over100},
 \quad X_o=X_R+{A_n^{-4}\over100}.
\tag{3}
\]

Use V_n=r_{n,X}, inner values r_i,V_i and outer values r_o,V_o. The physical cell is

\[
 r=s_n r_n(X),\qquad w=\lambda_n s_n V_n(X),\qquad
 {\lambda_{n+1}\over\lambda_n}
 =\exp\!\left(-[(n+1)^{5/2}-n^{5/2}]\right).
\tag{4}
\]

Here s_3 and λ_3 are set by the original first bridge as in the preceding physical-prefix result. The proof from cell 7 does not depend on their positive overall values. A constant change of radial units and a constant multiplier of w leave the height equation unchanged.

For 3≤n<200, keep exactly the already chosen wide joins:

\[
 s_{n+1}={s_n r_{o,n}\over r_{i,n+1}-A_{n+1}^2},
 \qquad \ell_n=s_{n+1}A_{n+1}^2.
\tag{5}
\]

If w_L,w_R are the analytic endpoint germs as functions of physical r, join by (1−S(t))w_L+S(t)w_R, t=(r−r_o)/ℓ_n.

For n≥200, now fix the previously unspecified proportionality constant and cutoffs:

\[
 \ell_n={r_{o,n}^{\rm physical}\over100}A_{n+1}^{12},
 \qquad s_{n+1}={r_{o,n}^{\rm physical}+\ell_n\over r_{i,n+1}}.
\tag{6}
\]

Take χ_L(t)=1−S(4t−1), χ_R(t)=S(4t−2), and χ_0=1−χ_L−χ_R. Then χ_0≥0 and its integral on [0,1] is 1/4. Define log w by its left value and

\[
 (\log w)'=\chi_L(\log w_L)'
           +\chi_R(\log w_R)'+C_n\chi_0,
\tag{7}
\]

where the unique C_n gives the exact right value. This preserves all endpoint jets. S is the same smooth step as in the prefix, extended by 0 and 1 outside [0,1].

The exact first bridge uses the exact original falling-germ integral. The Taylor/quad evaluation in the numerical prefix is an approximation to this input; its remainder is not supplied by this theorem.

## 2. Elementary uniform scales

For n≥7,

\[
 0<A_n<10^{-20},\quad .99 A_n^9\le B_n\le A_n^9,
 \quad .999e^{-n^2}\le A_n\le1.001e^{-n^2}.
\tag{8}
\]

Consequently A_(n+1)/A_n≤2e^(−2n−1). Convexity gives

\[
 \log Q_n\ge\log(.99)+2n^2-4n-2-\tfrac52(n+1)^{3/2}.
\]

The right side is increasing for n≥7: its derivative is
4n−4−(15/4)√(n+1)>0, and this derivative is itself increasing there.
At n=7 its exponential is .99 exp(68−40√2)>80000. This proves (2).

The scale ratios in (5) and (6) are at most 1+10 A_n. Thus the physical radii converge to a finite positive limit. On any one cell and its next join, choosing the fixed radial unit s_7 gives .99<r<1.01; in particular .8<r^(2m)<1.2 for m=4,9. Using these deliberately loose bounds avoids a dependence on the initial dimensional scale.

## 3. Controlled model-cell estimates

First set B=0 and let φ_m be the bounded solution at positive infinity, normalized to 1. With h(X)=e^(−X)−e^(−2X), it satisfies

\[
 \phi_m=1-mA T\phi_m,\qquad
 (Tv)(X)=\int_X^\infty(s-X)h(s)v(s)\,ds.
\]

For X≥X_i, the sup norm of T is at most M_0=33/16. The corresponding first-derivative integral norm is at most M_1=21/8. These follow directly by replacing h with e^(−s)+e^(−2s). Neumann series therefore converge absolutely throughout this domain.

The first coefficients are

\[
 F=-t+t^2/4,\quad F'=t-t^2/2,\quad
 G'=-t^2/2+5t^3/12-t^4/16,\qquad t=e^{-X}.
\]

At X_i,

\[
 F=-15/16,\quad F'=3/8,\quad G'=-9/256,\qquad
 {G'\over F'}-F=27/32.
\tag{9}
\]

The uniform remainders satisfy

\[
 |\phi_m-1-mAF|\le{(mA)^2 M_0^2\over1-mAM_0},
\quad
 |\phi_m'-mAF'-m^2A^2G'|
 \le{(mA)^3M_1M_0^2\over1-mAM_0}.
\tag{10}
\]

For the actual radius in (3), put T_R=X_R−X_i. The small root in t obeys
B/A≤exp(−X_R)≤2B/A, so

\[
 T_R\le9\log(1/A)\le10 A^{-1/8}.
\]

Its finite backward Volterra equation has operator norm at most
A M_0+B T_R²/2. The missing infinite tail contributes at most
4B(T_R+1) to the value and 4B to the derivative. Hence

\[
 \|r-\phi_1\|_\infty\le A^4,\qquad
 \|V-\phi_1'\|_\infty\le3A^5,\qquad
 .37A<V_i<.38A,\quad .99<r_i<1.01 .
\tag{11}
\]

For clarity, explicit majorants for the first two inequalities are

\[
 R_*={1+.01A^5 T_R\over1-AM_0-BT_R^2/2},\quad
 D_*={.01A^5T_R+BT_R^2R_*/2+4B(T_R+1)\over1-AM_0},
\]

and .01A^5+A M_1 D_*+B T_R R_*+4B for the derivative. Substitution of
T_R≤10A^(−1/8), B≤A^9 and A≤10^−20 proves D_*<A^4 and the derivative bound in (11). Every remaining term is a positive power of A, so checking the upper endpoint suffices.

The radius is positive. Its derivative is positive as well: on the negative-potential initial piece V is increasing and starts above .37A; on the positive-potential piece the backward formula gives V≥V(X_R)>0.

On the long outer ramp let L=.01A^(−4). Since −B≤ρ≤0, comparison with the constant-coefficient hyperbolic functions gives

\[
 1\le r_o\le1+.000151 A,\qquad
 .01A^5\le V_o\le .021A^5.
\tag{12}
\]

Indeed √B L≤.01√A, so the cosh and sinh estimates have ample strict slack.

## 4. Actual joins and the long-ramp amplification

The analytic germs used in a wide join remain positive and increasing. The left extension is less than 40000 A_(n+1)²/A_n of the preceding long-ramp length. The right extension in X is less than 9 A_(n+1). Equations (11)–(12), or their Volterra comparisons on these slightly extended intervals, therefore give throughout either join

\[
 .009\lambda_n A_n^5\le w\le .4\lambda_{n+1}A_{n+1},
 \qquad \ell_n\le1.01 A_{n+1}^2.
\tag{13}
\]

The right germ exceeds the left germ pointwise, so the wide convex blend is increasing. For a deep join, its endpoint log gap exceeds 1. The integral of its two germ log derivatives is at most 2002 A_(n+1)^11<.01. Thus C_n>0 in (7), and the joined w is increasing and obeys the same endpoint bounds. This also proves the required all-jet matching without assigning an arbitrary slope between endpoints.

Take the next inner state to be

\[
 f_{n+1}=1,\quad p_{n+1}=m+x\Lambda A_{n+1},
 \qquad .8\le x\le.9.
\]

In the true physical state

\[
 g=w(f_r-mf/r),\quad
 (f,g)_r=
 \begin{pmatrix}m/r&1/w\\-\Lambda w/r^2&-m/r\end{pmatrix}(f,g),
\tag{14}
\]

its right flux obeys

\[
 .28\Lambda\lambda_{n+1}A_{n+1}^2
 \le g_R\le .35\Lambda\lambda_{n+1}A_{n+1}^2.
\tag{15}
\]

Set v=f/r^m and z=r^m g. The join equations are
v_r=z/(w r^(2m)), z_r=−Λw r^(2m−2)v. By (13), their integrated resistance R and mass M satisfy

\[
 R\le {141 A_{n+1}^2\over\lambda_n A_n^5},\quad
 M\le .485\Lambda\lambda_{n+1}A_{n+1}^3,\quad
 MR\le70\Lambda\left(2e^{-15}\right)^5<10^{-24}.
\]

Also M|v_R|/|z_R|≤3A_(n+1). The elementary two integral inequalities
sup|v|≤|v_R|+R sup|z| and
sup|z|≤|z_R|+M sup|v| now give, with slack,

\[
 g_o\ge g_R/2,\qquad
 { |f_o| \over L_n g_o/\lambda_n}
 \le {1500\over\Lambda Q_n}
      +{100000 A_{n+1}^2\over A_n}<1/400.
\tag{16}
\]

This estimate allows the join value itself to be large. An assumption that f_o remains near 1 would be false for sufficiently deep wide joins.

At the old outer cell, (14) says
f_X=m(V_o/r_o)f_o+g_o/λ_n. Equations (12) and (16) imply f_X>0 and
|f_o|<.004 L_n f_X. On the long ramp f_XX=m(B−Ah)f, with coefficient between 0 and mB. Its integral remainder is bounded by mB L_n²/2<.00045 A_n. Backward propagation gives

\[
 f(X_R)<0,\quad
 |f(X_R)|\ge .99L_n f_X(X_o),\qquad
 \left|{f_X(X_R)\over f(X_R)}\right|\le 2/L_n=200 A_n^4.
\tag{17}
\]

## 5. The inner projective line and the 27/32 coefficient

Normalize u=f/f(X_R). Its actual terminal derivative in (17), the B term and the missing infinite end give

\[
 \|u-\phi_m\|_\infty\le A^3,\qquad
 \|u'-\phi_m'\|_\infty\le300A^4 .
\tag{18}
\]

These follow from the same Volterra inequalities as (11), replacing the boundary forcing .01A^5 T_R by 200A^4 T_R and the potential by mρ. Their displayed majorants are checked in the companion source.

For the B=0 comparison, write at X_i

\[
 X=\phi_1=1+AF+A^2e_X,\quad
 Y=\phi_1'/A=F'+AG'+A^2e_Y,
\]
\[
 U=\phi_m=1+mAF+A^2e_U,\quad
 V=\phi_m'/(mA)=F'+mAG'+A^2e_V.
\]

The remainder bounds imply

\[
 |e_X|\le9,\quad |e_Y|\le23,\quad
 |e_U|\le9m^2,\quad |e_V|\le23m^2.
\]

The ratio is mXV/(YU). In the polynomial

\[
 mXV-\left(m+{27\over32}\Lambda A\right)YU
\]

the constant and linear coefficients vanish exactly by (9). The absolute quadratic coefficient is below 20000; the sum of absolute higher coefficients is below 2,000,000. Also YU>1/3. Thus its projective error is at most 60001 A².

The perturbations (11) and (18) change this ratio by at most 1000 A³: use V_i u≥.36A, value-numerator error at most 301A^4+25A^5, and denominator error at most 2.63A^4+3.01A^5; the comparison ratio is below 10. This proves the first part of (1), with ample slack.

Since 27/32−4/5=7/160 and 9/10−27/32=9/160, the error divided by ΛA is smaller than the nearer cone margin. The image is strictly inside [.8,.9].

## 6. The physically normalized contraction

Equations (15)–(18) give the uniform true amplification

\[
 |f_n|\ge {\Lambda Q_n\over2000}\,|f_{n+1}|.
\tag{19}
\]

The exact determinant of the backward transfer in the physical (f,p) state is

\[
 \det T_{n+1\to n}
 ={\lambda_{n+1}\over\lambda_n}
   {r_{i,n}\over r_{i,n+1}}
   {V_{i,n+1}\over V_{i,n}}
 \le2{\lambda_{n+1}\over\lambda_n}{A_{n+1}\over A_n}.
\tag{20}
\]

The s_n factors cancel. This identity also follows directly from
det T=(r_left/r_right)(w_right/w_left), the self-adjoint Wronskian relation.

A projective derivative in p/f is det T/f_n² when f_(n+1)=1. Converting to x adds the further factor A_(n+1)/A_n. Combining (19)–(20),

\[
 \left|{dx_n\over dx_{n+1}}\right|
 \le {8\,10^6\over\Lambda^2}{A_n^2\over Q_n}
 \le {10^6 A_n^2\over Q_n}<10^{-38}.
\]

A bound based solely on Q_n^−2 would omit the changing physical state determinant and would not be the argument proved here.

## 7. Existence, all-order flatness and uniqueness

Backward images of the closed cones are nested nonempty compact intervals. The contraction proves that they determine exactly one line at each finite n. Choosing one nonzero amplitude and continuing the actual ODE supplies a nonzero global solution.

The forward amplitudes satisfy (19). Moreover

\[
 \sum_{k=7}^{n-1}\log Q_k
 ={2\over3}n^3-n^{5/2}+O(n^2).
\]

The field throughout a cell and its next join is bounded by a fixed constant times its inner amplitude, by the same Volterra and mass/resistance inequalities. Every fixed physical derivative adds at most exp(O_k(n^(5/2))): cell inversions use V≥.01A_n^5, and the joins have lengths of order A_(n+1)^2 or A_(n+1)^12 with fixed smooth cutoffs. Therefore every derivative tends to zero, because the negative cubic term in log amplitude dominates these costs.

The reference w is itself smooth and flat at the finite outer radius. For each fixed derivative order k, the deep-join estimate is a fixed polynomial in n and powers of A_n^−1 times λ_n; its exponent is −n^(5/2)+O_k(n²), which tends to negative infinity. The finite wide prefix does not affect this assertion.

Finally, two C¹ flat solutions would have constant self-adjoint Wronskian w(fh_r−f_rh). It tends to zero at the outer radius, so it vanishes identically. They are dependent. Thus the line constructed above is the unique flat line, not just one specially selected cone branch.

Zero extension across the outer flat annulus is C-infinity. This statement concerns each linear low-frequency height mode; it supplies neither a nonlinear family nor the all-angular inverse required elsewhere.

## 8. Reproducibility and the remaining finite prefix

The exact complete-tail parameters are frozen in computations/20261209-explicit-low-mode-infinite-morse-tail-and-directed-constants.json. The scalar verification script is scripts/r940_check_uniform_constants_for_the_actual_low_mode_infinite_morse_tail.py. It uses 256-bit directed Arb arithmetic for the explicit inequalities in this proof, and exact rational cancellation for the constant and first-order coefficients.

All 36 directed scalar checks returned successfully in run 48329805753, job 148394815980, triggered by 5834a72849b24edd6e6942521d551e92a331b524. The exact reduced lower bound for Q is enclosed near 91254.46203132955, strictly above 80000. Source blob: 6aa6d6dc3adafbfabc81b77f471fdccf8cba4cbf; configuration blob: f85f5edf78bdf661b2350cd118fbdc468a9d8f69. Configuration SHA-256: 8155938bf2fe53cc5d21ca6b6f1c40513b24da6d8be94c1fe23d8578fd38db2e. Output SHA-256: a0429ebfe3671fdd46958483eec2d1568696f2bd5c654857eebc211772d1b98a. Artifact 16297378599 is 3138 bytes, archive SHA-256 e2cd1ade51fce12094e5916789a21b058279672c58799c0023615fe897839233. Actual check runtime was .000732959 seconds; the native receipt also verifies source/config blobs against the triggering tree.

The analytic estimates above quantify all n≥7; the native job checks the reduced scalar bounds, not finitely many n as a substitute for that quantifier.

The actual infinite line lies between the two cone terminal data already used at depth 7 in the physical-prefix computation. The displayed finite-prefix agreement remains numerical until the finite transfer and initial-germ remainder are enclosed. The fixed-metric macroscopic closed family remains open.
