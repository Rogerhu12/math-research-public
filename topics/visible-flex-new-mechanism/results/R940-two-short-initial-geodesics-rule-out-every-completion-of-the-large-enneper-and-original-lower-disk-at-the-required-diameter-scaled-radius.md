# Two short initial geodesics rule out every completion of the large Enneper disk and its original lower planar disk

Take the full $q=23/20$ unit Enneper donor with outward $N$, the static $a=1/4$ disk at $z=-5/2$ with outward $-e_z$, and the registered terminal upper pose $R_{-\\pi/4}F(p,\\theta+\\pi/4)$. Every proposed closed $C^2$ completion fails at least one of the required common-metric and diameter-scaled normal-radius conditions. The proof permits one part per million of metric error and arbitrary geometry and material coordinates on the connecting annulus. The terminal lower disk is fixed as registered.

## A two-end test for arbitrary hard patches

Let the initial complete surface have reach at least $r$. Fix initial points $P,Q$ and unit surface tangents $T_P,T_Q$. Launch its two true unit-speed geodesics for lengths $rb_1,rb_2$, with $0<b_i<\\pi$. Compactness gives the required continuations. Normal curvature along a unit-speed geodesic bounds the turn of its space tangent by $1/r$. For a unit test direction $e$ and $d=e\\cdot T$, the displacement projection is therefore at most

$$
h_b(d)=r\\int_0^b\\cos((\\arccos d-u)_+)\\,du
=\\begin{cases}
r(d\\sin b+(1-\\cos b)\\sqrt{1-d^2}),& d\\le\\cos b,\\\\
r(\\sqrt{1-d^2}+b-\\arccos d),& d\\ge\\cos b.
\\end{cases}
$$

The first branch is concave, and the derivative on the second is $r\\sqrt{(1-d)/(1+d)}$. Both branch derivatives agree at the join. For any $d_i^*\\in(-1,1)$ put $k_i=h'_{b_i}(d_i^*)$, $c_i=h_{b_i}(d_i^*)-k_id_i^*$. Taking the supporting lines of these two concave functions and maximizing the resulting linear expression over $e$ gives a bound on **every** possible pair of endpoints $P',Q'$,

$$
|P'-Q'|\\le c_1+c_2+|P-Q+k_1T_P-k_2T_Q|.
$$

The reflected second geodesic contributes initial tangent $-T_Q$ to the difference. A computable contradiction follows if the right side is below $2r$ and

$$
\\sqrt{(1-\\varepsilon)/(1+\\varepsilon)}\\,|P_{\\rm end}-Q_{\\rm end}|-r(b_1+b_2)>\\pi r.
$$

Indeed the latter expression on the left is a lower bound for $d_{M_0}(P',Q')$. The reach–metric-distortion theorem gives $d_{M_0}(P',Q')\\le 2r\\arcsin(|P'-Q'|/(2r))<\\pi r$ for the short space chord. The two geodesics may leave all previously specified material curves immediately. Only the two fixed material endpoints are compared across time. See [Boissonnat, Lieutier and Wintraecken, The reach, metric distortion, geodesic convexity and the variation of tangent spaces](https://doi.org/10.1007/s41468-019-00029-8).

## The normal radius forced by the strong upper point

Write $q=23/20$, $w=1+q^2$, $c=(1-q^2)/w$, $s=2q/w$, $x=q-q^3/3$. The initial strong point is $(x,0,q^2)$ with outward $(-s,0,c)$. The negative-$x$ lower point is $(-a,0,-5/2)$ with outward $-e_z$. Their bare distance exceeds $3.90$. Thus the required reach $D_0/10$ exceeds $.39$. Their two closed inward balls of radius $t$ lie in the bounded domain for $t<D_0/10$. Their union has diameter

$$
2t+\\sqrt{(x+a+ts)^2+(5/2+q^2-t(1+c))^2}.
$$

The diameter of the bounded domain equals the diameter of its boundary. At $t=.39$ this expression exceeds $4.49$, and hence we may take $t=.41$. The value then exceeds $4.52$. In particular the small common comparison radius $r=9/20$ is available for **every** completion which meets the stated radius requirement.

## The weak point and the static lower endpoint

Use $P=(0,x,-q^2)$, $Q=(0,a,-5/2)$ and the true tangent directions $T_P=(0,c,-s)$, $T_Q=e_y$. At the rim the lower tangent points away from the lower disk toward the free surface. At time $\\pi/4$, the registered upper point is $(0,q+q^3/3,0)$, so the two terminal labels span a chord larger than $2.868$.

Take $\\cos b_1=5/13$, $\\sin b_1=12/13$, $\\cos b_2=15/17$, $\\sin b_2=8/17$. The supporting lines at $d_1^*=-12/13$ and $d_2^*=0$ give

$$
c_1+c_2=r(8/5+2/17)=657/850,\\qquad
k_1=(12/5)r,\\quad k_2=(8/17)r.
$$

The $y,z$ components of $P-Q+k_1T_P-k_2T_Q$ are $11867209/379032000$ and $40119/371600$. Squaring gives $|P'-Q'|<.886<2r=.900$. Also $\\cos(b_1+b_2)=-21/221>-1/2$ and both angles are acute. Thus $b_1+b_2<2\\pi/3$. Using $\\pi<22/7$ and $\\sqrt{(1-10^{-6})/(1+10^{-6})}>.999998$ gives

$$
d_{M_0}(P',Q')>.999998(2.868)-r(44/21)>\\pi r.
$$

This completes the contradiction. All squared comparisons, including both inward-ball bootstrap steps, were evaluated with exact integers. Reproduce them with [the standalone checker](../scripts/r940_certify_the_two_ended_tangent_pursuit_obstruction_for_the_original_large_enneper_and_lower_pole.js), source commit `3bae65df63516effdb879640c8340b44a7200468`, blob `f2e1a690a1244a234d412775baaea6e91cf03d12`. In particular, the earlier passage of all signed hard rolling-ball constraints can coexist with this complete obstruction.

The same proof applies to any terminal time sufficiently close to $\\pi/4$, by the strict inequalities and continuity of the two hard positions. Changing the lower pose, either hard piece, or the prescribed relative terminal motion changes the input. A new candidate can be screened directly with the two-end support formula above.
