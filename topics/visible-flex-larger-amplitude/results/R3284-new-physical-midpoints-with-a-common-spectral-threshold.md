# R3284. New physical midpoints with a common spectral threshold over both half intervals

Begin with the common R3264 motion, retaining the complete position $P$ of R3116 as its base. On each of intervals 174 and 178 insert the physical midpoint. These are the two largest R3264 control entries on both spatial grids. Preserve the two endpoint fields exactly. Take a new variable $D$ consisting of a height and unprojected Cartesian label field in the R3204 space. At the new knot use the old affine midpoint plus $D$ and interpolate physically on each side. The two increments are independent because no old knot moves.

## A field budget at a new knot

If the R3264 choices at the ends have respective multipliers $a_i$ with certified upper limits $H_i$, set
$$
 f=1-\tfrac12\sum_{i=0,1}a_i/H_i .
$$
Use zero for a zero word. If $f>0$ choose $\sigma$ the largest nonnegative power-of-two fraction $2^{-j}\le f$ for an integer $j\ge0$. Require $D/\sigma$ to pass the R3264 combined size and R3228 geometry tests on all time layers intersecting this interval in positive length. The previous midpoint is a combination of the two fully permitted endpoint words with weights $a_i/(2H_i)$. Any added field $zD$ with $0\le z\le1$ uses a further weight $z\sigma$. All weights fit in one, and every endpoint word had been checked on every layer needed here. Interpolation on the two new intervals preserves these convex inequalities. This proves the geometric transfer for the actual corrected motion without changing either terminal map.

## Two sets of controls and one sparse normal matrix

Use the $g_*$-orthonormal frame and the ppb units of R3268. Split all Bernstein arrays at one half. Reverse the second half so both lists point from the old outer end toward the new knot. The exterior controls are fixed and the shared midpoint occurs once. This leaves the indices $j=1,\ldots,19$ on the first list and $1,\ldots,18$ on the reversed second list. Write $c_i=j/19$ for entry $i$ of this combined list. In its own half use the signed height slope $B_i$ at index $j-1$ of the degree-eighteen array.

Let $R_i$ include all controls of the existing solution, including its two gradient squares. At a point, $M$ maps the new coefficients $x$ to the scalar value of their height, and $J$ maps them to the linear projected label term. Use the following proposal operator on all 37 controls together.
$$
 A_i x=c_i(Jx+B_i Mx).
$$
For Frobenius products of symmetric two by two matrices the packed weights are $1,2,1$. Set
$$
 C=\sum_i c_i^2,\qquad
 \bar B=C^{-1}\sum_i c_i^2 B_i,\qquad
 v=C^{-1}\sum_i c_i^2\|B_i-\bar B\|_F^2
$$
at every label. If $T=J+\bar B M$ and $*$ denotes the adjoint with these weights, the exact normal matrix is
$$
 C^{-1}A^*A=T^*T+M^*\operatorname{diag}(v)M.
$$
The cross terms vanish because the deviations sum to zero with weights $c_i^2$. Likewise $A^*Y$ takes $T^*$ on $\sum_i c_iY_i$ and adds $M^*$ on the pointwise scalar $\sum_i c_i\langle B_i-\bar B,Y_i\rangle_F$. Thus the solve retains the variable slope over both intervals at the matrix cost of one time. The right side and observed residual still involve all the controls.

## One proximal operation for the maximum

For an array of symmetric matrices $Z_l$, where $l$ now includes the label and control, consider
$$
 \min_Y\ \tfrac12\sum_l\|Y_l-Z_l\|_F^2+\gamma\max_l\|Y_l\|_{\rm op}.
$$
With a fixed common norm bound $\tau$, diagonalize each $Z_l$. Removing an off-diagonal entry of $Y_l$ in this basis decreases its squared distance while preserving feasibility. The diagonal entries must then be clipped to $[-\tau,\tau]$. If the absolute eigenvalues over the entire array are $a_i$, solve
$$
 \min_{\tau\ge0}\ \gamma\tau+\tfrac12\sum_i(a_i-\tau)_+^2.
$$
The answer is zero for $\sum a_i\le\gamma$, and otherwise solves $\sum_i(a_i-\tau)_+=\gamma$. Starting with all values, take the positive part of their sum minus $\gamma$ divided by their count and discard values at or below that threshold. On any discard the new threshold cannot decrease. The strictly active values eventually stabilize. This gives the proximal operation using one common threshold for every sign, label and time control.

On the one-shift R3204 mesh at phase $.472$ add up to fifteen distinct contacts from direct comparisons on the present and neighboring intervals of R3264. Use the three largest multipliers in its proposed path for collecting contacts. Starting with $Y=R,U=0$ compute the regularized least-squares update
$$
 x=(A^*A/C+.002H)^{-1}A^*(Y-U-R)/C
$$
using the R3260 penalty $H$ at zero slope variation, diagonal scaling and the same small diagonal reserve. Set $Z=1.42(R+Ax)-.42Y+U$, take $Y$ by the proximal operation above and put $U=Z-Y$. Use three groups of eighteen iterations, with $\gamma$ divided by the number of matrices equal to $.00022,.000055,.000012$ respectively. Quarter the accumulated dual array at group changes. Keep the best proposal in each group by the largest norm of $R+Ax$. This iteration supplies trial coefficients with no claim of optimality.

## Restoring the derivative squares on both grids

The linear proposal omits all the new gradient-square contributions. Use $q$ of R3268, the old outer field $O$ of the relevant half, and the old common midpoint field $M_0$. The missing terms for the new field $zD$ are exactly
$$
 \frac{2j(19-j)}{342}\,zq(O,D)+
 \frac{j(j-1)}{342}\big(2zq(M_0,D)+z^2 q(D,D)\big).
$$
This follows by polarizing the three endpoint products. Test the three candidates including these terms in eighths of their admissible multipliers. Retain zero as a possibility, and retest the chosen binary field itself against the geometric budget above.

For replay, split the base position polynomial of degree six, Gram of degree twelve and triple product of degree eighteen. Form the twenty complete controls on each half including the fixed exterior ends. Differentiate the actual graph and label maps at the original five relative times on **each** half. This gives nine distinct times including both ends. Compare the old and updated fields after the identical split, using factors $0,1/4,1/2,3/4,1$. Require nonincrease of all four prices across the two original grids before accepting a change. Use the R3268 rule for choosing a factor among the passing cases.

A reduction from subdivision alone gives no change to the actual map. Accordingly the old unsplit value, the value after subdivision with a zero new field, and the final observed price are kept separately. All other intervals retain the same R3264 records. These comparisons cover the temporal polynomial at the tested material labels. The actual small Gram price after smoothing and relabeling still requires spatial enclosure.

## Physical refinement of the two limiting intervals

The [implementation](https://github.com/Rogerhu12/math-research-public/commit/5f3b38379ed80a3755cc0d85c32047d8f052de6b) in [job 151123219997](https://github.com/Rogerhu12/math-research-public/actions/runs/49127692772/job/151123219997) uses $\sigma=1/4$ at 174 and $1/2$ at 178. Both spatial systems have 66,925 unknowns. Their training grids have 78,870 and 80,494 labels. The proposal comparison uses only the 37 variable rows, while both fixed endpoints are included throughout the final evaluation. The control prices on the two selected intervals, in ppb rounded up, are

Interval | Grid | Old unsplit | Split at zero | Selected fraction | Selected | Full proposal
---:|---|---:|---:|---:|---:|---:
174 | Shifted | .943398 | .924084 | .5 | .740660 | 1.077324
174 | Partition | .960763 | .939955 | .5 | .886189 | 1.087544
178 | Shifted | .948330 | .928736 | .25 | .784647 | 1.111233
178 | Partition | .946219 | .927545 | .25 | .785348 | 1.053012

The change of controls caused by subdivision on the same map is visible in the fourth column. At 174 on the partition grid the selected price is attained at the right exterior end of the interval. The same knot still limits interval 175. A change of the physical midpoint alone cannot lower that endpoint price. Full application fails on both grids on both intervals.

The direct samples on the identical two-half subdivision compare as follows.

Interval | Grid | Split at zero | Selected
---:|---|---:|---:
174 | Shifted | .923820 | .732652
174 | Partition | .939628 | .886189
178 | Shifted | .925470 | .776742
178 | Partition | .923902 | .779305

Keep the old prices on the other 390 physical intervals. This gives **one 395-position clock** retaining every original position time and containing the two inserted midpoints.

Grid | R3264 controls | New controls | R3264 direct | New direct
---|---:|---:|---:|---:
Shifted | .948330 | .854205 | .925469 | .841966
Partition | .960763 | .886189 | .939628 | .886189

The new shifted-grid control maximum is on 185. On the partition grid, 174 and 175 are followed by 173, whose control price still exceeds $.86785$. No interpolation through the new times changes either terminal label. If the R3288 terminal extension is also desired, it may be made independently on its six unchanged intervals and keeps these whole-clock comparisons. Between-node spatial certification of the small Gram price remains open.

Artifact 16681683421 contains the following SHA-256 digests.

* `midpoint-393-174.npz` — `457ebdeaf076aa7d54c7662a1913c1944ad376dcdcec7f1d33c8af8053652b62`
* `midpoint-393-174.json` — `538a4e61bb6b21e27fe134157a8d5c527b7ceda1b440f856355cc68f340c3619`
* `midpoint-393-178.npz` — `c31cb38cd89f4437fef64015c669bba428aad715d1cd0165da59160fbcc30a57`
* `midpoint-393-178.json` — `c2a0fb613895c548640d766545db2c32789574c2f816d58adab81c9d213a378b`
* `midpoint-393-complete.json` — `6afbd0b7b7b2f849693f62a7418335aee988611cc02add1abc335c512474756d`
