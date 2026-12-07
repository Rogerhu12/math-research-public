# The complete directional phase in the genuine nonlinear meridional coordinate

Take the R556 nonlinear field, its actual rotation and signed coefficient from R560, and its two analytic labels from R561. Normalize \(X=3\theta,\ u=3\xi\). Write \(q=-U_-/2\) for the slow-leg phase and \(a=[q(u)+q(-u-\omega)]/3\) for the round trip. The physical definition includes both moving-circle counterterms. Then
\[
 \|q\|_{|\Im u|\le .00075}<10^{23},\qquad \bar a=2\pi b .
\]
The large bound only enters exponentially damped Fourier tails. In particular the **nonconstant** multiplier on the actual exceptional set of indices, after both exterior halfweights, has the following compression bounds. The table includes ordinary differences and reflected sums; unit-modulus diagonal phases preserve the bounds.

| Resonance threshold \(T\) | Minimum \(J\) | Exceptional-to-exceptional cost |
|---:|---:|---:|
| 2 | 8,388,608 | \(3\,10^{-21}\) |
| 8 | 33,554,432 | \(8\,10^{-34}\) |
| 32 | 67,108,864 | \(4.7\,10^{-6}\) |
| 128 | 268,435,456 | \(1.3\,10^{-6}\) |

## Common strip at every material time

In the normalized northern material coordinate \(|\Im X_N|\le .0057\) one has \(|H_0'-1|<.138\). The R561 wide Newton schedule gives \(|h'-1|<.069\) on width .00691; \(1.138(.0057)<.00691\). Thus \(\Re H_N'>.78,\ |H_N'|<1.218\). Integration along vertical lines and positivity of the real derivative give a single-valued inverse on the optical strip of width .00080. For either leg, the R561 bound on \(\partial y/\partial X_N\) gives \(|\Im y|<.002706,\ |\Im X|<.006954\). The density identity gives \(.59<|QX_u|<1.89\), since \(QX_u=(Q_N/H_N')\exp(-\int H)\), with \(-.256965<\Re\int H<.006055\). These statements hold for the true feet of the nonlinear solution.

On this tube use \(.99<w<1.73,\ \Re W>.64,\ |W|<20,\ -\Re C>.45,\ |C|,|M|,|S|<20,\ |p|<6,\ |v_\theta|<3,\ |u_g|<.41\). Here \(p=v_\tau,\ C=B_{22}, M=B_{12}, S=B_{11}, u_g=w_\tau/w\). The two lower real parts follow directly from R561. For the absolute upper bounds apply the degree-\(96\) baseline Bernstein bound in \(y\) to each real jet (degree at most 98 for the frame components, 196 for \(W\)) and add the R556 physical polynomials of degree three using \(\exp(3|\Im X|)\) for each scalar jet. The real base Hessian bounds on the negative band are in R560; the changes of frame and metric follow the same formulas as the input to R561. In particular \(Q=-wC/\sqrt W\) satisfies \(.0996<|Q|<43.25\) with the unrounded upper expression in the calculator.

Cut both ends at inward distance \(\varepsilon=10^{-6}\). The two true root shifts are below \(2.501\,10^{-11}\) and \(4.501\,10^{-10}\). On the larger common interval from old south plus \(.999\varepsilon\) to old north minus \(.999\varepsilon\), 4,131 closed metric boxes give
\[
 .00000204628<-k<.918793,\qquad |k_\tau|<28.880 .
\]
The calculation includes the fitted amplitude and entire compact scalar/metric pulse at \(|x|<3.25\,10^{-6}\). Insert these and the tube bounds into
\[
 d=Q(L+g)^2/(8\sqrt{-k})-w^3WV_f/(2\sqrt{-k})
       -\sqrt{-k}(\partial_\theta\log W)^2/(8Q),\quad
 L=k_\tau/(2k),\quad g=2p(SC-M^2)/(CW)-u_g .
\]
Use \(\partial_\theta W=-2(pM+v_\theta C)\), \(F=SC-M^2-kW/w^2\) and \(V_f=2K/W^{3/2}+3F/W^{5/2}\). Integration with the full Jacobian \(X_u\) over the middle costs \(<5.72\,10^{18}\).

## Endpoint subtraction without complex meridional time

Use real inward time \(t\) and \(\mu=-k/t\) on each end. The signed aligned Taylor model on the first \(5\,10^{-6}\) gives \(2.2<\mu<21,\ |\mu'|<117,\ |\mu''|<8\) even after the actual \(\eta\) change. Define \(A/Q=T,\ a_0(t)=1/(32\sqrt\mu),\ h_0=\pm g+\mu'/(2\mu)\), and \(m=\pm[u_g S/C+pF/(CW)]\). The exact [material regularization](2026-12-07-e68bc6c3-R518-pointwise-body-removal-at-the-two-physical-turns.md) writes
\[
 T=f_0t^{-3/2}+f_1t^{-1/2}+B,\quad f_0=-2a_0(0)/3,\quad
 f_1=2[m(0)f_0-a'_0(0)-4a_0(0)h_0(0)] .
\]
Here \(B(0)=0\) and its characteristic equation in \(\sqrt t\) has the regular source \(G\) given in that note. In particular its derivative terms are \(a_0''/2,\ 4(a_0h_0)'\) and \(f_0 m_t\), taken at fixed material angle and bounded over the entire collar. There is no second radial derivative of the frame in this source.

For clarity, \(|S_t|,|M_t|,|C_t|<10^{21}\) suffice on this very thin strip. In the original scalar, the acceleration restricted to its root time element is a polynomial of degree at most seven in time, with real supremum below 70 from the whole-annulus frame and \(w<1.722\). Distinct original stored material times on the bridge differ by more than \(4\,10^{-16}\) since they are binary64 numbers in \([4,7]\). Markov's inequality on the element followed by Bernstein in \(y\) gives the bound \(2(7^2)70\,\exp(96(.0028))/(4\,10^{-16})\) for its time derivative. The other differentiated numerators involve at most two angular derivatives of \(p\), one of the acceleration, \(k,p\) and \(u_g\); the exact Möbius derivative is below 7.7 in physical \(\theta\), with second derivative below 30 here. The R536 quintic has third derivative below .000141, and R560 bounds the *actual* nonlinear correction's third derivative below .015780 on the two real collars. Their degree-three angular continuation and the frame denominators fit the claimed \(10^{21}\). These estimates do not require any complex-time continuation of the nonlinear correction.

For the real-time derivatives of \(m,g\) use the displayed determinant formulas, \(\partial_\tau W=-2(pS+v_\theta M)\), and \(|p_\tau|\le w^2(|S|+1)+|u_gp|\). To bound the angular derivative of \(f_1\), use the larger physical strip \(|\Im X|<.014\), still within \(|\Im y|<.060\). Bernstein there gives \(|C|,|S|,|M|<1000,\ |p|<150\), while R561 retains the same two denominator floors. Thus \(|f_1|<10^{10}\) on this larger strip and \(|\partial_\theta f_1|<3\,10^{10}/(.014-.007)\) on the used strip. The closed nonnegative scalar estimates in the calculator then give \(|G|<1.414\,10^{25}\). The integrating factor along an inward leg is at most \(1.31\) by R561, so \(|B(\varepsilon)|\le1.31\sqrt\varepsilon\sup|G|\). Each finite-part contribution \(QX_uT(\varepsilon)\) costs \(<3.501\,10^{22}\). On the remaining width .00075 the endpoint logarithmic derivatives of \(W,Q,X_u\) cost less than \(1.62\,10^7\) per face by Cauchy's inequality and their nonzero lower bounds. This proves the entire single-leg strip estimate. All middle integrals are along fixed real material times, including all meridional knots.

## Sparse compression and signed radial data

For \(j\in E_T\) require \(j\ge J\) and \(|-j(j\alpha-t/2)-b|<T\) for some odd \(t\). Distinct \(j,k\in E_T\) satisfy \(|j-k|>.09615J/[2(T+.775)]\) by the homogeneous arithmetic of the actual rotation. Set \(K_0\) equal to the floor of this last number. The constant Fourier coefficient of \(a-2\pi b\) vanishes. Its difference-frequency compression to \(E_T\) has only entries beyond \(K_0\); the reflected sum \(j+k\ge2J\) is also beyond this threshold. Summing the exponential Fourier majorant bounds both compressed operators together by \(4\,10^{23}\exp(-.00075K_0)/(1-\exp(-.00075))\). The estimate is for \(D^{1/2}(D^{-1/2}M D^{-1/2})D^{1/2}\). Cross terms to the complement and the repeated interactions require their own prices. [Full sparse Schur inequality](2026-12-07-e68bc6c3-R560-sparse-half-turn-schur.md)

The same calculator measures the radial-only source \(R=(\partial_t q_k)^2/(32q_k^{5/2})\), \(q_k=-k\), on the pulse. On the full original inward range \([0,31/2048]\) all three underlying metric charts have exactly quadratic \(k\); the checker gates all higher coefficients before use. The log-radius amplitude variation is included. For \(x\) varying through \(|x|<3.25\,10^{-6}\) the signed integral of \(\partial_x R\) lies in \((163595.11,182102.70)\), its resulting exit variation is below .591834, and the absolute integral variation is below 1.546591. All partial-integral variations are below 1.041016. The 14,848 pulse cells bound the normalized mollifier and its cumulative integral by positive interval sums. These separately certified quantities enter the real unweighted first Born estimate.

[Source for the physical metric, primitive and pulse bounds](2026-12-07-e68bc6c3-R556-directional-phase-enclosure.mjs) · [Genuine coordinates](../results/R561-analytic-characteristic-coordinates-at-the-nonlinear-meridional-rotation-root.md) · [Actual integral and signed gap](../results/R560-an-all-frequency-signed-half-turn-gap-at-a-nonlinear-meridional-zero.md)
