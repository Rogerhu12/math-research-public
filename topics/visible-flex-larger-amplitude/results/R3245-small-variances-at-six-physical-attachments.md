# R3245. Small chord variances for the two reverse positions and the long arc

**Proved.** In R3241 the four scaled chords of R3237 may all use center $1.5$ in place of $16$, reducing their joint upper bound to $7.013$ ppb. The previous $8.572$ ppb full estimate, reach, all twenty-six prescribed positive positions with their accurate intervals, R3241's long accurate interval, and the two R3082 amplitude bounds remain valid for this change on the R3358 exterior.

I also give a conditional estimate for replacing the exterior. On all six connections considered here, a new exterior satisfying the hypotheses below with endpoint price $2.217$ ppb would give chord price below $2.315$ ppb. The two connections of the long arc would already have price below $2.217$ ppb. This statement leaves the verification of the new exterior and the other connections separate.

## Relative variance on both charts

Write $g'$ for the fixed R2698 metric and
$$
 Q(D)=10^9\sup_{\xi\ne0}\frac{|dD(\xi)|^2}{g'(\xi,\xi)}.
$$
The supremum includes every label. Use the four exterior times $f=s_j\pm2^{-21}$ of R3237. Let $U$ be the actual R3358 position at $f$ and $Y=Y_R(f)$ the prior rational position. The following are strict upper bounds.

$j$ | Sign of $f-s_j$ | $Q(X_j-U)$ | $Q(X_j-Y)$ | $Q(U-Y)$
---|---|---:|---:|---:
1 | $-$ | $.625$ | $.625$ | $.010$
1 | $+$ | $.625$ | $.625$ | $.010$
2 | $-$ | $2.875$ | $3.000$ | $.010$
2 | $+$ | $3.000$ | $3.125$ | $.010$

These are the shoulder bounds. On the disk every entry is below $.010$. Use the same displacement arrays and exact rational clocks as R3237. Separate the last two contributions of the R3358 displacement, namely $W,D$, after evaluating their exact position coefficients. This gives all three differences using the same charts and labels. In particular the fixed cosine array for piece 13 retains the R3237 hash.

For a threshold $r$ in thousandths of a ppb set $m=\lceil10^{12}/r\rceil$ and test $g'-m(dD)^T dD>0$. At each cell use the R2698 spatial coefficient bounds, exact integer products and the $2\cdot10^{-5}$ reserve. Retain a passing threshold or increase it by testing a finite ordered list. Each cell's own passing bound implies the column maximum by positivity of $(dD)^TdD$. No inference about the true size of the supremum is made from a failed test. On 1378 shoulder and 909 disk cells the final certified margins exceed $.00000398$ and $.5758$ respectively.

[Verifier](https://github.com/Rogerhu12/math-research-public/commit/7d0c975961085515cdd9ce566b2015f46cd3944b), [run 49121452814](https://github.com/Rogerhu12/math-research-public/actions/runs/49121452814). SHA-256 of the two reports for each $j$, shoulder then disk

    8d76aa406e155e03cc76a48845802012f5bc6c5cf9171015084847939ac812f4
    528ce499dbbcca436ed0ae0493fc2cca18aa9e9e64508d09783cabc14c5b4b8e
    8aa0b57a7ff47f6c9593f01a4f50001a517d3d3fc38742f3a97f7231828466a7
    6b1f36a420e1069689bb5ee34b5add3d7520e41f4d2e1a261be8343d3496acbe

## Price after scaling

Use a straight chord from $L$ to $F$ with fraction $v$ toward $F$, divided by $\sqrt{1-10^{-9}c v(1-v)}$. If $Q(F-L)\le 2c$ and the endpoint prices are below $E,.01$ in ppb, R3237 gives the strict upper bound
$$
 \frac{(1-v)E+.01v+c v(1-v)}{1-10^{-9}c v(1-v)}.
$$
This is at most $E$ if $E-.01\ge c(1+10^{-9}E)$. Apply this with $L=U$, $F=X_j$, $E=7.013$ and $c=1.5$. All unscaled images are the ones verified in R3237. The reduced dilation preserves their reach and its derivative costs less than the R3237 allowance, so the same marked speeds remain strictly positive in the direction of decrease. The bounds near the two centers only improve.

## Six connections for another exterior

At all six exterior times suppose the replacement $L$ satisfies
$$
 \|d(L-Y)\|\le .00000582,\qquad \|\nabla^2(L-Y)\|\le .004154
$$
in the regular frames of R3314. Suppose $L$ passes both signed curvature tests at $3.02378$, has ordinary Hessian below $400$, and satisfies the R3237 comparison bounds to $P(f)$ of $.000398$ in position and $.00800,.00835$ on the two chart differentials. Assume price below $E=2.217$ ppb against $g'$. All these are hypotheses on the actual positions at the indicated exterior times.

At $s_1,s_2$ take $F=X_j$. By the triangle inequality for $\sqrt Q$ and R3314's reference stretch,
$$
 Q(F-L)<\left(\sqrt{3.125}+\sqrt{10^9}\,\frac{.00000582}{.22476}\right)^2<6.70.
$$
Use $c=3.35$. Completing the square gives a price below
$$
 \frac{2.217+(3.35-2.207)^2/(4\cdot3.35)}{1-3.35\cdot10^{-9}/4}<2.315.
$$
R3237's center reserves still suffice since the additional price over the actual center price is at most $6(1-v)$ ppb. The same exact maps and accurate intervals persist. No marked speed assumption on these new chords is needed.

For the long arc use the left exterior time of R3225 with $F=Q_{18}$, and the right exterior time of R3241 with $F=H$. Keep the initial unscaled fraction at the right intact. The regular first and second differences from $Y$ are below $.000008087,.004865$ by the two tables and contraction. Thus
$$
 Q(F-L)<10^9\left(\frac{.000008087+.00000582}{.22476}\right)^2<3.83.
$$
Use $c=1.92$, giving no extra cost over $E$. This leaves the R3241 marked decrease intact.

## Thickness on these six chords

For the four reverse connections the R3237, R3314 and assumed bounds give ordinary first and second differences below
$$
 p=.000179,\qquad q=.0108
$$
since $.00016808+.00000440+.00000582<p$ and $.006304+.00031+.004154<q$. The two long-arc connections fit these bounds as well. For the relative differential difference in the metric of the unscaled chord use the variance test directly. A unit $g'$ tangent has chord length at least $\sqrt{1-2.217\cdot10^{-9}}-\sqrt{6.70\cdot10^{-9}}$, so the relative bound is
$$
 r=\frac{\sqrt{6.70\cdot10^{-9}}}{\sqrt{1-2.217\cdot10^{-9}}-\sqrt{6.70\cdot10^{-9}}}<.000083 .
$$
The regular stretch therefore stays above $.198$. Both endpoints pass the signed tests by hypothesis and the cited full-position verifications. The Hessian bound $401$ follows from that of $L$ and $q$. R3314's signed loss with $k=3.02378$ is at most
$$
 (2kp^2+2rq+3\cdot401r^2)/8+3\cdot10^{-8}<.0000014<.00010(.198)^2 .
$$
The unscaled chords satisfy the comparison bounds of R3237 by convexity between the two positions at each fixed $f$, using R3225 and R3241 with R2798 for the long-arc endpoints. Thus the same support slack and reach above $.3307$ hold, and the final dilation preserves the reach. The replacement chords meet their full endpoint maps without changing labels. These estimates address the six interfaces and do not assert a new whole-time certificate.
