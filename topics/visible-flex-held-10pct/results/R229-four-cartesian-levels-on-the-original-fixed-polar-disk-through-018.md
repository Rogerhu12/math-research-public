# R229. Four Cartesian realizations on the fixed polar domain through radius 0.018

Keep the R212 marked metric 8cbc474e6fba2c4b536974621eb27e6bc9c84af78ed846acba1cc7548ad78991 and its original unmarked metric c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159. Write \(r_0=1.0000000000000003\,10^{-5}\) for the actual binary radius in R228 and \(b=9/500\). On the original first macro interval \(r_0\le r\le b\), the following are bounds for \(\|g^{-1/2}((dX)^TdX-g)g^{-1/2}\|_{\mathrm{op}}\). The lower bounds are material radial values at the stated points. All upper bounds cover the complete annulus and every angle.

| Height degree | Horizontal degree | Actual axial lower bound at \(r=b\) | Whole macro upper bound |
|---:|---:|---:|---:|
| 4 | 5 | \(3.9317946\,10^{-10}\), x axis | \(2.184100\,10^{-9}\) |
| 6 | 7 | \(3.0221221\,10^{-13}\), y axis | \(5.605192\,10^{-12}\) |
| 8 | 9 | \(1.1132720\,10^{-15}\), y axis | \(3.037369\,10^{-14}\) |
| 10 | 11 | \(4.00469\,10^{-18}\), y axis | \(3.306553\,10^{-16}\) |

Each whole-annulus upper bound from the second row onward lies below the preceding actual lower bound. All four fields are nonrotational and their definitions extend to the true flat cuff. Including the entire physical region below \(r_0\) and the four fixed markers, the last field has error **less than \(5.003\,10^{-12}\)** on the full disk through \(b\). The actual lower witness in the first row also strictly exceeds the second field's upper bound on that entire disk. The spatial two-jet at \(b\) is an output of this construction. Matching it to the remaining macroscopic cap and shoulder requires a new continuation.

## Original coefficients and homogeneous recursion

Set \(x=r\cos\theta,\ y=r\sin\theta\), \(s=x^2+y^2\), \(R=5314247560297185/18014398509481984\), \(W=2304076008151647/36028797018963968\) and \(\kappa=15W/(8R)=2304076008151647/5668530730983664\). The 13 fixed macro windows have smallest left endpoint \(18/1000\) and vanish there. On this entire interval the physical coefficients are exactly
\[
 \omega=\kappa(1-2s/(3R^2)+s^2/(5R^4)),\qquad
 g=I+\omega^2 (x,y)^T(x,y).
\]
The original binary words are defined in [regular_cap_darboux.py](../scripts/resume_605683e0/q20/regular_cap_darboux.py). Their exact rational ratio, the full window supports and the background polynomial are given by [twofold_micro_floquet.py](../scripts/resume_605683e0/q20/twofold_micro_floquet.py), [affine_macro_model.py](../scripts/resume_a1252693/geometry/affine_macro_model.py) and [affine_macro_polynomials.py](../scripts/resume_a1252693/geometry/affine_macro_polynomials.py).

Let \(\lambda=841/1000\), \(k_x=\lambda\kappa,\ k_y=\kappa/\lambda\), \(a_j=(\kappa^2-k_j^2)/6\). Begin with horizontal coordinates \(x+a_xx^3,y+a_yy^3\) and height \(-(k_xx^2+k_yy^2)/2\). The three entries of the degree-two metric error vanish, since \(k_x k_y=\kappa^2\) and \(6a_j+k_j^2=\kappa^2\). At step \(m=2,3,4,5\) take \(F\) to be the homogeneous degree \(2m\) part of the actual \(g-(dX)^TdX\). For an even-in-each-variable homogeneous height \(z\) of degree \(2m\), solve
\[
 k_y z_{xx}+k_x z_{yy}
 =\tfrac12(F_{xx,yy}-2F_{xy,xy}+F_{yy,xx}).
\]
Here the first pair of subscripts denotes a tensor component and the indices following the comma denote ordinary partial derivatives. At \(y=0\) prescribe the degree-\(2m\) term of \(-\lambda\int_0^x t\omega(t^2)\,dt\). It is \(\lambda\kappa/(6R^2)\) at degree four, \(-\lambda\kappa/(30R^4)\) at degree six, and zero at higher degrees, as coefficients of the corresponding powers of \(x\). Equating the \(x^{2m-2-2j}y^{2j}\) coefficients determines the terms successively because \(k_x(2j+1)(2j+2)\ne0\).

Add \(z\) to the height, and add the degree-\((2m+1)\) horizontal coordinates
\[
 u=\int_0^x (F_{xx}/2+k_x xz_x)\,dx,\qquad
 v=\int_0^y (F_{yy}/2+k_y yz_y)\,dy .
\]
These expressions use the integration variable in the integrand. They cancel both diagonal errors to that degree. The mixed error has zero mixed derivative by the displayed equation for \(z\), and is odd in each variable, so it vanishes. Lower homogeneous orders are unchanged. Independently, the verifier forms the full new three polynomial products and checks exact zero of every term through \(2m\) after each step. Setting \(\lambda=1\) gives exact zero of the *entire* metric remainder at degree six, recovering the exact rotational polynomial primitive.

For \(P=\sum c_{ij}x^iy^j\) use \(\sum|c_{ij}|b^{i+j}\) to bound \(|P|\). Apply the two matrix row sums to the actual remainders; \(g\ge I\) makes these upper bounds valid for the relative operator norm. On the two reflection axes the radial directional quotient has denominator \(1+[b\omega(b^2)]^2\). Evaluating its signed numerator as a rational number yields the strict lower bounds. The same absolute coefficient sums after differentiation give \(\|D(X_h-\mathrm{id})\|<0.001\) and \(\|D^2X\|/(1-\|D(X_h-\mathrm{id})\|)^2<1\) on the full macro disk for every polynomial. In particular its horizontal map is injective there and the macro principal curvatures have absolute value below one.

## Attaching the actual deep metric and stationary markers

Let \(H=S_5(\log(r/\rho_*)/6)\), extended by zero below the true cuff and by one above its ramp, as in R228. Keep the complete R228 deep field \(A\), including the genuine microscopic template, 59 physical logarithmic windows and its chosen vertical translation. Form \(A_{\rm poly}\) from the same Cartesian formula with \(H=1\) and rotational height equal to its zero-centered macro primitive \(-\int_0^r t\omega(t^2)dt\). Drop the vertical translation in \(A_{\rm poly}\). For each polynomial \(X_m\) above, put \(P=X_m-A_{\rm poly}\). The two horizontal components of \(P\) start in degree five and the height component in degree four. Use \(A+HP\) on the physical deep region. On the macro region use \(X_m\) translated vertically to agree at \(r_0\). Since \(H=1\) near \(r_0\), the original physical \(w,w'\) there equal the macro values and the two definitions agree through second order. The new perturbation and its two-jet vanish at the true cuff. On the fixed marked disks the prescribed graph is unchanged.

For any monomial of degree \(n\) with coefficient \(c\), its contribution after multiplication by \(H\) is bounded in position by \(|c|r_0^n\), in first derivative by \(|c|(n+d)r_0^{n-1}\), and in second derivative by \(|c|[n(n-1)+2nd+e+d]r_0^{n-2}\). Here \(d=15/48,\ e=15/36\) bound \(|H_{\log r}|,|H_{\log r,\log r}|\). Summing for the last field gives additional position \(<4.377\,10^{-21}\), first derivative \(D<1.88718\,10^{-15}\), second derivative \(<6.665\,10^{-10}\). R209 gives \(|w'|<3.015\) there, hence \(|w|\le3.015r_0\); R228's relative error is at most \(4.994960137583959\,10^{-12}\), so \(\|DA\|<2\). The perturbation adds at most \((4+D)D<7.549\,10^{-15}\) to its Gram error. The marked metric is exact on the unchanged marked flat material region. This proves the stated full disk bound on the one fixed physical domain. The lower half is obtained by the material reflection used in R212.

[Exact rational construction and verifier](../scripts/resume_980f70e5/keep_macro_cartesian_jets.py). Run with Python 3 and optionally pass an output path with `--out`. The input constants and all polynomial recurrences are in the source.
