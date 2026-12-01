# The zero-energy Green kernel of the thirteenth meridian harmonic on the returned octic rectangle

Consider the full parameter rectangle of [the returned frequency-13 calculation](R935-a-positive-secondary-eigenvalue-and-the-physical-cost-of-fifth-order-cancellation.md). Write \(S=1-z^2\), \(0\leq z\leq1\), \(P=\rho^2=SU\), and \(h=\rho''/\rho\). The operator in this result is the **even** half-meridian operator
\[
 {\cal H}_{13}=-\partial_z^2-168h .
\]
The center condition is Neumann and the pole has its regular, square-integrable condition. In particular this refers to the same operator and eigenvalue indexing as the two directed Sturm counts in run 46679401190.

## The entire even spectrum avoids zero on the rectangle

The numerical input needed here is the already established lower bound \(\lambda_{13,1}\geq3709889932544991/1180591620717411303424>0\), with index starting at zero. The ground eigenvalue has the following independent elementary bound. Write \(P=b+p_1 z^2+p_2z^4+p_3z^6+p_4z^8\). The coefficients are \(p_1=1-2b+a-d,\ p_2=b-1-2a+4d,\ p_3=a-5d,\ p_4=2d\). The original rectangle is contained in
\[
 .346<b<.347,\quad .3999<a<.4001,\quad .3600<d<.3601 .
\]
These rational bounds give
\[
 .345<p_1<.350,\quad -.015<p_2<0,\quad
 -1.401<p_3<-1.399,\quad .720<p_4<.721 .
\]
For \(0\le z\le1/4\), substitution gives \(.34<P<.37\). In particular
\[
 |P'|\leq \tfrac12(.350+2(.015)/16+3(1.401)/256+4(.721)/4096)<.19,\qquad
 P''>.690-12(.015)/16-30(1.401)/256>.51 .
\]
Consequently \(h=P''/(2P)-(P')^2/(4P^2)>.51/.74-.19^2/(4(.34)^2)>1/2\) on this whole interval. The even form test \(v=(1-16z^2)_+\) gives \(\int |v'|^2/\int v^2=40\), by integration on \([0,1/4]\). It follows that
\[
       \lambda_{13,0} <40-168/2=-44<0<\lambda_{13,1}.
\]
All higher even eigenvalues are positive. Near \(x=1-z=0\), the potential is \(42/x^2+O(1/x)\). The regular solution has exponent \(7\), the other \(-6\). This is the limit-point realization with compact resolvent on the bounded meridian. In particular there is a genuine even inverse on the entire recorded box. A small *positive* index-one eigenvalue still allows a large physical response.

## The sign of the determinant and the two-point representation

Let \(L\) solve \({\cal H}_{13}L=0\) with \(L(0)=1,L'(0)=0\). Let \(R=x^7g(x)\) be the regular solution with \(g(0)=1\). All primes in the following determinant are derivatives with respect to \(z\),
\[
                   D=L'R-LR'.
\]
It is independent of \(z\). At zero energy the Neumann solution has exactly one interior zero by Sturm oscillation, since exactly one eigenvalue is negative and zero is not an eigenvalue. Equivalently one can exhaust the limit-point end by interior Dirichlet endpoints and use the Sturm count there. The truncated eigenvalues decrease to the corresponding full eigenvalues by form exhaustion. Their index zero is eventually negative and their index one remains positive. All interior zeros of the fixed left solution are therefore counted by this exhaustion. A simple zero changes sign, so \(L<0\) near the pole. In a collar where \(R>0\), set \(J(z)=\int_{z_0}^z R(s)^{-2}\,ds\). Reduction of order gives
\[
             L=\alpha R+D RJ .
\]
Here \(RJ\sim x^{-6}/13>0\) near the pole. A vanishing \(D\) would give a prohibited zero eigenfunction. Thus **\(D<0\)** throughout the rectangle, with the stated positive normalizations. This conclusion uses the existing positive gap and the test above and requires no further shooting of the old secondary spectrum.

For real loads \(F\) and tests \(e\) in \(L^2(0,1)\),
\[
 D\,\langle e,{\cal H}_{13}^{-1}F\rangle
 =\int_0^1\!\int_0^s L(z)R(s)
       [e(z)F(s)+F(z)e(s)]\,dz\,ds .                                      \tag{1}
\]
Indeed \(G(z,s)=L(\min(z,s))R(\max(z,s))\) has first derivative jump \(-D\) across \(z=s\). Thus \({\cal H}_{13}G=D\,\delta_s\), with both required endpoint conditions. This formula uses the neighborhood of the small eigenvalue without dividing the integrand by that eigenvalue or by the small determinant.

There is a cancellation to keep in enclosing the two-dimensional integral. In a regular collar where \(0<m\le g\le M\), let \(x_l=\max(1-z,1-s)\) and \(x_s=\min(1-z,1-s)\). Then
\[
 |G(z,s)|\leq |\alpha|M^2(x_l x_s)^7+
             |D|\,\frac{M^2}{13m^2}\frac{x_s^7}{x_l^6}
 \leq |\alpha|M^2(x_l x_s)^7+|D|\,\frac{M^2}{13m^2}x_s .
\]
This follows by bounding \(J\) directly in its collar integral. If only the right argument is in the collar the other solution stays bounded on the complementary compact interval. These estimates justify (1) to the pole and permit separate integral error bounds on its two triangles. Treating the two endpoint powers on an entire pole square as independent intervals would lose this cancellation.

For weak loads and tests, let \({\cal V}\) be the regular form domain. After adding a sufficiently large constant the form is coercive. Compact resolvent and the absence of zero imply that \({\cal H}_{13}:{\cal V}\to{\cal V}^*\) is an isomorphism. Hence (1) extends by form-dual continuity from \(L^2\) data. For derivative loads this includes the boundary and diagonal terms of distributional integration by parts. In particular using the elementary pointwise collar bound in place of bounds on derivatives of the kernel would require a separate justification. One can instead subtract the known regular polar lifts in the meridian reconstruction before applying (1) to the remaining \(L^2\) data.

## Consequence for the true unsquared fifth work

Fix a primary crossing, its physical phase, and a compatible cubic root, with continuous choices of normalization for the lower fields and rigid freedoms. The same argument applies to any continuous projected work off those compatibility sets when the complementary operators have been specified. In the normalized metric expansion let \(V,W,U,B\) denote the first through fourth position coefficients, respectively, with no factorials. Once \(V,W\) are fixed, the fourth-order strain forcing is affine in \(U\), being the sum of \(2\,\mathrm{sym}(dV^\top dU)\) and \(dW^\top dW\). The fifth projected work is linear in \(B,U\) through \(2\,\mathrm{sym}(dV^\top dB+dW^\top dU)\). A fixed linear gauge or the previously established adjoint elimination of \(B\) therefore gives an affine functional of \(U\). After separating the even frequency-13 third-order scalar equations from their reconstructed physical fields, write it as
\[
            {\cal W}_5=w_{\rm rem}+\sum_j e_j({\cal H}_{13}^{-1}F_j).
\]
Here \(F_j\) is the actual right hand side of \({\cal H}_{13}u=F_j\), including the sign of this operator and any regular pole lifts. Affine reconstruction terms and all other channels are included in \(w_{\rm rem}\). If those other channels or gauges have not been proved admissible, the equation is conditional on them. One must use identical choices on each parameter face.

Multiplying by \(D\) gives \(D w_{\rm rem}\) plus the triangular integrals (1). This expression has the **opposite sign** to the unscaled work wherever the latter is nonzero. A rigorous change of sign of this continuous, unsquared expression on a compatible primary/cubic segment would force a genuine fifth-order zero. A multidimensional face argument instead requires certified signs on the entire relevant faces, including the other compatibility equations and the continuity of the projected formulas on that box. The finite works of opposite sign in run 46679401190 have no such error enclosures yet. This construction supplies the determinant sign, the pole cancellation and a formula for obtaining those enclosures. It establishes no converged spatial path.
