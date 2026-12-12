# R2886. Shorter time control at ten to the minus eleven from small Gram products

**Proved, conditional on the spatial tests.** For $P$ the actual R2151 map and $V$ a physical position correction of time degree at most $h$ on a specified interval, test the full relative Gram error of $P+V$ against either fixed B metric, R2506 or R2698. Use $N+1$ Lobatto times as in R2618 and the entire material sphere. Each choice in this table suffices for a uniform error below $.01$ ppb. The four columns give $N$ for the indicated node limits in ppb.

|Stored endpoints|$h$|.0066|.007|.008|.009|
|---|---:|---:|---:|---:|---:|
|.697 to .703125|8|36|38|47|68|
|.697 to .703125|16|60|64|79|112|
|.972 to 1|8 or 16|93|99|123|176|

In particular on the last slab the $.0066$ test drops from 125 to 94 times even at degree sixteen. The two endpoints of the first slab meet that limit on R2754's changed input. The same test with the individual returned integers applies on **all 98 distinct intervals** of R2618.

**Proof.** Fix a unit material direction. Approximate $A=dP$ by $T$, using exactly the retained temporal coefficients of the 140 weights in R2778. For both metrics the regular coordinate length is below five by R2159, R2506 and R2818. The R2618 prices are 1600 per native field and the sum over the repaired spectral coefficients of their absolute values times $5(2j^2/X+m)$ or $5(m+1)(m+2j)^2/R$ on shoulder or disk. The latter prices are below 1600 as also follows from the run. Thus $|A-T|\le1600(1.1\cdot10^{-23})$. Also $|A|<1.02$ by R2558 and R2818. At the tested times $|dV|<2.021$. By R2558 with $N\ge2h$, $|dV|\le2.021\sqrt2$ everywhere. Consequently $|T+dV|<4$ and its Chebyshev coefficients have norm bounded by $U_0=4,U_i=8$ for $i>0$. For $i>h$ reduce $U_i$ further to the minimum with the sum of the absolute retained weight coefficients at $i$ times their individual prices. Set missing higher coefficients to zero.

By the Chebyshev product identity, truncating $|T+dV|^2-1$ to degree $d\ge2h$ approximates the true defect within
$$
 B_d=10^{-18}+\tfrac12\sum_{i,j}U_iU_j
 \big(\mathbf1_{i+j>d}+\mathbf1_{|i-j|>d}\big).
$$
The first term more than covers the background replacement. For a node limit $c$ in dimensionless units the program checks by 640-bit ball arithmetic
$$
 c+B_d<(10^{-11}-B_d)\cos(d\pi/(2N)),\quad N>d.
$$
Use R2558 on the polynomial and pay the approximation again.

**Reproduction.** [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/533a8aa54e6776a032ae8814bd0dba3b29fd5faf/.github/workflows/larger-6b811939-norm-small-products.yml) · [Public run 48987361958](https://github.com/Rogerhu12/math-research-public/actions/runs/48987361958). Use the exact binary64 endpoints of the three grids, even and odd interval indices in parts 0 and 1 respectively. SHORT_TEST lists the index, ends, reference count parameter, then $(N,d,10^{15}B_d)$ in the above column order for each degree. Use the ball comparisons in choose, not the printed decimal of the last component. The maximum spectral prices for the three blocks are below 189, 196 and 1. The two coupled-report.json SHA-256 values are

```
6aeb38439302d5e7ded912d0e6e01bbc3fc2f0978bfe47280a0a64d8fc4366e7
4451e902dede6f27975738698ccbd1d6f4a4980549955cfb6bd5b2f4b6551f13
```
