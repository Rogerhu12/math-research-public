# Rigid horizontal sections lengthen both short crossings, but all 95 retained wide worlds exceed the waist diameter budget

The high circular arc of the true wide waist has radius $.31$, hence every completion satisfying the reach requirement has diameter at most $3.10$. This condition follows from the [actual retained waist](R938-the-true-wide-cylindrical-waist-carries-one-fixed-mark-with-the-same-diameter-through-the-entire-slide.md) and holds across every choice of meridian clock and both angle registers. In this experiment every one of the 95 retained complete spatial maps already exceeds this limit on its coarse sample. Their smallest sampled diameters were 3.13257618 and 3.17479542 in the .82 and .66 families.

**Spatial construction.** For a horizontal unit axis $n$, put $e=n\times e_z$. Write $t=e\cdot X_h-p$. At each original height $z$ the new position is a rigidly moved horizontal plane. Its heading satisfies $g=\tan(\Theta/2)$, and the new center follows $C'=d[2g e+(1-g^2)e_z]$. The degree-nine Bernstein profiles $g,d$ are constant near the two openings; their first two endpoint derivatives vanish at each junction with a constant piece. The derivative in the old horizontal and vertical coordinates is exactly
$$D\Phi=R_\Theta\operatorname{diag}(1,1,m),\qquad m=d(1+g^2)-2g't/(1+g^2).$$
Thus an old material tangent $v$ has new squared length $|v_h|^2+m^2v_z^2$. The computation fitted $d$ to the full two-dimensional Gram tensor and the pre-existing separation potential for each proposed heading, then evaluated the true spatial two-jet. The top rigid pose uses exact rational polynomial primitives and the rational half-angle rotation. It acts on the entire cap. On $|t|\le1.83$, strict positivity of the symmetric derivative follows from $m>g^2$ and $mg^2<1$. Its determinant on the turning plane is $(m-g^2)(1-mg^2)/(1+g^2)^2$. The two inequalities hold on both ends in $t$ and on every radial span for the two selected maps by exact rational Bernstein control. Strict monotonicity gives injectivity there. The largest measured $|t|$ values on the independent free annuli were 1.10509 and 1.34406. Continuous containment of an input surface in that strip is a separate geometric hypothesis.

Each of the two original separation-optimized inputs supplied 64 new section fits. Fifteen and five failed the working whole-strip control test. Thirteen additional .66 trials lay outside the prescribed pole window. The remaining 49 and 46 received actual coarse spatial evaluations. The ten finalists received 20 and 26 new directed clock checks respectively. Both selected clocks cleared all 256 shift inequalities and the Gaussian curvature test; the bidirectional Codazzi mean comparison produced no contradiction. Their pole heights alone now also exceed $1.55$, so either reflected pole pair is already too far apart for the retained waist.

| Selected complete spatial world | .82, trial 51 | .66, trial 24 |
|---|---:|---:|
| Original and new independent crossing chain upper | 1.408990 / 1.477441 | .968822 / 1.178888 |
| New meridian length and pole height | 1.68042331 / 1.56771501 | 1.52557084 / 1.59627195 |
| Full-shift margin lower | .02663863 | .01681061 |
| Independent Gram error | .61364848 | 1.39341737 |
| Work / independent maximum absolute principal curvature | 5.056545 / 5.395507 | 5.783517 / 5.966421 |
| Independent sampled diameter | 3.18519751 | 3.36472692 |
| Independent signed ball penetration, minus / plus | .051790 / .002861 | .041121 / .004906 |
| Two thin-collar sampled curvature peaks | 4.402725 / 5.155844 | 4.437506 / 4.293075 |

The two open donor collars agreed with the rigidly transformed hard donor to $4.45\cdot10^{-16}$ in all six two-jet entries. This trial gives explicit smooth shapes and exact end poses. The diameter and principal curvature readings already exclude the selected candidates. The earlier arbitrary-registration distance obstruction concerns the different unbent hard pair.

[Official run 47457184210, job 145473502072](https://github.com/Rogerhu12/math-research-public/actions/runs/47457184210/job/145473502072). Scientific runtime 24.023764 seconds. Summary 138981 bytes, SHA-256 `38c59d0897a17f87e56d8c9d0785981acda2bf4fda5cbcca2649b539e4cc551a`. Artifact 15904634611, 5283228 bytes, ZIP SHA-256 `5c31ff42f5040594fb8377e59f2fedeede2615eb0be07863fc6f14eb1238f674`. [Section map and exact primitive](../scripts/r938_bend_rigid_horizontal_sections_by_an_integrated_rational_heading_and_fit_the_actual_vertical_metric_factor.py), [configuration](../computations/bend-the-whole-registered-wide-world-by-rigid-horizontal-sections-and-an-exact-polynomial-center-primitive-20261205.json).
