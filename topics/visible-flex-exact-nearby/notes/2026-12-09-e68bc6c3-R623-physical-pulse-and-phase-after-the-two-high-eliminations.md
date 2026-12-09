# The original pulse and phase on the two corrected material trial fields

At the R607 lock write \(H_w=w_1H_F+w_2H_R\) for the two original high fields and \(U_w=X_w+z_w\) for the continuous material trial. The two rows below use the physical directions \(w_+=(33/64,1)\), \(w_-=(1,-5/8)\) before any division by their lengths. The error on the original compact-control action of \(H_w-U_w\) is below \(5.031\,10^{-9}\) on both directions. The four other physical observations use the original signed six-row receipt. The last row is the scalar rotation derivative in normalized cycles.

| Absolute upper bound | \(w_+\) | \(w_-\) |
|---|---:|---:|
| \(\lvert P_\xi(U_w)\rvert\) | \(1.809074\,10^{-11}\) | \(3.250723\,10^{-10}\) |
| \(\lvert P_\xi(H_w-U_w)\rvert\) | \(4.780557\,10^{-9}\) | \(5.030197\,10^{-9}\) |
| \(\lvert\ell(U_w)\rvert\) | .019556413 | .539740196 |
| \(\lvert\ell(H_w-U_w)\rvert\) | .028754932 | .551563598 |

Use the complete energies \(E_{ik}(w)\) of the P6 trial \(X_w\) on each of the original 4119 elements. Here \(k\) runs through its physical radial derivative, angular derivative and value. The native producer integrates the square of the actual shared combination in the mass-normalized Fourier basis. It uses the complete degree-twelve integrand, the original cell lengths, both signs through real Fourier orthogonality, the zero harmonic and an evaluation allowance. Its two correction elements are retained separately. [Native energies and continuous turning corrections](2026-12-09-e68bc6c3-R623-native-cubic-defects-and-the-continuous-turning-pressures.md)

**The compact pulse.** Apply the R608 estimate for the three differences of the whole signed physical densities relative to the original R497 centers. The multiplying weak value \(N m\) has its own \(H^1\)-dual price. The support consists of the 17 original elements with indices 3142 through 3158 and is disjoint from the two independent correction elements 1216 and 3159. In particular the weak action on \(U_w\) equals that on \(X_w\) for every one of these terms. Its new price for the field and metric change is bounded by
\[
 \sum_k d_k\sqrt{\sum_{i=3142}^{3158} E_{ik}(w)}
       +1.47\,10^{-14}\sqrt{\sum_{i,k} E_{ik}(w)},\qquad
 d=(1.54279,1.16370,2.47259)10^{-11}.
\]
The last square root uses the entire meridian. The original separate prices for the eight signed coefficient channels, numerical model of the pulse, integration and accumulation of the signed reference action are retained from the two trial directions, with absolute coefficients only on these errors. The R608 estimate already includes the true \(d_1A_3,d_1\) variation, the reference residual in the angular and value slots and the physical weak normalization. The true caps and gauge rows of this direct control vanish. [R608 actual compact column](2026-12-08-e68bc6c3-R608-original-control-material-difference.md) · [Signed compact-control moments](r508_physical_material_integral/r623_material_probe_compact_control.py)

On the plus direction the three support norms are below \((.145015,.798390,.001614)\). On the minus direction they are below \((4.058891,21.612825,.035028)\). The three physical differences cost respectively less than \(1.156804\,10^{-11}\) and \(3.149948\,10^{-10}\) in total. The two weak prices are below \(6.608\,10^{-14},1.79539\,10^{-12}\); the remaining reference prices are below \(6.45663\,10^{-12},8.28196\,10^{-12}\). The centered signed contractions and both interval endpoints are saved.

**The physical scalar phase.** On each of the four arcs let \(b_{ik}\) be the smaller certified squared coefficient error between the actual field card and its recentered physical label card. The original signed center is the contraction of the seven P6 shapes against the physical row, with the positive arithmetic errors and assembly price retained. Its field error is bounded by
\[
 \sum_{i=1216}^{3159}\sum_k \sqrt{b_{ik}E_{ik}(w)} .
\]
Neither a second angle normalization nor an extra time step multiplies these integrals. The arcs meet at original nodes 1702, 2188 and 2674. Costs for the two zero-end corrections, including the derivative complement, are taken independently from the original six-row calculation. Together they are below \(1.125668\,10^{-6},1.585630\,10^{-6}\). The full reference arithmetic costs are below \(3.232202\,10^{-7},4.155160\,10^{-7}\). The positive radial/angular/value costs are \((.010089641,.009419254,.000046056)\) and \((.286484190,.252234101,.001019602)\). The genuine high-field observations, including the opposite endpoints, are then subtracted using the original sign in \(H_w-U_w\). [Actual high phase and original endpoint controls](2026-12-09-e68bc6c3-R623-original-phase-and-corrected-positive-columns.md) · [Six original signed observations](r508_physical_material_integral/r623_shared_scalar_physical_observations.py)

## The phase derivative after both high directions are retained

For the two additional amplitudes \(y\) in the original \(F,R\) coordinates and the original pulse displacement \(x=\delta\xi\), first eliminate the continuous 355-angle four-border material system. This leaves the three-coordinate equation
\[
 M_4 y+c x=f,\qquad \phi^Ty+s_\xi x=b .
\]
Here \(f,b\) are the reduced high and phase sources after this elimination. The two independent rows \(c,\phi\) have their original output coordinates. The material inverse correction is part of the estimates below. In run 48308409223 (archive 16286014853), including the two revised observations above, the true phase-eliminated matrix \(M_5=M_4-c\phi^T/s_\xi\) satisfies \(\sigma_{\min}(M_5)>.00006857068950\) in the original two Euclidean coordinates. The physical pivot is negative and \(|s_\xi|>.0054792144706\). [R633 full phase and material comparison](../results/R633-the-two-physical-waves-after-the-full-meridian-and-phase-elimination.md)

There is also a signed bound on the pivot obtained in the opposite order. Form the invertible two-by-two matrix \(V\) with columns \(v_\pm=w_\pm/|w_\pm|\) and set
\[
 D=\operatorname{diag}(.0001128400,.0001573893),\qquad
 T=D^{-1/2}V^TM_4V D^{-1/2}.
\]
The symmetric part of \(T\) has one eigenvalue at least \(1\) and the other at most \(-1\), by the two diagonal inequalities in the physical comparison. Its skew part has norm at most \(.00002478946/\sqrt{D_{11}D_{22}}<.186016\), including both independent row orientations. Thus \(\sigma_{\min}(T)>.813984\). The raw \(c\)-coordinates on \(w_\pm\) are bounded by \(3.178944\,10^{-8},9.629747\,10^{-8}\). The corresponding \(\phi\)-coordinates are bounded by \(1.324674,4.980497\). With \(|w_+|^2=5185/4096\) and \(|w_-|^2=89/64\), direct squaring gives
\[
 \|D^{-1/2}V^Tc\|<7.03162\,10^{-6},\qquad
 \|D^{-1/2}V^T\phi\|<354.429 .
\]
The congruence cancels exactly in \(\phi^TM_4^{-1}c\). Its magnitude is below .00306175. In particular the full physical derivative in the pulse coordinate, after eliminating the original entire material block and both additional high variables, has the strict sign
\[
 s_{\rm ext}=s_\xi-\phi^TM_4^{-1}c<-.00241746 .
\]
All norm inequalities use one common physical comparison, with \(\rho=4.79154174\,10^{-10}\).

For clarity, the change from raw ray readouts \((a,b)\) of a physical covector to the \(F,R\) basis is \((5a/8+b,\ a-33b/64)/(677/512)\). The squared Euclidean norm has positive \(a b\) coefficient, so its maximum on a symmetric rectangle is at the same-sign corner. The preceding bounds therefore give \(\|c\|<8.88866\,10^{-8}\), \(\|\phi\|<4.49232\). For arbitrary reduced right-hand sides superposition gives the componentwise inverse bounds
\[
 \|y\| < 14584\|f\|+.23659|b|,\qquad
 |x| < 1.19569\,10^7\|f\|+413.66|b|
\]
whenever at least one right-hand side is nonzero. For the high output use \(y=M_5^{-1}(f-cb/s_\xi)\). For the pulse output use \(x=-\phi^TM_5^{-1}f/s_\xi\) on a pure high source and \(x=b/s_{\rm ext}\) on a pure phase source.

For the [two R632 radial columns](2026-12-09-e68bc6c3-R632-radial-column-elimination-and-the-original-phase.md), \(f=0\) and \(b=-a\ell_A(1)\) after adding the exact continuous low particular field. Thus the two-high Euclidean correction from this specific term is below \(1.582\,10^{-7}\) for \(|a|<1.38\,10^{-6}\). With the currently certified remaining pulse radius \(4.1757281\,10^{-8}\), the sufficient condition for this particular source to fit that radius is \(|a|<2.0837\,10^{-10}\). A pure reduced high source alone also fits that pulse radius when \(\|f\|<3.4922\,10^{-15}\). Both conditions are one-sided sufficient tests on the real sources. Every additional reduced right-hand side uses the complete displayed inverse, with the original moving test and genuine lower material rows; the two off-shell and second-order R632 remainders remain separate. The certified strong-domain real eight-slot margin on the original R628 response is \(8.64665\,10^{-7}\). Exploiting that margin for a new increment requires control of its strong lift, including the turning interfaces. The current high P7 test fields enter a weak Galerkin inverse. The remaining finite optical system and the nonlinear neighborhood in R473 require independent estimates.

[Reader](r508_physical_material_integral/r623_shared_ray_phase_and_pulse.py), source e9d93a72b460d82db59feda3750be8a280a74edc, and [workflow](https://github.com/Rogerhu12/math-research-public/blob/06f985b34e99a2b20f71df866975279662ad3d4a/.github/workflows/exact-nearby-e68-r623-shared-ray-phase-and-pulse.yml) completed as run 48307872722, job 148316919177, archive 16285984416. ZIP SHA-256 ba6f3d2899840eb82cc7a2c8fa993c98e8175d4101c503b4e7cc39ea50daf9d4, JSON ebe886c1cedb3d9cd82df94d036d184b3adc38a153de47bca87f19c0c356475e. The native energy member is 30497d102b1e8dfc8e972c61cf102a178fd4418a004728959caa8d6479eeeee4, the six-row input d1b74b5f3b54f02961a04e9ba0fe1b6c9f9c6f4ebc0877b27946795b1150d7d6. The actual pull at 2026-12-09 13:02:19.382982545 UTC reached 37e91015bd37bb826c8886a50f73de7e22806e36. It checked unchanged rule blobs b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12.
