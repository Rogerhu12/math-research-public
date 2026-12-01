# Bounded Cartesian continuation of a nearly resonant spatial response, and the primary ground on its returned rectangle

The input consists of the two actual six-update trajectories and the octic tensor frozen by run 46679401190, including the original three donor displacements. Its regular frequency-13 inverse produced a large physical third-order field. The five-prescribed-order branch returned a whole initial diameter upper bound above 56680. The other physical branch on this same tensor returned an upper bound below 2.448. Both the tensor and the stored physical coordinates are retained when constructing the new paths.

## A finite response that keeps the initial derivatives

On a native leg decompose the archived polynomial position as
\[
 X+L(t)+U(t),\qquad L=\sum_{1\le j<k}t^jY_j,\qquad U=\sum_{k\le j\le7}t^jY_j .
\]
Take either \((k,m)=(3,1)\) or \((2,2)\), and nonnegative constants \(d,\lambda\). The new position with a free Cartesian polynomial correction \(A(0)=0\) is
\[
 X+L+A+\Phi(t,U),\qquad
 \Phi(t,U)=h^{-1/(2m)}U,\quad
 h=1+(dt^k)^{2m}+\lambda^m |U|^{2m}.
\]
Here all fields are physical three-vectors on the actual material sphere. Both native legs use the same formula with their original material half-turn and rigid physical conjugation. The loads are \(S_5(1-2u)\) and \(S_5(2u-1)\) on the two physical half-intervals. Thus the common middle remains fixed and the physical time derivatives through order two match there. The Cartesian representation works on both polar charts. The square or fourth root is everywhere positive for every real load.

On the compact sphere \(U=O_{C^2}(t^k)\). Consequently \(h-1=O_{C^2}(t^{2mk})\) and \(\Phi-U=O_{C^2}(t^{(2m+1)k})\). These orders are nine and ten, so the branch at \(A=0\) preserves the recorded degree-seven initial Taylor data, including whatever finite discrepancies these coefficients originally had. At \(d=\lambda=0\) it preserves the full polynomial for all loads. For \(\lambda>0\) one has \(|\Phi|\le1/\sqrt\lambda\) everywhere. This estimate is independent of the magnitude of the original third-order field. At fixed \(t\), the tangential and radial eigenvalues of \(D_U\Phi\) are \(h^{-1/(2m)}\) and \((1+(dt^k)^{2m})h^{-1-1/(2m)}\). In particular both are positive. The operator norm is at most \((1+(dt^k)^{2m})^{-1/(2m)}\), also where the high displacement vanishes. A variable surface with this new component can still have large curvature or distinct nearby sheets.

For the two material indices \(i,j\), write \(\gamma=-1/(2m)\). In the actual six position traces the second derivatives of the high field are
\[
 h^\gamma U_{ij}+\gamma h^{\gamma-1}
 (h_iU_j+h_jU_i+h_{ij}U)+\gamma(\gamma-1)h^{\gamma-2}h_i h_jU.
\]
The lower fields and \(A\) add their genuine derivatives. All original polar and transferred modes are available in \(A\) with powers one through seven. One separate branch can retain the previously verified first image-moment velocity by setting \(A_1=0\). The principal curvatures require the new true tangents and second traces. The ordered normal balls require both new endpoints of each chord and new normals. Each independent returned branch has its own whole initial diameter upper bound before the final curvature and contact readings.

The endpoint certificate encloses \(L+A\) together with its exact original reference and represents \(U\) as a displacement alone. Given coordinate intervals for \(U\), the \(i\)-th mapped coordinate is
\[
 x\left[1+d^{2m}+\lambda^m(x^2+v)^m\right]^{-1/(2m)},\qquad
 v=\sum_{j\ne i}U_j^2.
\]
It increases in \(x\), since the derivative has the sign of \(1+d^{2m}+\lambda^m v(x^2+v)^{m-1}>0\). For fixed \(x\) it is monotone in \(v\), with orientation governed by the sign of \(x\). Thus its enclosure uses the four combinations of endpoints of the \(x,v\) intervals with directed square roots. The diameter enclosure and two marked orthogonal-group comparisons use these same enclosed positions. A finite new material or curvature observation alone does not settle the full shell.

## The primary ground sign on the two actual parameter faces

Let \(z\in[0,1]\), \(S=1-z^2\), \(P=SU\), \(\rho=\sqrt P\) and \(U=b+(1-b)z^2+az^2 S+dz^2 S(2z^2-1)\). In this section \(d\) denotes the original static octic coefficient. The saved frequency-13 certificate already holds throughout its parameter rectangle. Here the new question concerns frequency three at zero energy. An even regular ground is sought for \(L_3=-\partial_z^2-8\rho''/\rho\). Its regular pole solution is \(f=S^2 A\), with \(A\) analytic and nonzero at the pole. Expanding the differential equation gives the regularized equation
\[
 4SU^2 A''+16S'U^2 A'
 +[-48U^2+16S'UU'+8S(2UU''-U'^2)]A=0 .
\]
The left solution starts at \(A(0)=1,A'(0)=0\). The right regular solution starts at \(A(1)=1\), with first derivative determined by its regular-singular equation in \(1-z\). At \(c=1/2\), if both are positive up to their meeting point, the difference of the physical log derivatives is
\[
 H=\frac{A_{L,z}}{A_L}(c)+\frac{A_{R,1-z}}{A_R}(c).
\]
The factors \(S^2\) cancel from the oriented difference.

To see that \(H\) gives the exact sign of the primary ground eigenvalue, scale the two positive \(f\)'s to agree at \(c\). Integrate the ground-state factorization on the two half intervals. For any admissible test \(v\), the form is
\[
 \int_0^c f_L^2 |(v/f_L)'|^2+
 \int_c^1 f_R^2 |(v/f_R)'|^2 + H|v(c)|^2 .
\]
The Neumann derivative vanishes at the left end. First use tests supported away from the singular pole and then the regular form closure there. The inverse-square limit-point potential and the bounded interval give compact resolvent. For \(H>0\) a zero ground would force both quotients constant and then both zero, which is impossible. For \(H<0\), the piecewise regular solutions themselves form a continuous admissible test and attain a strictly negative form. If \(H=0\), the two pieces match through first derivatives and yield a positive zero eigenfunction.

The directed computation evolves the logarithmic derivative by the ordinary real two-by-two transfer matrix, evaluating its linear-fractional map at the endpoints of the previous ratio interval. The denominator must be strictly positive in each accepted step. Positivity between its two ends follows from the existing oscillation comparison \(q(z)=8\rho''/\rho\le M\) and \(M\Delta z^2<9<\pi^2\): two interior zeros in that step are impossible by the interval Dirichlet inequality. A simple interior zero cannot leave positive signs on both sides. The pole starts positive immediately inside by its leading regular coefficient. Subdividing a full \(d\)-face is allowed. An unresolved leaf leaves the sign of that face open.

For this particular rectangle, the returned rational bounds give \(.346<b<.347\), \(.3600<d<.3601\), and the stored binary \(a\) lies between .3999 and .4001. Let \(x=z^2\). Then
\[
 (2PP''-P'^2)'=2P P''',\qquad
 P'''=24z[C_0+(5a-25d)x+28d x^2],\qquad C_0=b-1-2a+4d<0 .
\]
The quadratic in brackets has one negative and one positive root because \(28d>0\). Within \(0<z<1\) the quantity \(R=2PP''-P'^2\) decreases and can subsequently turn only to increasing. It starts at \(4b(1-2b+a-d)>0\) and ends at \(-4\). Any final increasing part remains strictly negative. Thus \(R\), and likewise \(\rho''\), has exactly one zero there. Since \(|a|+|d|<1\), the previously derived Hellmann–Feynman argument gives \(\partial_b\lambda_3>0\) at every primary ground zero in the entire box. Consequently opposite strict signs on its two full \(b\)-faces would certify a unique transverse ground branch throughout the \(d\)-interval. This involves only new frequency-three face evaluations. Neither that conclusion on its own nor the recorded positive frequency-13 gap supplies the cubic and unsquared fifth face signs.
