# The two complete free cap rows on material midpoint Cauchy data

At the R607 lock, let \(L_{ej}\) test the defect in the true cap boundary condition at the physical turn \(e\) against \(e_j\), for \(e_0=1,\ e_j=\sqrt2\cos(3j\theta)\). Launch a homogeneous solution of the negative material wave from its common midpoint \(m=5.45176731631273\). Use increasing material time for the momentum at both ends. In the R614/R615 type-fixed operator the ten functionals are
\[
 L_{Sj}(v)=\langle\Lambda_S e_j,y_S\rangle-\langle e_j,p_S\rangle,
 \qquad L_{Nj}(v)=\langle\Lambda_N e_j,y_N\rangle+\langle e_j,p_N\rangle .
 \tag{1}
\]
Each \(\Lambda\) uses its entire positive wing, true cut and regular polar extension. The material coefficients retain the measured \(F\) and the prescribed \(\chi F/C\) correction. The angular measure is \(d\theta/(2\pi)\).

**Seven of these true equations have a common right inverse of norm less than 9.83149** from the seven-dimensional \(\ell^\infty\) norm to the midpoint coefficient \(\ell^\infty\) norm. The rows are south \(j=2,4\) and north \(j=0,1,2,3,4\). The trial space uses only fourteen explicit even midpoint directions in modes through eight. The solution, caps, propagation and tested conormals are unprojected. A separate certificate applies to all five rows of each single wing.

| Physical rows | Midpoint column support, with \(2j\) for height and \(2j+1\) for momentum | Neumann error below | Right inverse below |
|---|---|---:|---:|
| South \(0,\ldots,4\) | \(0,1,2,3,4,5,7,11\) | .982422 | 353.69 |
| North \(0,\ldots,4\) | \(0,1,3,4,5,6,7,9,10,11,13\) | .376954 | 3.36525 |
| South \(2,4\) and north \(0,\ldots,4\) | \(0,1,2,3,4,5,6,7,8,9,10,11,12,17\) | .786134 | 9.83149 |

## Testing a free turning height

Fix one of the five input heights \(g\). Let \(H_g\) be its saved P4 trial with the true regular outer extension, \(P_g\) its full signed equilibrated endpoint pressure, and \(U_h\) the true cap extension of an arbitrary turning height \(h\). Since \(H_g-U_g\) has zero turning height, stationarity gives the exact identity
\[
 \langle\Lambda g-P_g,h\rangle=a(H_g,U_h)-\langle P_g,h\rangle .
\]
The R614 ground-state identity with its original Robin charge gives \(E(z)=a(z,z)+R_e\|h\|_2^2\) for the price of its positive volume and cut terms, with \(R_S=1.719,\ R_N=1.399\). On the right-hand side the same integration by parts and complete weak physical coefficient prices as in the [five-height cap forms](2026-12-09-e68bc6c3-R634-both-complete-physical-cap-height-forms.md) give
\[
 |\langle\Lambda g-P_g,h\rangle|
 \le r_g\sqrt{E(U_h)}+(b_g+\epsilon_g)\|h\|_2 .                 \tag{2}
\]
Here \(r_g\) is the corresponding zero-height residual energy price. The additional boundary terms in (2) are essential. In the near zone the transported value is its transported turning value plus the integral of the covariant radial derivative. The determinant bound for the drift (\(|c_\theta|\le 20000\) on the \(10^{-5}\) near zone) and the ground profile give a factor below 1.2 for the first term. The integral retains its previous factor \(1.2\sqrt{(t_{\max}+\Delta)/.05}\). Hence for each old near-zone Gram diagonal with this latter factor, multiplication by \(\sqrt{.05/\Delta}\) bounds the additional coefficient of \(\|h\|_2\). The reader adds the true-root pad value term with factor \(1.2\Delta\), using both angular derivatives of the saved equilibrium and the full root coefficient bounds. The cut mean contributes at most \(1.2/f_{\min}\) times
\[
 (|\mu_0|+\epsilon+\delta)|\langle H_g\rangle_{\rm cut}|
 +(\epsilon+\delta)\|H_g^\circ\|_{H^{1/2},{\rm cut}},
\]
where \(f_{\min}=.402,.2326\) respectively. The mean-free test trace is paid by its true polar gradient bound. The original bulk reserve, weak Gauss test with cutoff vanishing near the root, and the gradient terms remain bounded by \(E\). The branching by wing in the reader distinguishes the two saved physical root Gram representations.

The computed \(P_g\) has all orders \(0,\ldots,771\), from the signed cubic bank with 709 orders and the 64-order trial. For the numerical error \(\epsilon_g\) the reader forms a nonnegative angular envelope on all overlapping native cells and integrates absolute values of all radial trial coefficients and their derivatives. For trial order \(i\), output \(j\), the flux contraction uses \(3j(|S_{|i-j|}|+|S_{i+j}|)\); the value contraction uses \(9ij(|G_{|i-j|}|+|G_{i+j}|)+|V_{|i-j|}|+|V_{i+j}|\). Both signs are retained. The first contraction uses the assembled trial coefficients with factor \(2.001\,10^{-8}\). A second contraction with absolute shape and coefficient factors costs \(10^{-11}\), followed by \(10^{-9}\) per output coefficient and the outward vector norm. These allowances are for the numerical primitive of the named model. The physical coefficient change and genuine polar response occur in (2) independently.

| Wing | Five upper bounds for \(b_g\) | Largest \(\epsilon_g\) | Five upper bounds for \(r_g\) |
|---|---|---:|---|
| South | .000241, .001393, .002739, .004086, .005437 | .000000756 | .002931, .000619, .000457, .000341, .000283 |
| North | .000072, .000200, .000392, .000588, .000783 | .000001949 | .001028, .000444, .000427, .000479, .000516 |

## The critical whole trace of each actual wave

Use the original outward tent on the positive wing with \(n=3|j|\),
\[
 d_j=\min(.00589998,(6D/(cn^2))^{1/3}),\quad
 k_j=J(D/d_j+cn^2d_j^2/12+100d_j)+R_e,
\]
using the width cap at \(j=0\). The south triple \((J,D,c)\) is \((1.09360,2.361861,58)\), the north triple \((1.004634968,.813586444,49)\). The transported tents have zero height at their outer face. The positive form and the true Dirichlet minimum yield \(E(U_h)\le\sum k_j|h_j|^2\). This estimate needs a genuine \(H^{1/3}\) height. A global \(H^{-1}\) end error alone does not control it.

For an arbitrary unit material conormal in a dyad \(n\le |j|<2n\) (\(n=256,512,\ldots\) now denotes the index before multiplication by three), test the propagated seed by conservation of the Wronskian. The [primitive-energy comparison](2026-12-08-e68bc6c3-R596-unweighted-interior-physical-green.md) and its [actual R607 gains](2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md) apply at the true root with \(\ell=.00079(256/n)^{2/3}\). The ratio \(a/J=wW e^{-\int H}/Q_0<124\) and \((D/J)^{-1}=wWQ_0e^{\int H}<270\) follow from \(w<1.726,\ W<4.427,\ .0805<Q_0<27.06,\ e^{|\int H|}<1.30\). At the switch the true curvature exceeds \(\mu\ell\), with \(\mu=20.35,2.1964\) on the two inward collars of depth .0008. The primitive test norm at the midpoint is at most
\[
 C_n=G_0\big(\ell\sqrt{124}+\sqrt{270/(\mu\ell)}/(3n)\big),
\quad G_0=(6.646967,\ 2.180195)\,1.00052 .
\]
The formula retains both temporal components and all intermediate angles. Pair this test at the midpoint with the *specified* original Cauchy datum. For a unit momentum seed the multiplier is \(\sqrt{3.099}\). For a unit height seed it is .3951 in the mean and \(3j\sqrt{\sup T_m}\) otherwise, by integration against the primitive of the test pressure. At this section \(T_m=G+S^2/(-D_c)\); the original complete-circle lower bound \(-D_c>.34237185\) and the actual native cubic with the physical coefficient adjustments give \(\sup T_m<.410101\). These yield each whole dyadic height norm. Orthogonality of outgoing angular dyads sums their squares. For \(L^2\) the geometric factor in the squared sum is \(1/(1-2^{-4/3})\); for the \(k_j\) energy it is \(1/(1-2^{-2/3})\), using the admissible rescaled tent of the first dyad. Counting the full first shell for the projection \(j\ge257\) is an upper bound.

Through 256 the original true-root Cauchy receipt supplies the signed height and pressure centers, twelve joint low-prefix error bounds and the separate unprojected negative-order bound. For \(\|h\|_2\) and \(\sqrt{E(U_h)}\) the reader takes the least cumulative prefix partition price and adds the exterior by orthogonality. For \(\langle P_g,h\rangle\) it compares the full \(H^1\) model pressure times the original \(H^{-1}\) height error with the prefix costs plus the full \(257,\ldots,771\) dual tail. The true pressure coefficient error in (1) is then added at its physical order. A final absolute scalar-product allowance precedes the outward rounding. In the 66 even directions the numbers of strictly signed coefficients in the five rows are respectively \(1,9,17,18,22\) south and \(4,10,12,18,19\) north. Reflection makes each tested functional vanish on all 64 odd directions.

## Right inverses and the remaining boundary equation

Write \(C\) and \(R\) for the matrices of centers and entry radii of any chosen row family, so \(|M-C|\le R\) entrywise for its actual map \(M\). The [independent rational checker](r508_physical_material_integral/r634_cap_wave_right_inverses.py) stores positive rational row scalings \(D\) and a sparse rectangular trial \(X\) for each of the three families. It computes
\[
 q=\big\||I-DCX|+DR|X|\big\|_\infty<1,\qquad
 \|X(DMX)^{-1}D\|_\infty
 \le \|X\|_\infty\|D\|_\infty/(1-q).
\]
Every entry of the saved binary64 input is converted exactly to a dyadic rational. The proposed decimal coefficients are read as rationals. No floating solve is used for acceptance. The trial uses the same physical midpoint launch for all rows, so the simultaneous result retains both entire negative-band evolutions and both whole cap responses.

In a two-ended Cauchy formulation split the midpoint input into the columns of \(X\) and any algebraic complement. If the seven boundary residuals at the chosen complementary state \(u\) and the three controls \(c\) are \(M u+Bc-f\), their correction is \(-X(DMX)^{-1}D(Mu+Bc-f)\). Insert this *same correction* in every remaining boundary, gauge and phase row. The 61970-dimensional equation in R634 already uses the slow southern launch, the complete cap graphs and an eliminated exterior. The fourteen midpoint launch directions here are independent Cauchy data before those eliminations. Transferring this certificate to that Schur matrix still requires the genuine opposite-cap pairing with the omitted midpoint projection and both exterior feedback arms. Its open dimension remains 61967 slow traces and three controls.

## Source and reproduction

The [physical reader](r508_physical_material_integral/r634_free_cap_rows.py) and its workflow were committed together at 7d2bdf798cb9b1b9eb2f38b60f2bfee64bf30622. Run 48404684461, job 148663582400, performed its actual pull at 2026-12-09 21:03:28.282630 UTC at that commit. The root and topic README blobs were b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12. Artifact 16336155492, archive SHA256 9445ed25043b7a5175d2e870c0712fa27adaaf7ed1d1e59a71c7e9dd84d1a611, contains the six outputs. The signed south and north row archive SHA256 values are 2010a7c15a8fe2c67f6c233671dc322060abdb6378c4723a81ca35650e556cde and c92a583e6964a0f604fa478582f9cfcbc1b6f31bf23e00dee7622a51c589b24a. The cap-trial forms and both 772-order primitive files reproduce their earlier hashes. Run the independent checker with the extracted artifact directory as its argument.
