# R412. A genuine zero of the first nonconstant circular moment

**Proved (one matching row, not a closed surface).** Keep the complete frozen
negative disk of [R407](R407-complete-frozen-negative-mixed-curvature-attained-by-a-genuine-positive-cap.md),
including its actual primitive $Q_*$ and circular curvature $C_*$. There is a
positive rotational metric in the explicit compact one-parameter family below
whose genuine complete mixed-boundary disk satisfies
$$
 B_+=B_*,\qquad
 \left\langle(C_+-C_*)\cos(2\theta)\right\rangle=0,
 \qquad \langle f\rangle=\frac1\pi\int_0^\pi f(\theta)\,d\theta.       \tag{1}
$$
The disk has a regular spherical pole, a classical continuous circular row at
the parabolic rim, meridian length less than $1.686609$, and whole-disk second
fundamental form bounded by $7.34$. These are the same actual disk and metric
at the parameter in (1). Equality of the remaining circular row is not asserted.

## 1. The same complete mixed row throughout the path

Use inward meridian arclength $y$, initial radius and slope from R395, and the
same fixed mollified smoothstep $S$ as in the [family proof and sources](../notes/2026-12-05-a95a6ced-positive-moment-endpoint/proof.md).
For $u\in[0,1]$ put
$$
 c=.325-.041u,\quad w=.2225+.0055u,\quad
 P_u(y)=(6.7+8.3u)y+4y^2+(90-130u)y^3,
$$
$$
 W=S((y-.015)/.16),\quad E=1-S((y-c-2.5w)/(.8w)),
 \qquad K_u=(1-W)P_u+W\bigl[.025+A E e^{-((y-c)/w)^2}\bigr].       \tag{2}
$$
Solve $a_{yy}=-K_u a$ with the common initial data, choosing $A$ by
$a_y(1.06)^2+.025a(1.06)^2=1$ on the branch $a>0$, $a_y<0$ at $1.06$.
The constant-curvature continuation has one regular pole.

The completed eight-class certificate in run
[47473717635](https://github.com/Rogerhu12/math-research-public/actions/runs/47473717635)
covers all 512 closed parameter intervals and 10,600 radial cells per interval.
The family source SHA256 is
`1932e35a6be20ff830dab1cd1cd84446a0f959d408cef66cb96412635194f0f3`.
It proves $\partial_A(a_y^2+.025a^2)>.7516407$, opposite energy signs at the
two amplitude endpoints, and overlap of successive amplitude brackets. Thus
the actual amplitude is uniquely and continuously selected. Its further
outward bounds are
$$
 L<1.686609,\quad 4K-\Delta_gK/K<53.733778,
 \quad a(1.06)>.5696368,\quad a_y^2+a^2K<5.385333.                 \tag{3}
$$
The two Hamilton--Jacobi boundary gains exceed $.2556281$ and $.3107344$,
whereas $\operatorname{osc}Q_*<.216149$. The common box
$$
 \operatorname{osc}Q\le .217,\quad |Q'|\le .237,
 \quad -1.16\le Q''\le1.07                                      \tag{4}
$$
contains both the true $Q_*$ and its specified 384-harmonic approximation.
The full R399 boundary comparison and interior cofactor estimate therefore
construct, for every actual $u$, the unique entire positive disk with mixed
row $-Q_*'/a_*^2$ and bound $|\mathrm{II}|<7.34$. R413 gives the classical
root and its uniform regularity on this compact family. These statements
concern the infinite equation, not the design truncation.

The circular moment in (1) is continuous in $u$. One can use the common
R413 root compactness and uniqueness. Alternatively, the full Green formula
from the family proof has a uniformly vanishing polar contribution: after
normalizing the primitive at the pole, $|q|\le7.34r^2/2$ and
$a\ge(a_*/1.690)r$, so a polar interval of length $\delta$ contributes
$O(\delta)$ for a fixed smooth angular test. Interior compactness and
uniqueness identify every subsequential limit; then let $\delta\downarrow0$.

## 2. Complete positive endpoint certificate

At $u=1$ the polynomial in (2) is $15y+4y^2-40y^3$, $c=.284$, $w=.228$.
The energy root is in $[3.423640952,3.423640961]$. The 30-place integer
endpoint energy bounds nearest one are respectively
$.999999997074768533123032041646$ and
$1.000000003073955148121936121298$.

The [selector](../notes/2026-12-05-a95a6ced-positive-moment-endpoint/select.mjs)
uses the exact dyadic $Q_{384}$, 416 output harmonics, 1,300 radial intervals,
38 design sweeps, and pinned Node 24.22.3. Its selected trial hashes are

| Trial | SHA256 |
|---|---|
| root | `0cd4569d6865b087ec27ee4441cc4c0e7c8da14713a056479713e9b2225f3baa` |
| annulus | `0d6e284fbf5efe32ea95d7411729f5176dbf0fa642a7d11cfa3b94c3a63fd43e` |

Run [47476176188](https://github.com/Rogerhu12/math-research-public/actions/runs/47476176188),
source commit `e9fa3af2b6da2e208ef98e1f3e3c67bb8a489963`, finished all of its
15 jobs successfully. The following are the actual signed comparison
outcomes, recovered from the completed logs; no completed field comparison
was rerun in this continuation.

| Class modulo 12 | Closed cells | Lower signed margin | Job |
|---:|---:|---:|---:|
| 0 | 218 | $1.6950881\,10^{-6}$ | 145538594795 |
| 1 | 218 | $1.6943430\,10^{-6}$ | 145538594814 |
| 2 | 218 | $1.6935930\,10^{-6}$ | 145538594811 |
| 3 | 217 | $1.6963525\,10^{-6}$ | 145538594848 |
| 4 | 217 | $1.7009091\,10^{-6}$ | 145538594802 |
| 5 | 217 | $1.7001888\,10^{-6}$ | 145538594850 |
| 6 | 217 | $1.6994751\,10^{-6}$ | 145538594863 |
| 7 | 217 | $1.1235756\,10^{-7}$ | 145538594835 |
| 8 | 217 | $2.1690578\,10^{-7}$ | 145538594801 |
| 9 | 217 | $5.8121459\,10^{-7}$ | 145538594791 |
| 10 | 217 | $1.6965612\,10^{-6}$ | 145538594817 |
| 11 | 217 | $1.6958213\,10^{-6}$ | 145538594843 |

The classes cover exactly 2,607 segments, with no extra splits. The root job
145538594820 covers all 120 closed root cells for
$P_\pm=P\pm(.00135-.014y)$. Its signed margin stays above $.0112470166$;
the two root-to-interior crossing surpluses exceed $.00002481498$ and
$.00002478180$. The spherical job 145538594834 gives upper polar gap
$>3.9543021\,10^{-6}$ and lower polar gap $<-3.8896520\,10^{-6}$.
The [receipt](../notes/2026-12-06-e68bc6c3-positive-endpoint-receipts.json)
records every job and full-log hash, exact integer polar outputs, and the
root crossing records.

Here all signs are signs of the continuous interval comparisons defined in
the [root proof](../notes/2026-12-05-a95a6ced-root-moment/proof.md) and the
exact endpoint patch. The computations include the full Laurent products,
continuous angular cells, radial remainders, mollifier-enlarged coefficient
intervals, and floating-point padding. The numerical design itself is not
used as an exact solution. The strict root crossings attach the two root
Hamilton--Jacobi comparisons to the signed inner annulus; the strict polar
crossings attach that annulus to the exact sphere. The same comparison and
strict-cut limit as in R405/R411 consequently imply
$$
 |a_*C_{u=1}[Q_{384}](\theta)-P(0,\theta)|\le .00135
 \quad\hbox{for every }\theta.                                  \tag{5}
$$
Continuity from R413 upgrades the initially almost-everywhere root inequality.

## 3. Transfer to the true input and the actual zero

The selected root coefficient of $\cos(2\theta)$ is the exact binary64 value
`-0x1.b464340a48a96p-4`, enclosed by
$[-.106540873796386,-.106540873796385]$.
Its normalized moment after division by $a_*$ is in
$(-.046329695566061,-.046329695566059)$.
The width in (5) costs at most $2(.00135)/(\pi a_*)<.000747480536$.
The already proved full negative input estimate is
$$
 \operatorname{osc}(Q_{384}-Q_*)<1.823609\,10^{-8}.               \tag{6}
$$
On this metric the conservative R408 spherical transfer costs less than
$.000121377917$. The negative donor moment lies in
$[-.04726647973124,-.04726533032148]$. The existing outward
[scalar checker](../notes/2026-12-05-a95a6ced-positive-moment-endpoint/weak-fees.mjs),
run against the selected root bytes, gives the lower endpoint
$.000066776304139377797068550513$ for the remaining signed margin.
Thus even this conservative estimate proves
$$
 \left\langle(C_{u=1}[Q_*]-C_*)\cos(2\theta)\right\rangle
       >.0000667>0.                                             \tag{7}
$$
The stronger R414 transfer $232\operatorname{osc}(Q_{384}-Q_*)$
would give $>.0001839234473$; (7) does not require this improvement.

At $u=0$ the metric is exactly R395 and [R411](R411-a-strictly-negative-second-circular-moment-on-the-genuine-frozen-seam.md)
gives the strictly negative interval $(-.003517,-.001264)$. Continuity proved
in Section 1 and the intermediate value theorem now give an actual
$u_*\in(0,1)$ satisfying (1). Its complete mixed row was fixed before this
argument, and all bounds in (3)--(4) hold at that same parameter.

This proves the stated one-row existence result. It does not set the other
circular moments to zero, does not establish an entire joined cap, and does
not yet produce the closed family required by the topic README.
