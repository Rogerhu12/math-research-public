# R2128. A whole time interval of cap-independent frozen waist overload

**Proved.** On the same material metric and elliptic orientation as R2116, the entire convex interpolation of the explicit R2016 waist traces from stored clock 28 through clock 35 fails a necessary condition for $\max|\kappa_i|\le3.014$. This holds independently of the polar boundary. The statement applies to the piecewise linear interpolation of the full prescribed tensors and, on each covered interval, to any other convex weighting of its two full traces. The nonlinear propagation from the actual waist at intervening times is a separate problem.

| Fixed polar-zero field | Strictly excluded stored clocks | Consecutive intervals excluded by that one field | Continuous support upper bound |
| --- | --- | --- | ---: |
| R2100 field selected at clock 30 | 28, 29, 30, 31, 32, 33 | 28–33 | .52805 |
| R2100 field selected at clock 32 | 29, 30, 31, 32, 33, 34, 35 | 29–35 | .57562 |

For example, the first field's certified excess is greater than .01844 at clock 28 and the second field's is greater than .04290 at clock 34. Each field and its R2116 support integral are independent of time. Its waist load is linear in the two full boundary shape components. Hence if it exceeds the same support upper bound at two consecutive clocks, it also exceeds the bound on their whole joining segment. The two interval ranges overlap.

**Directed projection of the 65 inputs.** Restore the four R2016 archives, giving 68 phase rows before accounting for the three overlaps. Each row retains its exact binary64 samples and time. Select the lower-numbered section at each repeated clock. The program also evaluates all three second copies and preserves their load intervals. In particular the stored time at clock 32 is `0x1.fffffffffffffp-2`, or $1/2-2^{-54}$. The decimal label .5 previously used for this clock is rounded.

For a fixed field, let $w(\theta)$ be either of its two actual metric weights multiplying the incoming angular or mixed shape component. Enclose each weight on 16,384 closed angular intervals and use the midpoint of its interval enclosure as a piecewise constant weight $\bar w$. Integrate its products with all the 768-sample real Fourier basis functions exactly in angle up to outward arithmetic, using the sine integral on each cell. Apply the transpose of the real discrete Fourier transform to these moments, so they can act directly on every array of exact dyadic samples. For the error from replacing $w$ by $\bar w$ use
$$
 \left|\int(w-\bar w)T\,d\theta\right|\le
 \left(\sum_j |I_j|\sup_{I_j}|w-\bar w|\right)
 \sum_{m=0}^{384}\sqrt{a_m^2+b_m^2}.
$$
Here $a_m,b_m$ are the directed real coefficients of that particular tensor increment, including the single Nyquist cosine. The two exact physical endpoint terms are integrated separately on the same closed cells and combined affinely at the stored time. This gives an enclosure for the continuous angular load of each full input. Lack of an exclusion in another row of this audit establishes no feasibility there.

[Run 48904130838](https://github.com/Rogerhu12/math-research-public/actions/runs/48904130838) used [workflow 32b47f776f4b3d631b663d7ed0c6c7dd1c6fe495](https://github.com/Rogerhu12/math-research-public/blob/32b47f776f4b3d631b663d7ed0c6c7dd1c6fe495/.github/workflows/larger-6b811939-osc-frozen-metric.yml). The two continuous projection outputs have SHA-256 `c01458f325ee68a12efdf7058375007b4a2caade2aa595a2f298bbb891f9be4b` and `c883a535ef2a927164676e32776f17fad65fbb057614c92b08279533f67d035e`.
