# A single explicit central metric on the entire corrected motion of thick embedded spheres

**Proved by interval arithmetic.** Fix $g$ to be the first form of the original central position 18 of the thirteen-layer data, including its own original polar terms and without the later endpoint corrections. On the [corrected continuous motion](./R940-the-five-compact-correction-files-retain-full-embedding-both-displacements-and-cylindrical-support.md) one has
$$
    (1-.000360)g\prec X_t^*e \prec (1+.000360)g
$$
throughout all sixteen pieces and at all material points. This target is fixed before any time or space subdivision. It has the same exchange symmetry as the central position. The $C^2$ embeddings give a $C^1$ central metric. A smooth choice at the same tolerance also follows from the strict inequalities and compactness by smoothing. The result is a 360-ppm bound. The required one-ppm accuracy and frozen refinement are open.

## Matrix comparison

Use the two columns $X_v/L$ and $X_\theta/(C\rho)$ for every position with $\rho=1-v$. On the last span divide the second column by $\rho$ exactly. In powers of $y=\rho/h_v$ this just shifts the derivative coefficients down one place and divides by $h_v$ since the constant polar value has zero angular derivative. Away from the last span form the two numerators $\rho X_v/L$ and $X_\theta/C$ on the common radial degree seven. Their denominator has the positive Bernstein coefficients of the affine function $\rho$. Thus normalizing by those coefficients gives the rational weights of the [spatial variance lemma](./R940-spatial-variance-of-rational-bernstein-frames-and-the-common-metric-of-a-polynomial-motion.md).

The center uses the last of the nine unexchanged original basis slots. On every spatial subcell the kernel normalizes anew and bounds the two frame variances $S_X,S_C$ by the identity times
$$
 \tfrac14(3\max\|\Delta_{\rm ang}\|_F^2+7\max\|\Delta_{\rm rad}\|_F^2)
$$
for the respective frames. The maxima include every temporal control on the moving side. Let $A(t),B$ denote the two normalized frames at a single spatial coefficient and $G(B)=B^TB$. With $e=.000360$ the tests at this coefficient are
$$
   (1-e)G(B)+S_X\prec G(A(t))\prec(1+e)(G(B)-S_C).
$$
The actual degree-eight time Gram is formed by convolving all pairs of the five quartic controls with the Bernstein binomial factors. The code uses symmetric cross terms, computes the interval bounds of the two diagonal entries and determinant for each sign, and permits time subdivision before testing the coefficients. By the variance lemma a pass on all 32 spatial indices gives the actual inequalities. A failed spatial box can be subdivided on the simultaneous numerator arrays of all six frames and the same denominator. All time comparisons are redone on both children.

## Recovering the positions on the combined cells

Use the exact data of the [corrected motion](./R940-the-five-compact-correction-files-retain-full-embedding-both-displacements-and-cylindrical-support.md) with all five sparse correction files. The archive and inner-file digests are pinned by the workflow and script linked below. The constants are $L=2.285732426255858$ and $C=1.0477$. Use the decimal radial knots of each original spline layer, those of the later Cartesian fields, the rational mesh of 768 equal radial spans, and the two actual transition knots $.58,.91$. The union has 967 spans. The union of the angular knots, expressed as rational fractions of a quadrant, has 1080 spans. Both include the real knots of every layer. The time sectors on one side, in order, have endpoint identifiers
$$
 18,16,14,11,9,6,4,2,0.
$$
Each of the eight quartics uses the following coefficients. Denote the two original endpoints by $X,Z$. Use $Y$ for the archived combination of the seventeen original positions plus its two Cartesian midpoint increments. Take the five values
$$
 X+E_0,\quad (3X+6Y-Z)/8+D_1,\quad Y+D_2,\quad
 (3Z+6Y-X)/8+D_3,\quad Z+E_1 .
$$
Here $E_i$ are the endpoint corrections. The $D_i$ contain the stored quarter corrections at the outer two interior nodes, the subsequent Cartesian increments at all three interior nodes and finally all compact fields assigned to that piece. The three corner rules and all mirror parities are those of the corrected motion. The five values are converted to Bernstein form by inverting evaluation at $0,1/4,1/2,3/4,1$. The code does this on 23 weights, the first 17 for the original fields and the last six for the two endpoint increments, the single combined midpoint increment inside $Y$ and the three $D_i$. All data are in physical units. The half on the other side follows by horizontal exchange and angular reflection. The center with no endpoint correction is invariant under this exchange.

The local radial variable $y$ lies in $[0,1]$, with $v=v_0+h_v y$ except on the last span, where $v=1-h_v y$. The angular variable $x$ is centered on the containing one of 480 equal sectors of a quadrant and scaled by $h_\theta=\pi/(4\cdot480)$, so the actual angular span is a subinterval of $[-1,1]$. Restricted cubic B-splines are evaluated as power polynomials by the exact Cox–de Boor recurrence. Their coefficient multiplication separates the radial and angular axes. The initial quintic radial pieces are first evaluated on the original knots in Bernstein form, then restricted directly to the power basis in $y$. For a vertical correction with coefficients $a,b,c$ (taking $c=0$ when missing), put $\rho=1-v$ and use
$$
 s(v)\left(a+\tfrac12 L^2\rho^2(b+c\cos(2\theta))\right).
$$
The function $s$ equals zero up to $.58$, equals one from $.91$ on, and uses $10u^3-15u^4+6u^5$ in between for $u=(v-.58)/.33$. The highest radial degree is thus seven.

For the initial angular functions use the [interval Taylor evaluator](https://github.com/Rogerhu12/math-research-public/blob/5e520b72d99c135b98a11bd85e537f3fa5f49e06/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) of order twelve. Its last Taylor coefficient encloses the scaled derivative on the entire sector, also for the integrated waist coordinates, which use the derivative of order eleven of their tangents. For any such expansion with coefficients $b_\ell$ retain orders $0$ through $3$ and enclose the remaining terms by radius
$$
 B=\sum_{\ell\ge4} \ell(\ell-1)|b_\ell|/12 .
$$
For each of the first two angular derivatives with respect to $x$, use $4B,12B$. This follows by applying Taylor's formula separately to each derivative with the corresponding last derivative bound. For the added cosine the same rule uses $B=(2h_\theta)^4/24$. The tail slot has zero center and this radius, so multiplication by a signed weight uses its absolute value in the radius. For the retained cubic and both derivatives, conversion on the true angular subinterval $[a_0,a_1]$ uses values at both ends and their first derivatives times $(a_1-a_0)/3$. The corresponding tail is included in all four controls. Thus at each angle the actual remainder can be represented by the same error at all angular indices. The enclosing control arrays remain valid after subdivision even though the selected errors can depend on the evaluation point.

The checks below therefore use arrays of four angular controls, eight radial controls and five time controls. Radial power coefficients convert via the weights $\binom{i}{l}/\binom{7}{l}$ for $0\le l\le i\le7$. No difference across a numerically short cell is used to differentiate two sampled positions.

## Arithmetic

Arb runs at 184 bits and each midpoint-radius conversion checks strict enclosure there. The original binary64 data stand for exact dyadic rationals. Signed extraction of spline controls uses at most one nonzero of magnitude one per row. Compact products have errors covered by the pad below. The special corner combinations use absolute allowance $10^{-15}$, which suffices by the [stored bounds](./R940-the-five-compact-correction-files-retain-full-embedding-both-displacements-and-cylindrical-support.md) $|x|<20$, $|h|<.001$ and the stated fixed coefficients of magnitude at most one half. In this paragraph $x,h$ are sparse archive entries.

The binary64 array operations use a guard $(|u|+10^{-240})\,2\cdot10^{-12}$. For signed addition the scales of both inputs are included. For a matrix product with input centers $A,B$ and radii $a,b$, the unrounded radius estimate is $|A|b+a(|B|+b)$. A guard on $|A||B|$ covers cancellation in the center product. Each inner dimension is at most 2000 with at most four nonzero entries per row in the sparse products. Even 4000 elementary roundings give a relative error bound below $4.5\cdot10^{-13}$ times the absolute product sum. The final radius guard covers rounding in the nonnegative propagation and summations. All guard floors dominate gradual underflow. The C++ kernel uses endpoint intervals and expands by $2^{-49}$ times the larger absolute resulting endpoint plus $2^{-1000}$ after each binary operation. Floating contraction and fast math are disabled. The kernel checks that loaded values and radii are finite, and all accepted inequalities use interval bounds. The choices of subdivisions need no accuracy assumption.

## Reproduction

[Initial run 49259534040](https://github.com/Rogerhu12/math-research-public/actions/runs/49259534040), [source](https://github.com/Rogerhu12/math-research-public/blob/fba9bc1b1fff43e4a75de428535175da15d768b5/topics/visible-flex-new-mechanism/scripts/r940_the_common_central_gram_on_the_entire_corrected_quartic_chain_and_all_true_spatial_cells.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/fba9bc1b1fff43e4a75de428535175da15d768b5/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml). All 1080 angular indices were partitioned into groups of six. Every group tested all 967 radial spans and all eight distinct pieces. The threshold of 300 ppm left 729 of the 8,354,880 boxes unresolved. All those groups with any misses were logged, irrespective of the progress reporting stride. Their starting angular indices were 54, 180, 342, 360, 366, 378, 384, 390, 396, 402, 408, 414, 420, 426, 432, 438, 444, 450, 456, 462, 468, 642, 648, 660, 666. The output archive 16737803692 has SHA-256 b41e0a5a0a889bc998a5f1d0b766b42c1552b2aeaf4bbe2f5fb1a077171239b9, and metric-ledger.json SHA-256 ca469cf093becd0c8d27ca4f60af20cc2b0a33a496e229b4920294b08e9a22ba.

[Follow-up run 49262593432](https://github.com/Rogerhu12/math-research-public/actions/runs/49262593432), [source](https://github.com/Rogerhu12/math-research-public/blob/d41c4c152a9f4e1deca67fadfa2298b0c88c4604/topics/visible-flex-new-mechanism/scripts/r940_reprice_the_remaining_angular_cells_of_the_same_motion_with_the_same_central_target.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/d41c4c152a9f4e1deca67fadfa2298b0c88c4604/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml). The same inputs and comparisons were applied to all 1160400 boxes in those groups. The code reports in miss every cell requiring more than the first threshold, including cells subsequently proved. Each such entry has an accompanying level, with level 8 reserved for unresolved cells. The counts by first sufficient higher threshold are

| Level | ppm | Cells |
|---:|---:|---:|
| 1 | 301 | 63 |
| 2 | 303 | 113 |
| 3 | 307 | 187 |
| 4 | 315 | 206 |
| 5 | 330 | 113 |
| 6 | 360 | 47 |

No level 8 occurred. The output archive 16739336091 has SHA-256 e34d762307a3175f3f38814ff231d6bd6aa054e7acb45434bfdc91e18a8af73d, and metric-ledger.json SHA-256 03affa512b357d209ffeb8001c501f288132fa1d41305e8e3bf3f5b64cfc2de1. The largest successful comparison tolerance therefore suffices simultaneously everywhere with the initial target. This is an upper bound only.
