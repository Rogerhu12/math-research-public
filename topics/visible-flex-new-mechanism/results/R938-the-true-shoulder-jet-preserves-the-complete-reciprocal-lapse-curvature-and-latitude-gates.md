# The proved true shoulder jet preserves the complete reciprocal metric gates

**Proved by exact rational interval arithmetic.** Keep the dyadic core parameters, the four retained $q$-spline coefficients and all fourteen reciprocal-lapse coefficients of target `59903ff80f277e1b5fbdb4a91233ce6e44af311067cdf37cca16006f4a4416f3`. Define its three outer polynomial coefficients from the **true** scalar jet of the original smooth shoulder at $s=.24$. On the entire disk, including the unchanged core, the resulting exact metric has positive $q,j$, satisfies $|K|<16$, and passes the stronger full-latitude waist-mean bound used in the preceding selection. The smallest proved upper-inequality margin exceeds $9.6712274894\times10^{-7}$.

This repairs a scalar-definition gap in the preceding necessary tests. Replacing the three dyadic coefficients by the three true endpoint coefficients defines a new exact metric. It is not a refinement of the old finite metric, a transfer of the Cartesian shoulder, or a construction of an isometric thick carrier.

## The true endpoint and the fixed remaining coefficients

The [proved original shoulder calculation](R938-the-true-smooth-shoulder-generates-the-excluded-early-cut-long-polar-clock.md), run 47268825084, encloses the true state on the full interval $.24\pm10^{-12}$. The deliberately wider rational input boxes used here are
$$
 P_A\in[.819060593877,.819060593879],\qquad
 v_A\in[.038044266929,.038044266931],\qquad
 A_A\in[.173313221664,.173313221666].
$$
Here $v_A=p_s$ and $A_A=p_{ss}$ in the direction from the waist towards the upper pole. The last quantity is positive, since this endpoint is in the exact constant-coefficient shoulder segment $p_{ss}=(23/50)^2p$. No old scalar integration was repeated.

Let $(a,b,c)$ be exactly the stored binary values $(.46,.77,.075)$ and $x=r^2$. On $x\ge c$ put
$$
 q(x)=a+bx+\sum_{k=5}^7 C_k\left({x-c\over1-c}\right)^k+q_{\rm sp}(x),\qquad
 g={dr^2\over q(x)^2j(x)}+{r^2du^2\over q(x)^2}.
$$
On $x\le c$ use $q=a+bx$, $j=1$. The compactly clamped $q_{\rm sp}$ and $j-1$ are exactly those saved in 59903; their endpoint derivatives through order two vanish. The source restores their knots and binary coefficients from that file and checks its size and SHA-256.

Set
$$
 Q={1\over P_A},\quad D={(1+v_A)Q\over2},\quad
 D_2={D^2\over Q}-D-{A_A\over4},
$$
and
$$
 E_0=Q-a-b,\quad E_1=(D-b)(1-c),\quad E_2=D_2(1-c)^2.
$$
Then use
$$
 C_5=21E_0-6E_1+\tfrac12E_2,\quad
 C_6=-35E_0+11E_1-E_2,\quad
 C_7=15E_0-5E_1+\tfrac12E_2.
$$
These are the exact endpoint identities, with $ds/dr=-1/(q\sqrt j)$ in the shoulder-to-pole orientation. Since $j=1$ and $j_x=0$ at the seam, they give the true $p,p_s,p_{ss}$. Interval arithmetic deliberately ignores correlations among the three shoulder scalars, thereby enclosing every actual one.

| True coefficient | Lower bound | Upper bound |
|---|---:|---:|
| $C_5$ | .4167783410122571 | .41677834109319817 |
| $C_6$ | −.7710842330941660 | −.7710842329557132 |
| $C_7$ | .3452167836078769 | .3452167836683699 |

The decimal endpoints in this table are rounded outward by the source. The archived certificate also contains the exact rational endpoints.

## Uniform perturbation and curvature

Let $\bar q$ denote the finite dyadic profile and $\Delta_k$ bound the distance from its $k$th coefficient to the complete true coefficient interval. For $i=0,1,2$,
$$
 \delta_i=\sum_{k=5}^7{(k)_i\Delta_k\over(1-c)^i}
 \quad\Longrightarrow\quad
 |q^{(i)}-\bar q^{(i)}|\le\delta_i
$$
on $c\le x\le1$. These perturbations are zero throughout the core. The computed outward bounds are
$$
 \delta_0<1.475648713476\times10^{-10},\quad
 \delta_1<9.453363320483\times10^{-10},\quad
 \delta_2<5.120299957344\times10^{-9}.
$$

On any polynomial cell write $X$ for its right endpoint and let $Q_i$ be a Bernstein bound for $|\bar q^{(i)}|$. The conformal-profile curvature and the reciprocal-lapse term are
$$
 K_q=4\{q(q_x+xq_{xx})-xq_x^2\},\qquad
 D_q=q(q-2xq_x),\qquad K=jK_q-j_xD_q .
$$
Expanding each product gives
$$
 \epsilon_{K_q}=4\{\delta_0(Q_1+XQ_2)
 +(Q_0+\delta_0)(\delta_1+X\delta_2)
 +X\delta_1(2Q_1+\delta_1)\},
$$
$$
 \epsilon_D=\delta_0(2Q_0+\delta_0)
 +2X\{\delta_0Q_1+(Q_0+\delta_0)\delta_1\},
\qquad
 |K-\bar K|\le \|j\|_\infty\epsilon_{K_q}
                    +\|j_x\|_\infty\epsilon_D .
$$
Every quantity on the right is bounded on the full cell with exact rational arithmetic. The common upper bound over all cells is
$$
 |K-\bar K|<7.042797945900\times10^{-8}.
$$
The derivative here is with respect to $x$, as required by the curvature identity.

## The all-radius necessary inequalities

Take $B=4$. On each of the 68 outer cells and the one complete core cell, enclose $P=r/q$ using a directed rational square-root enclosure and the perturbed positive $q$ interval. Call the resulting interval $[p_-,p_+]$. Let $I_A$ be the **true** shoulder endpoint radius interval above, and put
$$
 d=\operatorname{dist}([p_-,p_+],I_A),\qquad
 U=\min\left(16,{4[1+4(.00418+d)]\over p_+}\right).
$$
The original true shoulder has radius variation greater than $.00418$. The free part between its rim and any current point has variation at least the distance between those radii. Thus $.00418+d$ is a valid lower bound for the actual accumulated variation at every point of this cell. The stronger sufficient test $K\le U$ implies the necessary positive-latitude bound $PK\le B(1+B\,{\rm TV})$ there. This use of a **lower** variation bound makes the chosen condition stronger, not sufficient for an isometric realization.

For each cell the computation forms exact Bernstein coefficients of $\bar K$ and verifies
$$
 \max\operatorname{Bern}(\bar K)+\epsilon_K-U<0,\qquad
 -16-\min\operatorname{Bern}(\bar K)+\epsilon_K<0 .
$$
All **69 of 69** cells pass. The largest upper excess is enclosed in
$$
 [-9.671227489405417,-9.671227489405415]\times10^{-7}
$$
on $x\in[.93525,.9414375]$. The largest lower excess is less than $-10.19848369588405$. The global directed bounds include $q\ge.46$ and $j>.2882137909670704$. They cover the full joint knot partition, not a finite sample grid. The retained analytic core is included separately; its three outer polynomial perturbations vanish.

The exact endpoint and complete scalar inequalities therefore persist for the true shoulder definition. The preceding **numerical** two-end integrated-mean and tilted-geodesic checks have not been promoted to continuous certificates or rerun for this new exact metric. The old Cartesian world, whose full Gram error is still of order $.7$, has not been changed by this proof.

## Reproducible receipt and scope

The only scientific run is [47296884484](https://github.com/Rogerhu12/math-research-public/actions/runs/47296884484), job `144918509701`, attempt 1, trigger `4a65208d1a92a441a1a755b5fa828ba2f00f69ea`.

| Item | Identity |
|---|---|
| Source | `scripts/r938_transfer_the_retained_reciprocal_metric_to_the_true_scalar_shoulder_jet.py`, Git blob `8209e887c12464e7be74e44d6175dac1824e1eae` |
| Configuration | `computations/true-shoulder-jet-transfer-through-the-fixed-reciprocal-metric-20261204.json`, Git blob `e89e047f4db030f4c6d2170dee4443b9edf2f117` |
| Workflow | `.github/workflows/visible-r938-true-shoulder-reciprocal-metric-transfer-20261204.yml`, Git blob `e1878cf0a6e2461b125bbdb938238162011c4b14` |
| Source SHA-256 | `c7b61e773ecdf7f49c2f2248076a2d9c6999b42adf45ffff6641a69d2451e7c6` |
| Configuration SHA-256 | `6a43324e1d5dce5f256c4c628bdb4bb2e21ad0a3d6775e846bf3ca4104168b13` |
| `summary.json` | 8,120 bytes; `c35350b367f4dde82bb355514fa32eea9cca5c7a9e87eb8cd0b0bedcd33916c1` |
| `true-shoulder-reciprocal-metric-cells.json` | 629,923 bytes; `142a2223d3895d6c33e657fed197147299a44881d6745c55a8f6cbafb1077ab3` |
| Official artifact | `15822556878`, 232,466 bytes; zip SHA-256 `dbd330ed56c632280154f3c612be1dd2925fa5bb98cc34340080c87e15c2cf9c` |

The outer timer is **799,082,762 ns**, including the inner **685,536,933 ns**. No prior shoulder ODE, LP, Fourier transform, diagonal or physical shape trial was repeated. The initial workflow event 47296495500 had no jobs because its unquoted install command contained a YAML colon; after changing it to a folded scalar, the one execution above ran. The job-empty event has zero scientific work.

This is a whole-domain scalar proof with explicit exact coefficients and propagated input uncertainty. The true Cartesian shoulder transfer, one complete closed isometric embedding, all ordered normal pairs, the complete moving family, and its fixed-metric refinement remain outstanding.
