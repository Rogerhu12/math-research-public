# The signed two-dimensional trial matrix for the full bordered material operator

At the R607 field, let \(H_F,H_R\) be the two R623 negative P7 functions with their genuine positive Poisson extensions and both natural caps. Let \(X_F,X_R\) be the first two original unshifted normal material trials and \(Y_F,Y_R\) the two separately computed transpose trials. Use the [eight original material fields](2026-12-09-e68bc6c3-R623-opposite-physical-actions-on-correlated-material-trials.md). The trial control and transpose phase coordinates vanish. Write \(J\) for the full R618 low material operator with the two original gauges, physical parameters and phase border. In the original forward/reverse coordinates the high form is \(G\), the complete low-from-high load is \(F\), and the high observation on the low space is \(C\). Define the particular real matrix
\[
 K=G-CX-YF+YJX .
\]
Here \(Y\) acts on the range of \(J\). The literal matrix satisfies
\[
  \det K<-1.41385\,10^{-7},\qquad \sigma_{\min}(K)>.00017133907 .
\]
The scalar Gauss form on the two actual fields \(H_F-X_F^{\rm field},H_R-X_R^{\rm field}\) has determinant below \(-1.42544\,10^{-7}\). For the exact two-direction Schur complement one still has to price
\[
 S=K-(C-YJ)J^{-1}(F-JX).
\]
A bound below .00017133907 on the operator norm of this last two-by-two correction would preserve the negative determinant. All other finite optical ports remain in the ambient matching problem. [Full positive-wing observations](2026-12-09-e68bc6c3-R623-two-positive-wing-forms-on-the-original-material-trials.md)

For \(w_+=(33/64,1)\) and \(w_-=(1,-5/8)\), divide each quadratic value by the Euclidean \(|w|^2\). 

| Direction | Scalar form on \(H_w-X_w^{\rm field}\) | \(w^TKw/|w|^2\) |
|---|---:|---:|
| \(w_+\) | [.00017460684460, .00022691211993] | [.00017447153110, .00022704743343] |
| \(w_-\) | [−.00212543606706, −.00081082691708] | [−.00213134912913, −.00080491385500] |

The twelve normalized values include five positive, six negative and one interval containing zero. They use physical measure \(d\tau\,d\theta/(2\pi)\), orders 0–354 and every radial element. [Twelve directions and input identities](https://github.com/Rogerhu12/math-research-public/actions/runs/48242162332/job/148091925994)

## Scalar integral on the full physical material clock

Use the three stored signed products of \(X_+=X_F/2+X_R,\ X_-=X_F-X_R\). Each has radial degree at most fifteen and angular degree at most 1416, within the exact range of twelve Gauss nodes and the 4096-point angular mean. For \(w=(a,b)\) use coefficients \(2(a+b)/3,(2a-b)/3\) in this basis. In every element compare the old three coefficient errors, the two native-wave envelopes, and the integrated true coefficient changes times the squared angular \(L^2\) maxima of the specified trial. Both turning pads remain. Combine the signed center with both true positive self and cross products from the previous proof and its full high-on-low observations to obtain \(G[w]-2C_{\rm field}(w)X_w^{\rm field}+B(X_w^{\rm field},X_w^{\rm field})\).

For an element of length \(h\) put \(b_j=\sqrt{m_j}\sum_{\ell,k}|P_{\ell jk}w_k|\), using the seven original shape coefficients and \(m_0=1,\ m_{j>0}=1/2\). The space-time \(L^2\) evaluation errors of height, radial derivative and angular derivative are bounded by \(\sqrt h(6\,10^{-12}\|b\|,1.2\,10^{-11}\|b\|/h,6\,10^{-12}\|(3j)b\|)\). These include the two-column combination and integrated Legendre evaluations at the twelve Gauss abscissae. The length-4096 angular synthesis uses twelve butterfly levels. Its quadrant-reduced twiddles through degree 26 have error below \(4\,10^{-15}\). The twelve levels cost below \(10^{-12}\) in normalized \(L^2\), and the 4096 mean products cost below \(5\,10^{-13}\) times the product of norms. The coefficient evaluation, transform, mean and weighted sum together are charged \(2\,10^{-11}\) times the enlarged factor norms and the absolute Fourier-cubic coefficient sum. Include each first-order factor error and its product, then take the smaller of this and the previous arithmetic price. [Measured elementwise prices](https://github.com/Rogerhu12/math-research-public/actions/runs/48241154175)

## Constant cutoff and physical coefficient data

The true negative region lies inside [4.54,6.86], where the [actual output cutoff](2026-12-08-e68bc6c3-R594-compact-output.md) equals one. Its angular coefficient is \(J(M^2+KW)/C,\ J=W^{-3/2}\). The [96 reference groups](2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json) give \(-C_bJ_b, |M_bJ_b|, |X_bJ_b|, J_b, |K_b|\). For the measured \(d\ge|\Delta W|\), the previous positive radial price contains \(12.251(3/2)d/.612^{5/2}\); division of the full price by this factor recovers an upper bound. The \(2.00001\,10^{-6}\) global alternative includes the turns. For \(r=d(\sup J_b)^{2/3}\), bound \(J/J_b\) by \(\alpha=(1-r)^{-3/2}\) and its change from one by \(3r/[2(1-r)^{5/2}]\). Subtract \(X_b C\) in the angular numerator. Use \(\alpha\) times the absolute sum of \(J_bX_b\Delta C,2J_bM_b\Delta M,J_b\Delta M^2,J_bK_b\Delta W,\Delta K(J_b^{1/3}+J_b d),J_bF_b\) before division by the true \(|C|\) floor. This eliminates the radial Hessian from this coefficient. Keep \(2w^2KJ+3w^2JF/W\) in the potential. Multiply each prior element's positive charge by the ratio of the new and old integrated majorants, retaining the same Fourier compression term in both. For \(w_-\) the resulting coefficient radii are below .00005838270 south and .00021329180 north; for \(w_+\) they are below \(7.6940\,10^{-8}\) and \(2.86198\,10^{-7}\). [Exact source and data contracts](r508_physical_material_integral/r623_typed_material_pairings.py)

## Physical borders and the determinant

Let \(x_i,y_i\) denote the two scalar material trial fields and \(d_i=\|y_i-x_i\|_{H^1}\). The global scalar field norm bound for \(B\) is 66. Indeed the original R608 physical coefficient boxes give the two principal absolute row sums below 28.70 and 24.31 and value below 65.072. The two cap \(H^{1/2}\) trace prices add less than .371 by the free trace on the full meridian of length 11.96969. The scaled metric and frozen column dual norms are below 652.242 and 4.330. The free scalar gauge norms are below 2.001 and 1.71, including the original .43 amplitude row. For the scalar symmetric trial matrix \(E=B(H-X^{\rm field},H-X^{\rm field})\), estimate each entry \(K_{ij}-E_{ij}\) with
\[
 (66\|x_j\|+\|F_j^{\rm field}\|)d_i+
 \sum_k |X^{\rm par}_{kj}|\big(\|P_k\|(\|x_i\|+d_i)+|C_{ik}^{\rm par}|\big)
 +\sum_k |Y^{\rm gauge}_{ki}|\big(\|A_k\|\|x_j\|+|F_{kj}^{\rm gauge}|\big).
\]
Here \(P_k,A_k\) are the two physical parameter columns and original gauge rows. The [measured high border data](2026-12-09-e68bc6c3-R623-the-original-parameter-columns-on-both-material-waves.md) include the north homothety, and the certified whole three-domain bounds are those in the paired integral source. Substitution for the off-diagonal entries gives .000002691201 and .000003573712, so \(\|(K-K^T)/2\|<.000003132457\). By the two displayed directions the smallest singular value of the symmetric part is greater than .00017447153110. In the basis \((w_+,w_-)\) its determinant gains the geometric factor \(5185\cdot89/677^2\) when converted back to the original coordinates. Its determinant is less than \(-1.41395440\,10^{-7}\). In dimension two the skew scalar contributes its square to the determinant, giving the bound asserted above. The residual identity follows by expanding \((C-YJ)J^{-1}(F-JX)\). [Full low inverse and physical normalization](https://github.com/Rogerhu12/math-research-public/commit/ec317fa54bd0b8fe4135b706fb2eaa99d31c1938)

Archive 16254239205 has ZIP SHA-256 17f4acb9bf6999e418e775531f7cc7b33ccab544b0308e80d20a390fdb5c9aeb, with signed JSON SHA-256 f3c188b97eed3447c7aee62ee8f28906ae9969d2ef6ccdf5ee5c7512e6d8c62d. The archive includes the three actual rule pulls.
