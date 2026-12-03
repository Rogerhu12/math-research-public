# A complete rotational reference with curvature below six for the actual wide shoulder and Smyth disk

**Proved.** There is a fixed $C^2$ rotational metric joining the original $.15$-waist negative shoulder at the physical cut $A=.30131541102249393$ to the original marked Smyth disk at $B=1.4435$. It uses the two donors' meridional arclength, matches the two radius traces through second order, has a smooth polar chart, and satisfies $|K|<6$ everywhere. The target is independent of the approximate first fundamental form of a trial bridge. [Original shoulder](../scripts/r938_make_one_position_and_one_fixed_rotational_metric_for_two_moving_material_coordinates.py) · [Analytic disk data and registered transport](../scripts/r938_continue_the_same_shallow_Smyth_disk_by_radial_series_and_high_order_registered_transport.py)

Write $t_P=1.929127911022494$, $L=B-A$, $r_B=t_P-B$. Thus $1.13<L<1.15$ and $.48<r_B<.50$. Use $g=dt^2+p(t)^2du^2$ on the upper sphere, the same radius function on the reflected half, and the original normalized waist. The angles have period $2\pi$. The following definitions specify $p$ even when the archived sampled radius tables change.

## The two intrinsic donor jets

On $[0,A]$ keep the original shoulder radius, with $p(0)=1$. Here $p'= .21[y+g(\sin y-y)]$. Its independent time variable is $x=t/T$, $T=.33111583628845487$. The four subintervals have endpoints $0,.045,.09,.91,1$. In each write $z$ for its affine coordinate in $[0,1]$ and $S(z)=35z^4-84z^5+70z^6-20z^7$. Let
$$
 Q=(z^2/4,\ (1-S)(1+z)^2/4+S,\ 1,\ 1-S),\quad
 g=(0,S,1,1),\quad
 y=.9728883689320554\,\frac{\int_0^x Q(a)\,da}{\int_0^1 Q(a)\,da}.
$$
The four entries select the corresponding subinterval. The denominator is at least $.82$. Thus $0\le y<.973$, $0\le p'<.205$ and $0\le y_t<3.59$. At the cut $g=1$, so the left intrinsic jet $(p_A,v_A,h_A)=(p,p',p'')(A)$ satisfies
$$
 1\le p_A<1.063,\qquad 0\le v_A<.205,\qquad 0\le h_A<.76 .
$$
Throughout the only ramp with $g_t\ne0$, $y<.107$ and $|g_t|<148$, since $S'=140z^3(1-z)^3$. Hence $|p''|\le.21(3.59+148(.107)^3/6)<.77$ on the whole retained shoulder. Reflection at $t=0$ is $C^2$ since $p'(0)=0$. Its Gauss curvature has magnitude below $.77$.

Use the actual frozen Smyth parameters $P=.37$, $.57<c<.60$ and $.18<W<.20$ from the registered disk. With $k=c/P$, use the regular solution
$$
 w_{qq}+q^{-1}w_q+\sinh w=0,\quad w(0)=W,\quad w_q(0)=0,
 \qquad
 r(q)=\frac1{2k}\int_0^q e^{w(x)/2}\,dx,\quad
 p_D(r(q))=\frac q{2k}e^{w(q)/2}.
$$
For $B\le t\le t_P$ take $p(t)=p_D(t_P-t)$. These definitions use the exact donor ODE and its true material labels. Finite Fourier–Hermite boxes from a spatial discretization can be compared with this target independently.

The energy $w_q^2/2+\cosh w$ is nonincreasing, so $|w|\le W$, and $r$ is strictly increasing. On $r\le .50$ one has $q\le2k(.50)e^{.10}<1.794$. Integrating $(qw_q)'=-q\sinh w$ twice gives $w\ge W-q^2\sinh(.2)/4>0$ there. Thus $-q\sinh(.2)/2\le w_q\le0$, and $r e^{-.1}\le p_D(r)\le r$ on this entire disk. The first and second intrinsic derivatives satisfy
$$
 \frac{dp_D}{dr}=1+q w_q/2,\qquad
 K_D=-\frac{p_D''}{p_D}=k^2(1-e^{-2w}).
$$
In particular $0<K_D<.87$. At $B$ the inward orientation reverses the first derivative. The right jet satisfies
$$
 .43<p_B<.50,\qquad -1\le v_B<-.83,\qquad -.45<h_B\le0 .
$$
The even regular analytic solution $w(q)$ makes $r(q)$ and $p_D(r)$ odd analytic near zero, with $p_D'(0)=1$. The rotational metric extends smoothly over each pole in Cartesian coordinates.

## The connecting quintic

Put $s=(t-A)/L$ and take the single quintic $p(t)=\sum_{j=0}^5 c_j {5\choose j}s^j(1-s)^{5-j}$ with
$$
 \begin{aligned}
 c_0&=p_A,& c_1&=p_A+Lv_A/5,& c_2&=p_A+2Lv_A/5+L^2h_A/20,\\
 c_5&=p_B,& c_4&=p_B-Lv_B/5,& c_3&=p_B-2Lv_B/5+L^2h_B/20 .
 \end{aligned}
$$
The endpoint derivatives give exactly the two donor jets. All controls are positive. The first three are at least one, $c_3>.77$, $c_4>.61$ and $c_5>.43$. To bound $p''$ without losing the relative factor $p$, use its degree-three controls $d_i=20(c_{i+2}-2c_{i+1}+c_i)/L^2$. Their endpoint values are $h_A,h_B$ and the interior ones are
$$
 \begin{aligned}
 d_1&=20(p_B-p_A)/L^2-(12v_A+8v_B)/L+h_B-2h_A,\\
 d_2&=20(p_A-p_B)/L^2+(8v_A+12v_B)/L+h_A-2h_B .
 \end{aligned}
$$
The preceding rational endpoint intervals give $-8.4<d_1<0$ and $-3.1<d_2<4.5$. For example, in a lower bound on $d_1$, retain the positive term $8(.83)/1.15$ and bound its other terms by $-20(.633)/1.13^2-12(.205)/1.13-.45-2(.76)$. Let $e_i$ be the same second derivative elevated to degree five. The interior controls are
$$
 e_1=.4d_0+.6d_1,\quad e_2=.1d_0+.6d_1+.3d_2,\quad
 e_3=.3d_1+.6d_2+.1d_3,\quad e_4=.6d_2+.4d_3 .
$$
In order, their absolute values are bounded by $5.04,5.97,4.425,2.7$. The endpoints have $|e_0|<.76$ and $|e_5|<.45$. Consequently $6c_i>|e_i|$ at all six indices, and nonnegative Bernstein weights give $|p''|<6p$ on the entire bridge. This proves the asserted curvature bound, with no radial sampling and no optimization.

Further shapes may be selected before freezing a new target. Add a piecewise polynomial, $C^2$ radius correction whose value and first two derivatives vanish at $A,B$. Elevate $p$ and $p''$ on each span to the same degree. Positive controls of $p$, $6p+p''$ and $6p-p''$ suffice on the whole continuum and are affine constraints on the correction. The zero correction is strictly feasible. A smooth change to a different material meridian may pull the metric back to $\lambda(t)^2dt^2+p(s(t))^2du^2$ with $s'=\lambda>0$ and fixed donor collars. Curvature is invariant under this reparametrization. Any common target to be used under refinement must be fixed as one function after selection.

For the present continuous diameter bound $D_*=6868847718148713/2251799813685248$, $6<(10/D_*)^2$. This pays the intrinsic necessary curvature test. The supplied $g$ has no constructed isometric middle surface, and compatibility of the prescribed physical rims, the full second form, the nonlocal normal fibers and uniform common-metric errors remain separate requirements.
