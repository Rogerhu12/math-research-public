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
