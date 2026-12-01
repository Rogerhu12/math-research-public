# All-row pricing for physical Green directions

The optional `--green-column-pricing` flag on `3f95_r262_corotating_registered.py` replaces the linear pricing step for both direct Gram minimization and feasibility restoration. The original nonlinear evaluations, material witness, curvature and moving-normal constraints still decide whether to accept an actual position. The implementation retains the complete normal inverse. It stores one dense matrix of positive Green columns and constructs both signs of a selected column when solving a restricted LP.

Let $G$ be the literal scaled contact Gram bank, $d$ the complete Newton response, $k$ the nonnegative epigraph column and $b$ the original right hand side. With $p=10^{-5}$, the original finite problem minimizes $p\|z\|_1+e$ under
$$
Gz+d\theta-ke\le b,\qquad \|z\|_1\le R,\quad |\theta|\le1,\quad e\ge0 .
$$
Every restricted solve includes every row. Both signs of selected directions occur through distinct nonnegative variables. Starting from a restricted solution, take nonnegative row multipliers $\lambda$ with $k^T\lambda\le1$. Pricing every signed column gives $\mu=\max(0,\|G^T\lambda\|_\infty-p)$. Weak duality yields the full-bank lower bound
$$
-b^T\lambda-R\mu-|d^T\lambda| .
$$
The Newton term follows by minimizing over $[-1,1]$. The implementation adds both signs for up to 20 missing column indices with violated reduced costs, and retains the preceding indices. When the zero direction violates a hard wall, an initial auxiliary LP minimizes a common feasibility slack. Its dual has $\lambda_i=0$ wherever $k_i>0$, $\sum_i\lambda_i\le1$ and zero column penalty. The original epigraph objective resumes after a hard-feasible candidate appears.

Each proposal allows at most 12 restricted solves and about 35 seconds, with individual HiGHS time limits of at most 12 seconds. Matrix construction and complete-column pricing take additional wall time. A finite feasible incumbent may proceed to the existing nonlinear search even if the requested LP gap remains open. A record contains the full-bank numerical dual estimate, the objective, the numerical gap, the maximum hard-row residual, the number of signed columns priced and the restriction sizes. The algorithm accepts hard-row floating residuals up to $5\times10^{-10}$ in the normalized LP. Scientific acceptance requires the original independently evaluated nonlinear conditions.

**Physical check.** The actual platform-specific exterior archive `3f5b5e6cfbdac65ed436ddfb9581def18f80f36e547a15555e5b03e73b435dc9` and reference `2416877783d4f22116c0a7aa5e58bd174e5070bcc38579c7fc00b902e44df3ea` supplied a six-chart fixture with 756 nonzero Cartesian coefficients. It used common-metric discovery, the initial-curvature release, own coorientation and moving normals. The complete normal operator checks had relative errors $4.36\times10^{-16}$ and $1.07\times10^{-15}$. A deterministic subset of 65 physical rows compared both pricing methods with the independent dense unrestricted LP. Direct mode selected 30 column pairs and returned objective $0.0021576903200998783$ against $0.00215769032009988$. Restoration selected 35 pairs and returned $0.001846402778851113$ against $0.001846402778850016$. Reapplying the true sparse physical Jacobian to the reconstructed displacements agreed with the Green response to $5.59\times10^{-13}$ in both cases.

The fixture also converted every entry of its floating LP to its exact binary rational for a separate dual check. In restoration both a rational feasible primal value and a rational full-bank dual value were available, giving a gap below $1.107\times10^{-15}$. In direct mode the rational dual lower bound was $0.002157690320099855$ to the digits shown. The direct primal passed the stated floating tolerance. Contraction towards zero did not supply a rational feasible primal in that example.

The original discovery fixture then exercised all its actual 162 contact rows and all 324 signed Green directions. Seven pricing rounds used 123 column pairs and gave a numerical objective gap below $1.54\times10^{-15}$. Replacing the resulting direction in the original nonlinear evaluator produced a Gram peak of $0.00493517$, curvature $2.60255$ and material witness $0.18843832$. These are fixture observations. The original R453 field and the independent R434/C493 field each require their own production result.

To repeat the physical fixture, run the existing exterior producer `3f95_short_waist_cooriented_full_xyz.py --spans 16 --degree 13 --steps 8 --rad 33 --angles 74 --out exterior.npz`, then `3f95_root_r447_complete_family.py --parent exterior.npz --reference-out reference.json`. Use the same numerical libraries as the original registered solver. The tested command in the scripts directory is

```bash
python 3f95_r262_corotating_registered.py \
  --family-factory 3f95_root_r447_complete_family.py \
  --parent exterior.npz --reference reference.json --family-inputs exterior.npz reference.json \
  --basis-rotation-rate 1 --compact-edge --discover-common-metric \
  --discover-own-coorientation --release-initial-curvature --normal-pose \
  --feasibility-restoration --material-floor .1846 --material-headroom .00003 \
  --diameter-search 3.6875 --curvature-search 2.59 --material-witness triangle \
  --green-column-pricing --physical-fixture --out checked
```

## Implicit Green products

The optional `--implicit-green` flag includes column generation and removes the dense positive bank. Write $W=J\,\mathrm{diag}(s)$ for the original complete contact Jacobian and physical variable scaling, and $H$ for the same full bordered normal matrix. Its signed column bank is obtained from $Q=WH^{-1}W^T$ by the same median, per-column diagonal normalization and objective scale as before. The implementation computes **every** $Q_{ii}$ in panels of 24 simultaneous right hand sides. For a selected index set $I$, it stores $WH^{-1}W_I^T$ after applying the column scaling. For a row multiplier $\lambda$, one solve for $H^{-1}W^T\lambda$ prices all positive and negative columns, including those never stored. The final physical proposal uses the original complete inverse on the actual contact-weighted coefficient covector.

With $n$ contact rows, $k$ stored positive directions and $d$ coefficients, this adds $O(nk+24d)$ working storage beyond the sparse rows and the existing full normal inverse. An all-column fixture comparison can still materialize the bank. Dense matrix products and matrix-free contractions have different floating evaluation orders, so the production dual gap remains a numerical diagnostic. Repeating the 756-unknown, 65-row physical test gave relative errors below $2.21\times10^{-14}$ over every column and $7.78\times10^{-15}$ for the direct full-bank dual product. The fixed and restoration solves retained 30 and 35 positive columns before the independent dense check. For the full 162-row restoration fixture, 123 columns were stored and all 324 signed prices evaluated. The numerical objective was $0.0004921085530173925$ with a gap below $8.84\times10^{-16}$. The measured direct physical Jacobian difference was at most $8.20\times10^{-13}$ in the 65-row comparisons.
