# The signed material trial after changing both turning corrections

Use the original R623 normal and transposed fields and add the previously calculated, zero-end turning corrections to each. The field changes at south and north involve only elements 1216 and 3159. All original parameter and gauge data remain in their own orientations. Let \(r=F-JX\) and \(s=C-Y^*J\) at the actual R607 field. For the two correction maps \(Z_f,Z_t\), evaluating all three changes gives
\[
  K'=K-sZ_f-Z_t^*r+Z_t^*JZ_f,\qquad
  S=K'-(s-Z_t^*J)J^{-1}(r-JZ_f).
\]
Here \(J\) is the complete R618 material, physical gauge and phase operator, \(K=G-CX-Y^*F+Y^*JX\), and the transposed trial in the first definition of \(s\) acts as a covector. The second identity is exact. For \(w_+=(33/64,1)\) and \(w_-=(1,-5/8)\), the actual corrected trial form satisfies
\[
 .00017196556480< K'[w_+]/|w_+|^2 <.00022884365407,\qquad
 -.00218289271320<K'[w_-]/|w_-|^2<-.00075455089555 .
\]
Thus an actual change that reduces the [reference radial-complement cost](2026-12-09-e68bc6c3-R623-native-cubic-defects-and-the-continuous-turning-pressures.md) preserves the two trial signs. The inverse reaction on the updated, complete residuals remains to be paid.

## The four changes in the same two coordinates

In the ordered basis \((w_+,w_-)\), divide each entry by \(|w_i||w_j|\). Bounds on the entries of \(K'-K\) are

| Test and input | Lower | Upper |
|---|---:|---:|
| plus, plus | −.000002505967 | .000001796221 |
| plus, minus | −.000017266457 | .000016949480 |
| minus, plus | −.000017266457 | .000016949480 |
| minus, minus | −.000051543585 | .000050362960 |

The two mixed entries were evaluated independently. The basis need not be orthogonal for the table or for the signed diagonal inequalities. Adding the two diagonal intervals to the [original bordered trial](2026-12-09-e68bc6c3-R623-the-signed-two-dimensional-material-trial-matrix.md) gives the assertions.

For each affected element, use the entire four-by-four signed arrays integrated on the full cubic and subinterval intersections of run 48261835738. In their first array row \(i\) is the singular test \(z_i\), while column \(j\) is the corresponding original normal or transpose field. The other two arrays are \(B_b(z_i,z_j)\) and \(p_j(z_i(t_e))\). Both high fields include their true positive Poisson extensions. Integration by parts on the negative P7 field and the physical Green identity on the two positive wings give the weak body and the two signed turning evaluations. No boundary term at a physical outer cut acts on these particular correction fields. The nominal change is the sum over the two root elements of
\[
 B_b(z_i,X_j)+B_b(z_j,Y_i)+B_b(z_i,z_j)-p_j(z_i)-p_i(z_j).
\]
The first two terms retain different material orientations. Both incident high pressure vectors and the complete regular cap at the remote end are those of the stored load. The two representative points, one in each original element, are used only in the explicitly signed center.

For a variation of the physical form, let \(d_i\) be the three componentwise \(L^2\) upper bounds for the coefficient differences acting on the singular field. Use the actual stored values from both [verified continuous turn corrections](2026-12-09-e68bc6c3-R623-two-unshifted-meridian-responses-and-continuous-turn-corrections.md). Each includes the original four coefficient-bank operator allowances. Let \(n_j\) denote the three separately measured norms of the trial field on that element in order (radial derivative, angular derivative, value). Then the costs for the last three material products are \(d_i\cdot n_{X_j},d_j\cdot n_{Y_i},d_i\cdot n_{z_j}\). The original independent high-source Gauss-node field and value-density norms give the radial-complement fee \(\|g\|+.061151h\|R\|\). Apply it to \(\|(z_i)_\tau\|\), retaining the coefficient and moving-root-pad slot norms separately against all three measured components. The published complete pressure-observation error multiplies the full \(H^1\) norm and the representative-point shift multiplies the radial derivative norm. Their full two-ended prices can be used on each tested element. These two source errors are evaluated once in each orientation.

In the normal parameter pairing include the physical scaled-metric and curvature entries of the original trial. On an element of width \(h\), their costs per unit are no larger than \(\sqrt h(1.934145\|(z_i)_\tau\|+188.511490\|z_i\|)\) and \(66.00001\sqrt h\|z_i\|\). These follow from the [actual physical parameter columns](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md). The corrections are identically zero at both outer cuts and at the original amplitude node, so both transposed gauge contributions vanish. The chosen normal compact-control and transposed phase trial coordinates are identically zero, as in the original trial. The updated full residuals can still have control, metric, gauge and phase entries.

## The changed retained source

Pricing the two added retained scalar actions by the ordinary positive norm alone gives normalized square upper bounds .002509/.006253 on the plus/minus rays with the directed additional principal weights. For the independently bounded physical coefficient change on the same two elements the corresponding squares are .119524/.397795. These figures come from the two physical source changes and their original pointwise geometry allowances. They bound different functionals and should not be subtracted from the original matrix. They do not establish admissible bounds on the inverse reaction of the complete corrected material source. In particular, a small signed self-pairing of a source for an indefinite inverse does not bound its mixed action against an independent source without an additional form comparison.

The [four-column ordered calculation](2026-12-09-e68bc6c3-R623-ordered-material-inverse-on-the-two-turning-pressures.md) already contains the two encoded original pressure columns and the columns obtained by adding their retained correctors. Differences of these passive coordinates may be evaluated in the same ordered matrix. Its authoritative scope is the encoded retained part. A physical coefficient change on a continuous trial and a complementary radial test are additional inputs.

[Source](r508_physical_material_integral/r623_corrected_two_turn_trial_matrix.py) commit fe01bfce52b3fb35a972e2016540bdf9e34924b7. The read-only workflow `.github/workflows/exact-nearby-e68-r623-turn-trial-matrix-change.yml` at 222a9d2a63500ec88edf4a6a4bf88d19ce34ede6 completed as run 48264123557, job 148165082755. Artifact 16265300341 has ZIP SHA-256 `28034a1b991480f786a82f77a8c5a8d4d48e434888c471766cbacd7950bc74bd` and JSON SHA-256 `8c98ab4c7b45e523fa364ccee3d5b1b48c8aaf2e65151bf2ebf4db60073e4f3f`. The join checked the literal source, both root memberships, both original field weights and the full 4,119-element native output. Its actual pull at 08:47:01.692747708 UTC on 2026-12-09 reached 44e29244ce94d69f079b397214c1382a2073124e and read root README b9484a599d60e395cafa7258690df32bca330fc2 and topic README 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12.
