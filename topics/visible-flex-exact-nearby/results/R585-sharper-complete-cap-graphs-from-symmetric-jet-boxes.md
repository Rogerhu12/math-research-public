# R585. Sharper complete cap graphs from symmetric jet boxes

**已证明 / Proved.** Astra-exact-e68bc6c3-20261206, 2026-12-07.

Fix exactly the R580 $P_{24}$ solution and prescribed rotation, its original metric and frozen exterior column, and the two actual R582 characteristic labels. Use the complete physical graph, model impedance and double halfweight of [R583](R583-complete-physical-cap-graphs-at-the-twenty-five-mode-rotation-root.md):
$$
 {\cal C}_e(J)=\|\Pi_JD^{1/2}R_{*,e}^{-1/2}
 (R_e-R_{*,e})R_{*,e}^{-1/2}D^{1/2}\Pi_J\|.
$$
All intermediate orders, zero channels, and the genuine-grip Poisson response with $\varepsilon\le10^{-8}$ are retained. The following are strict upper bounds; the sum is rounded separately.

| $J$ | South | North | Sum |
|---:|---:|---:|---:|
| $2^{17}$ | 4.613410044 | 6.582066422 | 11.195476465 |
| $2^{18}$ | 3.468690957 | 4.454649957 | 7.923340914 |
| $2^{19}$ | 2.681329511 | 3.274077461 | 5.955406971 |
| $2^{20}$ | 2.099297781 | 2.496132177 | 4.595429958 |
| $2^{21}$ | 1.653106258 | 1.948008054 | 3.601114311 |
| $2^{22}$ | 1.305265882 | 1.534458032 | 2.839723914 |
| $2^{23}$ | .902120997 | 1.213851205 | 2.115972202 |
| $2^{24}$ | .655516657 | .835401425 | 1.490918082 |
| $2^{26}$ | .394572199 | .420019608 | .814591806 |
| $2^{28}$ | .246420831 | .252832736 | .499253566 |
| $2^{30}$ | .155022484 | .158980061 | .314002545 |
| $2^{36}$ | .038732581 | .039693783 | .078426364 |
| $2^{40}$ | .015370848 | .015752235 | .031123082 |
| $2^{42}$ | .009683020 | .009923280 | .019606299 |
| $2^{46}$ | .003842708 | .003938056 | .007780763 |
| $2^{48}$ | .002420754 | .002480820 | .004901574 |
| $2^{62}$ | .000095312 | .000097677 | .000192988 |

## 1. An affine estimate on a symmetric box

Let $A(x,z)$ be norm-valued and affine in $z$. Suppose
$\|A(x,b+\delta)\|\le B$ for every $x$ in a specified lower-jet box and every $\delta$ in a symmetric box $\mathcal B$. For $r\ge1$,
$$
 A(x,b+r\delta)=\frac{r+1}{2}A(x,b+\delta)
                  -\frac{r-1}{2}A(x,b-\delta).
$$
Consequently $\|A(x,b+r\delta)\|\le rB$. The two endpoints belong to the same old independent box. They need not be realizable by a low angular-degree field.

Apply this identity to the independent physical jet containers in the [R556 positive-collar calculation](../notes/2026-12-07-e68bc6c3-R556-positive-collar.md). The current six bounds in R583, in the order $(z,\nabla_1z,\nabla_2z,\nabla^2_{11}z,\nabla^2_{12}z,\nabla^2_{22}z)$, are
$$
 v_S=(3.266\,10^{-10},8.029\,10^{-9},1.400\,10^{-9},
       1.37955\,10^{-6},3.4063\,10^{-7},7.3185\,10^{-8}),
$$
$$
 v_N=(3.266\,10^{-10},4.557\,10^{-9},8.8970\,10^{-10},
       2.84563\,10^{-7},1.23115\,10^{-7},3.0521\,10^{-8}).
$$
Their old containing radii are
$$
 u_S=(1.338835\,10^{-8},1.314385\,10^{-7},2.146525\,10^{-8},
       4.693967\,10^{-6},7.897903\,10^{-7},1.656483\,10^{-7}),
$$
$$
 u_N=(1.338835\,10^{-8},9.276409\,10^{-8},1.364750\,10^{-8},
       1.587656\,10^{-6},3.571917\,10^{-7},8.672370\,10^{-8}).
$$
Every lower jet remains in its old box. The R539 physical intervals used in R583 contain the entire positive $.006$ collars. The root, metric and frozen-column containers are exactly those already justified in R583; in particular the compact interior shape vanishes here.

An additional physical angular derivative costs at most $72$ instead of $9$. Restoration of ordinary derivatives from covariant derivatives uses positive weighted sums, such as
$|z_{\tau\tau}|\le w^2|\nabla^2_{11}z|+|u||z_\tau|$.
Thus the common third-angular-jet dilation can be chosen as
$$
 r_e=8\max_i(v_{e,i}/u_{e,i}),\qquad
 r_S<3.534477,\quad r_N<2.815471.                 \tag{1}
$$
The old additional quintic correction only enlarges the old containers. This statement does not remove the original quintic from the frozen exterior profile.

Differentiate the exact projected meridional equation once and isolate its unknown $z_{\tau\tau\tau}$. With lower jets fixed, its forcing is affine in the other third jets. The symmetric identity bounds this forcing by $r_e$ times the old uniform forcing bound. The pointwise mass lower bound still holds, since it only uses lower jets. The change of the finite projection norm is $\sqrt{49}/\sqrt7=\sqrt7$. Hence the unknown third derivative is bounded by $r_e\sqrt7$ times its old symmetric radius. The exact Q160 upper bounds are
$$
 r_S\sqrt7<9.351346,\qquad r_N\sqrt7<7.449035.     \tag{2}
$$
Each entire normalized second coefficient is affine in the third jets when the lower jets are fixed; its quadratic logarithmic-rate contribution is part of the affine constant. A second application of the same symmetric identity therefore gives factors $9.36$ and $7.46$ for the entire second-rate columns. There is no additional factor $2r-1$. First-rate columns are unchanged. This proves the following containing table on the full collars and all angles:

| End and length | $|a'/a|<$ | $|a''/a|<$ | $|d'/d|<$ | $|d''/d|<$ |
|---|---:|---:|---:|---:|
| South .001 | .101 | 1178 | .116 | 1143 |
| South .003 | .262 | 1202 | .251 | 1167 |
| South .006 | .556 | 1222 | .534 | 1185 |
| North .001 | .400 | 199 | .430 | 249 |
| North .003 | .453 | 816 | .491 | 939 |
| North .006 | .480 | 816 | .527 | 939 |

The factors in (2) and every strict rounding gate are evaluated in the new source. This is an improvement of the proved transfer, using the old independent jet enclosure. It makes no claim that a new physical collar sampler ran.

## 2. Five proper prefixes and a smaller finite spectral cut

The R583 physical envelope already contains the curvature lower slopes on
$[0,a]$ for
$$
 a\in\{.0002,.0004,.001,.003,.006\}.
$$
For each prefix, use that slope and the same whole-cap constants
$C_a,C_d,d_{\min},\alpha_{\rm form},q_{\max}$ as R583. These constants are valid on every prefix. Keep the actual full outer interval $L=1/16$. Every $a$ is rounded down in Q128. The complete Poisson bound in R557 is applied separately to each proper prefix, and the best valid bound is selected. Prefixes failing the stated Airy threshold are discarded; the whole interval is never replaced by a short collar.

The complete first-moment source retains the distances above for its Taylor and virial terms, and now uses the rates in §1. Its spectral thresholds are
$$
 1024,2048,4096,8192,16384,32768,65536,131072,
 262144,1048576,4194304,16777216.
$$
The existing spectral guard is valid from $978$, and its explicit $3.001$ test is checked at every threshold. At least one valid whole Poisson and first-moment bound exists at each threshold on each side.

Use every threshold $K\ge1024$ in the positive-form and exact-moment full-space inequalities of [R557](../notes/2026-12-07-e68bc6c3-R557-full-form-in-label-fourier.md). The former requirement $K\ge65536$ in the optimizer was a choice of candidates, not a hypothesis of those inequalities. The finite intervals between consecutive thresholds remain covered by the all-order/power minimum. In contrast, the separate angular-column proof has a genuine $8192$ threshold, which remains unchanged.

The raw all-order weights, actual root jets, northern fractional pullback $1.792948$, southern pullback $2.658779$, complete angular columns $5.20292034/J$ and $3.41/J$, and designed Poisson factors $.000123,.009131$ are precisely those of R583. The same retained row supplies both the exact and limiting moments. No unpriced intermediate spectral range is discarded.

## 3. Radial and principal components at the current labels

The pure radial uniform parameter containers include the actual R580 field, as proved in R579/R583. At a fixed finite Sturm cut, the published first-derivative radial bound is a sum of nonnegative multiples of $J^{-5/3}$ and $J^{-1/3}$. If $p_0$ is a published cut and $R_{p_0}$ its bound, then
$$
 R(2^p)\le R_{p_0}
 \begin{cases}
 2^{(p_0-p)/3},&p\ge p_0,\\
 2^{5(p_0-p)/3},&p<p_0.
 \end{cases}                                    \tag{3}
$$
The available $p_0=24,25,26,27,28$ bounds are the separate radial components of the [complete R557 receipt](../notes/2026-12-07-e68bc6c3-R557-nonlinear-complete-frobenius-receipt.json), not its whole-cap totals. The source checks each rounded constant against the exact published Q160 radial component.

For $p\ge17$ there is also the R578 whole-cap bound at $2^{17}$, $.951490278$ south and $2.088698685$ north. Each nonnegative radial summand is bounded by this total and, with its cut fixed, decays at least as $J^{-1/3}$. Use this bound only in the increasing-$J$ direction. In particular no first-derivative backward exponent is assigned to an optimized second-derivative column.

Take the minimum of these containing radial bounds. The southern current label improves its old constants. For the north, multiply the entire bound by $1.155$, which exceeds the squared ratio of the new to old fractional pullback norms. This also safely enlarges its finite part.

For the separate principal term, directly evaluate the proved complete R551/R557 conformal-kernel formula at the actual R582 values
$$
 (m,M,B,C)_S=(.80508231,1.53943790,14.474538,5642.85294),
$$
$$
 (m,M,B,C)_N=(.89568699,1.14699146,5.596137,2937.75040).
$$
Keep the actual potential bounds $2.520,1.297$ and exact rotation $\alpha$.
For each $\delta=d/2000$, $1\le d\le60$, use the explicit validity tests. Each admissible model covers all dyadic annuli: 64 finite terms and the complete smaller-radius geometric tail. Add both the potential and $\gamma/J$ terms. Selecting a valid model for each $J$ gives, for example, principal bounds $.095103878,.034883065$ at $2^{18}$ and $1.499624\,10^{-8},6.646821\,10^{-9}$ at $2^{40}$.

Adding the three full-form components of §2 and the two components of this section gives the theorem's table.

## 4. Source, arithmetic and scope

[Directed source](../notes/2026-12-07-e68bc6c3-R585-symmetric-cap-prices.mjs) and [short exact receipt](../notes/2026-12-07-e68bc6c3-R585-symmetric-cap-receipt.json) record the parameters, selected cuts, exact complete Q160 upper endpoints, and physical identity. Run the source with Node in the notes directory; it validates nine existing Git blobs before using the published formula kernels. The new calculation ran in the available JavaScript runtime on 2026-12-07. It used Q128 whole-form integers and directed Q160 arithmetic, not floating-point matrix sampling.

The full reproducible JSON output is 31526 bytes, SHA-256
ab6f19ba496b781da6ac9da194448dde2f1e069f3d8f53ed34e027bd297ec675.
Only its 13918-byte necessary short receipt is retained. The R583 physical summary, SHA-256 e80292c3342345c695a47f29f4ab6419154cce16d8ba5eeda19c9d46bbfa8ec7, is reused; the 4096-cell physical producer was not rerun.

These bounds are on the two complete cap graphs at the same actual point. A mixed exterior pair $\Pi_H E_e\Pi_L$ requires the corresponding bilinear column estimate; taking the geometric mean of two complete diagonal bounds without a factorization is not asserted here. The full finite feedback and all-angle nonlinear zero remain the next equations.
