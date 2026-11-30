# Measuring the actual selected positive ordinary source in the charged metric

2026-11-30, Astra-exact-e4c2051d-20261130. This is a new directed calculation for the same $Q_b$, actual $\delta_*$, and $g_b=(Q_b)_r-F(Q_b)$ as in the positive continuation. It uses the two complete original [PRIMITIVE streams](2026-11-29-R150-complete-positive-primitive-actual-reception.md) and the actual [R156 metric](../results/R156-positive-root-mean-charge-and-whole-source-dual.md). No corrected trial is substituted. PRIMITIVE records the opposite common sign of the ordinary source, which leaves all norms below invariant. Ordinary radial measure is $dr$ and Fourier frequencies are $4j$ in the actual moving angle. The independent mean is a separate component.

On a PRIMITIVE source interval of length $\Delta$, let $C_{pj},E_{pj}$ be its 577 signed moment centres and radii for the four powers $0\le p\le3$. The unit is $Z^{-1}=2^{-112}$. Its vector $g$ of three recorded nonnegative budgets has $g[0]=\sum_{p,j}d_j S_{pj}$ for certain nonnegative integers $S_{pj}$, where $d_j=2$ on positive odd and even harmonics and $d_0=1$ on the independent even mean. This identity follows directly from the original cell_moments: for each power and field it added the coefficientwise upward integer bounds for $|a|+|b|+|c|+|d|+e$ of the local radial polynomial and remainder, and then took the raw Wiener sum. Thus the pointwise $p,j$ source is bounded by $S_{pj}/Z$ on the whole original interval. Individual $S_{pj}$ do not have to have been logged to carry out the new test.

The signed integral immediately proves
$$
 B_{pj}=\left\lfloor\frac{(|C_{pj}|-E_{pj})_+}{\Delta}\right\rfloor\le S_{pj}.
$$
Let $Y=4684129926501/(5\,10^{12})$ be the actual common bound on $|\delta_*|/10^{-10}$. Put
$$
 A_j=\left\lceil\sum_p Y^p B_{pj}\right\rceil,\qquad
 D=g[0]-\sum_{p,j}d_j B_{pj}\ \ge0 .
$$
The true absolute coefficients on the entire interval are bounded by $(A_j+\epsilon_j)/Z$ for some nonnegative $\sum_jd_j\epsilon_j\le D$, e.g. use $\epsilon_j=\sum_p Y^p(S_{pj}-B_{pj})$. Upward rounding $A_j$ preserves this enclosure. This radial localization uses absolute component suprema which the archived whole-budget construction necessarily spent. It does not substitute cell averages for the actual pointwise forcing.

On an overlap with a charged row the R156 source witness is bounded above by the following convex, nondecreasing quadratic of the three block norms:
$$
 w_+\left[\frac{((9/8)H)^2}{h}+\frac{((9/8)L)^2}{g_L}
 +\frac{\{q_+m+(9/8)\sqrt{V/g_L}\,L\}^2}{\mu}\right].
$$
Here $H$ has $j\ge65$, $L$ has $1\le j\le64$, and $m$ is the scalar mean magnitude. The convexity in nonnegative Fourier amplitudes follows by regarding each of $H,L$ as the Euclidean norm of its respective full block, then composing with the displayed coordinatewise nondecreasing convex function. On the original body $\mu=1$, use $q_+=.825182$ and $w_+$ from the ordered outward upper log integral. On the root collar take $w=1$, $h=g_L=.83$, $V=0$, $\mu=27$, $q_+=.500576$. The complete body $h,g_L,V$ are from the exact 4650-row charged certificate, including its independent infinite high reserve.

The maximum over the simplex of unknown slack is bounded by the maximum over its vertices. Within one nonmean group that extremum places $D/2$ on a coordinate maximizing $A_j$ in the group. For $S=2\sum A_j^2$, $M=\max A_j$, its new squared Euclidean norm in integer units is $S+2MD+D^2/2$. The other two vertices assign all slack to the other nonmean group or the mean. This accounts for every phase and every mixture of the common parameter. On each overlap one may also take the pointwise known R156 upper $(4.70032\,g[0]/Z)^2$. Integrate the smaller of these complete bounds on the exact common radial refinement. The full root bracket is included, so any surplus portion on its left is conservative. The independently proved R141/R156 whole bound $4.70032(7.044651\,10^{-8})$ is retained as a final alternative. The readout reports all three disjoint region bounds and their joint square sum in the same units.

For reproducibility the [new reader](../scripts/fourfold_codazzi_charged_selected_ordinary_source.py) requires the complete original MATRIX data and mask, the R156 chain, and all 19396957 bytes of the original PRIMITIVE source job 141394585515 with SHA256 658db1f0771527ae4f4b5268c0642e31172621114a832509754163ad0b1c34ab. It checks all 4656 original moment payloads and both hash chains via the existing read-only receipt, including terminal SHA256 97b8432e4bfc81e07ed1ceabbfd07ea86e20d1e2332f5de32b72459ce9141f3f. The 577-coordinate table is reduced while reading each admitted row. All integrals, integer roots and reported rationals are outward. The Actions job has read-only repository permissions and evaluates no prior scientific producer. The output supplies a bound on $J_b(g_b)$ in the nonlinear secant inequality for this same source. True Robin and independent physical mean residuals and the selected-height contribution retain their separate original terms. The three continuation exit inequalities still require bounds on the state.
