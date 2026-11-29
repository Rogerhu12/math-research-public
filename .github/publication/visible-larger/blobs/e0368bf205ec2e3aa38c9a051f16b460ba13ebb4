# R991. One fixed finite expanded core, compensated strong end intervals, and a full metric target in the physical tangent plane

Take the two translated annuli and all four affine shoulders of R987, joined by the two complete, independently controlled lips. The input below fixes a *finite* spherical director, its material coordinate and its skew once for all spatial and temporal observations. Its initial metric is the metric of the actual joined position at phase zero. The mathematical director in R987, defined by continuum integrals on the R873 latitude, remains a separate solution on the two expanded annuli. Here the all-angle question about the finite director has an independently computable, rational, one-variable answer. The strength of the central end bends and the full metric target applied to them are separate from this verification.

## 1. A certificate for the actual angular speed

Use the R895 fixed polynomial latitude \(f=\tan\beta\), including its two narrow markers and its translated broad packet. The three supports are disjoint throughout time. The true position on the unit sphere as a function of physical longitude \(\tau\) is
\[
 U=(\cos\beta\cos\tau,\cos\beta\sin\tau,\sin\beta).
\]
Choose one fixed native director division count \(N=1024\) in each of the four finite resolution levels, and keep the same material primitive and skew through all three independent frozen evaluations, their independent physical reevaluations, and the terminal. Let \(J\) be the derivative of the actual quintic angular primitive in the R895 representation. Its continuous inverse is used in \(U(q,\alpha)\). The material angular speed is \(\lambda |U_\tau|/J\) with \(\lambda\) the one fixed angular normalization. The stored skew position, including its periodic correction and two derivatives in physical longitude, belongs to the same finite model. Changes of phase translate only the broad profile and rotate its horizontal vector components. All runs on this input compare a field to its own phase zero with the very same \(N\).

On a native longitude interval \(J\) is the quartic derivative of the real quintic position, plus the constant background angular speed. Every latitude piece is itself a polynomial. For the broad packet it is obtained from the two shared Cartesian-independent scalar endpoint jets and the factored residual of R895; all those coefficients are dyadic. Evaluate the full longitude residual
\[
 {\cal R}=J^2(1+f^2)^2-(1+f^2)-f_\tau^2 .
\]
Since \(|U_\tau|^2=[1+f^2+f_\tau^2]/(1+f^2)^2\), a rigorous bound \(A\ge\sup|{\cal R}|\) and \(j_*>0\) below \(J\) imply
\[
 \left|\, |U_q|^2/\lambda^2-1\,\right|
   \le A/j_*^2=:\epsilon_s .
\]
The same two scalars work on both annuli, all angular material labels, all physical lengths and every phase. One background constant covers gaps between supports. Each support need be examined only in its own translating coordinate. No differentiability in time is needed for the uniform bound.

The implementation computes each native interval's quartic derivative controls directly from the two stored endpoint positions, velocities and accelerations. For width \(h\), true endpoints \(y_0,y_1\), rates \(v_0,v_1\) and accelerations \(a_0,a_1\), its five controls are
\[
 v_0,\quad v_0+ha_0/4,\quad
 5(y_1-y_0)/h-2(v_0+v_1)+h(a_1-a_0)/4,\quad
 v_1-ha_1/4,\quad v_1.
\]
Include the background in each and take the minimum over all intervals. Intersect the loaded latitude breakpoints with each actual quintic interval, including the reflection point of the broad profile. The program checks that these pieces cover each *entire* support and enclose the derivative in the same material inverse. No geometric values are produced by a local test run.

On each resulting interval rescale the independent variable to \(x\in[0,1]\). Evaluate \({\cal R}\) at \(0,1/5,\ldots,1\) in exact rational arithmetic. To bound the gaps, multiply available derivative bounds by the physical interval width to the appropriate power. Upper bounds for \(\|fg\|_{C^k}\) in each separate derivative order follow from \(\sum_{j=0}^k {k\choose j}\|f^{(j)}\|_\infty\|g^{(k-j)}\|_\infty\). The finite latitude derivatives through order seven have Bernstein control bounds on their true macro piece; the five quartic derivative controls separately bound all needed derivatives of the material map. Applying the product inequality to the displayed residual gives \(B_6\ge \|\partial_x^6{\cal R}\|_\infty\). With \(\Lambda_5\) an upper bound on the sum of absolute Lagrange basis functions at any point,
\[
 \|{\cal R}\|_\infty\le\Lambda_5 \max_j|{\cal R}(j/5)|+B_6/6!.
\]
Indeed the absolute product of distances to the six nodes is at most one. The code derives \(\Lambda_5\) from the exact degree-five Lagrange polynomials after restricting them to the five subintervals and bounding each by its Bernstein controls. Polynomial generation, derivative bounds, the six residual values, and the error term use exact rational operations on the already fixed dyadic data. Only the returned one-sided summary limits are rounded outward. The calculation returns the actual bound even when larger than \(10^{-6}\). The theorem supplies a procedure and an implication; it does not presume an unexecuted numerical threshold.

For the skew, use the R895 real Bernstein bounds \(C_0,C_1,C_2\) for \(\|P\|,\|P_\tau\|,\|P_{\tau\tau}\|\), including the full-period correction. Set \(b=C_1\lambda/j_*\), \(m=b/(.926\lambda)\). In the diagonal comparison metric \(g_*=\operatorname{diag}(1,r^2\lambda^2)\), the absolute normalized mixed component is at most \(m\) because \(U\cdot U_q=0\). The normalized angular component differs from one by at most
\[
 \epsilon_s+2m\sqrt{1+\epsilon_s}+m^2 .
\]
The radial component is exactly one. Thus the operator difference from \(g_*\) has norm at most \(e=m+\epsilon_s+2m\sqrt{1+\epsilon_s}+m^2\). The actual phase-zero metric lies in the identical enclosure. If \(e<1\), comparison to this actual initial metric gives the explicit bound \(2e/(1-e)\), by the lower form inequality \(g_0\ge(1-e)g_*\). The same bound is unchanged by reversing either radial coordinate or composing with the fixed monotone quintic widening clock. It covers every point of the entire four shoulders, not a discrete list of meridians.

## 2. Curvature and nonlocal contacts of the two finite annuli

Write \(r_-=.926,\ r_+=2.074\). In physical longitude coordinates \((r,\tau)\) the unskewed surface \(G=rU\) has its nearest-direction tube from the R895 positive latitude proof. Its global radius on this enlarged radius interval is at least \(r_-\cdot .19866\). To see the scaling explicitly, a point of distance below \(r_-\sin\theta_*\) from a ray of length at least \(r_-\) sees that ray within angle \(\theta_*\). The nearest radial projection, including the endpoints of the radial interval, is a strictly decreasing function of the angle in that range. R895's bound for the spherical direction tube used \(\sin\theta_* \ge .19866\); it depends only on the actual positive latitude and its spherical reach, independently of the radial cutoffs or the chosen material parametrization.

Let \(a=(1+\sup f^2)^{-1/2}\). The least singular value of \(DG\) is at least \(\sigma=\min(1,r_-a)\). For the shorter lifted displacement in longitude, the unskewed chord obeys the global lower Lipschitz bound \(c=\min(1,2r_-a/\pi)\). This follows from its squared length \((r-r')^2+rr'|U-U'|^2\) and the horizontal angular chord \(2a|\sin((\tau-\tau')/2)|\). Upper bounds \(F_j\ge\|f^{(j)}\|_\infty\) give the valid differential bound
\[
 H=2(1+F_1)+r_+\{1+2F_1+F_1^2+F_2+2F_0F_1^2\}
 \ \ge\|D^2G\|.
\]
Use \(\eta=C_1/\sigma,\ \zeta=C_1/c\). The inverse reach of one enlarged skewed annulus is at most
\[
 (1-\zeta)^{-2}
 \left[\frac{1+\eta}{r_-\, .19866}+
            \frac{C_2+H\eta}{c^2}\right],\qquad \zeta<1 .
\]
For clarity, along the lifted parameter chord write \(A=I+P_\tau\otimes d\tau\) on the tangent of \(G\), extended by zero on its normal. The remainder in the comparison \(F(y)-F(x)=A(G(y)-G(x))+E\) has \(|E|\le(C_2+H\eta)|x-y|^2/2\), by Taylor along the lifted segment. The model normal applied to \(A\) gives a normal covector to \(G\) of norm at most \(1+\eta\), including the correct boundary normal cone. The global chord of the skewed surface is at least \((1-\zeta)|G(y)-G(x)|\). This proves the stated inverse quotient. The two corresponding annuli have distance at least \(.50/\sqrt{1+.943^2}-2C_0\) by the horizontal graph bound in R895; the reach of their union is bounded below by the smaller single-annulus bound and half this gap. The actual integration roundoff in a floating query is reported separately from these coefficient bounds. No tube bound follows for a contact with either central lip.

With vertical origin halfway between the two copies, the midpoint of the ends of each central meridian has radius at most \(2+w+d_s+C_0\). Every point on a unit-speed meridian of length \(L_c\) is within \(L_c/2\) of that midpoint by the triangle inequality applied to the two subarcs and then averaged. This gives \(D_0\le2(2+w+d_s+C_0+L_c/2)\) in the real polynomial construction. The stationary radial grip includes both widened intervals and has supremum diameter at least \(1+2(w+d_s)\). The held-to-entire-new-image distance and the rigid-motion quotient for the fitted connector are left to that same full field.

## 3. Nonlinear end control with genuine integral orthogonality

Take \(P_j(2u-1)\) to be the shifted Legendre polynomials, and use the physical normal potentials
\[
 \Phi_j=u^3(1-u)^3P_j(2u-1),\qquad 16\le j\le27 .
\]
Their values and first two derivatives vanish at both ends. Integration by parts proves \(\int_0^1\Phi'_j u^m=0\) for \(0\le m\le10\). For \(m>0\) the test against \(P_j\) is a polynomial of degree \(m-1+6\le15\). Their leading degrees are different, so the twelve derivatives are independent. Use rational Gram–Schmidt on their shifted Legendre coefficients, with \(\langle P_a,P_b\rangle=\delta_{ab}/(2a+1)\), and normalize by the positive square roots. The two physical normal directions give a 24-dimensional real unit-profile space. Fixing one coordinate in its hemisphere chart leaves 23 orientation coordinates; the missing coordinate is used for the independent scalar amplitude.

A global bound on \(\sup |S'|\) for the whole unit sphere of profiles follows without summing unrelated large monomial estimates. Restrict the derivative of every normalized profile to 16 equal cells by exact de Casteljau subdivision. On each cell the evaluation operator in each of the two normal axes is a convex combination of its Bernstein coefficient row vectors. Its norm is at most the largest Euclidean norm of these rows, since the two normal-coordinate blocks are identical and independent. Every squared norm is rational after division by the exact normalization squares. This supplies one directed, fixed \(M\) for all phases, all words and all four resolution levels. A refinement activates additional coordinate pairs up to twelve scalar profiles while preserving the same normalization and bound. A zero extension of the previous coordinates therefore represents the same strong end profile.

Use R987's positive energy, curvature and opposite-end exchange formulas with that \(M\). The chosen time gate is \(\sin^2(\pi\alpha/2)\), so the real phase-zero field, including its full initial metric, is independent of the new end words. At the later phases the two opposite ends of each lip have independent amplitudes and directions. A finite scalar bias creates a genuine positive-phase seed. Orthogonality to all ten-degree old words is stronger than stationwise orthogonality: it makes the true full-interval energy \(B_\mathrm{old}+b\) at every coefficient value. At fixed amplitude all 23 admissible orientation coordinates can move without changing the compensated lengths or any of the other nine intervals. The surviving lengths exceed \(6/7\) of the two incoming physical end lengths, their actual transverse curvature is \(<1/.17\), and the complete four-anchor unscaled covariance is \(>8.4\,10^{-9}\), using the conservative input chain in R987. The free numerical field never uses a smaller reserved radius.

At each material longitude the position and material parameter on an end interval are represented by the actual two normal potentials and the common primitive \(S(u)=\int_0^u |w|^2\). Its value, first derivative and second derivative are shared through the two exact ends. The source uses a quintic ending at the actual total energy and a term \(u^3(1-u)^3 Q(u)\); the linear map from Legendre coefficients to the residual \(Q\) is formed by exact Hermite endpoint subtraction and exact polynomial division before the final coefficient evaluation. This forces the two endpoint jets in the single represented position expression. The actual finite projection error in the energy is retained. The angular implicit derivative of the material inverse, the resulting six Cartesian derivatives, the transpose and the full radial Gram are measured on this field. No old Cauchy transverse jets are used to replace the derivatives of the four new shoulders. R987's existence construction of a local exact patch with extra vector compensators and its adaptive, mark-dependent rank-\(5k\) basis need not coincide with these particular twelve global polynomials. The finite program reports the actual ranks at its actual six marked end positions.

## 4. A full metric residual that preserves the physical tangent directions

The following identity holds for any two immersed jets. Write \(A=F_l=sT,\ B=F_q=hT+pE\), where \(T,E\) are unit and perpendicular and \(p>0\). Use subscripts zero for the actual reference at the same material point. The current tangents expressed in the *initial orthonormal material frame* have the triangular matrix
\[
 C=\begin{pmatrix}a&u\\0&v\end{pmatrix},\quad
 a=s/s_0,\quad u=(h-ah_0)/p_0,\quad v=p/p_0 .
\]
Indeed that frame corresponds to \(\partial_l/s_0\) and
\((\partial_q-h_0\partial_l/s_0)/p_0\). The actual relative metric error is exactly \(C^TC-I\), including finite nonunit radial speeds. On the two new end intervals train the signed scalar and the full world vector
\[
 a-1,\qquad V=(B-ah_0T)/p_0-E=uT+(v-1)E .
\]
Their combined Euclidean norm \(d\) is exactly \(\|C-I\|_F\). Consequently \(\|g-g_0\|_{g_0}\le 2d+d^2\), and zero of these rows is equivalent to equality of all three Gram coefficients. This target retains the two actual current tangent directions in world space and is invariant under independent rigid motions of either jet. All old signed extreme eigenvalues, three actual metric rows, their two measured derivatives in \(l\), the full second form and normal-pair objectives remain.

For unit radial ratio \(a=1\), the exact spectral target \(\|g-g_0\|_{g_0}\le\epsilon\), \(0<\epsilon<1\), is equivalent to
\[
 1-\epsilon+(1/\epsilon-1)u^2
 \ \le v^2\le\
 1+\epsilon-(1/\epsilon+1)u^2 .
\]
This follows by applying the two positive-semidefinite determinant conditions to \(\epsilon I\pm(C^TC-I)\); their leading principal entry is \(\epsilon>0\). It implies \(|u|\le\epsilon\), \(1-\epsilon\le v^2\le1+\epsilon\), and \(d\le\epsilon\sqrt{1+(1+\sqrt{1-\epsilon})^{-2}}\). Thus a small vector score and a small true operator have comparable scales even near repeated eigenvalues. When the radial speeds differ the complete matrix formula applies without projecting away that difference.

The linearization is a variation of the same two physical jets, including the reference, the radial length ratio and the two moving unit directions. For example, \(dT=(I-TT^T)dA/s\), \(dh=T\cdot dB+B\cdot dT\), and
\[
 dE=(I-EE^T)\{dB-T\,dh-h\,dT\}/p .
\]
The initial frame has the same formulas at phase zero. Taking the transpose of these matrices and of the full physical position derivative yields the raw coefficient covector. At each true validation phase the two actual ends each retain a triple of fixed material labels at the longitude with the worst original five-row error. The new four-component residual is optimized on those same labels, with real \(g_0\) taken anew on the same widened surface. The original historical stations are compared to *this* input's \(g_0\). The old measured values explain the choice of material labels and cannot serve as a new target metric.

This finite computation has three independent public family jobs in its prepared delivery, nine genuine coarse initial conditions, eighteen total optimization stages, nine frozen evaluations, 207 terminal phases and 21 complete torus meshes. The whole curved-field computation, finite spectral ranks, all reported comparisons, and the optional success of the rational \(10^{-6}\) test require actual returns from that input. The global central metric, all principal curvatures and all contacts of the joined closed surface are still open.
