# Two full asymmetric high caps with the shifted stadium boundary

The prescribed waist motion supplies a real moving boundary at $v=.30$ for the closed surface with negative curvature parameter $.18$. The cap in this calculation uses the unrotated transverse cylinder and the oblique plane $(.4x+y+.2z)/3.77$. Its initial metric breaks the half-turn symmetry. The same reference metric serves both positive times. The second hemisphere is the central inverse of the first.

The new spatial fit covers the controlled return from $.30$ to $1.34$, the full polar cap chart, the independently located smoothing zones and the regular Cartesian chart at the top pole. An error at the physical transition survives all the accepted updates at both times.

| Time | Held spatial sites | Initial maximum relative Gram error | Final maximum relative Gram error | Final maximum absolute curvature | Minimum support |
|---:|---:|---:|---:|---:|---:|
| $.025$ | 72,243 | .097036647 | .024793093 | 1.074560543 | 1.34669645 |
| $.10$ | 53,555 | .601890741 | .089803373 | 1.322621968 | 1.40653438 |

The fixed patches at and below $.30$ come from the prescribed Fermi data with material shift $.32\tau/.95$. On the free return a quintic partition uses the previously retained spatial field and the actual initial cap. With $h$ increasing from zero to one on $[.44,1.30]$, the spatial formula is
$$
Y=X_0+(1-h)(Y_{\rm return}-X_0)+hV(X_0).
$$
The source carries all product-rule derivatives and computes each Gram matrix and second form in the orthonormal frame of the initial metric. There are 90 compact world-space scalar functions and four affine functions in each Cartesian component of $V$. The whole exterior cap uses $X_0+V(X_0)$, so the rectangular and Cartesian descriptions evaluate the same spatial rule at their overlap. The $.10$ input uses the sixth numbered accepted coefficient file from the preceding return, whose curvature had stayed inside the working budget on that return alone. Joining the free return to a quiet upper cap introduces the residual in the table's third column.

| Held part | Count at $.025$ | Error at $.025$ | Count at $.10$ | Error at $.10$ |
|---|---:|---:|---:|---:|
| Controlled return | 37,376 | .012911163 | 18,688 | .056112833 |
| Full cap chart | 31,104 | .018917819 | 31,104 | .088819761 |
| Material roots of the two smoothing transitions | 3,402 | .024793093 | 3,402 | .089803373 |
| Cartesian pole chart | 361 | .000493083 | 361 | .002116020 |

The solver accepted six and eight updates respectively. The largest curvature also lies among the separately restored transition sites at both times. The final values exceed $1/.955$, the working curvature threshold. The two retained maps therefore fail both the metric target and the working curvature test. This calculation provides no all-time or all-space tube certificate for the new maps and does not establish a lower bound on the errors of other possible caps.

Run `47698218787` used source `743ed060e87e57075262ab49ca1fc3de128289e9`, blob `260850a63b5a736ef5bca9ba632e79ee8d964370`. The workflow and its inputs are pinned at `693a13c26dabb89fef3fba9a9da69fc18820a055` and `441abc8990224d9a03711ab260c5682d82fda779`. All the tabulated points, normals, covariant spatial jets, Gram errors, two principal curvatures and actual coefficients are in `accepted-actual-full-return-and-cap.npz`.

| Time | Job | Artifact | Bytes | SHA-256 |
|---:|---:|---:|---:|---|
| $.025$ | 146235994081 | 16006814752 | 25,090,034 | `1b663421bfc12337a032792bea291b2ad1ac8c469ed68315928abbe1281e3be3` |
| $.10$ | 146235993942 | 16008440849 | 17,665,629 | `c20bed3fed092066a21988b4fdeeabce0efde08915ef652386ffe691288de477` |

[Complete asymmetric cap and its regular pole chart](../scripts/r940_evaluate_the_complete_asymmetric_plane_cut_stadium_caps_with_physical_six_jets_and_two_regular_material_charts.py) · [Actual physical cap projection](../scripts/r940_project_the_complete_asymmetric_plane_cut_high_cap_and_the_shifted_stadium_return_in_its_two_true_material_charts.py) · [Earlier return calculation](R940-the-full-spatial-stadium-return-and-variable-width-side-admit-physical-gram-reduction-with-a-fixed-moving-boundary-two-jet.md)
