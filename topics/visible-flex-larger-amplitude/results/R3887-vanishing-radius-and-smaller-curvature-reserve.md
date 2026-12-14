# R3887. A vanishing averaging radius and a smaller curvature reserve

Use the chart, norms, immersion $Y$, field $A$, normal $N$, cutoff $\theta$, price test against $G$ and curvature test of [R3871](R3871-realizing-normal-waves-with-two-carrier-derivatives.md). The following changes may be made simultaneously.

- Allow $|h|\le3.4\cdot10^{-9}$ and $|dh|\le5.5\cdot10^{-5}$, retaining $|D^2A|+|D^2h|\le11$.
- Assume also $|D^2A|\le .01$. This includes $A=0$ with all tangential corrections on the material side.
- Require reserve $.0105I$ in the curvature test. Pay less than $.0006$ ppb extra in the price test.
- Require only $A=h=0$ at the clocks to be preserved (including the initial clock). No open intervals of inactivity are needed. Keep the spatial cutoff requirements for the maximum radius $r_*=1.5\cdot10^{-9}$.

This is a sufficient test for a full motion, conditional on checking its hypotheses on all the active charts and on doing the global geometry tests. In particular the conclusion about price concerns the actual metric, with the pullback convention of R3871 when applicable.

## Proof

Throughout take $H=3.4\cdot10^{-9}$ and
$$
 r=r_*\sqrt{\|h\|_\infty/H},
$$
with the supremum over space at that time. Use $P=F+\theta(\bar F-F)$ as in R3871 for $r>0$, and $P=Y+A$ for $r=0$. An averaging disk sees $F=Y$ wherever $\theta$ is transitioning. This construction also works on a flat cylinder, using lifts on disks and one radius for the whole cylinder.

The term $U=dY+dA+N\,dh$ is continuously differentiable in space, with $|DU|<20$. In differentiating the disk mean of $dF=U+h\,dN$ the boundary formula bounds the term due to $h\,dN$ by $40\|h\|_\infty/(\pi r)$, tending to zero at any zero of $r$. All other terms extend continuously through such a time in the required norms by uniform continuity on the compact averaging region, since $h$ and its first two spatial derivatives vanish at the limiting time. Thus the realization is continuous into $C^2$ and preserves every specified clock.

For the mixed average with a possible atom at the center, $dF$ differs from the central $U$ by at most $64\cdot10^{-9}$. Its covariance therefore costs at most $4.096\cdot10^{-15}$. The symmetric reference mean costs at most $5000r_*^2$, with metric price factor at most $1+10^{-9}$. The cutoff derivative adds at most $400r_*^2$ to the mean differential. Hence the extra relative price in ppb is bounded by
$$
 \frac{10^9}{.04}\left(4.096\cdot10^{-15}
 +[5000(1+10^{-9})+6.1\cdot400]r_*^2\right)<.0006.
$$
The differential of $P$ differs from every sampled $dY$ by less than $.0000571$, using $16r_*$ for variation of $dY$. This also bounds the deviation of the final unit normal from every sampled normal by $\eta=.00028$ by the sine bound with stretch $.21$ and consistent orientation.

Evaluate second forms in an arbitrary unit chart direction. For $D^2Y+dN\,dh$ inside $DU$ the replacement of the final normal by the sampled one costs at most $\eta(8+.00055)$. For the other two terms use $\eta|D^2A|+\eta^2|D^2h|/2$ because $N D^2h$ is exactly normal at the sample. Projecting the boundary formula term costs at most $40\eta H/(\pi r_*)$ since every $dN$ is tangent at its own sample and $\|h\|_\infty/r\le H/r_*$. As in R3871 an active atom has $h=0$. Including cutoff and Gram terms, the total cost is less than
$$
 \eta(8.01055+40H/(\pi r_*))+11\eta^2/2
 +1600r_*+80000r_*^2+10^{-13}<.0105 .
$$
This proves the claimed strict curvature bound. The application of R3179 at the end of R3871 still works, since $\sqrt2(.0027+.0000571)<.004$ and the displacement of $P$ from $F$ is below $10^{-15}$ by integrating the differential bound about the central $U$ and using symmetry.

## A larger height option

The same conclusion and the same price charge hold with
$H=3.6\cdot10^{-9}$, provided the curvature reserve is $.0109I$.
Keep every other hypothesis, use the same formula for the vanishing radius,
and replace the central differential bound by $66\cdot10^{-9}$.
The covariance is then at most $4.356\cdot10^{-15}$, so the displayed price
bound remains below $.0006$ ppb. The final differential and normal bounds
are unchanged. Substitution of this $H$ in the curvature estimate gives a
sum below $.0109$. This option covers heights between $3.4\cdot10^{-9}$
and $3.6\cdot10^{-9}$ without assuming an inactive time interval.
