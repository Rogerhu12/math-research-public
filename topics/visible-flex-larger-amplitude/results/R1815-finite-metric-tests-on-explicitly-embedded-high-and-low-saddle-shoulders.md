# Finite metric tests on explicitly embedded high and low saddle shoulders

**Status.** All four registered fits on genuinely embedded radial graphs completed. The exact representation prevents a fold and preserves the initial diameter, both hard two-jets and the full hard metric. The tested shoulders fail the three interior Gram rows and the quantitative rolling tests.

Use the two physical disk heights and the entire registered sphere of [R1811](R1811-a-positive-radial-graph-on-the-entire-registered-low-saddle-shoulder.md). This budget used another explicit positive slope interpolant. It also released the radial shape, the meridional material positions and an angular clock, all within the embedded class. Its unknowns never add Cartesian corrections that could destroy global injectivity.

## A closed-form positive slope density

At each phase and world azimuth use the R1811 data $p_i,v_i,w_i$ at the hard edges, with $G=p_1-p_0>0$ and $v_i>0$. Write $z_0=w_0/v_0$, $z_1=-w_1/v_1$ and
$$
 d=\left(3/L+3(v_0+v_1)/G+\sqrt{1+z_0^2}+\sqrt{1+z_1^2}\right)^{-1}.
$$
For $l\in[0,L]$ let $\chi_0=[1-(l/d)^2]_+^4$, $\chi_1=[1-((L-l)/d)^2]_+^4$. Their supports are disjoint. Take the density
$$
 p_l=v_0(1+z_0l/2)^2\chi_0
      +v_1(1+z_1(L-l)/2)^2\chi_1+c(1-\chi_0-\chi_1).
$$
Choose $c$ to make its integral equal to $G$. Each first term has integral at most $2.25d v_i$ since $d|z_i|<1$. Their total is below $.75G$, while the coefficient of $c$ has a positive integral. Thus $c>0$ and $p_l>0$, with the exact prescribed $p_l,p_{ll}$ at both ends. All integrals reduce to sums of powers via $\int_0^z u^j(1-u^2)^4du$. The formula is at least $C^2$ in the spatial variables wherever the positive-part cutoffs change formula. Azimuth inversion uses the actual four-turn and disk boundary maps. The belt position, both first derivatives and both tested second derivatives in the independent original rim evaluator agreed within $4.89\cdot10^{-15}$ after the coordinate change.

Write $v=(p-p_0)/G$. Each elementary meridional change supported on $[a,b]\subset[0,1]$ sends $v$ to
$$
 v+10(b-a)u^3(1-u)^3\tanh C(t,\vartheta),\qquad
 u=\min(1,\max(0,(v-a)/(b-a))) .
$$
It preserves two endpoint jets and is strictly increasing: $10\max|[u^3(1-u)^3]'|= 6/(5\sqrt5)<1$. The three support intervals are $[0,1],[0,.62],[.38,1]$. The finite angular dependence is evaluated at the original fixed world azimuth for these changes. On the entire open subinterval between the common upper bound for $p_{\rm belt}$ and lower bound for $p_{\rm disk}$ from R1811, subsequent circle maps send $\vartheta$ to $\vartheta+c\sin(j\vartheta)/j$ or $\vartheta+c\cos(j\vartheta)/j$. The coefficient depends on the already transformed slope, has absolute value at most $.65$ and vanishes with two jets outside that interval. Each map is a diffeomorphism at fixed slope. Consequently the whole direction map remains a bijection of the shoulder with its true directional annulus. These maps commute with a half turn.

The logarithmic radius has independent cubic radial and angular controls, vanishing through both boundary jets. Its initial value uses the R1811 positive cap with ceiling $4.981$. The code interpolates to an unconstrained later logarithmic radius using the continuous time weight $\min(4t,1)$; only strong continuity in time is needed here. The base convex interpolation uses the two true saturated-collar radii at the registered material angle; since scalar radii are free once a direction map is fixed, this choice also matches both jets and bounds the initial radius. The whole radial image is embedded for every finite choice of coefficients. At all times the mathematical boundary data are the true hard two-jets. This construction establishes no uniform numerical lower bound on the reach of these particular fitted graphs.

## Four original fits

There were five natural cubic time controls. The first $11\times24\times5$ ordinary spatial/time grid had up to 42 limited-memory quasi-Newton iterations. The second $17\times40\times7$ grid had up to 68. Both also used separate radial probes near the hard boundaries. The final independent ordinary grid was $33\times80\times13$ with additional probes at $.006,.033,.095$ from each end. The optimizer used the three entries relative to the current mean metric and the sampled two-sided rolling and curvature losses on the reflected closed cloud. Curvatures were penalized above $1/.997$ and rolling spheres had radius $.997$. The fitted world three-row errors below are relative to the actual first frame.

| Word | $L$ | Final relative $ss,sq,qq$ errors | Peak sampled curvature magnitude | Maximum rolling debt | Initial sampled radius |
| --- | ---: | --- | ---: | ---: | ---: |
| low short | 4.6 | 2.95996, 1.29209, .91719 | 181.13 | .98189 | 4.62372 |
| low middle | 5.2 | 2.97717, 1.29306, .90766 | 182.18 | .98068 | 4.62372 |
| low metric | 5.2 | 2.92860, 1.29297, 1.54438 | 183.29 | .98754 | 4.62373 |
| high | 5.2 | 7.51646, 1.53255, .55872 | 165.06 | .86626 | 4.67138 |

The low metric word used curvature/rolling weights $.015/.24$ versus $.08/.60$ in the other words. The final minimum sampled positive star supports were $.30894,.31182,.10488,1.00003$ in table order. Every mesh found large violations away from the true hard data. The world derivative stencil straddled the sharply varying $.002$ carrier near each collar; finite-grid boundary row differences reached about $5.82\cdot10^{-5}$ and cannot be substituted for the exact trace or a continuous global bound. The analytic initial radius ceiling is $4.981$, independently of the sampled maxima shown. These tests retain actual embeddedness but do not pass the common-metric or reach requirements.

Use [star_port_geometry.py](../scripts/r1815/star_port_geometry.py), [star_port_fit.py](../scripts/r1815/star_port_fit.py), and the previously retained [four_turn_rim.py](../scripts/r1789/four_turn_rim.py) on the Python path. Set STAR_PORT to one of the [ledger](../notes/2026-12-11-r1815-star-shoulder-words.json) words and run the fit script. The ledger gives every original native job, package versions, and byte totals and SHA-256 values of the JSON histories and NumPy controls.
