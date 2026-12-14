# R3871. Realizing rapid normal waves with two carrier derivatives

On a planar material chart let $Y$ be a $C^2$ immersion, $N$ its unit normal. Try
$$
 F=Y+A+hN
$$
with $C^2$ Cartesian $A$ and scalar $h$ supported in the chart. Use operator norms. Assume
$$
 s_{\min}(dY)\ge.21,\quad |dY|\le3,\quad |D^2Y|\le8,\quad |dN|\le10,
$$
$$
 |dA|\le2\cdot10^{-6},\quad |h|\le3\cdot10^{-9},\quad |dh|\le5\cdot10^{-5},\quad
 |D^2A|+|D^2h|\le11 .
$$
Let $G\ge.04I$ have $10^4$-Lipschitz differential. A material pullback may be used for $G$. Test the full $C^1$ Gram $g_F$ against $G$ at any price up to one ppb and require
$$
 k g_F\pm(\mathrm{II}_Y+N\cdot D^2A+D^2h)\ge .0152 I,\qquad 0<k\le3.024 .
$$
Assume a cutoff with the support and derivative bounds below is available. Then a $C^2$ realization costs less than $.00025$ ppb extra and has absolute principal curvatures below $k$. This local test requires the usual separate global support and amplitude checks.

Average over a disk of radius $r=10^{-9}$, denoting averages by bars. Use
$P=F+\theta(\bar F-F)$,
where $0\le\theta\le1$ is $C^2$, compactly supported at distance $>r$ from the boundary, one throughout the closed $2r$-neighborhood of the supports and $|d\theta|,|D^2\theta|\le100,20000$. Disk averaging sends continuous functions to $C^1$ by boundary integration. Let $Y,A,h,\theta$ depend continuously on time in spatial $C^2$. Keep $A,h$ zero near the prescribed clocks including time zero. Turn $\theta$ on and off continuously in those neighborhoods, where every active disk sees $F=Y$. This keeps the original common initial metric on all levels. Displacement from $F$ is below $10^{-16}$ by the variation estimate below.

At each center use the average with weight $\theta$ and an atom with remaining weight at the center. Write $U=dF-hdN$, so $|DU|<20$. Thus $dF$ differs from the center $U$ by at most $5\cdot10^{-8}$, making the gradient covariance cost at most $2.5\cdot10^{-15}$. The averaged reference differs from $G$ by at most $5\cdot10^{-15}$ by symmetry. The cutoff derivative adds at most $100(8r^2/2)$ to the averaged gradient since $F=Y$ there. Hence the extra Gram price in ppb is below
$$
 10^9[2.5+5(1+10^{-9})+6.1(.4)]10^{-15}/.04<.00025.
$$

The final differential differs from each sampled $dY$ by at most $.0000521$ by variation of $dY$. Thus the consistently chosen final unit normal differs from each sampled $N$ by less than $.00026$ by the sine bound. For any unit direction, project the average of $DU$ onto this normal. Replacing it by the sampled normals gives exactly the tested second form. For the derivative of the disk average of $hdN$, use the boundary formula. Specifically for unit $v$ the derivative along $v$ of $\overline{h\,dN(v)}$ is
$$
 (\pi r)^{-1}\int_{S^1}(v\cdot w)(h\,dN(v))(x+rw)\,dw
$$
by distributional integration by parts. Each unweighted vector is tangent at its sample and $\int |v\cdot w|\,dw=4$. Thus the two projection costs together are below
$$
 .00026(20+30\cdot4/\pi).
$$
There is no $hdN$ at an active atom. Cutoff terms cost at most $200(8r)+20000(4r^2)$ and the Gram change from averaging Grams below $10^{-13}$ after multiplication by $k$. Their sum with the projection costs is below $.0152$ as needed.

On the B shoulder R3494 bounds $|g_B|,|Dg_B|,\operatorname{Lip}Dg_B$ by $6.25,27,5060$ from $2.5,5.4,1000$ using continuity across cells. For $G=T^*g_B$ with material diffeomorphism $T$ suppose $|DT-I|\le.01$, $|D^2T|\le v=.01$, $\operatorname{Lip}D^2T\le w=1$. Put $u=1.01$. By the product rule
$$
 \operatorname{Lip}DG\le5060u^4+135vu^2+12.5(wu+v^2)<10^4.
$$
The minimum stretch exceeds $.22(.99)$ by R3522. Compose $P$ with $T^{-1}$ to recover the same bound against $g_B$, taking $T=I$ at time zero.

For $k=3.02378$ the R3179 global reduction applies before composing if $Y$ is within $.00011$ in position and $.0027$ per regular tangent of R2151, $|A|\le .0001$, and the disk is unchanged. Indeed $\sqrt{2}(.0027+.0000521)<.004$, $\max(.004/.22777,.004/.86250)<.018$ and the same support inequality gives reach $>.3307$.
