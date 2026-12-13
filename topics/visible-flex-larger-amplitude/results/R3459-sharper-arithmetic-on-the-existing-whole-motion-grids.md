# R3459. Sharper arithmetic on the existing whole-motion grids

On the unchanged twenty-position movie of R3423,
$$
 .4077< M_{\rm outside}<.485002,\qquad
 .4077<M_8<.467
$$
in ppb. Here the first maximum excludes the **open** piece 13, and the second uses the whole closed piece 8. These bounds apply unchanged on all three last levels of R3398. No new physical solve or sampling is used.

## Keep the two Gram evaluations in the same frame

Write $u=2^{-53}$. At a test point compare the computed difference first with the exact transformed Gram difference using the **computed** matrix $\widetilde W$. The angular polynomial $W$ of R3111 satisfies $\|W-\widetilde W\|_F<2\cdot10^{-14}$. With $A$ the true initial tangent, $\|A\|_F<30$ and $\sigma_{\min}(A\widetilde W)>.9$ by the initial test and its coarse arithmetic. Thus
$$
 W=\widetilde W(I+E),\qquad \|E\|_2<7\cdot10^{-13}.
$$
Congruence by $I+E$ applies to the *difference*. For transformed differences below $10^{-8}$ this costs below $2\cdot10^{-20}$. Retain the old $2\cdot10^{-7}$ for the initial defect.

Use R3111's masses, with $a$ native, $b_*$ individual spectral, $b$ combined spectral, $c$ correcting per combined control, $L$ absolute sum of correcting clock weights, $n$ their number and $m$ the preconditioner bound. Set
$$
 D=130a+(121\cdot21+232)b_*+165b+
 10L(7\cdot.251)+[L(n+115)+2n]c,\qquad
 \delta=u(4+2.45mD).
$$
Then $\delta$ bounds the Frobenius error of each transformed tangent with $\widetilde W$ fixed.

Here are the details for the old arrays. For a direct dot product with $j$ nonzero products charge $ju/(1-ju)$ on the absolute product sum. Indeed any term traverses at most one product rounding and $j-1$ sum roundings after zero terms are removed. Fused products with addition obey the same bound. Use the R3111 underflow allowance throughout. Multiplication by $\widetilde W$ adds a two-term contraction and the last addition costs below $4u$ in Frobenius norm by the coarse $1.11$ operator bound. Use $\sqrt6<2.45$ before this last addition.

* The native time weights are nonnegative of unit sum, costing $2(27+1)$ for clock and coefficient exports in units of $au$. The time, radius and angle lengths contributing are at most $27,6,29$. In the last contraction, even after adding the spectral term only one parity can be nonzero among the 58 modes per row. The two table exports cost at most four, the addition one and multiplication by the frame two. The total including cross terms is below 130.
* For the spectral time contraction use $114$ with weight sum at most $21$, two for coefficient export and $2\cdot114$ on $b_*$ for absolute clock exports. The remaining lengths are $120,29$ on the combined mass, with the same table and short operations. This gives the displayed $121,232,165$ allowances.
* In each correcting control, first pay two for relative exports and six for summing layers, each of mass below $.251$. After this sum use $c$ with $2n$ for the absolute clock exports and lengths $n,6,\le84$, then table and frame charges as above. The maxima include both charts' regular polar conventions. These rounded coefficients absorb the positive mass tests' summation errors, the small additive export floors and products of rounding charges.

With operator norms below $1.11$, $4.6\delta+50u$ covers both Grams, subtraction, norm and frame change. Indeed the two perturbations cost at most $4.44\delta+2\delta^2$. The two three-term Grams together cost below $16u$ by the column norm bound and the remaining scalar operations and the common congruence fit the surplus.

## Old grids

Chart | $a$ | $b_*,b$ | $c$ | $L$ | $n$ | $m$ | arithmetic in ppb
---|---:|---:|---:|---:|---:|---:|---:
R3111 shoulder | 1.90 | .008 | .0008 | 7 | 10 | 4.67 | .0025
R3111 disk | 7.23 | .022 | .0131 | 7 | 10 | 1.56 | .0025
R3307 and R3423 shoulder 8 | 1.91 | .008 | .0131 | 28.62 | 59 | 4.82 | .0055

The first two rows use R3203, including TANGENT_MASS below $.007624,.021896$ respectively in [the original run](https://github.com/Rogerhu12/math-research-public/actions/runs/49053077033). The last uses the same individual spectral controls and R3307's combined masses. Add $.002$ in each row for the R3203 truncation at measurement, keeping the restoration term.

On the whole R3111 disk substituting $.0045$ for $.055$ in R3203 gives below $.35$. On shoulder 19 use R3299's own $d=34$, $N=104$ from R2618. The coefficient of the $.012$ grid reserve in every cell price is at least
$$
 \sec(278\pi/1536)\sec(34\pi/208)>1.34.
$$
Thus the old $.494766$ decreases to below $.484716$ with $.0045$. All other retained shoulders already cost below $.485$ by R3299 and R3383. With R3227 and R3387 the exterior away from piece 8 costs below $.485$, before ordinary insertions. For these use $.485(1-s)+.04s+.41s(1-s)+.000002$ as in R3383. Keep R3342, R3334 and the R3387 joins.

On the 32 selected cells of [R3423](https://github.com/Rogerhu12/math-research-public/actions/runs/49125180109/job/151115196227), PRICE_TOTAL gives $c<.000381$, $a<1.740$, $m<4.522$. Thus $D<760$ and the arithmetic costs below $.0045$ ppb. Reduce the reserve from $.018$ to $.0065$. The two branches have slope at least $1.34$ before division and multiplication by $1.020$, giving $.482627-1.020(1.34)(.0115)<.467$. Every other prefix cell already below $.480$ used $.023$ on piece 8 by R3307, with slope at least $1.44$ before the time factor. Hence $.0075$ gives below $.457$. Keep R3423's disk and corrected tail. The insertion at $19/48$ preserves $.467$ since $.450+.009904<.467$.

For the lower bound use R3423's measured $.4181375$ and the arithmetic alone. Thus
$$
 \frac{.4181375-.0045}{1+.013104+2\cdot10^{-7}}-.000004>.4077,
$$
including the same possible shift out of the live support.

## Extension to new measurements

For the same decomposition, assume the same uniform bounds on raw tangents, fitted frames, initial defect, spectral masses and test magnitudes as in the preceding argument. Contract the native and spectral clock columns in precision at least 64 significand bits after the R3111 exports, with the clock exports checked to *relative* $2u$ up to $2^{-142}$. Round their outputs to binary64. Use the same binary64 radial and angular contractions, with the absolute $2u$ checks on the basis tables. For instance on x86 extended precision the clock product can use NumPy long double after checking the precision. Let $b_0$ be the maximum single-entry mass after applying absolute clock weights to the individual spectral coefficient masses. Let $c_0$ use absolute correcting weights on the sum of the individual layer masses, taking the maximum over derivative entries for each layer before summing. For $n\le27$ correcting columns with up to 92 nonzero modes per component and $L<7$ one can take
$$
 \delta'=u[4+2.45(m+10^{-9})(56a+8b_0+165b+160c_0+10^{-6})].
$$
Indeed the first two temporal contractions cost at most $(4+114/2048+1.01)u$ on the respective uncombined masses, including the final binary64 exports. The later contractions cost as above. For the correcting terms, $2+6+2+27+6+92+4+2<160$ includes the exports, layer sums, clock, radial and angular contractions, tables and frame.

In R3203 take degrees $25,35$ on the same ellipses. The two entry tails decrease by factors $35^3,15.5^3$. With $\|U\|_F<30$ and $m<4.82$ the difference of the transformed Grams loses below $2\cdot10^{-15}$ in total. Take grid reserve
$$
 1.00001(5\delta'+50u+2\cdot10^{-15})
$$
and restore $2\cdot10^{-15}$ after extension. For the R2634 space take degrees $37,398$ on 96 radial and 544 quadrant intervals. The ordinary factor is below $1.48$ and the R3359 eighth-order factor below $1.011$. On positive disk cells multiply the measured matrices by $(r/r_{\max})^2$ **before** applying both eighth-order filters, then multiply the resulting price by $(r_{\max}/r_{\min})^2$. The raw branch can also use that multiplier with the unscaled measured peak. Scaling roundoff fits the displayed surplus. The same $2.22$ measurement multiplier applies after filtering. These last rules give a bound conditional on the measured masses and norm tests for the new columns. Use R2618's $d_{14}$ for $.0000201$ in ppb on either side of time extension.