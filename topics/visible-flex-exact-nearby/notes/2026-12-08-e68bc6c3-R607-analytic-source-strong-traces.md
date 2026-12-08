# Strong exterior source tails and an inhomogeneous field on the turning band

Use the [complete source-to-exterior calculation](2026-12-08-e68bc6c3-R607-complete-forced-shooting-ports.md) at the actual R607 lock and the same two regular polar graphs. The following estimates concern a specified right-hand side and its causal particular solution. The high terminal matching operator still requires its own strong inverse to infer a strong estimate for the solution with both boundary conditions.

## Angular derivatives of the complete exterior load

Let \(c\) be one exterior Frobenius-normalized load, \(R_L=\|\Pi_{|j|\ge L}c\|_2\), with optical angle of period \(2\pi/3\). Let \(B_J\) denote the certified upper endpoint for a source or column in the preceding calculation. For every integer \(L\ge J\ge 98304\),
\[
 R_L\le B_J\sqrt{L/J}\exp[-3s(L-J)],\qquad
 s=.000284\ (S),\quad .000281\ (N).
\]
Indeed the short test length \(l_{3L}=(6/(k_t(3L)^2))^{1/3}\) decreases. After removing \(\sqrt{3L}\) the positive canonical coefficient is a constant times \(m_e\sqrt{1.5(k_t/6)^{1/3}+l_{3L}/[3(3L)^{2/3}]}+m'_e\sqrt{k_m l_{3L}/3}(3L)^{-1/3}\), which decreases. Every direct local weak, parameter or Jacobi factor is nondecreasing in that length. All opposite-wing incident prices and central transport factors are independent of the terminal threshold. The separate pressure read grows as \(L^{1/6}\). Positive sums and the quadratic sums for disjoint inputs preserve the stated comparison. This proves it for arbitrarily large \(L\) from the actual formulas; no finite numerical threshold table is extrapolated.

For \(p\ge0\), set \(w_j=(|j|/J)^p e^{3b(|j|-J)}\). Abel summation with respect to absolute angular order gives
\[
 \|w_j c_j\|^2_{|j|\ge J}\le B_J^2\left[1+
 {1-e^{-6b-2p/J}\over e^{6(s-b)-(2p+1)/J}-1}\right].
\]
Use \(w_m^2-w_{m-1}^2\le w_m^2[1-e^{-6b-2p/J}]\) for \(m>J\) and \((m/J)^{2p+1}\le e^{(2p+1)(m-J)/J}\). The displayed denominator must be positive. With \(b=\sigma+.000065\) and \(p\) integral, Cauchy–Schwarz over both signs then gives the supremum of \(\partial_x^p c_{\ge J}\) on \(|\Im x|\le\sigma\), by multiplying the preceding norm by \((3J)^p e^{3\sigma J}\sqrt{2/(1-e^{-6(.000065)})}\). For example, for the unprojected physical Gauss density on all three annular regions, with both polarized positive variational solves retained, the second-derivative bounds at \(J=131072\) are

| label strip | south | north |
|---|---:|---:|
| real | \(1.478\,10^{-13}\) | \(1.172\,10^{-13}\) |
| .000025 | \(2.924\,10^{-9}\) | \(2.322\,10^{-9}\) |

The actual field, scaled metric, frozen auxiliary and compact control columns, both cut controls, and the arbitrary finite-material three-slot rows satisfy the same Abel formula with their own certified endpoints. For \(\sigma=.000025,\ J=131072,\ p=2\) the two multipliers on the weighted \(L^2\) norm before point evaluation are below 1.227320 and 1.230669.

## Physical second derivatives of the causal Gauss field at every negative time

Let \(h\) be driven by \(w^2FW^{-3/2}\) along the whole negative interval, starting with zero height and the full forced positive-wing conormal from the initial end. Its bound at curvature-angle width .000759 is \(p_0=18845\) if the starting wing is south or 192622 if north. For a source confined to the negative interval with both initial traces zero, take \(p_0=0\). Both turning circles are included.

The physical angle \(|\Im\theta|\le.000088\) maps inside curvature-angle width .000504554. Indeed the original 2952 full complex circles give \(|Q|<5.225\), the actual complex modulus ratio is below 1.000230 and \(q>.911511\); integrate \(x_\theta=Q/q\) vertically. This is inside the .00050824195 contour left after both turning layers of the [full causal comparison](2026-12-08-e68bc6c3-R607-forced-negative-material-to-exterior.md). It applies at every intermediate time, including either interface and either endpoint.

Write \(I=2.353704(1.726)^2(.612)^{-3/2}(4.014875\,10^{-8})\). The unconverted central travelling norm is bounded by
\[
 L=\sqrt2(1.081178\,10^7)\max\{114.285,\sqrt{1.726(7.278)/\sqrt{.000226}}\}(p_0+I).
\]
Use \(L_e=\max(4.973L,4(p_0+I))\) on the two short layers, including portions before or after their interface. The previous two-component estimate gives
\[
 |h|\le\max(L/1.11,L_e/.77454),\quad
 |P|\le\max(\sqrt{.961/(.89\cdot.612)}L,1.010289L_e),
\]
\[
 |Y_x|\le\max(\sqrt{1.726(7.278)/\sqrt{.000226}}L,1.010289L_e/.007803).
\]
The original material derivatives obey \(h_\theta=(Q/q)Y_x,\ h_\tau=wWP/q-c h_\theta\), where \(|c|\le1.477/.242\). On the smaller physical strip \(r=.000086\), Cauchy applied in \(\theta\) to these *two* first derivatives gives \(|h_{\theta\theta}|, |h_{\tau\theta}|\) by dividing their respective bounds by .000002.

For the remaining radial second derivative work directly with the scalar differential. Set \(J_f=W^{-3/2}\) and \(N=w^2FJ_f\). At fixed metric
\[
 DN[h]/J_f=C h_{\tau\tau}-2M h_{\tau\theta}+X h_{\theta\theta}
   +u(X-C)h_\tau+2uM h_\theta-
   w^2(K+3F/(2W))\,\delta W,\quad
 \delta W=2h-2(ph_\tau+v_\theta h_\theta)/w^2 .
\]
The weak type adjustment contributes, up to orientation, \(\partial_\theta(\chi FJ_f h_\theta/C)\). Its two resulting coefficients after division by \(J_f\) cost \(.14/.242\) and \(7.278^{3/2}.612^{-3/2}(.14)/[.242(.005-r)]\) respectively by the whole physical contour. The naked raw source after division by \(J_f\) costs at most \(w^2(.14)\). Divide the resulting triangle bound by \(|C|\ge .242\). Use \(|K|\le(.961/.89)^2\), \(|u|<1.003\), \(|X|<8.218,\ |M|<1.477,\ |C|<12.252,\ |p|/w<1.531,\ |v_\theta|/w<.708\). This recovery uses the actual transverse coefficient \(C\) at the roots. No inverse power of the vanishing curvature or radial third derivative of the explicit field enters. The fixed-metric primitive, first derivatives and Hessian of the particular field follow on both closed turning circles by the same continuous equation.

Finally let \(D\) bound each of the eight physical jets \(h,h_\tau/w,h_\theta/w,h_\tau/w^2,h_\theta/w^2\) and its three orthonormal Hessian entries on width \(r\). The annular Fourier tails for *each* of those eight jets on width \(s<r\) satisfy
\[
 \|\Pi_{\ge J}(\text{jet})\|_{\infty,s}
 \le {2D\,e^{-3J(r-s)}\over\sqrt{1-e^{-6(r-s)}}}.
\]
This follows from Parseval on the two actual contours, one for each Fourier sign. The radial metric factors commute with physical angular projection.

| physical threshold | physical strip | source just on negative band | source also on starting south wing | source also on starting north wing |
|---|---:|---:|---:|---:|
| 262144 | real | \(9.933\,10^{-14}\) | .003184 | .032537 |
| 393216 | real | \(2.046\,10^{-28}\) | \(6.555\,10^{-18}\) | \(6.700\,10^{-17}\) |
| 524288 | .000025 | \(5.972\,10^{-26}\) | \(1.915\,10^{-15}\) | \(1.957\,10^{-14}\) |

The terminal positive-wing solution still has its own prescribed-height Poisson solve. A nonzero Frobenius mismatch there requires the homogeneous correction. The R618 weak bound for the complete bordered Gauss response supplies a different norm. Recovering a strong matched Newton correction still requires estimates on its low and middle frequencies and on the homogeneous exterior solution. The transverse calculation above applies to the actual continuous volume density. An arbitrary \(L^2_\tau\) differentiated-test load has no general pointwise radial second derivative.


## Complete analytic nonlinear bulk source

On the entire actual annulus let \(e\le .001\) bound on \(|\Im\theta|\le .005\) the value of the field increment, both normalized slopes and three metric Hessian entries, together with \(|\gamma|,|\gamma'|/w,|\gamma''|/w^2\) in the joint case. The perturbed metric is \(w e^\gamma\); the normalized Hessian entries of the increment in this hypothesis use the unperturbed metric. The complete second-order *volume density* after subtracting the raw differential satisfies
\[
 \sup_{\tau,\theta}|N(A+h,we^\gamma)-N(A,w)-DN[h,\gamma]|
 \le e^2\begin{cases}13003&\gamma=0,\\201863&\text{joint}.\end{cases}
\]
The true metric support is admissible; there is no differentiability requirement in time beyond the displayed jets and the existing Cauchy compatibility. This estimate neither divides by the turning curvature nor requires an inverse analytic scale in the radial variable.

For verification let \(\lambda\in[0,1]\) scale the increments. Put \(S=\exp(-2\lambda\gamma)\), \(P=p/w,\ A_\theta=v_\theta/w,\ p_h=h_\tau/w,\ a_h=h_\theta/w\), \(G=\gamma'/w\). Then \(W_\lambda=2(v+\lambda h)-S[(P+\lambda p_h)^2+(A_\theta+\lambda a_h)^2]\). At each complex angle \(\Re W_\lambda>.605519\) in the fixed metric or \(>.599814\) jointly, by \(\Re W_0>.612,\ |P|<1.531,\ |A_\theta|<.708\). Write \(x,m,c\) for the three Hessian slots of \(h\). The entries at \(\lambda\) are
\[
 X_\lambda=S[X+1+\lambda x-\lambda G(P+\lambda p_h)]-1,\quad
 C_\lambda=S[C+1+\lambda c+\lambda G(P+\lambda p_h)]-1,\quad
 M_\lambda=S[M+\lambda m-\lambda G(A_\theta+\lambda a_h)].
\]
The whole numerator before the factor \(W_\lambda^{-3/2}\) is
\[
 D_\lambda=w^2 e^{2\lambda\gamma}(X_\lambda C_\lambda-M_\lambda^2)
             -(w^2 K-\lambda\gamma'')\,W_\lambda .
\]
Use the real metric bounds \(w<1.726,\ |w^2K|<14.65\), plus \(|D_0|<.79(7.278)^{3/2}\) from the actual full complex volume density. The source stores the three upper bounds for a factor and its first two \(\lambda\)-derivatives divided by \(e,e^2\). It uses the product rule with coefficient 2 in the mixed first derivatives, bounds \(|D_\lambda|\) by \(|D_0|+\sup|D'_\lambda|\), and applies the ordinary second derivative of \(W^{-3/2}\). Integrating the resulting bound on \(N''_\lambda\) with weight \(1-\lambda\) gives the displayed values. The frozen auxiliary source contributes no second derivative.

For any analytic pure value density with supremum \(U\) in this physical strip, the [complete distributed-source formula](2026-12-08-e68bc6c3-R607-complete-forced-shooting-ports.md) gives the generic exterior bound \(U B_J^{\kappa}/66\). Here \(B_J^\kappa\) is the *computed upper majorant* for a general analytic value row of size 66 on all three regions: the calculation never uses a sign, special profile or cancellation of the auxiliary column. The direct nonlinear volume remainder therefore has the following exterior bounds times \(e^2\).

| \(J\) | south, fixed | north, fixed | south, joint | north, joint |
|---|---:|---:|---:|---:|
| 98304 | \(4.371\,10^{-7}\) | \(6.375\,10^{-8}\) | \(6.785\,10^{-6}\) | \(9.896\,10^{-7}\) |
| 114688 | \(4.065\,10^{-13}\) | \(6.904\,10^{-14}\) | \(6.311\,10^{-12}\) | \(1.073\,10^{-12}\) |
| 131072 | \(3.748\,10^{-19}\) | \(7.402\,10^{-20}\) | \(5.818\,10^{-18}\) | \(1.150\,10^{-18}\) |

For example the *second angular derivative* of this entire joint bulk remainder's exterior tail on \(|\Im x|\le .000025,\ J=131072\) costs \(1.470\,e^2\) south and \(.292\,e^2\) north. The original two nonlinear polar remainders, if present, enter as two independent real \(H^{-1/2}\) cut rows at their measured norms. At \(J=114688\) the two full operators on such pairs cost \(1.407\,10^{-17},2.616\,10^{-18}\) respectively. This is a separate trace input; its norm is not inferred from the six analytic volume jets. If the solve uses the compact type-fixed first differential at \(A\), the difference between that differential and the raw first differential on \((h,\gamma)\) is an additional **linear** load proportional to the actual nonzero \(F_A\). It does not enter the Taylor remainder in this section.

[Directed arithmetic](2026-12-08-e68bc6c3-R607-analytic-source-strong-traces.mjs)
