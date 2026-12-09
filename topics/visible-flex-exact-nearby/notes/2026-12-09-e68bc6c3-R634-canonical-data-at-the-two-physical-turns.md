# Canonical displacement and conormal at both true turning circles

Fix the R607 rotation lock, both actual turning circles and the section \(m=5.45176731631273\). Angular pairings throughout use normalized circle measure. For each real orthonormal material order \(1,\sqrt2\cos(3j\theta),\sqrt2\sin(3j\theta)\) through \(j=32\), prescribe at \(m\) the two separate unit data \((e_j,0),(0,e_j)\). These 130 exact solutions use increasing-material-time momentum \(p\) on both halves, including the northern one. This note encloses the **physical endpoint data** of each solution and gives their exact conversion into the two R530 Frobenius coefficients. The complete two positive-wing graphs enter only in the boundary test below. The earlier time-integrated impulse tests have a distinct input.

## Endpoint results

For each end, the four projections from midpoint height or pressure to endpoint height or pressure have the following strict lower singular bounds. Each projection retains both real parities and the mean in the stated *material* orders. All intermediate angular orders and the full type-fixed potential remain in the equations.

| Endpoint and projection | \(h\gets h\) | \(h\gets p\) | \(p\gets h\) | \(p\gets p\) |
|---|---:|---:|---:|---:|
| South, \(|j|\le4\), nine real functions | .1186679 | .0361743 | .4482057 | .0446690 |
| North, \(|j|\le2\), five real functions | .1368576 | .8341353 | .0568377 | .3282119 |

The two \(2\times2\) **joint material mean** matrices have the following entrywise enclosures. Rows are actual endpoint \((h,p)\), columns unit midpoint \((h,p)\).

\[
 S_0\in\begin{pmatrix}
 [1.16462535,1.18266660]&[-1.39211500,-1.37896459]\\
 [-.50209057,-.49635404]&[1.47986403,1.48424584]
 \end{pmatrix},\quad
 N_0\in\begin{pmatrix}
 [1.06590531,1.09229423]&[1.72553820,1.74299906]\\
 [.06664340,.06929865]&[1.03925155,1.04247527]
 \end{pmatrix}.
\]
Interval evaluation of \(ad-bc\) gives \(1.02451<\det S_0<1.07092\), \(.98695<\det N_0<1.02370\); division of the determinant lower bound by the Frobenius-norm upper bound gives \(\sigma_{\min}(S_0)>.42570,\ \sigma_{\min}(N_0)>.42778\). In particular the angularly nonconstant part of the south Wronskian pairing of the two exact mean-launched columns is **strictly below \(-.02451\)**. Indeed the full Wronskian of the propagated columns is one, the constant part is exactly \(\det S_0\), and the constant and nonconstant parts pair orthogonally. The south mean by itself therefore omits a signed angular contribution. The four larger single-slot tests are separate compressions.

## Dual estimates at the actual endpoint

Use \(z=\sqrt{-w^2K}\), \(D_c=CJ,\ S_c=-MJ,\ G_c=J(M^2+KW)/C,\ V_c=w^2J(2K+3F/W)\) at the fixed R607 point. With \(a=-1/D_c,\ c=S_c/D_c,\ G_c-S_c^2/D_c=z^2d,\ d=1/(QwW)\), the state satisfies
\[
 y_\tau+c y_\theta=a p,\qquad
 p_\tau+\partial_\theta(cp)=\partial_\theta(z^2d y_\theta)-V_c y.
 \tag{1}
\]
The height and momentum defects of the literal trial are \(\eta_1,\eta_2+\partial_\theta\eta_3\) from equation (2) of the [signed physical midpoint action](2026-12-09-e68bc6c3-R634-the-signed-physical-midpoint-action.md). This includes the entire true \(3F/W\) term. The signed angle flux in (1) includes the original type substitution. Use the actual strong energy
\[
 E_1^2(u,v)=\int (d|u_\theta|^2+a|v|^2/z^2+4|u|^2/a).
\]
The dual Cauchy estimate for the defect paired by the Wronskian is the time integral of \(E_1\) times
\[
 F_j=\big\{(z^2/\inf a)\|\eta_1\|_2^2+(\sup a/4)\|\eta_2\|_2^2+
             (1/\inf d)\|\eta_3\|_2^2\big\}^{1/2}.
\]
Denote by \(I_j(t)\) its cumulative upper integral from \(m\) to \(t\), using positive time length on either half. On each native slab we use its **whole** endpoint cumulative upper bound. The time RMS ledger integrates the degree-six reference residual and adds all true coefficient and angular-compression discrepancies. Its last partial slab reaches the exact \(m\). Both genuine root uncertainty intervals are also covered. Holding the *approximation* constant on the tiny bracket gives a finite residual there; (1) continues the exact solution to the actual root.

Let \(b_e=6.092,1.926\) in south, north order. Every inward subinterval uses this energy growth bound. In the positive two-slot Perron product, applying the nonnegative rates only on a subinterval and extending by identity on both remaining portions is majorized by the original full ordered product. The equivalent scalar integrated growth estimates use positive rates throughout. The bridge at the strong/primitive comparison stays in its original order. See the [subinterval verification in the eight-group comparison](2026-12-09-e68bc6c3-R634-complete-eight-group-midpoint-exterior.md) and the estimates for (1) in the signed midpoint action. The adjoint uses the same inward homogeneous evolution under the Wronskian.

For the endpoint pressure test take data \((g,0)\) at the true circle. Its initial energy is at most \(\{d_*\|g_\theta\|_2^2+4(1/a)_*\|g\|_2^2\}^{1/2}\). The conormal zero at the root has zero limiting \(p/z\) energy there by (1) for smooth \(g\), and the finite-energy statement follows by completion. Wronskian duality therefore bounds the column error by \(b_e I_j(e)\) times this test norm.

For endpoint height, the direct unit conormal impulse has a singular strong slot at the root. Subtract from the exact test the explicit correction \((0,\chi g)\), where \(\chi=1\) on \(0\le t\le d_0/2\) and then decreases linearly to zero at \(d_0\), \(t\) denoting distance to the actual root. Also allow \(\chi\equiv1\). The remainder has zero endpoint data, with forcing of absolute form \((\chi ag,\chi' g+\chi\partial_\theta(cg))\). For \(\|g\|_2\le1,\ \|g_\theta\|_2\le n\), a time majorant of its strong forcing is
\[
 B_\chi=\chi\sqrt{d_*}(\|a_\theta\|_\infty+a_* n)+2\chi\sqrt{a_*}
    +{\sqrt{a_*}\over z}\{|\chi'|+\chi(\|c_\theta\|_\infty+c_* n)\}.
\]
Thus its energy at an interior point costs at most \(b_e\) times the inward integral of \(B_\chi\). Pair the explicit correction directly against \(\eta_1\). Changing the order of the two integrals gives the certified endpoint height error
\[
 \int\chi\|\eta_1\|_2\,|d\tau|
       +b_e\int B_\chi(t) I_j(t)\,|d\tau| .                         \tag{2}
\]
Each of 15 choices is a complete upper bound for the *same* true functional. A column and an output norm can use their own best choice. For \(|j|\le r\) take \(n=3r\). For the last saved row take \(n=1\) for the full unit \(H^1\) test ball; this gives a genuine \(H^{-1}\) error over every output Fourier order, including the tail beyond the 257 trial coefficients. At a discontinuity of \(\chi'\) integrate its bounded piecewise derivative; the cutoff itself is continuous.

The root integral in (2) uses \(z^2\ge\mu_e t\) on \(t\le.0008\), \(\mu_S=20.35,\mu_N=2.1964\). After distance .00002 the original full-half estimate is \(1/z<152\). On a mixed slab the program covers both portions, and a positive native \(z\)-floor can further reduce the total on that same slab. The endpoint pulse and ramp are priced on the complete uncertainty interval. The unweighted first defect uses the original separate RMS values of \(g,y_\tau,y_\theta\) through \(|\eta_1|\le a_*(|g|+|\delta D||y_\tau|+|\delta S||y_\theta|)\).

For the real derivatives of \(a,c\), the original negative-strip bounds give \(\Re W>.612,\ |M|<1.476\) on \(|\Im\theta|\le.005\). The degree-98 original \(C\) has magnitude at most \(7.526\exp(98\cdot .045)\), with \(|\delta C|<.000053\). These imply \(|D_c|<1400,\ |S_c|<3.1\). Add the complex modulus of the 709 signed polynomial to bound the difference on widths .0009, .0018, .005. A scalar analytic difference of real bound \(E\) and strip bound \(M\) has real derivative bounded by \(e E\max(1,\log(M/E))/\sigma_0\) on strip width \(\sigma_0\), by three lines and Cauchy. Add the exact finite-polynomial derivative envelope. The true real \(a_\theta,c_\theta\) follow by the quotient rule and can be intersected with \(21000,1275\). The root pad uses those original global bounds. Every sum, integral and conversion is enlarged by the source's prescribed arithmetic margins. Angular parity is invariant for the exact R607 operator. The Hilbert–Schmidt norm over all selected input columns bounds the projected operator error including both angles.

## Conversion to the original slow and fast boundary rows

Let \(X=3\theta\), \(\Phi_X=Q/q_e\), \(q_e=\langle Q\rangle\), \(Z\) the actual endpoint label, \(\psi(Z)=\Phi(X(Z))\), \(T_\nu u=(\psi')^\nu u\circ\psi\), and \(L=\sqrt{q_e/(wW)}\) in the curvature angle. Let \(\beta=(|k'_e|/q_e^2)^{1/3}\) and \(\sigma_0=C_1+\kappa_2/(5\kappa_1)\) be the positive-side order-zero shift from R530. For a free canonical endpoint pair \((y,p)\) use \(\epsilon_S=+1,\epsilon_N=-1\). Both saved momenta use \(+\tau\), and the common-drift material inward derivative is \(\epsilon_e a p\). In Wronskian-one coordinates its pair is
\[
 c_1=(2/3)^{1/3} R_*^{1/2} T_{1/6}(L\sqrt\beta\,y),\qquad
 c_2=(3/2)^{1/3} R_*^{-1/2} T_{5/6}\!\left({L\over\sqrt\beta}
                           [\epsilon_e a p-\sigma_0 y]\right).          \tag{3}
\]
The unlabelled arguments in (3) are written in the curvature angle; the stored material functions are composed with its inverse first. Here \(R_*(3j)=\Omega^{2/3}r_c\Gamma(3|j|/\Omega+5/6)/\Gamma(3|j|/\Omega+1/6)>0\), including \(j=0\). To verify (3), (8) of R530 gives the two face coefficients \(Z_0=L\sqrt\beta\,y,\ Z_1=(L/\sqrt\beta)(\epsilon_e a p-\sigma_0y)\). Apply the two label weights and divide their physical slow and fast factors by the Wronskian-one factors in R530 (16). The coefficients in front of (3) are reciprocal. The angular weights add to one, \(L^2 a\,d\Phi/dX=1\), and the real shift \(\sigma_0\) cancels in the skew pairing. Hence (3) transports the canonical Wronskian with precisely the inward sign \(\epsilon_e\). This also checks both endpoint momentum conventions independently. The normalized slow trace of R615 has the further diagonal \(D_j^{-1/2}c_1\).

For the actual positive wing its full boundary equation is \(c_2=(I+E_e)c_1\). Apply (3) **before** projecting to a finite label set. The northern read uses the adjoint graph in the Wronskian. The two functional means of (3) include the physical density \(Q/q_e\) and factors \((\psi')^{-5/6}\), \((\psi')^{-1/6}\), respectively, after changing normalized integration from \(Z\) back to \(X\). In particular the signed material means above are inputs to this transformation. They do not by themselves evaluate the cap graph on a label mean. For any explicit complete test pair whose two material pullback weights belong to \(H^1\), the saved \(H^{-1}\) radii can be paired with their actual \(H^1\) norms. Low material projections can instead use the saved radius at their cutoff, followed by a separately priced test tail. Neither end nor any of the three remaining original parameter slots is removed here.

[Original complete cap graph, equations (8), (13), (15)–(17)](../results/R530-the-complete-physical-cap-graphs-in-the-locked-frobenius-variables.md) · [Normalized complete trace coordinates, equation (1)](../results/R615-complete-trace-coordinates-and-the-inhomogeneous-material-comparison.md)

## Reproduction

The [endpoint reader](r508_physical_material_integral/r634_true_physical_turn_cauchy.py) is pinned at 968a63baef38ec4c730fa246942fbf7ee987aaab, blob aaff91c30120130835fdfe2730283f15f9d263d4. Workflow 85beffffb4fd2d1f6e3fa67f56ee52a822875659 reuses the 16 SHA-checked physical seed packets and their 17-job summary (48367914081 / 148534911041 / 16316870733), the 24 original signed banks (48218474371 / 16244027785), and the 4119-element full geometry (48179768720 / 16225684784). The [whole-angular midpoint remainder](2026-12-09-e68bc6c3-R634-the-whole-angular-midpoint-remainder-and-the-two-single-arms.md) supplies the prior Hermitian matrix read and verification convention. All-seed propagation and its residuals are reused.

Run 48377426831, job 148565873600, actual pull/rebase 2026-12-09T18:44:21.559128Z at d0047e4b9c9af123df1be9c9e864f4792d3beef6. Root README b9484a599d60e395cafa7258690df32bca330fc2 and topic README 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12 were checked. Artifact 16322696546, ZIP SHA-256 c524a926358542b5bf754e93a0b479b6d06dd92f9db504c1db92c2fa87184e20, contains the 72 finite row results and all columnwise radii at ranks \(0,1,2,4,8,12,16,24,32,64,128,256\) and in full \(H^{-1}\). The even files have 66 columns, the odd files 64. Each material order has both unit seed slots in that order.

| Member | SHA-256 |
|---|---|
| physical-true-root-0-0.npz | 2dc8a9d9fbe33f76ea6fafca068a57ac1cc32b7705cca1678a55e01676b55b96 |
| physical-true-root-0-1.npz | 9f3ba3d85b29530655319e3edaaeaefbecb86a5e8530c3f4d57dfbe041b01f3a |
| physical-true-root-1-0.npz | c6daa26aaade5d182a0b9bfac2ad84d2d021c383d5a56e6c455f9aacd594eda1 |
| physical-true-root-1-1.npz | 199607cff8583147a309f549f5424fa181f00ace07a96b685b7487d62c6230da |

The outstanding physical finite Schur problem, its three original parameters and its nonlinear use have the scope in the eight-group reduction and the current GAPS file.

## Joint physical Cauchy and two-boundary reads

On the same 130 exact solutions one can test two simultaneous physical conditions. Take the material projection through order \(K\) at the indicated ends, and prescribe both midpoint slots through that same \(K\). Thus each side of the square matrix has \(2(2K+1)\) real coordinates. The first two choices read both canonical coordinates at a single physical endpoint. The last four read one coordinate at each physical endpoint. These use the same midpoint inputs on both halves, the common \(+\tau\) momentum, and both conserved real parities.

| True physical observation pair | \(\sigma_{\min}\), \(K=2\), 10 coordinates | \(\sigma_{\min}\), \(K=4\), 18 coordinates |
|---|---:|---:|
| South height and south pressure | \(>.1935328\) | \(>.01715098\) |
| North height and north pressure | \(>.2761731\) | \(>.08400279\) |
| South height and north height | \(>.2437594\) | \(>.00205573\) |
| South height and north pressure | \(>.0860316\) | \(>.02998755\) |
| South pressure and north height | \(>.3325661\) | \(>.12012060\) |
| South pressure and north pressure | \(>.2463029\) | \(>.03203987\) |

Here is an independently checkable inverse bound for each complete pair. For a given parity let \(A\) be the physical matrix, \(A_0\) the dyadic centers in the corresponding four NPZ files, and \(R\) a literal binary64 inverse candidate. An input group indexes disjoint midpoint coordinates. An observational slot indexes one fixed endpoint and one of its height and pressure rows. For an input column \(j\), write \(u_{ktj}\) for its true Euclidean error through order \(k\) in observational slot \(t\). For each output group \(i\) of \(R\), split each slot into consecutive shells \(I\), drawn from the saved cutoff endpoints. The squared error on an entire shell is bounded by \(u_{\max I,t,j}^2\). Therefore
\[
 d_{ij}=\sum_t\min_{\mathcal P_t}\sum_{I\in\mathcal P_t}
             \|R_{i,tI}\|\,u_{\max I,t,j}
 \quad\Longrightarrow\quad \|(R(A-A_0))_{i,j}\|_2\le d_{ij}.
\]
A finite dynamic program minimizes this upper bound over all allowed disjoint consecutive partitions. For an input group \(l\) take the Hilbert–Schmidt price \((\sum_{j\in l}d_{ij}^2)^{1/2}\) and add the block norm of the verified arithmetic residual \(I-RA_0\). This gives the nonnegative matrix \(B\) bounding all blocks of \(I-RA\). Write \(D_{it}\) for an upper bound for \(\|R_{i,t}\|_2\).

The verifier computes candidates and checks, componentwise, \(x>0,\ Bx\le\rho x,\rho<1,\ Y\ge0,\ Y\ge D+BY\). Thus \(\|A^{-1}\|\le\|Y\|_2\) by the Neumann series and the Euclidean orthogonal decomposition. In particular the verification of the two simultaneous conditions includes every cross-slot block of \(R(A-A_0)\). Zero-order odd coordinates are absent; at other cutoffs the least bound over the two parity subspaces is valid for their orthogonal direct sum. The test runs both the two-slot grouping and the finer shell grouping and uses either valid comparison. A candidate whose componentwise tests fail supplies no claimed bound.

All operator norm upper bounds use \(\|M\|_2^2\le\max_i\sum_j|(M^T M)_{ij}|\). Each computed Gram product receives the entrywise error \(10^{-13}|M|^T|M|+10^{-60}\). Dot products have length at most 66, so the standard binary64 dot-product bound \(66u/(1-66u)\) is below \(10^{-13}\) for unit roundoff \(u=2^{-53}\). The direct residual has the analogous absolute-product price. All other positive reductions and norm comparisons have relative margin \(10^{-11}\) and absolute padding \(10^{-60}\); the final singular floor rounds downward. This certifies the displayed bounds independently of the accuracy of the inverse candidate itself.

The [joint reader](r508_physical_material_integral/r634_joint_physical_turns.py) verifies each of the four input hashes and all dimensions before any comparison. The native read produced joint-physical-turn-reads.json, SHA-256 2f042f6ebab7e1e7356fb78c9b066112fd3bf0fc380fd3ab7ab524a7ffb265ff, from the exact members of artifact 16322696546. It records 54 attempted projections including the larger cutoffs whose two-parity certificates did not close.

These are genuine finite boundary matrices for the material height/conormal reads. They also give certified invertible coordinate maps for the corresponding part of a midpoint trace construction. To use a material height \(g\) as an original cap input, equation (3) first forms its slow trace \(D^{-1/2}c_1\). Its second trace uses the entire true Dirichlet graph. For example, set \(F_e g=(g,\epsilon_e{\cal D}_e g)\), where \({\cal D}_e=a^{-1}\Lambda_e\) is the positive-cap Dirichlet-to-conormal map in normalized material measure and \(\Lambda_e\) is the inward height derivative from R530. For a midpoint test seed \(v\), the corresponding middle coefficient satisfies exactly
\[
 \omega(T(m,e)F_eg,v)
 =\omega(F_e g,T(e,m)v)
 =\langle g,p_v(e)\rangle-\epsilon_e\langle{\cal D}_e g,y_v(e)\rangle .
\]
Thus the first measured term is already available for all physical low \(g\); the second requires the full true cap action, including the angular tail of \(y_v\). Restricting both arguments of \(\Lambda_e\) to the tabulated finite height space would change this formula. Composition of both end maps still includes the complementary middle Wronskian and the three original parameters, gauges and independent phase. The optical finite set and the material projection \(|j|\le4\) are distinct spaces.
