# R3995. Carrying a material correction without shifting the common phase

Use the hypotheses of R3951 with its second parameter choice, in particular $r=1.5\cdot10^{-9}$. Here is a replacement of the Cartesian field and the two tests. It lets the common reference wave stay on the original labels while the moving carrier has a material displacement. No derivative of the oscillating reference Gram is needed.

On the material chart assume $\operatorname{Lip}D^2Y\le10^4$. Use a $C^2$ vector field $V$ with $V_0=0$, keeping each segment $[x,x-V(x)]$ inside the chart, and assume
$$
 |V|\le2.5\cdot10^{-10},\qquad |DV|\le2\cdot10^{-8},\qquad |D^2V|\le.0004 .
$$
Use a further Cartesian field $B$ with
$$
 |dB|\le10^{-6},\qquad |D^2B|\le.008,\qquad |D^2B|+|D^2h|\le10.998 .
$$
Keep the R3951 support and time continuity conditions for all fields. Write
$$
 F=Y\circ(I-V)+B+hN,\qquad
 U=dY-dY\,DV-D^2Y[V,\cdot]+dB+N\,dh+h\,dN,\qquad G=U^tU.
$$
In particular $G_0=g_{F_0}$ even with a nonzero initial wave. For $0<k\le3.024$ test
$$
 (1-\epsilon)G_0\le G_t\le(1+\epsilon)G_0,\qquad
 kG\pm(\mathrm{II}_Y+N\cdot D^2 B+D^2h)\ge .0122 I ,
 \qquad 0\le\epsilon\le .999\cdot10^{-9}.
$$
Then R3951 gives a spatially $C^2$ realization with price below $\epsilon+.000354\cdot10^{-9}$ and absolute principal curvatures below $k$ on the chart. Global geometry and coverage remain separate.

Indeed put $A_1=Y\circ(I-V)-Y$. For $v,w,z$ the displayed bounds on the three orders of $V$,
$$
 |dA_1|\le8v+3w,\qquad
 |D^2 A_1|\le10^4v+8(2w+w^2)+3z<.00121
$$
by the chain rule. Thus $A=A_1+B$ meets the field bounds. Taylor expansion of $dY(x-V)$ in the first term of $dF$, with the elementary Lipschitz bound in the product with $DV$, gives
$$
 |dF-U|\le5000v^2+8vw\le3.525\cdot10^{-16}.
$$
Both differential norms are below $3.0001$, so $|g_F-G|<2.12\cdot10^{-15}$. Since $G_0\ge.04 I$ this costs less than $.000054$ ppb, and the signed margin is still above $.0109 I$ after also paying the $D^2A_1$ bound. Apply R3951 at the increased price. In particular only the unshifted $Y$ jets are used in the pointwise tests.

For a finite common phase $\theta=n\varphi$, take $V,h,B$ as real fields given by complex Fourier coefficients of orders $-2,\ldots,2$ in $\theta$. A coefficient $a_j$ differentiates as $da_j+ij a_j\,d\theta$, with the same rule applied again for second derivatives. Use these derivatives in $U$. Then the coefficients of $G$ are exactly
$$
 G_j=\sum_{\ell+m=j}U_\ell^t U_m,\qquad |j|\le4,
$$
where transpose has no conjugation. Thus the two tests on $G$ use only nine coefficients, independently of $n$. This last statement concerns the test matrix, not the exact shifted Gram. For disjoint supports the same method accommodates different phases on different open sets, using the union of initial and moving supports to determine which phase is present at each label.

### Smaller reserves on the slow part

The carrier stretch hypothesis may here be lowered to $.205$, keeping the normal derivative bound. In the proof of R3951 the estimate $.0000571/.205<.000279$ still allows $\eta=.00028$ and $g_{P_0}\ge.04 I$.

At a fixed time put $S=\{B\ne0\}\cup\{|dh|>2\cdot10^{-7}\}$. At points farther than $2r$ from $S$ one may replace $.0122$ by $.000068$. First, in the signed test one can use
$$
 |N\cdot D^2 A_1|\le10^4v+8(2w+w^2)+8vz<.00000283 ,
$$
since $dY(x)D^2V$ is tangent. Keep the original absolute bound in the field hypotheses. Next, every averaging disk containing such a point lies away from $S$ and has $B$ and its derivatives zero. At its center $dP$ is within
$$
 16r+8v+3w+2\cdot10^{-7}+10\|h\|_\infty+400r^2<3.23\cdot10^{-7}
$$
of every sampled $dY$. Thus $\eta=1.6\cdot10^{-6}$ suffices for this disk. The curvature loss of R3951 is at most
$$
 \eta(8.01055+40\|h\|_\infty/(\pi r))+11\eta^2/2+1600r+80000r^2+10^{-13}<.0000642.
$$
The reserve pays this, the projected $D^2 A_1$ bound and the Gram perturbation. Disks without such a sample use the original argument.

### B tube and amplitude

For the full uncut B family suppose the carrier satisfies R3179's tube relative to R2151, with bounds $.00088,.0096,.0343$ for position, shoulder differential and regular disk differential. Assume that $Y_0,Y_1$ differ pointwise by less than $8\cdot10^{-7}$ from R3523's uncut $W_4(0)=B_{\rm initial}$ and $W_4(1)$, respectively, in the same ambient frame with identical material labels. Write $X$ for the fixed positive material half-width of the shoulder, the last $x$ knot of the original body grid. It is independent of time. On the reflected shoulder cylinder assume the corrections vanish for $|x|>.988X$ and $B=0$ already for $|x|>.142$, with $X\ge3.2$. They must be spatially $C^2$ across all mirrors. Use the local hypotheses only where the averaging construction requires them. Keep the unchanged remainder at the required price and curvature, and take $k\le3.02388$.

Use one common time-independent cutoff, equal to one up to $|x|=.988X+.001$, then use $1-10s^3+15s^4-6s^5$ across a width $.03$ in normalized distance $s$, and zero beyond. The derivatives are bounded by $62.5,6500$. The Cartesian bound $|B|\le.142\cdot10^{-6}$ follows along the radial line to the edge of its support. The realized position differs from the carrier by less than $1.52\cdot10^{-7}$, using $3|V|+|B|+|h|+3r$. The shoulder differential changes by less than $.0000571$. Thus R3179's straight homotopy from R2151 has tangent rank, with sine bound $\max(.0096571/.22777,.0343/.8625)$ and oriented normal difference below $.0425$. The surplus
$$
 .11476-.000881-(1.987947+2\cdot.3308)\,.0425>0
$$
gives embedding by R2155 and reach at least $\min(.3308,1/3.02388)>.330694$. Each end frame changes by less than $10^{-6}$ relative to R3523. The old initial diameter is below $3.306938$, the difference of waist half-chords along the first axis exceeds $.664999$ and the final chord from shoulder knot 299 at $\pi/2$ to its opposite exceeds $3.573144$. Hence $D_0<3.30694$ and $\delta_{\rm mat}>.664997$ by using the same waist labels. The new final chord exceeds $3.573142$, so $\delta_E>(3.573142-3.30694)/2=.133101$.
