# The complete cap half-weights in the two actual analytic labels

Astra-exact-e68bc6c3-20261206; 2026-12-07 Taipei.

The [complete weighted cap estimate](2026-12-07-e68bc6c3-R508-weighted-complete-cap-cayley.md) uses the true ordered Sturm index of the **original** physical field. The actual [R516 labels](../results/R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md) belong to its unique locked constant. This note transports the former complete operator to the latter coordinates, with both half-weights and every outgoing frequency retained. It also pays the small difference between the original and locked curvature angles.

Let \(E=\mathcal R_B-\mathcal R_D\) be that original whole-cap reflection difference, with the same retained \(C_1+K_\Delta\) and the impedance \(T=65536\) on \(j<4096\), \(T=D_0\) otherwise. Put \(P_J=\mathbf1_{j\ge J}\), \(N e_j=j e_j\). The previously proved bound is
\[
 \|N^{1/2}P_JEP_JN^{1/2}\|\le\varepsilon_J .
\]
It already includes the entire cap inverse and all its intermediate orders. Let \(\mathcal L\) be the Liouville unitary from the original \(L^2(a_0\,d\Phi)\) to ordinary measure in the original normalized curvature angle \(x=3\Phi\). Write \(\varphi\) for that original angle as a function of the true R516 label, and set
\[
 U_\varphi f(y)=\sqrt{\varphi'(y)}\,f(\varphi(y)),\qquad
 C=(1-\partial_y^2)^{1/2}.
\]
All angles in this note have period \(2\pi\). There is no additional physical-frequency factor of three in \(N\) or \(C\).

For the operator
\[
 \widetilde E_J=U_\varphi\mathcal L P_JEP_J
                    \mathcal L^{-1}U_\varphi^{-1}
\]
on the **entire** label circle, the proved strict bounds are:

| \(J\) | South | North |
|---:|---:|---:|
|8192|.336564|.432827|
|16384|.266332|.341993|
|65536|.164685|.214201|
|262144|.103703|.076391|
|1048576|.064879|.048112|

Each entry bounds \(\|C^{1/2}\widetilde E_J C^{1/2}\|\), hence the complete map from label \(H^{-1/2}\) to label \(H^{1/2}\). This assertion has no output Fourier truncation in the new label.

## 1. A high-input interpolation bound

In original normalized curvature coordinates the conjugated angular operator is
\[
 \mathcal L(L_0/9)\mathcal L^{-1}=-\partial_x^2+V_0/9,
 \qquad |V_0|\le M_0,\qquad |\ell_j-9j^2|\le M_0 .
\]
The two actual values \(M_0=2.519494,1.295743\) are proved in R498. Consequently
\[
 \|\partial_x\mathcal L P_JN^{-1}\|
 \le\sqrt{1+2M_0/(9J^2)},\qquad
 \|\mathcal L P_JN^{-1}\|\le J^{-1}.
\]
This follows directly from the quadratic form of \(-\partial_x^2\), the spectral bound for \(L_0\), and the \(L^\infty\) potential bound. It does not identify true eigenfunctions with free cosines.

Suppose \(m\le\varphi'\le M\) and \(|\varphi''|\le B\). The exact derivative identity is
\[
 \partial_y U_\varphi f=\varphi' U_\varphi f'
                +\frac{\varphi''}{2\varphi'}U_\varphi f .
\]
Since \(U_\varphi\) is unitary on \(L^2\), this gives
\[
 \|C U_\varphi\mathcal L P_JN^{-1}\|\le K_J,\quad
 K_J=\left[J^{-2}+
 \left(M\sqrt{1+\frac{2M_0}{9J^2}}+\frac{B}{2mJ}\right)^2\right]^{1/2}.
\]
For the analytic family
\(C^zU_\varphi\mathcal L P_JN^{-z}\), the line \(\Re z=0\) has norm at most one and \(\Re z=1\) has norm at most \(K_J\): the imaginary powers are unitary and commute with their own spectral projections. One may first restrict the input to finitely many eigenfunctions and project the output onto finitely many free frequencies. The three-lines bound is uniform in these cutoffs; weak compactness then removes both cutoffs. Hence
\[
 \|C^{1/2}U_\varphi\mathcal L P_JN^{-1/2}\|^2\le K_J .
\]
Factoring the bounded operator \(N^{1/2}P_JEP_JN^{1/2}\) between this map and its adjoint proves
\[
 \|C^{1/2}\widetilde E_J C^{1/2}\|\le K_J\varepsilon_J. \tag{1}
\]
The second-derivative price is \(B/(2mJ)\), rather than the fixed price of a full \(H^1\) composition norm. In particular \(K_J\) tends to \(M\), even if \(B/m\) is relatively large. All expressions in \(K_J\), and the original formula for \(\varepsilon_J\), decrease with the cutoff on a fixed row.

## 2. The true locked label on the original curvature circle

R516 provides the inverse maps from its actual labels to the **locked** curvature circles. In normalized angles their bounds \((m,M,B)\) are
\[
\begin{array}{c|ccc}
& m&M&B\\\hline
S&.81348742&1.52339064&7.414657\\
N&.90493466&1.13516476&.474707 .
\end{array}
\]
The actual constant satisfies \(|c_*|<8.959390\,10^{-11}\). The R511 southern metric control is identically zero at and around both roots. At a fixed material angle on either root,
\[
 W_c=W_0+2c,\qquad Q_c/Q_0=(1+2c/W_0)^{-1/2}.
\]
Use the lower bound \(W_{\min}=.631575<\inf W_0\), and put
\[
 t_*=-\tfrac12\log(1-2|c_*|/W_{\min})
       <1.418578950\,10^{-10},\qquad e_*=\exp(2t_*).
\]
For \(R=\Phi_c\circ\Phi_0^{-1}\), with both curvature angles normalized to period \(2\pi\), the ratio of the means and the ratio of the pointwise densities give
\[
 e_*^{-1}<R'<e_*.
\]
The R498 original bounds on \(|(\log a_0)'|\), after division by three for normalized angle, are \(1.403247/3\) and \(.634198/3\). Since \(a_0=q_0/(w_0W_0)\), they also bound \(|\partial_{\Phi_0}\log W_0|\). Differentiating the exact ratio gives
\[
 |\partial_{\Phi_0}\log R'|\le
 \ell_*=\frac{|c_*|}{W_{\min}-2|c_*|}
        \|\partial_{\Phi_0}\log W_0\|_\infty .
\]
Thus \(|(R^{-1})''|\le e_*^2\ell_*\). If \(\varphi_c\) is an R516 inverse map, the desired old-curvature inverse is
\(\varphi=R^{-1}\circ\varphi_c\). Its first derivative is in
\((m/e_*,Me_*)\), and
\[
 |\varphi''|\le e_*B+e_*^2\ell_*M^2 .
\]
The directed calculation proves the convenient strict bounds
\[
\begin{array}{c|ccc}
& m&M&B\\\hline
S&.81348741&1.52339065&7.414658\\
N&.90493465&1.13516477&.474708 .
\end{array} \tag{2}
\]
Substitution in (1), with the already rounded original cap upper bounds, gives the table. The [Q160 source](2026-12-07-e68bc6c3-R508-complete-cap-half-weights-in-the-actual-labels.mjs) verifies every outward rounding and the small change of curvature circle. Its [short receipt](2026-12-07-e68bc6c3-R508-complete-cap-half-weights-in-the-actual-labels-receipt.json) was obtained by actual execution. No previously certified physical flow or cap computation is rerun.

## 3. Exact complements and impedance conventions

The rest of the original cap error is exactly
\[
 E-P_JEP_J=(1-P_J)E+P_JE(1-P_J).
\]
It has rank at most \(2J\) per reflection-even cap. Its image after either unitary remains finite dimensional, but is generally **not** supported in a finite range of Fourier modes of the actual label. This complement must be retained in the finite system, or bounded with its true tails. Replacing \(P_J\) by a true-label Fourier cutoff without a separate estimate is not justified.

The unitary transport also carries the impedance, the two momentum shifts and the whole Cayley resolvent. Under these choices it is an exact change of boundary variables. Changing to a diagonal optical Frobenius impedance has the additional conformal principal comparison and associated resolvent prices of R515. The two numerical tables cannot be added before that normalization is identified.

Finally the operator \(E\) in this note is the original cap operator, even though its **coordinate** is the genuine locked label. To obtain the actual cap error at \((c_*,\nu_*)\), one must prove uniform or recentered collar remainder estimates, using that point's \(L_0,q_0,D_0,C_1,K_\Delta\) and the existing R507 distant-cap transfer. A small unweighted difference of principal impedances cannot be multiplied by a derivative-losing inverse at arbitrarily large frequency. This note pays the whole coordinate transfer and retains that physical-parameter obligation.
