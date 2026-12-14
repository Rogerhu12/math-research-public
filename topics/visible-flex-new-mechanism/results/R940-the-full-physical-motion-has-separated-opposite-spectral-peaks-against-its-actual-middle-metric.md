# Opposite spectral peaks are separated on the complete physical motion at its actual middle metric

On the [40-span physical input](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md), freeze $H$ to the metric induced by the actual middle position. Let $G_t$ be the actual metric at time $t$, and put
$$
 a=\lambda_{\max,H}G_t-1,\qquad b=1-\lambda_{\min,H}G_t,\qquad
 E=\max_{p,t}\max(a,b),\qquad B=\max_{p,t}\min(a,b).
$$
The interval calculation below proves
$$
 E>118.6670648458\ {\rm ppm},\qquad B<117.9\ {\rm ppm}.
 \tag{1}
$$
Thus there are arbitrarily small physical $C^2$ perturbations of the entire closed movie that strictly reduce its worst error against this same $H$. They preserve the middle position, the three mirrors, the exchange of the temporal halves, the tenth-diameter tube and simultaneous strict macro inequalities. This statement concerns the induced middle metric. The original motion's smooth free-target price was already below 79 ppm. The [separate sixteen-field motion](./R940-sixteen-disjoint-physical-fields-on-the-entire-thick-motion.md) has a smooth uniform certificate below 75.75 ppm.

## Interval evidence for the quantifiers

[Source at aab307e54951](../scripts/r940_separate_the_two_opposite_spectral_errors_over_whole_time_links_at_the_actual_middle_metric.py) and [four native outputs](https://github.com/Rogerhu12/math-research-public/actions/runs/49313219597). The input arrays, hash checks, radial factors, angular charts and three material reflections are those of the 40-span certificate. In the original tensor array the first 36 derivative controls set the target. They are replaced by the two actual first derivative columns of the final control of cubic link 27 on the first temporal half. The other half uses the reflected angular argument; its angular derivative changes sign. The Cartesian axis exchange preserves the Gram. The physical middle is invariant under this exchange.

At material angular cell 10, radial cell 47, angular coordinate $0$ in the centered cell coordinate and radial fraction $3/4$, evaluating the two central and initial derivative columns directly in Arb gives a maximum absolute generalized eigenvalue deviation in ppm enclosed by
$$
118.667064845821900665024020814143267281386694111901686
       \ \mathbin{\pm}\ 4.69\cdot10^{-53}.
$$

For $\epsilon=117.9\cdot10^{-6}$, each accepted closed space-time box has one of the two matrix polynomials
$$
 G_t-(1-\epsilon)H,\qquad (1+\epsilon)H-G_t
$$
strictly positive throughout. One sign must work for **all** Bernstein controls of that box. If each sign fails at some control, the code subdivides and retests. It uses exact de Casteljau formulas with outward-rounded intervals in angle, radius and time. The product array has three time controls per affine piece and seven per cubic piece, with $1+86\cdot3+56\cdot7=651$ target and time slots. Definite matrices form a convex cone. The strict control bound therefore holds at every parameter in the accepted box, including polar limits after the usual removal of the vanishing angular factor.

| Paired angular sector | Paired material cells | Accepted boxes | Unresolved |
|---|---:|---:|---:|
| 0 | 3060 | 434572 | 0 |
| 1 | 3060 | 434563 | 0 |
| 2 | 3060 | 434556 | 0 |
| 3 | 3060 | 434552 | 0 |
| Total | 12240 | 1738243 | 0 |

Each sector tests the angular indices in one residue class modulo four and every radial index $0,\ldots,101$. The original reflection symmetries cover both physical lateral cells of each pair, since exchange reverses time about the physical middle. Compactness upgrades pointwise strict separation to (1).

## Physical descent for any separated compact family

In general let $0<E<1$ and $B<E$ on a compact continuous $C^2$ family. Set $\Delta=(E-B)/4$ and $T=\operatorname{tr}_H G_t-2=a-b$. Choose a scalar $\chi$, continuous in time and smooth in space, with $|\chi|\le1$, identically $1$ on a neighborhood of $T\ge3\Delta$, identically $-1$ on a neighborhood of $T\le-3\Delta$, and zero near $T=0$. For continuous input, first approximate $T$ uniformly well inside the gaps and then use a smooth scalar cutoff with flat plateaus. Invariant data allow a symmetry-invariant choice by averaging the approximant over the finite symmetries before applying the cutoff.

For a fixed center $O$ define $Y_{s,t}(p)=Y_t(p)-s\chi(t,p)[Y_t(p)-O]$, and set
$$
 P=\sqrt{1+E}+\sup|Y_t-O|\sup|d\chi|_H,\qquad K=2\sqrt{1+E}\,P+P^2 .
$$
For $0<s\le1$ the one-step change of each relative eigenvalue is at most $sK$, by the bound on the operator norm of the derivative of $\chi(Y_t-O)$. If $a\ge E-\Delta$, then $a>B$ so $b\le B$ and $T\ge3\Delta$. Here $d\chi=0$ and the metric is exactly $(1-s)^2G_t$. The upper eigenvalue drops by at least $s(1-E)$. If $b\ge E-\Delta$ the lower eigenvalue increases by at least $s(1-E)$ by the corresponding positive dilation. Treat the upper and lower deviation separately. Any deviation below $E-\Delta$ grows by at most $sK$. Consequently
$$
 0<s\le\min\left(1,\frac{\Delta}{K+1-E}\right)
 \quad\Longrightarrow\quad E_s\le E-s(1-E).
$$
This requires no multiplicity restriction on the set of maximizing labels or times. For the physical middle, $G=H$ and $\chi=0$. Taking $O=0$ respects the three spatial mirrors and axis exchange. The known strict geometry on the original compact physical movie persists under sufficiently small $C^2$ motion: the local principal-curvature bound retains strict slack at a radius just above $.1D_0$, separated foot pairs use compactness in the two-sided normal-chord inequality, and the marked and image distances vary continuously. The actual middle reference is $C^1$ when induced by a $C^2$ physical chart; one can also select a sufficiently close smooth positive invariant reference and obtain the same strict separation and a strict descent relative to that new fixed reference. No lower bound for continued descent to one ppm follows from (1).

## A full two-sided enclosure at the same fixed metric

**Proved by interval arithmetic.** For this same 40-span physical motion and the same actual middle metric,
$$
  118.6670648458<10^6 E<120.
$$
Both spectral inequalities pass at 119 ppm on 12,239 of the 12,240 closed material pairs. A 120 ppm test covers the remaining pair. Its use alone supplies no lower bound of 119 ppm.

The [two-sided verifier](../scripts/r940_enclose_both_signs_of_the_actual_middle_metric_on_every_material_and_time_cell_of_the_40_span_sphere.py) at f44e9e85e147abbb3aae56760377ce65ae3af36e reuses the two physical middle derivative columns and all 651 slots of the preceding sign test. A box now passes only if **both** $G_t-(1-e)g$ and $(1+e)g-G_t$ have strictly positive control matrices on that closed box. Both inequalities use the same angular, radial and time subdivisions. The depth ceiling is 18. Each material pair starts at 119 ppm; its local counters are reset for every higher budget tried. The four native sectors partition $j=0,\ldots,119$ by residue modulo four, each with $k=0,\ldots,101$. Reflected material angles and both temporal halves are evaluated. Every sector also recovered the independent fixed-point lower witness above. [Four native logs and output data](https://github.com/Rogerhu12/math-research-public/actions/runs/49337316309)

| Sector | Job | Pairs at 119 ppm | Pairs at 120 ppm | Accepted terminal boxes | Output JSON SHA-256 |
|---|---:|---:|---:|---:|---|
| 0 | 151822571741 | 3060 | 0 | 434733 | 169779c4eac72101f450b54572cf87c0f67ad574060d6d7e964ef2b613660f8a |
| 1 | 151822571028 | 3060 | 0 | 435005 | dff3a66a9ddc183388d725fe4ffcc51388b3808673c93637fae87687174dc31c |
| 2 | 151822571739 | 3059 | 1 | 434865 | 5df6b4126453985918de9ef8b9394b6bf808aeea317d8772f202645934a124d0 |
| 3 | 151822571419 | 3060 | 0 | 434875 | 9d4a371f3f1468e36cec411ab7efc37d6b45404c52c541884101ecc82d907dde |
| Total | | 12239 | 1 | 1739478 | |

The independent audit compared the two verifier sources, checked the exchange and middle controls, and reconciled all four logs; it did not repeat the native computation.

## A closed motion with pointwise area expansion at its true middle metric

Apply the scalar dilation in the [area-constrained fixed-middle construction](./R940-a-fixed-middle-problem-whose-only-remaining-obstruction-to-arbitrarily-small-strain-is-loss-of-geometric-slack.md#starting-the-constrained-class-with-a-large-thick-motion) to this particular 40-span movie. Let $J_t=\sqrt{\det(g^{-1}G_t)}$, set $\rho_t=\max(1,(\min_p J_t)^{-1/2})$, and replace $F_t$ by $\rho_tF_t$. The true middle remains unchanged. For $e=120\cdot10^{-6}$ the preceding actual-middle enclosure implies
$$
 1\le\rho_t\le(1-e)^{-1/2}<1.000060006,\qquad
 \rho_t^2 J_t\ge1,\qquad
 \lambda_{\max,g}(\rho_t^2G_t)-1\le\frac{2e}{1-e}<240.028804\cdot10^{-6}.
$$
The original [diameter and tube](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md#stronger-geometry-at-every-time) give $\widehat D_0<2.986640$ and $\operatorname{reach}\ge.298749>.1\widehat D_0$. The last link's new axial half-chord span is at least $X_0-(1-e)^{-1/2}X_1>.00068$ by the [original endpoint enclosures](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md#separate-endpoint-and-marked-pair-estimates). In the last half-micro-unit interval the gain is at least $X_0-.0000005-(1-e)^{-1/2}Y_0>.30015\widehat D_0$. The three mirrors make each such radius a critical value on its own image. Sard's theorem avoids the new initial surface's radial critical values at one clock in that interval, giving noncongruence at the same clock as the material bound. Uniform continuity of $\rho_t$ on the compact time interval preserves continuity in spatial $C^2$. The one-ppm and frozen-refinement requirements remain open.
