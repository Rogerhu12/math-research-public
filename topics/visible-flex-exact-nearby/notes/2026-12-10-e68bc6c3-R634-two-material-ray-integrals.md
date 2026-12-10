# Two material-ray norms and a signed common-time model for the central regular insertion

At the locked R607 field, on \(1/16\le s\le5/8\), the absolute row and column integrals of the opposite-foot **plane** kernel are each below \(1004.289\). The same bound covers a single-foot plane line and all intermediate physical-time cutoffs. A second calculation retains the signed scalar coefficient in a genuine two-foot unitary representation. Its piecewise constant material model has integrated multiplier norm below \(385.265\), and the error in the coefficient has integrated norm below \(419.277\). The readout applies to the regular central first insertion. Both real Jost reading maps, both square-root Wronskian factors, the outer intervals and the full ordered histories have their original roles. [Earlier joint experiment and its normalization](2026-12-10-e68bc6c3-R634-causal-opposite-foot-kernels.md)

## Two independent clocks for every sample

Use \(X=3\theta,\ u_\pm=x\pm3s,\ z=\sqrt{-w^2K},\ u_{\pm,X}=Qr_\pm\) and \(\ell=2zr_+r_-/(r_++r_-)\). The measured source is \(\rho=\ell U_{\rm reg}\). Each true trajectory of fixed \(u_\sigma\) satisfies \(ds/d\tau=z r_{-\sigma}\). On row \(i\) take \(l_i\le\Delta\tau_i\inf z\min_{\theta,\sigma}r_\sigma\) and \(h_i\ge\Delta\tau_i\sup z\max_{\theta,\sigma}r_\sigma\), using the old complete closed clock and angular boxes. Before the first and after the last data row there is less than .0008 of material time, \(z\le\sqrt{30t}\), \(r_\pm<2\); the missing optical length is less than .000167 per end. Every trajectory in row \(i\) therefore lies in
\[
 [\sum_{j<i}l_j,\ .000167+\sum_{j\le i}h_j]\cap
 [S-.000167-\sum_{j\ge i}h_j,\ S-\sum_{j>i}l_j].
\]
The model uses outward sums and wider bounds than \(.685<S<.70\). It also intersects the resulting window with the closed sector bound from \((u_+-u_-)/6\). In particular neither unmeasured core enters the central test. [True-foot and lapse identities](2026-12-09-e68bc6c3-R617-material-slice-jost-shear.md) · [Signed root and true action](2026-12-09-e68bc6c3-R617-signed-turning-density.md)

These two clocks locate the source of the earlier optical endpoint prices. At physical row 0, sector 122, material time is \([4.67218,4.67218392123]\). The independent label difference reached .06298408 there, whereas the widened true action is below .015168. Its lapse interval was approximately [.09082809,.15461734]; the measured density interval included \([-37225464,25585104]\). At row 18543, sector 125, physical time is \([6.23015858411,6.23016249824]\). The old label window began below .622407, but the true action exceeds .684678. The lapse was approximately [.02978611,.05029926] and the density included \([-120107608,81940200]\). Both sectors are excluded by the independent physical clock. This is a support statement about the same signed input used in run 48452192207.

## Physical row and column integrals

The kernel in normalized angular measure is \((\pi/3)U_{\rm reg}(s,x)\) on its actual ordered branch. At fixed \(u_\sigma\), integration against the other angle amounts to \(\int |U_{\rm reg}|\,ds\). Thus the angular row integral equals
\[
 \int {\bf1}_{\rm central} |\rho|\,
       \frac{1+r_{-\sigma}/r_\sigma}{2}\,d\tau .
\]
Fix one of the 128 bins in \(u_\sigma\) throughout the integral. On a material row take the maximum of this density over all old closed angular sectors which meet that bin and both optical clock bounds. Multiply by the interval length and sum in material time before maximizing over the fixed bins. Repeat with the other foot to obtain the column price; reflection and reversing the optical branch both preserve the absolute measure. The geometric mean of the two prices bounds the full operator, including all positive and negative orders and the mean. The same-foot multiplier uses the row bound for its own foot. Arbitrary partial material and optical cuts have smaller absolute integrals.

The independent native read gave \(1004.287613\) after summing the eight complete subgroup majorants. In the height readout freezing a Jost multiplier at the left clock edge and integrating its derivative gives the former bound \(b=1+5/(36k)+.34\cdot4.59(9/16)/(k d^2)\), \(k=1+3L/4.59,\ d=2(4.5)\min(1/16,.685-5/8)/3.14160\). Multiplying the absolute row/column price by \(b^2\) bounds a single unweighted numerator at every material cutoff. It gave \(1278.06610\) at \(L=355\) and \(1005.51121\) at \(L=75000\). The entries of a temporal/input-output block matrix require both of their own weights. The pointwise Hilbert–Schmidt read from the earlier full optical boxes remains a separate, much larger valid price.

## Signed operators on the real material slices

Let \(y\) be the increasing material angular coordinate used for the 256 sectors. On each real material slice put \(v_\sigma(y)=u_\sigma(\tau,X(y))\). Both degree-one changes of angle have positive derivative. Accordingly
\[
 (P_\sigma f)(y)=\sqrt{v_\sigma'(y)} f(v_\sigma(y))
\]
is unitary from the normalized circle of that foot to the normalized material circle. At fixed \(u_\sigma\), \(ds=z r_{-\sigma}d\tau\). At fixed \(\tau\), \(du_\sigma=v_\sigma'(y)dy=Q r_\sigma X'(y)dy\). Hence the same-foot bilinear form in these coordinates has multiplier \(\rho(1+r_{-\sigma}/r_\sigma)/2\), and the opposite-foot form has the symmetric multiplier
\[
 d_\times=\rho\frac{r_++r_-}{2\sqrt{r_+r_-}},\qquad
 K_\times=\int P_{\rm out}^*\,M_{{\bf1}_{\rm central} d_\times}\,P_{\rm in}\,d\tau .
\]
The angular Jacobian is counted once in each transformed bilinear form. Reversal swaps the two actual pulls. For the Jost reading, replace \(P_\sigma\) by the true height read with its original temporal and angular sign and the same \(\sqrt{v_\sigma'}\). This leaves the displayed scalar factor unchanged.

On each true material angular cell enclose \(d_\times\) using monotonicity of \((\sqrt q+1/\sqrt q)/2\) for \(q\ge1\), with \(q=\max(r_+/r_-,r_-/r_+)\). Take the hull with zero whenever the optical support can intersect the cell partially and set it to zero outside. Its signed binary midpoint defines \(d_c(\tau,y)\); its closed radius includes midpoint rounding. Supremize the scalar radius in \(y\) independently on each true \(\tau\)-row and integrate in time. The previously measured three costs for this one opposite-foot channel, before Jost amplitudes or exterior halfweights, are
\[
 \int\|{\bf1}_{\rm central} d_\times\|_\infty\,d\tau<781.605,\quad
 \int\|{\bf1}_{\rm central}d_\times-d_c\|_\infty\,d\tau<419.277,\quad
 \int\|d_c\|_\infty\,d\tau<385.265 .
\]
The reader writes the corresponding two signed same-foot centers, all eight price increments and the complete two physical row-majorants. A center in this formula acts between the genuine material pullbacks. Replacing either pull by an independently chosen Fourier interpolation requires its own angular/propagation error. With true Jost reads of norm \(b_m,b_n\) on the active cell the error is bounded there by \(b_mb_n\|{\bf1}_{\rm central}d_\times-d_c\|_\infty\). The center can be multiplied by the same temporal, root, and external factors as the original insertion. A full finite inverse still requires the remaining physical terms, both exterior feedback arms and a certificate on the true even trace with the original borders, before or after the stated two-coordinate physical change.

The published workflow for the preceding read verifies the original 16 material member identities and the independent correlated table 86a8c9ac77b53188241f4352894b5ff45b8eb77baab462220e4c2877e7374fff. The new consumer calls that same verified input routine. The first native fixed-label trial, including the unsuccessful nonzero flat-grid choices, produced numerical archive 03143859fa484505c7c859ec23cddfbf687cad57875ccdd559f428f492df60b6 and report 19d0f74664484c9ac4dcce2ec8060bcc6a79423096c5cd8eb34a223d6a3db3a5. The direct signed material read followed on the same input. The compact reader reproduces the zero-reference arm that attained the displayed bound and the three signed material coefficients, with a small additional outward margin. [Complete source](r508_physical_material_integral/r634_two_material_ray_integrals.py)


## A common signed density for all true height reads

There is a second comparison on this same central optical interval. It preserves the exact angular maps and the exact optical reference on both sides of the comparison. It gives one material scalar for all four choices of feet. Put \(X=3\theta\), with integration normalized by \(dX/(2\pi)\). On each slice let \(T_\sigma f(X)=f(u_\sigma(\tau,X))\). The measure identity \(du_\sigma=Qr_\sigma dX\) and \(r_\sigma>.73697\) give \(\|T_\sigma\|_{L^2(du)\to L^2(QdX)}\le 1/\sqrt{.73697}\). At fixed \(u_\sigma\), \(ds=z r_{-\sigma}d\tau\). Their product is \(Qz r_+r_-\,dX\,d\tau\) for either choice of fixed foot, including coincident input and output feet. Thus the regular body and reference split as
\[
  \int d\tau\, T_\sigma^* M_{\chi zP}T_\eta
       -\int ds\,dx\,\chi(s)V_*(s)\,
              \overline{f(x+\sigma3s)}g(x+\eta3s),
 \qquad V_*(s)=\frac5{36}(\pi/S)^2\csc^2(\pi s/S).
\]
The first term denotes its bilinear form in \(L^2(QdX)\), the second uses normalized angular measure, and \(\chi\) is the indicator of the central interval. For an intermediate material stopping time both integrals have the **same physical** stopping condition. The complete flat reference on a constant optical interval is diagonal in Fourier order, with the original translation phase for opposite feet. A material stopping face inside the interval generally gives an angularly varying optical cut. The displayed identity retains that cut. Replacing the two plane functions by original Jost height reads yields the same scalar identity with their entire two time signs and mean. The plane norm below charges a single pair of feet before the Jost amplitudes and exterior halfweights.

Write \(q=z^2\), \(x_q=-q'/(4q^{3/2})\), \(b_q=q^{-1/2}\) and \(\gamma=-q''/(4q^{3/2})+5(q')^2/(16q^{5/2})\). The measured scalar is
\[
                         zP=\gamma+(x_q\,QH+b_q\,QB_{\rm reg})/Q .
\]
Each material sector of the original 16 files contains signed closed intervals for all three numerators and the positive \(Q\). The first model keeps \(\gamma,x_q,b_q,Q\) exact and replaces \(QH,QB_{\rm reg}\) by their signed binary midpoints in that sector. The norm of the difference of the two material multiplications is bounded by
\[
              (|x_q|\,{\rm rad}(QH)+b_q\,{\rm rad}(QB_{\rm reg}))/Q_{\rm lo}.
\]
The same \(\chi\) multiplies the true and model terms; a cell crossing the support boundary pays its full radius there. Taking the largest surviving closed sector price on each material row and summing with physical time gives the following complete alternatives. The independent clock of the first section eliminates rows outside the support. All columns are strict upper bounds. The second price divides the first by .73697 and applies to both orientations, any intermediate material cutoff and every angular order including zero.

| Coefficients retained by the model | Integrated material error | One pair of plane reads |
| --- | ---: | ---: |
| Exact radial factors, true \(Q\), two angular midpoints | 48.443229 | 65.732973 |
| Three radial midpoints, true \(Q\), two angular midpoints | 251.083806 | 340.697462 |
| One signed binary multiplier of \(QdX\) | 251.094334 | 340.711747 |
| One signed binary multiplier of \(dX\) | 303.076136 | 411.246237 |

For the final line the multiplier models \(QzP\), and its absolute error is divided by \(Q_{\rm lo}\) when tested in \(L^2(QdX)\). In all lines \(\chi V_*\) and its original material domain are kept exactly in the comparison. The pulse, two true chart maps and time ordering are those of R607. The pure third derivative, the eight boundary and exterior blocks, the three original controls and the full finite response retain their separate prices. In particular this comparison does not supply an inverse for the 61386 remaining equations.

The reader `r634_common_curvature_density.py` uses the same 16 source members and SHA list as the previous material-ray read. Their unmodified 18545 rows and all 256 angular sectors give 8 summed physical-time pieces. The complete native output `common-signed-q-density.npz` has SHA256 `d9b1daec519e9e53e74c58c1dcaa00877b0011a2469a04145b73ec7393895bf1`; the small JSON receipt has SHA256 `e74d2a902799b9adbb9603ca8b44b43b82e2ec1afb912d6498d24524f118a48c`. The four alternatives are separate comparisons to the same operator and are not summed.


## Comparison with the continuously reconstructed angular scalar

Keep the true R607 radial metric, the true material coordinates, both true pullbacks and the actual central support. In the regular coefficient alone take the scalar segment
\[
 v_\lambda=v_b+\lambda(v_A-v_b),\qquad 0\le\lambda\le1 ,
\]
where \(v_b\) is the continuous R497 reconstruction from the fixed metadata and scalar jets. With each metric cell split by the actual perturbation grid, take the regular, left/right sleeve and low-grid bounds for every \(\partial_\tau^i\partial_\theta^j(v_A-v_b)\). Add the original compact held pulse with its actual coefficient and radial support. The oriented radial derivatives, roots and volume factors in \(q,q',q'',w,u\) are unchanged along this segment. The program evaluates a different mathematical coefficient from every previous bin midpoint: the scalar and all its derivatives in the comparator are continuous R497 functions on the same physical domain.

The coefficient being compared is precisely the \(B_{\rm reg}\) of the original counterpropagating read. For the pure \(\partial_\tau^3\) slot in \(D_0S\), omit only the third derivative of the added meridian response \(h\); its separate coefficient \(a_0h_{\tau^3}\) belongs to the original pure generator. The fixed scalar and the held compact pulse both keep their third derivative in \(B_{\rm reg}\). Thus the \(\lambda\)-variation of this one slot contains the held third derivative alone, as implemented by \(\texttt{field}(3,0,\mathrm{False})\). Every other slot, including \(h_{\tau^2},h_{\tau^2\theta},h_{\tau\theta^2},h_{\theta^3}\), carries the full actual perturbation and held variation. This convention agrees term by term with the original source. [Actual regular coefficient](r508_physical_material_integral/r607_counter_regular_wave.py) · [Separate full generator for the pure third derivative](2026-12-09-e68bc6c3-R617-material-slice-jost-shear.md)

Represent an interval function by a closed value over all \(\lambda\) and an upper bound for \(|\partial_\lambda|\). Product, square root and reciprocal rules propagate the two slots before taking the supremum over the material angle. For \(W,C\), first evaluate the derivative using their polynomial definitions and the true radial metric. If the first enclosure cannot certify a division, intersect it with the known **endpoint** enclosure \([.6299,7.28]\), respectively \([-20,-.3859]\), enlarged on both sides by the previously evaluated supremum of the derivative. The fundamental theorem of calculus certifies these enclosures all along the scalar segment. Each refined time row covers a single R497 and R607 clock and one actual perturbation cell; its value hull may use all the neighboring subrows of the same metric cell but its derivative uses the perturbation of the specific subrow.

For the first comparison test the continuous scalar \(zP_b\) against the unchanged true \(Q_A dX\). At each physical point the multiplier error is bounded by
\[
        |x_q| \sup_\lambda|\partial_\lambda H_\lambda|
         + b_q \sup_\lambda|\partial_\lambda B_{{\rm reg},\lambda}|.
\]
For the second compare the true \(Q_A zP_A\,dX\) with the continuously known \(Q_b zP_b\,dX\); the errors, expressed back in \(L^2(Q_A dX)\), are bounded by
\[
 \frac{|\gamma|\sup|\partial_\lambda Q_\lambda|
       +|x_q|\sup|\partial_\lambda(Q_\lambda H_\lambda)|
       +b_q\sup|\partial_\lambda(Q_\lambda B_{{\rm reg},\lambda})|}
      {\inf_{\lambda}Q_\lambda}.
\]
The optical reference is the same exact expression with its same cutoff in both comparisons. For each expression combine the terms on the same angular cell, take the supremum in angle, then sum the resulting positive prices in material time. The reader checks complete closed time-row coverage before reporting either integrated cost, and division by .73697 gives either individual plane-arm fee. The common \(Q\) in the second comparison has disappeared from the model *coefficient*. Both actual foot maps, all time signs, actual cut geometry, exterior legs, mean, the separate pure generator and the original three controls remain in the complete problem.

The continuous reader verifies the original material clock and bivariate jets \(\texttt{c6eb2824…},\texttt{d1576726…}\); the scalar constructor verifies \(\texttt{ebe7a8d8…},\texttt{55b0b023…}\) before reconstruction. The second workflow job freezes its fourteen original Python dependencies by their complete Git object identities and consumes the verified common-model receipt from the first job. [Continuous comparison reader](r508_physical_material_integral/r634_continuous_source.py)
