# One shared loss of radius and the joint physical energy at the R607 lock

The two directions of propagation use the **same** signed chart. This matters for a Schur return between material heights and tests. We use the genuine paired potential, moving roots and real clock without any Fourier deletion. The notation \(X=3\theta,\Phi=3\phi\), the scalar functions \(Q,q,\bar c\), and the dependent variables \(Y,P,u\) are as in [the physical Hardy proof](../notes/2026-12-09-e68bc6c3-R634-two-contour-hardy-propagation-on-the-physical-clock.md). A radius on \(\Phi\), or on a lift of period \(2\pi\), is a normalized radius, not a physical \(\theta\) radius.

### Propagation radii

Use the common initial radius \(A=.00264\), spending \(\delta=.00002\) at launch. On \(|\Im X|\le .0063\) the same inverse function calculation gives the normalized image height
\[
 \frac{\sin(50\pi\cdot .0063)}{50\pi(1.977)(1.017)}>.0026464 .
\]
Indeed the angular derivative of the normalized coordinate is \(Q/q\). Its real part is bounded below by \(\cos(50\pi|\Im X|)/(1.977\cdot1.017)\) by the original logarithm bound; integrate vertically. The physical angle stays within .00210 of the real circle, inside the original .00235 comparison for \(H\). Thus this is a single containing strip for both directions.

In positive time choose the two nonnegative instantaneous losses
\[
 L_S=q'/q-\inf\Re H,\qquad L_N=\sup\Re H-q'/q .
\]
Use the same containing tube at each latitude and reverse time in the second integral. The real weighted mean is \(q'/q\). For the exact characteristic velocities the only angular derivative is \(\bar c_\phi=q'/q-H\), with the sign reversed on the other leg. The imaginary part of each backward velocity is the vertical integral of its real derivative; only an upper bound for that derivative is required to bound the growth of the absolute ordinate. This also holds when changing velocity at arbitrary times. Thus with \(h_e=\int L_e\) the arriving Hardy radius is at least
\[
 A_e^o=.00262\exp(-h_e).
\]

Real composition in the two-contour estimate may still be priced by the whole oscillation. The actual signs of the previously integrated rows give
\[
 h_S+h_N\le .255926759+.006101509+2(1.561)(.0017)
 = .267335668,\qquad
 h_N\le .006101509+1.561(.0017)+\log(1.008/.919)<.102 .
\]
The second estimate uses the two true endpoint means. No change to the actual angular motion or to its real Jacobian was made.

### Coupled Hardy energy

We use the Euclidean sum of the squared two-contour norms of \(P,zY,Mu\), with \(M=1.3\) and \(z=\sqrt\kappa\) here denoting the clock square root. On the initial core use \(r=.024495\) instead of \(z\), on \(0\le t\le\ell=.00002\). In the interior the unitary combinations \((P\pm zY)/\sqrt2\) diagonalize the derivative part with the two true velocities. Relative to the common undifferentiated drift, in the unrotated coordinates the matrix of order zero is
\[
 \begin{pmatrix}
 \bar c_\phi+b&-zk/q&B_*/M\\
 zk/q&\bar c_\phi-b+z'/z&0\\
 M/q&0&-b
 \end{pmatrix}.
\]
For inward time on the other leg take the signed drift and \(b\), and reverse momentum. The largest eigenvalue of the Hermitian part is no greater than
\[
 L_e+\sup|b|+(z'/z)_++z\sup|k/q|+
        \tfrac12\big(\sup|B_*|/M+M/q\big).
\]
In particular both couplings to the height are paid at **half** of their sum. For the core delete \(z'/z\); the two tilt entries there have moduli at most \(r|k/q|\), since \(\kappa\le r^2\).


For rigor, a diagonal scalar transport over a small time step acts from the old to the transported pair of contours with norm at most \(\exp\int(\sup H-\inf H)/2\), by the harmonic majorant proof of (1) there (use the extrema of the real part). This holds on the vector Hilbert sum because the velocities are diagonal after a constant unitary rotation. For the multiplication system at each fixed complex angle differentiate its squared length. This gives the exponential of the stated Hermitian bound, with no absolute values of the individual diagonal entries beyond those displayed. The joint estimate follows by alternating transport and multiplication: on a compact interior time interval, expand in ordered multiplication insertions along the scalar transports. For polynomial input the terms converge on every strictly smaller strip since all trajectories stay in the containing strip and all coefficients are bounded there. Products on partitions converge term by term by the ordered integral sums (the integrable coefficients can first be approximated by time step functions in integrated sup norm). Terms with \(j\) insertions are dominated by the \(j\)-th exponential term of the integrated matrix norm times the common real composition cost. This proves the product bound on the smaller strip and hence by completion and increasing radii on the claimed one. No products of suprema of separate components replace a Hilbert norm.

On the initial core use the derivative insertion proof of (4) in the same Hilbert sum. The off-diagonal derivative matrix now has spectral norm \(\max(r,\kappa/r)/q\); the scalar Cauchy loss is unchanged on the vector sum. The original \(\gamma<.150\) still applies. Changing \(rY\) to \(zY\) at exit is contractive. Stop short of the receiving turn and pass to the two genuine traces \(P,u\) by the uniform estimate and real Cauchy uniqueness as in the original proof.


### Actual coefficients and resulting prices

The [original true angular field bounds](../notes/2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) give \(|W|<7.278,\ \Re W>.612,\ |w^2F W^{-3/2}|<.79\) on the outer physical .005 strip. Hence \(\int\sup|F|<25\) there, since \(w>1.0019\). The inner physical .0018 integral is \(<4.014875\,10^{-8}\). Three lines on each latitude and Hölder in time give \(\int\sup|F|<.000001\) on .00210 with interpolation parameter \(3/32\). Thus the two bounds \(I_b<2.51,I_B<2.900\) of the Hardy proof still hold (substitute .000001 for its \(f_*\)). On the same tube the tilt costs at most \((.775490)^{.58}(13.434)^{.42}<2.571\).

Use now the actual \(q_S\in[1.007003,1.007005]\) and \(q_N\in[.919527,.919528]\) from the true curvature cap charts, the same means used by the two physical coordinates. This sharpens the previous radii simultaneously to \(h_S<.168,\ h_N<.100\), by substituting \(\log(q_N/q_S)\) and its negative in the two signed integrals above. The initial slopes are at least 20.35 and 2.1964 respectively, in the sense \(\kappa(t)\ge\mu_e t\) on the first .00002. Accordingly the positive log variation factors in the two directions are bounded by
\[
 \frac{.396(6.092)(1.926)}{\sqrt{\mu_e\ell}}<
 \begin{cases}231&S,\\703&N.\end{cases}
\]


Multiply by
\[
 \frac1{.85}\exp\left(1.5(.267336)+2.51+2.571(.734+r\ell)
             +\tfrac12(2.900/1.3+1.561(1.3)/.9109)\right).
\]
The whole two-turn Hilbert gains are below **306306** and **932178**, respectively, on arbitrary homogeneous launch triples obeying the original trace compatibility. The cut radii used for the initial Poisson pressures are unchanged at .00288 and .00270. For the named launches the individual pressure allowance \(P_e\) in [the two physical directions](../notes/2026-12-10-e68bc6c3-R634-two-physical-coordinates-through-all-exterior-histories.md) now uses the reserve \(A_e-A\); the two other coordinates cost at most 64 each. The checker verifies \(\sqrt{P_e^2+2(64)^2}<1.04P_e\). Use 321000 and 975000 times the pressure allowances in the two arrival formulas, including this conversion.

### Both physical coordinates through the entire larger exterior

Apply the complete cap, analytic continuation, interpolation, true label and row-unit proof of the two physical directions with exactly the following substitutions. At receipt use \(A^o=.00262\exp(-.168)\) for a southern launch and \(.00262\exp(-.100)\) for a northern launch. Use \(C=A^o-.00004\) and common deformation \((C+A^o)/2\). Recompute the actual displacement, positive form and coerced inverse on each of these contours, not the original smaller contour. The original real \(H^{-1/3}\) estimates are unchanged. The label readout is on \(b=.000864\) as before. The final scalar multiplier is already decreasing for \(J\ge40000\). The two actual Wronskian arms, in the original unweighted trace norms before dephasing, satisfy


| Incidence | \(J=40000\) | \(J=64000\) |
|---|---:|---:|
| S2 | 3.436761 | 3.670e−9 |
| S3 | 3.646659 | 3.894e−9 |
| N2 | 94.718845 | 1.01141e−7 |
| N3 | 97.967716 | 1.04610e−7 |

Write \(s,s',n,n'\) for the corresponding south and north pair of bounds in an entry. The joint compression from [the nine-group proof](R634-nine-angular-sets-from-the-correlated-physical-wave.md) gives a Schur charge
\[
 .002489\,ns+29(n's+ns').
\]
Indeed the first two groups are precisely the exterior below 64000. The remainder of the inverse is \(P_{\rm rest}T+P_{01}TP_{\rm rest}\), so both charges use the full inverse. The costs in row-major order are below .810255, .859741, .838047 and .889230. The four bare signed lower magnitudes are 2.81213, 2.03288, 3.81193, 1.44229 in the original orientation \(+,+;+,-\). Thus \(\det S<-4.59594\), using the two positive products in the absolute determinant. With bare upper magnitudes 5.36679, 5.05416, 7.04071, 5.24862 the Frobenius estimate gives \(\|S^{-1}\|<2.861\). The same two triangular factors in the physical-coordinate proof give the enlarged product inverse below 16773000.

The original low 16384 optical coordinates are still present in the complementary space. Thus the same R615 independent completions at the two ends apply without changing the controls, gauges, physical phase, or reconstruction on zeros. The remaining count is **53551+3−2=53552**. This is at the fixed R607 lock. The inverse of this remaining matrix and a common nonlinear zero are not inferred. The larger shifted inverse on the nine ordinary and exceptional sets alone is not an estimate for these two extra coordinates in other norms.

Reproduction: run [the Q164 checker](../notes/r508_physical_material_integral/r634_signed_both_physical_arms.mjs) with Node and no arguments. It imports the digest-pinned physical-coordinate arithmetic, changing only the printed contour, energy and cutoff parameters; all directed tests use integer endpoints. The local run uses the same embedded coefficient data as the old two-coordinate proof. The terminal decimal conversions are for display.
