# R3090. Two uncut refinements on the full B clock

**Proved on B.** There are three motions with the R3038 spaces and two successive strict decreases both on the entire original clock and on each *complete* refined interval. No part of either closed interval is used up in making the connections. In ppb the actual maxima over all labels and directions satisfy

Time | First | Middle | Fine
---|---:|---:|---:
$[1/3,3/8]$ | $(467.69,787)$ | $(37.9289,81)$ | $(.52842466,9.86)$
$[5/8,2/3]$ | $(566.448,931)$ | $(321.785,520)$ | $<.60577$
$[0,1]$ | $(566.448,931)$ | $(321.785,520)$ | $<36.7$

In particular the last **whole-time** upper bound beats even the middle early-interval lower bound. The initial metric and both endpoint maps, the R2862 five meshes, the R3006 displacement bounds, embedding and continuity into spatial $C^2$ are common. We also reduce thickness at the four new connections to curvature tests on the inserted arcs themselves.

Use $Y_8$ first. In the two windows take the middle and fine arcs of R2838, changing the late fine arc to R2959 with the true rational background. This gives the first two rows. Outside the windows use $Y=Y_R$ of R3006 with the following exceptions. At each exterior end $e$ put $V$ equal to the inserted arc, $P$ equal to R2151, and set
$$
 L=P(t)+V(e)-P(e),\quad s=(1-10^6|t-e|)_+(1-10^{11}m)_+,\qquad U=(1-s)Y(t)+sL.
$$
Use R3046's $m$ for $P,Y$ and its dilation **only** at the two late fine connections. These strips are disjoint. R2694 and R2742 allow the frozen endpoint displacements as well as the originals. This proves the geometric claims apart from reach.

**Variance at the early entrance.** At $1/3$ subtract the $Y$ endpoint displacement from the two new ones as in R3038. Call the difference $D$. The R3010 test of $g_B-M\,dD^TdD$ passes on both charts, in order

Grid | Shoulder cells | $M$ | Disk cells | $M$
---|---:|---:|---:|---:
Middle | 658 | $3\cdot10^8$ | 418 | $15\cdot10^{10}$
Fine | 848 | $10^9$ | 560 | $15\cdot10^{10}$

At any active exterior time $m\le(1-s)10^{-11}$. On a unit B direction each tangent therefore changes by at most $10^{-11}(1-s)/.22477$ from its end value by R2159 and R2506. The price of $L$ is below that of the appropriate window upper bound $A$ plus $.09(1-s)$ ppb. For the variance $10^9\|dL-dY\|_{g_B}^2$ we may take $B=3.34,1.01$ respectively at $1/3$. At $3/8$ use $B=5.1$ for both by R3038's $.000016$ and the same coercivity. Thus
$$
 E(U)\le 16.2(1-s)+As+(B+.09)s(1-s).
$$
The early fine joins cost less than $16.2$ since $5.19<16.2-9.86$. Both early middle joins cost less than $81$. For late middle use $B=390$ by R3038, still giving less than $520$. The late fine case is R3046. Together with R2874 this proves the last row.

**Tube reduction.** Assume both signs hold on an inserted interval with $k=3.02378$, in particular at its two ends. At each such end use the straight segment between $Y(e)$ and $V(e)$. For its old endpoint the signed margins are above $.0000285$ early and $.00043$ late by R2826 and R2850. Their R2778 tests bound the Hessian by 301 before disk conversion, including R2826's perturbation. With disk factor at most $(17/16)^2$ and the following difference bounds, use $400$ along the segments. From R3038's run 48997223811, parts 0 through 7, take the following common bounds $p,q$ on first and second jet differences by combining the two first columns in quadrature and adding the two Hessian bounds.

$e$ | $p$ | $q$ | $r$ | Upper loss coefficient
---|---:|---:|---:|---:
$1/3$ | .000138 | .0055 | .000058 | .0000025
$3/8$ | .000016 | .0012 | .000080 | .0000041
$5/8,2/3$ | .000105 | .0041 | .000525 | .00017

Here $r$ bounds the difference tangent in the segment metric. At $1/3$ use the table for $M$ and the segment lower bound $.999999g_B$ by the same variance identity. Elsewhere use $p/.20$ by the old singular bounds and $p$. The last column bounds $kp^2+rq+600r^2$ from R3010. Its product with $s(1-s)$ is paid by the old margin times $1-s$. The actual jets are within $10^{-11}$ of this segment, so R3046's $6\cdot10^{-8}$ loss and increase to $3.02388$ suffice. Thus each such interval carries reach $>.3307$ through both joins. This already applies to the late fine arc. Full curvature of the other inserted arcs and of the first motion on pieces 8 and 13 still needs checking.

[Run 49046533772 source](https://github.com/Rogerhu12/math-research-public/commit/9ba68dbbc703b5ffa47438ff1295a4d5689e8f36) parts 0–3 for the entrance. Report SHA-256 in order

```
294c4f7ad45d5e6d4aed3979ab3b0e3655cc3fa1110be1a23b724d39c095f3a2
137e5fd29b5ff2b1d5dbf964d5c8e605f7d0b047393a36265e87eede7d8391e6
9c2efeddedcc3770b70c08c819391b526af3f6d177b459ddb351327a6a73ec86
c9cc54b92f4096855f151a1ece8cb890b3f5f9ec0e826e31a3828fde30572007
```
