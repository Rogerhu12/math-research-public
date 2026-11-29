# R943. Exact R930 shoulders must amplify the prescribed cap motion even in world position

Let \(\tau\) be the *physical* R930 cap-amplitude parameter. Use a fixed closed substrip \(\overline\Omega=\overline I\times[0,L]\) of the upper, positive-axial, final descending main ramp, with \(.275<q=\theta(s)<.285\) in its interior and both endpoints in that same analytic range. Assume its exact original metric, the two prescribed physical rim motions with their true frames and strong spatial \(C^2\) convergence to the initial immersion as \(\tau\downarrow0\). Then
\[
          {\|F_\tau-F_0\|_{C^0(\overline\Omega)}\over \tau}
                        \longrightarrow+\infty .                    \tag{1}
\]
No time derivative, shape-operator derivative or prescribed time Hölder exponent is assumed. The numerator is a world displacement at fixed material coordinates and fixed physical chamber frame. It is not a quotient over rigid motions. This is stronger for exact fields than the failure of a bounded normalized gradient in R939. The proof uses the exact positive Gauss curvature on the island. R939's fully clamped approximate family with metric error \(O(\tau^{7/4})\) and position change \(O(\tau)\) remains an example at its stated positive error.

## What a bounded normalized world displacement would imply in the interior

Suppose that there were a sequence \(\tau\downarrow0\) with the numerator at most \(C\tau\). Adjoin a short open piece of the actual middle, using negative \(u\), where the displacement is \(O_{C^2}(\tau^2)\). On all compact angular substrips of this joined rectangle,
\[
       \|\nabla(F_\tau-F_0)\|_\infty^2=o(\tau).                       \tag{2}
\]
Indeed the second derivative difference is \(o(1)\) and the sup difference is \(O(\tau)\). One-sided Taylor differences on any available coordinate interval of length \(h\) bound the derivative by \(C\tau/h+Ch\|\nabla^2(F_\tau-F_0)\|_\infty\). Choose the smaller of a fixed available length and the square-root balancing length. This gives \(O(\tau+\sqrt{\tau\|\nabla^2(F_\tau-F_0)\|_\infty})\); the one-sided estimate works at the actual cap as well. Angular cutoffs below have support strictly inside \(I\).

Extract an \(L^\infty\) weak-star limit of \(V_\tau=(F_\tau-F_0)/\tau\). Expansion of the two exact metrics and (2) give, in distributions, all three infinitesimal isometry equations of R939 (1). The limit \(V\) vanishes in the open middle. On the shoulder in the original frame write \(V=X E_f+Y T+Z N\). The tangential variables \(x_1=X/H,\ y_1=Y/\cos\alpha\) obey
\[
 (H^2/\cos\alpha)(x_1)_u=-(y_1)_s,\qquad
 (y_1)_u=-{\alpha'\over k\cos^2\alpha}(H x_1)_s,\qquad
 k=\theta_s<0 .
\]
These equations hold across the mouth using the analytic extension there of the shoulder coefficients and the original zero limit on its negative side. More explicitly, the distributional strain equations were obtained across the *joined* physical chart. Replacing the original tangent coefficients by the one-sided analytic extension has zero effect: the difference is zero on \(u\ge0\), it and its trace vanish at the join, and \(V=0\) in \(u<0\). The identity \(a\,\partial_i V=\partial_i(aV)-(\partial_i a)V\) proves this without asserting a trace of \(V\). Smoothly extending the frame from the shoulder and eliminating its normal component near the mouth is legitimate since \(k\cos\alpha\ne0\). The first-order pair gives exactly the scalar operator R939 (2). The mouth is noncharacteristic, the interior is elliptic, and the finitely many radial analytic pieces are crossed with analytic coefficients from the next side and zero solution on the preceding open side. At these joins the same product-rule argument applies to the first-order pair: the normal derivative multiplies a continuous coefficient and the two extended fields already vanish on the previous side. Distributional Holmgren continuation, as detailed in R939, gives \(x_1=y_1=Z=0\) on the whole open \(\Omega\). We have obtained \(V=0\) in the entire interior without assuming a trace at \(u=L\). A limiting jump of the normal component at a flat cap is not excluded by this linear argument alone.

## True positive curvature prevents that jump at bounded position slope

Use \(r=L-u\) near the cap and denote the actual axial Cartesian height by \(y(s,r)=F_\tau(s,L-r)\cdot e_Y\), with \(y_0=B+p_r(L-r)\). Write \(H=1+k d(L-r)\), \(H_u=k\sin\alpha\), \(a_r=\cos\alpha\,\alpha'(L-r)\), \(U_0=\cos\alpha(L-r)\) and \(v_0=\sin\alpha(L-r)\). The symbol \(a_r\) denotes the positive density factor, not a differentiation in \(r\). Select a compactly supported nonnegative smooth angular weight \(\omega\) in \(I\), of integral one, and use brackets for this fixed weighted average. On the relevant compact angular interval \(-H k\) is uniformly bounded above and below by positive constants, together with the necessary smooth angular coefficients. Choose \(r_1>0\) fixed and small so that \(v_0>.9\) throughout \([0,r_1]\).

Orient the actual normal continuously from the initial upper positive shoulder. For all small phases \(N_Y=N\cdot e_Y>1/2\) on this strip by strong \(C^1\) closeness. In \(0<r<r_1\) the Gauss curvature is strictly positive. The original coordinate second form is negative definite there. At one interior location the actual one has the same sign by strong \(C^2\) closeness, and it keeps that sign throughout the connected interior since its determinant is strictly positive for any exact solution. The covariant Hessian of the linear height is the actual second form times \(N_Y\). Thus \(A=-\nabla_g^2 y\) is positive definite for \(r>0\), extending positively semidefinitely to the end. Its two diagonal entries in \((s,r)\) coordinates are
\[
      A_{rr}=-y_{rr},\qquad
      A_{ss}=-y_{ss}+(H_s/H)y_s+H H_u y_r .
\]
The final sign follows from \(\Gamma^r_{ss}=-H H_r=H H_u\). Conjugate this symmetric matrix by \(\operatorname{diag}((-Hk)^{-1/2},1)\) to form the positive matrix \(A_*\). By the exact Gauss equation its determinant is
\[
            \det A_*={(-H k a_r)N_Y^2\over -Hk}=a_r N_Y^2.          \tag{3}
\]
This is where a small unmeasured error in the metric components would be inadequate.

Put \(U(r)=-\langle y_r\rangle\). Then \(U'=\langle(A_*)_{rr}\rangle\ge0\). The true cap radial tangent gives \(U(0)=\langle\sin q\,\sin(\tau P(q))\rangle\ge0\). The angular diagonal satisfies
\[
               \langle(A_*)_{ss}\rangle=v_0 U+E,\qquad |E|\le C_1\tau .
\]
To verify the error, set \(\eta=y-y_0\) and \(b=\omega/(-Hk)\). Since \(y_0\) is independent of \(s\), its two angular terms vanish and the two remaining derivative terms integrate to
\[
         \int_I b[-\eta_{ss}+(H_s/H)\eta_s]\,ds
          =\int_I[-b_{ss}-(b H_s/H)_s]\eta\,ds .
\]
The bracket has uniformly bounded \(L^1\) norm on the support for \(0\le r\le r_1\); the \(C^0\) hypothesis gives the claimed bound. This estimate uses no derivatives of the **normalized** displacement.

For positive two-by-two matrices \(\sqrt{\det}\) is concave and homogeneous. For example diagonalize \(A^{-1/2}B A^{-1/2}\) and use \(1+\lambda_1+\lambda_2+\lambda_1\lambda_2\ge(1+\sqrt{\lambda_1\lambda_2})^2\), then pass from positive sums to the integral. Thus \(\det\langle A_*\rangle\ge a_r\langle N_Y\rangle^2\). Dropping the negative square of its averaged mixed entry gives the genuine necessary inequality
\[
                  (v_0 U+C_1\tau)U'\ge a_r\langle N_Y\rangle^2.      \tag{4}
\]
All signs here rely on the actual positive island and the selected outward height. Arbitrarily shedding signed Gauss area into the flat disk would not satisfy (3).

In exact unit radial and orthogonal angular coordinates
\[
            N_Y=\sqrt{1-y_r^2-y_s^2/H^2}.
\]
Near \((y_{0,r},y_{0,s}/H)=(-U_0,0)\) the square root is uniformly smooth since \(v_0>.9\). Taylor expansion and (2) therefore give uniformly in \(r\)
\[
     \langle N_Y\rangle^2=v_0^2+2U_0(U_0-U)+o(\tau).               \tag{5}
\]
In particular the angular-square error is genuinely \(o(\tau)\); no \(O(\tau)\) bound for an individual first derivative was used. Also \(U_0 U_0'=a_r v_0\). From (4)–(5), enlarging a fixed \(B_1>0\) and using \(U'\ge0\), there is a number \(\epsilon_\tau\to0\) such that
\[
  (U+B_1\tau)U'\ge U_0U_0'+c_r(U_0-U)-\epsilon_\tau\tau a_r,
       \qquad c_r=2a_r U_0/v_0\ge0 .
\]
Set \(S=(U+B_1\tau)^2-U_0^2,\ D=U+B_1\tau+U_0>0\). Since \(U-U_0=S/D-B_1\tau\), it follows that
\[
             S'+(2c_r/D)S\ge-2\epsilon_\tau\tau a_r,\qquad S(0)\ge0 .
\]
The nonnegative coefficient is bounded by \(4a_r/v_0\). The integrating factor, or its positive forward kernel bounded by one, gives \(S(r)\ge-2\epsilon_\tau\tau\int_0^r a_z\,dz\). The integral is exactly \(1-v_0=U_0^2/(1+v_0)\). Taking the nonnegative square root yields throughout this fixed interval
\[
                     U(r)\ge U_0(r)-B_1\tau-O(\epsilon_\tau\tau)U_0(r).          \tag{6}
\]
The constants may depend on the hypothesized finite \(C^0/\tau\) bound and on the chosen angular weight. They do not depend on the phase subsequence.

At \(r=0\) one has \(\langle y-y_0\rangle=-\tau\langle G_1(E)\rangle+O(\tau^3)\), with \(G_1(E)>1.12\) by R939's actual cap integral. The radial derivative of this averaged change is \(U_0-U\). Integrating (6) produces
\[
  \langle y-y_0\rangle(r)\le-\tau\langle G_1(E)\rangle+B_1\tau r+o(\tau).
\]
Choose a *fixed* \(0<r_2\le r_1\) with \(B_1 r_2<\langle G_1(E)\rangle/4\). On the whole interior interval \(r_2/2<r<r_2\) the normalized mean is at most \(-\langle G_1(E)\rangle/2\) at sufficiently small phases in the sequence. Testing against any nonzero nonnegative smooth radial function supported there contradicts the zero \(L^\infty\) weak-star limit proved in the first section. This proves (1).

There is a useful spatial consequence independent of the chosen time clock. If \(a_\tau=\|F_\tau-F_0\|_{C^0(\overline\Omega)}\), then \(a_\tau/\tau\to\infty\) and \(a_\tau\to0\). Apply the first section with normalization \(a_\tau\) instead: the Taylor interpolation estimate is \(o(a_\tau)\) for the squared gradient, and the actual mouth displacement is \(o(a_\tau)\). Every subsequential weak-star limit of \((F_\tau-F_0)/a_\tau\) on the open positive strip is again zero. The normalized profiles have sup norm one on the closure and cannot form a relatively compact set in the uniform topology there. In particular this precise input cannot realize an exact branch whose restrictions to the strip all lie in a single fixed finite-dimensional vector space of Cartesian displacement profiles. A fixed nonlinear continuum representation need not be finite-dimensional in this sense.

The result gives no universal power-law lower bound beyond (1), and it does not resolve the existence of a strongly \(C^2\)-continuous family with unbounded relative interior amplification and spatial concentration. It uses the original R930 metric through its curvature, the actual mouth data, and the actual nonzero positive-side cap translation. A finite positive-tolerance experiment or a different choice of rim motions is a distinct question.
