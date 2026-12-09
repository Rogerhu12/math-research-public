# R940 — Full finite-tail prices expose the transition cost omitted by head-only modal prices

## The actual calculation

Run **48347782437 / J148459571156** completed eight actual backward propagations: two physical inputs, modes j=2,3, and two actual join quadrature grids96/192. It used800 decimal digits and the specified terminal state

\[
 (f,p)_{13,i}=(1,m+.85m(m-1)A_{13}),\qquad m=j^2.
\]

The complete cells1–12 and every physical join to the inner end of cell13 were included, together with the actual entry bridge. Raw amplitudes were retained during backward transfer. The input has a proved infinite low-mode cone from cell7, but the chosen terminal state is a specified member of that cone, not a directed evaluation of the unique infinite line.

The original broad head reaches terminal radius1.444030352764765951809349394…. The changed input has lambda2=.8, lambda3–6=.3 and lambda7=1e−7, with the original ratio law thereafter. Its first six physical bridges have lengths .02,.001,.0001,.00001,.000001,.0000001, each split into separate left-germ, positive constant-to-constant, and right-germ blends. Its terminal radius is1.465003982672758104306868772….

The exact source and parameters describe both full inputs. The changed finite head has no inherited continuous geometry certificate.

## Actual192-grid prices

Normalize each computed mode by the largest sampled Euclidean displacement field on its complete priced tail. This is not normalization by an endpoint or a repeatedly rescaled state.

| Physical input | j | Sampled full field / absolute cut height | Full meridian first derivative / sampled field maximum | Full meridian second derivative / sampled field maximum |
| --- | ---: | ---: | ---: | ---: |
| Original broad head | 2 |287.3077509559082 |2.68608454214736e25 |6.42667541354057e265 |
| Original broad head | 3 |1.998126524350153 |6.49384696628959e23 |1.03884997108387e261 |
| Separated positive germs | 2 |59.67056299237190 |276173.667146578 |9.98145808327006e183 |
| Separated positive germs | 3 |3.338508895022652 |276188.453488486 |9.90329615883162e176 |

For the original input, both sampled displacement maxima lie in cell6. The first-derivative maximum lies in cell8 for j2 and cell7 for j3. For the changed input, both displacement and first-derivative maxima lie in cell3. Every reported second-derivative maximum lies in cell12, the last cell included.

The original192-grid cut lines are

    j2: -651.123954487125347057370101969629905960711924
    j3: -6.70395613626044691826470441237159021161239524

and the changed input gives

    j2: -51.8018862945477931114479255121397386194519847
    j3: -7.17113294003947081433924831287467248464774194

The original cut lines agree with the earlier narrower calculation to its previously stated numerical accuracy. That agreement does not control derivative prices deeper in the tail. The new96→192 changes in its cut lines are about1.76e−7 and1.68e−9; its field prices are correspondingly treated as numerical data, not directed values.

The old head-only normalizers287.1561/1.9918 were moderately close to the new full sampled normalizers. The omitted derivatives were not. A small change in displacement normalization cannot repair the omitted deep derivative cost.

## Which field derivatives were actually measured

For physical radius r, slope w, p=r f_r and m=j², set

\[
 A=-\frac{w(p-mf)}{m-1},\qquad Y=\sqrt{A^2+f^2}.
\]

The full meridian derivative of the infinitesimal displacement, measured per unit reference meridian arclength, has norm |f_r|. This follows from A_r=w f_r and ds/dr=sqrt(1+w²). Its second derivative has norm

\[
 \left|\frac{d^2\delta F}{ds^2}\right|
 =
 \sqrt{\frac{f_{rr}^2}{1+w^2}
       +\frac{w_r^2 f_r^2}{(1+w^2)^3}},
 \qquad
 f_{rr}=\frac{w_r}{w}\frac{mf-p}{r}.
\]

These are full vector derivatives. A small physical surface curvature w_r/(1+w²)^(3/2) does not itself bound them. In particular the actual sampled reference meridian curvature remained below2.400026 in both inputs while the modal second derivatives were enormous.

The source retains angular first derivatives as well. No angular or mixed second-derivative maximum was included in this report; a full C² norm can only require further control.

## Precise limitations and the necessary changed continuation

These values are samples of a specified finite-terminal numerical solution. They are not certified whole-tail suprema, directed lower bounds for the unique infinite solution, or a universal obstruction to finite nonlinear bending. The selected cone member's relative effect near the last cell must be enclosed before making an infinite-line numerical bound.

Uniform X sampling can also miss a narrow core maximum around

\[
 X\approx4\log(1/A_n)+\log100,
\]

where the integral part of V becomes comparable with its A_n^5/100 endpoint floor. Further price calculations must include these neighborhoods explicitly or use analytic whole-cell bounds. Sampling farther than cell12 can reveal larger maxima: the last sampled second derivative is not a proven global maximum.

What this receipt does establish is that a head-only calculation did not even evaluate the transition region that dominates the returned full fields. Neither of these actual numerical inputs supports a claim of a useful local C² amplitude on the basis of the old head prices.

The first-cell log-slope continuation48358216064 keeps the last actual thirteen-control cap and tests a new genuine physical freedom for matching. That matching calculation is allowed to finish, but is not promoted to an amplitude certificate. The finite tail itself must be redesigned or quantitatively controlled; improving only the cut direction is insufficient. The established deep infinite construction is retained as a boundary condition, while its finite installation and the resulting true field costs remain changeable input.

## Native receipt and reproduction

Trigger **c7774a6eb68ae4645e1968dfdcd3c8068b3cdd6e**.
Source scripts/r940_price_the_full_finite_tail_backward_and_compare_separated_positive_germ_joins.py,
blob **f6002e8417227f3f2073512da263fff1835c1f95**.
Input computations/20261209-backward-full-tail-fields-and-separated-positive-germs.json,
blob **f8a209967337057b7956e9db78e72f198fa02519**,
SHA256 **cb35991481efde2f4dd409ad230da5bd334f7b153d55f0cb4e718986e73b4ca7**.
Definition parents **0ab8554d147dec75ac32edea1d629ada6a85736f** and
**9a9768db454dfa9b63258f96d843c0efa9fcd5d6**.

Artifact **16311242443**,26334 bytes,
SHA256 **83f6adb1c3a9b7c9588c98ec1429bd1e07076838e0554df417c2727338f2affd**.
Report56116 bytes, SHA256
**dba243ba327b53f5f15e7c769275cf69caf75dfec2ce21520123f3e0c7e94ecb**.
Scientific runtime2975.495027425 seconds.
All eight actual rows and all cell endpoint amplitude ratios are in the native artifact. Generated output is not duplicated in the repository.
