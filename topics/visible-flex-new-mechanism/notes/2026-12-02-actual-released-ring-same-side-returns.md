# Actual released-ring primary tracking and same-side fifth work

The two jobs of [run 46873311863](https://github.com/Rogerhu12/math-research-public/actions/runs/46873311863), checkout 4c3744bdbeeecc9e533693f45e6c8a30b48638b8, used the unchanged original thick H106 rational midpoint input, ray 2, and actual physical polar modifications. The primary center eigenfunctions were selected by their actual overlap. Their indices are 0 and 2; the independently localized fifth mode has index 1 and ring mass greater than .99997 over the sampled crossing. The earlier fixed index for the 13 mode did not represent this central branch.

Both inputs now give same-side sign changes of the discrete pole-subtracted fifth work. The true finite source files include their detuned readings and subsequent safeguarded iterations; the log label “triple” prints the three-spectrum reference and the selected detuned state together and is not a declaration that only the exact resonance was measured.

| Physical epsilon | 768-grid resonance width | Same-side fifth eigenvalue faces | Product lambda5 times O5 at the faces |
|---:|---:|---|---|
| 1/32 | .3256086849210978 | [5.634353053562968e−11, 1.8788007954961827e−10] | [−8.637872566071605e−8, +4.041252149607458e−12] |
| 1/16 | .32655504209406183 | [1.2004946625329693e−8, 3.6014864018135695e−8] | [−2.153901497511279e−12, +1.591105344881445e−5] |

The selected fine width is .3256086849194123 for 1/32 and .32655504198364826 for 1/16. The predicted detunings are respectively 1.8787392585927721e−10 and 1.2004949855371728e−8. The normalized square-residue readings are −31.54647187 and −31.55114378, compared with their expected values −31.54856833 and −31.54894918. The sampled initial diameters are 2.05753432 and 2.05496138, with sampled maximum axis curvatures 3.55261223 and 3.55491308; these do not by themselves prove global reach.

This is not a continuum fifth root. The 1/32 resonance widths at the three grids are .3259303156685363, .3255774542317899 and .3256086849210978. For 1/16 they are .3263047344028993, .32653619806777734 and .32655504209406183. The grid changes shift the apparent physical root by far more than the desired detuning from resonance. The unrefitted preceding state at the final grid has fifth eigenvalue .0034073806883268536 or .002048882399241286, respectively, and restored fifth work approximately 656.72042 or 662.68247. Thus separately refitting on each grid cannot be counted as fixed-metric convergence.

The actual full output and all resolved intervals are retained in the following official artifacts. Only necessary selected physical states and provenance belong in git; no reproducible archive is copied into the repository.

| Epsilon / job | Actual exclusive science time (ns) | Summary bytes / SHA256 | Artifact bytes / ZIP SHA256 |
|---|---:|---|---|
| 1/32 / 143432907697 | 659626100553 | 276562 / 035ff0334ac871f9643c093788b53613054698f817630bdeff9764d68f8f4334 | 15599933426, 63490 / c86047b754b76b41950fe2d73f8b4bd1fd62410be3c3aaa342a77b28414f6e47 |
| 1/16 / 143432908062 | 689840701662 | 281222 / 43a2982232af902189923ba75fd9dd78aa68b21219f93302840d1e26a856c370 | 15600545699, 65419 / eca5f79400f3a1d6d7737df2e88502213691c3c2bf3ad9411ef8eab662f42662 |

Source git blob f138a03720c8a299f267801f38c7400fbf1b2383, immutable source commit ae1572c67b13e77c94cb7dc02613bc36e2ad66e9. The [recorded run configuration](../computations/run-r935-released-ring-20261202.json) pins all dependencies and the original static artifact.

The next computation reads these actual final states by continuous fixed-index two-sided Sturm phases. It first measures their unaltered physical spectra at three different precisions and tail truncations, then labels any refit separately. A continuous spectral match alone will still not establish the full nonlinear isometric branch.
