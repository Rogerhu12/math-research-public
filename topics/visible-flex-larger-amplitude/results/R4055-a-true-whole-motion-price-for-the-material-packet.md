# R4055. A true whole-motion price with the material packet

Keep the three-level convention of R3576, changing only arc 36 of the third motion. Use the packet of R4047 on that arc and the realization below. On this arc the actual price for the fixed R3524 initial metric is below 281.2 ppb, and over the entire material sphere and time interval the price remains below $311$ ppb. Using also R3728 reduces the arc bound to $111$ ppb. Thus this is an alternative third motion on the same initial surface and reference metric. No strict decrease from the unmodified third motion is claimed.

### Packet price in the B metric

On the shoulder use a unit $g_B$ direction $w$. Let $s$ be a pointwise lower bound on the smallest singular value of the B differential $T$. Let $b,c$ bound $|dh[w]|$ and $|T DV[w]|$ respectively. Then
$$
 10^9\left(b^2+2.00001 c+\frac{16(1.764\cdot10^{-10})}s\right)
 <91.785 .
$$

Here is [the check](https://github.com/Rogerhu12/math-research-public/actions/runs/49225181087). At the center of every fast spline rectangle use $T_c$, the B differential from R3719's time zero rows. Shift its radius by $2^{-28}X/2560$ to resolve ties. With $\ell$ the half diagonal and $e=6\ell+10^{-6}$ use $|T-T_c|\le e$ by the initial derivative bound and the computation below. Use $s=\max(.22,\sigma_{\min}(T_c)-e)$ and $t=\sigma_{\max}(T_c)+e$. Put $E,F,G$ for the three Gram entries of $T_c$. For $p=d\varphi$ with absolute coordinate bounds $a_1,a_2$ use
$$
 |p[w]|\le
 (1+e/.22)\sqrt{\frac{G a_1^2+2|F|a_1a_2+E a_2^2}{EG-F^2}},
$$
since $|T_c w|\le 1+e/.22$. Also allow the R4047 bound for $|p|$ divided by $s$.

For each harmonic, with $F_1,D_1$ bounding amplitude and amplitude differential after the cutoff as in R4047, charge $D_1/s+j n F_1 |p[w]|$. Add the slow contributions $.00000007264/s,3.134\cdot10^{-9}/s$ from R4047, and multiply the total for $V$ by $t$. This gives $b,c$. Use the first number $91.784102$ rounded up from MATERIAL_BUDGET, since the rectangles cover the entire shoulder. Its second number additionally takes a redundant independent bound using only the slow fields.

The B evaluation uses the exact native cell, the static spline layers at the shifted radius, and spectral rows zero and 17 of the concatenated array (counting from zero). Use R4043's coefficient conversion. For local powers, Chebyshev evaluation and angular factors use ball evaluation followed by machine conversion as in R3530. The angular grid has 896 quarter intervals. The static terms are evaluated at the constant power coefficient and the native powers use the same shifted radius. The spectral and native coefficient masses per entry are respectively below $1$ and $120$ and static mass below one. Thus fewer than $10^5$ roundings per term cost less than $10^{-7}$ in matrix norm including the angular summation. The remaining surplus in $e$ covers radius displacement and computed Gram arithmetic. With sampled determinant above $.0015$ take an additional $10^{-7}$ relative enlargement in the positive bound for $b,c$ to absorb inverse and singular value rounding. The displayed price includes this enlargement.

### From the packet to the fixed reference

Use R3576's bound $(.444445+168.5+2.2)/(1-2.2\cdot10^{-9})<171.15$ ppb for $Y$ in $g_*$, where $g_*$ is the metric of the R3524 initial position. By R3580, $|dY[w]|<1+10^{-7}$, with this same operator bound on $g_B$-unit vectors. In the proxy $U=dY+Ndh+Z$ of R4051 we have
$$
 |Z[w]|\le(1+10^{-7})(c+3.0238\cdot2.955\cdot10^{-9})
       +8(1.764\cdot10^{-10})/s=:z .
$$
Use $N\perp dY$. The absolute Gram change is at most
$$
 b^2+2(1+10^{-7})z+2bz+z^2 .
$$
The first displayed price plus $18.2$ ppb pays this, using $b<.00026,z<2.3\cdot10^{-7}$ directly from R4047 and R4043. Divide by $1-2.2\cdot10^{-9}$ by R3580. Passing to the actual shifted map costs below $.000054$ ppb as in R3995.

### Realization with the measured Lipschitz bound

Here the signed test of R4051 can even use $.0021 I$ in place of $.0122 I$. Write $F=Y\circ(I-V)+hN$. On the reflected cylinder $Y$ has stretch above $.219$ by R4043 and its proof. In particular $N$ is $C^{1,1}$. By differentiating $N\cdot dY=0$ twice and $N\cdot N=1$ twice, its almost everywhere second derivative satisfies
$$
 |D^2N|\le (10^4+2\cdot10\cdot8)/.219+100<47000 .
$$
Consequently $F$ is $C^{1,1}$ with $|D^2F|<10.5$ by
$$
 8+.00121+2.396+2\cdot10\cdot.00005626+
 47000(2.955\cdot10^{-9})<10.5 .
$$
Here the $.00121$ is the R3995 bound on the Hessian of $A_1=Y\circ(I-V)-Y$.

On this cylinder take the centered material disk mean with fixed radius $r=5\cdot10^{-13}$. Realize
$$
 P=Y+\overline{(F-Y)} .
$$
In particular every clock with zero correction is preserved exactly, as is every label with an entire zero disk. The averaged correction vanishes past $|x|=.988X+r$, so the R3995 cutoff is identically one on its support and the caps are unchanged. The average respects all the mirror parities. Its Hessian is the average of the weak Hessian by differentiation in distributions. The resulting motion is continuous in spatial $C^2$ by boundary integration of $d(F-Y)$, jointly continuous in labels and time. Relative to averaging the whole map the changes in differential and Hessian are bounded by $5000r^2,10^4r$ respectively, using disk symmetry and R4043.

For every sampled point the final normal differs from $N$ there by less than $\eta=.000258$. Indeed the differential differs from the sampled $dY$ by at most
$$
 16r +8|V|+3|DV|+|dh|+10|h|+5000r^2<.0000564
$$
by R4047, so apply the sine bound with stretch $.219$. In every unit material direction the change from $\mathrm{II}_Y+D^2h$ to projection of the sampled Hessian onto this final normal costs at most
$$
 8\eta + .00000283 +.00121\eta
 +2.396\eta^2/2+20\eta(.00005626)
 +(100+47000\eta)(2.955\cdot10^{-9})<.00207 .
$$
The first two bounds on the shift use R3995's projected estimate on $D^2A_1$ and its full norm. The normal projection of $h D^2N$ uses $N\cdot D^2N=-dN^t dN$. Adding $10^4r$ for restoring $Y$ keeps the total below $.0021$. This proves the signed test for the realized motion by averaging both signs since the Gram perturbation below and the R3995 shift charge cost less than $10^{-12}$ in the signed test.

The differential covariance is bounded by $(10.5r)^2$ about the central value. For $g_*$ its differential has Lipschitz constant at most $60128$ by $2(8^2+3\cdot10^4)$ and R4043. Thus in the R3887 price calculation the realization costs below $10^{-9}$ ppb by
$$
 \frac{10^9}{.04}\left[10.5^2+30064(1.000001)+6.1\cdot5000\right]r^2.
$$
Both correction fields vanish at the ends and off the arc. Thus the initial map, its metric and every join are unchanged. Use R3532's geometry with the additional displacement below $1.52\cdot10^{-7}$ and differential change below $.0000571$ by R3995. Its reach comparison still gives $>.330694$, and its diameter and amplitude comparisons are unchanged because both endpoints are unchanged. Outside the arc use R3576. For the sharper arc estimate replace $171.15$ above by $.9711$ by R3728 on the exact pressure carrier. Then
$$
 .9711+(91.785+18.2)/(1-2.2\cdot10^{-9})+.000054+10^{-9}<111.
$$

SHA-256 of the material estimate report

    437550b23b8984df8a0c73b58315a55c2791c808895e968d1499f317a4ae71ff
