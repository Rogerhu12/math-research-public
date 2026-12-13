# R3104. A polynomial clock on the original sphere and thirteen independent static tests per interval

**Proved.** There is a degree-six clock on each of the 392 intervals, with exactly the 393 positions of the R2308 step, including both endpoint maps. For this clock the full inverse-label test can be certified by **thirteen independent static problems per interval**. A static problem needs one tangent field. Each point and direction uses just two scalar curvature slopes, regardless of time resolution. No time sampling hypothesis enters. One can subdivide only intervals where this fails. The geometry of the input to the test is certified below. Passing the static problems at the target accuracy remains open.

## Keeping the geometry after polynomial interpolation

Write $F,P=Q_6 F+C$ as in R2300, with the exact same stored interpolation stamps, $s=19/30$, and set
$$
 Z=(1-s)F+sP,\qquad Y=Q_6F+sC=Z+(1-s)(Q_6F-F).
$$
Thus $Y$ agrees with $Z$ at every knot, is continuous in spatial $C^2$, and $X=Y_0=F_0$. In what follows $g=X^*e$.

Use the six physical interpolation reports already entering the R2308 root test. Here are outward upper bounds on the two reported maxima. The first column of values bounds the differential norm relative to $g$ by dividing the flat Frobenius bound by the chart minimum stretch of R2159. The second bounds individual Cartesian entries of the flat Hessian, in the regular charts.

Part | Job in [run 48997755090](https://github.com/Rogerhu12/math-research-public/actions/runs/48997755090) | Differential | Second entry
---|---|---|---
0 | 150706923739 | $2.248\\cdot10^{-14}$ | $2.972\\cdot10^{-13}$
1 | 150706923948 | $3.299\\cdot10^{-16}$ | $2.623\\cdot10^{-12}$
2 | 150706923810 | $8.289\\cdot10^{-14}$ | $4.423\\cdot10^{-13}$
3 | 150706923822 | $4.159\\cdot10^{-15}$ | $2.834\\cdot10^{-11}$
4 | 150706923554 | $1.311\\cdot10^{-14}$ | $6.493\\cdot10^{-14}$
5 | 150706923868 | $1.183\\cdot10^{-15}$ | $1.201\\cdot10^{-12}$

These are the `relative` and `second` maxima of `physical-time-remainder-*.json`, with odd parts on the disk. The signed comparison subtracts the actual seven-stamp polynomial from the degree-sixteen interpolant of each native weight vector before taking absolute values. It contracts these differences with the physical coefficients and uses the 36-interval angular norm bound for the degree-sixteen polynomial, adding the degree-sixteen remainder separately. The R2308 [root program](https://github.com/Rogerhu12/math-research-public/commit/1f3a8146dc5a857f5dd630c61f1f93199ba91861) records all six file digests and checks coverage of the 784 interval and chart pairs.

For $U=Y-Z$ the table gives $\\|dU\\|_g<3.04\\cdot10^{-14}$ and $\\|D^2_{\\rm flat}U\\|<3.61\\cdot10^{-11}$, counting mixed terms twice in the squared Frobenius norm. Consequently $|E(Y)-E(Z)|<.000061$ ppb, by $|dZ\\xi|\\le\\sqrt{1+2.882\\cdot10^{-9}}$ on $g$-unit vectors. In particular $E(Y)<2.883$ ppb and $E(F)-E(Y)>.3686$ ppb.

For clarity, use the current metric $a_F=F_t^*e$ for the curvature transfer. R2159 gives $\\|dU\\|_{\\rm flat}<10^{-13}$. By R2249 the connection difference from the flat frame on flat unit directions is below $355/.2277$. Thus
$$
 \\|\\nabla^2_{a_F} U\\|_{a_F}
 <(3.61\\cdot10^{-11}+10^{-13}\\cdot355/.2277)/.2277^2<4\\cdot10^{-9}.
$$
On any $a_F$-unit vector $v$, R2308's root test bounds the **vector** Hessian of $Z$ by
$$
 |\\nabla^2_{a_F}Z(v,v)|\\le k+s(H+\\Gamma D)/\\sigma^2
 <3.02424(1-sD/\\sigma)^2\\le3.02424|dZ v|^2 .
$$
This uses the normal Hessian of $F$ and the full covariant correction, before projection onto the new normal. Also $|dZ v|>.99$ by the two Gram bounds. Since $|dU v|<4.4\\cdot10^{-13}$, both principal curvatures of $Y$ have absolute value below $3.024241<1/.33066$.

The change $U$ has norm below $10^{-10}$ by waist antisymmetry and integration along the shoulder and disk as in R2253. From the same differential estimate the oriented unit normal changes by less than $10^{-11}$, by projecting the unit tangents of $Z$ to the new tangent plane along the homotopy $Z+\\theta U$. Hence the R2308 positive support surplus at $.3308$ persists. The offset argument gives embedding and reach above $.33066$. Both terminal displacements are exactly those of R2308. This supplies every geometric input used in R3088 and R3092.

## Independent solves

On one interval, or any closed subinterval, rescale time affinely to $u\\in[0,1]$ and write $B_i^n=\\binom ni u^i(1-u)^{n-i}$. For a fixed material point and $g$-unit direction write
$$
 |dY\\xi|^2-1=\\sum_{i=0}^{12}B_i^{12}G_i,\\qquad
 \\frac{(Y_1\\times Y_2)\\cdot Y_{\\xi\\xi}}{\\sqrt{\\det g}}
 =\\sum_{j=0}^{18} B_j^{18} T_j .
$$
Use oriented regular charts as in R3100. Both expansions are exact. For example, multiply two coefficient arrays of degrees $m,n$ by summing their products at indices $h,k$ with $h+k=l$, weighted by $\\binom mh\\binom nk/\\binom{m+n}l$. This gives the coefficient at $l$ and works also for cross and dot products. Form all arrays directly from seven spatial two-jets of $Y$ on the parent interval. Use subdivision on the coefficient arrays thereafter.

For each $i$ independently take an R3092 tangent field $V_i$ with the same two norm limits. At each label intersect $[-d,d]$ with the intervals in $z$ given by
$$
 |G_i-2dX\\xi\\cdot dV_i\\xi-2zT|\\le 9.899\\cdot10^{-12},
 \\qquad T\\in\\{\\min_j T_j,\\max_j T_j\\}
$$
for every direction. Require nonempty intervals $[l_i(p),u_i(p)]$ and the R3088 ordered pair bound at each $i$ separately. Use in the cost $C$ a lower bound on the chord for the whole interval, for example R3100 (1) with $e=3\\cdot10^{-9}$. An additional lower bound is the distance to zero of the convex hull of the seven degree-six **Bernstein differences** of the moving positions of the two labels. This uses simultaneous clocks throughout. As in R3092 the height endpoints may be eliminated by paired directional rows. Alternatively the finite material boxes of R3100 give linear programs. The extremal slopes can also be enclosed simply by keeping all nineteen rows.

At real time $u$ take $V=\\sum B_i^{12}V_i$ and the interval with endpoints $\\sum B_i^{12}l_i$ and $\\sum B_i^{12}u_i$. The norm and pair bounds follow by convexity. Both endpoints pass the directional test with $T=\\sum B_j^{18}T_j$ by the same convexity, first within each static problem and then across the thirteen problems. This $T$ is the actual normal second form times $r=|Y_1\\times Y_2|/\\sqrt{\\det g}$. Since $|r-1|\\le e$, replacing it by the normal second form costs at most $2d(1+e)e/.33066<10^{-15}$. Thus the true R3092 test passes at $9.90\\cdot10^{-12}$. Its conclusion gives the $.01$ ppb bound, reach $>.330655$ and both displacement bounds on the original marked sphere. No matching of solutions at subdivision endpoints is needed.

For any strictly feasible static solution below the reduced threshold at a clock, with the slopes taken in the unnormalized triple-product convention, the same solution with arbitrarily small slack adjustments works for all thirteen tests on sufficiently short nearby intervals. Indeed the Bernstein controls of both polynomials converge uniformly to their point values there. The chord hull bound converges as well. The shrinking and expansion argument of R3100 supplies uniform strict pair margins before making these replacements. This explains when local subdivision suffices, without asserting such a margin for the actual data.
