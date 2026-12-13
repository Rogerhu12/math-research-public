# R3038. Two strict space and time refinements of the true whole-movie maximum on B

On the original B input there are three motions $F_1,F_2,F_3$ with the **whole** time interval $[0,1]$, the same metric, initial and final positions and five R2862 meshes. Each moves through embeddings continuously into spatial $C^2$, with $D_0<3.306938,\delta_{\rm mat}>.66289,\delta_E>.06459$. For the true whole-time whole-sphere relative spectral peak $E$ in ppb,
$$
 931>E(F_1)>566.448>520>E(F_2)>321.785>72>E(F_3)>.78190 .
$$
The last two transitions refine the actual radial and angular position spaces and time sampling adaptively in the two peak regions. They use a common rational continuation outside. There is no assertion here that the untouched parts of the 38- or 62-clock secant schemes have these prices.

**Construction.** Take $F_1=Y_8$ from R2874. Write $Y=Y_R$ there. For $j=2,3$ use $Y$ off
$$J=[1/3,3/8]\cup[5/8,2/3]$$
and in $J$ put $F_j=(1-s)Y+sV_j$ where $V_j$ is the corresponding degree-eight path of R2838. The spatial counts in these regions increase from $(164,107,62)$ through $(244,142,69)$ to $(434,284,83)$. The two original peak pieces $[1/3,5/12],[.622,2/3]$ are resolved on the smaller intervals of $J$ and then divided again at $17/48,31/48$. Use the stored binary64 values. For the nearer end $e$ of each component put
$$
 s=1-(1-10^6|t-e|)_+(1-10^{11}m(t,e))_+,
$$
where $m$ is the largest change from time $e$ to $t$ of either map's first or second spatial jets in the unscaled regular frames, in supremum Euclidean array norm. The rule is continuous, including where the nearer end changes, with $s=0$ at the ends. Apply the convex allowances in R2742, R2774 and R2794 for the embedding and focal reduction. The quarter clocks lie outside $J$. Both new motions have reach $>.3307$ on its complement by R3006.

**The four joins.** At each $e$ subtract the complete displacement of $Y$ from the corresponding R2606 endpoint displacement. The background cancels. At $3/8,5/8$ this requires the actual degree-sixteen rational weights from R2682, including their denominator, the two displacement endpoints and the constituent spline fields of the three B layers. At $1/3,2/3$ only the two grid increments remain. Use R2818 on the common radial partitions. Table entries give cell counts on shoulder and disk, then bounds on the Euclidean norm of the radial and angular columns combined on each chart in millionths.

$e$|Second counts|Second bounds|Third counts|Third bounds
---|---|---|---|---
$1/3$|244,163|138,2|434,300|81,2
$3/8$|694,452|16,1|884,591|16,2
$5/8$|694,452|101,2|884,591|105,2
$2/3$|244,163|7,1|434,300|8,1

For instance the two shoulder columns at $5/8$ in the last case are below $17.661,102.465$. Where $s<1$ add $2\cdot10^{-11}$ in absolute units. Divide by $.22777-.003$ or $.86250-.0082$ by R2159 and R2506. On a unit B direction $v$ this gives
$$
 10^9|(dV_j-dY)v|^2 < 390,\ 221
$$
respectively. For the last number use the sharper combined bound $104.1$ from the two displayed columns at $5/8$, the other three rows already being smaller.

**Continuous prices.** The R2742 squared speed identity, R2874 and R2838 now bound the two full peaks from above by
$$
 \max_{0\le s\le1}\big(16.2(1-s)+520s+390s(1-s)\big)=520,
 \qquad 16.2+221/4<72.
$$
The first bound is strict because both component bounds are strict on compact sets. At $.6424354166666666$ and $.6378843750000001$ the second and third motions have $s=1$ so the R2750 and R2758 witnesses persist unchanged. R2874 proves the first column and also supplies the three earlier strict time steps from $Y_1$ through $Y_8$. Neither the full curvature inside $J$ for both new choices nor the final tolerance follows from this comparison.

[Run 48997223811](https://github.com/Rogerhu12/math-research-public/commit/e84cbae4087e77144ba6d22bd54874a4fd20387a) parts 0–7 in row order with second then third mesh. Input hashes are pinned in the program. Report SHA-256

```
9087775e1453826f7ba9cbf7c0603ed0eb00b08dcd4e7d9d62531443a4238322
c82d632779924ffba7c54146bd0cf02250d13b8acc7e47fdf78fe1e03fda9658
638818ce6670786a6f84ad9c6cac579fb711aa12b0b0fba6787093478d1a5c7e
32eb3e9c04116d1bde0da6ecce87984d575c76d54f02b95913b59aa95bf77c41
76ecabefc671281b9eb1ffef015693ff4ac086d95f3e53fe88138c65f32862e7
bdea041d0e59931aff984db1d133495f5debb59b81f8cc7bbf95b422e76a9a3f
40f3db5bbd126b135452c5823d1f36321425fef849f150966f3d5ae387f18715
eca905f568e8db6b23ee74ca2ce69ed96924fc4387e5785ec5562cf882759de7
```
