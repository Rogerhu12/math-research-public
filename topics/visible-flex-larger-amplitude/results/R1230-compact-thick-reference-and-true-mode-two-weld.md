# R1230. A compact thick closed reference with the actual symmetric-band mode-two weld

**Proved, at the infinitesimal level.** For the actual R1228 values \(f_0\) and \(L=37/20\), there are smooth closed rotational references with the exact flat cylinder \(ds^2+f_0^2dq^2\) of width \(L\), two real regular polar caps, diameter below \(3.60\), and reach above \(0.41\). One complete nonzero \(m=2\) infinitesimal bending matches the symmetric band's full linearized second form at both real interfaces. It is obtained from a specified meridian, a regular pole condition, and a unique transverse scalar root; neither a finite radial cutoff nor a formal polar state is used.

All pointwise second-form norms below are operator norms in the physical orthonormal tangent frame. The same calculation gives a serious size cost: per unit band amplitude the full physical second-form variation has norm comparable to \(\epsilon^{-2}\). Thus this result does **not** provide a macroscopic finite fixed-metric motion, an admitted R1228 nonzero-amplitude cap, or a uniform finite-amplitude continuation radius. The design parameters below are chosen once before freezing the metric. Varying them is not an isometric movie.

## 1. The full physical equations and the correct band condition

Let \(s\) increase from the upper flat mouth toward its pole. Define the real meridian by
\[
 f_s=-\sin\phi,\qquad Z_s=\cos\phi=:a,\qquad \phi_s=\kappa.
 \tag{1}
\]
At the mouth \(f=f_0,\phi=0,Z=L/2\). With the inward normal convention of R1229,
\[
 N_0=a/f,\qquad L_0=\kappa,\qquad M_0=0.
 \tag{2}
\]
Thus the actual principal-curvature bounds are \(|\kappa|\le1/\rho\) and \(a/f\le1/\rho\). A bound on the transformed spectral potential alone is not a curvature certificate.

Put
\[
 d\tau/ds=a/f^2,\qquad
 \mathcal P=\kappa f^3/a^3.
\]
The regular scalar shape mode of frequency \(m\) satisfies
\[
 Y_{\tau\tau}=m^2\mathcal P Y.
\]
A version without a Riccati singularity is
\[
 Y_s=\frac{ma}{f^2}Q,\qquad
 Q_s=\frac{m\kappa f}{a^2}Y,\qquad Q=Y_\tau/m.
 \tag{3}
\]
Together, (1) and (3) are the complete finite-meridian trajectory. On a spherical core the pole is treated exactly below.

For comparison, where \(Y\ne0\), the useful dimensionless quantity is
\[
 S=\frac{fY_s}{mY}=\frac{aQ}{fY}.
\]
It obeys
\[
 S_s=\frac{\sin\phi\,S-mS^2}{f}
       +\frac{\kappa(m-\sin\phi\,S)}{\cos\phi}.
 \tag{4}
\]
The equivalent scalar equation in physical arclength is
\[
 Y_{ss}+\left(\kappa\tan\phi-\frac{2\sin\phi}{f}\right)Y_s
       -\frac{m^2\kappa}{f\cos\phi}Y=0.
 \tag{5}
\]

The band condition here is the one for the **symmetric two-clock band**, not the R1225 specialization \(q_1=u\). At the round member, choose \(p=\sigma\sin2u\) and
\[
 q_1=u+\frac{L}{2f_0}p,\qquad
 q_0=u-\frac{L}{2f_0}p.
\]
The actual band formula gives, to first order at its upper mouth,
\[
 \delta N=-\frac{L}{2f_0^2}p_u,\qquad
 \delta M=-p/f_0,\qquad \delta L=0.
 \tag{6}
\]
For the normalized variables \(b=f_0\delta N\), \(z=f_0^2\delta M\),
\(y=a^2b\), \(r=a^2z\), the identity \(y_\tau=r_q\) converts (6), at \(m=2\), into
\[
 Y_s(0)=\frac{2}{L}Y(0),
 \quad\hbox{equivalently}\quad S(0)=f_0/L.
 \tag{7}
\]
We normalize \(Y(0)=1\), so \(Q(0)=f_0^2/L\). This is an actual positive Robin condition. The Dirichlet condition \(Y(0)=0\) would be the wrong interface for this symmetric band.

## 2. A complete meridian with a small inner negative-curvature pocket

Fix
\[
 \rho=21/50,\qquad k=1/\rho,\qquad T=|\log\epsilon|,
 \quad 0<\epsilon<1.
\]
The final proof takes one sufficiently small positive \(\epsilon\), then freezes it. Fix the specific step
\[
 \eta(t)=
 \frac{\int_0^t\exp[-1/(v(1-v))]\,dv}
      {\int_0^1\exp[-1/(v(1-v))]\,dv},\qquad 0\le t\le1.
\]
It is smooth, increasing, flat at both ends, and satisfies
\(\eta(1-t)=1-\eta(t)\). Its derivative increases up to \(1/2\) and decreases from \(1/2\) to \(1\); this last property is used in Section 8.

The following are actual arclength segments, in their stated order.

1. Start from the flat mouth with \(\kappa=0\). Over length
   \(\sigma_0=\rho\epsilon^6\), set
   \(\kappa=k\eta(s/\sigma_0)\). Then keep \(\kappa=k\) until \(a=\epsilon\).
   This is a smooth flat-end ramp followed by a circular meridian arc.
2. Over length \(\sigma_1=\rho\epsilon^6\), use
   \(\kappa=k[1-2\eta(t)]\), \(0\le t\le1\).
   Its integral is zero, so the two endpoint angles agree. The maximum
   angle inside differs by \(O(\epsilon^6)\), and \(a\ge\epsilon/2\)
   for small \(\epsilon\). This replaces the jump from \(+k\) to \(-k\).
3. Keep \(\kappa=-k\) until \(a=\delta\), where \(\delta>\epsilon\)
   will be determined by a real scalar equation.
4. Over length \(\sigma_2=\rho\delta^8\), use
   \(\kappa=-k[1-\eta(t)]+\kappa_c\eta(t)\).
   Choose \(\kappa_c\) so that at this segment's endpoint
   \[
     \kappa_c=a_e/f_e. \tag{8}
   \]
   Then continue with the constant \(\kappa=\kappa_c\) spherical core
   until the pole.

The equation in (8) is part of the construction, not an independent match left unpaid. At zero transition length its solution is \(\kappa_c=\delta/f_\delta\). The endpoint map and its first derivatives are smooth, and its derivative with respect to \(\kappa_c\) in \(a_e/f_e-\kappa_c\) is \(-1+O(\sigma_2)\). On a fixed interval around \(\delta/f_\delta\) it therefore has a unique solution for small \(\delta\), with
\[
 \kappa_c=\delta/f_\delta+O(\delta^8),\quad
 a_e=\delta+O(\delta^8),\quad f_e=f_\delta+O(\delta^8).
 \tag{9}
\]
Its derivative with respect to \(\delta\) is bounded. This transition keeps
\(-k\le\kappa\le k\), and all junctions are smooth because \(\eta\) is flat at its ends.

On the outer constant-positive arc,
\[
 f=F_\epsilon+\rho a,\qquad
 F_\epsilon=f_0-\rho+O(\epsilon^{12}).
 \tag{10}
\]
After the short sign transition, the constant-negative arc has
\[
 f=G_\epsilon-\rho a,\qquad
 G_\epsilon=F_\epsilon+2\rho\epsilon+O(\epsilon^6).
 \tag{11}
\]
Both constants stay in one fixed compact positive interval. For the roots constructed below, \(0\le\phi<\pi/2\) away from the pole, \(f\) is nonincreasing, and \(Z\) is strictly increasing. In particular the negative-curvature pocket does not create a neck with growing radius.

The spherical core in step 4 is exact: (8) gives \(f=\cos\phi/\kappa_c\) on it. It reaches a genuine smooth pole. Its regular mode is
\[
 Y(\phi)=Y_e
 \left[\frac{\sec\phi+\tan\phi}
              {\sec\phi_e+\tan\phi_e}\right]^{-m},
 \qquad S\equiv-1.
 \tag{12}
\]
Thus the exact pole boundary condition at the end of step 4 is
\[
 E_\epsilon(\delta):=Q_e+f_eY_e/a_e=0.
 \tag{13}
\]
No condition is imposed at a numerical approximation to the pole.

## 3. Uniform near-horizontal expansions

This section proves the estimates used to select \(\delta\), including their first derivatives. Only a fixed mode is considered here; constants in this section may depend on \(m\). No estimate uniform in unbounded angular frequency is claimed.

On a constant-curvature arc write \(\kappa=\sigma/\rho\), \(\sigma=\pm1\), and
\[
 f=F+\sigma\rho a,\qquad b_*=\sqrt{1-a^2}.
\]
Equation (5), in the coordinate \(a\), is exactly
\[
 Y_{aa}+
 \left[-\frac{1}{a(1-a^2)}+\frac{2}{\kappa f}\right]Y_a
 -\frac{m^2}{\kappa f\,a(1-a^2)}Y=0,
 \qquad
 Q=-\frac{\kappa f^2b_*}{ma}Y_a.
 \tag{14}
\]
Put \(M=m^2\) and \(c_F=\rho/F\). Two real fundamental solutions can be normalized as
\[
 \begin{aligned}
 v_\sigma(a;F)
 &=1-\sigma M c_Fa
   -\tfrac12M(M-1)c_F^2a^2\log a+O(a^3(1+|\log a|)),\\
 w_\sigma(a;F)&=a^2+O(a^3).
 \end{aligned} \tag{15}
\]
The coefficient of the nonlogarithmic \(a^2\) term in \(v_\sigma\) is set to zero by adding a multiple of \(w_\sigma\). The remainders in (15) can be differentiated twice, reducing the power of \(a\) accordingly. They are uniform for \(F\) in the compact interval from (10)-(11), and also after one derivative in \(F\).

For completeness these facts follow from a direct regular-singular construction. Substitute \(w=a^2h(a)\), \(h(0)=1\), in (14). The recurrence for the analytic coefficients of \(h\) has nonzero denominators \(n(n+2)\) at positive degree, and a geometric majorant gives a common convergence radius on that compact parameter interval. A second solution is obtained by reduction of order,
\(w(a)\int^a \exp(-\int P)/w^2\,da\), where \(P\) is the coefficient of \(Y_a\). The integrand is \(a^{-3}\) times a uniformly analytic function. Its three exceptional primitive terms are \(a^{-2},a^{-1},\log a\). Multiplication by \(w\), followed by the stated normalization, gives (15) and its differentiated bounds. Substitution of the coefficients of \(a^{-1}\) and \(a^0\) in (14) gives precisely the displayed linear and logarithmic coefficients.

The corresponding flux expansions are
\[
 \begin{aligned}
 Q(v_\sigma)
 &=\frac{mF}{a}+\sigma m(M-1)\rho\log a
       +\frac{\sigma m\rho(M+3)}2
       +O(a(1+|\log a|)),\\
 Q(w_\sigma)&=-\frac{2\sigma F^2}{m\rho}+O(a).
 \end{aligned} \tag{16}
\]
The remainder in the first line has first derivative
\(O(1+|\log a|)\); the second has bounded first derivative. These estimates, rather than just the leading logarithm, will be used at \(a=\delta\).

Launch (3) from the actual mouth with (7). On the nonnegative-curvature ramp and outer positive arc, \(Y,Q>0\). The outer expansion has the form
\[
 Y=A_\epsilon v_+(a;F_\epsilon)
       +B_\epsilon w_+(a;F_\epsilon),
 \tag{17}
\]
where \(A_\epsilon\) is bounded above and below by positive constants and
\(B_\epsilon\) is bounded. Indeed the initial ramp converges to zero length, solutions depend continuously on it on each fixed compact outer arc, and (15) then defines these two coefficients continuously. Positivity and increase of \(Y\) on that arc force \(A_\epsilon>0\); its limit is positive.

Transfer (17) through step 2 to the negative arc and write
\[
 Y=A^-_\epsilon v_-(a;G_\epsilon)
       +B^-_\epsilon w_-(a;G_\epsilon).
\]
At \(a=\epsilon\), the determinant of the \((Y,Q)\) basis is
\(2G_\epsilon^2/(m\rho)+O(\epsilon)\), bounded away from zero. Equations (15)-(16), with the common true interface radius, give
\[
 A^-_\epsilon=A_\epsilon+O(\epsilon),\qquad
 \frac{B^-_\epsilon}{A^-_\epsilon}
   =-M(M-1)\frac{\rho^2}{G_\epsilon^2}T+O(1).
 \tag{18}
\]
These coefficients are independent of \(\delta\).

Here the short smooth sign transition is fully included. On it,
\(a\ge\epsilon/2\), \(Q=O(\epsilon^{-1}+T)\), and \(Y=O(1)\).
Equations (1),(3) show that its changes relative to a zero-length junction cost \(O(\epsilon^6)\) in geometry and \(Y\), and \(O(\epsilon^4)\) in \(Q\). The resulting change in the finite basis coefficients of (18) is bounded and tends to zero. Hence it does not alter the logarithmic term or the estimates in (18).

## 4. The transverse pole root and the full positive trajectory

Take \(m=2\). Define the explicit root window
\[
 I_\epsilon=
 \left[\frac{G_\epsilon}{8\rho T},
       \frac{G_\epsilon}{2\rho T}\right].
 \tag{19}
\]
For all sufficiently small \(\epsilon\), this interval lies in
\(\epsilon<\delta<a_0\), where the common expansions above hold.

First omit only the very short step 4 and form its unsmoothed terminal expression
\(\widehat E=Q(\delta)+f_\delta Y(\delta)/\delta\).
Using (15)-(18) yields, uniformly for \(\delta\in I_\epsilon\),
\[
 \frac{\widehat E}{A^-_\epsilon}
 =\frac{3G_\epsilon}{\delta}-12\rho T
      +O(\log T+T\delta+1),
 \tag{20}
\]
and
\[
 \frac{\partial_\delta\widehat E}{A^-_\epsilon}
 =-\frac{3G_\epsilon}{\delta^2}
      +O(T+\delta^{-1}+|\log\delta|).
 \tag{21}
\]
For example, the fast branch contributes \(B^-Q(w_-)\) to the constant
\(-12\rho T\). Its \(a\)-derivative costs \(O(T)\). Its contribution to
\(fY/a\) is \(O(T\delta)\), with derivative \(O(T)\). The slow logarithm contributes \(O(\log T)\), with derivative \(O(\delta^{-1})\). All remaining terms have the bounds displayed in (20)-(21). Thus there is no nonuniform \(a^2\log a\) remainder hidden at the scale \(a\sim T^{-1}\).

Restore step 4 and its exact spherical core match. Throughout that transition,
\(a\asymp\delta\), \(Y=O(1)\), \(Q=O(\delta^{-1}+T)\).
Its length is \(\rho\delta^8\). The changes in \(Y\) and geometry are
\(O(\delta^8)\), the change in \(Q\) is \(O(\delta^6)\), and the change in
\(fY/a\) is \(O(\delta^6)\). The same equations and the bounded derivative of
\(\kappa_c\) give errors tending to zero after one \(\delta\)-derivative
(for instance \(O(\delta^4)\) suffices). Consequently (20)-(21) hold for the actual \(E_\epsilon\) in (13).

At the lower endpoint of (19) the leading expression in (20) is
\(12\rho T>0\), and at its upper endpoint it is \(-6\rho T<0\).
The error is \(O(\log T)\). Equation (21) is strictly negative on the whole interval for large \(T\). There is exactly one real root there, and it is transverse:
\[
 \delta(\epsilon)=
 \frac{G_\epsilon}{4\rho T}
 \left(1+O\left(\frac{\log T}{T}\right)\right),\qquad
 \partial_\delta E_\epsilon\ne0.
 \tag{22}
\]
This defines the actual finite metric input after fixing \(\epsilon\).

The trajectory is genuinely pole regular and has no skipped zero of \(Y\).
On the negative arc,
\[
 Y/A^-_\epsilon=1+O(\delta)+O(T\delta^2)
\]
uniformly for \(\epsilon\le a\le\delta(\epsilon)\), so \(Y\) remains positive.
It was positive on the whole outer ramp and positive arc; the two short smooth transitions preserve it. The exact core solution (12) is positive until it tends to zero at the pole. In particular solving (13) has not selected a branch across a Riccati pole.

For each fixed other frequency the same calculation is available, with its own low-order boundary condition and constants. At this stage it does **not** give a uniform statement for modes growing with \(T\), a nonlinear return inverse, or any finite closed deformation. Those are distinct obligations.

## 5. Actual closed reference and its global reach

Reflect the upper meridian to obtain the lower cap and keep the exact middle cylinder of radius \(f_0\) and width \(L\). Because the first ramp is flat at its starting end, the reference surface and metric join smoothly to that cylinder. The last segment is a genuine spherical pole. The meridian has \(f>0\) before the pole and \(Z_s>0\), and \(\phi\in[0,\pi/2)\), so the surface of revolution is one closed embedded sphere.

For small \(\epsilon\), its actual principal curvatures satisfy
\[
 |L_0|\le1/\rho,\qquad |N_0|\le1/\rho.
 \tag{23}
\]
The first bound is built into the controls. In the initial short ramp,
\(N_0=1/f_0+o(1)<1/\rho\). On the outer constant-positive arc it decreases:
\((\log N_0)_s=-\kappa\tan\phi+\sin\phi/f\), and
\(\kappa=1/\rho>N_0\).
On the small inner pieces \(a\le C\delta\), \(f\) is bounded away from zero,
and hence \(N_0\le C\delta\). On the spherical core \(N_0=\kappa_c\).
The middle cylinder has curvatures \(0,1/f_0\). These checks cover every point, including both smoothing transitions and both poles.

The cap height is \(\rho+O(\delta)\), and its maximal radius is \(f_0\).
More precisely, the negative arc costs \(O(\rho\delta^2)\) in height, while the spherical core costs
\[
 \kappa_c^{-1}(1-\sin\phi_e)=O(\delta).
\]
The positions and normals converge uniformly to those of
\[
 \Sigma_*=\partial(K+\rho\overline B),\qquad
 K=\{x_1^2+x_2^2\le(f_0-\rho)^2,\ |z|\le L/2\}.
 \tag{24}
\]
The limit has a cylindrical side, rounded quarter-circle meridians and two flat faces. It is \(C^{1,1}\) and has reach at least \(\rho\). The convergence is \(C^1\) under, for example, their common radial parametrizations: the small inner pieces and the spherical core have slopes tending uniformly to zero, and the outer arcs and normals converge to the explicit rounded meridian.

Here is the two-point fact needed to transfer the reach without asserting that negative curvature preserves convexity. Suppose closed \(C^2\) embedded surfaces converge in \(C^1\) to a compact \(C^{1,1}\) surface of reach at least \(\rho\), and their second forms have operator norm at most \(1/\rho\) in the induced orthonormal tangent frames. Then their reach has lower limit at least \(\rho\). To prove the needed conclusion, assume an ordered-pair inequality with radius \(\rho-\gamma\), \(\gamma>0\), fails along a sequence:
\[
 2|N_p\cdot(q-p)|>|q-p|^2/(\rho-\gamma).
 \tag{25}
\]
If the pair distance stays positive, \(C^1\) convergence contradicts the true \(\rho\)-ball inequality on the limit. If the pair distance tends to zero, use uniform local graph charts supplied by that convergence. On the shrinking segment in a chart about \(p\), the graph slopes tend uniformly to zero. The curvature bound gives graph Hessian norm at most \((1+o(1))/\rho\). Taylor's formula along the straight projected segment then bounds the left ratio in (25) by \((1+o(1))/\rho\), another contradiction. This covers every ordered pair. Finally that ball inequality implies reach at least \(\rho-\gamma\): for \(x=p+tN_p\), \(|t|<\rho-\gamma\), expand \(|x-q|^2\) and obtain \(p\) as its unique nearest foot. Compactness and normality at a closest point complete the argument.

Applying this fact to (23)-(24) proves reach \(\ge\rho-o(1)\) for the actual closed smooth references. It is a global normal-chord conclusion, not merely a curvature radius.

Their limiting diameter is exactly
\[
 D_*=\sqrt{4(f_0-\rho)^2+L^2}+2\rho.
 \tag{26}
\]
The fully read R1228 certificate has \(f_0<1.43\). Thus \(f_0-\rho<1.01\), and
\[
 4(1.01)^2+(1.85)^2=7.5029<(2.74)^2.
\]
Consequently \(D_*<3.58\). Fix one sufficiently small \(\epsilon>0\), after all the preceding strict conditions, to obtain simultaneously
\[
 D<3.60,\qquad \operatorname{reach}>0.41.
 \tag{27}
\]
No asymptotic surface is counted as the actual example. The finite positive \(\epsilon\), its unique finite root (22), all three smooth transition lengths, and the genuine spherical poles define the reference being asserted.

## 6. The global infinitesimal bending really matches both caps

The actual linear shape reconstruction for a radial mode, in the chosen normal convention, is
\[
 \delta N=\frac{Y}{af}\cos mq,\qquad
 \delta M=\frac{Q}{f^2}\sin mq,\qquad
 \delta L=-\frac{\kappa Y}{a^2}\cos mq.
 \tag{28}
\]
It is the linearization of the full Gauss--Codazzi variables of R1229. In particular the last component is not omitted when checking curvature.

At the upper mouth, \(a=1,\kappa=0\), and (7) gives the required ratio of \(\delta M\) to \(\delta N\). Multiplying the scalar mode normalized by \(Y(0)=1\) by \(-L/f_0\) gives exactly (6) for \(p=\sin2u\). On the entire flat band the derivative of its exact symmetric construction supplies the corresponding tensor; its mixed component is constant along the rulings and its angular component is affine in the transverse coordinate. The lower cap is the transform under the actual end-exchange
\(A(x,y,z)=(-y,x,-z)\). The \(m=2\) quarter-period sign and the meridian reversal give exactly the lower mouth's tensor and frame orientation. Thus both seams, not only one scalar boundary ratio, match.

On the spherical core, (12) makes the tensor (28) continuous and regular in polar Cartesian coordinates. For \(m=2\) its limiting tensor is a constant trace-free symmetric Cartesian tensor; this is the differential of the positive-pole center family (13) of R1229. The reference metric and tensor are smooth elsewhere. They satisfy the linearized Gauss--Codazzi identities globally, including the flat ends.

To obtain the actual global infinitesimal embedding field, express the linearized moving-frame rotation equation in the ambient trivialization of the reference sphere. Its right-hand side is the continuous one-form determined by (28). It is closed by the linearized Gauss--Codazzi equations, and is closed across the two pole points by the Cartesian limits and shrinking-loop integration. On the simply connected closed sphere it integrates to a single rotation field. The linearized torsion identity then makes its cross-product with \(dF_{\rm ref}\) a closed vector-valued one-form, which integrates to one global \(C^2\) infinitesimal bending field. Its band mixed second-form variation is nonzero. It therefore is not an ambient infinitesimal rigid motion.

This reconstructs the infinitesimal field on the actual closed reference. It is not a proof that this field integrates to a finite isometric deformation.

## 7. The full physical amplification and what it does not buy

There is a fixed positive lower and upper bound for \(A_\epsilon\) in (17).
At the end of the outer constant-positive arc, \(a=\epsilon\),
\(f\to f_0-\rho\), \(\kappa=1/\rho\), and \(Y\to A_\epsilon>0\). Formula (28) gives
\[
 |\delta N|\asymp\epsilon^{-1},\qquad
 |\delta M|\asymp\epsilon^{-1},\qquad
 |\delta L|\asymp\epsilon^{-2}
 \tag{29}
\]
at suitable actual angular points. In particular the complete physical second form, rather than just a normalized mode, has the lower bound
\[
 \|\delta II\|_\infty\ge c\epsilon^{-2}.
\]
The same equations give an upper bound \(C\epsilon^{-2}\) on the entire closed reference: on both constant-curvature arcs \(Y=O(1)\) and
\(Q=O(a^{-1}+T)\); the smooth junction has \(a\ge\epsilon/2\); on the terminal core (12) gives bounded physical tensor of size \(O(T)\). The band and initial ramp have bounded modal data. Thus
\[
 c\epsilon^{-2}\le\|\delta II\|_\infty
                    \le C\epsilon^{-2}
 \tag{30}
\]
per fixed nonzero unit amplitude of the band mode.

The constants in (30) include the fixed factor \(L/f_0\) used in Section 6. Ambient infinitesimal rigid motions cannot remove this tensor variation.

Accordingly, a linear approximation whose nonlinear error is controlled relative to this mode can stay within a fixed curvature margin only at a band-amplitude scale \(O(\epsilon^2)\). A local inverse theorem at this reference cannot, merely by existence, be read as a uniform macroscopic admission theorem. This is a genuine size cost of this construction. It is not a proof that every possible large nonlinear continuation fails: that would require controlling its actual complete state and its changing tangent direction. No such continuation is asserted here.

In particular one may not take a different \(\epsilon\) at each numerical refinement, change \(\delta\) with a movie parameter, or replace the true R1228 half-chord by a reference-mode amplitude. The R1228 macro band has its own actual nonplanar world exits and requires their complete finite-amplitude banks, positions, frames, and two-jets.

## 8. Exact remaining nonlinear interface

After freezing this one metric, the inner negative pocket followed by its true positive pole gives a one-function incoming cap problem. The argument of R1229 extends to this given reference on any fixed negative-potential cut. Here is the monotonicity check: on the constant-negative arc \(N_0=a/f\) increases, so \(\mathcal P=\kappa/N_0^3\) increases. In the last transition put \(D=N_0-\kappa\). Its equation is
\(D_s=(\sin\phi/f)D-\kappa_s\), with terminal \(D=0\), hence \(D\ge0\). For \(\kappa\le0\), both terms in
\(\mathcal P_s=\kappa_s/N_0^3-3\kappa(N_0)_s/N_0^4\) are nonnegative. When \(\kappa>0\), this occurs in the decreasing-derivative end of the chosen step \(\eta\); its backward integral gives \(D\le C\sigma_2\kappa_s\). The second term is then absorbed by the first for small \(\sigma_2\). The zero is simple since \(\kappa_s>0\) where \(\kappa=0\). Thus the potential increases to the constant spherical tail \(\mathcal P=\kappa_c^{-2}\), and the actual reference \(f,a\) is positive before the pole. For precision put \(\beta=\kappa_c^{-1}\). The actual far coefficients are
\(\mathcal A\to-2\beta\), \(C\to-1/\beta\), and \(\mathcal P\to\beta^2\).
The stationary polar family is
\[
 (b,z)=
 (c_\eta-1+u\cos2q+v\sin2q,\,
       \beta[-u\sin2q+v\cos2q]),\qquad
 n_\infty=2\beta^2(c_\eta-1),
\]
with Cartesian pole tensor \(\beta^{-1}S_\eta\).
The changes \(\widehat\tau=\beta\tau\) and \(\widehat z=z/\beta\) give exactly the far inverse of R1229; the physical exponents are \(\beta(2\pm m)\), with weight \(0<\sigma<2\beta\).
The two means remain \(r_0=0\) and \(y_0=-\int_\tau^\infty C\overline{\mathcal N}\).
This yields a genuine small full-cap incoming graph for the fixed receiving cut; the constants may depend strongly on the chosen \(\epsilon\) and \(\beta\). It does not identify the other bank after the outer positive arc.

The symmetric band may be written, more generally, with
\[
 p(u+\pi/2)=-p(u),\quad k_0(u+\pi/2)=k_0(u),\quad
 q_{1,0}=u+k_0(u)\pm Lp(u)/(2f_0).
\]
Let \(\theta\) solve its true frame ODE and set
\(A(u)=\sqrt{1-\theta'(u)^2}/(\cos\theta+p\sin\theta)\).
Its full upper trace is
\[
 N(q_1(u))=\frac{A(u)}
 {f_0[1+k_0'(u)+Lp'(u)/(2f_0)]},\qquad
 M=-pN,\qquad L_{\!II}=p^2N.
 \tag{31}
\]
These are the actual functions which a finite nonlinear outer arc and complete polar cap must match. In the reflection class, \(p\) carries the \(m\equiv2\pmod4\) sector and \(k_0\) the \(m\equiv0\pmod4\) sector. At first order their respective cap conditions are \(Y_s=2Y/L\) and \(Y_s=0\). Section 4 pays exactly the first \(m=2\) condition. It does not pay the remaining unbounded sectors, the nonlinear means, or the nonlinear function equation (31).

The next task is the complete finite-amplitude cap return with these functions and the actual R1228 world data, under one frozen metric and the required global reach. This reference and its infinitesimal mode provide an input with verified geometry and a known nonuniform physical response; they are not the requested endpoint.

## Sources and execution identity

The R1228 actual data and scope were read in full from
R1228
(the authoritative source is Git blob `31c4150482fd58cc9c66d7e8bb1d145e16a059e5`, 18439 B).
Its certified radius interval is
\([1.427494765461097561,1.429957204188302010]\).
The new full pole chart and exact shape-variable normalization are R1229,
Git blob `e0d97216299c148a959e00c0e4b7abb66f064d82`, 27066 B.
The first-order scalar and physical reconstruction in this paper are derived explicitly above.

This is a pure analytic construction and bound. It used no scientific numerical execution, local run, abbreviated preflight, or unrecorded parameter search. Drafted 2026-11-30 UTC by the current Astra session's child `/root/exact_cap_closure`. The root owns review, repository refs and publication. The complete small UTF-8 draft is supplied as one detached Git blob.
