# R892. Compactly supported Cartesian calibration of true connector responses for every phase

Take an actual two-connector Cartesian shell \(F_t\) of the preceding construction, defined over the entire phase interval and regular wherever its induced metrics are used. Fix narrow open neighborhoods of the two Cauchy collars and their matching strips at the ends of each lip. We change the interior physical surface. The two donor cores, the four rim two-jets, and both copies of the grip material are fixed by this change. The true initial metric stays \(F_0^*e\). The conditional right inverse below is a physical shape right inverse for finite responses on every phase at once. R890 identifies the role of the full response system.

## 1. A physical shape derivative and its normal kernel

In one material chart let \(Z=(F_x,F_\psi)^T\), \(g=ZZ^T\), \(b=\sqrt{\det g}\) and \(A=b g^{-1}\). Consider any real linear combination \(J(F)\) of the screened Dirichlet matrices, unscreened harmonic-product matrix, and total physical area on the complete marked annulus. The test traces and the selected matrix entries are fixed. R888 and R890 give its first variation in the form
\[
 \delta J=\int N^{ij}\,\delta g_{ij}\,dx\,d\psi,\qquad
 N=\tfrac12(\langle P,A\rangle+m b)g^{-1}
             -b\,g^{-1}P g^{-1}.
 \tag{1}
\]
Here \(P,m\) are the combined conductivity and area-density derivatives. For a screened load pairing the contribution to \(P\) comes from the two harmonic gradients and that to \(m\) from the screened mass. For a zero-screening derivative use the two Poisson terms in R890 (9) and the true unscreened mass term. The full measures include any fixed load normalization. Define \(n\) as the chosen unit normal and \(II_{ij}=n\cdot F_{ij}\). At smooth interior points set
\[
 k_J=-2N^{ij}II_{ij}.
 \tag{2}
\]
For any compactly supported physical displacement \(W\),
\[
 DJ(F)[W]=\int k_J (W\cdot n)\,dx\,d\psi .
 \tag{3}
\]
Indeed the Cartesian expression before integration by parts is \(2\int N^{ij}F_i\cdot W_j\). The tangential part \(dF(V)\) is the derivative of a compactly supported boundary-fixing material flow. Its response derivative is zero by the energy change of variables, also for the harmonic-product and area terms. The normal part satisfies \(F_i\cdot\partial_j(fn)=-f II_{ij}\). For a \(C^2\) immersion, \(n\) is \(C^1\), so both first-variation terms are defined at this regularity. A \(C^1\) compactly supported material velocity suffices for the derivative: its flow is \(C^1\), and the pulled-back \(C^1\) metric has the stated first variation. Equivalently approximate a \(C^1\) compactly supported field by smooth ones in \(C^1\) and use continuity of the original first variation. Interior weak products are integrable; on compact smooth subdomains the kernels are ordinary functions. Equation (3) concerns derivatives. The actual finite surface below uses independently prescribed **Cartesian \(C^2\) fields**. Directly adding an arbitrary finite multiple of a merely \(C^1\) normal would lose the requested spatial regularity.

## 2. Obtaining genuine Cartesian directions from a live patch

Fix a compactly supported nonnegative smooth cutoff \(\chi\) in the interior. For \(p\) response coordinates, suppose the actual functions \(k_i\) are continuous on its support and
\[
 H_{ij}=\int \chi\,k_i k_j,\qquad \lambda_{\min}(H)\ge h>0.
 \tag{4}
\]
This is a condition on the physical second form and the responses of this same shell. The measurable rank of a finite collocation matrix alone gives a separate piece of evidence. A flat open patch contributes zero kernels for all these normal shape derivatives.

The continuous Cartesian directions \(U_j=\chi k_j n\) have support separated from the four rims. Choose compactly supported \(C^2\) Cartesian approximations \(V_j\) with \(\|U_j-V_j\|_\infty\le\delta\), supported in a common interior neighborhood \(D\). For example in local material coordinates a convolution after zero extension, followed by a cutoff equal to one on the original supports, provides such directions. The finitely many charts can use a smooth partition of unity. If \(B_i=\int_D|k_i|\), equation (3) gives
\[
 \|[DJ_i[V_j]]-H\|_2
 \le \delta\sqrt{p\sum_i B_i^2}.
\]
In particular tolerance below \(h/2\) in this expression gives smallest singular value at least \(h/2\), with a right inverse bounded by \(2/h\) in the indicated finite coordinates. The physical \(C^2\)-cost of a coefficient vector \(a\) is bounded by \((\sum\|V_j\|_{C^2}^2)^{1/2}\|a\|_2\). This cost must be measured for the chosen approximations. Very fine mollification can make it large. One may instead differentiate the actual three-component Cartesian trial basis directly and use a verified lower bound on that matrix's smallest row singular value. This avoids constructing a finite normal surface and works across piecewise smooth \(C^2\) joins.

## 3. An all-phase calibration at one fixed initial metric

Choose \(R_t(a)\in\mathbb R^p\) to be the finite physical responses of \(F_t+\sum_j a_j V_{j,t}\) minus the same marked responses of the original \(F_0\). The \(V_{j,t}\) are \(C^2\) in space, continuous in \(t\) with that norm, and supported away from the fixed strips. Assume a single coefficient ball of radius \(r\) on which all physical fields are regular and their response maps and first coefficient derivatives are continuous jointly. Suppose on this ball
\[
 \sup_t\|R_t(0)\|\le a_0,\quad
 DR_t(0)T_t=I,\quad \sup_t\|T_t\|\le B,\quad
 \|DR_t(v)-DR_t(w)\|\le M\|v-w\|.
 \tag{5}
\]
Here each \(T_t\) is continuous in \(t\); a continuous full-row-rank matrix permits its Moore–Penrose right inverse. All bounds are on the complete phase interval. These assumptions can be applied on the product of the two disconnected active regions for the two actual lips. Any normalization or dependent coordinate must be treated in the actual matrix in (5).

If \(2B a_0\le r\) and \(2 M B^2 a_0<1\), there is one strongly continuous family of interior physical corrections, with coefficient norm at most \(2Ba_0\), solving \(R_t=0\) at **every time** and preserving the initial surface. To prove this, on \(C([0,1];\mathbb R^p)\) use the map
\[
 (\mathcal T y)(t)=-R_t(0)-
 \big(R_t(T_t y(t))-R_t(0)-y(t)\big).
\]
On the closed ball \(\|y\|_\infty\le2a_0\) the remainder has size at most \(MB^2\|y\|_\infty^2/2\), and the contraction constant is at most \(2MB^2a_0\). The unique fixed point in this ball is continuous and gives the one coefficient function \(a(t)=T_t y(t)\). Since \(R_0(0)=0\), uniqueness of the pointwise contraction at \(t=0\) gives \(a(0)=0\). This construction chooses one fixed target and one continuous time law. It changes neither the physical initial metric nor the donor at any phase. Its uniqueness is only for this chosen right-inverse parametrization. Finite-rank response fitting by itself does not give all the boundary data in R890.

## 4. Actual cost of a compact physical change

Write \(W_t=\sum a_j(t)V_{j,t}\). If \(\sup_t\|W_t\|_\infty\le\delta\) and \(W_0=0\), the held-frame Hausdorff witness and the unmarked full Euclidean quotient distance from the initial surface each decrease by at most \(\delta\). The first assertion follows from the triangle inequality and \(d_H(F_t(M),(F_t+W_t)(M))\le\delta\). For each Euclidean isometry apply the same triangle inequality before taking the infimum to obtain the second assertion, including reflections. The original diameter stays the same, and the open grip is unchanged because the perturbation vanishes on both cores.

There is also an explicit whole-body cost if the underlying closed embedded \(C^2\) shell at that phase has certified reach \(r_0\). Use its induced metric \(g\) and assume \(\|dW\|_{g\to e}\le a<1\), \(\|\nabla_g^2W\|_{g,g\to e}\le b_2\) everywhere. Choose \(2\delta<s<2r_0\), put \(C_s=(1-s/(2r_0))^{-1}\), assume \(a C_s<1\), and set \(\nu=\sqrt{2(1-\sqrt{1-a^2})}\). A lower bound for the new reach is the reciprocal of
\[
 \max\left\{
 \frac{(r_0^{-1}+b_2)C_s^2}{(1-a C_s)^2},
 \quad
 \frac{r_0^{-1}+2\nu/s+4\delta/s^2}{(1-2\delta/s)^2}
 \right\}.
 \tag{6}
\]
For a baseline chord of length \(d<s\), project its straight segment to the original shell. Each point of the segment lies within \(d/2\) of one endpoint. Nearest projection on this portion has Lipschitz bound \((1-d/(2r_0))^{-1}\). Indeed the original normal-chord ball inequality gives \(\langle z-p,q-p\rangle\le |z-p||p-q|^2/(2r_0)\) for \(p=\pi z\); use it at both projections and Cauchy–Schwarz. A shortest intrinsic geodesic joining the two material points has length at most \(C_sd\). The new chord has length at least \((1-a C_s)d\), and the image of that original unit-speed geodesic has acceleration bounded by \(r_0^{-1}+b_2\). Its initial tangent is tangent to the new surface. Twice integrating gives the first displayed normal-chord bound.

For \(d\ge s\) the new chord has length at least \(d-2\delta\). The normal of the new immersion, oriented continuously from the old, has original tangential projection bounded by \(a\), since \(n'\cdot(dF+dW)=0\). The interpolation \(F+\tau W\) is an immersion for \(0\le\tau\le1\), and the continuous choice of signs gives \(|n'-n|\le\nu\). Twice the absolute normal component of the new chord is at most \(d^2/r_0+2\nu d+4\delta\). Dividing by its squared length proves the second bound. The two lower chord estimates also prove injectivity. Compactness gives an embedding and the global normal-chord characterization of reach gives (6). This transfer uses an actual original full reach lower bound. The independent ordered normal-pair measurements and the normal-tube conditions of R807/R857 still apply directly when that prior bound is unavailable.

## 5. The physical field in Run102

On each true central connector let \(s=(l-l_*)/(L-2l_*)\), where \(l_*\) is the physical edge of its Cauchy and matching strips. Use the polynomial \(64s^3(1-s)^3\) on \([0,1]\), extended by zero. Its value and first two derivatives vanish at both ends. Multiply by a radial Chebyshev polynomial, a material-angle sine or cosine and a factor \(t T_m(2t-1)\), with three independent Cartesian components. The actual field is a single finite sum at all phases. Its entire spatial two-jet vanishes at \(t=0\) and along the fixed end neighborhoods. Its geometry is computed by differentiating this same sum and the true Run96 Cartesian position. The Run99 positive moment construction supplies a separately tested physical foundation. A central Cartesian correction preserves its real rim data and can change its interior speed and second form. Those actual costs are measured on the corrected field.

The full matrix-free Cartesian solve includes the complete original initial Gram, second form, normal proximity, moving world flow and R888/R890 boundary-response targets. A subsequent finite selected-response solve explicitly forms the physical Cartesian rows from the true transpose, the independently evaluated normal kernels (2), their ranks, and their measured difference under finite quadrature. It reports actual before/after response and full costs at the accepted physical word. Both foundations receive the same entire observation and mesh budgets. The stored shape's exact coefficient sum bounds \(\delta\) on the entire time interval; full intrinsic derivative and reach bounds require more than that sum. The estimates (4)–(6) and the R890 reconstruction constants have not been verified for a successful README candidate.
