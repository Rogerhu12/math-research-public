# A full-coefficient correction of the southern remote meridian

For the reverse R623 wave use its actual southern turning height, including the mean, as Dirichlet data on the whole positive wing. Let $u$ be its true R607 Poisson extension with the original natural polar graph at the outer cut. A new continuous trial $v$ and its equilibrated stress give
\[
 \|u-v\|_{\rm ground}<.00002999759,\qquad
 \|L_{0:354}-L_{\rm saved}\|_{(H^1_{\rm material})'}<.00004715173 .
\]
Here the second bound uses the trace weights $G_j=.501/\sqrt{1+9j^2}$ of the [original material-column comparison](2026-12-09-e68bc6c3-R623-original-phase-and-corrected-positive-columns.md). Its center is the **new** saved signed vector, including the original reverse wave's canonical pressure and the southern cap orientation. The forward northern field column retains radius .000112411622 about its own center.

## Which equations changed

The original 479974-variable P1 calculation used 12 nonconstant angular coefficients of the signed reference form. On the identical nodal field the new Fourier contraction of those same coefficients agrees with the independent sparse implementation to $3.879\,10^{-14}$ in Euclidean norm. The 12-coefficient free-node residual had norm $6.474\,10^{-11}$. Inserting *all* coefficients of orders 0 through 708 on the old P1 field gives a free-node residual .001737408; the norm of the omitted contribution alone is .001737408 to the displayed precision. On the previous bubble-enriched field the corresponding nodal and bubble norms were .001736969 and $3.802\,10^{-7}$.

Keep every turning coefficient fixed, allow all original free nodes to change and add the element quadratics $4x(1-x)$. The cell action uses the signed cubic coefficients on each original clock subinterval, all four physical form entries, and the complete reference exterior principal cut term. Four-point Gauss on each coefficient subinterval integrates its cubic times each degree-four test cardinal. The five recovered cardinal moments integrate the products of the two quadratic field factors and their derivatives. The real even/odd Fourier contraction uses a transform length strictly greater than $2(k-1)+708$ for each field depth $k$, preserving its zero-mode integral. The material angular basis is $1,\sqrt2\cos(3j\theta)$, with its differentiated sine factors. The earlier 12-coefficient factors supply only a preconditioner. Two accepted residual corrections reduce the combined Euclidean residual from .001736968521 to $3.654\,10^{-14}$; the final node and bubble parts are below $3.387\,10^{-14}$ and $1.374\,10^{-14}$. These numbers diagnose the discrete equations.

## Continuous certificate

The independent positive-wing verifier reads the literal updated nodes, the quadratic coefficients and the previous native Cauchy trace. It checks the exact turning-height equality. The signed cubic coefficient bank and the pointwise physical R607 perturbations enter the weak residual separately. The complete comparison includes continuous radial tests, the angular product through its actual 4805 coefficients and all remaining coefficient error, the true polar graph with mean, and the short true-root interval. The R614 zero-turn energy inequality controls the unrepresented field. At the selected stress and cutoffs the three square-root contributions are bounded by $2.140092\,10^{-6},2.974604\,10^{-5},3.240\,10^{-17}$; the additional near-root energy term is below $1.746686\,10^{-7}$. The verifier adds the cut fee before applying the trace comparison, and includes the separate base price $7.875011\,10^{-6}$. The resulting port bound includes final signed addition rounding.

Run [48216680836, job 148006185585](https://github.com/Rogerhu12/math-research-public/actions/runs/48216680836/job/148006185585) used the [new signed operator](r508_physical_material_integral/r623_complete_southern_defect.py) and the [continuous verifier](r508_physical_material_integral/r623_corrected_positive_row.py). Artifact 16242124556, ZIP SHA-256 `3fb7f0fb0162c3771e819538828b5a560f5e58f01c594aa8446d10ae6e443a08`, retains the full corrected trial `111f8d52300d327a946df806aa70007ce6e135efe31617865bfe3d3060192c0f` and signed port `0334f508782e2ccc62b4a4978cad361d5850725e75a6a36ad0308018dbc2ab3f`. The differentiable parameter columns, the two gauges and the rotation row enter the subsequent bordered elimination separately.

## The two original cut means

For a zero-turn error \(e\) the [complete R607 trace bound](2026-12-08-e68bc6c3-R607-positive-form-weights.md) gives \(|\langle e_{\rm cut}\rangle|\le\sqrt{U_e}\|e\|_{\rm ground}\), where \(U_S<12294.740176\) and \(U_N<486367.292887\). The corrected southern trial for the reverse wave has actual outer mean \(-5.5138400184111494\,10^{-17}\). The northern trial for the forward wave has outer mean \(-8.332310342440903\,10^{-17}\). Their energy errors are below .00002999759 and .00003489798. Hence the two remote mean magnitudes are below .003326183 and .024337865, respectively.

The incoming southern trial has zero outer height and zero-turn energy error below \(.004608234/\sqrt{1134226}\) in these wave units, so its actual mean magnitude is below .000479783. For the incoming north retain the independent bound .005708682. Subtraction in the original south-minus-north gauge gives
\[
 |G_1(H_F)|<.024817649,\qquad |G_1(H_R)|<.009034866.
\]
The complete [mean comparison](2026-12-09-e68bc6c3-R623-original-outer-means-on-both-waves.md) includes the regular polar disks. The incoming error uses the [supported-potential certificate](2026-12-08-e68bc6c3-R623-supported-potential-on-the-two-conormal-columns.md).
