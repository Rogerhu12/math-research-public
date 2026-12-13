# R3314. Connect the interior moving update to the W13 movie at both ends

The R3174 motion on the full interval $[.856,.916]$ can be used on the single R3209 movie, **meeting both of its prescribed positions exactly**, with
$$
 4.03<M_{21}<7.80\quad\text{in ppb}.
$$
This includes the two live transitions. The twenty-four accurate positive clocks, accurate arcs, terminal R3126 segment and strict decrease of the marked half-distance on the R3209 arc persist. The whole-time bounds on the same $g'$ are
$$
 M<20.18,\qquad {\rm reach}>.3307>.1D'_0,\qquad
 \delta_{\rm mat}>.66289,\quad \delta_E>.06459 .
$$
I also give the interface estimate for using this movable displacement everywhere. That estimate needs separate interior tests away from piece 21.

## Physical two-jet bounds on the entire 53-clock update

Write $U=Y_R+V$ with $V=W+D$ as specified in R3174, on every closed piece. Use exactly the interpolating arrays printed there and in the following runs, without refitting the endpoints. On the regular frames of R2830 the supremum norm bounds are

Chart | Position | Differential | Hessian | Differential at the 27 original knots
---|---:|---:|---:|---:
Shoulder | $.000001$ | $.00000439$ | $.00030$ | $.00000269$
Disk | $.0000001$ | $.00000035$ | $.000031$ | $.00000033$

For the position use the R2742 spline coefficient bound at each node and Cauchy–Schwarz on the weighted orthogonal cosine matrix. The sum of absolute cardinal values is at most $\sqrt{2h}$ for degree $h=8,16$. Indeed the squared norm of the evaluation row in the discrete orthonormal basis is at most $2h$, with sample weights summing to one. The two nodal bounds for $W,D$ are $2.745\cdot10^{-8},1.592\cdot10^{-7}$ on the shoulder and $1.100\cdot10^{-8},8.987\cdot10^{-9}$ on the disk.

For the remaining columns merge the two partitions. Sum $W$ and each node of $D$ before taking the R2778 jet coefficients, canceling the two polar powers there. Use a cosine transform only in time. Sum absolute values in time, radius and longitude before taking the vector norm over the components and the two or three columns. Give the mixed second column weight $\sqrt2$ and undo the disk scaling by at most $c/r_{\min}$ per order off the first cell. For the last column take the endpoint arrays directly.

The radial degrees after scaling are at most five, angular indices at most 87. The R2778 export errors are bounded by $2^{-52}$ relative plus $2^{-130}$ absolute, and cosine matrix errors by $2^{-52}$ absolute. Each input row mass per component is below 1, as is the full transformed mass. Per output component the errors of the product have sum below $17^2(3\cdot17+10)2^{-53}+10^{-22}$. Even allowing 12000 additions in the final sum, the norms including the disk factors are covered with $10^{-9}$ extra, inside the table. The bounds include all times and the pole.

## The actual late piece

Apply R2850 and R2778 to $U$ at $k=3.02378$. On piece 21 keep the 320-interval background transform and add nine displacement columns to the two endpoints and seven interior columns of the old correction. The constant $W$ is included in the background. Use the degree-eight cosine transform of R3174 for the new columns. Retain the same spectral conversion with mass below 6.863 and discarded tail below $4\cdot10^{-51}$. The 18 jet inputs each have absolute sum below 100 per component. For the time contraction, the sum over output entries of each absolute column of the transform is at most two, and an individual coefficient export costs at most $2^{-52}$ absolute. Hence the total entry error here is below
$$
 3600(3\cdot18+6)2^{-53}+9\cdot1800\cdot2^{-52}<3\cdot10^{-11}.
$$
Use the R3179 total errors $3.1\cdot10^{-10},4\cdot10^{-8}$ for tangents and Hessians. The shorter transforms here and the same control mass bounds 40, 300 fit that calculation, including the signed margin reserve $6\cdot10^{-6}$. There is no rational displacement hull fee on this piece. The two parts give lower bounds for stretch and for the signed margin after all fees

Chart | Cells | Stretch | Margin
---|---:|---:|---:
Shoulder | 1109 | .22010 | .0001248
Disk | 731 | .81763 | .0021040

[Run 49075531106 source](https://github.com/Rogerhu12/math-research-public/commit/f4b10371e44c9c6f8873808a4db56b8a76717015) for the full jet table and [Run 49068568599 source](https://github.com/Rogerhu12/math-research-public/commit/f912f8264da90bbc1dd8c3622fd139ababf53ed3) for piece 21 of parts 0 and 1. Use the R3143 archive and the R3174 choice of rows. Both charts in each computation have the R3174 nodal SHA-256 on piece 21. The report SHA-256 values in the same order are

    0fe28febbbbfd7b95fa8a61f1c0e5104a1df199b696518cb31ac77c1d2a79703
    0b9e45f38188363dcd1495749fb032d243a1f717629d7e916e9a9bdbc9ef18e0
    74ac1ea0e42237f5ac8e99b9b8ad5e07c443bc01cf624cd407de814238970fd7
    a88c6874e870168e67a9b99f816b8cc011dadd0ee31ee893b2f39c6302c25dbb

At either endpoint $e$ of this piece let $F_e$ be the prescribed R2846 position. On the piece use the R3306 cutoff $a$ for the two functions $U,P$, with $P$ the R2151 position. Change $U$ to
$$
 (1-a)U(t)+a[F_e+P(t)-P(e)] .
$$
The supports are disjoint and the exterior is exactly R3209. The ordinary differential and Hessian of $F_e-U(e)$ are below $.0000148,.00981$ by R3082, R2878 and the original-knot column. The relative stretch of the initial chart on $g'$ is controlled by $\sigma=.22476$ or better, by R2159, R2506 and R2798. Thus the live variance $10^9\|d(F_e+P(t)-P(e)-U(t))\|_{g'}^2$ is below $4.34$, allowing two changes of $10^{-16}$. The live second endpoint has cost below $.010002$. The squared-speed identity gives a bound by
$$
 (1-a)7.80+.010002a+4.34a(1-a)\le 7.80
$$
with strictness. For the lower bound R3174 actually gives more than $4.04$ by its displayed witness ratio. If the witness lies on a support, move to its outer boundary, using the component of the support containing the witness. Both regular first jets of $U$ differ from the one at $e$ by at most $10^{-16}$ and $a=0$ at that boundary, so the loss is below $.000004$ ppb. The other arcs and all designated times are outside the open piece.

## Geometry and full-domain interface

For clarity the following stronger interface estimate applies without the restriction to piece 21. Assume the full R3174 update has the same signed curvature tests at $k$, ordinary Hessian bound 400 and full price below $m$, where $7.80\le m\le 100$. Then a version containing all twenty-four R3209 positions costs below $m+.002$ ppb over the **whole** movie. It keeps R3126 on $[.972,1]$, R3185 from $.735$ through $t_*$ and R3209 from $u$ through $t_6$, including their exact end maps. No transport of a label is required on the new transitions.

Here is the complete list of differences used. Write $f$ for the exterior time in each cited construction and $F$ for the required map. At original knots $f$ is the knot itself. The cited comparisons with $Y_R(f)$ give first and second differential bounds $.000024,.0095$ throughout the list.

* At the remaining isolated original knots, and the left ends $.735,.972$ of the two retained intervals, use R2878, R2998, R3022, R3082 and R2854. At $.972$ take the original R2846 position as required by R3126.
* At $3/4$, $j=7$ of R3169 and $j=9,10,11$ of R3181 and R3205 use both exterior times there. At the left and right ends of the long arc use just the left R3209 exterior time and the right $j=6$ time of R3169. At $t_*$ use the right exterior time of R3173.

At a knot use the live formula above, one-sided if necessary. On nonzero exterior intervals take the actual affine chord from $U(f)$ to $F$ in the direction toward the required map. In both cases call the fraction $a$. For this general estimate divide each joining map by $\sqrt{1-8\cdot10^{-9}a(1-a)}$. In all cases for the unscaled difference we have
$$
 p=.00002840,\quad q=.00981,\quad
 10^9(p/.22476)^2<16
$$
by the first table. The scaled price is bounded by
$$
 \frac{(1-a)m+.010002a+8a(1-a)}{1-8\cdot10^{-9}a(1-a)}
 \le\frac{m+(.210002)^2/32}{1-2\cdot10^{-9}}<m+.002 .
$$
The estimate uses the **signed** variance coefficient between 0 and 16, with center 8. The endpoints do not change under this scaling. Strict accuracy persists in a neighborhood of every specified clock.

For either construction apply R2830 to the frozen endpoints and then add the R3306 live allowance if needed. They pass both signs at $k$ by the cited direct tests and the assumed or verified interior tests. The ordinary Hessian stays below $401$. On the chord, the relative differential difference measured in its own metric is below $r=.000127$ by division by $\sqrt{1-100\cdot10^{-9}}-p/.22476$ as in R3246. Both signed losses are covered by
$$
 (2kp^2+2rq+3\cdot401r^2)/8+3\cdot10^{-8}<.000003 .
$$
At stretch above $.198$ adding $.00010$ to $k$ suffices. The R2798 position and regular differential bounds for $Y_R$, enlarged by the first table, fit $.00039,.00783,.00834$ relative to $P$ on both charts. The same bounds hold for the required maps relative to $P(f)$ by the cited endpoint comparisons. Thus the whole unscaled chord satisfies the R3246 normal comparison and the R2694 support test. The live allowance is inside this slack. Dilating a whole surface never reduces its reach. This proves the geometric statements, including on piece 21 without the dilation. The initial and final surfaces remain those of R3209.
