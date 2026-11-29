# R887. Boundary distances force a Gram error above 0.25521 on the R885 parallel cap

Consider the unaltered upper moving cap of the closed spatial seed in R885 §6. Its first boundary is the horizontal oval at the cylinder end and its second boundary is the rim of the upper round disk. Give an annulus any rotational material metric
$$
 g=m(t)^2\,dt^2+D(t)^2\,d\phi^2,\qquad m,D>0,\quad 0\le t\le1 .
$$
Let \(F\) be any regular \(C^1\) parametrization that is a diffeomorphism onto this cap and takes the two boundary components onto the two prescribed world boundaries. Both boundary parametrizations, and the material directions throughout the interior, can vary. Write \(I=F^*e\) for the induced first form and
$$
 \eta=\sup_{t,\phi}\left\|g^{-1/2}(I-g)g^{-1/2}\right\|_{\rm op}.
$$
Then **\(\eta>0.25521\)**. The result also holds on a full shell containing this registered cap by restricting its first form to the cap. No curvature assumption on a competing material metric is used.

## 1. Two intrinsic distances on the same world cap

All decimal geometric data in this proof denote exact rationals from the continuous definition in R885 §6. Its generating solid has ellipse semiaxes \(a=.86,\ b=.035\), cylinder half-height \(h=.83\), shoulder height \(T=.32\), target support \(c=.30\), terminal trim \(e=.02\) and parallel radius \(r=.105\). Its round upper rim has radius \(c-e=.28\) at height \(h+T+r\). The long-axis point \(p_A\) on the first boundary has radius \(a+r=.965\) and height \(h\). Every curve from \(p_A\) to the rim has length at least its end-to-end chord. The intrinsic cap distance \(d_A\) therefore satisfies
$$
 d_A^2\ge(.965-.28)^2+(.32+.105)^2=.64985.
$$

Take the analogous short-axis boundary point \(p_B\). Reflection in its vertical meridian leaves the base surface invariant. The actual curve on this meridian has planar coordinates \((H(t),h+t)\), where \(0\le t<T\) and
$$
 H=b+(c-b)\,g_0(t)/g_0(T)-B(t).
$$
Here \(g_0\) is R885's smoothing of the quadratic, \(g_0(0)=g_0'(0)=0\), \(0\le g_0''\le2\), and \(g_0(T)\ge T^2-.0001T\). The nondecreasing convex trim \(B\) starts at zero and ends at \(e\). Its endpoint derivative diverges to \(+\infty\) on approach to \(T\), with an integrable singularity. Put \(v=(c-b)g_0'/g_0(T)\). From \(2(c-b)/(T^2-.0001T)<5.18\) we have \(0\le v(t)\le5.18t\). Since the real function \(p\mapsto\sqrt{1+p^2}\) is 1-Lipschitz and \(\int_0^TB'=e\), the base meridian length satisfies
$$
 L_B^{\rm base}=\int_0^T\sqrt{1+(v-B')^2}\,dt
 \le\int_0^T\sqrt{1+(5.18t)^2}\,dt+.02 .
$$
The integrand in the last integral is convex. At \(0,.08,.16,.24,.32\) upper bounds are \(1,1.084,1.300,1.597,1.937\), respectively, as verified by squaring. Integrating the four linear interpolants gives the upper bound \(.08(1/2+1.084+1.300+1.597+1.937/2)=.43596\).

The physical short-axis curve on the parallel surface is exactly
$$
 (H,h+t)+r(1,-H')/\sqrt{1+(H')^2}.
$$
Its derivative is the base derivative multiplied by \(1-rH''/(1+(H')^2)^{3/2}\). This factor is strictly positive. Indeed \(H''\le5.18\) at every smooth point and \(1-.105(5.18)>0\). The same positive bound holds across regular joins by continuity. Integrate first to \(T-\delta\). The signed length correction on that interval is \(-r[\arctan H']_0^{T-\delta}\). The initial slope is zero and the final slope tends to \(-\infty\). At the two ends the parallel curve limits are precisely \(p_B\) and the short-axis point of the actual round rim. Taking the limit gives the intrinsic upper bound
$$
 d_B\le L_B^{\rm base}+r\pi/2 < .43596+.02+.165=.62096 ,
$$
where \(\pi<22/7\). This curve stays on the physical moving cap including its two boundary points. Fixed marks are interior to the hard disk and do not enter either distance.

## 2. Comparison with every material registration

From every point of the first material boundary the intrinsic distance **in the annulus** to the second boundary is exactly \(L=\int_0^1m(t)\,dt\). For any competing path its speed dominates \(m(t)|\dot t|\), whose integral is at least \(L\). The constant-angle path realizes equality. This applies to whichever two material points a proposed registration assigns to \(p_A\) and \(p_B\).

For \(\eta<1\) the two quadratic-form inequalities \((1-\eta)g\le I\le(1+\eta)g\) compare lengths of every material path by factors \(\sqrt{1-\eta}\) and \(\sqrt{1+\eta}\). The diffeomorphism and the boundary correspondence identify the entire path sets for the cap distances. In particular
$$
 \sqrt{1-\eta}\,L\le d_B,\qquad d_A\le\sqrt{1+\eta}\,L.
$$
Consequently
$$
 \eta\ \ge\ {d_A^2-d_B^2\over d_A^2+d_B^2}
 \ >\ { .64985-.62096^2\over .64985+.62096^2}
 \ >\ .25521 .
$$
The case \(\eta\ge1\) already satisfies the claim. Rigid changes of the cap's position, including its registered rotations, preserve its two intrinsic distances. The bound covers the earlier weaker estimates for this fixed cap. Deforming its actual spatial shoulder changes these distances and calls for a new comparison. R885's free Cartesian shape directions therefore remain material to the full closed-shell search.
