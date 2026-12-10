# Two physical coordinates through every exterior return

At the R607 lock, include southern material heights \(e_2,e_3\) and northern tests \(e_2,e_3\), with \(e_j=\sqrt2\cos(3j\theta)\), in the block solved together with the **entire** frequency-weighted R634 exterior \(P\). The remaining system has **61386 real coordinates**, comprising 61383 trace coordinates and the three original parameter controls. The original two gauges and physical phase row are retained. The cap at each end is the type-fixed physical R614/R615 form on the complete positive wing and regular polar disk. The negative passage uses both time branches of the actual wave, including the mean and actual Gauss potential. This is a fixed-field elimination.

In the original physical \(L^2(d\theta/(2\pi))\) trace units the two added rows have a \(2\times2\) Schur matrix \(S\) with
\[
 S_{22}>2.20565,\quad S_{23}>1.39642,\quad
 S_{32}>3.19168,\quad S_{33}<-.79138,\qquad
 \det S<-6.2025,\quad \|S^{-1}\|_2<2.0493 .
\]
The enlarged block has inverse below \(5.7460\,10^7\) in the product coordinates specified below. Existence and quantitative strong inversion of the remaining finite system, uniform inverse and nonlinear estimates on a common neighborhood, and an exact family with the two actual open grips remain separate obligations. [Previous whole exterior](2026-12-10-e68bc6c3-R634-the-frequency-weighted-sleeve-and-the-sparse-physical-exterior.md) · [True cap incidences and twenty-five bare actions](2026-12-09-e68bc6c3-R634-ten-true-cap-incidences-and-all-critical-pressure-errors.md)

## A real distributional bound for the whole opposite reaction

Use the normalized material angle \(X=3\theta\), the normalized curvature angle \(\phi_X=Q/q\), and the locked label \(Z\), with \(\phi=\psi(Z)\) at an endpoint. All angular measures are normalized circle measure. Launch one of the four named material heights at its own turn with its full signed Poisson conormal. At the opposite turn let \(\rho_\phi\) be its complete conormal mismatch as a density in \(\phi\). Thus evaluation on a curvature height \(g\) is the physical conserved Wronskian against the *whole* cap wave starting there with material height \(g\circ\phi\), up to the common orientation. In particular both the cap of the arriving height and its arrived momentum occur in this one distribution. Write \(\|g\|_{H^s}^2=\sum_n(1+n^2)^s|g_n|^2\).

Put \(\mathcal K_e[h]=(\Lambda_e h,h)+R_e\|h\|_2^2\), \(R_S=1.719,\ R_N=1.399\). This positive form obeys
\[
 \mathcal K_e[h]\le\sum_n k_e(|n|)|h_n|^2,\quad
 k_e(n)=R_e+J_e(D_e/l_n+9c_e n^2l_n^2/12+100l_n),\quad
 l_n=\min(.00589998,(6D_e/(9c_e n^2))^{1/3})
\]
with \(l_0=.00589998\). Here \((J,D,c)_S=(1.09360,2.361861,58)\) and \((J,D,c)_N=(1.004634968,.813586444,49)\). To verify the different tent lengths for one arbitrary superposition, take the single joint lift \(\sum h_n(1-t/l_n)_+e^{inX}\) in the real collar's original launch-angle coordinates. After bounding the three original nonnegative energy terms by the scalar coefficients used for the common tent, Parseval in that angle gives the sum displayed above. The lift vanishes before the end of the collar and belongs to the full energy space. Its minimizing extension for the original form is the whole Poisson solution. A *common* length \(l_M\) also bounds every input of degree at most \(M\) by \(k_e(M)\|h\|^2\). On degrees \(0,\ldots,4\) keep the smaller measured diagonal majorant \(K_{ej}\) of the physical signed form. The numerical rows and all uses of the original cap-error norm are fixed by the [critical pressure certificate](r508_physical_material_integral/r634_critical_cap_residuals.py).

For a unit \(H^{1/3}_\phi\) test, \(h=g\circ\phi\) has \(\|h\|_2<1.42,\ \|h\|_{H^{1/3}_X}<1.69\). Indeed \(1/\phi_X\le1.977(1.008)\), \(\phi_X\le5.227/.91952\). Change measure on the circle for the \(L^2,H^1\) bounds and interpolate. On \(n\ge5\) a bound for \(k_e(n)/(1+n^2)^{1/3}\) is
\[
 K_h=\frac{R_e+J_e(D_e/.00589998+100(.00589998))}{26^{1/3}}+
 \tfrac32J_eD_e^{2/3}(9c_e/6)^{1/3}.
\]
This follows separately on the constant-length and minimizing-length pieces. Let \(K_l=\max_{0\le j\le4}K_{ej}/(1+j^2)^{1/3}\). The five prices \(K_{ej}\) are a simultaneous diagonal majorant of the complete low compression on the five normalized even material modes. In the successful critical cap check, lines 117–125 of `prepare` read the measured symmetric form and entry radii, compute \(R_e+f_{jj}+\epsilon_{jj}+\sum_{k\ne j}(\max(|f_{jk}|,|f_{kj}|)+\max(\epsilon_{jk},\epsilon_{kj}))\), and check each row value plus \(10^{-11}\) against \(K_{ej}\). The inequality \(2|h_jh_k|\le |h_j|^2+|h_k|^2\) proves the joint bound for arbitrary complex coefficients. [Original cap majorant](r508_physical_material_integral/r634_critical_cap_residuals.py)

The triangle inequality in the positive cap seminorm followed by two-component Cauchy–Schwarz gives \(\sqrt{\mathcal K_e[h]}\le 1.69\sqrt{K_l+K_h}=:s_e\).

The strong and primitive energies \(E_1,E_0\) and the exact common latitude are those of R607. For \(p^+=(\Lambda_e+R_e)h\), positivity gives \(|p^+(f)|\le s_e\sqrt{\mathcal K_e[f]}\). The previously certified critical-pressure bounds \(w_{ei}\) apply to every pure pressure satisfying \(|p(f)|\le r_{ei}\sqrt{\mathcal K_e[f]}+b_{ei}\|f\|\), with unrestricted physical angular output and all wave histories. Thus \(p^+\) launched from this turn costs at most \(s_e\min_i(w_{ei}/r_{ei})\) in \(E_0\) at the common latitude. Subtract the real term \(R_e h\) separately. The cost of an arbitrary unit \(L^2_X\) pressure at the middle is bounded by
\[
 W_e=G_{0,e}\left(\ell\sqrt{19.7}+
 \frac{1+21\ell+\sqrt{52}/3}{\sqrt{\mu_e\ell}}\right),\quad \ell=.00029.
\]
This is the original density-drift impulse with its constant component, plus the zero-mean primitive \(\|\partial_\theta^{-1}p^\circ\|\le\|p^\circ\|/3\). The actual root slopes are \(\mu_S=20.35,\mu_N=2.1964\). The pure-height datum with zero pressure costs \(G_{0,e}\|h/\sqrt a\|<5.4G_{0,e}\), since \(a=wW/Q\). For finite smooth input its pressure is \(O(t)\) at distance \(t\) from the true turn, so the primitive energy tends to its stated initial value. Density extends the inequality to these test heights. Altogether the test at the middle satisfies
\[
 E_{0,e}^{\rm test}\ \le s_e\min_i(w_{ei}/r_{ei})+1.42 R_e W_e+5.4G_{0,e}
       <6842\ (S),\quad <4340\ (N).
\]
The entries \(w,r,b,K\) include their original whole-wing errors and are explicit in the new checker. [Actual signed Perron gains](2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md) · [Moving launch and energy pairing](2026-12-08-e68bc6c3-R596-unweighted-interior-physical-green.md)

For a named incident \(f=e_j,\ j=2,3\), write the true momentum as its signed named order-128 pressure plus its error \(d\). On either sign the whole error obeys the same variational bound with its actual \(r_{ej},b_{ej}\); increase the latter by .000003 to cover the recorded pressure tail and face allowance. The named pressure has \(L^2\) norm at most
\[
 \sqrt{K_{ej} k_e(128)}+R_e+r_{ej}\sqrt{k_e(128)}+b_{ej}+.000003 .
\]
Test the true low column on every unit height of degree at most 128, then subtract its full pressure error on that same test space. This retains the mean and avoids assigning any particular signs to its coefficients.

A unit pressure supported up to order \(m\) costs in \(E_1\) no more than
\[
 T_e(m)=G_{1,e}\{\ell_m A_m+\sqrt{19.7/(\mu_e\ell_m)}\},\qquad
 A_m=\sqrt{4.7}(69000+3m\,19.7)+2\sqrt{19.7},\quad
 \ell_m=\min(.00029,(\sqrt{19.7/\mu_e}/(2A_m))^{2/3}).
\]
This is the actual physical drift switch on the original root collar. For the error use the mean and dyads with maximum \(m=2^{i+1}-1,\ 0\le i<23\). The joint diagonal form bound implies that \(d\) divided by the square root of the weights \(2r_{ej}^2 k_e(m)+2(b_{ej}+.000003)^2\) lies in the unit ball on these components. This follows by duality from the single functional inequality using the mode-dependent tents. Use common lengths inside each dyad, so no monotonicity of the optimizing trial is required. The \(E_1\) charge is the square root of the sum of these weights times \(T_e(m)^2\). Above \(2^{23}\) the actual pressure coefficients of this datum obey \(10^6(1+n)\exp(-.0000091n)\); the named pressure is zero there. Testing a singleton at switch length .00029 bounds its strong norm by \(1500+n\) on both sides. The successive scalar ratio of the summed tail is below .999992; the checker buys both angular signs for a total below 1. The pure low-height strong cost is below 135 since \(D=1/(wWQ)\) and \(a=wW/Q\). The computation reserves 1000 for these last two costs. These estimates apply directly to the homogeneous actual waves.

The resulting incident \(E_1\) bounds at the middle are \(47939,53199\) south and \(14250,15242\) north. The middle Wronskian costs at most \(.3951E_1E_0\), including its constant channel. Using .396 gives the four real negative-norm bounds for the complete reactions
\[
 \|\rho_\phi\|_{H^{-1/3}}< 82384700,\ 91423812,\ 38608433,\ 41294672
 \quad (S2,S3,N2,N3).
\]
This is a real estimate for the same object that is continued through the endpoint in the next step. The data and metric are reflection symmetric, so the odd subspace has zero pairing with each of these reactions; taking the Fourier norms and testing both signs preserves the real even sector.

## Continue the entire physical reaction before applying the locked trace map

At each end use the curvature angle as positive collar coordinate, with \(\psi'=1\) for this Dirichlet solve. The original south and north collar depths are respectively .005999 and .014999. The normalized curvature shifts available on all the true wings are \(A_S=.00288,\ A_N=.00270\), equivalently the unnormalized shifts .00096 and .00090. The original positive matrix, complex displacement, coercivity and regular far polar solve were verified on these very collars. In particular this step does not require a larger analytic strip of the final rotation conjugacy. The signed translated bilinear form on two arbitrary collar lifts costs \({\rm MU}=\beta+\beta^2K_0/c\) in the original energy, where \(c\) is the real-part lower bound under common translation. The checker reevaluates that original formula at the two initial and two needed terminal shifts, setting the coordinate derivative to one throughout. It uses the original closed north extension of the radial scalar data. The right sums for the physical displacement and the coercivity guard remain in the computation. On all four contours the physical displacement is below .0037 in \(\theta\) and \(W\) at the actual root has modulus below 2.23. By the same gradient-ratio bounds this last price holds on all smaller curvature strips. [Original physical coordinates, both collar lengths and coercivities](2026-12-08-e68bc6c3-R607-complete-forced-shooting-ports.md) · [Original coefficient calculation](2026-12-08-e68bc6c3-R607-complete-forced-shooting-ports.mjs)

Write \(T_e(l,v)=\sqrt{l^{-1}+l/3+k_{t,e}l^2v^2/12}\), with \(k_{t,S}=25,\ k_{t,N}=60\). Let \(L_e(\eta)=T_e(l,3/(2.71828\eta))\) with \(l\) the smaller of the actual collar depth and \((6/(k_{t,e}(3/(2.71828\eta))^2))^{1/3}\). This prices one shifted unit Hardy test with curvature-radius reserve \(\eta\); its physical angular derivative is \(3\partial_\phi\). For input \(e_j\) its height on the initial contour costs \(\sqrt2\exp(.009j)\), and its derivative costs an additional \(3(2.011)j\). Indeed \(X=3\theta\) has ordinate at most \(3(.002780)<.009\) there and \(X_\phi=q/Q\) has modulus less than 2.011. The lower cap depths above suffice for all these tents.

Take \(A=.0023625\). At the actual launching turn the true momentum density \(p_\phi\) on the strip \(A\) has exponential Fourier norm at most
\[
 \sqrt2\,{\rm MU}_e(A_e)\,L_e(A_e-A)\,
       \sqrt2\,e^{.009j}T_e(l_e,3(2.011)j).
\]
For each Fourier sign shift the cap bilinear form in the direction that gives the decaying test with reserve \(A_e-A\), then combine the two orthogonal tests. The initial normal momentum in the material-clock variables is \(P=\sqrt{wW}\,p_\phi\). The two other initial quantities are \(rY=r\,\partial_x y/\sqrt{wW}\) and \(M u=M y/\sqrt{wW}\), with \(x=\phi/3\), \(r=.024495,\ M=1.3\). Their norms are below 64 using the preceding displacement and derivative bounds. Multiply the pressure allowance by \(\sqrt{w_+\,2.23}\); it exceeds this 64. The complete same-field Hardy material estimate bounds the two arriving quantities \(P,Mu\) by \(U\), namely this maximum times 13000000, on the strip
\[
 A_o=(A-.00002)(.7654).
\]
This uses the original true-root and time-dependent drift proof on its smaller admissible starting strip. The arrival height and momentum density in the true *receiving* curvature coordinate obey \(Y=U\sqrt{w_+\,2.23}/1.3,\ P_o=U/\sqrt{.995(.612)}\), respectively, in the averaged two-boundary Hardy norm. [Whole physical wave on the clock](2026-12-09-e68bc6c3-R634-two-contour-hardy-propagation-on-the-physical-clock.md)

Set \(C=.0017452\) on arrival north, or .0017441 on arrival south. In the receiving curved cap take common deformation \(a=(A_o+C)/2\). Applying the entire receiving Poisson map to the arriving height, and subtracting or adding its physical momentum with the prescribed inward orientation, gives
\[
 \|e^{C|D_\phi|}\rho_\phi\|_2
 \le M_1=\sqrt2\big[P_o+2{\rm MU}_{\rm rec}(a)L_{\rm rec}(A_o-a)^2\,Y\big].
\]
One lift is the actual arriving height, using the derivative loss \(A_o-a\); the other is a unit positive- or negative-frequency test with the loss \(a-C=A_o-a\). A single shifted edge costs at most \(\sqrt2\) times the averaged two-edge norm. The factor 2 accounts for that cost and the two sign tests; the displayed extra \(\sqrt2\) is conservative for the cap and covers the conversion for \(P_o\). The result is an unweighted-curvature density in the normalized circle measure, with every intermediate positive and negative angular order included.

For \(b=.000864\) let \(B\) bound \(|\Im\psi(Z)|\) on both contours \(|\Im Z|=b\). The original endpoint derivative formula with \(r=.000865,\ r_o=.0032,\ z=1.031\) gives
\[
 m_\psi-\delta(v)\le\Re\psi'(u+iv),\quad
 |\psi'(u+iv)|\le M_\psi+\delta(v),\quad
 \delta(v)=z^2vB_0
  \left(\frac{1.671}{B_0(.00384893-r_o)}\right)^{zv/r_o}
       +M_\psi\left[\left(\frac{r}{r-v}\right)^{.0305}-1\right].
\]
Here \((m_\psi,M_\psi,B_0)=(.8103879867,1.529222600,8.248127)\) south and \((.9015611125,1.139416560,1.057009)\) north. Since the bound is increasing, integrate with 128 right rectangles from zero to \(b\). This gives \(B<.001018185\) on arrival north, \(B<.0013740601\) south. At the terminal edge the lower derivative remains above .41. The curved physical sheet remains within \(|\Im X|<.0054\) as \(2.011B<.0054\). [True endpoint derivative source](2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.mjs)

For the single reaction \(\rho_\phi\), write \(M_0\) for its real bound from the preceding section. Put \(t=.00000727\) north or .00000370 south, \(\lambda=(B+t)/C,\ \delta=(1-\lambda)/3\). Direct weighted Hölder on its Fourier series yields
\[
 \|e^{B|D|}\rho_\phi\|_2
 \le M_0^{1-\lambda}M_1^\lambda
       \max\{1,e^t(\delta/(2.71828t))^\delta\}.
\]
Indeed \((1+n^2)^{(1-\lambda)/6}e^{-t|n|}\le(1+|n|)^\delta e^{-t|n|}\), and maximization gives the displayed bound. This interpolation uses the real and complex bounds for the identical complete reaction in \(\phi\). It does not separately control the two real terms in the boundary mismatch and then assume a cancellation in their complex continuations.

At the true test root the remaining integral on a standardized slow coordinate \(v\) uses the physical height \(m(Z)^{-1}d(D)^{-1}v\), where \(m=(\psi')^{1/6}\sqrt{q\beta/(wW)}\), \(d(n)^{-1}<(1+|n|)^{1/6}/.44\). The density is \(\psi'(\rho_\phi\circ\psi)\); thus the complete row reads the Fourier coefficients of \(m^{-1}\psi'(\rho_\phi\circ\psi)\). In particular the Jacobian is present exactly once. On the read strip use \(|m^{-1}|\le (m_\psi-\delta(b))^{-1/6}\sqrt{1.61(2.23)/.91952}\), since \(\beta>1\). Two-boundary subordination under the holomorphic degree-one \(\psi\), with real derivative at least \(m_\psi\), and the two external signs cost at most \(2/\sqrt{m_\psi}\). For subordination, harmonically extend the two boundary values of \(|f|^2\) to the nonnegative periodic majorant \(H\) on the source strip. On each slightly narrower target strip \(H\circ\psi\) is harmonic and periodic. Its two boundary means average to its real-axis mean, since its horizontal mean is affine in the height. On the real axis, \(\psi\) is increasing of degree one with \(\psi'\ge m_\psi\), so this mean is bounded by \(m_\psi^{-1}\langle H\rangle_{\rm real}\). The latter source mean equals the average of the two source boundary means. Domination of \(|f\circ\psi|^2\) and passage to the strip limit give the factor \(m_\psi^{-1/2}\) in norm. The coordinate multiplier above uses the separate derivative floor on the complex strip.

For all \(|n|\ge J\) the remaining norm is bounded by \((1+J)^{1/6}e^{-bJ}/.44\) times these prices. The scalar multiplier decreases from \(J=45000\) onward. The resulting **entire** arm norms, in physical Wronskian units, are bounded as follows.

| True incidence | All \(|n|\ge45000\) | All \(|n|\ge64000\) |
|---|---:|---:|
| S2 | 3.086792 | \(2.43010\,10^{-7}\) |
| S3 | 3.239372 | \(2.55022\,10^{-7}\) |
| N2 | 365.26917 | .000028757 |
| N3 | 373.56058 | .000029410 |

Both readouts are restrictions of the genuine arms, including both caps, every time history and the mean inside the propagation. These bounds apply equally when restricting the external index to the corresponding part of \(P\). [Physical trace and row units](2026-12-09-e68bc6c3-R634-complete-distant-arms-of-the-physical-meridian.md)

## Pairing through the actual nonsymmetric exterior inverse

Write \(B=D^{1/2}W_{\rm phys}D^{1/2}\) for the Wronskian form in original slow coordinates and \(A=L B\) for the raw matching row; on \(P\), \(L_j=-e^{-i3|j|S}/\sqrt3\) up to the specified common orientation. Let \(T=(PBP)^{-1}=(PAP)^{-1}L_P\), so \(\|T\|<29\). Set \(W_\Delta=|\Delta|^{-1/2}\). Let \(C_P=W_\Delta JUPAPW_\Delta\), where \(J,U\) are the diagonal sign and row dephasing used for the 61388 result. The comparison lower form is \(\Re\langle C_Pv,v\rangle\ge\bar v^tF\bar v\), with \(\bar v_i=\|P_iv\|\) on its eight groups. All infinite histories in \(P\) remain in \(C_P^{-1}\).

For \(C_Pv=y\) with \(y\) only in group zero, the same inequality gives \(\bar v^tF\bar v\le\|y\|\bar v_0\). The new calculation certifies \(F-.025 e_0e_0^t>0\), hence \(\bar v_0\le40\|y\|\). Equivalently this is a dual-energy estimate at both occurrences of the exterior inverse; it does not compare a nonsymmetric inverse entrywise with \(F^{-1}\). Since \(T=W_\Delta C_P^{-1}W_\Delta JU L_P\), and the row phases and spectral projections commute, its **compressed** first-to-first norm is \(<40w_0^2/\sqrt3<.000533316\). Here group zero is \(45000\le|j|<64000\) in \(P\), and \(w_0\) is the certified upper bound for its \(W_\Delta\). All internal visits to the other seven groups, including the sparse and infinite modes, are present.

The original directed 49 rectangle prices were extracted verbatim in run 48443791476, job 148802024323, from artifact 16351097741 after its whole ZIP and the nested eight-group ZIP/JSON hashes were verified. The checker rounds each raw upper endpoint upward to a millionth, uses the six already-proved 25.64 reductions, the diagonal fee 2126 on the first five groups, and the conservative last diagonal .253162 and mixed .339062 of the established physical exterior. Enlarging absolute off-diagonal entries and decreasing the diagonal gives a lower comparison on the nonnegative vector \(\bar v\), which is all that is used. The eight pivots after the .025 subtraction exceed .48908, .80486, .80176, .18899, .07166, .04929, .48280, .01504. This log's actual pull was 2026-12-10T00:54:13.111018993Z at 1a794af790a67396e55aefa9a0c26231ab27234a, with both original instruction blobs.

For arm sizes \(n,n'\) (north) and \(s,s'\) (south) at the two thresholds, the correction to the bare entry costs at most
\[
      (40w_0^2/\sqrt3)\,ns+29(n's+ns').
\]
First compress both endpoints of \(T\) to group zero. The exact remainder is \(P_{\rm rest}T+P_0T P_{\rm rest}\), so the one \(64000\)-tail estimate on each term also covers all of its internal low and high excursions. In row/column order 2,3 the respective corrections are below \((.606467,.636444;.620233,.650891)\). Apply them to the four actual intervals of the ten-incidence proof. For a real matrix of signs \((+,+;+,-)\), the determinant magnitude is the sum of the two positive products; the Frobenius norm divided by this lower magnitude bounds its inverse norm. This yields the four signs and both stated scalar bounds.

Use the R615 coordinate replacement independently at the two ends, taking the two newly solved columns \(V_S e_2,V_S e_3\) and test rows \(V_N e_2,V_N e_3\). Their projections to the retained part are independent because it still contains the original low 16384 optical coordinates. Completing each pair by the corresponding orthogonal complement in that finite retained part, and using the full exterior as before, gives the original equations by the R615 triangular coordinate inverse. The removed physical principal block on \(\mathbb C^2\oplus P\) factors by the ordinary two Schur triangular matrices, \(\operatorname{diag}(S^{-1},T)\), and the two actual arms. In these coordinates its whole inverse is bounded by
\[
 (1+29\sqrt{n_2^2+n_3^2})\max(29,\|S^{-1}\|)
                 (1+29\sqrt{s_2^2+s_3^2})<5.7460\,10^7 .
\]
Every coupling from the rest, including the three controls, both gauges and the phase, is transformed by this exact block inverse. No bound for that final Schur matrix is assumed. The equality of the original and new nullspaces follows by block reconstruction. [Complete R615 coordinate replacement](../results/R615-complete-trace-coordinates-and-the-inhomogeneous-material-comparison.md) · [Directed scalar and eight-group checker](2026-12-10-e68bc6c3-R634-two-physical-coordinates-through-all-exterior-histories.mjs)
