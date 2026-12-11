# R2179. Three certified material contacts bound every convex fourth-level correction from below

**Computer-assisted proof.** At the exact physical time $t=5/256$ every convex combination of the locked fine movie $F$ and its three saved fourth-level candidates $F+V_1,F+V_2,F+V_3$ has relative Gram operator error greater than $1.4720634\cdot10^{-9}$ at some material point. The same four vertices have lower bounds $1.0431597\cdot10^{-9}$ at the exact binary64 time represented by .015225383132953851, and $5.0323928\cdot10^{-10}$ at the terminal time. These are lower bounds for the true finite positions on the fixed R2151 initial metric. The weights may be chosen independently at each physical time. In particular no positive time-selection rule inside this specific four-vertex convex hull can achieve $10^{-11}$. [R2167](R2167-continuous-selection-restores-the-fourth-fixed-metric-refinement-on-a-separate-grid.md) · [Download the exact witness data](https://github.com/Rogerhu12/math-research-public/actions/runs/48881650974/artifacts/16571119148)

## A lower bound valid for every choice of weights

For a fixed material point $p$, true tangent vector $u$, and fixed time, write $A=D F_t(p)u,\ B_i=D V_{i,t}(p)u,\ h=|D F_0(p)u|^2>0$. Set $r=|A|^2/h-1,\ l_i=2A\cdot B_i/h,\ q_i=|B_i|^2/h$, with $l_0=q_0=0$. For nonnegative $w_0,\ldots,w_3$ of sum one the exact relative directional strain is
$$
 r(w)=r+\sum_iw_i l_i+\frac{|\sum_iw_iB_i|^2}{h}.
$$
Consequently its positive and negative signs each have an affine lower bound:
$$
 r(w)\ge\sum_iw_i(r+l_i),\qquad
 -r(w)\ge\sum_iw_i(-r-l_i-q_i).
$$
For each contact choose one of these signs. Let $H_{ki}$ be its indicated affine lower value at vertex $i$, and let $\mu_k$ be any nonnegative weights with sum one. The whole-slice relative operator error of *every* convex choice is then at least
$$
 \min_{0\le i\le3}\sum_k\mu_kH_{ki}.
$$
This uses only signed directional evaluations; no optimality of a numerical solver is assumed.

## Contact selection and independent exact evaluation

On a search grid within the shoulder, try 32 directions in the whitened tangent plane, both signs, and a selection of high-value contacts for the simplex vertices and several of its interior points. Solve a linear program to propose weights and active contacts. Convert each retained nonnegative dual multiplier directly from its binary64 value to a rational and normalize their sum exactly. Fix the actual shoulder coordinate, longitude and two components of the material tangent as the exact dyadics represented in the output.

Independently reconstruct the original material tangent from the original rational Bernstein clock and the true Hermite shoulder positions, using the disk data for the original terminal shoulder jet. For the three design and refinement groups of R2151 and the three candidate displacements, multiply the archived dyadic matrices and state arrays in Arb at 320 bits. Use the full six exact shoulder constraints, exact rational time weights at the stored binary nodes, and the analytic derivative of the Chebyshev series with the physical shoulder scale. The trigonometric material longitude values are enclosed in Arb. The complete initial tangent is evaluated by the same procedure at time zero. Form and enclose all four rationally weighted contact sums and check each directed lower endpoint above the reported threshold. The JSON contains the contacts and rational multipliers, the four enclosed vertex sums and the numerical search diagnostics.

| Fixed time | Retained signed contacts | Certified common lower bound |
|---:|---:|---:|
| $5/256$ | 3 | $1.4720634\cdot10^{-9}$ |
| .015225383132953851 (stored binary64) | 2 | $1.0431597\cdot10^{-9}$ |
| $1$ | 1 | $5.0323928\cdot10^{-10}$ |

At $5/256$ the proposed contact-search weights on the reference and steps 1, 2 and 4 were about $(.18547,.19623,0,.61830)$. The lower bound applies to the *whole* simplex. For comparison the best independent R2167 time audit measured a maximum $1.681570657\cdot10^{-9}$ at that same time. A new candidate vertex can be screened at the three published contacts: if its weighted affine value also exceeds the existing threshold, adding it as a convex option preserves that threshold for the expanded hull. A successful refinement to the target tolerance must leave the current convex hull. Signed extrapolation and genuinely additional physical directions require their own geometric and metric checks.

## Reproduction

[Public run 48881650974](https://github.com/Rogerhu12/math-research-public/actions/runs/48881650974) · [pinned search and directed certificate](https://github.com/Rogerhu12/math-research-public/blob/e5f009d29335fbfcc968844494708589b2a86acd/.github/workflows/larger-6b811939-quantify-the-missing-fourth-level-directions.yml). The artifact ID is 16571119148, archive SHA-256 f1fa86a661b0670d54d1d260be5174878c15ddc4a0de0ba521d74a5cf37db87c. Its text file `convex-hull-witness.json` has SHA-256 1eff74d4032a5a4ff01607ac57fc690a09096da64dedd9fc5f7a37e6ffc54ba6.
