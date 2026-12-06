# A compact signed family reaching every root scale, with its fourth-power local cost

Use physical arclength $y$ and the whole measure family of [R486](../../results/R486-a-compact-measure-family-of-genuine-positive-caps-with-ordered-active-curvature.md). For $y\le2/1024$ it has the common radius $a_0$, since the first possible old optical change is at $.002-10^{-12}$, corresponding to physical arclength above $1.14^2(.002-10^{-12})$. Its curvature is $K_0=2\sin(5.65y)/5.65$ throughout this interval. In particular $1.14<a_0<1.16$, $.55<a_0'<.58$, $1.999<K_0'\le2$ and $|K_0''|<.128$. These bounds follow by integrating $a_0''=-a_0K_0$ from the R422 initial radius and slope, using $K_0<.004$ and the resulting first-exit bounds.

## Admissible size of a local change

Let $0<r\le1/1024$. Suppose a smooth radial radius $a$ agrees through third derivative with $a_0$ at both ends of $[r,2r]$, with $a>0$, $K=-a''/a>0$ and $4K-\Delta_g K/K\le52.784$ there. Then
$$
 \|a-a_0\|_{L^\infty[r,2r]}<.81 r^4.                                  \tag{1}
$$
The hypothesis is the chosen intrinsic sufficient inequality of R367. A bound on the extrinsic shape alone does not enter this assertion. By concavity $a'$ is trapped between its two prescribed endpoint values; $a$ increases between its endpoint radii. In particular the same radius and slope bounds hold. With $u=a-a_0$ one has $|u'|\le a_0'(r)-a_0'(2r)<4.64r^2$ and $|u|<4.64r^3$.

Set $W=aK'$. Its derivative is bounded below by $a(4K^2-52.784K)>-203$ by completing the square. The common endpoint jets give $W=W_0$ at both endpoints, with $|W_0'|\le1.16(.128)+.58(2)<1.32$. Integrating from opposite endpoints gives $|W-W_0|<205r$. Then $|K'-K_0'|\le(205r+2|u|)/1.14<181r$ and $K(y)<2r+2.181r<4.2r$. Now $W'>-258r$. A second two-endpoint integration gives $|W-W_0|<(1.32+258r)r$, hence $|K'-K_0'|<1.39r$ and $|K-K_0|<1.39r^2$. The equation for the radius gives $|u''|\le1.16(1.39r^2)+4r|u|<1.62r^2$. Integrate twice from $r$, where both initial data vanish, to obtain (1).

## Signed smooth metrics up to the root

Let $B$ be the probability density of the uniform interval $[-.09,.09]$, and let $\rho$ be any smooth nonnegative unit-mass density supported in $[-.01,.01]$. Fix $\psi=B^{*5}*\rho$. It has mass one and support in $[-.46,.46]$, so its maximum is at least $1/.92$. The distributional derivative of $B$ has total variation $2/.18<12$. Keeping one undifferentiated box shows $\|\psi^{(k)}\|_\infty<6\cdot12^k$ for $0\le k\le4$.

Use $r_j=2^{-j}/1024$, $e_j=2^{-\lfloor j^2/16\rfloor}$ for $j=0,1,\ldots$. Independently of the R486 measure choose any sequence $c_j\in[-1,1]$ and set
$$
 a_{\mu,c}(y)=a_\mu(y)+10^{-6}\sum_{j\ge0} c_j e_j r_j^4\,
                 \psi((y-1.5r_j)/r_j).                                      \tag{2}
$$
Every packet is confined to the strict interior of its own interval $[r_j,2r_j]$. Every derivative of the perturbation extends to zero at $y=0$, by $e_jr_j^{4-k}\to0$ for each $k$. These bounds and disjointness give convergence in every $C^k$ norm for coordinatewise convergence in the cube. Combining with the original R486 compact family in its common chart gives compact smooth metrics. Their two parameters are injectively visible as metrics by the disjoint physical radial regions. The same uniform bounds below apply to a *single* chosen ring of arbitrary radius $r\le1/1024$ with $e=1$. This realizes a displacement of size at least $10^{-6}r^4$ there in either sign. Thus (1) has the correct power for localized smooth controls. The additional $e_j$ in the full cube pays simultaneous smooth compactness and identical infinite jets at the root.

On a modified ring the derivative bounds for $|u^{(k)}|$ are $10^{-6}(6\cdot12^k)r^{4-k}$. They imply $1.14<a<1.16$, $.55<a'<.58$, since the baseline stays within $.0013$ of $1.14981194$ and $.00001$ of $.56709423$ on this collar. Write $b=a'/a$ and $A=a^2K$. The formulas
$$
 K=-a''/a,\qquad K'=-a'''/a-bK,\qquad \Delta_g K=-a''''/a-bK'+K^2
$$
give $|\delta K|<.00087r^2$, $|\delta K'|<.011r$, $|\delta \Delta K|<.111$, $|\delta b|<.000073r^3$ and $|\delta A|<.0012r^2$. Here the baseline $|a_0'''/a_0|<2.01$, $|a_0''''/a_0|<2.2$ follow from $K_0''=-5.65^2K_0$. Since $K_0(y)>1.999r$ and $\Delta K_0>-.128+.55(1.999)/1.16$, the new $K$ is positive and $\Delta K>.70$. Thus $4K-\Delta K/K<.017$ on the entire modified part. Outside it the previous R486 bound $52.783402$ is preserved. The physical meridian length, outer region and regular pole are identical for each fixed original measure.

## Actual frozen boundary disks and prices

For R486's upper physical R399 barrier write $p,\tau$ for the old trajectory and put tildes on the new one. Both start at $.20,0$. Compare until $E=|\widetilde p-p|+2|\widetilde\tau-\tau|$ first reaches $.005$. The old clock is bounded by $.390586725$, so the two clocks stay below $.396$ and both pressures increase from $.20$. At fixed $p,\tau$, the absolute change of the $p'$ coefficient on the ring is bounded by
$$
 7.1|\delta(a^{-2})|+2.55(|\delta A|+.057|\delta(a^{-2})|)
     +.31|\delta b|;
$$
the change of $\tau'$ costs at most $5|\delta(a^{-2})|$. Here $|\delta(a^{-2})|<12\cdot10^{-6}r^4$. For example, the $.31$ follows from $(A+.237^2 a^{-2})/p<.31$ on the changed collar. The sum of the first forcing and twice the second is $<.0033r^2$. It vanishes off the modified rings. The derivative of $p'$ in $p$ is nonpositive, its derivative in $\tau$ is less than $100$ since $1-2.14(.396)>.152$, and $|\partial_p\tau'|\le25$. Thus in the upper Dini derivative,
$$
 E'\le50E+.0033 r_0^2 {\bf1}_{y<2r_0}.
$$
Through the original physical cut $Y\le.21$ this gives $E<37000(.0033)2r_0^3<.00000024$, closing the bootstrap. The old R486 bound $A<13$ on this upper-barrier interval follows from $a>1.14$ and $z\le.21/1.14^2<.184$ in the original metric, where $\kappa<12.47$ and $A=\kappa/a^2$. In the upper gain the cost from $1/p$ is bounded by $13(.21)25E$. The remaining perturbations in both gains are confined to $y<2r_0$: there $|\delta A|<.0012r_0^2$, the rotational factor $1/\sqrt{1-v^2}<1.24$ has derivative less than $1.2$ for $|v|<.58$, and $|\delta v|<.000072r_0^3$. Together they cost less than $2\cdot10^{-11}$. Each total gain decreases by less than $.000020$. They still exceed $.27458$ and $.35934$, both greater than the true complete primitive oscillation $.217$.

The R399 barriers and R367 strict interior bound now give actual disks for $Q_*$ with the original full trace bound $7.27$. The small-cut comparison is uniform because the root jets, limiting pressure barriers and gain inequalities are uniform on the compact smooth metric family. R413 uses uniform smooth collar coefficients and the same linear simple-root scale $K\asymp y$, boundary mixed and circular data bounds, and inward shape bound. Its estimates and uniqueness therefore give compactness of the genuine circular image in $C^0$. The metrics in (2) can differ from their bases on every neighborhood of the root while preserving all its jets. The separated-support stress proof for a single ring still applies at that ring; its constants do not give bounds uniform as $r_j\to0$. No lower bound on the actual circular gain from these near-root coefficients is asserted.

The [scalar checks](root-scales.mjs) and [integer receipt](root-scales.json) verify the common constants; the independent R486 bulk certificate is reused away from these disjoint rings.
