# R422. The 64-span rolled waist has a strictly smaller whole-family metric error

On the complete R395 material torus, with its original fixed metric \(g\), the R421 parent and a new closed \(C^2\) family satisfy
\[
   \epsilon(62{\rm de})<.014996966<.03672529<\epsilon(\mathrm{R421}),
   \qquad \epsilon(X)=\sup_{p,h}\|g^{-1/2}(I_{X_h}-g)g^{-1/2}\|_{\rm op}.
\]
For the new family \(0\le h\le\pi/3\), the initial diameter \(D<3.699090493\), every phase has reach at least \(0.37\), \(\delta_{\rm mat}/D>.05581611\), and \(\delta_E>0\). A separate point certificate gives \(\epsilon(62{\rm de})>.00516066\). This is a strict fixed-problem refinement with all the macroscopic geometry, material motion and three registered meshes. The measured error still exceeds \(10^{-6}\).

## Physical object and the two-sided metric comparison

| Object | NPZ SHA-256 | Coefficient-array SHA-256 |
|---|---|---|
| R421 parent shoulder | `8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42` | `d7f8f6d358a54cf8d96333915cd946fc44c32c972976179ee3c8b3719c159fd3` |
| Two-band clamped Cartesian correction | `362426ffb723cfa8f65db18897cacc24e3bd86c8c1cbb81e69840980f58ec392` | `62deb2256445ec3e63295c2f81e90c928b09f4f8e47bab6a0867a1a663af6432` |

The added positions are degree-five splines with 64 spans on each complete band joining the two copies of the rolled shoulder. Distance along a band is its original meridian arclength normalized by its complete length. The equator knot has multiplicity three. Both shoulder ends have zero position, first derivative and second derivative for the correction. In world coordinates the increment is \(R_h\,Y(s,u-h)\), with separate coefficients in the two bands. The original four small graph marks remain at their own material labels. The analytic surface over \(1.02\le r\le1.068\) and its finite shoulder coefficients are common to the two families. Every other portion of the upper and lower surfaces includes its own correction.

The metric calculation expands about \(V_0=(r_v,0,z_v)\) and \(U_0=(0,r,0)\). With the *total* physical derivative changes \(p,q\), it encloses the residual entries
\[
2V_0\cdot p+|p|^2-e_1,\quad V_0\cdot q+U_0\cdot p+p\cdot q,\quad
2U_0\cdot q+|q|^2-g_1.
\]
Here \(e_1=\epsilon_0^2(10B_v^2+C_v^2)/2\), \(g_1=\epsilon_0^2(64B^2+9C^2)/2\), with \(\epsilon_0=1/400\) and the original validated shooting solution. Each original mark \(b\) contributes the same \(db\otimes db\) on both sides. The cross terms of its gradient with the changed physical height are kept. The marked target dominates the unmarked diagonal tensor, giving a sufficient bound on both signed Rayleigh extrema. A directed 65,536-cell integration encloses the true arclength used in the splines. The Cauchy shoulder has its own all-angle, all-radius bound \(1.9153295661\,10^{-8}\).

For the remaining material width \(13/5\), the five levels of (rows, angles, unresolved rows) were \((690,384,179),(358,768,177),(354,1536,256),(512,3072,11),(22,6144,0)\). The largest accepted interval upper was \(.014996965081914327\). The R421 parent's signed **radial** witness at \(v=2/11,\ u-h=5\pi/3\) lies in \([-.040088909,-.03672529094]\). For the child use \(v=9933/10000,\ u=h=0\) on the upper outer wall, 262,144 arclength cells and the actual computed rational Rayleigh direction. The signed quotient is in \([.0051606699113869,.0051846386769492]\). These point tests concern their respective physical fields.

## Full normal tube

The geometry calculation uses 32,768 directed arclength cells, independently of the metric calculation. It evaluates the six physical jets before both fundamental forms, for both bands and every possible stationary mark. The first six radial partitions leave the respective unresolved row counts \(181,238,179,95,104,155\). At level six the paid radial width is \(395773/153600\). The final 155 rows are entered with their full angle circles. Four further levels test \(476160,362520,431900,100816\) spatial cells. The exact uncovered masses are \(111207/26214400,\ 2188463/1887436800,\ 6301/75497472,\ 0\), measured against total \(13/5\). The final receipt has SHA-256 `dd5454635d8daac88ddd5509095334df9e09e056c3cc22456e8e1d5c8339816f`.

On these cells the two signs of \((100/37)I\pm II\) are positive definite. Their diagonal and determinant margins exceed \(2.03265727\,10^{-7}\). The interval normal projection of each second derivative is intersected with that of the same derivative minus two computed tangential multiples, since \(n\cdot V=n\cdot U=0\). Write \(R=.8625,\ \rho=\sqrt{x^2+y^2}\), \(W=(x(1-R/\rho),y(1-R/\rho),z)\). Outside the unchanged shoulders the complete enclosures give \(W\cdot n>.37031950,\ \rho>.42609855,\ |X|^2\le3.4208176176539333\), and \(R(xn_y-yn_x)^2/(\rho-.37)^3<.07134024\). The whole linear homotopy to R421 there has \(\rho>.42609855\) and \((\rho-R)^2+z^2>.16797890\). On the unchanged shoulders use R419/R421's bounds on precisely the archive above. Their contribution to the diameter was already below \(3.689813\).

The homotopy preserves the degree-one toroidal angle map. For \(|s|\le.37\), the signed curvature bounds keep every offset regular, and the offset derivative of \(W(X+sn)\cdot n\) equals \(1-R(xn_y-yn_x)^2/|X_{xy}+sn_{xy}|^3\). The stated inequalities keep every offset transverse. Degree one makes each a single graph over the same toroidal angle pair. Its positive normal speed orders these graphs along their common rays. This gives the full normal tube, and division by the diameter bound gives \(\mathrm{reach}/D>.10002458\).

## Material motion, end images and three meshes

At six registered equatorial labels, evaluate the actual two-band dyadic coefficients at the exact arclength fraction \(1/2\) and the endpoint angles. For each triple, translation and every element of \(O(3)\) preserve its centered root-mean-square radius. The change of that radius lower-bounds the maximum displacement after any rigid registration. The strongest resulting lower bound exceeds \(.20646884\), giving the stated normalized material bound. At the four distinct Hölder marks the horizontal Jacobian determinant exceeds \(.92487155\). Their Hölder orders distinguish the centers in the unparameterized images. The new position increment at the centers has norm below \(6.19893\,10^{-6}\). Allowing all four endpoint errors leaves a change in the distance of the upper/lower pair exceeding \(.01933882837\). The two end images are noncongruent under all Euclidean motions; compactness then gives positive quotient Hausdorff distance.

The three 17-digit ASCII STL files sample the same material torus at \(h=0,\pi/6,\pi/3\), including the marked neighborhoods and the true rolled shoulder edges. Each has 6,360 vertices, 19,080 edges and 12,720 faces. Integer checks on the actually printed vertices establish opposite incidence on every edge, one cycle per vertex, connectedness, strict facet transversality and one positive regular-ray hit. Thus every delivered triangular torus is itself embedded.

| Fraction of the motion | Bytes | STL SHA-256 |
|---:|---:|---|
|0|3,907,200|`866e8ccfe33b96424b3f98ba1a9d606ded8884395457f3a92c9a92206d87afa4`|
|1/2|3,904,279|`c5ca954af971e312b9a6b6e692f8dfd80203a59ba5cffbe1ae2f001a44ad9cce`|
|1|3,906,767|`30017d53864711535f7b68234ea99e96b24995ea87eb8391e573f8063a89aa13`|

The reproducible scientific sources are the R421 complete shoulder producer, `3f95_short_waist_rolled_two_bands.py`, `3f95_short_waist_rolled_peak_exchange.py`, `3f95_strong_waist_rolled_metric_rows.py`, `3f95_strong_waist_rolled_child_gram.py`, `3f95_strong_waist_rolled_child_witness.py`, `3f95_short_waist_rolled_band_cover.py`, `3f95_short_waist_rolled_geometry_frontier.py`, `3f95_short_waist_rolled_material.py`, `3f95_short_waist_rolled_child_markers.py`, `3f95_strong_waist_complete_two_band_parent.py`, and `3f95_strong_waist_two_band_meshes.py`. For the five-level Gram CLI see the November 30 note *A strict complete-field descent on the R395 metric*. The December 1 notes *两条真实 Cartesian 腰带 62de 的全相法线偏移* and *rolled two-band signed pricing* give the exact geometry and physical generation stages. The mesh CLI takes the shoulder archive, child archive and an output directory. Only the scientific text and small source files belong in the research repository.
