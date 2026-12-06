# The elliptic-unit multiplier and its three reciprocal degree-17 pairs

Date: 2026-12-07 (Asia/Taipei). We compute the three character components of an actual elliptic-unit multiplier between two spaces of sections on \(E:y^2=x^3+B,\ B=17\). Its component pairing inverse angles is invertible over \(\mathbf Q\). This supplies a finite comparison at 17. A comparison of the corresponding ordinary weight deformations is still required.

## 1. A rational function from the two true torsion measures

Use \(X=x^3,\ D=d/dz,\ dz=dx/(2y),\ \delta^2=-3,\ \omega=(-1+\delta)/2\). The two functions \(D_a=a\zeta(az)-\zeta(z)\) and the original connection \(\Lambda=7D_\delta+D_2\) have the bounded measures and negative-weight transforms of the [five-torsion note](2026-12-07-degree-seventeen-raising-and-five-torsion-measures.md). Because the division functions for \(\delta\) and \(2\) are constant multiples of \(x\) and \(y\), the combination
\[
 K=3D_\delta-2D_2=6(y/x-x^2/y)=\frac{6B}{xy}
              =D\log\!\left(\frac{X}{X+B}\right)                   \tag{1}
\]
is the logarithmic derivative of a rational function whose divisor is supported on the nonzero two- and three-torsion in those two kernels. Let \(N_K=3N_\delta-2N_2\). For any good ordinary split \(p>3\), put \(d=\ell(\delta),\ e=\ell(2)\) in the original coordinate \(\ell=\log_p/\log_p(1+p)\). The exact evaluations from (1)–(2) of the five-torsion note give
\[
 \Omega N_K(0)=(1-p^{-1})\log_p(\delta^3/4),\qquad
 \frac{N_K'(0)}{N_K(0)}-\frac{N_\Lambda'(0)}{N_\Lambda(0)}
   =\frac{17de(d-e)}{2(3d-2e)(7d+e)}.                              \tag{2}
\]
Indeed \(N_a/((1+Z)^{\ell(a)}-1)\) is common to \(a=\delta,2\) as a meromorphic germ. Expanding this quotient to first order after taking the two indicated linear combinations gives (2). All the displayed masses and slope difference are nonzero, since no indicated nontrivial monomial in 2 and \(\delta\) is a root of unity.

## 2. The actual operator between the two spaces

The source and target are
\[
 H_0=\sigma^{17}xy\langle1,X,X^2\rangle,\qquad
 H_5=\sigma^{17}\langle1,X,X^2\rangle .
\]
They have argument characters \(1\) and \(\epsilon^5\) under \(z\mapsto\epsilon z,\ \epsilon\in\mu_6\). The apparent poles of \(K\) disappear upon multiplication by every member of \(H_0\). Denote multiplication by \(K/(6B)\) by \(J:H_0\to H_5\). It takes \(\sigma^{17}xyA(X)\) to \(\sigma^{17}A(X)\). Thus its matrix is the identity in these ordered bases.

Fix \(\gamma=(7+\delta)/2,\ \operatorname{Norm}\gamma=13\). Denote its actual degree-17 sigma pull–trace by \(M_i\) on \(H_i\). Calculations can be made at \(B=1\): for \(\xi^6=B\), multiply both ordered bases in index \(j=0,1,2\) by \(B^{2-j}\). Scaling \(z\mapsto\xi z\) then identifies them with the \(B=1\) bases, up to one common factor \(\xi^{-5}\) for the target. These scalars preserve all the indicated matrices. In particular this is a finite algebraic comparison on \(E_{17}\) independent of whether \(\xi\) lies in a particular ordinary completion.

The [degree-17 core note, equation (5)](2026-12-07-the-degree-seventeen-core-cubic-spectrum-and-original-type-zero-descent.md) gives \(M_0\). The corresponding matrix on \(H_5\), in the same sigma frame, is
\[
 M_5=\frac1{432}
 \begin{pmatrix}
 -152+216\delta&512+192\delta&640-384\delta\\
 1802+510\delta&592+144\delta&-448+768\delta\\
 901-408\delta&-82+330\delta&-440-360\delta
 \end{pmatrix}.                                                    \tag{3}
\]
Here are all the inputs for verifying (3) by polynomial arithmetic. In the scale \(B=1\),
\[
 r_\gamma=\gamma x^6+(-2+22\delta)x^3+(8+8\delta),\qquad
 r_{\bar\gamma}=\overline{r_\gamma}.
\]
This follows from the division-function divisor and leading coefficient: the six roots are permuted by \(\mu_3\); compare the constant and the \(z^{-6}\) terms in \(\sigma(\gamma z)/\sigma(z)^{13}\) using \(x=z^{-2}-z^4/7+z^{10}/637+\cdots\), \(D^2\log\sigma=-x\). For \(a=\gamma,\bar\gamma\) set \(A_a/B_a=x(az)\), with
\[
 B_a=r_a^2,\quad A_a=a^{-2}
 \{13x r_a^2-4(x^3+1)(r_a''r_a-(r_a')^2)-6x^2r_a'r_a\}.
\]
Here primes on \(r_a\) mean ordinary polynomial derivatives in \(x\). The formula follows by differentiating \(\log r_a\) twice with respect to \(z\).

For \(s=2,3,4\) set \(P_s=(A_\gamma-sB_\gamma)^{\rm monic}\). In \(\mathbf Q(\delta)[x]/(P_s)\), the \(j\)-th column satisfies
\[
 (1,s^3,s^6)(M_5)_{\bullet,j}
 =[x^{12}]\!\left(P_s'
     (r_{\bar\gamma}/r_\gamma)^{17}
     (A_{\bar\gamma}/B_{\bar\gamma})^{3j}\bmod P_s\right)
 \quad(j=0,1,2).
\]
This is the ordinary monic degree-13 trace formula applied to the \(x\)-coordinates of the \([\gamma]\)-fiber. Its points have a unique choice of sign over a target with prescribed nonzero \(y\), and the input on the right depends only on \(x\). Each denominator is a unit in these three quotient rings. The three distinct \(s^3\) determine the matrix. This calculation and the following matrices were evaluated in exact rational arithmetic with \(\delta^2=-3\).

## 3. All nine finite slots, including the inverse angles

Multiplication of these two actual matrices gives
\[
 M_0^3=-\omega\gamma^3I,\qquad
 M_5^3=\tfrac12(-19+53\delta)I=-\omega^2\gamma^3I.
\]
Define \(C(L)=M_5LM_0/\gamma^2\) on \(\operatorname{Hom}(H_0,H_5)\). Then \(C^3=1\). For \(v=1,\omega,\omega^2\), let
\[
 P_v=\frac{J+v^{-1}C(J)+v^{-2}C^2(J)}3 .
\]
They sum to the original elliptic-unit multiplier \(J\) and satisfy \(M_5P_v=v\gamma^2P_vM_0^{-1}\). Exact evaluation gives
\[
 P_1=\frac1{324}
 \begin{pmatrix}92&16&3008\\13&176&11488\\110&-29&-808\end{pmatrix},
 \qquad
 (\det P_1,\det P_\omega,\det P_{\omega^2})
       =\tfrac1{27}(-17,-71,109).
\]
In particular on the line with original eigenvalue \(\rho\), \(P_1\) has nonzero image on the line with target eigenvalue \(\gamma^2/\rho\). Dividing both eigenvalues by \(\gamma\) identifies the two angles as reciprocals. The two other \(P_v\)'s have nonzero images on their own two lines for each of the three choices of \(\rho\). This detects both the desired and the extraneous character components of the actual multiplier (1). For example on the unscaled \(B=1\) vector \(U=(-8,1,0)^t\) of \(H_0\), one obtains \(P_1 U=(-20/9,2/9,-101/36)^t\) in \(H_5\).

Equation (2) concerns the unit-restricted negative Mellin transform of \(K\) itself. Equation (3) and the projections concern its action by multiplication of theta functions. Under the Amice transform this multiplication convolves additively. Evaluating the Mellin transform of \(P_1F\) requires the actual weights of those pull–traces and their mixed additive kernel. Neither the reciprocal unramified angles at 13, which resolve this finite block, nor invertibility of the projected multiplier supplies an identity of the original ordinary branches at weights \(s\) and \(-1-s\). Such an identity, with the change of ordinary place and its Euler and period factors traced, is still missing for the original derivative.

## 4. The true reverse multiplier and the center of the two-step comparison

The reverse of (1) has a particularly simple regularization:
\[
              K^{-1}=\frac{xy}{6B}=-\frac{D^4\zeta}{144B},
 \qquad a^5 K^{-1}(az)-K^{-1}(z)=-\frac{D^4D_a}{144B}.
\]
Here \(D^3x=24xy\). Consequently the entire Mellin transform of the smoothed reverse kernel with test \(x^{-5}(1+Z)^{\ell(x)}\) is \(-N_a(Z)/(144B\Omega^4)\). This computes the negative-weight transform of the reverse factor itself. In a product with \(H_5\), the leading pole of order five is canceled by the zeros of its argument vector.

For the reverse multiplier \(J^{-1}\), corresponding to multiplication by \(xy\), set
\[
 Q_v=\tfrac13\{J^{-1}+v^{-1}\gamma^{-2}M_0J^{-1}M_5
                          +v^{-2}\gamma^{-4}M_0^2J^{-1}M_5^2\}.
\]
The matched degree-17 loop \(L_v=Q_vP_v\) commutes with \(M_0\). Also \(\sum_v L_v=I\): expand \(J^{-1}J=(\sum_vQ_v)(\sum_wP_w)\) and average under conjugation by \(M_0\); \(Q_vP_w\) has conjugation eigenvalue \(v/w\). Using (3) and the cited matrix \(M_0\) gives
\[
 Q_1=\frac1{1296}
 \begin{pmatrix}-16&8512&-14848\\16600&-2416&-5504\\11&88&272\end{pmatrix},
 \quad \det Q_1=-757/27,\qquad
 L_1(-8,1,0)^t=(908,-458,-16)^t/27.
\]
Thus the original \(B=1\) unit mass of \(U\) is zero and that of \(L_1 U\) is \(16(1-1/\bar\pi)/27\) on the core ray. At \(B=17\) in the original normalization both vectors have the additional common scale \(1/17\). The correctly paired *finite* two-step multiplier changes this measured central value. In particular it cannot identify the two original Mellin branches by a scalar unit regular at the center.

There is a uniqueness statement about a weight-independent normalization. If a linear \(H\) commuting with \(M_0\) satisfies \((HL_1 F)(O)=F(O)\) for every \(F\in H_0\), then \(H=L_1^{-1}\). Indeed the eigenvalues are distinct and each eigenline has nonzero evaluation at \(O\), as verified on the three projections of \(V\) in the degree-17 core note. Hence \(HL_1\) acts as one on each line. This puts any further information needed for the derivative in a one-step mixed transform or in the actual variation of the ordinary comparison with weight.
