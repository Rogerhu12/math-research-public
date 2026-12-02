# A polynomial for the physical fifth polar obstruction on the first and cubic conical-port locus

Use the canonical variable-length conical intervals, actual material reconstruction and unit-sphere scaling of [the first and cubic polynomial result](R938-polynomial-first-and-cubic-traces-on-canonical-conical-lengths.md). Let \(d=\chi^2=Y_{\rm seam}^2-Y_{\rm seam}'^2>0\) and \(H_j=j(h_j+g_j)_{\rm seam}\) denote the zero-flux homogeneous waist columns. Work on the physical domain \(Y>0\) with a true regular spherical tail. The waist is planar, its primary curvature is \(1+a\cos2u\), and the coefficient of this same harmonic at higher orders is set to zero to fix the time parametrization. Other even curvature harmonics are allowed their actual matching coefficients.

On \(H_2=0,\ N_3=0,\ H_4H_6\ne0\), a necessary condition for a full spatial fifth jet is
\[
 N_5(\boldsymbol L)=0,\qquad
 I_5=\frac{N_5(\boldsymbol L)}{d^4H_4^3H_6}
\]
whenever the lower spatial jet exists. Here \(N_3=d^2H_4 I_3\) is the earlier cubic polynomial. \(N_5\) is a polynomial of degree at most **26 in each conical length**. Its construction does not divide by \(H_8\) or \(H_{10}\). Thus a sign change of either of those columns alone gives no singularity of this necessary fifth-order scalar. A candidate must still satisfy the full remaining harmonic and mean conditions. In particular a singular forced fourth harmonic at frequency eight cannot be accepted merely because \(N_5=0\).

## Regular disk transfer without radial quadrature

Use the true reference \(Y''=qY\) and put \(S=(d+Y'^2)/d,\ T=YY'/d\). In the canonical bending system let \(A_j,B_j,W_j\) now denote full angular functions of ordinary time order \(j\). Write
\[
 D_j=\sum_{i=1}^{j-1}(B_iB_{j-i}+qA_iA_{j-i}-A_iW_{j-i}),\qquad W_j=S D_j .
\]
For a positive spatial frequency \(k\) use cosine coefficients of \(A,W,D\) and sine coefficients of \(B\). The system from the inverse construction gives
\[
 A_{j,k}'=k B_{j,k}-T D_{j,k},\qquad
 B_{j,k}'=k(q A_{j,k}-S D_{j,k}).
\]
For the planar symmetric waist there is no mean mixed component, and \(A_{j,0}'=-T D_{j,0}\). These equations follow by expanding the exact rational Gauss function at \(A=B=0\).

On the unit spherical tail take \(t=\exp[-2(s-s_{\rm seam})]\) and put \(b_\pm=(Y\pm Y')_{\rm seam}/2\). Then
\[
 S=(b_+^2/t+2b_+b_-+b_-^2t)/d,\qquad
 T=(b_+^2/t-b_-^2t)/d,\qquad q=1 .
\]
The regular coefficient pairs are polynomials in \(t\) with zero constant term. For the first field this is the ordinary regular exponential; for general finite time order it also follows from the [regular Cartesian Hopf-polynomial disk](R938-the-mean-polar-mode-at-every-order-and-the-fourth-to-fifth-waist-jet.md). Explicitly its Hopf correction and mean curvature are polynomials in the stereographic coordinates \(\zeta,\bar\zeta\). In \(p^2l,p^2m\), the traceless part is a polynomial after \(p^2/\lambda^2=|\zeta|^2\). At every positive order the mean-curvature contribution is a sum of terms with a factor \(\lambda^{-4r}\), \(r\ge1\), so its product with \(p^2\) is also polynomial. Here \(p=2|\zeta|/(1+|\zeta|^2)\) and \(\lambda=2/(1+|\zeta|^2)\). The even azimuthal frequencies and spin give even radial exponents, with \(|\zeta|^2=\tan^2(\theta_{\rm seam}/2)t\). Smoothness supplies \(p^2 l_j,p^2m_j=O(t)\). This argument applies to the disk on its whole finite stereographic chart.

Alternatively the following coefficient recurrence computes this disk directly. For \(U=A_{j,k}+B_{j,k},\ V=A_{j,k}-B_{j,k}\), and notation \([\,]_\nu\) for the coefficient of \(t^\nu\),
\[
 U_\nu=\frac{[(T+kS)D_{j,k}]_\nu}{2\nu+k},\qquad
 V_\nu=\frac{[(-T+kS)D_{j,k}]_\nu}{k-2\nu}\quad(2\nu\ne k).
\]
The equation for \(V\) at \(2\nu=k\) is a compatibility identity for regular lower disk fields: the polynomial Cartesian particular above exists, so the numerator there vanishes. The one free \(V_{k/2}\) is chosen so that \(\sum_\nu(U_\nu+V_\nu)/2\) equals the prescribed annular \(A_{j,k}\) at the seam. For the mean use \([A_{j,0}]_\nu=[TD_{j,0}]_\nu/(2\nu)\) for \(\nu\ge1\). These formulas follow directly by adding and subtracting the two canonical equations and using \(\partial_s t=-2t\). The inhomogeneous regular disk Robin value is \(k\sum_\nu U_\nu\), independent of the free coefficient of this particular order.

## Orders, denominators and the independent sixfold column

Multiply each time order \(j\) of \(A,B,W\) by \(d^{j-1}\). The scaled forcing on any fixed nonconical block is obtained by products of the scaled lower fields and either \(dS=d+Y'^2\) or \(dT=YY'\). All old block homogeneous matrices and their integrals are fixed. On a variable conical interval \(Y=Y_i+sY_i'\), its linear shape propagator is a shear, and all lower-order forcings there are polynomials in local distance after the previously determined denominators are cleared. The disk recurrence uses the same two scaled geometric factors and division only by fixed nonzero integers. Thus further parameter denominators arise only from fitting **waist** homogeneous columns.

* Order two has the mean and frequency four. Its physical regularity correction divides by \(H_4\).
* Order three has frequencies two and six. Its twofold mismatch is the cubic condition. Its sixfold correction is \(c_6=-R_{36}^{p}/H_6\); the third-order twofold waist correction is zero by the time convention. Hence the scaled fields have common denominator \(H_4 H_6\).
* Order four has the mean, four and eight. The scaled raw forcing in the mean and four has denominator dividing \(H_4^2H_6\). Its fourfold waist correction requires one further \(H_4\). Its eightfold correction has no effect on the next twofold equation on either the annulus or the disk.
* Indeed the fifth-order twofold forcing can use order-four mean and four through interaction with first frequency two. The order-\((2,3)\) interactions use only second frequencies zero/four and third frequencies two/six. Order-four frequency eight paired with the first frequency two gives six or ten, also for the recursively occurring \(A_iW_{5-i}\) term. No twofold contribution results. Thus the entire scaled fifth twofold Robin residual \(R_5\) has denominator dividing \(H_4^3H_6\).

The frequency-four fourth-order fitted field, its mean, and the projected fifth source are affine functions of the yet-unmatched third waist amplitude \(c_6\). Retain the first and cubic conditions and solve the required fourth-order mean/four for each formal value of \(c_6\), provisionally imposing a regular disk at all lower frequencies by their first traces. Let \(I^p\) be the resulting twofold functional at \(c_6=0\) and \(J_6\) its change when \(c_6=1\). Then the matched coefficient has
\[
 H_6 I_5=H_6 I^p-R_{36}^{p}J_6 .
\]
The virtual mismatches of the unmatched sixfold field in the two separate evaluations disappear in this affine combination. This identity permits measurement of the genuine residue near a sixfold resonance; a sign reversal across \(H_6=0\) alone is not a fifth-order zero.

On the actual \(H_2=N_3=0\) locus, when the fourth jet exists, the first-field Wronskian gives \(I_5=-A_{1,\rm seam}R_5\). The factor \(A_{1,\rm seam}\) is nonzero: a regular second-order linear solution with both terminal Cauchy data zero would vanish identically, contradicting its unit waist amplitude. For interpolation away from the two lower conditions, one can simply continue each lower disk field regularly from the corresponding \(A\) first trace and keep the annulus unchanged. This produces a rationally defined extension of \(-A_{1,\rm seam}R_5\) even though an unmatched lower interface then has no spatial interpretation. This avoids integration of any growing singular polar field.

## A uniform finite degree bound

Fix all lengths except \(L\). A constant coefficient of \(dS,dT\) on any fixed block or in the variable block's relative coordinate has degree at most two. This remains true for all their tail Laurent coefficients. Every \(H_k\), homogeneous pair and geometric pair has degree at most one. For a scaled forced pair with a fixed common waist denominator, let its forcing numerator have uniform degree at most \(b\). Its zero-waist particular has numerator degree at most \(b+2\): integrating on the one varying block in relative distance multiplies by \(L\), and its affine shear kernel costs at most one more. A zero-waist particular already received from before that block had degree at most \(b\) there and gains at most one in transport. Fixed blocks change neither bound. Fitting a nonresonant homogeneous column increases the degree bound by at most one when both the new denominator and the affine homogeneous solution are included. On the sphere the coefficient recursion and its matched free disk amplitude do not add any length integral.

Conservative common bounds are given below. The indicated denominators refer to the scaled coefficients; where a mean or a particular has fewer factors the table uses the larger common denominator.

| Order and fields needed | Scaled forcing numerator bound | Common scaled-field denominator | Scaled-field numerator bound |
|---|---:|---|---:|
| 1, homogeneous two | — | 1 | 1 |
| 2, mean/four | 4 | \(H_4\) | 7 |
| 3, two/six | 10 | \(H_4H_6\) | 13 |
| 4, mean/four | 17 | \(H_4^3H_6\) | 20 |
| 5, particular two | 23 | \(H_4^3H_6\) | 25 |

At order three the forcing bound is \(2+7+1=10\). At order four a product of first and third or of two second fields has bound at most 15 after multiplication to the common raw denominator \(H_4^2H_6\); adding the geometry factor gives 17. At order five a first/fourth or second/third product has bound at most 21 with denominator \(H_4^3H_6\), giving 23. The same estimates bound lower \(W\) terms that occur in the recurrence. Multiplying the terminal twofold residual by the affine first seam value adds at most one to degree 25, proving the advertised bound. Each length can be used for the same argument with all others held fixed.

Consequently the real algebraic system \(H_2=N_3=N_5=0\) can be investigated with degrees \(1,10,26\) per port. Its physically admissible roots must also meet the ordered length, closed positive meridian, higher-harmonic, tube and actual spatial matching tests. This is a reduction for finding compatible new materials. It asserts no fifth-order root, finite isometric path, or macroscopic displacement by itself.
